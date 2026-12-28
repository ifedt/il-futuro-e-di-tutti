// Toglie l'invito di fine anno dopo la scadenza (fine del 31/12/2026, ora di Roma = 23:00 UTC).
// Ripete il controllo se la pagina rimpiazza il contenuto (home in italiano).
(function(){
  function pulisci(){var n=Date.now();document.querySelectorAll('.sx-yearend[data-until]').forEach(function(e){if(n>=Date.parse(e.getAttribute('data-until')))e.remove();});}
  pulisci();
  if(window.MutationObserver&&document.body){new MutationObserver(pulisci).observe(document.body,{childList:true,subtree:true});}
})();
