/* DonorScribe — pagina «Recedi dal contratto». Invia nome, email, riferimento licenza, data e messaggio facoltativo a POST /api/v1/public/withdrawal
   del server licenze; la risposta conferma data e ora dell'invio. Nessuna libreria. */
(function () {
  'use strict';
  var CFG = window.DS_MODULO || {}, form = document.getElementById('recesso'); if (!form) return;
  var T = JSON.parse(form.getAttribute('data-testi')), out = document.getElementById('recesso-out');
  // Trappola anti-robot: il campo di testo «website» nell'HTML lo compilano da soli i browser (autocompilazione) e la richiesta veniva scartata.
  // Lo tolgo dal modulo appena parte la pagina e uso una casella nascosta creata qui: i browser non compilano le caselle, i robot si'.
  (function () { var t = form.querySelector('.f-trap'); if (t && t.parentNode) t.parentNode.removeChild(t);
    var d = document.createElement('div'); d.className = 'f-trap'; d.setAttribute('aria-hidden', 'true');
    d.innerHTML = '<input type="checkbox" name="hp_confirm" tabindex="-1" autocomplete="off"/>'; form.appendChild(d); })();
  function show(cls, txt) { out.hidden = false; out.className = 'v-out ' + cls; out.textContent = txt; }
  function err(id, msg) { var el = document.getElementById('err-' + id); if (el) { el.textContent = msg || ''; el.hidden = !msg; } return !msg; }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var f = form.elements, ok = true;
    err('r-name', ''); err('r-email', '');
    if (!f.name.value.trim()) { err('r-name', T.err_name); ok = false; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) { err('r-email', T.err_email); ok = false; }
    if (!ok) return;
    if (!CFG.enabled || !CFG.withdrawal) { show('v-warn', T.off); return; }   // acceso solo quando il server ha l'endpoint
    var body = { name: f.name.value.trim(), email: f.email.value.trim(), license_ref: f.ref.value.trim(), date: f.date.value, note: f.note.value.trim(), lang: document.documentElement.lang || 'it', trap: !!(f.hp_confirm && f.hp_confirm.checked) };
    if (form.getAttribute('data-sending') === '1') return;   // un solo invio alla volta: un clic ripetuto non crea più richieste
    var sendBtn = form.querySelector('button[type=submit]');
    var unlock = function () { form.removeAttribute('data-sending'); if (sendBtn) { sendBtn.disabled = false; sendBtn.removeAttribute('aria-busy'); } };
    form.setAttribute('data-sending', '1'); if (sendBtn) { sendBtn.disabled = true; sendBtn.setAttribute('aria-busy', 'true'); }
    fetch(CFG.apiBase + '/api/v1/public/withdrawal', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (r) {
        if (r.s >= 200 && r.s < 300) {
          var when = r.j && (r.j.received_at || r.j.sent_at), txt = T.ok;
          if (when) { var d = new Date(when); txt += ' ' + T.ok_time + ' ' + (isNaN(d) ? String(when) : d.toLocaleString(document.documentElement.lang || 'it', { dateStyle: 'long', timeStyle: 'short' })) + '.';  if (T.ok_help) txt += ' ' + T.ok_help; }
          form.hidden = true; show('v-ok', txt);
        } else { unlock(); show('v-bad', T.err_send); }
      }).catch(function () { unlock(); show('v-bad', T.err_send); });
  });
})();
