/* DonorScribe — modulo di richiesta licenza (lato browser). Codice aperto, nessuna libreria.
   Controlla i campi, il paese (paesi esclusi) e prepara la richiesta. L'invio al server licenze resta SPENTO
   finché DS_MODULO.enabled è false (server non ancora online). I nomi dei campi inviati vanno allineati con docs/SERVER_LICENZE_API_PUBBLICA.md. */
(function () {
  'use strict';
  var CFG = window.DS_MODULO || {}, form = document.getElementById('modulo'); if (!form) return;
  var T = JSON.parse(form.getAttribute('data-testi')), lang = document.documentElement.lang || 'it';
  // Trappola anti-robot: il campo di testo «website» nell'HTML lo compilano da soli i browser (autocompilazione) e la richiesta veniva scartata.
  // Lo tolgo dal modulo appena parte la pagina e uso una casella nascosta creata qui: i browser non compilano le caselle, i robot si'.
  (function () { var t = form.querySelector('.f-trap'); if (t && t.parentNode) t.parentNode.removeChild(t);
    var d = document.createElement('div'); d.className = 'f-trap'; d.setAttribute('aria-hidden', 'true');
    d.innerHTML = '<input type="checkbox" name="hp_confirm" tabindex="-1" autocomplete="off"/>'; form.appendChild(d); })();
  var CODES = 'AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY QA RE RO RS RU RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW'.split(' ');
  var allowed = (CFG.allowed || ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','NO','CH','GB','IS','LI']).slice();
  var sel = form.elements.country, names;
  try { names = new Intl.DisplayNames([lang], { type: 'region' }); } catch (e) { names = { of: function (c) { return c; } }; }
  var opts = CODES.map(function (c) { return [c, names.of(c) || c]; }).sort(function (a, b) { return a[1].localeCompare(b[1], lang); });
  opts.forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op); });
  // paesi esclusi: elenco ufficiale dal server, se raggiungibile (altrimenti quello di configurazione)
  if (CFG.enabled && CFG.apiBase) fetch(CFG.apiBase + '/api/v1/public/config').then(function (r) { return r.json(); }).then(function (c) { if (c && c.allowed_countries && c.allowed_countries.length) allowed = c.allowed_countries; syncCountry(); }).catch(function () {});

  function syncCountry() { document.getElementById('terr-block').hidden = !sel.value || allowed.indexOf(sel.value) >= 0; }
  sel.addEventListener('change', syncCountry); syncCountry();

  function err(id, msg) { var el = document.getElementById('err-' + id); if (el) { el.textContent = msg || ''; el.hidden = !msg; } return !msg; }
  // Dalla v6.3 (art. 12) la richiesta ha DUE manifestazioni: accettazione generale e approvazione specifica (accept_specific). Con v6.2 il blocco resta nascosto.
  function specificOn() { return /^v6\.([3-9]|[1-9][0-9])$/.test((CFG.conditions || {}).version || ''); }   // v6.3 e successive: seconda casella
  var rowSpecific = document.getElementById('row-specific'); if (rowSpecific) rowSpecific.hidden = !specificOn();
  // Comando «spunta le dichiarazioni»: spunta/toglie le 5 dichiarazioni (ognuna resta una casella distinta). Limiti noti e approvazione specifica NON sono compresi.
  var allBox = document.getElementById('chk-all'), DECL = ['nonprof', 'age_declaration', 'terms', 'privacy_ack', 'territory_ok'];
  function declBoxes() { return DECL.map(function (n) { return form.elements[n]; }).filter(Boolean); }
  function syncAll() { var b = declBoxes(); if (allBox) allBox.checked = b.length > 0 && b.every(function (x) { return x.checked; }); }
  if (allBox) {
    allBox.addEventListener('change', function () { declBoxes().forEach(function (x) { x.checked = allBox.checked; }); });
    declBoxes().forEach(function (x) { x.addEventListener('change', syncAll); });
  }
  function validate() {
    var f = form.elements, ok = true, first = null;
    function bad(id, msg) { ok = false; err(id, msg); if (!first) first = document.getElementById('row-' + id) || document.getElementById(id); }
    ['first', 'last', 'country', 'usage', 'nonprof', 'limits', 'email', 'decl', 'minor', 'specific'].forEach(function (k) { err(k, ''); });
    if (!f.first.value.trim()) bad('first', T.firsthelp); else if (f.first.value.length > 80) bad('first', T.max80);
    if (!f.last.value.trim()) bad('last', T.lasthelp); else if (f.last.value.length > 80) bad('last', T.max80);
    if (!f.country.value) bad('country', T.countryerror);
    if (f.usage_type) { if (!f.usage_type.value) bad('usage', T.usage_err); }   // fino alla v6.4
    if (f.nonprof && !f.nonprof.checked) bad('nonprof', form.getAttribute('data-errnonprof'));   // dalla v6.5: dichiarazione di uso non professionale
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) bad('email', T.emailerror);
    if (!(f.age_declaration.checked && f.terms.checked && f.privacy_ack.checked && f.territory_ok.checked)) bad('decl', T.errterms);
    if (f.accept_limits && !f.accept_limits.checked) bad('limits', form.getAttribute('data-errlimits'));   // dalla v6.5: presa d'atto dei limiti noti
    if (specificOn() && !f.accept_specific.checked) bad('specific', form.getAttribute('data-errspecific'));   // Condizioni v6.3: seconda casella, distinta dalla prima
    if (first && first.scrollIntoView) first.scrollIntoView({ block: 'center' });
    return ok;
  }
  // Corpo della richiesta come da API pubblica del server licenze (SERVER_LICENZE_API_PUBBLICA.md).
  function payload() {
    var f = form.elements;
    var body = { first_name: f.first.value.trim(), last_name: f.last.value.trim(), country: f.country.value, channel: 'email',
      territory_ok: !!f.territory_ok.checked, lang: lang,
      adult: !!f.age_declaration.checked, accept_terms: !!f.terms.checked, accept_privacy: !!f.privacy_ack.checked,
      news: !!f.product.checked, fundraising: !!f.fundraising.checked, data_use: !!f.improve.checked, collab: !!f.collabconsent.checked,
      trap: !!(f.hp_confirm && f.hp_confirm.checked) };
    var C = CFG.conditions || {}, h = (C.sha256 || {})[lang] || '';
    body.usage_type = f.usage_type ? f.usage_type.value : 'personale'; body.conditions_version = C.version || ''; body.conditions_sha256 = h;   // impronta del testo delle condizioni mostrato nella lingua scelta
    if ((CFG.privacy || {}).version) body.privacy_version = CFG.privacy.version;   // versione dell'informativa (v3.2): si accende in modulo-config.js solo quando il server la accetta
    if (f.accept_limits) body.accept_limits = !!f.accept_limits.checked;   // v6.5: atto distinto, registrato dal server
    if (specificOn()) body.accept_specific = !!f.accept_specific.checked;   // il codice monouso lo gestisce il server, con una sua pagina
    body.email = f.email.value.trim();   // il canale di conferma è solo l'email
    return body;
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!validate()) return;
    var out = document.getElementById('modulo-out'); out.hidden = false;
    if (CFG.enabled && !/^[0-9a-f]{64}$/.test(payload().conditions_sha256)) { out.textContent = T.errsend; out.className = 'v-out v-bad'; return; }   // senza impronta delle condizioni il server rifiuterebbe
    if (!CFG.enabled) { out.textContent = form.getAttribute('data-off'); out.className = 'v-out v-warn'; return; }
    if (form.getAttribute('data-sending') === '1') return;   // un solo invio alla volta: un clic ripetuto (o Invio + clic) non crea più richieste
    var sendBtn = form.querySelector('button[type=submit]');
    var unlock = function () { form.removeAttribute('data-sending'); if (sendBtn) { sendBtn.disabled = false; sendBtn.removeAttribute('aria-busy'); } };
    form.setAttribute('data-sending', '1'); if (sendBtn) { sendBtn.disabled = true; sendBtn.setAttribute('aria-busy', 'true'); }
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
          else p.textContent = T.almost + ' ' + T.sent + ' ' + T.sentemail;
          try { sessionStorage.setItem('ds_lic', '1'); } catch (x) {}
          out.appendChild(p);
          if (specificOn() && r.j.review !== 'pending') { var q = document.createElement('p'); q.textContent = form.getAttribute('data-codenote'); out.appendChild(q); }   // v6.3: avviso del codice monouso (email separata)
          form.hidden = true; form.parentNode.appendChild(out);   // inviato: il modulo resta bloccato
        } else {
          unlock();
          out.className = 'v-out v-bad';
          var d = r.j && r.j.detail; out.textContent = (d && d.message) || T.errsend;   // 403 territory_excluded: messaggio nella lingua scelta
        }
      }).catch(function () { unlock(); out.className = 'v-out v-bad'; out.textContent = T.errnetwork; });
  });
  window.DSModulo = { validate: validate, payload: payload };
})();

// Chi arriva da qui (pagine della licenza) e va alla pagina delle donazioni porta l'etichetta di provenienza «licenza»: nessun dato personale, nessun cookie.
(function () { if (typeof document === 'undefined') return;
  function go() { var a = document.querySelectorAll('a[href]'); for (var i = 0; i < a.length; i++) { var h = a[i].getAttribute('href') || '';
    if (/^(?:https?:\/\/[^\/]+)?(?:\/(?:en|fr|de|es))?\/dona\/?$/.test(h)) a[i].setAttribute('href', h.replace(/\/?$/, '/') + '?src=licenza'); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
