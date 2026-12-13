/* DonorScribe — pagina di download raggiungibile solo dopo la registrazione.
   Il link con il gettone arriva dal server licenze (pagina finale, email o Telegram) nel frammento dell'indirizzo (#t=...), che non viene inviato a nessun server.
   Il gettone si toglie subito dalla barra degli indirizzi. Il pulsante chiede al server un collegamento temporaneo (POST /api/v1/public/downloads) e vi indirizza il browser.
   Nel codice del sito non c'è nessun collegamento fisso all'installer. */
(function () {
  'use strict';
  var box = document.getElementById('dl-box'), CFG = window.DS_MODULO || {}; if (!box) return;
  var need = document.getElementById('dl-need'), ready = document.getElementById('dl-ready'), err = document.getElementById('dl-err'), btn = document.getElementById('dl-btn');
  var m = /[#&]t=([A-Za-z0-9_-]{16,200})/.exec(location.hash || ''), token = m && m[1];
  if (token && window.history && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
  if (!token || !CFG.enabled) { need.hidden = false; return; }
  ready.hidden = false;
  btn.addEventListener('click', function () {
    btn.disabled = true; err.hidden = true;
    fetch(CFG.apiBase + '/api/v1/public/downloads', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ token: token }) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { if (!j.url || !/^https:\/\//.test(j.url)) throw 0; location.href = j.url; setTimeout(function () { btn.disabled = false; }, 4000); })
      .catch(function () { err.hidden = false; btn.disabled = false; });
  });
})();
