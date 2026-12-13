// Prova del formato dell'elenco firmato prodotto dal PC (un solo file, sha256 al livello principale), con chiavi generate al momento.
const crypto=require('crypto'),fs=require('fs');
const V=require(require('path').join(__dirname,'../../donorscribe-verifica.js'));
(async()=>{
 const file=new Blob([Buffer.from('prova installer')]); const hash=crypto.createHash('sha256').update('prova installer').digest('hex');
 const {publicKey,privateKey}=crypto.generateKeyPairSync('ed25519');
 const man=Buffer.from(JSON.stringify({dimensione_byte:15,file:'DonorScribe_Setup.exe',sha256:hash,versione:'3.87.0'}));
 const sig=crypto.sign(null,man,privateKey).toString('base64');
 const pub=publicKey.export({type:'spki',format:'der'}).slice(-32).toString('base64');
 global.fetch=async(u)=>({ok:true,arrayBuffer:async()=>new Uint8Array(man).buffer,text:async()=>sig});
 try{const r=await V.check(file,{manifestUrl:'m',sigUrl:'sig',publicKey:pub},()=>{});console.log(r)}catch(e){console.log('err',e.message)}
})()
