// Prova del campo flow nella donazione con carta (server e widget SumUp simulati). Avvio: python3 -m http.server 8765 dalla radice, poi node tools/test/flow-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('  FALLITO:',m)}};
async function run(path,cfg,pre){const p=await b.newPage();let posted=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:JSON.stringify(Object.assign({card_donations_enabled:true},cfg))}));
await p.route('https://srv.test/api/v1/public/donations',r=>{posted=r.request().postDataJSON();r.fulfill({headers:h,body:'{"checkout_id":"co1","reference":"REF1","amount":"10","currency":"EUR"}'})});
await p.route('https://srv.test/api/v1/public/donations/REF1/status*',r=>r.fulfill({headers:h,body:'{"status":"paid","thanks":{"title":"Grazie!","text":"x"}}'}));
await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){setTimeout(function(){o.onResponse('success',{})},50)}}"}));
if(pre)await p.addInitScript(pre);
await p.goto('http://127.0.0.1:8765/'+path);await p.waitForTimeout(500);
await p.locator('[data-pay]').first().click();await p.click('.ds-frame-go');await p.waitForTimeout(1200);await p.close();return posted}
const on={donation_flow:true,donation_flows:['general','donorscribe']};
let r;
r=await run('dona/',{});ok(r&&!('flow' in r),'server senza donation_flow: niente flow '+JSON.stringify(r));
r=await run('dona/',{donation_flow:false});ok(r&&!('flow' in r),'donation_flow false: niente flow');
for(const l of ['','en/','fr/','de/','es/']){r=await run(l+'dona/',on);ok(r&&r.flow==='general',l+'dona: general '+JSON.stringify(r));}
r=await run('natale/',on);ok(r&&r.flow==='general','natale: general');
r=await run('software/donorscribe/',on);ok(r&&r.flow==='donorscribe','pagina DonorScribe: donorscribe '+JSON.stringify(r));
r=await run('de/software/donorscribe/',on);ok(r&&r.flow==='donorscribe','pagina DonorScribe de: donorscribe');
r=await run('dona/?da=licenza',on);ok(r&&r.flow==='donorscribe','dona da licenza (?da=licenza): donorscribe');
r=await run('dona/?src=licenza',on);ok(r&&r.flow==='donorscribe','dona da licenza (?src=licenza): donorscribe');
r=await run('dona/',on,"sessionStorage.setItem('ds_lic','1')");ok(r&&r.flow==='donorscribe','dona con ds_lic in sessione: donorscribe');
r=await run('dona/',{donation_flow:true,donation_flows:['donorscribe']});ok(r&&!('flow' in r),'valore non in elenco: niente flow');
r=await run('dona/',{donation_flow:true});ok(r&&r.flow==='general','senza elenco: general');
console.log(bad?'FALLITE '+bad:'tutte le prove passano');await b.close();process.exit(bad?1:0)})()
