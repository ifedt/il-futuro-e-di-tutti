#!/usr/bin/env python3
"""Genera la BOZZA della pagina /sostieni-progetti/ (solo italiano, noindex, nessun pagamento attivo).

Usa intestazione e piè di pagina della pagina /dona/. I testi stanno in
tools/testi_sostieni_progetti.json (da approvare da Rosa, importi provvisori).
Uso: python3 tools/genera_sostieni_progetti.py
"""
import html
import json
import pathlib

RADICE = pathlib.Path(__file__).resolve().parent.parent
import sys

LINGUA = sys.argv[1] if len(sys.argv) > 1 else "it"
PRE = "" if LINGUA == "it" else f"/{LINGUA}"
modello = (RADICE / LINGUA / "dona" / "index.html").read_text(encoding="utf8") if LINGUA != "it" else (RADICE / "dona" / "index.html").read_text(encoding="utf8")
_file = "testi_sostieni_progetti.json" if LINGUA == "it" else f"testi_sostieni_progetti_{LINGUA}.json"
testi = json.loads((RADICE / "tools" / _file).read_text(encoding="utf8"))
UI = testi["ui"]

a = modello.find('<section class="page-hero')
b = modello.find('<footer class="site-footer"')
testa, piede = modello[:a], modello[b:]

# La bozza non deve essere indicizzata né attivare pagamenti.
import re as _re
testa = _re.sub(r"<title>[^<]*</title>", f"<title>{html.escape(UI['title_pagina'])} | Il Futuro è di Tutti APS-ETS</title>", testa, count=1)
# Barra lingue, canonical e alternate puntano alle pagine omologhe.
testa = _re.sub(r'(href="(?:https://ilfuturoeditutti\.it)?(?:/(?:en|fr|de|es))?)/dona/("(?: hreflang|/>))', r'\1/sostieni-progetti/\2', testa)
testa = _re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(UI["title_pagina"]) + " | Il Futuro è di Tutti APS-ETS", testa)
piede = piede.replace('<script src="/donorscribe-donazioni.js" defer></script>', '<script src="/sostieni-progetti.js" defer></script>')
piede = piede.replace('<script src="/donorscribe-badge.js" defer></script>', "")
# Piè di pagina dell'associazione (info@ e telefono), non quello del programma con l'indirizzo delle licenze.
sys.path.insert(0, str(RADICE / "tools"))
import genera_pagine as _G
_f = _G.footer(LINGUA, software=False)
piede = _f[:_f.index("</footer>") + 9] + piede[piede.index("</footer>") + 9:]

e = html.escape


def _estrai(rx, testo=modello, g=1):
    m = _re.search(rx, testo, _re.S)
    return m.group(g) if m else ""


DONA_ERR = _estrai(r'<div id="ds-pay" data-lang="[a-z]+" data-err="([^"]*)"')
OTHER_PH = _estrai(r'<input class="f-in ds-other"[^>]*placeholder="([^"]*)"')
OTHER_ARIA = _estrai(r'<input class="f-in ds-other"[^>]*aria-label="([^"]*)"')
BANCA = _estrai(r'(<section class="bank-section" id="bonifico">.*?</section>)', modello, 1)
PAG = json.loads((RADICE / "tools" / "testi_sostieni_progetti_pagamento.json").read_text(encoding="utf8"))[LINGUA]


def paragrafi(lista):
    return "".join(f"<p>{e(p)}</p>" for p in lista)


def cifre(importo):
    return "".join(ch for ch in importo if ch.isdigit())


import csv as _csv
_ALT = {r["id"]: r for r in _csv.DictReader(open(RADICE / "tools" / "testi_sostieni_progetti_alt.csv", encoding="utf8"))}
ALT = {k: v[LINGUA] for k, v in _ALT.items()}
ACC = ["genitori", "accanto", "neurosviluppo", "accademia", "casco"]
_COL = {"genitori": 1, "accanto": 2, "neurosviluppo": 3, "casco": 4, "accademia": 5}   # il colore resta legato al progetto, non alla posizione
DES = json.loads((RADICE / "tools" / "testi_sostieni_progetti_design.json").read_text(encoding="utf8"))[LINGUA]
_CHECK = '<svg class="spx-ck" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def obiettivo(txt):
    """Divide «Obiettivo: 4.200 €» in etichetta e importo (se non c'è il due punti resta intero)."""
    if ":" in txt:
        et, imp = txt.rsplit(":", 1)
        return et.strip(), imp.strip()
    return "", txt


