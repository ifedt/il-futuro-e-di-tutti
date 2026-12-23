/* Configurazione del modulo licenza. Invio ACCESO (server online dal 12/12). Senza impronta delle condizioni (sha256 qui sotto) il modulo non spedisce. */
window.DS_MODULO = { enabled: true, apiBase: 'https://licenze.ilfuturoeditutti.it',
  // condizioni d'uso v6: impronta SHA-256 (esadecimale minuscolo) del testo mostrato in ciascuna lingua. Condizioni v6.2 (13/12/2026), impronte dei file approvati: se il testo pubblicato cambia, vanno ricalcolate.
  conditions: { version: 'v6.6', sha256: { it: '650f58da44446d0d7d7b22c433ad0e1540530423cf5a7f9c07ca7f31da325d56', en: 'ee1475a97a8db2c2bdd3fe52a1b96fb1205c840a6a3b9d7f77684a5ccc0d2238', fr: 'd6c23e2e4856eab416b38a67d79a869a0266dbf118ab8ea3d3b16a7c827f06d0', de: 'c28de4c95c2d3dcd67cd7342eb01b0b852d7bae9dd83513334fdc0cedc514fad', es: '852fff28f16da295af6c3e3f169997f91dac2b61477c4f644987fedb9c0f13fe' } },
  privacy: { version: 'v3.4' }, withdrawal: true,
  // Google Pay nelle donazioni con carta (SumUp Payment Widget). Vuoto = spento. Si compila con il merchantId che Google rilascia dopo la registrazione del dominio (vedi docs SumUp, Payment wallets).
  googlePay: { merchantId: '', merchantName: 'Il Futuro è di Tutti APS-ETS' } };
