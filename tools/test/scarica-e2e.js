// Prova della pagina di download (gettone nel frammento, server simulato). Avvio: python3 -m http.server 8765 dalla radice.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
async function run(hash,ok){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let body=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}"}));
const h={'access-control-allow-origin':'*','content-type':'application/json'};
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({headers:h,body:'{"card_donations_enabled":false}'}));
await p.route('https://srv.test/api/v1/public/downloads',r=>{body=r.request().postDataJSON();r.fulfill(ok?{headers:h,body:'{"url":"https://download.test/file","expires_in":300}'}:{status:410,headers:h,body:'{}'})});
await p.route('https://download.test/**',r=>r.fulfill({body:'x'}));
await p.goto('http://127.0.0.1:8765/software/donorscribe/scarica/'+hash);await p.waitForTimeout(400);
const html=await p.content();console.log(hash||'(senza gettone)','| url dopo:',new URL(p.url()).hash||'(nessun frammento)','| pulsante visibile:',await p.isVisible('#dl-btn'),'| avviso registrazione:',await p.isVisible('#dl-need'),'| link fissi nell\'HTML:',/download\.test|drive\.google|github\.com\/ifedt\/donorscribe/.test(html));
if(await p.isVisible('#dl-btn')){await p.click('#dl-btn');await p.waitForTimeout(600);console.log('  richiesta',JSON.stringify(body),'| errore visibile:',await p.isVisible('#dl-err'),'| url:',p.url().slice(0,40))}
console.log('  errori pagina',errs);await p.close()}
await run('',true);await run('#t=abcdefghijklmnop1234',true);await run('#t=abcdefghijklmnop1234',false);await b.close()})()
