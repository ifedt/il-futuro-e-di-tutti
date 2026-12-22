// Verifica file: voce separata file_portatile del manifest firmato (e compatibilità con l'elenco attuale). Avvio: node tools/test/verifica-portatile.test.js
const crypto=require('crypto');const V=require('../../donorscribe-verifica.js');
const {publicKey,privateKey}=crypto.generateKeyPairSync('ed25519');
const pub=publicKey.export({type:'spki',format:'der'}).slice(-32).toString('base64');
const hashOf=b=>crypto.createHash('sha256').update(b).digest('hex');
const inst=Buffer.from('installer'),port=Buffer.from('portable');
function mk(m){const b=Buffer.from(JSON.stringify(m));return {b,sig:crypto.sign(null,b,privateKey).toString('base64')}}
async function t(man,file,name){const {b,sig}=mk(man);
 global.fetch=async u=>({ok:true,arrayBuffer:async()=>b.buffer.slice(b.byteOffset,b.byteOffset+b.length),text:async()=>sig});
 const f={size:file.length,slice:(a,e)=>({arrayBuffer:async()=>file.buffer.slice(file.byteOffset+a,file.byteOffset+Math.min(e,file.length))})};
 const r=await V.check(f,{manifestUrl:'m',sigUrl:'s',publicKey:pub});console.log(name,r.status,r.name||'')}
(async()=>{
const cur={file:'DonorScribe_Setup.exe',sha256:hashOf(inst),versione:'6.5.4',dimensione_byte:9};
const nuovo=Object.assign({},cur,{file_portatile:{file:'DonorScribe_Portable.zip',sha256:hashOf(port),dimensione_byte:8}});
await t(cur,inst,'attuale+installer');await t(cur,port,'attuale+portatile(atteso bad)');
await t(nuovo,inst,'nuovo+installer');await t(nuovo,port,'nuovo+portatile');await t(nuovo,Buffer.from('x'),'nuovo+altro(atteso bad)')})()
