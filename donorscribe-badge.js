/* Badge «Sostengo Il Futuro è di Tutti»: si genera nel browser (canvas), nessun dato inviato, nessun tracciamento.
   Compare sotto il ringraziamento dopo una donazione riuscita (evento ds:donation-paid). Il nome è facoltativo e l'importo non compare mai. */
(function () {
  'use strict';
  var box = document.getElementById('ds-pay'); if (!box) return;
  var lang = box.getAttribute('data-lang') || 'it', T = null;
  var PAGE = 'https://ilfuturoeditutti.it' + (lang === 'it' ? '' : '/' + lang) + '/dona/', LINK = PAGE + '?src=badge', SHOW = 'ilfuturoeditutti.it' + (lang === 'it' ? '' : '/' + lang) + '/dona';
  var LOGO = new Image(); LOGO.src = '/logo-il-futuro.jpg';
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function fit(ctx, txt, font, max, size) { do { ctx.font = font.replace('{s}', size); size -= 2; } while (ctx.measureText(txt).width > max && size > 24); return txt; }
  function heart(ctx, x, y, s, col) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(0, 0.3); ctx.bezierCurveTo(-1.1, -0.5, -0.5, -1.2, 0, -0.55); ctx.bezierCurveTo(0.5, -1.2, 1.1, -0.5, 0, 0.3); ctx.fillStyle = col; ctx.fill(); ctx.restore(); }
  function draw(cv, name) {
    var c = cv.getContext('2d'), W = 1200, H = 630, F = 'system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif';
    var g = c.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#184d3b'); g.addColorStop(1, '#2f7a5c'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    c.fillStyle = '#e8c9a0'; c.beginPath(); c.arc(1130, 70, 230, 0, 7); c.fill();
    c.fillStyle = '#fce9ec'; c.beginPath(); c.arc(1180, 520, 150, 0, 7); c.fill();
    c.fillStyle = 'rgba(255,255,255,.08)'; c.beginPath(); c.arc(80, 600, 260, 0, 7); c.fill();
    c.save(); c.shadowColor = 'rgba(0,0,0,.25)'; c.shadowBlur = 18; c.fillStyle = '#fff'; c.beginPath(); c.arc(1070, 150, 112, 0, 7); c.fill(); c.restore();
    if (LOGO.complete && LOGO.naturalWidth) { c.save(); c.beginPath(); c.arc(1070, 150, 112, 0, 7); c.clip(); c.drawImage(LOGO, 38, 38, 244, 244, 958, 38, 224, 224); c.restore(); } else { heart(c, 1070, 175, 90, '#823747'); }
    c.textBaseline = 'alphabetic'; c.fillStyle = '#fff';
    var y = 120;
    if (name) { fit(c, name, 'bold {s}px ' + F, 760, 72); c.fillText(name, 70, y); y += 70; } else { y = 150; }
    c.fillStyle = '#e8c9a0'; c.font = '600 46px ' + F; c.fillText(T.small, 70, y + 40);
    c.fillStyle = '#fff'; fit(c, T.org, 'bold {s}px ' + F, 940, 110); c.fillText(T.org, 70, y + 150);
    c.fillStyle = '#e9f2ec'; fit(c, T.tag, '{s}px ' + F, 900, 44); c.fillText(T.tag, 70, y + 220);
    c.fillStyle = '#fff'; var r = 44, bx = 70, by = 470, bw = 1060, bh = 100; c.beginPath(); c.moveTo(bx + r, by); c.arcTo(bx + bw, by, bx + bw, by + bh, r); c.arcTo(bx + bw, by + bh, bx, by + bh, r); c.arcTo(bx, by + bh, bx, by, r); c.arcTo(bx, by, bx + bw, by, r); c.closePath(); c.fill();
    c.fillStyle = '#2c3f3b'; c.font = '34px ' + F; var lw = c.measureText(T.url_label + ' ').width; c.fillText(T.url_label, bx + 36, by + 64);
    c.fillStyle = '#184d3b'; fit(c, SHOW, 'bold {s}px ' + F, bw - lw - 80, 40); c.fillText(SHOW, bx + 36 + lw + 8, by + 64);
  }
  function build() {
    var w = el('section', 'ds-badge'); w.setAttribute('aria-labelledby', 'ds-badge-h');
    var h = el('h3', '', T.title); h.id = 'ds-badge-h'; w.appendChild(h); w.appendChild(el('p', '', T.intro));
    var lab = el('label', 'ds-badge-name', T.name_label + ' '); var inp = el('input'); inp.type = 'text'; inp.maxLength = 40; inp.autocomplete = 'off'; inp.className = 'f-in'; lab.appendChild(inp); w.appendChild(lab); w.appendChild(el('small', '', T.name_hint));
    var cv = el('canvas'); cv.width = 1200; cv.height = 630; cv.setAttribute('role', 'img'); w.appendChild(cv);
    function refresh() { var n = inp.value.trim().slice(0, 40); draw(cv, n); cv.setAttribute('aria-label', n ? T.alt.replace('{nome}', n) : T.alt0); }
    inp.addEventListener('input', refresh); refresh(); if (!(LOGO.complete && LOGO.naturalWidth)) LOGO.addEventListener('load', refresh);
    var row = el('div', 'ds-badge-row'); var dl = el('button', 'button button-coral', T.download); dl.type = 'button';
    dl.addEventListener('click', function () { cv.toBlob(function (b) { if (!b) return; var a = el('a'); a.href = URL.createObjectURL(b); a.download = 'badge-futuro-di-tutti.png'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); }, 'image/png'); });
    row.appendChild(dl); w.appendChild(row);
    w.appendChild(el('p', 'ds-badge-sh', T.share_h));
    var tx = T.share_text, sr = el('div', 'ds-badge-row ds-badge-share');
    [['whatsapp', 'https://wa.me/?text=' + encodeURIComponent(tx + ' ' + LINK)], ['facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(LINK)], ['linkedin', 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(LINK)], ['email', 'mailto:?subject=' + encodeURIComponent(T.subject) + '&body=' + encodeURIComponent(tx + '\n\n' + LINK)]].forEach(function (s) {
      var a = el('a', 'ds-badge-' + s[0], T[s[0]]); a.href = s[1]; if (s[0] !== 'email') { a.target = '_blank'; a.rel = 'noopener noreferrer'; } sr.appendChild(a);
    });
    w.appendChild(sr); return w;
  }
  // Pagina /badge/: il badge si prepara subito, senza donazione né dati inviati.
  var host = document.getElementById('ds-badge-host');
  if (host) { fetch('/badge-testi.json').then(function (r) { return r.json(); }).then(function (j) { T = j[lang] || j.en; var w = build(); var h = w.querySelector('h3'); if (h) h.remove(); var i = w.querySelector('p'); if (i) i.remove(); host.appendChild(w); }).catch(function () {}); }
  document.addEventListener('ds:donation-paid', function () {
    setTimeout(function () {
      if (box.querySelector('.ds-badge')) return;
      fetch('/badge-testi.json').then(function (r) { return r.json(); }).then(function (j) { T = j[lang] || j.en; box.appendChild(build()); }).catch(function () {});
    }, 50);
  });
})();
