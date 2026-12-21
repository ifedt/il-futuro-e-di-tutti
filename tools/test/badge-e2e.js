// Prova del badge di sostegno dopo una donazione riuscita (server e SumUp simulati). Avvio: python3 -m http.server 8765 dalla radice, poi node tools/test/badge-e2e.js [cartella-anteprime]
const {chromium}=require('playwright');const out=process.argv[2];(async()=>{const b=await chromium.launch();let bad=0;
for(const l of ['it','en','fr','de','es']){const p=await b.newPage({viewport:{width:900,height:1400}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));const reqs=[];p.on('request',r=>{if(!/127\.0\.0\.1|srv\.test|gateway\.sumup/.test(r.url()))reqs.push(r.url())});
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:'{"card_donations_enabled":true}'}));
await p.route('https://srv.test/api/v1/public/donations',r=>r.fulfill({headers:h,body:'{"checkout_id":"co1","reference":"REF1"}'}));
await p.route('https://srv.test/api/v1/public/donations/REF1/status*',r=>r.fulfill({headers:h,body:'{"status":"paid","thanks":{"title":"Grazie!","text":"Testo di prova"}}'}));
await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){setTimeout(function(){o.onResponse('success')},100)}}"}));
await p.goto('http://127.0.0.1:8765/'+(l==='it'?'':l+'/')+'dona/');await p.waitForTimeout(400);
await p.locator('[data-pay]').first().click();await p.click('.ds-frame-go');await p.waitForSelector('.ds-badge',{timeout:6000});
const t0=await p.getAttribute('.ds-badge canvas','aria-label');await p.fill('.ds-badge-name input','Maria Rossi');
const t1=await p.getAttribute('.ds-badge canvas','aria-label');
const [d]=await Promise.all([p.waitForEvent('download'),p.click('.ds-badge button')]);const fn=d.suggestedFilename();
const links=await p.$$eval('.ds-badge-share a',a=>a.map(x=>x.href.slice(0,60)));
const body=await p.innerText('.ds-badge');
const ok=/Maria Rossi/.test(t1)&&!/Maria/.test(t0)&&fn.endsWith('.png')&&links.length===4&&!/€|\d+ ?EUR/.test(body)&&reqs.length===0&&errs.length===0;if(!ok)bad++;
console.log(ok?'OK  ':'FAIL',l,'|',t1.slice(0,50),'|',fn,'| esterni:',reqs.length,'| errori',errs.length);
if(out){await p.locator('.ds-badge').screenshot({path:out+'/badge_'+l+'.png'});}
await p.close()}
await b.close();process.exit(bad?1:0)})()
