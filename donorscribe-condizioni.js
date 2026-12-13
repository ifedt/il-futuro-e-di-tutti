/* Mostra il testo delle condizioni d'uso (file .txt identico byte per byte a quello di cui si è calcolata l'impronta). */
(function () { var el = document.getElementById('cond-text'); if (!el) return;
  fetch(el.getAttribute('data-src')).then(function (r) { return r.text(); }).then(function (x) { el.textContent = x; }).catch(function () {}); })();