def caso(c, n):
    cid = e(c["id"])
    opz = "".join(
        f'<li><label class="spx-tile"><input class="spx-r" type="radio" name="{cid}" value="a{i}" data-amount="{cifre(o["importo"])}"/>'
        f'<span class="spx-v">{e(o["importo"])}</span>{("<span class=spx-t>" + e(o["testo"]) + "</span>") if o["testo"] else ""}{_CHECK}</label></li>'
        for i, o in enumerate(c["opzioni"])
    )
    note = f'<p class="sp-nota">{e(c["nota"])}</p>' if c.get("nota") else ""
    extra = c.get("extra_html", "").replace('href="/sostieni-progetti', f'href="{PRE}/sostieni-progetti')
    et, imp = obiettivo(c["obiettivo"])
    img = f"/immagini/sostieni/{c['id']}"
    alt = e(ALT.get(c["id"], ""))
    return (
        f'<article class="sp-caso spx-caso spx-{c["id"]}" id="{cid}"><div class="container spx-grid">'
        f'<figure class="spx-fig"><img src="{img}-600.webp" srcset="{img}-600.webp 600w, {img}-960.webp 960w" sizes="(min-width:900px) 40vw, 92vw" width="960" height="720" alt="{alt}" loading="lazy" decoding="async"/></figure>'
        f'<div class="spx-body"><span class="spx-num" aria-hidden="true">{n:02d}</span>'
        f'<p class="eyebrow dark spx-eyebrow">{e(c["numero"])}</p><h3>{e(c["titolo"])}</h3>'
        f'<p class="sp-sotto">{e(c["sottotitolo"])}</p>'
        f'<p class="sp-obiettivo spx-goal"><span class="spx-goal-l">{e(et)}</span><strong>{e(imp)}</strong></p>'
        f'{paragrafi(c["paragrafi"])}{extra}{note}'
        f'<p class="spx-pick"><strong>{e(c["intro_opzioni"])}</strong></p><ul class="sp-opzioni spx-tiles">{opz}'
        f'<li class="spx-other"><label class="spx-tile spx-tile-o"><input class="spx-r" type="radio" name="{cid}" value="other"/>'
        f'<span class="spx-t">{e(UI["altro_importo"])}</span>'
        f'<span class="spx-in"><input class="f-in sp-other" type="number" inputmode="numeric" min="5" max="10000" step="1" placeholder="{OTHER_PH}" aria-label="{OTHER_ARIA}"/> €</span>{_CHECK}</label></li></ul>'
        f'<p class="f-err sp-msg" hidden></p>'
        f'<span class="button button-coral sp-bottone spx-go" role="button" tabindex="0" data-sp-go data-project="{e(c["codice"])}" data-title="{e(c["titolo"])}" data-err-amount="{e(PAG["errore_scelta"])}" data-bank-only="{e(PAG["solo_bonifico"])}">{e(c["bottone"])}</span>'
        f'<div class="spx-pay"></div></div></div></article>'
    )


stile = (
    "<style>.sp-bozza{background:#ffe29b;color:#173d3b;padding:14px 0;font-weight:800;text-align:center}"
    ".sp-casi{display:grid;gap:28px;margin-top:36px}.sp-caso{background:#fff;border:1px solid var(--border);border-radius:24px;padding:32px;box-shadow:0 12px 32px #1038360f}"
    ".sp-caso h3{margin:4px 0 6px}.sp-sotto{color:var(--muted);margin:0 0 14px}.sp-obiettivo{font-size:1.2rem;margin:6px 0 14px}"
    ".sp-prov{background:#f7d7ca;border-radius:999px;font-size:.7rem;font-weight:850;padding:3px 9px;letter-spacing:.04em;text-transform:uppercase;vertical-align:middle}"
    ".sp-stato{background:#dbe9ef;border-radius:12px;padding:8px 14px;font-weight:800}.sp-opzioni{list-style:none;padding:0;margin:12px 0 22px}"
    ".sp-opzioni li{border-top:1px solid var(--border);padding:10px 0}.sp-opzioni label{display:flex;gap:10px;align-items:baseline}"
    ".sp-nota{color:var(--muted);font-size:.88rem;border-left:3px solid var(--coral);padding-left:14px}"
    ".sp-limiti{background:var(--cream);border-radius:14px;padding:12px 16px;font-size:.92rem}.sp-fonti{font-size:.82rem;color:var(--muted)}"
    ".sp-fonti li{margin:4px 0}.sp-bottone{cursor:pointer}.sp-opzioni label{cursor:pointer}.sp-opzioni strong{white-space:nowrap}.sp-other{width:9.5em;padding:6px 8px;margin:0 4px;font-size:16px}.sp-opzioni li:last-child label{flex-wrap:wrap;align-items:center}.sp-msg{margin:8px 0}.sp-sostieni{text-align:center;margin:18px 0 0;font-weight:800;color:#173d3b;font-size:1.1rem}.sp-codici{margin-top:14px}.sp-codici ul{margin:6px 0 0;padding-left:1.1em}</style>"
)

