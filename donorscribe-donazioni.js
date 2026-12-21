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
  var FR = {"it":["La tua donazione","Importo","Il pagamento è gestito in modo sicuro da SumUp: non riceviamo i dati della tua carta.","Accettiamo le principali carte di credito e debito.","Ogni contributo fa la differenza. Grazie!","Lascia la tua email per ricevere il nostro grazie e la conferma del tuo contributo.","Useremo la tua email solo per ringraziarti e confermare il contributo. Puoi donare anche senza indicarla."],"en":["Your donation","Amount","Your payment is securely processed by SumUp: we do not receive your card details.","We accept all major credit and debit cards.","Every contribution makes a difference. Thank you!","Leave your email address so we can thank you and confirm your contribution.","We'll only use your email to thank you and confirm your contribution. You can donate without providing it."],"fr":["Votre don","Montant","Votre paiement est traité de manière sécurisée par SumUp : nous ne recevons pas les données de votre carte.","Nous acceptons les principales cartes de crédit et de débit.","Chaque don fait la différence. Merci !","Indiquez votre adresse e-mail pour recevoir nos remerciements et la confirmation de votre don.","Votre adresse e-mail servira uniquement à vous remercier et à confirmer votre don. Vous pouvez aussi faire un don sans la renseigner."],"de":["Ihre Spende","Betrag","Ihre Zahlung wird sicher über SumUp abgewickelt: Wir erhalten keine Daten Ihrer Karte.","Wir akzeptieren alle gängigen Kredit- und Debitkarten.","Jeder Beitrag zählt. Vielen Dank!","Geben Sie Ihre E-Mail-Adresse an, damit wir Ihnen danken und Ihre Spende bestätigen können.","Wir verwenden Ihre E-Mail-Adresse nur für unseren Dank und die Bestätigung Ihrer Spende. Sie können auch ohne Angabe Ihrer E-Mail-Adresse spenden."],"es":["Tu donación","Importe","Tu pago se procesa de forma segura a través de SumUp: no recibimos los datos de tu tarjeta.","Aceptamos las principales tarjetas de crédito y débito.","Cada aportación marca la diferencia. ¡Gracias!","Déjanos tu correo electrónico para recibir nuestro agradecimiento y la confirmación de tu aportación.","Solo utilizaremos tu correo electrónico para darte las gracias y confirmar tu aportación. También puedes donar sin indicarlo."]}[lang] || [];
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function mountWidget(co, amount) {
    var s = document.createElement('script'); s.src = 'https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js';
    s.onload = function () {
      var holder = document.createElement('div'); holder.id = 'sumup-card';
      var fr = el('div', 'ds-frame'); fr.setAttribute('role', 'group'); fr.setAttribute('aria-label', FR[0] || '');
      var hd = el('div', 'ds-frame-head'); hd.appendChild(el('span', 'ds-frame-lock', '🔒')); var ht = el('div'); ht.appendChild(el('strong', '', FR[0] || '')); ht.appendChild(el('span', 'ds-frame-org', 'Il Futuro è di Tutti APS-ETS')); hd.appendChild(ht);
      var am = el('div', 'ds-frame-amount'); am.appendChild(el('span', '', FR[1] || '')); am.appendChild(el('b', '', amount + ' €')); hd.appendChild(am);
      fr.appendChild(hd); fr.appendChild(el('p', 'ds-frame-trust', FR[2] || '')); var ei = el('div', 'ds-frame-email'); ei.appendChild(el('strong', '', FR[5] || '')); ei.appendChild(el('small', '', FR[6] || '')); fr.appendChild(ei); fr.appendChild(holder); fr.appendChild(el('p', 'ds-frame-cards', FR[3] || '')); fr.appendChild(el('p', 'ds-frame-thanks', FR[4] || ''));
      show(fr);
      window.SumUpCard.mount({ id: 'sumup-card', checkoutId: co.checkout_id, locale: LOC, amount: Number(amount), currency: 'EUR', showEmail: true, onResponse: function (type) { if (type === 'success') thanks(co.reference, 0); else if (type === 'error' || type === 'fail') fail(); } });
    };
    s.onerror = fail; document.head.appendChild(s);
  }
  function start(amount) {
    fetch(BASE + '/api/v1/public/donations', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(SRC && SRC_OK ? { amount: String(amount), lang: lang, source: SRC } : { amount: String(amount), lang: lang }) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (co) { if (!co.checkout_id) throw 0; mountWidget(co, amount); }).catch(fail);
  }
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
    if (c && c.card_donations_enabled === false) { btns.concat(ob ? [ob] : []).forEach(function (b) { b.classList.add('is-disabled'); b.setAttribute('aria-disabled', 'true'); b.setAttribute('role', 'link'); b.removeAttribute('tabindex'); b.replaceWith(b.cloneNode(true)); }); if (oi) oi.disabled = true; }
  }).catch(function () {});
})();
