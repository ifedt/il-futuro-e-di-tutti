/* DonorScribe — pagina «Attiva DonorScribe» (pulsante dell'email).
   La chiave arriva nel frammento dell'indirizzo (#k=...), che il browser NON invia a nessun server.
   La pagina non fa nessuna richiesta di rete: toglie subito il frammento dalla barra degli indirizzi,
   mostra la chiave (copiabile) e prova ad aprire il programma con donorscribe://attiva?k=CHIAVE. */
(function () {
  'use strict';
  var box = document.getElementById('att-box'); if (!box) return;
  var ok = document.getElementById('att-ok'), no = document.getElementById('att-no'), out = document.getElementById('att-key');
  var m = /[#&]k=([^&]*)/.exec(location.hash || ''), key = m ? decodeURIComponent(m[1]).trim().toUpperCase() : '';
  if (window.history && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
  if (!/^OMNI-[A-Z0-9]{4}(-[A-Z0-9]{4}){3}$/.test(key)) { no.hidden = false; return; }
  out.textContent = key; ok.hidden = false;
  var link = 'donorscribe://attiva?k=' + encodeURIComponent(key);
  var open = function () { location.href = link; };
  document.getElementById('att-open').addEventListener('click', open);
  var cp = document.getElementById('att-copy');
  cp.addEventListener('click', function () {
    var old = cp.textContent, done = function () { cp.textContent = cp.getAttribute('data-done'); setTimeout(function () { cp.textContent = old; }, 2000); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(key).then(done, function () {});
    else { var r = document.createRange(); r.selectNodeContents(out); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try { if (document.execCommand('copy')) done(); } catch (x) {} }
  });
  setTimeout(open, 600);
})();
