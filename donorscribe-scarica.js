/* DonorScribe — pagina di download raggiungibile solo dopo la registrazione.
   Il link con il gettone arriva dal server licenze (pagina finale, email o Telegram) nel frammento dell'indirizzo (#t=...), che non viene inviato a nessun server.
   Il gettone si toglie subito dalla barra degli indirizzi. Il pulsante chiede al server un collegamento temporaneo (POST /api/v1/public/downloads) e vi indirizza il browser.
   In alternativa si può incollare la chiave di licenza: il server accetta anche {key}. Nel codice del sito non c'è nessun collegamento fisso all'installer. */
(function () {
  'use strict';
  var box = document.getElementById('dl-box'), CFG = window.DS_MODULO || {}; if (!box) return;
  try { sessionStorage.setItem('ds_lic', '1'); } catch (x) {}
  var need = document.getElementById('dl-need'), ready = document.getElementById('dl-ready'), err = document.getElementById('dl-err'), btn = document.getElementById('dl-btn');
  var m = /[#&]t=([A-Za-z0-9_-]{16,200})/.exec(location.hash || ''), token = m && m[1];
  if (token && window.history && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
  function ask(payload, done, fail) {
    fetch(CFG.apiBase + '/api/v1/public/downloads', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { if (!j.url || !/^https:\/\//.test(j.url)) throw 0; location.href = j.url; done(); })
      .catch(fail);
  }
  var pbox = document.getElementById('dl-portable'), pbtn = document.getElementById('dl-pbtn'), perr = document.getElementById('dl-perr');
  function portableAsk(payload) { // versione portatile: stessa richiesta, con variant
    payload.variant = 'portable'; pbtn.disabled = true; perr.hidden = true;
    ask(payload, function () { setTimeout(function () { pbtn.disabled = false; }, 4000); }, function () { perr.hidden = false; pbtn.disabled = false; });
  }
  if (pbtn) pbtn.addEventListener('click', function () { (function () {
      if (token) return portableAsk({ token: token });
      var k = (document.getElementById('dl-key').value || '').trim().toUpperCase(), ke = document.getElementById('dl-keyerr');
      if (!/^OMNI-[A-Z0-9]{4}(-[A-Z0-9]{4}){3}$/.test(k)) { ke.hidden = false; return; }
      ke.hidden = true; portableAsk({ key: k });
    })(); });
  var kf = document.getElementById('dl-keyform');
  if (kf && CFG.enabled) kf.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var k = document.getElementById('dl-key').value.trim().toUpperCase(), kb = document.getElementById('dl-keybtn'), ke = document.getElementById('dl-keyerr');
    if (!/^OMNI-[A-Z0-9]{4}(-[A-Z0-9]{4}){3}$/.test(k)) { ke.hidden = false; return; }
    ke.hidden = true; kb.disabled = true;
    ask({ key: k }, function () { setTimeout(function () { kb.disabled = false; }, 4000); }, function () { ke.hidden = false; kb.disabled = false; });
  });
  if (!token || !CFG.enabled) { need.hidden = false; if (pbox && CFG.enabled) pbox.hidden = false; return; }
  ready.hidden = false; if (pbox) pbox.hidden = false;
  btn.addEventListener('click', function () {
    btn.disabled = true; err.hidden = true;
    ask({ token: token }, function () { setTimeout(function () { btn.disabled = false; }, 4000); }, function () { err.hidden = false; btn.disabled = false; });
  });
})();

// Chi arriva da qui (pagine della licenza) e va alla pagina delle donazioni porta l'etichetta di provenienza «licenza»: nessun dato personale, nessun cookie.
(function () { if (typeof document === 'undefined') return;
  function go() { var a = document.querySelectorAll('a[href]'); for (var i = 0; i < a.length; i++) { var h = a[i].getAttribute('href') || '';
    if (/^(?:https?:\/\/[^\/]+)?(?:\/(?:en|fr|de|es))?\/dona\/?$/.test(h)) a[i].setAttribute('href', h.replace(/\/?$/, '/') + '?src=licenza'); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
