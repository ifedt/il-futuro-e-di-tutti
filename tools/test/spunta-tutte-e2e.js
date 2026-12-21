// Comando «spunta le dichiarazioni»: spunta le 5 dichiarazioni, non i limiti né l'approvazione specifica; si disattiva se ne togli una.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{console.log((c?'OK   ':'FAIL ')+m);if(!c)bad++};
for(const lang of ['','en/','fr/','de/','es/']){
 const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('http://127.0.0.1:8765/'+lang+'software/donorscribe/richiedi/');
 const D=['nonprof','age_declaration','terms','privacy_ack','territory_ok'];
 const st=async()=>Promise.all(D.map(n=>p.isChecked('input[name='+n+']')));
 ok((await st()).every(x=>!x),lang+' nulla preselezionato');
 await p.check('#chk-all');ok((await st()).every(x=>x),lang+' tutte spuntate');
 ok(!(await p.isChecked('input[name=accept_limits]')),lang+' limiti NON spuntati');
 ok(!(await p.isChecked('input[name=accept_specific]')),lang+' approvazione specifica NON spuntata');
 await p.uncheck('input[name=terms]');ok(!(await p.isChecked('#chk-all')),lang+' comando si toglie se ne togli una');
 await p.check('input[name=terms]');ok(await p.isChecked('#chk-all'),lang+' comando si riattiva');
 await p.uncheck('#chk-all');ok((await st()).every(x=>!x),lang+' tolte tutte');
 ok(errs.length===0,lang+' errori pagina '+errs);await p.close();}
await b.close();console.log(bad?bad+' FALLITE':'tutte le prove superate');process.exit(bad?1:0)})();
