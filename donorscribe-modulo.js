/* DonorScribe — modulo di richiesta licenza (lato browser). Codice aperto, nessuna libreria.
   Controlla i campi, il paese (paesi esclusi) e prepara la richiesta. L'invio al server licenze resta SPENTO
   finché DS_MODULO.enabled è false (server non ancora online). I nomi dei campi inviati vanno allineati con docs/SERVER_LICENZE_API_PUBBLICA.md. */
(function () {
  'use strict';
  var CFG = window.DS_MODULO || {}, form = document.getElementById('modulo'); if (!form) return;
  var T = JSON.parse(form.getAttribute('data-testi')), lang = document.documentElement.lang || 'it';
  var CODES = 'AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY QA RE RO RS RU RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW'.split(' ');
  var excluded = (CFG.excluded || ['US']).slice();
  var sel = form.elements.country, names;
  try { names = new Intl.DisplayNames([lang], { type: 'region' }); } catch (e) { names = { of: function (c) { return c; } }; }
  var opts = CODES.map(function (c) { return [c, names.of(c) || c]; }).sort(function (a, b) { return a[1].localeCompare(b[1], lang); });
  opts.forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op); });
  // paesi esclusi: elenco ufficiale dal server, se raggiungibile (altrimenti quello di configurazione)
  if (CFG.enabled && CFG.apiBase) fetch(CFG.apiBase + '/api/v1/public/config').then(function (r) { return r.json(); }).then(function (c) { if (c && c.excluded_countries) excluded = c.excluded_countries; }).catch(function () {});

  var channelEl = form.elements.channel, emailRow = document.getElementById('row-email'), tgRow = document.getElementById('row-tg');
  function syncChannel() { var v = form.elements.channel.value; emailRow.hidden = v !== 'email'; tgRow.hidden = v !== 'telegram'; }
  Array.prototype.forEach.call(form.elements.channel, function (r) { r.addEventListener('change', syncChannel); }); syncChannel();
  function syncCountry() { document.getElementById('row-region').hidden = sel.value !== 'IT'; document.getElementById('terr-block').hidden = excluded.indexOf(sel.value) < 0; }
  sel.addEventListener('change', syncCountry); syncCountry();

  function err(id, msg) { var el = document.getElementById('err-' + id); if (el) { el.textContent = msg || ''; el.hidden = !msg; } return !msg; }
  function validate() {
    var f = form.elements, ok = true, first = null;
    function bad(id, msg) { ok = false; err(id, msg); if (!first) first = document.getElementById('row-' + id) || document.getElementById(id); }
    ['first', 'last', 'country', 'channel', 'email', 'tg', 'decl', 'minor'].forEach(function (k) { err(k, ''); });
    if (!f.first.value.trim()) bad('first', T.firsthelp); else if (f.first.value.length > 80) bad('first', T.max80);
    if (!f.last.value.trim()) bad('last', T.lasthelp); else if (f.last.value.length > 80) bad('last', T.max80);
    if (!f.country.value) bad('country', T.countryerror);
    var ch = f.channel.value;
    if (!ch) bad('channel', T.channelerror);
    else if (ch === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) bad('email', T.emailerror);
    if (f.needs.value.length > 300) bad('needs', T.err300);
    if (f.phone.value && !/^\+\d[\d\s]{5,18}$/.test(f.phone.value.trim())) bad('phone', T.errphone);
    if (!(f.age_declaration.checked && f.terms.checked && f.privacy_ack.checked && f.territory_ok.checked && excluded.indexOf(f.country.value) < 0)) bad('decl', T.errterms);
    if (first && first.scrollIntoView) first.scrollIntoView({ block: 'center' });
    return ok;
  }
  function payload() {
    var f = form.elements, v = function (n) { return f[n].value.trim(); };
    return { language: lang, first_name: v('first'), last_name: v('last'), country: f.country.value, channel: f.channel.value,
      email: f.channel.value === 'email' ? v('email') : undefined,
      declarations: { age_18: true, terms: true, privacy: true, territory_ok: true },
      consents: { product: f.product.checked, improve: f.improve.checked, collab: f.collabconsent.checked, fundraising: f.fundraising.checked },
      optional: { age: f.age.value, region: v('region'), profession: v('profession'), use: Array.prototype.filter.call(form.querySelectorAll('input[name=use]'), function (x) { return x.checked; }).map(function (x) { return x.value; }), needs: v('needs'), phone: v('phone'), collab: f.collab.checked, beta: f.beta.checked } };
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!validate()) return;
    var out = document.getElementById('modulo-out'); out.hidden = false;
    if (!CFG.enabled) { out.textContent = form.getAttribute('data-off'); out.className = 'v-out v-warn'; return; }
    fetch(CFG.apiBase + '/api/v1/public/license-requests', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload()) })
      .then(function (r) { return r.json().then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (r) {
        if (r.s >= 200 && r.s < 300) { out.className = 'v-out v-ok'; out.textContent = T.almost + ' ' + T.sent + ' ' + (form.elements.channel.value === 'email' ? T.sentemail : T.senttg); form.hidden = true; form.parentNode.appendChild(out); }
        else { out.className = 'v-out v-bad'; out.textContent = (r.j && (r.j.message || r.j.detail)) || T.errsend; }
      }).catch(function () { out.className = 'v-out v-bad'; out.textContent = T.errnetwork; });
  });
  window.DSModulo = { validate: validate, payload: payload };
})();
