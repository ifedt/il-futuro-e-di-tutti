// Prova della pagina /badge/ (link dell'email di ringraziamento). Avvio: python3 -m http.server 8765 dalla radice, poi node tools/test/badge-pagina-e2e.js [cartella-anteprime]
const {chromium}=require('playwright');const out=process.argv[2];(async()=>{const b=await chromium.launch();let bad=0;
for(const l of ['it','en','fr','de','es']){const p=await b.newPage({viewport:{width:1000,height:1400}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));const ext=[];p.on('request',r=>{if(!/127\.0\.0\.1/.test(r.url()))ext.push(r.url())});
await p.goto('http://127.0.0.1:8765/'+(l==='it'?'':l+'/')+'badge/');await p.waitForSelector('.ds-badge canvas',{timeout:5000});
await p.fill('.ds-badge-name input','Anna');const [d]=await Promise.all([p.waitForEvent('download'),p.click('.ds-badge button')]);
const links=await p.$$eval('.ds-badge-share a',a=>a.map(x=>x.href));const ok=d.suggestedFilename().endsWith('.png')&&links.length===4&&links[0].includes('src%3Dbadge')||links[0].includes('src=badge');
const good=ok&&errs.length===0&&ext.length===0&&(await p.locator('.ds-badge h3').count())===0;if(!good)bad++;console.log(good?'OK  ':'FAIL',l,links.length,'esterni',ext.length,'errori',errs.length);
if(out&&l==='it')await p.screenshot({path:out+'/pagina_badge_it.png'});await p.close()}
await b.close();process.exit(bad?1:0)})()
