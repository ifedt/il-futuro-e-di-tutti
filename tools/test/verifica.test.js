// Prova della verifica: node tools/test/verifica.test.js
const crypto = require('crypto'), assert = require('assert');
const V = require('../../donorscribe-verifica.js');
(async () => {
  // 1) impronta a blocchi = impronta di Node, su dimensioni "di confine"
  for (const n of [0, 1, 55, 56, 63, 64, 65, 119, 120, 1000, 5 * 1024 * 1024 + 7]) {
    const buf = crypto.randomBytes(n), want = crypto.createHash('sha256').update(buf).digest('hex');
    const file = { size: n, slice: (a, b) => ({ arrayBuffer: async () => buf.buffer.slice(buf.byteOffset + a, buf.byteOffset + Math.min(b, n)) }) };
    assert.strictEqual(await V.hashFile(file), want, 'sha256 n=' + n);
    // anche aggiornando a pezzi irregolari
    const s = new V.Sha256(); for (let i = 0; i < n; i += 37) s.update(new Uint8Array(buf.subarray(i, Math.min(n, i + 37))));
    assert.strictEqual(s.hex(), want, 'pezzi n=' + n);
  }
  // 2) firma Ed25519: buona, alterata
  const { publicKey, privateKey } = crypto.generateKeyPairSync('ed25519');
  const raw = publicKey.export({ format: 'der', type: 'spki' }).subarray(-32).toString('base64');
  const man = Buffer.from('{"files":[],"version":"t"}'), sig = crypto.sign(null, man, privateKey).toString('base64');
  global.crypto = crypto.webcrypto; const V2 = require('../../donorscribe-verifica.js');
  assert.strictEqual(await V2.verifySignature(man, sig, raw), 'ok');
  assert.strictEqual(await V2.verifySignature(Buffer.from('{"files":[],"version":"x"}'), sig, raw), 'bad');
  console.log('OK: sha256 e firma verificati');
})().catch(e => { console.error(e); process.exit(1); });
