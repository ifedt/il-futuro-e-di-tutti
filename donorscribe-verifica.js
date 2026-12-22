/* DonorScribe — verifica del file scaricato. Codice aperto e leggibile, nessuna libreria esterna.
   Il file NON viene caricato: l'impronta (SHA-256) è calcolata nel browser, a blocchi, così funziona anche con file grandi.
   L'impronta si confronta con l'elenco ufficiale (manifest) letto da GitHub; l'elenco è firmato (Ed25519, Web Crypto)
   e la chiave pubblica è incorporata nella configurazione (verifica-config.js). */
(function (root) {
  'use strict';
  var K = new Uint32Array([
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]);

  function Sha256() {
    this.h = new Uint32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]);
    this.buf = new Uint8Array(64); this.n = 0; this.total = 0; this.w = new Uint32Array(64);
  }
  Sha256.prototype._block = function (b, o) {
    var w = this.w, h = this.h, i, t1, t2;
    for (i = 0; i < 16; i++, o += 4) w[i] = (b[o] << 24) | (b[o+1] << 16) | (b[o+2] << 8) | b[o+3];
    for (i = 16; i < 64; i++) {
      var a = w[i-15], c = w[i-2];
      w[i] = (w[i-16] + (((a>>>7)|(a<<25)) ^ ((a>>>18)|(a<<14)) ^ (a>>>3)) + w[i-7] + (((c>>>17)|(c<<15)) ^ ((c>>>19)|(c<<13)) ^ (c>>>10))) | 0;
    }
    var A=h[0],B=h[1],C=h[2],D=h[3],E=h[4],F=h[5],G=h[6],H=h[7];
    for (i = 0; i < 64; i++) {
      t1 = (H + (((E>>>6)|(E<<26)) ^ ((E>>>11)|(E<<21)) ^ ((E>>>25)|(E<<7))) + ((E&F) ^ (~E&G)) + K[i] + w[i]) | 0;
      t2 = ((((A>>>2)|(A<<30)) ^ ((A>>>13)|(A<<19)) ^ ((A>>>22)|(A<<10))) + ((A&B) ^ (A&C) ^ (B&C))) | 0;
      H=G; G=F; F=E; E=(D+t1)|0; D=C; C=B; B=A; A=(t1+t2)|0;
    }
    h[0]=(h[0]+A)|0; h[1]=(h[1]+B)|0; h[2]=(h[2]+C)|0; h[3]=(h[3]+D)|0; h[4]=(h[4]+E)|0; h[5]=(h[5]+F)|0; h[6]=(h[6]+G)|0; h[7]=(h[7]+H)|0;
  };
  Sha256.prototype.update = function (data) {
    var i = 0, len = data.length;
    this.total += len;
    if (this.n) {
      while (i < len && this.n < 64) this.buf[this.n++] = data[i++];
      if (this.n === 64) { this._block(this.buf, 0); this.n = 0; }
    }
    for (; i + 64 <= len; i += 64) this._block(data, i);
    while (i < len) this.buf[this.n++] = data[i++];
    return this;
  };
  Sha256.prototype.hex = function () {
    var bits = this.total * 8, pad = new Uint8Array(((this.n < 56) ? 56 : 120) - this.n + 8), i;
    pad[0] = 0x80;
    var hi = Math.floor(bits / 4294967296), lo = bits >>> 0, e = pad.length;
    pad[e-8]=hi>>>24; pad[e-7]=hi>>>16; pad[e-6]=hi>>>8; pad[e-5]=hi; pad[e-4]=lo>>>24; pad[e-3]=lo>>>16; pad[e-2]=lo>>>8; pad[e-1]=lo;
    var total = this.total; this.update(pad); this.total = total;
    var out = '';
    for (i = 0; i < 8; i++) out += ('00000000' + (this.h[i] >>> 0).toString(16)).slice(-8);
    return out;
  };

  function b64(s) { var bin = atob(s.trim()), a = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i); return a; }

  // Impronta di un file, a blocchi da 4 MB. onProgress(0..1).
  function hashFile(file, onProgress) {
    var CH = 4 * 1024 * 1024, sha = new Sha256(), off = 0;
    function next() {
      if (off >= file.size) return Promise.resolve(sha.hex());
      return file.slice(off, off + CH).arrayBuffer().then(function (ab) {
        sha.update(new Uint8Array(ab)); off += CH;
        if (onProgress) onProgress(Math.min(1, off / Math.max(1, file.size)));
        return new Promise(function (r) { setTimeout(r, 0); }).then(next);
      });
    }
    return next();
  }

  // Verifica la firma Ed25519 dell'elenco. Restituisce 'ok' | 'bad' | 'unsupported'.
  function verifySignature(manifestBytes, sigB64, pubB64) {
    var subtle = root.crypto && root.crypto.subtle;
    if (!subtle) return Promise.resolve('unsupported');
    return subtle.importKey('raw', b64(pubB64), { name: 'Ed25519' }, false, ['verify']).then(function (key) {
      return subtle.verify({ name: 'Ed25519' }, key, b64(sigB64), manifestBytes);
    }).then(function (ok) { return ok ? 'ok' : 'bad'; }, function () { return 'unsupported'; });
  }

  // Risultato: {status:'ok'|'notsigned'|'bad'|'sigbad'|'neterror', version, hash}
  function check(file, cfg, onProgress) {
    var hashP = hashFile(file, onProgress);
    var manP = fetch(cfg.manifestUrl, { cache: 'no-store' }).then(function (r) {
      if (!r.ok) throw new Error('http'); return r.arrayBuffer();
    });
    var sigP = fetch(cfg.sigUrl, { cache: 'no-store' }).then(function (r) { if (!r.ok) throw new Error('http'); return r.text(); });
    return Promise.all([hashP, manP, sigP]).then(function (v) {
      var hash = v[0], man = new Uint8Array(v[1]);
      return verifySignature(man, v[2], cfg.publicKey).then(function (sig) {
        if (sig === 'bad') return { status: 'sigbad', hash: hash };
        var data = JSON.parse(new TextDecoder().decode(man)), found = null;
        (data.files || []).forEach(function (f) { if (String(f.sha256).toLowerCase() === hash) found = f; });
        // formato dell'elenco firmato dal PC: un solo file con sha256 al livello principale
        if (!found && data.sha256 && String(data.sha256).toLowerCase() === hash) found = { name: data.file, sha256: data.sha256, size: data.dimensione_byte };
        // voce separata della versione portatile: file_portatile {file, sha256, dimensione_byte}; se manca (elenco attuale) si ignora
        var fp = data.file_portatile;
        if (!found && fp && fp.sha256 && String(fp.sha256).toLowerCase() === hash) found = { name: fp.file, sha256: fp.sha256, size: fp.dimensione_byte };
        if (!found) return { status: 'bad', hash: hash };
        return { status: sig === 'ok' ? 'ok' : 'notsigned', version: data.version || data.versione, name: found.name, hash: hash };
      });
    }, function () { return hashP.then(function (h) { return { status: 'neterror', hash: h }; }); });
  }

  root.DSVerifica = { Sha256: Sha256, hashFile: hashFile, verifySignature: verifySignature, check: check };
  if (typeof module !== 'undefined') module.exports = root.DSVerifica;

  // ---- Interfaccia (solo nel browser)
  if (typeof document === 'undefined') return;
  document.addEventListener('DOMContentLoaded', function () {
    var box = document.getElementById('verifica'); if (!box) return;
    var cfg = root.DS_VERIFICA, T = JSON.parse(box.getAttribute('data-testi'));
    var drop = document.getElementById('v-drop'), input = document.getElementById('v-file'), out = document.getElementById('v-out'), bar = document.getElementById('v-bar');
    function show(cls, title, text, extra) {
      out.className = 'v-out ' + cls; out.hidden = false;
      out.innerHTML = '';
      var h = document.createElement('p'); h.className = 'v-title'; h.textContent = title; out.appendChild(h);
      var p = document.createElement('p'); p.textContent = text; out.appendChild(p);
      if (extra) out.appendChild(extra);
      var b = document.createElement('button'); b.type = 'button'; b.className = 'button button-secondary-dark'; b.textContent = T.again;
      b.onclick = function () { out.hidden = true; drop.hidden = false; input.value = ''; }; out.appendChild(b);
      out.focus();
    }
    function run(file) {
      if (!file) return;
      drop.hidden = true; out.className = 'v-out v-work'; out.hidden = false; out.textContent = T.working + ' 0%';
      check(file, cfg, function (p) { out.textContent = T.working + ' ' + Math.round(p * 100) + '%'; }).then(function (r) {
        var det = document.createElement('details'), s = document.createElement('summary'); s.textContent = T.details_title; det.appendChild(s);
        var d = document.createElement('p'); d.textContent = T.details_text; det.appendChild(d);
        var c = document.createElement('code'); c.textContent = r.hash || ''; det.appendChild(c);
        if (r.status === 'ok') show('v-ok', T.ok_title, T.ok_text.replace('{version}', r.version || ''), det);
        else if (r.status === 'notsigned') show('v-warn', T.bad_title, T.notsigned_text, det); // «File corretto» solo se riescono entrambi i controlli
        else if (r.status === 'sigbad') show('v-bad', T.bad_title, T.sigbad_text, det);
        else if (r.status === 'neterror') show('v-warn', T.bad_title, T.neterror_text, det);
        else show('v-bad', T.bad_title, T.bad_text, det);
      });
    }
    input.addEventListener('change', function () { run(input.files[0]); });
    ['dragenter', 'dragover'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('over'); }); });
    ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('over'); }); });
    drop.addEventListener('drop', function (e) { run(e.dataTransfer.files[0]); });
  });
})(typeof window !== 'undefined' ? window : globalThis);

// Chi arriva da qui (pagine della licenza) e va alla pagina delle donazioni porta l'etichetta di provenienza «licenza»: nessun dato personale, nessun cookie.
(function () { if (typeof document === 'undefined') return;
  function go() { var a = document.querySelectorAll('a[href]'); for (var i = 0; i < a.length; i++) { var h = a[i].getAttribute('href') || '';
    if (/^(?:https?:\/\/[^\/]+)?(?:\/(?:en|fr|de|es))?\/dona\/?$/.test(h)) a[i].setAttribute('href', h.replace(/\/?$/, '/') + '?src=licenza'); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
