/* Sostieni un progetto — donazione con carta (SumUp) per progetto, tramite il server licenze.
   Deriva da donorscribe-donazioni.js. Il campo project (P1..P5) si invia SOLO se GET /api/v1/public/config dichiara donation_project: true;
   altrimenti la carta resta spenta e la pagina rimanda al bonifico (con causale P1..P5). */
(function () {
  'use strict';
  // Provenienza della visita: solo un'etichetta breve dal collegamento (?src=intervista, youtube, qr, social, ads...), nessun dato personale, nessun cookie.
  // Si conserva per la sessione e si invia al server insieme all'importo SOLO se il server dichiara donation_source: true.
  var SRC = '', SRC_OK = false;
  try { var ms = /[?&]src=([a-z0-9_-]{1,24})(&|$)/.exec(location.search); if (ms && ms[1] !== 'licenza') sessionStorage.setItem('ds_src', ms[1]); SRC = sessionStorage.getItem('ds_src') || ''; if (SRC === 'licenza') SRC = ''; } catch (x) {}
  var box = document.getElementById('ds-pay'), CFG = window.DS_MODULO || {}; if (!box || !CFG.enabled || !CFG.apiBase) return;
  var lang = box.getAttribute('data-lang'), BASE = CFG.apiBase, LOC = { it: 'it-IT', en: 'en-GB', fr: 'fr-FR', de: 'de-DE', es: 'es-ES' }[lang] || 'en-GB';
  
  function show(node) { box.hidden = false; box.innerHTML = ''; box.appendChild(node); box.scrollIntoView({ block: 'center' }); }
  function fail() { var p = document.createElement('p'); p.className = 'v-out v-bad'; p.setAttribute('role', 'alert'); p.innerHTML = box.getAttribute('data-err').indexOf('[TESTO') === 0 ? '<span class="todo"></span>' : ''; (p.firstChild || p).textContent = box.getAttribute('data-err'); box.hidden = false; box.innerHTML = ''; box.appendChild(p); }
  function thanks(ref, n) {
    fetch(BASE + '/api/v1/public/donations/' + encodeURIComponent(ref) + '/status?lang=' + lang).then(function (r) { return r.json(); }).then(function (j) {
      if (j.status === 'pending' && n < 15) return setTimeout(function () { thanks(ref, n + 1); }, 2000);
      if (j.status === 'paid' && j.thanks) { try { document.dispatchEvent(new CustomEvent('ds:donation-paid')); } catch (x) {} var d = document.createElement('div'); d.className = 'v-out v-ok'; var h = document.createElement('h3'); h.textContent = j.thanks.title; var p = document.createElement('p'); p.textContent = j.thanks.text; d.appendChild(h); d.appendChild(p); show(d); }
      else fail();
    }).catch(fail);
  }
  var FR = {"it":["La tua donazione","Importo","Il pagamento è gestito in modo sicuro da SumUp: non riceviamo i dati della tua carta.","Accettiamo le principali carte di credito e debito.","Ogni contributo fa la differenza. Grazie!"],"en":["Your donation","Amount","Your payment is securely processed by SumUp: we do not receive your card details.","We accept all major credit and debit cards.","Every contribution makes a difference. Thank you!"],"fr":["Votre don","Montant","Votre paiement est traité de manière sécurisée par SumUp : nous ne recevons pas les données de votre carte.","Nous acceptons les principales cartes de crédit et de débit.","Chaque don fait la différence. Merci !"],"de":["Ihre Spende","Betrag","Ihre Zahlung wird sicher über SumUp abgewickelt: Wir erhalten keine Daten Ihrer Karte.","Wir akzeptieren alle gängigen Kredit- und Debitkarten.","Jeder Beitrag zählt. Vielen Dank!"],"es":["Tu donación","Importe","Tu pago se procesa de forma segura a través de SumUp: no recibimos los datos de tu tarjeta.","Aceptamos las principales tarjetas de crédito y débito.","Cada aportación marca la diferencia. ¡Gracias!"]}[lang] || [];
  var EM = {"it": ["La tua email, se vuoi ricevere il nostro grazie", "La useremo solo per questo messaggio.", "nome@esempio.it", "L'indirizzo email non sembra corretto. Puoi controllarlo o lasciare il campo vuoto.", "Continua al pagamento", "Puoi continuare anche senza indicare la tua email."], "en": ["Your email, if you'd like to receive our thanks", "We'll only use it for this message.", "name@example.com", "The email address doesn't seem quite right. You can check it or leave the field blank.", "Continue to payment", "You can continue without providing your email address."], "fr": ["Votre adresse e-mail, si vous souhaitez recevoir nos remerciements", "Nous l'utiliserons uniquement pour ce message.", "nom@exemple.fr", "L'adresse e-mail ne semble pas correcte. Vous pouvez la vérifier ou laisser le champ vide.", "Passer au paiement", "Vous pouvez continuer sans indiquer votre adresse e-mail."], "de": ["Ihre E-Mail-Adresse, wenn Sie unseren Dank erhalten möchten", "Wir verwenden sie nur für diese Nachricht.", "name@beispiel.de", "Die E-Mail-Adresse scheint nicht ganz richtig zu sein. Sie können sie überprüfen oder das Feld leer lassen.", "Weiter zur Zahlung", "Sie können auch ohne Angabe Ihrer E-Mail-Adresse fortfahren."], "es": ["Tu correo electrónico, si quieres recibir nuestro agradecimiento", "Solo lo utilizaremos para este mensaje.", "nombre@ejemplo.es", "La dirección de correo electrónico no parece correcta. Puedes revisarla o dejar el campo vacío.", "Continuar al pago", "Puedes continuar sin indicar tu correo electrónico."]}[lang] || [];
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function mountWidget(co, amount, em) {
    var s = document.createElement('script'); s.src = 'https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js';
    s.onload = function () {
      var holder = document.createElement('div'); holder.id = 'sumup-card';
      var fr = frame(amount); fr.appendChild(holder); fr.appendChild(el('p', 'ds-frame-cards', FR[3] || '')); fr.appendChild(el('p', 'ds-frame-thanks', FR[4] || ''));
      show(fr);
      var opt = { id: 'sumup-card', checkoutId: co.checkout_id, locale: LOC, amount: Number(amount), currency: 'EUR', showEmail: true, email: em || undefined, onResponse: function (type) { if (type === 'success') thanks(co.reference, 0); else if (type === 'error' || type === 'fail') fail(); } };
      // Google Pay: si attiva solo se in modulo-config.js c'è il merchantId rilasciato da Google. Senza, resta il modulo della carta di prima.
      var gp = CFG.googlePay; if (gp && /^[A-Za-z0-9]{6,40}$/.test(gp.merchantId || '')) opt.googlePay = { merchantId: gp.merchantId, merchantName: gp.merchantName || 'Il Futuro è di Tutti APS-ETS' };
      window.SumUpCard.mount(opt);
    };
    s.onerror = fail; document.head.appendChild(s);
  }
  function frame(amount) {
    var fr = el('div', 'ds-frame'); fr.setAttribute('role', 'group'); fr.setAttribute('aria-label', FR[0] || '');
    var hd = el('div', 'ds-frame-head'); hd.appendChild(el('span', 'ds-frame-lock', '🔒')); var ht = el('div'); ht.appendChild(el('strong', '', FR[0] || '')); ht.appendChild(el('span', 'ds-frame-org', 'Il Futuro è di Tutti APS-ETS')); hd.appendChild(ht);
    var am = el('div', 'ds-frame-amount'); am.appendChild(el('span', '', FR[1] || '')); am.appendChild(el('b', '', amount + ' €')); hd.appendChild(am);
    fr.appendChild(hd); fr.appendChild(el('p', 'ds-frame-trust', FR[2] || '')); return fr;
  }
  // Passo prima della carta: email facoltativa (solo per il nostro ringraziamento). Il campo email del modulo SumUp non arriva a noi.
  function step(amount, project) {
    var fr = frame(amount), w = el('div', 'ds-frame-email'), id = 'ds-em-' + Date.now();
    var lb = el('label', '', EM[0] || ''); lb.setAttribute('for', id); lb.className = 'ds-em-label';
    var inp = el('input', 'f-in'); inp.type = 'email'; inp.id = id; inp.name = 'ds_email'; inp.autocomplete = 'email'; inp.maxLength = 120; inp.placeholder = EM[2] || ''; inp.setAttribute('inputmode', 'email');
    var er = el('p', 'f-err', EM[3] || ''); er.setAttribute('role', 'alert'); er.hidden = true;
    var go = el('button', 'button button-coral ds-frame-go', EM[4] || ''); go.type = 'button';
    w.appendChild(lb); w.appendChild(inp); w.appendChild(el('small', '', EM[1] || '')); w.appendChild(er); w.appendChild(go); w.appendChild(el('small', 'ds-em-skip', EM[5] || ''));
    fr.appendChild(w); show(fr);
    function proceed() {
      var em = inp.value.trim();
      if (em && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) { er.hidden = false; inp.setAttribute('aria-invalid', 'true'); inp.focus(); return; }
      go.disabled = true; er.hidden = true; post(amount, em, project);
    }
    go.addEventListener('click', proceed); inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); proceed(); } });
  }
  function post(amount, em, project) {
    var body = { amount: String(amount), lang: lang, project: project }; if (SRC && SRC_OK) body.source = SRC; if (em) body.email = em;
    fetch(BASE + '/api/v1/public/donations', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (co) { if (!co.checkout_id) throw 0; mountWidget(co, amount, em); }).catch(fail);
  }
  function start(amount, project) { step(amount, project); }
  function bind(el, fn) { el.addEventListener('click', fn); el.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } }); }
  // Ogni progetto ha le sue caselle (data-amount), «Altro importo» e un pulsante (data-project).
  var PROJ_OK = ['P1', 'P2', 'P3', 'P4'];
  var CARD = null; // null = config non ancora letta
  var cfgP = fetch(BASE + '/api/v1/public/config').then(function (r) { return r.json(); }).then(function (c) {
    SRC_OK = !!(c && c.donation_source === true);
    CARD = !!(c && c.card_donations_enabled !== false && c.donation_project === true);
    // Elenco dei codici accettati dal server; se manca, valgono solo i primi quattro (P5 resta a bonifico finché il server non lo dichiara).
    PROJ_OK = (c && Array.isArray(c.donation_projects)) ? c.donation_projects : ['P1', 'P2', 'P3', 'P4'];
  }).catch(function () { CARD = false; });
  function msg(art, text, ok) { var p = art.querySelector('.sp-msg'); if (!p) return; p.textContent = text; p.hidden = !text; p.setAttribute('role', 'alert'); }
  Array.prototype.forEach.call(document.querySelectorAll('.sp-caso'), function (art) {
    var other = art.querySelector('.sp-other'), go = art.querySelector('[data-sp-go]'), project = go.getAttribute('data-project');
    var radios = Array.prototype.slice.call(art.querySelectorAll('input[type=radio]'));
    if (other) other.addEventListener('focus', function () { var r = art.querySelector('input[value=other]'); if (r) r.checked = true; });
    function amountOf() {
      var r = radios.filter(function (x) { return x.checked; })[0]; if (!r) return 0;
      if (r.value === 'other') { var v = other ? other.value.trim() : ''; return /^\d{1,5}$/.test(v) ? Number(v) : 0; }
      return Number(r.getAttribute('data-amount'));
    }
    function run() {
      var n = amountOf();
      if (!n || n < 5 || n > 10000) { msg(art, go.getAttribute('data-err-amount'), false); return; }
      msg(art, '', true);
      cfgP.then(function () {
        if (!CARD || PROJ_OK.indexOf(project) < 0) { var l0 = document.getElementById('sp-sostieni'); if (l0) l0.hidden = true; msg(art, go.getAttribute('data-bank-only'), false); var b = document.getElementById('bonifico'); if (b) b.scrollIntoView({ block: 'start' }); return; }
        var lab = document.getElementById('sp-sostieni'), pay = document.getElementById('ds-pay');
        // Il riquadro del pagamento si apre subito sotto la scheda del progetto scelto.
        var host = art.querySelector('.spx-pay'); if (lab && pay) { if (host) { host.appendChild(lab); host.appendChild(pay); } else { art.parentNode.insertBefore(lab, art.nextSibling); art.parentNode.insertBefore(pay, lab.nextSibling); } }
        if (lab && lab.getAttribute('data-label')) { lab.textContent = lab.getAttribute('data-label') + ' ' + go.getAttribute('data-title'); lab.hidden = false; }
        start(n, project);
      });
    }
    bind(go, run);
  });
})();
