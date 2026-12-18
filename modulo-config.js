/* Configurazione del modulo licenza. Invio ACCESO (server online dal 12/12). Senza impronta delle condizioni (sha256 qui sotto) il modulo non spedisce. */
window.DS_MODULO = { enabled: true, apiBase: 'https://licenze.ilfuturoeditutti.it',
  // condizioni d'uso v6: impronta SHA-256 (esadecimale minuscolo) del testo mostrato in ciascuna lingua. Condizioni v6.2 (13/12/2026), impronte dei file approvati: se il testo pubblicato cambia, vanno ricalcolate.
  conditions: { version: 'v6.5', sha256: { it: '027799cb5939f3688dfcf4fc99d7010a4e04ee49d220a334df4111413cec0672', en: 'fbbf7cf27e2d91481951bb4b1674e9e03d04e6af8a9e989fa28e3581233697eb', fr: 'b7c3979a0dcc3e02ed96e66428eb3f1de6a3977819a8d8b7c68c422663a6ca75', de: '63d967d97835bea3c6e4e5ecbd28039665e3011ee321f1085f5b1738d9337cd0', es: '3ce810ff38a61443266a16708870616323de91f132062e4a0b51b5b711ce5b3a' } },
  privacy: { version: 'v3.3' }, withdrawal: true };
