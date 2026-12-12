/* DonorScribe — modulo di richiesta licenza (lato browser). Codice aperto, nessuna libreria.
   Controlla i campi, il paese (paesi esclusi) e prepara la richiesta. L'invio al server licenze resta SPENTO
   finché DS_MODULO.enabled è false (server non ancora online). I nomi dei campi inviati vanno allineati con docs/SERVER_LICENZE_API_PUBBLICA.md. */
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

  var channelEl = form.elements.channel, emailRow = document.getElementById('row-email'), tgRow = document.getElementById('row-tg');
  function syncChannel() { var v = form.elements.channel.value; emailRow.hidden = v !== 'email'; tgRow.hidden = v !== 'telegram'; }
  Array.prototype.forEach.call(form.elements.channel, function (r) { r.addEventListener('change', syncChannel); }); syncChannel();
  function syncCountry() { document.getElementById('terr-block').hidden = !sel.value || allowed.indexOf(sel.value) >= 0; }
  sel.addEventListener('change', syncCountry); syncCountry();

  function err(id, msg) { var el = document.getElementById('err-' + id); if (el) { el.textContent = msg || ''; el.hidden = !msg; } return !msg; }
  function validate() {
    var f = form.elements, ok = true, first = null;
    function bad(id, msg) { ok = false; err(id, msg); if (!first) first = document.getElementById('row-' + id) || document.getElementById(id); }
    ['first', 'last', 'country', 'usage', 'channel', 'email', 'tg', 'decl', 'minor'].forEach(function (k) { err(k, ''); });
    if (!f.first.value.trim()) bad('first', T.firsthelp); else if (f.first.value.length > 80) bad('first', T.max80);
    if (!f.last.value.trim()) bad('last', T.lasthelp); else if (f.last.value.length > 80) bad('last', T.max80);
    if (!f.country.value) bad('country', T.countryerror);
    if (!f.usage_type.value) bad('usage', T.usage_err);
    var ch = f.channel.value;
    if (!ch) bad('channel', T.channelerror);
    else if (ch === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) bad('email', T.emailerror);
    if (!(f.age_declaration.checked && f.terms.checked && f.privacy_ack.checked && f.territory_ok.checked)) bad('decl', T.errterms);
    if (first && first.scrollIntoView) first.scrollIntoView({ block: 'center' });
    return ok;
  }
  // Corpo della richiesta come da API pubblica del server licenze (SERVER_LICENZE_API_PUBBLICA.md).
  function payload() {
    var f = form.elements, ch = f.channel.value;
    var body = { first_name: f.first.value.trim(), last_name: f.last.value.trim(), country: f.country.value, channel: ch,
      territory_ok: !!f.territory_ok.checked, lang: lang,
      adult: !!f.age_declaration.checked, accept_terms: !!f.terms.checked, accept_privacy: !!f.privacy_ack.checked,
      news: !!f.product.checked, fundraising: !!f.fundraising.checked, data_use: !!f.improve.checked, collab: !!f.collabconsent.checked,
      website: f.website.value };
    var C = CFG.conditions || {}, h = (C.sha256 || {})[lang] || '';
    body.usage_type = f.usage_type.value; body.conditions_version = C.version || ''; body.conditions_sha256 = h;   // impronta del testo delle condizioni mostrato nella lingua scelta
    if (ch === 'email') body.email = f.email.value.trim();   // con Telegram non si invia l'email
    return body;
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!validate()) return;
    var out = document.getElementById('modulo-out'); out.hidden = false;
    if (CFG.enabled && !/^[0-9a-f]{64}$/.test(payload().conditions_sha256)) { out.textContent = T.errsend; out.className = 'v-out v-bad'; return; }   // senza impronta delle condizioni il server rifiuterebbe
    if (!CFG.enabled) { out.textContent = form.getAttribute('data-off'); out.className = 'v-out v-warn'; return; }
    fetch(CFG.apiBase + '/api/v1/public/license-requests', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload()) })
      .then(function (r) { return r.json().then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (r) {
        out.innerHTML = '';
        if (r.s >= 200 && r.s < 300 && r.j) {
          out.className = 'v-out v-ok';
          var p = document.createElement('p');
          // paese fuori lista bianca: review:"pending" + review_message del server (nella lingua scelta), la chiave non arriva subito
          if (r.j.review === 'pending' && r.j.review_message) p.textContent = String(r.j.review_message);
          else if (r.j.review === 'pending') p.textContent = T.review;
          else p.textContent = T.almost + ' ' + T.sent + ' ' + (r.j.status === 'telegram_link' ? T.senttg : T.sentemail);
          out.appendChild(p);
          if (r.j.status === 'telegram_link' && /^https:\/\/t\.me\//.test(r.j.telegram_link || '')) {
            var a = document.createElement('a'); a.className = 'button button-coral'; a.href = r.j.telegram_link; a.rel = 'noreferrer'; a.textContent = T.tgbutton; out.appendChild(a);
          }
          form.hidden = true; form.parentNode.appendChild(out);
        } else {
          out.className = 'v-out v-bad';
          var d = r.j && r.j.detail; out.textContent = (d && d.message) || T.errsend;   // 403 territory_excluded: messaggio nella lingua scelta
        }
      }).catch(function () { out.className = 'v-out v-bad'; out.textContent = T.errnetwork; });
  });
  window.DSModulo = { validate: validate, payload: payload };
})();
