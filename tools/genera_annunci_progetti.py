#!/usr/bin/env python3
"""Genera SOLO le pagine /sostieni-progetti/annunci/ (5 lingue): copia della pagina «Sostieni un progetto» SENZA il progetto 4 (casco),
con in alto il riquadro del consenso FACOLTATIVO alla misurazione degli annunci. Pagina per chi arriva dagli annunci a pagamento.
Parte dalle pagine già generate (python3 tools/genera_sostieni_progetti.py <lingua>); non riscrive nessun'altra pagina.
Uso: python3 tools/genera_annunci_progetti.py"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera_pagine as G
import genera_annunci as A

# Frase d'apertura: nella pagina annunci i progetti sono tre su quattro (il casco non c'è), quindi non si dice «partiamo con tre progetti».
FRASE = {
    "it": ("Nel 2027 partiamo con cinque progetti.", "Qui trovi tre dei nostri progetti per il 2027."),
    "en": ("In 2027, we are launching five projects.", "Here you can find three of our projects for 2027."),
    "fr": ("En 2027, nous lançons cinq projets.", "Vous trouverez ici trois de nos projets pour 2027."),
    "de": ("2027 starten wir mit fünf Projekten.", "Hier finden Sie drei unserer Projekte für 2027."),
    "es": ("En 2027 ponemos en marcha cinco proyectos.", "Aquí encontrarás tres de nuestros proyectos para 2027."),
}
ODER = {"it": "o", "en": "or", "fr": "ou", "de": "oder", "es": "o"}
TXT = json.load(open(os.path.join(G.ROOT, "tools", "testi_annunci_progetti.json"), encoding="utf-8"))
UI_ = lambda l: json.load(open(os.path.join(G.ROOT, "tools", "testi_sostieni_progetti.json" if l == "it" else f"testi_sostieni_progetti_{l}.json"), encoding="utf-8"))["ui"]
e = html.escape

CSS = ("<style>"
       "#ads-consent .sp-band{box-sizing:border-box;width:100%;max-height:45vh;overflow:auto;position:fixed;left:0;right:0;bottom:0;z-index:60;margin:0;background:#fff;border-top:3px solid #173d3b;box-shadow:0 -4px 18px rgba(0,0,0,.14);padding:10px 16px;font-size:.82rem;line-height:1.3}"
       "#ads-consent .sp-band[hidden]{display:none}#ads-consent p{margin:0 0 6px}#ads-consent .sp-band-bt{display:flex;gap:10px;flex-wrap:wrap}"
       "#ads-consent .sp-band-bt .button{flex:1 1 0;min-width:0;min-height:40px;padding:6px 8px;font-size:.8rem;line-height:1.2;white-space:normal;box-sizing:border-box}#ads-consent a{overflow-wrap:anywhere}"
       "#ads-consent [data-done]{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:14px}#ads-consent [data-done][hidden]{display:none}"
       "body:has(#ads-consent .sp-band:not([hidden])){padding-bottom:170px}#informativa-misurazione{overflow-wrap:anywhere}"
       ".sp-fiducia{display:flex;gap:10px;align-items:center;margin:0 0 10px;font-size:.9rem;color:#173d3b}.sp-fiducia img{border-radius:50%;flex:none}@media(min-width:900px){.spx-caso .sp-fiducia{max-width:calc(100% - 150px)}}"
       ".sp-torna{background:#fff8ec;padding:12px 0;border-bottom:1px solid #eadfc9}.sp-torna .button{white-space:normal}"
       "</style>")


def base(l):
    return os.path.join(G.ROOT, *( [l] if l != "it" else [] ), "sostieni-progetti")


def pre(l):
    return "" if l == "it" else f"/{l}"


def band(l, info_href="#informativa-misurazione"):
    x, a = TXT[l], A.TXT[l]
    return (f'<div id="ads-consent" role="region" aria-label="{e(a["cm_h"])}" data-saved-yes="{e(a["cm_saved_yes"])}" data-saved-no="{e(a["cm_saved_no"])}">'
            f'<div class="sp-band" data-ask><p>{e(x["band_testo"])} <a href="{info_href}">{e(x["band_info"])}</a></p>'
            f'<div class="sp-band-bt"><button type="button" class="button button-secondary-dark" data-yes>{e(a["cm_yes"])}</button>'
            f'<button type="button" class="button button-secondary-dark" data-no>{e(a["cm_no"])}</button></div></div>'
            f'<div data-done hidden><p data-msg role="status"></p><button type="button" class="plain-cta" data-change>{e(a["cm_change"])}</button></div></div>')


def informativa(l):
    a = A.TXT[l]
    link = lambda t: re.sub(r"(https://[^\s<)]+)", r'<a href="\1" rel="noopener" target="_blank">\1</a>', e(t))
    info = "".join(f"<p>{link(a['info_' + str(i)])}</p>" for i in range(1, 6))
    return f'<section class="volunteer-section" id="informativa-misurazione"><div class="container"><h2>{e(a["info_h"])}</h2>{info}{band(l)}</div></section>'


def riordina(art, l):
    """Ogni scheda si regge da sola: nome e fiducia in cima, importi e pulsante dopo il primo paragrafo, il resto sotto."""
    m = re.match(r'(<article [^>]*class="sp-caso[^"]*"[^>]*>.*?<div class="spx-body">)(.*?)(<p class="spx-pick">.*?</span>)(<div class="spx-pay"></div></div></div></article>)$', art, re.S)
    assert m, "struttura della scheda cambiata"
    aperta, corpo, azione, chiusa = m.groups()
    k = corpo.index('<p class="sp-obiettivo'); k = corpo.index("</p>", k) + 4
    j = corpo.index("</p>", k) + 4          # primo paragrafo di testo
    fid = (f'<p class="sp-fiducia"><img src="/logo-il-futuro.jpg" alt="" width="36" height="36"/><span><strong>Il Futuro è di Tutti APS-ETS</strong><br/>{e(TXT[l]["fiducia"])}</span></p>')
    return aperta + fid + corpo[:j] + azione + '<div class="sp-resto">' + corpo[j:] + "</div>" + chiusa


def build(l):
    page = open(os.path.join(base(l), "index.html"), encoding="utf-8").read()
    n_prima = page.count('<article class="sp-caso')
    for cid in ("casco", "accademia"):
        page, k = re.subn(rf'<article class="sp-caso[^"]*" id="{cid}">.*?</article>', "", page, count=1, flags=re.S)
        page = re.sub(rf'<li><a href="#{cid}"[^>]*>.*?</a></li>', "", page, count=1)
        assert k == 1, "scheda non trovata: " + cid
    assert n_prima == 5 and page.count('<article class="sp-caso') == 3, "struttura della pagina cambiata"
    testo = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S).lower()
    assert "vielight" not in testo and "casco" not in testo and "helmet" not in testo, "resta un riferimento al casco"
    a, b = FRASE[l]
    assert page.count(a) == 1, "frase d'apertura non trovata"
    page = page.replace(a, b, 1)
    # codici del bonifico: solo P1-P3 (niente casco, niente Accademia)
    page = re.sub(r'<li><strong>P[45]</strong>.*?</li>', "", page)
    page = page.replace("P1-P5", "P1-P3")
    page = re.sub(r"P1, P2, P3, P4 \w+ P5", f"P1, P2 {ODER[l]} P3", page)
    # ACCANTO: una frase su Progetto di Vita e Dopo di Noi, coerente con le pagine «Cosa facciamo»
    i0 = page.index('id="accanto">')
    i1 = page.index('<p class="spx-pick">', i0)
    page = page[:i1] + f"<p>{e(TXT[l]['accanto_extra'])}</p>" + page[i1:]
    page = re.sub(r'<article class="sp-caso[^"]*" id="[^"]+">.*?</article>', lambda mm: riordina(mm.group(0), l), page, flags=re.S)
    # nella pagina annunci non si esce dal percorso: via il pulsante «Dona liberamente» verso un'altra pagina
    page = re.sub(r'<a class="button spx-ghost"[^>]*>.*?</a>', "", page, count=1)
    # fascia del consenso sempre visibile + informativa completa in fondo
    page = re.sub(r"(<footer class=\"site-footer\")", lambda mm: informativa(l) + mm.group(1), page, count=1)
    page = page.replace("</head>", CSS + '<meta name="robots" content="noindex"/></head>', 1)
    for x in G.LANGS:
        page = page.replace(f'href="{pre(x)}/sostieni-progetti/" hreflang="{x}"', f'href="{pre(x)}/sostieni-progetti/annunci/" hreflang="{x}"')
    page = page.replace("</body>", A.ADS_SCRIPTS + "</body>", 1)
    return page


def fascia_arrivo(page, l):
    """Pagine di arrivo degli annunci diverse dalla pagina dei progetti (ACCANTO informativa, associazione, come donare):
    stessa fascia del consenso e stesso codice della pagina dei progetti. Chi dice «sì» qui viene riconosciuto come arrivato
    da un annuncio anche quando, più avanti nella stessa visita, dona dalla pagina dei progetti (la scelta vale per la sessione)."""
    assert 'id="ads-consent"' not in page, "fascia già presente"
    blocco = f'<div class="container" id="misurazione-annunci">{band(l, pre(l) + "/sostieni-progetti/annunci/#informativa-misurazione")}</div>'
    j = page.rindex("</main>") + len("</main>")   # dopo </main>: lo script dei contenuti italiani sostituisce tutto <main>, piè di pagina compreso
    page = page[:j] + blocco + page[j:]
    if "#ads-consent .sp-band{" not in page:
        page = page.replace("</head>", CSS + "</head>", 1)
    page = page.replace("</head>", "<style>#misurazione-annunci{font-size:.9rem;padding-bottom:16px}#misurazione-annunci [data-change]{background:none;border:0;padding:0;color:#173d3b;text-decoration:underline;font:inherit;cursor:pointer}</style></head>", 1)
    return page.replace("</body>", A.ADS_SCRIPTS + "</body>", 1)


def strip_torna(l):
    return (f'<div class="sp-torna"><div class="container"><a class="button button-coral" href="{pre(l)}/sostieni-progetti/annunci/">← {e(TXT[l]["come_donare"]["torna"])}</a></div></div>')


def copia_con_ritorno(l, origine_url, destinazione):
    """Pagina di arrivo di un collegamento aggiuntivo: copia non indicizzata di una pagina del sito con il pulsante «Torna ai progetti»."""
    src = os.path.join(G.ROOT, *( [l] if l != "it" else [] ), *origine_url.strip("/").split("/"), "index.html")
    page = open(src, encoding="utf-8").read()
    page = page.replace("</head>", CSS + '<meta name="robots" content="noindex"/></head>', 1)
    i = page.index("<main")      # fuori da <main>: lo script dei contenuti italiani sostituisce il suo interno
    page = page[:i] + strip_torna(l) + page[i:]
    j = page.index('<footer class="site-footer"')
    page = page[:j] + strip_torna(l) + page[j:]
    for x in G.LANGS:
        page = page.replace(f'href="{pre(x)}/{origine_url.strip("/")}/" hreflang="{x}"', f'href="{pre(x)}/sostieni-progetti/annunci/{destinazione}/" hreflang="{x}"')
    return page


def come_donare(l):
    c = TXT[l]["come_donare"]
    G_ = G
    sez = (G_.text_section(c["carta_h"], [c["carta_p"]], "carta") + G_.text_section(c["bonifico_h"], [c["bonifico_p"]], "bonifico",
           G_.actions(G_.link(f"{pre(l)}/sostieni-progetti/annunci/#bonifico", UI_(l)["torna_ai_progetti"], text=True)))
           + G_.text_section(c["quietanza_h"], [c["quietanza_p"]], "quietanza", G_.actions(G_.link(G_.url(l, "tax"), G_.REV[l]["tax"], text=True))))
    page = G_.institutional(l, "tax", c["titolo"], c["lead"], sez + strip_torna(l))
    # apertura con l'illustrazione di Dona (mani sulla piantina), non con quella dei benefici fiscali
    page = (page.replace("/immagini/sito/benefici-960.webp", "/immagini/sito/dona-960.webp").replace("/immagini/sito/benefici-600.webp", "/immagini/sito/dona-600.webp")
            .replace('data-sx="tax"', 'data-sx="dona"'))
    page = re.sub(r'(<figure class="sx-fig"[^>]*><img [^>]*alt=")[^"]*', lambda m: m.group(1) + html.escape(G_.SX_ALT["dona"][l]), page, count=1)
    page = page.replace("</head>", CSS + '<meta name="robots" content="noindex"/></head>', 1)
    i = page.index("<main")
    page = page[:i] + strip_torna(l) + page[i:]
    for x in G.LANGS:
        page = page.replace(f'href="{G.url(x, "tax")}" hreflang="{x}"', f'href="{pre(x)}/sostieni-progetti/annunci/come-donare/" hreflang="{x}"')
    return page


def main():
    for l in G.LANGS:
        out = os.path.join(base(l), "annunci", "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(build(l))
        for sub, testo in (("associazione", copia_con_ritorno(l, "chi-siamo", "associazione")), ("come-donare", come_donare(l))):
            d = os.path.join(base(l), "annunci", sub, "index.html")
            os.makedirs(os.path.dirname(d), exist_ok=True)
            open(d, "w", encoding="utf-8").write(fascia_arrivo(testo, l))
    print("ok", len(G.LANGS), "pagine /sostieni-progetti/annunci/ (+ associazione, come-donare)")


if __name__ == "__main__":
    main()
