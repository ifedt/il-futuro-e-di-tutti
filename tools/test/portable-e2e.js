// Prova del download della versione portatile (server simulato): la richiesta porta variant=portable, con gettone o con chiave. Avvio: python3 -m http.server 8765 dalla radice.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;const ck=(n,c)=>{console.log(c?'OK  ':'FAIL',n);if(!c)bad++};
async function run(lang,mode,ok){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let body=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:'{"card_donations_enabled":false}'}));
await p.route('https://srv.test/api/v1/public/downloads',r=>{body=r.request().postDataJSON();r.fulfill(ok?{headers:h,body:'{"url":"https://download.test/file","expires_in":300}'}:{status:(ok===0?503:410),headers:h,body:'{}'})});
await p.route('https://download.test/**',r=>r.fulfill({body:'x'}));
await p.goto('http://127.0.0.1:8765/'+(lang?lang+'/':'')+'software/donorscribe/scarica/'+(mode==='token'?'#t=abcdefghijklmnop1234':''));await p.waitForTimeout(400);
if(mode==='key'){await p.fill('#dl-key','OMNI-AB12-CD34-EF56-GH78')}
ck(lang+' '+mode+' blocco portatile visibile',await p.isVisible('#dl-portable'));
await p.click('#dl-pbtn');await p.waitForTimeout(600);
ck(lang+' '+mode+' richiesta variant=portable '+JSON.stringify(body),body&&body.variant==='portable'&&(mode==='token'?body.token:body.key));
ck(lang+' '+mode+' errore '+(ok?'assente':'visibile'),(await p.isVisible('#dl-perr'))===!ok);ck('errori pagina '+errs.length,errs.length===0);await p.close()}
for(const l of ['','en','fr','de','es']){await run(l,'token',true)}
await run('','key',true);await run('','token',false);await run('','token',0);
const p=await b.newPage();await p.goto('http://127.0.0.1:8765/software/donorscribe/scarica/');await p.click('#dl-pbtn');ck('senza chiave valida la portatile non parte e chiede la chiave',await p.isVisible('#dl-keyerr'));
await b.close();console.log(bad?'FALLITE '+bad:'tutte le prove superate');process.exit(bad?1:0)})()
