// «Controlla il file scaricato»: il link porta alla pagina di verifica della stessa lingua e la verifica funziona nel browser.
// 1) elenco e firma VERI del sito (installer attuale) + un file qualsiasi -> «non corrisponde»
// 2) elenco firmato con una chiave di prova che contiene l'impronta del file -> «file corretto»; con firma alterata -> errore
const {chromium}=require('playwright'),crypto=require('crypto');
(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{console.log((c?'OK   ':'FAIL ')+m);if(!c)bad++};
const {publicKey,privateKey}=crypto.generateKeyPairSync('ed25519');const raw=publicKey.export({format:'der',type:'spki'}).subarray(-32).toString('base64');
const content=Buffer.from('contenuto-di-prova-installer');const sha=crypto.createHash('sha256').update(content).digest('hex');
const man=Buffer.from(JSON.stringify({file:'DonorScribe_Setup.exe',sha256:sha,versione:'6.5.2',dimensione_byte:content.length}));const sig=crypto.sign(null,man,privateKey).toString('base64');
const L={'':'Controlla il file scaricato','en/':'Check your downloaded file','fr/':'Vérifier le fichier téléchargé','de/':'Heruntergeladene Datei prüfen','es/':'Comprueba el archivo descargado'};
for(const lang of Object.keys(L)){
 for(const from of ['software/donorscribe/','software/donorscribe/scarica/']){
  const p=await b.newPage();await p.goto('http://127.0.0.1:8765/'+lang+from);
  const links=await p.$$eval('a',(as,t)=>as.filter(a=>a.textContent.trim()===t).map(a=>a.getAttribute('href')),L[lang]);
  const want='/'+lang+'software/donorscribe/verifica/';
  ok(links.length>0&&links.every(h=>h===want),lang+from+' link -> '+want+' ('+links.length+')');
  await p.click('a[href="'+want+'"] >> nth=0');await p.waitForURL('**/verifica/');ok(await p.isVisible('#v-file',{timeout:3000}).catch(()=>false)||(await p.$('#v-file'))!==null,lang+from+' pagina di verifica aperta');await p.close();}
 // 1) file qualsiasi con elenco vero
 let p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('http://127.0.0.1:8765/'+lang+'software/donorscribe/verifica/');
 await p.setInputFiles('#v-file',{name:'x.exe',mimeType:'application/octet-stream',buffer:Buffer.from('altro file')});
 await p.waitForSelector('#v-out.v-bad',{timeout:8000}).then(()=>ok(true,lang+' file diverso: non corrisponde'),()=>ok(false,lang+' file diverso: esito atteso v-bad'));await p.close();
 // 2) elenco di prova firmato
 for(const mode of ['good','badsig']){
  p=await b.newPage();
  await p.route('**/verifica-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.DS_VERIFICA={manifestUrl:'/m.json',sigUrl:'/m.sig',publicKey:'"+raw+"'}"}));
  await p.route('**/m.json',r=>r.fulfill({body:man}));await p.route('**/m.sig',r=>r.fulfill({body:mode==='good'?sig:Buffer.alloc(64,1).toString('base64')}));
  await p.goto('http://127.0.0.1:8765/'+lang+'software/donorscribe/verifica/');
  await p.setInputFiles('#v-file',{name:'DonorScribe_Setup.exe',mimeType:'application/octet-stream',buffer:content});
  await p.waitForSelector('#v-out.v-ok, #v-out.v-bad, #v-out.v-warn',{timeout:8000}).catch(()=>{});
  const cls=await p.getAttribute('#v-out','class');
  ok(mode==='good'?/v-ok/.test(cls):/v-bad/.test(cls),lang+' elenco firmato '+mode+' -> '+cls);await p.close();}
}
await b.close();console.log(bad?bad+' FALLITE':'tutte le prove superate');process.exit(bad?1:0)})();
