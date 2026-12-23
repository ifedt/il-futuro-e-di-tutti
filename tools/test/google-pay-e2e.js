// Prova di Google Pay nelle donazioni con carta (server e widget SumUp simulati). Avvio: python3 -m http.server 8765 dalla radice, poi node tools/test/google-pay-e2e.js
// Controlla: senza merchantId (o con uno non valido) il widget riceve le stesse opzioni di prima; con merchantId riceve googlePay; progetto, ringraziamento e conteggio non cambiano.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
const ok=(c,m)=>{if(!c){bad++;console.log('  FALLITO:',m)}};
async function run(page,gp,cfgExtra){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let posted=null,paid=0;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'"+(gp===undefined?'':",googlePay:"+JSON.stringify(gp))+"}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:JSON.stringify({card_donations_enabled:true,donation_project:true,donation_projects:['P1','P2','P3','P4','P5']})}));
await p.route('https://srv.test/api/v1/public/donations',r=>{posted=r.request().postDataJSON();r.fulfill({headers:h,body:'{"checkout_id":"co1","reference":"REF1","amount":"20","currency":"EUR"}'})});
await p.route('https://srv.test/api/v1/public/donations/REF1/status*',r=>r.fulfill({headers:h,body:'{"status":"paid","thanks":{"title":"Grazie!","text":"Testo di prova"}}'}));
await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){window.__m=JSON.parse(JSON.stringify(o,function(k,v){return typeof v==='function'?'fn':v}));window.__o=o;setTimeout(function(){o.onResponse('success',{})},50)}}"}));
await p.goto('http://127.0.0.1:8765/'+page);await p.waitForTimeout(500);
await p.evaluate(()=>document.addEventListener('ds:donation-paid',()=>{window.__paid=(window.__paid||0)+1}));
if(page.includes('sostieni-progetti')){await p.click('#genitori .spx-tile >> nth=0');await p.click('#genitori [data-sp-go]')}else{await p.locator('[data-pay]').first().click()}
await p.click('.ds-frame-go');await p.waitForTimeout(1500);
const m=await p.evaluate(()=>window.__m),pd=await p.evaluate(()=>window.__paid||0),txt=await p.innerText('#ds-pay');
await p.close();return {m,posted,pd,txt,errs}}
for(const page of ['dona/','de/dona/','sostieni-progetti/','en/sostieni-progetti/']){
 const a=await run(page,undefined),c=await run(page,{merchantId:'',merchantName:'X'}),d=await run(page,{merchantId:'<script>',merchantName:'X'}),e=await run(page,{merchantId:'BCR2DN4TXYZ12345',merchantName:'Il Futuro è di Tutti APS-ETS'});
 ok(a.m&&!('googlePay' in a.m),page+' senza config: niente googlePay');ok(c.m&&!('googlePay' in c.m),page+' merchantId vuoto: niente googlePay');ok(d.m&&!('googlePay' in d.m),page+' merchantId non valido: niente googlePay');
 ok(e.m&&e.m.googlePay&&e.m.googlePay.merchantId==='BCR2DN4TXYZ12345'&&e.m.googlePay.merchantName==='Il Futuro è di Tutti APS-ETS',page+' con merchantId: googlePay passato');
 for(const [n,r] of [['senza',a],['con',e]]){ok(r.m&&r.m.checkoutId==='co1'&&r.m.currency==='EUR'&&r.m.showEmail===true,page+' '+n+': opzioni di base uguali');ok(r.pd===1,page+' '+n+': conteggio (ds:donation-paid) '+r.pd);ok(/Grazie!/.test(r.txt),page+' '+n+': ringraziamento');ok(r.errs.length===0,page+' '+n+': errori pagina '+r.errs)}
 if(page.includes('sostieni-progetti'))ok(a.posted&&e.posted&&a.posted.project==='P1'&&e.posted.project==='P1',page+': progetto inviato '+JSON.stringify(e.posted));
 ok(JSON.stringify(a.posted)===JSON.stringify(e.posted),page+': il corpo inviato al server è identico con e senza Google Pay');
 console.log(page,'ok');}
console.log(bad?'FALLITE '+bad:'tutte le prove passano');await b.close();process.exit(bad?1:0)})()
