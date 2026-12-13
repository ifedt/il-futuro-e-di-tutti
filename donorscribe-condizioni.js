/* Mostra un testo legale (file .txt in Markdown, identico byte per byte a quello di cui si è calcolata l'impronta). Nessun HTML dal file: si costruisce solo con textContent. */
(function () {
  var box = document.getElementById('doc-text'); if (!box) return;
  function inline(parent, text) {
    text.split(/(\*\*[^*]+\*\*)/).forEach(function (part) {
      if (!part) return;
      if (part.slice(0, 2) === '**' && part.slice(-2) === '**') { var b = document.createElement('strong'); b.textContent = part.slice(2, -2); parent.appendChild(b); }
      else parent.appendChild(document.createTextNode(part));
    });
  }
  function render(src) {
    var lines = src.replace(/\r/g, '').split('\n'), i = 0, first = true;
    while (i < lines.length) {
      var ln = lines[i];
      if (!ln.trim()) { i++; continue; }
      var m = ln.match(/^(#{1,4})\s+(.*)$/);
      if (m) { if (!(first && m[1].length === 1)) { var h = document.createElement('h' + Math.min(Math.max(m[1].length + 1, 2), 4)); inline(h, m[2]); box.appendChild(h); } first = false; i++; continue; }
      first = false;
      if (/^\s*[-*]\s+/.test(ln)) { var ul = document.createElement('ul'); while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) { var li = document.createElement('li'); inline(li, lines[i].replace(/^\s*[-*]\s+/, '')); ul.appendChild(li); i++; } box.appendChild(ul); continue; }
      if (/^\s*\|/.test(ln)) {
        var tb = document.createElement('table'); tb.className = 'ds-doc-table'; var rows = [];
        while (i < lines.length && /^\s*\|/.test(lines[i])) { rows.push(lines[i]); i++; }
        rows.forEach(function (r, ri) { if (/^\s*\|[\s:|-]+\|?\s*$/.test(r)) return; var tr = document.createElement('tr'); r.trim().replace(/^\||\|$/g, '').split('|').forEach(function (c) { var td = document.createElement(ri === 0 ? 'th' : 'td'); inline(td, c.trim()); tr.appendChild(td); }); tb.appendChild(tr); });
        box.appendChild(tb); continue;
      }
      var p = document.createElement('p'), firstLine = true;
      while (i < lines.length && lines[i].trim() && !/^(#{1,4}\s|\s*[-*]\s+|\s*\|)/.test(lines[i])) { if (!firstLine) p.appendChild(document.createElement('br')); inline(p, lines[i]); firstLine = false; i++; }
      box.appendChild(p);
    }
  }
  fetch(box.getAttribute('data-src')).then(function (r) { return r.text(); }).then(render).catch(function () {});
})();
