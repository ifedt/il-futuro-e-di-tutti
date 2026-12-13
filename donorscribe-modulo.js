/* DonorScribe — modulo di richiesta licenza (lato browser). Codice aperto, nessuna libreria.
   Convalida il modulo e usa il canale e-mail del server licenze. */
(function () {
  'use strict';
  var CFG = window.DS_MODULO || {}, form = document.getElementById('modulo'); if (!form) return;
  var T = JSON.parse(form.getAttribute('data-testi')), lang = document.documentElement.lang || 'it';
  var CODES = 'AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY QA RE RO RS RU RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW'.split(' ');
  var allowed = (CFG.allowed || ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','NO','CH','GB','IS','LI']).slice();
  var sel = form.elements.country, names;
  try { names = new Intl.DisplayNames([lang], { type: 'region' }); } catch (e) { names = { of: function (c) { return c; } }; }
  var opts = CODES.map(function (c) { return [c, names.of(c) || c]; }).sort(function (a, b) { return a[1].localeCompare(b[1], lang); });
  opts.forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op); });
  // paesi esclusi: elenco ufficiale dal server, se raggiungibile (altrimenti quello di configurazione)
  if (CFG.enabled && CFG.apiBase) fetch(CFG.apiBase + '/api/v1/public/config').then(function (r) { return r.json(); }).then(function (c) { if (c && c.allowed_countries && c.allowed_countries.length) allowed = c.allowed_countries; syncCountry(); }).catch(function () {});

  function syncCountry() { document.getElementById('terr-block').hidden = !sel.value || allowed.indexOf(sel.value) >= 0; }
  var residence = form.elements.territory_ok;
  sel.addEventListener('change', function () {
    residence.checked = false;
    syncCountry();
  });
  syncCountry();

  var submit = form.querySelector('button[type="submit"]');
  var output = document.getElementById('modulo-out');
  var pending = false;
  function show(message, style) {
    output.textContent = message;
    output.className = 'v-out ' + style;
    output.hidden = false;
  }
  function err(id, message) {
    var el = document.getElementById('err-' + id);
    el.textContent = message || '';
    el.hidden = !message;
  }
  function validate() {
    var f = form.elements, first = null;
    function bad(id, control, message) {
      err(id, message);
      control.setAttribute('aria-invalid', 'true');
      if (!first) first = control;
    }
    ['first', 'last', 'country', 'usage', 'email', 'territory', 'decl'].forEach(function (id) {
      err(id, '');
    });
    form.querySelectorAll('[aria-invalid]').forEach(function (element) {
      element.removeAttribute('aria-invalid');
    });

    if (!f.first.value.trim()) bad('first', f.first, T.firsthelp);
    else if (f.first.value.length > 80) bad('first', f.first, T.max80);
    if (!f.last.value.trim()) bad('last', f.last, T.lasthelp);
    else if (f.last.value.length > 80) bad('last', f.last, T.max80);
    if (!sel.value) bad('country', sel, T.countryerror);
    if (!residence.checked) bad('territory', residence, T.residence_err);
    if (!f.usage_type.value) bad('usage', f.usage_type[0], T.usage_err);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) bad('email', f.email, T.emailerror);
    var requiredDeclarations = [f.age_declaration, f.terms, f.privacy_ack];
    var missingDeclaration = requiredDeclarations.find(function (field) { return !field.checked; });
    if (missingDeclaration) bad('decl', missingDeclaration, T.errterms);
    if (first) first.focus();
    return !first;
  }
  function payload() {
    var f = form.elements;
    var conditions = CFG.conditions || {};
    return {
      first_name: f.first.value.trim(), last_name: f.last.value.trim(), country: sel.value,
      channel: 'email', email: f.email.value.trim(), lang: lang,
      territory_ok: residence.checked, usage_type: f.usage_type.value,
      adult: f.age_declaration.checked, accept_terms: f.terms.checked, accept_privacy: f.privacy_ack.checked,
      news: f.product.checked, fundraising: f.fundraising.checked, data_use: f.improve.checked,
      collab: f.collabconsent.checked, website: f.website.value,
      conditions_version: conditions.version || '', conditions_sha256: (conditions.sha256 || {})[lang] || ''
    };
  }
  form.addEventListener('submit', function (event) {
    event.preventDefault();
    if (pending) return;
    output.hidden = true;
    if (!validate()) return;
    if (!CFG.enabled || !CFG.apiBase) {
      show(form.getAttribute('data-off'), 'v-warn');
      return;
    }
    var body = payload();
    if (!/^[0-9a-f]{64}$/.test(body.conditions_sha256)) {
      show(T.errsend, 'v-bad');
      return;
    }

    pending = true;
    submit.disabled = true;
    form.setAttribute('aria-busy', 'true');
    fetch(CFG.apiBase + '/api/v1/public/license-requests', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    }).then(function (response) {
      return response.json().then(function (result) { return { ok: response.ok, result: result }; });
    }).then(function (response) {
      var result = response.result || {};
      if (!response.ok || result.status === 'telegram_link') {
        show((result.detail && result.detail.message) || T.errsend, 'v-bad');
        return;
      }
      var message = result.review === 'pending'
        ? result.review_message || T.review
        : [T.almost, T.sent, T.sentemail].join(' ');
      show(message, 'v-ok');
      form.hidden = true;
      output.tabIndex = -1;
      output.focus();
    }).catch(function () {
      show(T.errnetwork, 'v-bad');
    }).finally(function () {
      form.removeAttribute('aria-busy');
      pending = false;
      submit.disabled = false;
    });
  });
  window.DSModulo = { validate: validate, payload: payload };
})();
