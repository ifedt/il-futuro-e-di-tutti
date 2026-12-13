/* Configurazione della pagina «Verifica il file».
   Produzione: elenco e firma dell'installer sul sito stesso (stessa origine, nessun archivio esterno), in verifica/ufficiale/.
   La chiave pubblica è incorporata qui (e in chiave_pubblica.txt): un elenco sostituito non supera la firma.
   Prova: aggiungere ?prova=1 all'indirizzo usa l'elenco e la chiave di PROVA ospitati qui (da togliere prima della pubblicazione). */
(function () {
  var prova = /[?&]prova=1/.test(location.search);
  window.DS_VERIFICA = prova ? {
    manifestUrl: '/software/donorscribe/verifica/prova/manifest.json',
    sigUrl: '/software/donorscribe/verifica/prova/manifest.json.sig',
    publicKey: 'BOlRFLuqmRuAaV62uRVcPYrul7zX+IDSEIMUH6GGA40='
  } : {
    manifestUrl: '/software/donorscribe/verifica/ufficiale/manifest.json',
    sigUrl: '/software/donorscribe/verifica/ufficiale/manifest.json.sig',
    publicKey: 'z2nQIQ5iMdPe8ssT8SSRwJ3lI2Szz17RdYE0cJhczjo='
  };
})();
