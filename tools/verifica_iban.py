#!/usr/bin/env python3
"""Controllo dell'IBAN dell'associazione sul sito.

Per ogni pagina:
  - cerca TUTTI gli IBAN di qualsiasi paese, nel testo e negli attributi (come quello che il pulsante «Copia IBAN» copia) (controllo a cifre di controllo, con spazi, trattini, spazi non separabili o
    tag HTML tra i gruppi) e segnala ogni IBAN diverso da quello atteso;
  - se la pagina mostra un IBAN, o e' una pagina con il riquadro dell'IBAN (id «iban-val»), deve mostrare quello atteso:
    altrimenti e' un'anomalia (IBAN tolto, spezzato o sostituito).
Con --live legge anche le pagine pubblicate. Senza pagine controllate il risultato e' un errore.
Il valore atteso (IBAN_ATTESO) va tenuto FUORI da questo repository (segreto del controllo programmato):
chi puo' modificare il sito puo' modificare anche un file qui dentro.
Limite: un IBAN costruito da uno script nella pagina (non scritto nel testo) non si vede.
Uso:  IBAN_ATTESO=IT.... python tools/verifica_iban.py [--live]
Esito: 0 tutto bene, 1 anomalie, 2 valore atteso mancante o non valido.
"""
import html
import os
import re
import sys
import urllib.request
from pathlib import Path

LUNGHEZZE = {"AD": 24, "AT": 20, "BE": 16, "BG": 22, "CH": 21, "CY": 28, "CZ": 24, "DE": 22, "DK": 18, "EE": 20, "ES": 24,
             "FI": 18, "FR": 27, "GB": 22, "GI": 23, "GR": 27, "HR": 21, "HU": 28, "IE": 22, "IS": 26, "IT": 27, "LI": 21,
             "LT": 20, "LU": 20, "LV": 21, "MC": 27, "MT": 31, "NL": 18, "NO": 15, "PL": 28, "PT": 25, "RO": 24, "SE": 24,
             "SI": 19, "SK": 24, "SM": 27, "VA": 22}
CANDIDATO = re.compile(r"\b([A-Z]{2}\d{2})((?:[ \-.]?[A-Z0-9]){11,30})")
RIQUADRO = "IBAN-VAL"                      # id del riquadro dell'IBAN nelle pagine di donazione (normalizzato in maiuscolo)
SOLO_TESTO = (".js", ".json", ".md", ".txt")
ROOT = Path(__file__).resolve().parent.parent
EXT = {".html", ".js", ".json", ".md", ".txt"}
SALTA = {".git", "node_modules", "_next", "tools", "tests", ".github"}


def iban_valido(s: str) -> bool:
    s = s.upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", s) or LUNGHEZZE.get(s[:2]) != len(s):
        return False
    n = "".join(str(int(c, 36)) for c in s[4:] + s[:4])
    return int(n) % 97 == 1


def normalizza(testo: str) -> str:
    """Testo visibile + valori degli attributi (es. data-copy del pulsante «Copia IBAN»), separati da spazi."""
    attributi = " ".join(a or b for a, b in re.findall(r'=\s*"([^"]*)"|=\s*\'([^\']*)\'', testo))
    t = re.sub(r"<[^>]+>", " ", testo) + " \n " + attributi
    return html.unescape(t).replace("\u00a0", " ").replace("\u202f", " ").upper()


def ibans_in(testo: str) -> set:
    out = set()
    for m in CANDIDATO.finditer(normalizza(testo)):
        pulito = re.sub(r"[ \-.]", "", m.group(1) + m.group(2))
        L = LUNGHEZZE.get(pulito[:2])
        if L and len(pulito) >= L and iban_valido(pulito[:L]):
            out.add(pulito[:L])
    return out


def esamina(testo: str, atteso: str, pagina_html: bool = True):
    """Ritorna (pertinente, anomalie): la pagina e' pertinente se mostra un IBAN o ha il riquadro dell'IBAN."""
    trovati = ibans_in(testo)
    pertinente = bool(trovati) or (pagina_html and RIQUADRO in testo.upper())
    anomalie = [f"IBAN diverso: {x}" for x in sorted(trovati - {atteso})]
    if pertinente and atteso not in trovati:
        anomalie.append("IBAN atteso assente")
    return pertinente, anomalie


def pagine_locali() -> dict:
    out = {}
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_file() and p.suffix in EXT and not (set(rel.parts) & SALTA):
            try:
                out[rel.as_posix()] = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
    return out


def pagine_live(rels, base="https://ilfuturoeditutti.it/") -> dict:
    out = {}
    for rel in rels:
        url = base + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "controllo-iban"}), timeout=20) as r:
                out[url] = r.read().decode("utf-8", "ignore")
        except Exception as e:
            out[url] = f"@@ERRORE {type(e).__name__}"
    return out


def controlla(pagine: dict, atteso: str) -> tuple:
    """Ritorna (pagine_pertinenti, {pagina: [anomalie]})."""
    male, pertinenti = {}, 0
    for nome, testo in pagine.items():
        if testo.startswith("@@ERRORE"):
            male[nome] = [testo[2:]]
            pertinenti += 1
            continue
        pert, an = esamina(testo, atteso, not nome.endswith(SOLO_TESTO))
        pertinenti += pert
        if an:
            male[nome] = an
    return pertinenti, male


def main(argv) -> int:
    atteso = os.environ.get("IBAN_ATTESO", "").replace(" ", "").upper()
    if not iban_valido(atteso):
        print("IBAN_ATTESO mancante o non valido.")
        return 2
    locali = pagine_locali()
    pertinenti, male = controlla(locali, atteso)
    if "--live" in argv:
        rels = [n for n, t in locali.items() if n.endswith(".html") and esamina(t, atteso)[0]]
        p2, m2 = controlla(pagine_live(rels), atteso)
        pertinenti += p2
        male.update(m2)
    for k, v in male.items():
        print(f"ANOMALIA in {k}: {v}")
    if pertinenti == 0:
        print("Nessuna pagina con IBAN controllata: errore.")
        return 1
    print(f"{pertinenti} pagine con IBAN controllate; {len(male)} anomalie.")
    return 1 if male else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
