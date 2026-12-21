// Prova del passo «email facoltativa» prima della carta (server e SumUp simulati). Avvio: python3 -m http.server 8765 dalla radice, poi node tools/test/email-pagamento-e2e.js [cartella-anteprime]
const {chromium}=require('playwright');const out=process.argv[2];(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{console.log(c?'OK  ':'FAIL',m);if(!c)bad++};
for(const l of ['it','en','fr','de','es']){const p=await b.newPage({viewport:{width:900,height:1000}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));let posted=[];
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:'{"card_donations_enabled":true}'}));
await p.route('https://srv.test/api/v1/public/donations',r=>{posted.push(r.request().postDataJSON());r.fulfill({headers:h,body:'{"checkout_id":"co1","reference":"REF1"}'})});
await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){window.__o=o;document.getElementById(o.id).textContent='widget'}}"}));
const url='http://127.0.0.1:8765/'+(l==='it'?'':l+'/')+'dona/';
// 1) senza email: si procede, nessun campo email nel corpo
await p.goto(url);await p.waitForTimeout(300);await p.locator('[data-pay]').first().click();await p.waitForSelector('.ds-frame-go');
ok(posted.length===0,l+' prima del pagamento nessuna richiesta al server');
if(out&&l==='it')await p.locator('#ds-pay').screenshot({path:out+'/passo_email_it.png'});
await p.click('.ds-frame-go');await p.waitForTimeout(500);
ok(posted.length===1&&!('email' in posted[0]),l+' senza email: '+JSON.stringify(posted[0]));
// 2) email non valida: errore, nessuna richiesta
posted=[];await p.goto(url);await p.waitForTimeout(300);await p.locator('[data-pay]').first().click();await p.fill('.ds-frame-email input','abc');await p.click('.ds-frame-go');
ok(await p.isVisible('.ds-frame-email .f-err')&&posted.length===0,l+' email non valida: errore e nessun invio');
// 3) email valida: inviata e passata al modulo SumUp
await p.fill('.ds-frame-email input','mario@esempio.it');await p.click('.ds-frame-go');await p.waitForTimeout(500);
ok(posted.length===1&&posted[0].email==='mario@esempio.it'&&(await p.evaluate(()=>window.__o.email))==='mario@esempio.it',l+' con email: inviata e precompilata '+JSON.stringify(posted[0]));
ok(errs.length===0,l+' errori pagina '+errs.length);await p.close()}
await b.close();process.exit(bad?1:0)})()
