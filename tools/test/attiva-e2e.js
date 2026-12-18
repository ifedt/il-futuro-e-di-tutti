// Prova della pagina «Attiva DonorScribe» (chiave nel frammento, nessuna richiesta di rete con la chiave). Avvio: python3 -m http.server 8765 dalla radice.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
async function run(name,hash,expectKey,lang){const p=await b.newPage();const errs=[],reqs=[],fails=[];p.on('pageerror',e=>errs.push(String(e)));
p.on('request',r=>reqs.push(r.url()));p.on('requestfailed',r=>fails.push(r.url()));
await p.goto('http://127.0.0.1:8765'+(lang?'/'+lang:'')+'/attiva/'+hash);await p.waitForTimeout(1200);
const html=await p.content();const keyShown=await p.isVisible('#att-key')?await p.textContent('#att-key'):null;
const fragLeft=new URL(p.url()).hash;const leak=reqs.concat(fails).some(u=>!u.startsWith('donorscribe://')&&/OMNI-/i.test(decodeURIComponent(u)));
const tried=fails.concat(reqs).some(u=>u.startsWith('donorscribe://attiva?k='+(expectKey||'@@')));
const okNo=await p.isVisible('#att-no');
const good=(keyShown===expectKey)&&!fragLeft&&!leak&&!tried&&!(await p.isVisible("#att-open"))&&(expectKey?!okNo:okNo)&&!errs.length;if(!good)bad++;
console.log(good?'OK  ':'FALLITA',name,'| chiave mostrata:',keyShown,'| frammento rimasto:',fragLeft||'(nessuno)','| chiave in richieste di rete:',leak,'| apertura donorscribe://:',tried,'| avviso senza chiave:',okNo,'| errori pagina',errs);
if(expectKey){await p.click('#att-copy');await p.waitForTimeout(200)}
await p.close()}
await run('valida','#k=OMNI-AB12-CD34-EF56-GH78','OMNI-AB12-CD34-EF56-GH78');
await run('minuscola','#k=omni-ab12-cd34-ef56-gh78','OMNI-AB12-CD34-EF56-GH78');
await run('parametri extra ignorati','#k=OMNI-AB12-CD34-EF56-GH78&x=../../c:/windows','OMNI-AB12-CD34-EF56-GH78');
await run('formato errato','#k=OMNI-AB12-CD34-EF56',null);
await run('percorso nella chiave','#k=OMNI-AB12-CD34-EF56-GH78/../../x',null);
await run('senza chiave','',null);
await run('inglese','#k=OMNI-AB12-CD34-EF56-GH78','OMNI-AB12-CD34-EF56-GH78','en');
console.log(bad?'ERRORI: '+bad:'tutte le prove superate');await b.close();process.exit(bad?1:0)})()
