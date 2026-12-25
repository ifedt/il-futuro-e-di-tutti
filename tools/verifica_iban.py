#!/usr/bin/env python3
"""Controllo dell'IBAN dell'associazione sul sito.

Cerca ogni IBAN italiano nelle pagine e fallisce se ne trova uno diverso da quello atteso (IBAN_ATTESO).
Con --live legge anche le pagine pubblicate: serve per accorgersi subito di una sostituzione dell'IBAN.
Il valore atteso va tenuto FUORI da questo repository (variabile d'ambiente o segreto del controllo programmato):
chi puo' modificare il sito puo' modificare anche un file qui dentro.
Uso:  IBAN_ATTESO=IT.... python tools/verifica_iban.py [--live]
"""
import os
import re
import sys
import urllib.request
from pathlib import Path

IBAN_RE = re.compile(r"\bIT\d{2}[A-Z]\d{10}[A-Z0-9]{12}\b")
ROOT = Path(__file__).resolve().parent.parent
EXT = {".html", ".js", ".json", ".md", ".txt"}
SALTA = {".git", "node_modules", "_next"}


def trovati_nel_testo(testo: str) -> set:
    return set(IBAN_RE.findall(testo.replace(" ", "").replace("\u00a0", "")))


def locale() -> dict:
    out = {}
    for p in ROOT.rglob("*"):
        if p.is_file() and p.suffix in EXT and not (set(p.relative_to(ROOT).parts) & SALTA):
            try:
                t = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            f = trovati_nel_testo(t)
            if f:
                out[p.relative_to(ROOT).as_posix()] = f
    return out


def live(pagine, base="https://ilfuturoeditutti.it/") -> dict:
    out = {}
    for rel in pagine:
        url = base + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "controllo-iban"}), timeout=20) as r:
                out[url] = trovati_nel_testo(r.read().decode("utf-8", "ignore"))
        except Exception as e:
            out[url] = {f"ERRORE:{type(e).__name__}"}
    return out


def main(argv) -> int:
    atteso = os.environ.get("IBAN_ATTESO", "").replace(" ", "").upper()
    if not re.fullmatch(IBAN_RE.pattern, atteso):
        print("Manca IBAN_ATTESO (IBAN italiano senza spazi).")
        return 2
    risultati = locale()
    if "--live" in argv:
        risultati.update(live([p for p in risultati if p.endswith(".html")]))
    male = {k: v for k, v in risultati.items() if v - {atteso}}
    for k, v in male.items():
        print(f"DIVERSO in {k}: {sorted(v - {atteso})}")
    print(f"{len(risultati)} file/pagine con IBAN controllati; {len(male)} anomalie.")
    return 1 if male else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
