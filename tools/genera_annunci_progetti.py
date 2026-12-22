#!/usr/bin/env python3
"""Genera SOLO le pagine /sostieni-progetti/annunci/ (5 lingue): copia della pagina «Sostieni un progetto» SENZA il progetto 4 (casco),
con in alto il riquadro del consenso FACOLTATIVO alla misurazione degli annunci. Pagina per chi arriva dagli annunci a pagamento.
Parte dalle pagine già generate (python3 tools/genera_sostieni_progetti.py <lingua>); non riscrive nessun'altra pagina.
Uso: python3 tools/genera_annunci_progetti.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera_pagine as G
import genera_annunci as A

TRE = {"it": ("quattro", "tre"), "en": ("four", "three"), "fr": ("quatre", "trois"), "de": ("vier", "drei"), "es": ("cuatro", "tres")}


def base(l):
    return os.path.join(G.ROOT, *( [l] if l != "it" else [] ), "sostieni-progetti")


def build(l):
    page = open(os.path.join(base(l), "index.html"), encoding="utf-8").read()
    n_prima = page.count('<article class="sp-caso"')
    page, k = re.subn(r'<article class="sp-caso" id="casco">.*?</article>', "", page, count=1, flags=re.S)
    assert n_prima == 4 and k == 1 and page.count('<article class="sp-caso"') == 3, "struttura della pagina cambiata"
    testo = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S).lower()
    assert "vielight" not in testo and "casco" not in testo and "helmet" not in testo, "resta un riferimento al casco"
    a, b = TRE[l]
    page = page.replace(a, b, 1) if a in page else page
    marker = '<section class="volunteer-section" id="casi">'
    assert page.count(marker) == 1
    page = page.replace(marker, A.consent_block(l) + marker)
    page = page.replace("</head>", '<meta name="robots" content="noindex"/></head>', 1)
    # canonical: resta la pagina generale; la barra lingue resta sulla pagina annunci
    for x in G.LANGS:
        pre = "" if x == "it" else f"/{x}"
        page = page.replace(f'href="{pre}/sostieni-progetti/" hreflang="{x}"', f'href="{pre}/sostieni-progetti/annunci/" hreflang="{x}"')
    page = page.replace("</body>", A.ADS_SCRIPTS + "</body>", 1)
    return page


def main():
    for l in G.LANGS:
        out = os.path.join(base(l), "annunci", "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(build(l))
    print("ok", len(G.LANGS), "pagine /sostieni-progetti/annunci/")


if __name__ == "__main__":
    main()
