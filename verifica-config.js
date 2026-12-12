/* Configurazione della pagina «Verifica il file».
   Produzione (provvisoria, il repo pubblico ifedt/donorscribe-rilasci va ancora creato con il sì di Rosa):
   elenco, firma e chiave sul canale pubblico raw.githubusercontent.com (CORS aperto; gli asset delle release di github.com no).
   La chiave pubblica è incorporata qui: un elenco sostituito non supera la firma.
   Prova: aggiungere ?prova=1 all'indirizzo usa l'elenco e la chiave di PROVA ospitati qui (da togliere prima della pubblicazione). */
(function () {
  var prova = /[?&]prova=1/.test(location.search);
  window.DS_VERIFICA = prova ? {
    manifestUrl: '/software/donorscribe/verifica/prova/manifest.json',
    sigUrl: '/software/donorscribe/verifica/prova/manifest.json.sig',
    publicKey: 'BOlRFLuqmRuAaV62uRVcPYrul7zX+IDSEIMUH6GGA40='
  } : {
    manifestUrl: 'https://raw.githubusercontent.com/ifedt/donorscribe-rilasci/main/verifica/manifest.json',
    sigUrl: 'https://raw.githubusercontent.com/ifedt/donorscribe-rilasci/main/verifica/manifest.json.sig',
    publicKey: 'z2nQIQ5iMdPe8ssT8SSRwJ3lI2Szz17RdYE0cJhczjo='
  };
})();
