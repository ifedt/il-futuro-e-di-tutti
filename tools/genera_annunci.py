#!/usr/bin/env python3
"""Genera SOLO le pagine /natale/annunci/ (5 lingue): copia della pagina Natale con, in alto, il riquadro del consenso FACOLTATIVO alla misurazione
degli annunci e l'informativa breve. Non riscrive nessun'altra pagina (così non entra in conflitto con le modifiche ad altre pagine).
Testi: tools/testi_annunci.json (scritti da ChatGPT). Uso: python3 tools/genera_annunci.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera_pagine as G

TXT = json.load(open(os.path.join(G.ROOT, "tools", "testi_annunci.json"), encoding="utf-8"))
e = G.e
ADS_SCRIPTS = '<script src="/ads-config.js"></script><script src="/annunci-consenso.js" defer></script>'


def ads_url(l):
    return G.url(l, "nat") + "annunci/"


def consent_block(l):
    x = TXT[l]
    def link(t):
        return re.sub(r"(https://[^\s<)]+)", r'<a href="\1" rel="noopener" target="_blank">\1</a>', e(t))
    info = "".join(f"<p>{link(x['info_' + str(i)])}</p>" for i in range(1, 6))
    box = (f'<section class="volunteer-section" id="misurazione"><div class="container">'
           f'<div id="ads-consent" class="ds-terr-box" data-saved-yes="{G._esc(x["cm_saved_yes"])}" data-saved-no="{G._esc(x["cm_saved_no"])}">'
           f'<div data-ask><h2>{e(x["cm_h"])}</h2><p>{e(x["cm_p"])}</p>'
           f'<p class="ds-cta"><button type="button" class="button button-secondary-dark" data-yes>{e(x["cm_yes"])}</button> '
           f'<button type="button" class="button button-secondary-dark" data-no>{e(x["cm_no"])}</button></p></div>'
           f'<div data-done hidden><p data-msg role="status"></p><p><button type="button" class="plain-cta" data-change>{e(x["cm_change"])}</button></p></div>'
           f'<details><summary>{e(x["info_h"])}</summary>{info}</details></div></div></section>')
    return box


def build(l):
    page = G.page_natale(l)
    marker = '<section class="volunteer-section" id="costruiamo">'
    assert page.count(marker) == 1, "struttura della pagina Natale cambiata"
    page = page.replace(marker, consent_block(l) + marker)
    # non indicizzare (copia della pagina Natale) e canonical verso la pagina Natale
    page = page.replace("</head>", '<meta name="robots" content="noindex"/></head>', 1)
    # il selettore di lingua resta sulla pagina annunci
    for x in G.LANGS:
        page = page.replace(f'href="{G.url(x, "nat")}" hreflang="{x}"', f'href="{ads_url(x)}" hreflang="{x}"')
    title = TXT[l]["title"]
    page = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", page, count=1)
    page = page.replace("</body>", ADS_SCRIPTS + "</body>", 1)
    return page


def main():
    for l in G.LANGS:
        out = os.path.join(G.ROOT, ads_url(l).lstrip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(build(l))
    print("ok", len(G.LANGS), "pagine /natale/annunci/")


if __name__ == "__main__":
    main()
