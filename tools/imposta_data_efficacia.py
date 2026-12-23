#!/usr/bin/env python3
"""Fissa in un solo passaggio la data di efficacia di Condizioni e Privacy e ricalcola le impronte.
Uso: python3 tools/imposta_data_efficacia.py GG/MM/AAAA
Riscrive la riga «Versione … · Data di efficacia …» di legale/condizioni-<versione attiva>-xx.txt (riga 3) e dell'informativa privacy in uso (riga 2),
poi lancia imposta_condizioni.py: ricalcola le 5 impronte SHA-256, aggiorna modulo-config.js, rigenera le pagine, fa lo snapshot e STAMPA il CONDITIONS_REGISTRY
da dare al server licenze PRIMA di pubblicare il sito."""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = sys.argv[1] if len(sys.argv) > 1 else ""
if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", d): sys.exit("uso: imposta_data_efficacia.py GG/MM/AAAA")
ver = open(os.path.join(ROOT, "tools", "versione_condizioni.txt")).read().strip()
priv = {"v6.6": "informativa-privacy-v3.4"}.get(ver)
if not priv: sys.exit("versione condizioni non prevista: " + ver)
def fix(path, line_no):
    L = open(path, encoding="utf-8").read().split("\n")
    assert re.search(r"\d{2}[/.]\d{2}[/.]\d{4}", L[line_no]), (path, L[line_no])
    L[line_no] = re.sub(r"\d{2}[/.]\d{2}[/.]\d{4}", d, L[line_no])
    open(path, "w", encoding="utf-8", newline="").write("\n".join(L))
for l in ["it", "en", "fr", "de", "es"]:
    fix(os.path.join(ROOT, "legale", f"condizioni-{ver}-{l}.txt"), 2)
    fix(os.path.join(ROOT, "legale", f"{priv}-{l}.txt"), 1)
subprocess.check_call([sys.executable, os.path.join(ROOT, "tools", "imposta_condizioni.py"), ver])
