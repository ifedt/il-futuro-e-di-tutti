// Pagine di arrivo degli annunci (ACCANTO informativa, associazione, come donare): fascia del consenso presente, nulla verso Google prima del «sì»,
// tag caricato sulla pagina di arrivo (dove l'indirizzo ha ancora il codice del clic), scelta ricordata sulla pagina dei progetti; conteggio di «Copia IBAN».
// Uso: python3 -m http.server 8765 (dalla radice) e poi node tools/test/annunci-arrivo-e2e.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
const ok=(c,n,x)=>{console.log(c?'OK  ':'FALLITA',n,x===undefined?'':x);if(!c)bad++};
const B='http://127.0.0.1:8765';
async function ctx(labelIban){const c=await b.newContext();const g=[];
 await c.route('**/ads-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_ADS={tagId:'AW-1',label:'CARTA',labelIban:'"+labelIban+"'}"}));
 await c.route('https://www.googletagmanager.com/**',r=>{g.push(r.request().frame().url());r.fulfill({contentType:'text/javascript',body:''})});
 await c.route(u=>!/^http:\/\/127\.0\.0\.1:8765|googletagmanager/.test(u.href),r=>r.abort());
 return {c,g}}
for(const pre of ['','/en','/fr','/de','/es'])for(const sub of ['accanto','associazione','come-donare']){
 const {c,g}=await ctx('');const p=await c.newPage();const u=pre+'/sostieni-progetti/annunci/'+sub+'/';
 await p.goto(B+u+'?gclid=PROVA');await p.waitForTimeout(400);
 ok(await p.locator('#ads-consent [data-ask]').isVisible(),u+' fascia visibile');
 ok(g.length===0,u+' nulla verso Google prima del sì',g.length);
 await p.click('#ads-consent [data-yes]');await p.waitForTimeout(400);
 ok(g.length===1&&g[0].includes('gclid=PROVA'),u+' tag caricato sulla pagina con il codice del clic',g[0]);
 ok(await p.locator('#ads-consent [data-ask]').isHidden(),u+' fascia chiusa dopo la scelta');
 await p.goto(B+pre+'/sostieni-progetti/annunci/#accanto');await p.waitForTimeout(400);
 ok(await p.locator('#ads-consent [data-ask]').isHidden()&&g.length===2,u+' scelta ricordata sulla pagina dei progetti',g.length);
 await c.close()}
{ // rifiuto: niente verso Google, nemmeno dopo
 const {c,g}=await ctx('IBAN');const p=await c.newPage();await p.goto(B+'/sostieni-progetti/annunci/accanto/?gclid=PROVA');await p.click('#ads-consent [data-no]');
 await p.goto(B+'/sostieni-progetti/annunci/#bonifico');await p.waitForTimeout(300);await p.click('button[data-copy]');await p.waitForTimeout(200);
 ok(g.length===0&&await p.evaluate(()=>!window.dataLayer),'rifiuto: nulla verso Google, Copia IBAN non contato');await c.close()}
const conv=p=>p.evaluate(()=>(window.dataLayer||[]).map(a=>Array.from(a)).filter(a=>a[0]==='event'&&a[1]==='conversion').map(a=>a[2].send_to));
{ // sì + etichetta presente: Copia IBAN contato una sola volta, senza altri dati
 const {c}=await ctx('IBAN');const p=await c.newPage();await p.goto(B+'/sostieni-progetti/annunci/?gclid=PROVA');await p.click('#ads-consent [data-yes]');
 await p.click('button[data-copy]');await p.click('button[data-copy]');await p.waitForTimeout(200);
 const v=await conv(p);ok(JSON.stringify(v)==='["AW-1/IBAN"]','sì: Copia IBAN contato una volta',JSON.stringify(v));await c.close()}
{ // sì ma etichetta vuota (com'è oggi in ads-config.js): Copia IBAN non contato
 const {c}=await ctx('');const p=await c.newPage();await p.goto(B+'/sostieni-progetti/annunci/?gclid=PROVA');await p.click('#ads-consent [data-yes]');
 await p.click('button[data-copy]');await p.waitForTimeout(200);const v=await conv(p);ok(v.length===0,'etichetta vuota: Copia IBAN non contato',JSON.stringify(v));await c.close()}
await b.close();console.log(bad?'ERRORI: '+bad:'tutte le prove superate');process.exit(bad?1:0)})()
