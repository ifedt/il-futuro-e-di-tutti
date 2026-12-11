/* Configurazione della pagina «Verifica il file».
   MODALITÀ PROVA (attuale): elenco e chiave di prova, ospitati qui. NON usare in produzione.
   Produzione: elenco, firma e chiave sul canale pubblico (raw.githubusercontent.com ha CORS aperto; gli asset delle release di github.com no):
     manifestUrl: https://raw.githubusercontent.com/<utente>/<repo-pubblico>/main/<percorso>/manifest.json
     sigUrl:      .../manifest.json.sig
     publicKey:   z2nQIQ5iMdPe8ssT8SSRwJ3lI2Szz17RdYE0cJhczjo=   (chiave di rilascio, base64 raw Ed25519) */
window.DS_VERIFICA = {
  manifestUrl: '/software/donorscribe/verifica/prova/manifest.json',
  sigUrl: '/software/donorscribe/verifica/prova/manifest.json.sig',
  publicKey: 'BOlRFLuqmRuAaV62uRVcPYrul7zX+IDSEIMUH6GGA40='
};
