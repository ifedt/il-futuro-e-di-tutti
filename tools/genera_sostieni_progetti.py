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


def caso(c):
    cid = e(c["id"])
    opz = "".join(
        f'<li><label><input type="radio" name="{cid}" value="a{i}" data-amount="{cifre(o["importo"])}"/> <strong>{e(o["importo"])}</strong>{(" · " + e(o["testo"])) if o["testo"] else ""}</label></li>'
        for i, o in enumerate(c["opzioni"])
    )
    note = f'<p class="sp-nota">{e(c["nota"])}</p>' if c.get("nota") else ""
    extra = c.get("extra_html", "").replace('href="/sostieni-progetti', f'href="{PRE}/sostieni-progetti')
    return (
        f'<article class="sp-caso" id="{cid}">'
        f'<p class="eyebrow dark">{e(c["numero"])}</p><h3>{e(c["titolo"])}</h3>'
        f'<p class="sp-sotto">{e(c["sottotitolo"])}</p>'
        f'<p class="sp-obiettivo"><strong>{e(c["obiettivo"])}</strong></p>'
        f'{paragrafi(c["paragrafi"])}{extra}{note}'
        f'<p><strong>{e(c["intro_opzioni"])}</strong></p><ul class="sp-opzioni">{opz}'
        f'<li><label><input type="radio" name="{cid}" value="other"/> {e(UI["altro_importo"])} '
        f'<input class="f-in sp-other" type="number" inputmode="numeric" min="5" max="10000" step="1" placeholder="{OTHER_PH}" aria-label="{OTHER_ARIA}"/> €</label></li></ul>'
        f'<p class="f-err sp-msg" hidden></p>'
        f'<span class="button button-coral sp-bottone" role="button" tabindex="0" data-sp-go data-project="{e(c["codice"])}" data-title="{e(c["titolo"])}" data-err-amount="{e(PAG["errore_scelta"])}" data-bank-only="{e(PAG["solo_bonifico"])}">{e(c["bottone"])}</span>'
        f"</article>"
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


contenuto = (
    stile
    + '<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div>'
    + f'<p class="eyebrow light">{e(testi["eyebrow"])}</p><h1>{e(testi["titolo"])}</h1>'
    + "".join(f'<p class="page-lead">{e(p)}</p>' for p in testi["introduzione"])
    + "</div></div></section>"
    + '<section class="volunteer-section" id="casi"><div class="container">'
    + f'<div class="section-heading donation-heading"><h2>{e(testi["titolo_casi"])}</h2>'
    + "".join(f"<p>{e(p)}</p>" for p in testi["intro_casi"])
    + '</div><div class="sp-casi">'
    + "".join(caso(c) for c in testi["casi"])
    + "</div></div></section>"
    + '<section class="donation-section" id="regole"><div class="container"><div class="section-heading donation-heading">'
    + f'<h2>{e(testi["titolo_regole"])}</h2></div>'
    + "".join(f"<p>{e(p)}</p>" for p in testi["regole"])
    + "</div></section>"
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
            f'<h3>{e(s["titolo"])}</h3><ul class="sp-fonti-lista">{"".join(voce(v) for v in s["voci"])}</ul>'
            for s in lista
        )

    sez = f'<h2 id="fotobiomodulazione">{e(UI["titolo_fotobiomodulazione"])}</h2>' + blocco(f["sezioni"])
    sez += f'<h2 id="linee-guida">{e(f["titolo_lg"])}</h2><p>{e(f["intro_lg"])}</p>' + blocco(f["sezioni_lg"])
    hero = (
        stile
        + '<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div>'
        + f'<p class="eyebrow light">{e(UI["eyebrow_fonti"])}</p><h1>{e(f["titolo"])}</h1>'
        + "".join(f'<p class="page-lead">{e(p)}</p>' for p in f["intro"])
        + "</div></div></section>"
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
