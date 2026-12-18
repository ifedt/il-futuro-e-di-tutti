// Prova del download con chiave di licenza: da /scarica/ (campo chiave) e da /attiva/#k=... (pulsante). Server simulato.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
async function run(name,path,act,ok){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));const bodies=[];
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:'{"card_donations_enabled":false}'}));
await p.route('https://srv.test/api/v1/public/downloads',r=>{if(r.request().method()==='OPTIONS')return r.fulfill({headers:{...h,'access-control-allow-headers':'*'},body:''});bodies.push(r.request().postDataJSON());r.fulfill(ok?{headers:h,body:'{"url":"https://download.test/file","expires_in":60}'}:{status:404,headers:h,body:'{}'})});
let nav=false;await p.route('https://download.test/**',r=>{nav=true;r.fulfill({body:'x'})});
await p.goto('http://127.0.0.1:8765'+path);await p.waitForTimeout(300);await act(p);await p.waitForTimeout(700);
const errVisible=await p.isVisible('#dl-keyerr')||await p.isVisible('#att-dlerr');
const good=errs.length===0&&(ok?(nav&&bodies.length===1&&bodies[0].key==='OMNI-AB12-CD34-EF56-GH78'&&!errVisible):(!nav&&errVisible));
console.log(good?'OK  ':'FALLITA',name,JSON.stringify(bodies),'download:',nav,'errore visibile:',errVisible,errs);if(!good)bad++;await p.close()}
const fill=async p=>{await p.fill('#dl-key','omni-ab12-cd34-ef56-gh78');await p.click('#dl-keybtn')};
const click=async p=>{await p.click('#att-dl')};
for(const l of ['','/en','/fr','/de','/es']){
 await run('scarica chiave ok '+(l||'it'),l+'/software/donorscribe/scarica/',fill,true);
 await run('scarica chiave errata '+(l||'it'),l+'/software/donorscribe/scarica/',fill,false);
 await run('attiva scarica ok '+(l||'it'),l+'/attiva/#k=OMNI-AB12-CD34-EF56-GH78',click,true);
 await run('attiva scarica errore '+(l||'it'),l+'/attiva/#k=OMNI-AB12-CD34-EF56-GH78',click,false)}
await b.close();console.log(bad?'ERRORI: '+bad:'tutte le prove superate');process.exit(bad?1:0)})()
