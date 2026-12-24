#!/usr/bin/env python3
"""Percorsi del sito generati/gestiti da noi (non da ChatGPT Sites) e controllo che un'esportazione non li abbia toccati.
Uso:  python3 tools/percorsi_protetti.py snapshot   (dopo una modifica voluta: aggiorna tools/percorsi_protetti.sha256)
      python3 tools/percorsi_protetti.py check      (dopo aver importato un'esportazione: segnala file mancanti o diversi)"""
import hashlib, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["", "en/", "fr/", "de/", "es/"]
PATTERNS = ["software/donorscribe/**", "attiva/**", "dona/**", "legale/**", "accanto/orientamento/**", "donorscribe*.js", "donorscribe*.css", "*-config.js", "tools/**"] + [f"{l}{d}/**" for l in LANGS[1:] for d in ("software/donorscribe", "attiva", "dona", "legale")]
LIST = os.path.join(ROOT, "tools", "percorsi_protetti.sha256")

def files():
    out = set()
    for pat in PATTERNS:
        for f in glob.glob(os.path.join(ROOT, pat), recursive=True):
            if os.path.isfile(f) and "__pycache__" not in f and not f.endswith("percorsi_protetti.sha256"): out.add(os.path.relpath(f, ROOT))
    return sorted(out)

def h(rel): return hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "snapshot":
        open(LIST, "w").write("".join(f"{h(f)}  {f}\n" for f in files())); print("ok", len(files()), "file")
    else:
        want = dict((l.split("  ", 1)[1].strip(), l.split("  ", 1)[0]) for l in open(LIST))
        bad = [f for f, x in want.items() if not os.path.exists(os.path.join(ROOT, f)) or h(f) != x]
        print("MANCANTI O CAMBIATI:" if bad else "ok: nessun percorso protetto toccato", *bad, sep="\n  "); sys.exit(1 if bad else 0)
