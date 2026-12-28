/* Testi legali a tendina nel modulo di richiesta licenza. Carica gli stessi file di testo delle pagine (nessun cambio di contenuto);
   il testo è inserito solo con textContent. Senza questo script restano i collegamenti alle pagine complete. */
(function () {
  'use strict';
  var mount = document.getElementById('tendine-legali'); if (!mount) return;
  var lang = document.documentElement.lang || 'it', cfg = window.DS_MODULO || {};
  var L = {
    it: ['Leggi le Condizioni d’uso complete', 'Leggi l’Informativa privacy', 'Apri la pagina completa delle Condizioni', 'Apri la pagina completa dell’Informativa'],
    en: ['Read the full Terms of Use', 'Read the Privacy Notice', 'Open the full Terms of Use page', 'Open the full Privacy Notice page'],
    fr: ['Lire les Conditions d’utilisation complètes', 'Lire la Politique de confidentialité', 'Ouvrir la page complète des Conditions d’utilisation', 'Ouvrir la page complète de la Politique de confidentialité'],
    de: ['Die vollständigen Nutzungsbedingungen lesen', 'Die Datenschutzerklärung lesen', 'Vollständige Seite der Nutzungsbedingungen öffnen', 'Vollständige Seite der Datenschutzerklärung öffnen'],
    es: ['Leer las Condiciones de uso completas', 'Leer la Política de privacidad', 'Abrir la página completa de las Condiciones de uso', 'Abrir la página completa de la Política de privacidad']
  }[lang] || null;
  if (!L) return;
  var pre = lang === 'it' ? '' : '/' + lang;
  var DOCS = [
    { t: L[0], f: '/legale/condizioni-' + ((cfg.conditions || {}).version || 'v6.6') + '-' + lang + '.txt', page: pre + '/legale/condizioni/', pt: L[2] },
    { t: L[1], f: '/legale/informativa-privacy-' + ((cfg.privacy || {}).version || 'v3.6') + '-' + lang + '.txt', page: pre + '/legale/privacy/', pt: L[3] }
  ];
  function inline(el, s) { s.split(/(\*\*[^*]+\*\*)/).forEach(function (p) { if (/^\*\*[^*]+\*\*$/.test(p)) { var b = document.createElement('strong'); b.textContent = p.slice(2, -2); el.appendChild(b); } else if (p) el.appendChild(document.createTextNode(p)); }); }
  function render(box, txt) {
    var ul = null;
    txt.split(/\r?\n/).forEach(function (ln) {
      var m, el;
      if (!ln.trim()) { ul = null; return; }
      if ((m = /^(#{1,4})\s+(.*)$/.exec(ln))) { ul = null; if (m[1].length === 1) return; el = document.createElement('h4'); inline(el, m[2]); box.appendChild(el); return; }
      if ((m = /^[-*]\s+(.*)$/.exec(ln))) { if (!ul) { ul = document.createElement('ul'); box.appendChild(ul); } el = document.createElement('li'); inline(el, m[1]); ul.appendChild(el); return; }
      ul = null; el = document.createElement('p'); inline(el, ln.replace(/^>\s?/, '').replace(/^\|/, '').replace(/\|$/, '').replace(/\s*\|\s*/g, ' · ')); box.appendChild(el);
    });
  }
  DOCS.forEach(function (d) {
    var det = document.createElement('details'), sum = document.createElement('summary'), box = document.createElement('div'), loaded = false;
    det.className = 'tendina-legale'; sum.textContent = d.t; box.className = 'tendina-corpo'; det.appendChild(sum); det.appendChild(box);
    var a = document.createElement('a'); a.href = d.page; a.textContent = d.pt;
    det.addEventListener('toggle', function () {
      if (!det.open || loaded) return; loaded = true; box.textContent = '…';
      fetch(d.f).then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (t) { box.textContent = ''; render(box, t); var p = document.createElement('p'); p.appendChild(a); box.appendChild(p); })
        .catch(function () { loaded = false; box.textContent = ''; var p = document.createElement('p'); p.appendChild(a); box.appendChild(p); });
    });
    mount.appendChild(det);
  });
})();