def bonifico():
    """Sezione bonifico della pagina /dona/ della stessa lingua, con l'indicazione del codice progetto nella causale."""
    if not BANCA:
        return ""
    termine = _estrai(r"<strong>[^<]*:</strong> ([^<]+)</p>", BANCA)
    codici = "".join(f'<li><strong>{e(c["codice"])}</strong> · {e(c["titolo"])}</li>' for c in testi["casi"])
    hint = e(PAG["causale_hint"])
    extra = f'<p class="external-note ds-left">{hint}</p><div class="sp-codici"><p><strong>{e(PAG["codici_titolo"])}</strong></p><ul>{codici}</ul></div>'
    out = BANCA.replace(f"</strong> {termine}</p>", f"</strong> {termine} P1-P5</p>", 1)
    return _re.sub(r'<p class="external-note ds-left">.*?</p>', lambda m: extra, out, count=1, flags=_re.S)


_FILO = '<svg class="spx-filo" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0 30 C150 -5 300 65 450 30 S750 -5 900 30 S1100 55 1200 28" fill="none" stroke="url(#g)" stroke-width="3" stroke-linecap="round"/><defs><linearGradient id="g"><stop offset="0" stop-color="#7B3A58"/><stop offset=".25" stop-color="#24675D"/><stop offset=".5" stop-color="#C98A2B"/><stop offset=".75" stop-color="#465584"/><stop offset="1" stop-color="#8A7F4A"/></linearGradient></defs></svg>'
_nav = "".join(
    f'<li><a href="#{e(c["id"])}" style="--acc:var(--spx-{_COL[c["id"]]})"><span class="spx-dot" aria-hidden="true"></span>{e(DES["breve"][i])}</a></li>'
    for i, c in enumerate(testi["casi"])
)
contenuto = (
    '<link rel="preload" as="image" media="(min-width:900px)" href="/immagini/sostieni/hero-1500.webp" imagesrcset="/immagini/sostieni/hero-600.webp 600w, /immagini/sostieni/hero-1500.webp 1500w" imagesizes="46vw"/>'
    '<link rel="preload" as="image" media="(max-width:899px)" href="/immagini/sostieni/hero-m-960.webp" imagesrcset="/immagini/sostieni/hero-m-600.webp 600w, /immagini/sostieni/hero-m-960.webp 960w" imagesizes="92vw"/>'
    '<link rel="stylesheet" href="/sostieni-progetti.css"/>'
    + '<section class="spx-hero" id="contenuto"><div class="container spx-hero-grid"><div class="spx-hero-txt">'
    + f'<p class="spx-eyebrow-hero">{e(testi["eyebrow"])}</p><h1>{e(testi["titolo"])}</h1>'
    + "".join(f'<p class="spx-lead">{e(p)}</p>' for p in testi["introduzione"])
    + f'<div class="spx-cta"><a class="button button-coral" href="#casi">{e(DES["cta_scegli"])}</a>'
    + f'<a class="button spx-ghost" href="{PRE}/dona/">{e(DES["cta_libera"])}</a></div></div>'
    + f'<figure class="spx-hero-fig"><picture><source media="(max-width:899px)" srcset="/immagini/sostieni/hero-m-600.webp 600w, /immagini/sostieni/hero-m-960.webp 960w" sizes="92vw"/><img src="/immagini/sostieni/hero-1500.webp" srcset="/immagini/sostieni/hero-600.webp 600w, /immagini/sostieni/hero-1500.webp 1500w" sizes="(min-width:900px) 46vw, 92vw" width="1500" height="1000" alt="{e(ALT["hero"])}" fetchpriority="high" decoding="async"/></picture></figure>'
    + "</div></section>"
    + f'<nav class="spx-chips" aria-label="{e(DES["nav_aria"])}"><div class="container"><ul>{_nav}</ul></div></nav>'
    + _FILO
    + '<section class="spx-casi-sez" id="casi"><div class="container spx-intro">'
    + f'<h2>{e(testi["titolo_casi"])}</h2>'
    + "".join(f"<p>{e(p)}</p>" for p in testi["intro_casi"])
    + '</div><div class="sp-casi">'
    + "".join(caso(c, i + 1) for i, c in enumerate(testi["casi"]))
    + "</div></section>"
    + '<section class="spx-regole" id="regole"><div class="container spx-regole-in">'
    + f'<h2>{e(testi["titolo_regole"])}</h2><div>'
    + "".join(f"<p>{e(p)}</p>" for p in testi["regole"])
    + "</div></div></section>"
    + f'<div class="container"><p id="sp-sostieni" class="sp-sostieni" role="status" data-label="{e(PAG.get("sostieni_label", ""))}" hidden></p></div>'
    + f'<div id="ds-pay" data-lang="{LINGUA}" data-err="{DONA_ERR}" hidden></div>'
    + bonifico()
)

