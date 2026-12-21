// Prova di Dona e Natale (percorso del donatore): importi 10/20/50/100, 20 consigliato, riquadro DonorScribe nascosto salvo ?src=licenza, causale generica, pagamento 10 e 20 €.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
const ok=(c,m)=>{console.log(c?'OK  ':'FALLITA',m);if(!c)bad++};
for(const l of ['','/en','/fr','/de','/es']){
 for(const pg of ['/dona/','/natale/']){
  const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let posted=[];
  await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
  const h={'access-control-allow-origin':'*','content-type':'application/json'};
  await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:'{"card_donations_enabled":true}'}));
  await p.route('https://srv.test/api/v1/public/donations',r=>{if(r.request().method()==='OPTIONS')return r.fulfill({headers:{...h,'access-control-allow-headers':'*'},body:''});posted.push(r.request().postDataJSON());r.fulfill({headers:h,body:'{"checkout_id":"co1","reference":"REF1"}'})});
  await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){window.__m=o}}"}));
  await p.goto('http://127.0.0.1:8765'+l+pg);await p.waitForTimeout(400);
  const amts=await p.$$eval('.donation-grid:not(.ds-more) [data-pay]',els=>els.slice(0,4).map(e=>e.getAttribute('data-pay')));
  const first4=await p.$$eval('#carta .donation-grid',gs=>[...gs[0].querySelectorAll('[data-pay]')].map(e=>e.getAttribute('data-pay')));
  const feat=await p.$$eval('#carta .donation-card.featured [data-pay]',e=>e.map(x=>x.getAttribute('data-pay')));
  const lic=pg==='/dona/'?await p.isVisible('#hai-richiesto'):false;
  const html=await p.content();
  const n='['+(l||'it')+pg+']';
  ok(JSON.stringify(first4)==='["10","20","50","100"]',n+' importi '+first4);
  ok(JSON.stringify(feat)==='["20"]',n+' consigliato '+feat);
  ok(!/>39<\/p>|data-pay="39"/.test(html),n+' niente 39 nel percorso donatore');
  ok(!/Erogazione liberale DonorScribe|DonorScribe donation/i.test(html.replace(/<a[^>]*>.*?<\/a>/g,'')),n+' causale generica');
  if(pg==='/dona/')ok(!lic,n+' riquadro DonorScribe nascosto');
  await p.click('#carta [data-pay="10"]');await p.click('.ds-frame-go');await p.waitForTimeout(700);
  await p.goto('http://127.0.0.1:8765'+l+pg);await p.waitForTimeout(300);await p.click('#carta [data-pay="20"]');await p.click('.ds-frame-go');await p.waitForTimeout(700);
  ok(posted.length===2&&posted[0].amount==='10'&&posted[1].amount==='20',n+' pagamenti '+JSON.stringify(posted.map(x=>x.amount)));
  ok(errs.length===0,n+' errori pagina '+errs);
  if(pg==='/dona/'){await p.goto('http://127.0.0.1:8765'+l+pg+'?src=licenza');await p.waitForTimeout(300);ok(await p.isVisible('#hai-richiesto'),n+' riquadro visibile con ?src=licenza')}
  await p.close()}}
// percorso DonorScribe: invariato (39 consigliato)
const p=await b.newPage();await p.goto('http://127.0.0.1:8765/software/donorscribe/scarica/');const a=await p.$$eval('#carta .donation-grid [data-pay]',e=>e.slice(0,4).map(x=>x.getAttribute('data-pay')));ok(a[0]==='39',"percorso DonorScribe invariato "+a);
await b.close();console.log(bad?'ERRORI: '+bad:'tutte le prove superate');process.exit(bad?1:0)})()
