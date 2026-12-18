// Un solo clic = una sola richiesta. Il modulo non deve inviare più volte (clic ripetuti, Invio + clic) e deve riattivarsi dopo un errore.
// Avvio: python3 -m http.server 8765 dalla radice del repo, poi node tools/test/doppio-invio-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const lang of ['','en/','fr/','de/','es/']){
 for(const mode of ['ok','500']){
  const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));let n=0;
  await p.route('**/modulo-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6',sha256:{it:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',en:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',fr:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',de:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef',es:'0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef'}}};"}));
  await p.route('https://srv.test/api/v1/public/config',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"allowed_countries":["IT","DE","FR"]}'}));
  await p.route('https://srv.test/api/v1/public/license-requests',async r=>{n++;await new Promise(x=>setTimeout(x,700));
   const h={'access-control-allow-origin':'*','content-type':'application/json'};
   if(mode==='500')r.fulfill({status:500,headers:h,body:'{}'});else r.fulfill({status:200,headers:h,body:'{"status":"verification_sent"}'})});
  await p.goto('http://127.0.0.1:8765/'+lang+'software/donorscribe/richiedi/');
  await p.fill('#first','Anna');await p.fill('#last','Verdi');await p.selectOption('#country','IT');await p.fill('#email','a@ex.it');
  for(const x of ['age_declaration','terms','privacy_ack','territory_ok'])await p.check('input[name='+x+']');
  const u=await p.$('input[name=usage_type][value=personale]');if(u)await u.check();
  const btn=p.locator('button[type=submit]');
  await btn.click();await btn.click({force:true,timeout:500}).catch(()=>{});await p.keyboard.press('Enter').catch(()=>{});
  await p.waitForTimeout(150);const dis=await btn.isDisabled().catch(()=>null);
  await p.waitForTimeout(1200);
  const re=mode==='500'?await btn.isEnabled():null;
  if(n!==1||dis!==true||(mode==='500'&&re!==true)){bad++;console.log('KO',lang||'it/',mode,'richieste',n,'disattivato durante invio',dis,'riattivato dopo errore',re,errs)}
  else console.log('OK',lang||'it/',mode,'richieste',n,'disattivato',dis,'riattivato dopo errore',re);
  await p.close()}}
await b.close();console.log(bad?'FALLITE '+bad:'tutte le prove superate');process.exit(bad?1:0)})()
