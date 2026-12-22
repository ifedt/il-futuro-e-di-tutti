#!/usr/bin/env python3
"""Genera la pagina informativa per gli annunci di ACCANTO: /sostieni-progetti/annunci/accanto/ (solo italiano, non indicizzata).
Testi: tools/testi_accanto_info.json (scritti da ChatGPT, fatti verificati sulle fonti ufficiali). Uso: python3 tools/genera_pagina_accanto_info.py"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera_pagine as G
import genera_annunci_progetti as P

TUTTI = json.load(open(os.path.join(G.ROOT, "tools", "testi_accanto_info.json"), encoding="utf-8"))
e = html.escape
FONTI = {
    "gazzetta_dlgs62": "https://www.normattiva.it/eli/id/2024/05/14/24G00079/ORIGINAL",
    "manuale_progetto_vita": "https://disabilita.governo.it/media/vvap4roe/manuale-il-progetto-di-vita_vb.pdf",
    "inps_comunicato": "https://www.inps.it/content/dam/inps-site/it/scorporati/comunicati-stampa/2026/12/15/Comunicato_53071/Allegati/62446_cs-riforma-disabilita.pdf",
    "gazzetta_l112": "https://www.gazzettaufficiale.it/eli/id/2016/06/24/16G00125/sg",
    "lavoro_dopo_di_noi": "https://lavoro.gov.it/temi-e-priorita/disabilita-e-non-autosufficienza/focus-on/Dopo-di-noi/Pagine/default",
}
CSS = "<style>.ai-avviso{background:#fff8ec;border-left:4px solid #c8553d;padding:12px 16px;margin:0 0 8px}.ai-sez ul{padding-left:1.2em}.ai-fonti a{overflow-wrap:anywhere}</style>"


def pre(l):
    return "" if l == "it" else f"/{l}"


def sezione(s, T, l):
    corpo = "".join(f"<p>{e(x)}</p>" for x in s.get("paragrafi", []))
    if s.get("elenco"):
        corpo += "<ul>" + "".join(f"<li>{e(x)}</li>" for x in s["elenco"]) + "</ul>"
    if s["id"] == "sostieni":
        corpo += G.actions(G.link(f"{pre(l)}/sostieni-progetti/annunci/#accanto", T["cta_label"], True)) + (f"<p>{e(T['cta_nota'])}</p>" if T.get("cta_nota") else "")
    return f'<section class="section text-section ai-sez" id="{e(s["id"])}"><div class="container volunteer-grid"><h2>{e(s["h2"])}</h2><div>{corpo}</div></div></section>\n'


def build(l):
    T = TUTTI[l]
    sez = f'<section class="section"><div class="container"><p class="ai-avviso">{e(T["avviso"])}</p></div></section>\n' + "".join(sezione(s, T, l) for s in T["sezioni"])
    fonti = "".join(f'<li><a href="{FONTI[f["id"]]}" rel="noopener" target="_blank">{e(f["etichetta"])}</a></li>' for f in T["fonti"])
    sez += f'<section class="section text-section ai-fonti" id="fonti"><div class="container volunteer-grid"><h2>{e(T["fonti_h"])}</h2><ul>{fonti}</ul></div></section>\n'
    page = G.institutional(l, "tax", T["h1"], T["lead"], sez).replace("</head>", CSS + '<meta name="robots" content="noindex"/></head>', 1)
    page = page.replace("<title>" , "<title>", 1)
    for x in G.LANGS:   # la barra lingue porta alla stessa pagina nelle altre lingue (se già scritta), altrimenti alla pagina annunci
        dest = "accanto/" if x in TUTTI else ""
        page = page.replace(f'href="{G.url(x, "tax")}" hreflang="{x}"', f'href="{pre(x)}/sostieni-progetti/annunci/{dest}" hreflang="{x}"')
    return page


if __name__ == "__main__":
    for l in TUTTI:
        out = os.path.join(G.ROOT, *([l] if l != "it" else []), "sostieni-progetti", "annunci", "accanto", "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(build(l))
        print("ok", out)
