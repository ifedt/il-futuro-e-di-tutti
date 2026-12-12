// Prova del modulo con server simulato (Playwright). Avvio: python3 -m http.server 8765 dalla radice del repo, poi node tools/test/modulo-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
async function run(mode){
const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let sent=null;
await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6',sha256:{it:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',en:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef'}}}"}));
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"allowed_countries":["IT","DE","FR"]}'}));
await p.route('https://srv.test/api/v1/public/license-requests',r=>{sent=r.request().postDataJSON();
 const h={'access-control-allow-origin':'*','content-type':'application/json'};
 if(mode==='tg')r.fulfill({status:200,headers:h,body:'{"status":"telegram_link","telegram_link":"https://t.me/donorscribe_licenza_bot?start=abc"}'});
 else if(mode==='403')r.fulfill({status:403,headers:h,body:'{"detail":{"code":"territory_excluded","message":"Messaggio dal server"}}'});
 else r.fulfill({status:200,headers:h,body:'{"status":"verification_sent"}'})});
await p.goto('http://127.0.0.1:8765/software/donorscribe/richiedi/');
await p.fill('#first','Anna');await p.fill('#last','Verdi');await p.selectOption('#country','IT');
await p.check('input[value='+(mode==='tg'?'telegram':'email')+']');if(mode!=='tg')await p.fill('#email','a@ex.it');
for(const n of ['age_declaration','terms','privacy_ack','territory_ok','fundraising'])await p.check('input[name='+n+']');
if(mode==='nousage'){await p.click('button[type=submit]');console.log('senza usage: errore',await p.isVisible('#err-usage'),'inviato',sent);await p.close();return}
await p.check('input[name=usage_type][value=promiscuo]');await p.click('button[type=submit]');await p.waitForSelector('#modulo-out:not([hidden])');await p.waitForTimeout(300);
console.log(mode,JSON.stringify(sent),'\n ->',(await p.textContent('#modulo-out')).slice(0,120),await p.$$eval('#modulo-out a',a=>a.map(x=>x.href)),errs);await p.close()}
for(const m of ['nousage','email','tg','403'])await run(m);
const p=await b.newPage();await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6',sha256:{it:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',en:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef'}}}"}));
await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"allowed_countries":["IT","DE","FR"]}'}));
await p.goto('http://127.0.0.1:8765/software/donorscribe/richiedi/');await p.waitForTimeout(300);await p.selectOption('#country','KP');console.log('KP escluso da server:',await p.isVisible('#terr-block'));
await b.close()})()
