#!/usr/bin/env python3
"""Interruttore unico delle Condizioni: v6.2, v6.3 (art. 12 con approvazione specifica), v6.4 (art. 9 LGPL) o successive.
Uso:  python3 tools/imposta_condizioni.py v6.3     (poi: genera_pagine.py e percorsi_protetti.py snapshot sono già eseguiti da qui)
Cambia in un colpo solo: pagine Condizioni (5 lingue), modulo-config.js (versione + 5 impronte SHA-256 dei BYTE dei .txt), tools/versione_condizioni.txt.
Va usato SOLO quando il server licenze ha CONDITIONS_REGISTRY con le stesse impronte (stampate qui) e dopo la scheda di Rosa."""
import hashlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["it", "en", "fr", "de", "es"]
ver = sys.argv[1] if len(sys.argv) > 1 else ""
if not re.fullmatch(r"v\d+\.\d+", ver) or not os.path.exists(os.path.join(ROOT, "legale", f"condizioni-{ver}-it.txt")): sys.exit("uso: imposta_condizioni.py vX.Y (con i 5 file legale/condizioni-vX.Y-xx.txt)")
h = {}
for l in LANGS:
    h[l] = hashlib.sha256(open(os.path.join(ROOT, "legale", f"condizioni-{ver}-{l}.txt"), "rb").read()).hexdigest()
cfg = os.path.join(ROOT, "modulo-config.js"); s = open(cfg, encoding="utf-8").read()
blk = "conditions: { version: '%s', sha256: { %s } }" % (ver, ", ".join(f"{l}: '{h[l]}'" for l in LANGS))
s, n = re.subn(r"conditions: \{ version: '[^']*', sha256: \{[^}]*\} \}", blk, s)
assert n == 1, "blocco conditions non trovato"
open(cfg, "w", encoding="utf-8").write(s)
open(os.path.join(ROOT, "tools", "versione_condizioni.txt"), "w").write(ver + "\n")
subprocess.check_call([sys.executable, os.path.join(ROOT, "tools", "genera_pagine.py")])
subprocess.check_call([sys.executable, os.path.join(ROOT, "tools", "percorsi_protetti.py"), "snapshot"])
print("Condizioni:", ver); print("CONDITIONS_REGISTRY =", '{"%s":{%s}}' % (ver, ",".join(f'"{l}":"{h[l]}"' for l in LANGS)))
