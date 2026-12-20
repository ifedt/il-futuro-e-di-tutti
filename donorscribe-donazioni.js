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
  function mountWidget(co) {
    var s = document.createElement('script'); s.src = 'https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js';
    s.onload = function () {
      var holder = document.createElement('div'); holder.id = 'sumup-card'; show(holder);
      window.SumUpCard.mount({ id: 'sumup-card', checkoutId: co.checkout_id, locale: LOC, onResponse: function (type) { if (type === 'success') thanks(co.reference, 0); else if (type === 'error' || type === 'fail') fail(); } });
    };
    s.onerror = fail; document.head.appendChild(s);
  }
  function start(amount) {
    fetch(BASE + '/api/v1/public/donations', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(SRC && SRC_OK ? { amount: String(amount), lang: lang, source: SRC } : { amount: String(amount), lang: lang }) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (co) { if (!co.checkout_id) throw 0; mountWidget(co); }).catch(fail);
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
