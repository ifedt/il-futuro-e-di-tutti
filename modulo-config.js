/* Configurazione del modulo licenza. Invio ACCESO (server online dal 12/12). Senza impronta delle condizioni (sha256 qui sotto) il modulo non spedisce. */
window.DS_MODULO = { enabled: true, apiBase: 'https://licenze.ilfuturoeditutti.it',
  // condizioni d'uso v6: impronta SHA-256 (esadecimale minuscolo) del testo mostrato in ciascuna lingua. Condizioni v6.2 (13/12/2026), impronte dei file approvati: se il testo pubblicato cambia, vanno ricalcolate.
  conditions: { version: 'v6.5', sha256: { it: 'd7fd350246873b37fca710d0b606504733bb2e2fdc5d9437883a5ba9cf7ff468', en: 'c9ccc7be89bd447448274cbd1b4e4ce296c831c3ffacc3feff6a3a96be299005', fr: '2cbf83222005b9d31188b5d192316d5a1a3c8c126e70333299107cd8824e92ce', de: '55dc553caa90ec062bcf22761ee17d478ac7d06e5a3e60337c0984a2376769c8', es: '8d8d58b74b470db7a893aa8a6d1f3df16387f4cef52875a1fc896e213116cc87' } },
  privacy: { version: 'v3.3' }, withdrawal: true };
