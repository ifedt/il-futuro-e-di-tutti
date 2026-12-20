// Prova del modulo con server simulato (Playwright). Avvio: python3 -m http.server 8765 dalla radice del repo, poi node tools/test/modulo-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const usage=async p=>{if(await p.$('input[name=usage_type]'))await p.check('input[name=usage_type][value=promiscuo]');else for(const n of ['nonprof','accept_limits','accept_specific'])if(await p.isVisible('input[name='+n+']'))await p.check('input[name='+n+']')};   // fino alla v6.4: tipo di uso; dalla v6.5: dichiarazione di uso non professionale e caselle dei limiti
async function run(mode){
const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let sent=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6',sha256:{it:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',en:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef'}}}"}));
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"allowed_countries":["IT","DE","FR"]}'}));
await p.route('https://srv.test/api/v1/public/license-requests',r=>{sent=r.request().postDataJSON();
 const h={'access-control-allow-origin':'*','content-type':'application/json'};
 if(mode==='403')r.fulfill({status:403,headers:h,body:'{"detail":{"code":"territory_excluded","message":"Messaggio dal server"}}'});
 else r.fulfill({status:200,headers:h,body:'{"status":"verification_sent"}'})});
await p.goto('http://127.0.0.1:8765/software/donorscribe/richiedi/');
await p.fill('#first','Anna');await p.fill('#last','Verdi');await p.selectOption('#country','IT');
await p.fill('#email','a@ex.it');
await p.evaluate(()=>{const d=document.getElementById('row-optional');if(d)d.open=true});
for(const n of ['age_declaration','terms','privacy_ack','territory_ok','fundraising'])await p.check('input[name='+n+']');
if(mode==='nousage'){if(!await p.$('input[name=usage_type]')){console.log('v6.5: nessuna scelta del tipo di uso, prova saltata');await p.close();return}await p.click('button[type=submit]');console.log('senza usage: errore',await p.isVisible('#err-usage'),'inviato',sent);await p.close();return}
await usage(p);await p.click('button[type=submit]');await p.waitForSelector('#modulo-out:not([hidden])');await p.waitForTimeout(300);
console.log(mode,JSON.stringify(sent),'\n ->',(await p.textContent('#modulo-out')).slice(0,120),await p.$$eval('#modulo-out a',a=>a.map(x=>x.href)),errs);await p.close()}
for(const m of ['nousage','email','403'])await run(m);
const p=await b.newPage();await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6',sha256:{it:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',en:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef'}}}"}));
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"allowed_countries":["IT","DE","FR"]}'}));
await p.goto('http://127.0.0.1:8765/software/donorscribe/richiedi/');await p.waitForTimeout(300);await p.selectOption('#country','KP');console.log('KP escluso da server:',await p.isVisible('#terr-block'));
await b.close()})()

