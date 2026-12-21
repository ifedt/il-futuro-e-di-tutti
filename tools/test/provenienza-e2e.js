// Etichetta di provenienza (?src=): inviata solo se il server dichiara donation_source:true
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
async function run(flag,url,expectSrc,name){const p=await b.newPage();let posted=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:JSON.stringify(flag===null?{card_donations_enabled:true}:{card_donations_enabled:true,donation_source:flag})}));
await p.route('https://srv.test/api/v1/public/donations',r=>{if(r.request().method()==='OPTIONS')return r.fulfill({headers:{...h,'access-control-allow-headers':'*'},body:''});posted=r.request().postDataJSON();r.fulfill({headers:h,body:'{"checkout_id":"co1","reference":"R"}'})});
await p.route('https://gateway.sumup.com/**',r=>r.fulfill({contentType:'text/javascript',body:"window.SumUpCard={mount:function(o){}}"}));
await p.goto('http://127.0.0.1:8765'+url);await p.waitForTimeout(500);
if(url.indexOf('/natale/')>=0&&url.indexOf('src=')<0){}
await p.click('#carta [data-pay="20"]');await p.click('.ds-frame-go');await p.waitForTimeout(700);
const good=JSON.stringify(posted)===JSON.stringify(expectSrc);console.log(good?'OK  ':'FALLITA',name,JSON.stringify(posted));if(!good)bad++;await p.close()}
await run(true,'/natale/?src=intervista',{amount:'20',lang:'it',source:'intervista'},'server accetta: etichetta inviata');
await run(false,'/natale/?src=youtube',{amount:'20',lang:'it'},'server non dichiara il supporto: niente etichetta');
await run(null,'/natale/?src=qr',{amount:'20',lang:'it'},'config senza il campo: niente etichetta');
await run(true,'/natale/?src=<script>',{amount:'20',lang:'it'},'etichetta non valida: scartata');
await run(true,'/natale/?src=licenza',{amount:'20',lang:'it'},'src=licenza non è un\'etichetta');
await run(true,'/natale/',{amount:'20',lang:'it'},'nessuna etichetta');
await b.close();console.log(bad?'ERRORI: '+bad:'tutte le prove superate');process.exit(bad?1:0)})()
