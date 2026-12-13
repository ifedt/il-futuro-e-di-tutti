# Il Futuro è di Tutti APS-ETS

Il sito statico è servito da GitHub Pages sul dominio `ilfuturoeditutti.it`, a partire dalla radice di `main`.

## Aggiornamenti

- I testi delle pagine istituzionali sono in `tools/testi_sito.py`. I testi dei percorsi DonorScribe e delle donazioni sono in `tools/testi_donorscribe.py`, `tools/testi_revisione_donorscribe.py` e nei file JSON di `tools/`.
- Rigenera le pagine con `python3 tools/genera_pagine.py`. I frammenti italiani in `contenuti/` vengono rigenerati insieme alle relative pagine.
- Dopo una modifica intenzionale ai percorsi protetti, aggiorna il manifesto con `python3 tools/percorsi_protetti.py snapshot` e controlla con `python3 tools/percorsi_protetti.py check`.
- I file legali `.txt` conservano le versioni associate alle accettazioni. Prima di pubblicare nuove versioni delle condizioni, coordina i file, le impronte del modulo e il servizio licenze.

## Verifiche locali

Avvia `python3 -m http.server 8765` dalla radice del repository. I tre script `*-e2e.js` in `tools/test/` usano Playwright e risposte simulate per licenze, download e pagamenti. I test unitari del verificatore si eseguono con `node --test tools/test/*.test.js`.
