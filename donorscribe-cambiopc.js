/* DonorScribe — pagina «Ho cambiato o perso il PC». Invia l'email a POST /api/v1/public/device-release/request del server licenze.
   La risposta è sempre la stessa (email nota o ignota): la pagina non dice mai se l'indirizzo ha una licenza. Nessuna libreria. */
(function () {
  'use strict';
  var CFG = window.DS_MODULO || {}, form = document.getElementById('cambiopc'); if (!form) return;
  var T = JSON.parse(form.getAttribute('data-testi')), out = document.getElementById('cambiopc-out');
  (function () { var t = form.querySelector('.f-trap'); if (t && t.parentNode) t.parentNode.removeChild(t);
    var d = document.createElement('div'); d.className = 'f-trap'; d.setAttribute('aria-hidden', 'true');
    d.innerHTML = '<input type="checkbox" name="hp_confirm" tabindex="-1" autocomplete="off"/>'; form.appendChild(d); })();
  function show(cls, txt) { out.hidden = false; out.className = 'v-out ' + cls; out.textContent = txt; }
  function err(msg) { var el = document.getElementById('err-c-email'); if (el) { el.textContent = msg || ''; el.hidden = !msg; } return !msg; }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var f = form.elements; err('');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) { err(T.err_email); return; }
    if (!CFG.enabled || !CFG.deviceRelease) { show('v-warn', T.off); return; }   // acceso solo quando il server ha l'endpoint
    if (form.getAttribute('data-sending') === '1') return;
    var btn = form.querySelector('button[type=submit]');
    var unlock = function () { form.removeAttribute('data-sending'); if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); } };
    form.setAttribute('data-sending', '1'); if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); }
    var body = { email: f.email.value.trim(), lang: document.documentElement.lang || 'it', trap: f.hp_confirm && f.hp_confirm.checked ? 'x' : '' };
    fetch(CFG.apiBase + '/api/v1/public/device-release/request', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { if (r.status >= 200 && r.status < 300) { form.hidden = true; show('v-ok', T.ok); } else { unlock(); show('v-bad', T.err_send); } })
      .catch(function () { unlock(); show('v-bad', T.err_send); });
  });
})();
