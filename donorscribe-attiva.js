/* DonorScribe — pagina «Attiva DonorScribe» (pulsante dell'email).
   La chiave arriva nel frammento dell'indirizzo (#k=...), che il browser NON invia a nessun server.
   La pagina non fa richieste di rete finché non si preme «Scarica» (allora la chiave va solo al server licenze, POST /downloads): toglie subito il frammento dalla barra degli indirizzi,
   mostra la chiave (copiabile) (il programma non apre collegamenti dal browser: la chiave si incolla nella finestra di attivazione). */
(function () {
  'use strict';
  var box = document.getElementById('att-box'); if (!box) return;
  try { sessionStorage.setItem('ds_lic', '1'); } catch (x) {}
  var ok = document.getElementById('att-ok'), no = document.getElementById('att-no'), out = document.getElementById('att-key');
  var m = /[#&]k=([^&]*)/.exec(location.hash || ''), key = m ? decodeURIComponent(m[1]).trim().toUpperCase() : '';
  if (window.history && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
  if (!/^OMNI-[A-Z0-9]{4}(-[A-Z0-9]{4}){3}$/.test(key)) { no.hidden = false; return; }
  out.textContent = key; ok.hidden = false;
  var dl = document.getElementById('att-dl'), CFG = window.DS_MODULO || {};
  if (dl) dl.addEventListener('click', function () {
    var er = document.getElementById('att-dlerr'); dl.disabled = true; er.hidden = true;
    fetch((CFG.apiBase || '') + '/api/v1/public/downloads', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ key: key }) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { if (!j.url || !/^https:\/\//.test(j.url)) throw 0; location.href = j.url; setTimeout(function () { dl.disabled = false; }, 4000); })
      .catch(function () { er.hidden = false; dl.disabled = false; });
  });
  var cp = document.getElementById('att-copy');
  cp.addEventListener('click', function () {
    var old = cp.textContent, done = function () { cp.textContent = cp.getAttribute('data-done'); setTimeout(function () { cp.textContent = old; }, 2000); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(key).then(done, function () {});
    else { var r = document.createRange(); r.selectNodeContents(out); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try { if (document.execCommand('copy')) done(); } catch (x) {} }
  });
})();

// Chi arriva da qui (pagine della licenza) e va alla pagina delle donazioni porta l'etichetta di provenienza «licenza»: nessun dato personale, nessun cookie.
(function () { if (typeof document === 'undefined') return;
  function go() { var a = document.querySelectorAll('a[href]'); for (var i = 0; i < a.length; i++) { var h = a[i].getAttribute('href') || '';
    if (/^(?:https?:\/\/[^\/]+)?(?:\/(?:en|fr|de|es))?\/dona\/?$/.test(h)) a[i].setAttribute('href', h.replace(/\/?$/, '/') + '?src=licenza'); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