def voce(v):
    return f"<li>{v if '<a ' in v else e(v)}</li>" if "<a " in v else f"<li>{e(v)}</li>"


def pagina_fonti():
    f = testi["fonti_pagina"]
    def blocco(lista):
        return "".join(
            f'<div class="sp-fonti-box"><h3>{e(s["titolo"])}</h3><ul class="sp-fonti-lista">{"".join(voce(v) for v in s["voci"])}</ul></div>'
            for s in lista
        )

    sez = f'<h2 id="linee-guida">{e(f["titolo_lg"])}</h2><p>{e(f["intro_lg"])}</p>' + blocco(f["sezioni_lg"])
    sez += f'<h2 id="fotobiomodulazione">{e(UI["titolo_fotobiomodulazione"])}</h2>' + blocco(f["sezioni"])
    hero = (
        stile
        + '<span data-sx="fonti" hidden></span>'
        + f'<section class="page-hero support-page-hero{" sx-has-fig" if _G.sx_on("fonti") else ""}" id="contenuto"><div class="container support-hero-grid"><div>'
        + f'<p class="eyebrow light">{e(UI["eyebrow_fonti"])}</p><h1>{e(f["titolo"])}</h1>'
        + "".join(f'<p class="page-lead">{e(p)}</p>' for p in f["intro"])
        + "</div>" + _G.sx_fig("fonti", LINGUA) + "</div></section>"
    )
    corpo = (
        '<section class="volunteer-section"><div class="container sp-fonti-pagina">'
        + sez
        + f'<p class="external-note">{e(f["nota"])}</p>'
        + f'<p><a class="text-link" href="{PRE}/sostieni-progetti/#casco">{e(UI["torna_ai_progetti"])}</a></p></div></section>'
        + "<style>.sp-fonti-pagina h3{margin:34px 0 10px}.sp-fonti-lista li{margin:10px 0;color:var(--text)}</style>"
    )
    cartella = RADICE / (LINGUA if LINGUA != "it" else ".") / "sostieni-progetti" / "fonti-scientifiche"
    cartella.mkdir(parents=True, exist_ok=True)
    t2 = _re.sub(r"<title>[^<]*</title>", f"<title>{html.escape(UI['title_fonti'])} | Il Futuro è di Tutti APS-ETS</title>", testa, count=1)
    _i = t2.find('<header class="site-header')   # la barra delle lingue e i meta stanno prima del menu: il menu resta com'è
    t2 = t2[:_i].replace("/sostieni-progetti/", "/sostieni-progetti/fonti-scientifiche/") + t2[_i:]
    (cartella / "index.html").write_text(t2 + hero + corpo + piede, encoding="utf8")
    print("scritto", cartella / "index.html")


pagina_fonti()
destinazione = RADICE / (LINGUA if LINGUA != "it" else ".") / "sostieni-progetti"
destinazione.mkdir(exist_ok=True)
(destinazione / "index.html").write_text(testa + contenuto + piede, encoding="utf8")
print("scritto", destinazione / "index.html")
