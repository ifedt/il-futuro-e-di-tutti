/* DonorScribe — donazione con carta (SumUp) tramite il server licenze. Si attiva solo se il server risponde card_donations_enabled.
   Flusso: POST /api/v1/public/donations {amount, lang} -> checkout_id; SumUp Card Widget; poi stato su /donations/<reference>/status. */
(function () {
  'use strict';
  // Il riquadro «Hai richiesto DonorScribe?» compare solo a chi arriva dalla richiesta della licenza (?src=licenza, ?da=licenza o passaggio dal modulo, da Attiva o da Scarica).
  var lic = document.querySelector('[data-ds-licenza]');
  if (lic) { try { if (/[?&](da|src)=licenza(&|$)/.test(location.search) || sessionStorage.getItem('ds_lic')) lic.hidden = false; } catch (x) {} }
  // Provenienza della visita: solo un'etichetta breve dal collegamento (?src=intervista, youtube, qr, social, ads...), nessun dato personale, nessun cookie.
  // Si conserva per la sessione e si invia al server insieme all'importo SOLO se il server dichiara donation_source: true.
  var SRC = '', SRC_OK = false;
  // Origine della donazione per il server: 'donorscribe' se la pagina è di DonorScribe o se la persona arriva dalla richiesta della licenza (riquadro «Hai richiesto DonorScribe?» visibile), altrimenti 'general'.
  // Si invia SOLO se il server dichiara donation_flow: true (e, se c'è l'elenco donation_flows, solo un valore che l'elenco contiene). Nessun dato personale in più.
  var FLOW_OK = false, FLOW_LIST = null;
  function flow() {
    var ds = /\/software\/donorscribe\//.test(location.pathname) || !!(lic && !lic.hidden);
    try { if (/[?&](da|src)=licenza(&|$)/.test(location.search) || sessionStorage.getItem('ds_lic')) ds = true; } catch (x) {}
    var v = ds ? 'donorscribe' : 'general';
    return (!FLOW_LIST || FLOW_LIST.indexOf(v) >= 0) ? v : '';
  }
  try { var ms = /[?&]src=([a-z0-9_-]{1,24})(&|$)/.exec(location.search); if (ms && ms[1] !== 'licenza') sessionStorage.setItem('ds_src', ms[1]); SRC = sessionStorage.getItem('ds_src') || ''; if (SRC === 'licenza') SRC = ''; } catch (x) {}
  var box = document.getElementById('ds-pay'), CFG = window.DS_MODULO || {}; if (!box || !CFG.enabled || !CFG.apiBase) return;
  var lang = box.getAttribute('data-lang'), BASE = CFG.apiBase, LOC = { it: 'it-IT', en: 'en-GB', fr: 'fr-FR', de: 'de-DE', es: 'es-ES' }[lang] || 'en-GB';
  var btns = Array.prototype.slice.call(document.querySelectorAll('[data-pay]'));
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
  function step(amount) {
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
      go.disabled = true; er.hidden = true; post(amount, em);
    }
    go.addEventListener('click', proceed); inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); proceed(); } });
  }
  function post(amount, em) {
    var body = { amount: String(amount), lang: lang }; if (SRC && SRC_OK) body.source = SRC; if (em) body.email = em;
    if (FLOW_OK) { var fl = flow(); if (fl) body.flow = fl; }
    fetch(BASE + '/api/v1/public/donations', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (co) { if (!co.checkout_id) throw 0; mountWidget(co, amount, em); }).catch(fail);
  }
  function start(amount) { step(amount); }
  // I pulsanti sono già attivi nella pagina. Solo se il server dichiara esplicitamente che i pagamenti con carta sono spenti, si disattivano.
  var oi = document.getElementById('pay-other'), oe = document.getElementById('pay-other-err'), ob = document.querySelector('[data-pay-other]');
  function bind(el, fn) { el.addEventListener('click', fn); el.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } }); }
  if (oi && ob) {
    var goOther = function () { var v = oi.value.trim(), n = Number(v); if (!/^\d{1,5}$/.test(v) || n < 5 || n > 10000) { oe.textContent = oi.getAttribute('data-err'); oe.hidden = false; return; } oe.hidden = true; start(n); };
    bind(ob, goOther);
    oi.addEventListener('input', function () { ob.textContent = ob.getAttribute('data-on').replace('{importo}', (oi.value.trim() || '…') + ' €'); });
  }
  btns.forEach(function (b) { bind(b, function () { start(b.getAttribute('data-pay')); }); });
  fetch(BASE + '/api/v1/public/config').then(function (r) { return r.json(); }).then(function (c) {
    SRC_OK = !!(c && c.donation_source === true);
    FLOW_OK = !!(c && c.donation_flow === true); FLOW_LIST = (c && Array.isArray(c.donation_flows)) ? c.donation_flows : null;
    if (c && c.card_donations_enabled === false) { btns.concat(ob ? [ob] : []).forEach(function (b) { b.classList.add('is-disabled'); b.setAttribute('aria-disabled', 'true'); b.setAttribute('role', 'link'); b.removeAttribute('tabindex'); b.replaceWith(b.cloneNode(true)); }); if (oi) oi.disabled = true; }
  }).catch(function () {});
})();
