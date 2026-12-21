// Prova della donazione con carta con server e widget SumUp simulati. Avvio: python3 -m http.server 8765 dalla radice, poi node tools/test/donazioni-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
async function run(enabled,fail){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let posted=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:JSON.stringify({card_donations_enabled:enabled})}));
await p.route('https://srv.test/api/v1/public/donations',r=>{posted=r.request().postDataJSON();r.fulfill(fail?{status:500,headers:h,body:'{}'}:{headers:h,body:'{"checkout_id":"co1","reference":"REF1","amount":"39","currency":"EUR"}'})});
await p.route('https://srv.test/api/v1/public/donations/REF1/status*',r=>r.fulfill({headers:h,body:'{"status":"paid","thanks":{"title":"Grazie!","text":"Testo di prova"}}'}));
await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){window.__m=o;document.getElementById(o.id).textContent='widget '+o.checkoutId+' '+o.locale;setTimeout(function(){o.onResponse('success',{})},50)}}"}));
await p.goto('http://127.0.0.1:8765/de/dona/');await p.waitForTimeout(400);
const first=p.locator('[data-pay]').first();console.log('enabled',enabled,'fail',fail,'| bottone attivo:',!(await first.getAttribute('class')).includes('is-disabled'),(await first.textContent()));
if(enabled){await first.click();await p.click('.ds-frame-go');await p.waitForTimeout(1500);console.log(' posted',JSON.stringify(posted),'| box:',(await p.innerText('#ds-pay')).replace(/\n/g,' / ').slice(0,100),'| widget locale:',await p.evaluate(()=>window.__m&&window.__m.locale))}
if(enabled&&!fail){await p.goto('http://127.0.0.1:8765/fr/dona/');await p.waitForTimeout(400);posted=null;
 await p.fill('#pay-other','3');await p.click('[data-pay-other]');console.log(' altro 3 €: errore',await p.isVisible('#pay-other-err'),(await p.innerText('#pay-other-err')),'posted',posted);
 await p.fill('#pay-other','25');await p.click('[data-pay-other]');await p.click('.ds-frame-go');await p.waitForTimeout(1200);console.log(' altro 25 €: posted',JSON.stringify(posted),'| btn:',await p.textContent('[data-pay-other]'))}
console.log(' errori pagina',errs);await p.close()}
await run(false,false);await run(true,false);await run(true,true);await b.close()})()
