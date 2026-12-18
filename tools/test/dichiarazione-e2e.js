// Prova della dichiarazione di residenza (Playwright, server simulato): pagina DonorScribe e modulo, 5 lingue, desktop e mobile.
// Avvio: python3 -m http.server 8765 dalla radice del repo, poi node tools/test/dichiarazione-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let fail=0;
const usage=async p=>{if(await p.$('input[name=usage_type]'))await p.check('input[name=usage_type][value=promiscuo]');else for(const n of ['nonprof','accept_limits','accept_specific'])if(await p.isVisible('input[name='+n+']'))await p.check('input[name='+n+']')};   // fino alla v6.4: tipo di uso; dalla v6.5: dichiarazione di uso non professionale e caselle dei limiti
const ok=(c,m)=>{if(!c){fail++;console.log('FALLITO',m)}};
for(const lang of ['','en/','fr/','de/','es/'])for(const vp of [{width:1280,height:900},{width:390,height:800}]){
 const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 // pagina DonorScribe: il pulsante resta spento finche la casella non e spuntata
 await p.goto(`http://127.0.0.1:8765/${lang}software/donorscribe/`);
 const box=p.locator('#ds-terr-ok'),btn=p.locator('#ds-req');
 await box.scrollIntoViewIfNeeded();
 ok(await box.isEnabled(),lang+' casella non cliccabile');
 ok(await btn.getAttribute('aria-disabled')==='true'&&!(await btn.getAttribute('href')),lang+' pulsante attivo senza spunta');
 await box.check();
 ok(!(await btn.getAttribute('aria-disabled'))&&/richiedi/.test(await btn.getAttribute('href')||''),lang+' pulsante non attivo dopo la spunta');
 await box.uncheck();ok(await btn.getAttribute('aria-disabled')==='true',lang+' pulsante non si rispegne');
 // modulo: senza la dichiarazione di residenza non parte nessuna richiesta
 let sent=null;
 await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6',sha256:{it:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',en:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',fr:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',de:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',es:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef'}}};"}));
 await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"allowed_countries":["IT","DE","FR"]}'}));
 await p.route('https://srv.test/api/v1/public/license-requests',r=>{sent=r.request().postDataJSON();r.fulfill({status:200,headers:{'access-control-allow-origin':'*','content-type':'application/json'},body:'{"status":"verification_sent"}'})});
 await p.goto(`http://127.0.0.1:8765/${lang}software/donorscribe/richiedi/`);await p.waitForTimeout(300);
 await p.fill('#first','Anna');await p.fill('#last','Verdi');await p.selectOption('#country','IT');await p.fill('#email','a@ex.it');
 for(const n of ['age_declaration','terms','privacy_ack'])await p.check('input[name='+n+']');
 await usage(p);
 const t=p.locator('input[name=territory_ok]');ok(await t.isEnabled(),lang+' casella del modulo non cliccabile');
 await p.click('button[type=submit]');await p.waitForTimeout(400);
 ok(sent===null,lang+' richiesta inviata SENZA dichiarazione di residenza');ok(await p.isVisible('#err-decl'),lang+' nessun errore mostrato');
 await t.check();await p.click('button[type=submit]');await p.waitForTimeout(600);
 ok(sent&&sent.territory_ok===true,lang+' richiesta non inviata dopo la spunta');
 ok(errs.length===0,lang+' errori pagina '+errs);
 console.log(lang||'it/',vp.width,'ok');await p.close()}
await b.close();console.log(fail?fail+' FALLITI':'tutte le prove superate');process.exit(fail?1:0)})()
