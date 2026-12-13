/* Configurazione della pagina «Verifica il file».
   Elenco e firma dell'installer sul sito stesso (stessa origine, nessun archivio esterno), in verifica/ufficiale/.
   La chiave pubblica è incorporata qui (e in chiave_pubblica.txt): un elenco sostituito non supera la firma. */
(function () {
  window.DS_VERIFICA = {
    manifestUrl: '/software/donorscribe/verifica/ufficiale/manifest.json',
    sigUrl: '/software/donorscribe/verifica/ufficiale/manifest.json.sig',
    publicKey: 'z2nQIQ5iMdPe8ssT8SSRwJ3lI2Szz17RdYE0cJhczjo='
  };
})();
