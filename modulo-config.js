/* Configurazione del modulo licenza. INVIO SPENTO finché il server licenze (https://licenze.ilfuturoeditutti.it) non è online e il CORS non è confermato. */
window.DS_MODULO = { enabled: false, apiBase: 'https://licenze.ilfuturoeditutti.it',
  // condizioni d'uso v6: impronta SHA-256 (esadecimale minuscolo) del testo mostrato in ciascuna lingua. DA COMPILARE alla pubblicazione della pagina delle condizioni.
  conditions: { version: 'v6', sha256: { it: '', en: '', fr: '', de: '', es: '' } } };
