# -*- coding: utf-8 -*-
"""Genera le pagine statiche del sito in cinque lingue."""
import os, sys, html, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from testi_donorscribe import *
from testi_sito import SITE
from testi_revisione_donorscribe import REV

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_RS = json.load(open(os.path.join(ROOT, "tools", "testi_restyling.json"), encoding="utf-8"))   # testi della revisione ChatGPT del 15/12 (approvati da Rosa), per lingua
def RS(l, key, default=None):
    """Testo della revisione per lingua; se manca in quella lingua torna il valore di prima (nessun buco)."""
    return _RS.get(key, {}).get(l) or default
# «Tutto sul PC, senza abbonamenti» + uso non professionale (Rosa 18/12/2026, testi ChatGPT): sovrascrive i testi precedenti in 5 lingue
TPC = json.load(open(os.path.join(ROOT, "tools", "testi_tutto_sul_pc.json"), encoding="utf-8"))
for _l, _x in TPC.items():
    _t = T[_l]
    _t["ds_lead"], _t["lic_free_line"], _t["ds_desc"], _t["who_p"], _t["terr_decl"] = _x["lead"], _x["free_line"], _x["ds_desc"], _x["who_p"], _x["terr_decl"]
    _t["content_p"] = _x["content_p"] + "\n" + "\n".join(_t["content_p"].split("\n")[1:])
    if _x.get("what_first"):
        _t["what_items"] = [(_t["what_items"][0][0], _x["what_first"])] + list(_t["what_items"][1:])
    REV[_l]["tool"] = _x["sw_lead"]
    _RS.setdefault("do_story_p", {})[_l] = _x["do_story"]
# Revisione dal file Word di Rosa (18/12/2026): schede approvate; testi ChatGPT Sol in 5 lingue
REV18 = json.load(open(os.path.join(ROOT, "tools", "testi_revisione_18_12.json"), encoding="utf-8"))
def _cap(x): return x[:1].upper() + x[1:]
for _l, _x in REV18.items():
    _t = T[_l]
    TPC[_l]["h3_p"] = _x["h3_p"]
    _link = [ln for ln in _t["content_p"].split("\n") if ln.startswith("[LINK: ")]   # niente frase sull'IP: resta il link all'informativa
    _t["content_p"] = _x["content_p"] + "".join("\n" + ln for ln in _link)
    _t["who_p2"] = _x["why_personal"]
    for _k in ("sup_note_emo", "bank_eyebrow", "bank_p", "imp_note", "imp_note_short"): _t[_k] = _x[_k]
    for _k in ("imp_items", "imp_items_ds"):
        if _t.get(_k): _t[_k] = list(_t[_k][:-1]) + [_x["imp_tech"]]
    _fa = list(_t["first_about"])
    _fa[2] = (_fa[2][0], _x["inst"]); _fa[3] = (_fa[3][0], _x["rights"]); _fa[4] = (_fa[4][0], _x["comm"])
    _t["first_about"] = _fa; _t["first_work"] = _fa[1:]
    for _k, _v in (("c6_desc", "tech_home"), ("work_s3_p", "work_s3_p"), ("acc_guide", "acc_guide"), ("dn_p1", "dn_p1"), ("acc_contact_p", "acc_contact_p"), ("acc_support_p", "acc_support_p")):
        if _x.get(_v): _RS.setdefault(_k, {})[_l] = _x[_v]
    _t["_site_tech"], _t["_companies"] = _x["site_tech"], _x["companies"]
def tutto_pc(l):
    x = TPC[l]
    cards = "".join(f'<article class="ds-hl-card"><h3>{e(x[a])}</h3><p>{e(x[b])}</p></article>' for a, b in (("h1_t", "h1_p"), ("h2_t", "h2_p"), ("h3_t", "h3_p")))
    return f'<section class="ds-highlight" id="sul-pc"><div class="container"><h2>{e(x["h_title"])}</h2><div class="ds-hl-grid">{cards}</div><p class="ds-hl-note">{e(x["h_note"])}</p></div></section>'
CSS = "/donorscribe-base.css"  # copia del foglio di stile del sito, indipendente dal nome (con hash) che cambia a ogni esportazione di ChatGPT Sites
_esc = html.escape
def e(x, quote=True):
    x = _esc(x, quote)
    return f'<span class="todo">{x}</span>' if x.startswith('[TESTO DA INSERIRE') else x

ROUTES = {
    "home": "", "work": "cosa-facciamo", "accanto": "accanto", "about": "chi-siamo",
    "support": "sostienici", "prog": "sostieni-progetti", "tax": "sostienici/benefici-fiscali",
    "ds": "software/donorscribe", "dona": "dona", "ver": "software/donorscribe/verifica",
    "mod": "software/donorscribe/richiedi", "cpc": "software/donorscribe/cambio-pc", "rec": "software/donorscribe/recesso", "cond": "legale/condizioni",
    "dl": "software/donorscribe/scarica", "sw": "software", "priv": "legale/privacy",
    "aup": "legale/aup", "don": "legale/donatori", "act": "attiva", "nat": "natale", "badge": "badge", "missing": "404",
}
ORIGIN = "https://ilfuturoeditutti.it"

ICONS = json.load(open(os.path.join(ROOT, "tools", "icone_lucide.json"), encoding="utf-8"))


def icon(name, tone):
    """Icona Lucide in linea (decorativa) dentro il riquadro tonale del Design System."""
    return f'<span class="ifedt-icon" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false">{ICONS[name]}</svg></span>'


ICONS.setdefault("file-text", '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>')
ICONS.setdefault("mic", '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>')
ICONS.setdefault("refresh-cw", '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>')
PROJECT_ICONS = [("heart-handshake", "green"), ("users", "rose"), ("route", "blue"), ("house", "purple"), ("brain", "teal"), ("monitor", "indigo")]


def prefix(l):
    return "" if l == "it" else "/" + l


def url(l, page):
    path = ROUTES[page]
    return prefix(l) + "/" + (path + "/" if path else "")


def ml(x):
    return ''.join(f'<p>{e(r)}</p>' for r in x.split('\n'))



COND_VERSION = open(os.path.join(ROOT, "tools", "versione_condizioni.txt")).read().strip()   # v6.2 (pubblicata) o v6.3: si cambia solo con tools/imposta_condizioni.py
_V65 = tuple(int(x) for x in COND_VERSION[1:].split(".")) >= (6, 5)   # dalla v6.5: informativa v3.3 e AUP v1.1
_V66 = tuple(int(x) for x in COND_VERSION[1:].split(".")) >= (6, 6)   # dalla v6.6: licenza di un anno, informativa v3.5
DOCS = {"cond": "condizioni-" + COND_VERSION, "priv": ("informativa-privacy-v3.5" if _V66 else "informativa-privacy-v3.3") if _V65 else "informativa-privacy-v3.2", "aup": "aup-v1.1" if _V65 else "aup-v1.0", "don": "informativa-donatori-v1"}

def doc_title(key, l):
    first = open(os.path.join(ROOT, "legale", f"{DOCS[key]}-{l}.txt"), encoding="utf-8").readline().lstrip("# ").strip()
    return first

def doc_label(key, l):
    # etichetta breve = parte centrale del titolo del documento (nessun testo scritto da noi)
    return doc_title(key, l).split(" — ")[1].strip()

SX = {"nat": "natale", "support": "sostienici", "home": "home", "accanto": "accanto", "work": "cosa-facciamo", "about": "chi-siamo", "tax": "benefici", "dona": "dona", "sw": "software", "ds": "software"}   # pagina -> nome immagine in immagini/sito/
SX_ALT = json.load(open(os.path.join(ROOT, "tools", "testi_stile_immagini_alt.json"), encoding="utf-8")) if os.path.exists(os.path.join(ROOT, "tools", "testi_stile_immagini_alt.json")) else {}
def sx_on(page):
    n = SX.get(page)
    return bool(n) and os.path.exists(os.path.join(ROOT, "immagini", "sito", n + "-960.webp"))
def sx_fig(page, l):
    if not sx_on(page): return ""
    n = SX[page]; alt = SX_ALT.get(page, {}).get(l, "")
    return (f'<figure class="sx-fig" data-sx="{page}"><img src="/immagini/sito/{n}-960.webp" srcset="/immagini/sito/{n}-600.webp 600w, /immagini/sito/{n}-960.webp 960w" '
            f'sizes="(max-width:899px) 92vw, 46vw" width="960" height="720" alt="{e(alt)}" fetchpriority="high" decoding="async"/></figure>')


YEAREND = {"it": "Con una donazione entro il 31 dicembre, puoi contribuire a dare vita ai nostri progetti per il 2027. Anche un contributo di 10 € sostiene il nostro impegno per le famiglie.",
    "en": "By donating by 31 December, you can help bring our 2027 projects to life. Even a donation of €10 supports our work for families.",
    "fr": "En faisant un don d'ici le 31 décembre, vous pouvez contribuer à donner vie à nos projets pour 2027. Même un don de 10 € soutient notre engagement auprès des familles.",
    "de": "Mit einer Spende bis zum 31. Dezember können Sie dazu beitragen, unsere Projekte für 2027 zu verwirklichen. Auch mit einer Spende von 10 € unterstützen Sie unser Engagement für Familien.",
    "es": "Con una donación hasta el 31 de diciembre, puedes contribuir a dar vida a nuestros proyectos para 2027. Incluso una donación de 10 € apoya nuestro compromiso con las familias."}
def yearend(l):
    # visibile fino alla fine del 31/12/2026 (ora di Roma = 23:00 UTC); /invito-fine-anno.js lo toglie da solo dopo la scadenza
    return f'<p class="sx-yearend" data-until="2026-12-31T23:00:00Z">{e(YEAREND[l])}</p>'
YEAREND_JS = '<script src="/invito-fine-anno.js" defer></script>'


SVC_PAGES = ("mod", "dl", "ver", "rec", "act", "badge")   # pagine di servizio DonorScribe: solo colori, spazi e contrasto


def head(l, title, desc, page):
    emo = '<link rel="stylesheet" href="/ifedt-emotion.css"/>' if page in ("home", "work", "support", "dona", "nat") else ""
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{ORIGIN}{url(x,page)}"/>' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{url("it",page)}"/>'
    robots = '<meta name="robots" content="noindex"/>' if page in ("missing", "act", "badge") else ""
    if page == "act": robots += '<meta name="referrer" content="no-referrer"/>'   # la chiave sta nel frammento: niente referrer, niente statistiche
    return (f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"/><link rel="stylesheet" href="{CSS}"/><link rel="stylesheet" href="/donorscribe.css"/>'
            f'<link rel="stylesheet" href="/sito.css"/>{emo}{'<link rel="stylesheet" href="/sito-stile.css"/>' if (sx_on(page) or page in SVC_PAGES) else ''}<link rel="canonical" href="{ORIGIN}{url(l,page)}"/>{alts}{robots}'
            f'<meta property="og:title" content="{e(title)}"/><meta property="og:description" content="{e(desc)}"/><meta property="og:locale" content="{LOCALE[l]}"/>'
            f'<meta property="og:image" content="{ORIGIN}/hero-community.jpg"/><meta property="og:type" content="website"/>'
            '</head><body>\n' + ('<span data-sx="sv" hidden></span>' if page in SVC_PAGES else ''))


COLL = json.load(open(os.path.join(ROOT, "tools", "testi_progetti_collegamenti.json"), encoding="utf-8"))


def _progetti(l):
    f = "testi_sostieni_progetti.json" if l == "it" else f"testi_sostieni_progetti_{l}.json"
    return json.load(open(os.path.join(ROOT, "tools", f), encoding="utf-8"))["casi"]


def home_projects(l):
    """Sezione della home con i cinque progetti: titolo, obiettivo e pulsante verso la pagina del progetto."""
    c = COLL[l]; page = url(l, "prog")
    cards = "".join(
        f'<article class="ifedt-card{" sx-pcard" if sx_on("home") else ""}">' + (f'<img class="sx-thumb" src="/immagini/sostieni/{x["id"]}-600.webp" width="600" height="400" alt="" loading="lazy" decoding="async"/>' if sx_on("home") else '') + f'<h3>{e(x["titolo"])}</h3>' + (f'<p class="ifedt-example"><strong>{e(x["home_esempio"][0])}</strong> – {e(x["home_esempio"][1][0].upper() + x["home_esempio"][1][1:])}.</p><p class="ifedt-goal">{e(x["obiettivo"])}</p>' if x.get("home_esempio") else f'<p><strong>{e(x["obiettivo"])}</strong></p>') +
        f'<a class="button button-coral" href="{page}#{e(x["id"])}">{e(c["home_card_cta"])}</a></article>'
        for x in _progetti(l))
    return (f'<section class="volunteer-section ifedt-impact" id="progetti"><div class="container"><p class="eyebrow dark">{e(c["home_eyebrow"])}</p>'
            f'<h2>{e(c["home_h"])}</h2><p>{e(c["home_intro"])}</p>'
            + (f'<p><a class="button button-coral" href="{url(l, "dona")}#dona">{e(c["home_free_cta"])}</a></p>' if c.get("home_free_cta") else '') + f'<div class="ifedt-grid">{cards}</div><p><a class="text-link" href="{page}">{e(c["home_all"])}</a></p></div></section>\n')


def choose_block(l, general_href):
    """Scelta tra sostegno generale e progetto specifico, con la spiegazione di dove vanno i soldi."""
    c = COLL[l]
    return (f'<section class="volunteer-section ifedt-impact" id="scegli"><div class="container"><h2>{e(c["choose_h"])}</h2><div class="ifedt-grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,18rem),1fr))">'
            f'<article class="ifedt-card"><h3>{e(c["choose_general_h"])}</h3><p>{e(c["choose_general_p"])}</p><a class="button button-coral" href="{general_href}">{e(c["choose_general_cta"])}</a></article>'
            f'<article class="ifedt-card"><h3>{e(c["choose_project_h"])}</h3><p>{e(c["choose_project_p"])}</p><a class="button button-coral" href="{url(l, "prog")}">{e(c["choose_project_cta"])}</a></article>'
            f'</div></div></section>\n')


def header(l, page, home=False):
    t = T[l]
    n = SITE[l]["nav"]
    label, menu, *_ = SITE[l]["ui"]
    sw = "".join(f'<a href="{url(x,page)}" hreflang="{x}" lang="{x}"' + (' aria-current="true" class="on"' if x == l else '') + f'>{NAMES[x]}</a>' for x in LANGS)
    links = (
        ("work", n[1]), ("accanto", n[2]), ("about", n[3]),
        ("support", n[4]), ("prog", COLL[l]["menu_label"]), ("sw", n[6]), ("dona", n[5]),
    )
    def item(target, text, desktop=False):
        current = ' aria-current="page"' if page == target else ""
        classes = ' class="button button-small button-coral"' if target == "dona" and desktop else ""
        return f'<a href="{url(l,target)}"{classes}{current}>{e(text)}</a>'

    desktop_links = "".join(item(*link, desktop=True) for link in links)
    mobile_links = item("home", n[0]) + "".join(item(*link) for link in links)
    return (f'<main class="site-page{" home-page" if home else " inner-page support-page"}"><a class="skip-link" href="#contenuto">{e(t["skip"])}</a>'
            f'<div class="lang-bar"><div class="container"><nav aria-label="{e(t["lang_label"])}">{sw}</nav></div></div>\n'
            '<header class="site-header inner-header"><div class="container header-inner">'
            f'<a class="brand" href="{url(l,"home")}"><img class="brand-logo" src="/logo-il-futuro.jpg" alt="" width="58" height="58"/><span class="brand-name">{HOLDER}</span></a>'
            f'<nav class="desktop-nav ds-nav" aria-label="{e(label)}">{desktop_links}</nav>'
            f'<details class="mobile-menu"><summary>{e(menu)}</summary><nav aria-label="{e(label)}">{mobile_links}</nav></details>'
            '</div></header>\n')


def footer(l, software=True, mail=None):
    t = T[l]
    sub, seat, cf, contact = SITE[l]["footer"]
    legal = (f'<a href="{url(l,"cond")}">{e(t["l_terms"])}</a> <a href="{url(l,"priv")}">{e(t["l_priv"])}</a>'
             f' <a href="{url(l,"aup")}">{e(doc_label("aup", l))}</a>'
             f' <a href="{url(l,"don")}">{e(doc_label("don", l))}</a>'
             f' <a href="{url(l,"work")}">{e(t["l_proj"])}</a>'
             ' <span class="ds-credit"><a href="https://db-ip.com" target="_blank" rel="noreferrer">IP Geolocation by DB-IP</a></span>') if software else (
             f'<a href="{url(l,"don")}">{e(doc_label("don", l))}</a> <a href="{url(l,"work")}">{e(t["l_proj"])}</a>'
             ' <a href="https://www.facebook.com/1216656081533587" target="_blank" rel="noreferrer">Facebook</a>')
    mail = mail or (MAIL if software else "info@ilfuturoeditutti.it")
    return (f'<footer class="site-footer"><div class="container footer-top"><div class="footer-brand"><a class="footer-home" href="{url(l,"home")}">{HOLDER}</a><p>{e(sub)}</p></div>'
            f'<div><p>{e(t["f_assoc"])}<br/>{e(seat)} · Pinarolo Po (PV)<br/>{e(cf)} {CF}</p></div>'
            f'<div><p><a href="mailto:{mail}">{mail}</a></p></div></div>'
            f'<div class="container ds-legal">{legal}</div>'
            f'<div class="container footer-bottom"><p>© 2026 {HOLDER} · {e(t["closing"])}</p><p>{e(contact)}</p></div></footer>'
            '</main><script src="/donorscribe.js" defer></script></body></html>\n')


NAT = json.load(open(os.path.join(ROOT, "tools", "testi_natale_dona.json"), encoding="utf-8"))

def payments(l, tax=False, emo=False, generic=False):
    # Il collegamento SumUp (checkout dal server licenze) è ancora da attivare: pulsanti disabilitati.
    # Non riusare i link SumUp della quota associativa.
    t = T[l]
    cards = ""
    def donation_card(amt, name, text, feat, ic=None, tone=None):
        head_row = (f'<div class="ifedt-row">{icon(ic, tone)}<p class="donation-name">{e(name)}</p></div>' if emo and ic else f'<p class="donation-name">{e(name)}</p>')
        return (f'<article class="donation-card{" featured" if feat else ""}"' + (f' data-tone="{tone}"' if emo and tone else '') + '>' + (f'<span class="recommended">{e(t["rec"])}</span>' if feat else "") +
                head_row + f'<p class="donation-amount"><span>€</span>{amt}</p>' + (f'<p class="donation-sugg"><small>{e(t["pay_sugg"])}</small></p>' if feat else '') + f'<p{" class=\"ifedt-msg\"" if emo else ""}>{e(text)}</p>'
                f'<span class="button {"button-coral" if feat else "button-secondary-dark"}" role="button" tabindex="0" data-pay="{amt}" data-on="{e(t["pay_btn"].replace("{importo}", amt + " €"))}">{e(t["pay_btn"].replace("{importo}", amt + " €"))}</span></article>')
    fallback_tones = [("sprout", "green"), ("heart-handshake", "blue"), ("hand-heart", "purple"), ("sun", "gold")]
    N = NAT[l]
    if generic and emo and t.get("emo_tiers"):
        # Percorso del donatore (Dona, Natale): 10, 20 (consigliato), 50, 100; il 39 resta solo nel percorso DonorScribe, l'80 passa tra gli altri importi
        et = t["emo_tiers"]
        gen = [("10", N["tier10_name"], N["tier10_text"], "sprout", "green"), ("20", N["tier20_name"], N["tier20_text"], "heart-handshake", "blue"), et[1], et[3]]
        for i, (amt, name, text, ic, tone) in enumerate(gen):
            cards += donation_card(amt, name, text, i == 1, ic, tone)
    elif emo and t.get("emo_tiers"):
        for i, (amt, name, text, ic, tone) in enumerate(t["emo_tiers"]):
            cards += donation_card(amt, name, text, i == 0, ic, tone)
    else:
        for i, (amt, name, text) in enumerate(t["cards"]):
            ic, tone = fallback_tones[i] if i < 4 else (None, None)
            cards += donation_card(amt, name, text, i == 0, ic, tone)
    on, ot = (t["emo_other"] if emo and t.get("emo_other") else (t["other"], t["other_t"]))
    oicon = f'<div class="ifedt-row">{icon("heart", "rose")}<p class="donation-name">{e(on)}</p></div>' if emo and t.get("emo_other") else f'<p class="donation-name">{e(t["other"])}</p>'
    cards += (f'<article class="donation-card"' + (' data-tone="rose"' if emo and t.get("emo_other") else '') + f'>{oicon}<p class="donation-amount"><span>€</span><input class="f-in ds-other" id="pay-other" type="number" inputmode="numeric" min="5" max="10000" step="1" placeholder="{e(t["other_ph"])}" aria-label="{e(t["other"])}" data-err="{e(t["other_err"])}"/></p><p{" class=\"ifedt-msg\"" if emo else ""}>{e(ot)}</p>'
              f'<p class="f-err" id="pay-other-err" role="alert" hidden></p>'
              f'<span class="button button-secondary-dark" role="button" tabindex="0" data-pay-other data-on="{e(t["pay_btn"])}">{e(t["pay_btn"].replace("{importo}", "… €"))}</span></article>')
    more = ""
    if emo and t.get("emo_tiers_more"):
        extra_t = ([t["emo_tiers"][2]] if generic else []) + list(t["emo_tiers_more"])
        mc = "".join(donation_card(a, n, m, False, ic, tone) for a, n, m, ic, tone in extra_t)
        more = f'<details class="ifedt-more"><summary>{e(t["emo_more"])}</summary><div class="donation-grid ds-grid">{mc}</div></details>'
    banksec = (
     f'<section class="bank-section" id="bonifico"><div class="container bank-grid"><div><p class="eyebrow dark">{e(t["bank_eyebrow"])}</p><h2>{e(t["bank_h"])}</h2><p>{e(t["bank_p"])}</p>'
     f'<p><strong>{e(t["reason"])}:</strong> {e(N["bank_reason_generic"] if generic else t["reason_v"]).replace(" - [RIFERIMENTO]", "")}</p><p class="external-note ds-left">{e(N["bank_note_generic"] if generic else t["bank_note"])}</p>' + f'</div>'
     f'<div class="iban-box ds-iban"><div><small>{e(t["holder"])}</small><strong>{HOLDER}</strong></div>'
     f'<div><small>{e(t["iban"])}</small><strong id="iban-val">{IBAN_SP}</strong></div>'
     f'<div><small>{e(t["cf"])}</small><strong>{CF}</strong></div>'
     f'<button type="button" data-copy="{IBAN}" data-done="{e(t["copied"])}">{e(t["copy"])}</button></div></div></section>')
    cardsec = (
     f'<section class="donation-section" id="carta"><div class="container"><div class="section-heading donation-heading"><h2>{e(t["card_h"])}</h2></div>'
     f'<div class="donation-grid ds-grid">{cards}</div>' + more +
     (f'<p class="ds-free"><strong>{e(t["free"])}</strong></p>' if not generic else '') + f'<p class="external-note">{e(t["sup_note_emo"] if emo and t.get("sup_note_emo") else t["sup_note"])}</p><p class="external-note">{e(t["sumup_note"])}</p></div></section>')
    return (
     f'<div id="ds-pay" data-lang="{l}" data-err="{_esc(t["pay_err"])}" hidden></div>'
     f'<section class="donation-section" id="dona"><div class="container"><div class="section-heading donation-heading"><p class="eyebrow dark">{e(t["pay_eyebrow"])}</p><h2>{e(t["pay_h"])}</h2><p>{e(t["pay_intro"])}</p></div></div></section>'
     + (cardsec + banksec if emo else banksec + cardsec) + (f'<section class="donation-section"><div class="container"><p class="external-note" id="note-fiscali">{e(t["tax_note"])}</p></div></section>' if tax else ""))

def impact(l, variant=None):
    t = T[l]
    items = t["imp_items"]; note = t["imp_note"]
    fiscal = (f'<p><strong>{e(t["fiscal"])}:</strong> <a class="text-link" href="/sostienici/#benefici-fiscali">{e(t["fiscal_link"])}</a></p>')
    head_ = (f'<section class="volunteer-section" id="impatto"><div class="container volunteer-grid"><div><p class="eyebrow dark">{e(t["imp_eyebrow"])}</p><h2>{e(t["imp_h"])}</h2></div>')
    if variant in ("site", "home", "work", "support"):
        # Design System: sei schede progetto a tutta larghezza (icona, titolo, frase, descrizione); testi di revisione per pagina
        x = t.get("imp_site")
        if x:
            cards, lead, bold, close = [(a.rstrip(":").rstrip(), b) for a, b in x["items"]], x["lead"], x["bold"], x["close"]
        else:
            cards = [tuple(v.strip() for v in it.split(":", 1)) if ":" in it else (it, "") for it in t["imp_items"]]
            lead = bold = close = ""
        title_h = t["imp_h"]; report = ""
        if variant == "home":
            title_h = RS(l, "imp_h_home", title_h); lead = RS(l, "imp_lead_home", lead); bold = ""; close = RS(l, "imp_close_home", close); report = RS(l, "home_report", "")
        elif variant == "work":
            title_h = RS(l, "imp_h_work", title_h)
        use_desc = variant in ("home", "support")
        def card_html(i, ti, de, ic, tone):
            ph = RS(l, f"c{i+1}_phrase"); ds = RS(l, f"c{i+1}_desc") if use_desc else None
            return (f'<article class="ifedt-card" data-tone="{tone}"><div class="ifedt-row">{icon(ic, tone)}<h3>{e(ti)}</h3></div>'
                    + (f'<p class="ifedt-phrase">{e(ph)}</p>' if ph else '') + (f'<p class="ifedt-copy">{e(ds or de)}</p>' if (ds or de) else '') + '</article>')
        if variant == "work" and t.get("_site_tech"): cards[-1] = (cards[-1][0], _cap(t["_site_tech"]))   # «per lo studio, la ricerca non professionale e le attività personali»
        grid = "".join(card_html(i, ti, de, ic, tone) for i, ((ti, de), (ic, tone)) in enumerate(zip(cards, PROJECT_ICONS)))
        more = f'<p><a class="text-link" href="{url(l, "work")}">{e(RS(l, "sup_see_work"))}</a></p>' if variant == "support" and RS(l, "sup_see_work") else ""
        return (f'<section class="volunteer-section ifedt-impact" id="impatto"><div class="container"><p class="eyebrow dark">{e(t["imp_eyebrow"])}</p><h2>{e(title_h)}</h2>'
                + (f'<p class="ifedt-lead">{e(lead)}</p>' if lead else '') + f'<div class="ifedt-grid">{grid}</div>'
                + (f'<p><strong>{e(bold)}</strong></p>' if bold else '') + (f'<p>{e(close)}</p>' if close else '') + (f'<p>{e(report)}</p>' if report else '') + (f'<p>{e(t["_companies"])}</p>' if variant in ("work", "support") and t.get("_companies") else '')
                + (f'<p>{e(t["imp_note"])}</p>' if not x else '') + more + fiscal + '</div></section>')
    if variant == "dona" and RS(l, "imp_h_dona"):
        head_ = head_.replace(e(t["imp_h"]), e(RS(l, "imp_h_dona")))
    if variant == "ds" and t.get("imp_items_ds"): items = t["imp_items_ds"]   # scheda M22
    if variant in ("ds", "dona") and t.get("imp_note_short"): note = t["imp_note_short"]   # schede M22/M24
    li = "".join(f"<li>{e(x)}</li>" for x in items)
    return (head_ + f'<div><ul class="ds-list">{li}</ul><p>{e(note)}</p>{fiscal}</div></div></section>')

AVV = json.load(open(os.path.join(ROOT, "tools", "testi_download_avviso.json"), encoding="utf-8"))


def avviso(l):
    """Avviso SmartScreen. Tolti il dato VirusTotal del 13/12 e l'impronta SHA-256 fissa (riferiti al vecchio installer): la verifica vale con l'elenco firmato della pagina «Verifica il file»."""
    a = AVV[l]
    return (f'<div class="ds-warn"><h3>{e(a["h"])}</h3><p>{e(a["p1"])}</p>'
            f'<p class="ds-steps">{e(a["steps"])}</p>'
            f'<p><a class="text-link" href="{url(l, "ver")}">{e(VER[l]["link_label"])}</a></p></div>')

NOTA = json.load(open(os.path.join(ROOT, "tools", "testi_nota_versione.json"), encoding="utf-8"))


def nota_versione(l):
    """Novità dell'ultima versione del programma, sulla pagina di download (testi di ChatGPT Sol, 5 lingue)."""
    n = NOTA[l]
    li = "".join(f"<li>{e(x)}</li>" for x in n["items"])
    intro = f'<p>{e(n["intro"])}</p>' if n.get("intro") else ""
    fin = f'<p>{e(n["fin"])}</p>' if n.get("fin") else ""
    return f'<div class="ds-terr-box ds-notice"><h3>{e(n["h"])}</h3>{intro}<ul class="ds-list">{li}</ul>{fin}</div>'


CPC_TITLE = {"it": "Ho cambiato o perso il computer", "en": "I\u2019ve replaced or lost my computer", "fr": "J\u2019ai chang\u00e9 ou perdu mon ordinateur",
             "de": "Ich habe meinen Computer ersetzt oder verloren", "es": "He cambiado o perdido mi ordenador"}

def cpc_link(l):
    """Collegamento alla pagina del cambio PC: nascosto finch\u00e9 modulo-config.js non porta deviceRelease:true (lo rivela donorscribe-cambiopc-link.js)."""
    return f'<p class="ds-cpc" data-cambiopc hidden><a class="text-link" href="{url(l,"cpc")}">{e(CPC_TITLE[l])}</a></p>'

PAY_SCRIPTS = '<script src="/modulo-config.js"></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script><script src="/donorscribe-badge.js" defer></script>'


def page_ds(l):
    t = T[l]
    subj = t["lic_mail_subj"].replace(" ", "%20")
    li = "".join(f"<li>{e(x)}</li>" for x in t["lic_li"])
    send = "".join(f"<p>{e(x)}</p>" for x in t["send_p"])
    lt = "ol" if t.get("lic_ol") else "ul"
    extra = ""
    if t.get("what_items"):
        items = "".join(f"<li><strong>{e(a)}</strong>: {e(b)}</li>" for a, b in t["what_items"])
        lst = f'<ul class="ds-list">{items}</ul>'
        if sx_on("ds") and len(t["what_items"]) == 3:
            lst = '<div class="sx-feat">' + "".join(f'<article class="feature-card">{icon(ic, "")}<h3>{e(a)}</h3><p>{e(b)}</p></article>' for ic, (a, b) in zip(("file-text", "mic", "refresh-cw"), t["what_items"])) + '</div>'
        extra = (lst + f'<h3>{e(t["who_h"])}</h3><p>{e(t["who_p"])}</p>' + (f'<p>{e(t["who_p2"])}</p>' if t.get("who_p2") else '') + f'<h3>{e(t["content_h"])}</h3>' + "".join((f'<p><a class="text-link" href="{url(l,"priv")}">{e(x[7:-1])}</a></p>' if x.startswith("[LINK: ") else f'<p><span class="todo">{e(x)}</span></p>' if x.startswith("[") else f"<p>{e(x)}</p>") for x in t["content_p"].split("\n")))
    what = f'<p>{e(t["what_p1"])}</p>' if t.get("what_p1") else ""
    free_line = f'<p><strong>{e(t["lic_free_line"])}</strong></p>' if t.get("lic_free_line") else ""
    free_line += f'<div class="ds-terr">{ml(t.get("terr_notice_ds", t["terr_notice"]))}</div>'
    return (head(l, t["ds_title"], t["ds_desc"], "ds") + header(l, "ds") +
     f'<section class="page-hero support-page-hero{" sx-has-fig" if sx_on("ds") else ""}" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">{e(t["ds_eyebrow"])}</p><h1>{e(t["ds_h1"])}</h1><p class="page-lead">{e(t["ds_lead"])}</p>'
     f'<p class="ds-cta"><a class="button button-coral" href="#licenza">{e(t["cta_lic"])}</a> <a class="button button-secondary-dark" href="#dona">{e(t["cta_don"])}</a></p>{anno(l,"page_ds")}{anno(l,"page_miglioramento")}{free_line}</div>{sx_fig("ds", l)}</div></section>'
     + tutto_pc(l) +
     f'<section class="volunteer-section" id="cose"><div class="container volunteer-grid"><div><h2>{e(t["what_h"])}</h2></div><div>{what}{extra}</div></div></section>'
     f'<section class="bank-section" id="licenza"><div class="container volunteer-grid"><div><h2>{e(t["lic_h"])}</h2><{lt} class="ds-list">{li}</{lt}>{cpc_link(l)}</div>'
     f'<div><h3>{e(t["lic_how"])}</h3><p>{e(t["lic_how_p"])}</p>{send}'
     f'<div class="ds-terr-box">{ml(t.get("terr_notice_ds", t["terr_notice"]))}</div>'
     f'<p><label class="ds-decl"><input type="checkbox" id="ds-terr-ok"/> {e(t["terr_decl"])}</label></p>'
     f'<p><a class="button button-coral" id="ds-req" href="{url(l,"mod")}">{e(t["cta_lic"])}</a></p>'
     f'<p><a class="text-link" href="{url(l,"ver")}">{e(VER[l]["link_label"])}</a></p>'
     f'<p>{e(t["dl_micro"])}</p>'
     + avviso(l) +
     f'<p>{e(t["lic_mail_note"])}<br/><a class="text-link" href="mailto:{MAIL}?subject={subj}">{MAIL}</a></p></div></div></section>'
     + payments(l) + impact(l, "ds") + f'<section class="volunteer-section"><div class="container"><p class="ds-free"><strong>{e(t["closing"])}</strong></p></div></section>' + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-cambiopc-link.js" defer></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script><script src="/donorscribe-badge.js" defer></script>'))

def first(l, page=None):
    t = T[l]
    if not t.get("first_items"): return ""
    fh = RS(l, "first_h_" + str(page), t["first_h"]) if page else t["first_h"]
    lk = "about" if page == "dona" else page   # la pagina Dona usa la scheda M05 (stessi fatti verificati di Chi siamo)
    if t.get("first_" + str(lk)):   # schede M05 (Chi siamo) e M04 (Cosa facciamo)
        li = "".join(f"<li><strong>{e(a)}</strong> {e(b)}</li>" for a, b in t["first_" + lk])
    else:
        li = "".join(f"<li>{e(x)}</li>" for x in t["first_items"])
    return f'<section class="volunteer-section" id="primi-passi"><div class="container volunteer-grid"><div><h2>{e(fh)}</h2></div><div><ul class="ds-list">{li}</ul></div></div></section>'

def before(l):
    t = T[l]
    ps = "".join(f"<p>{e(x)}</p>" for x in t["before_p"])
    return (f'<section class="volunteer-section" id="prima-di-iniziare"><div class="container volunteer-grid"><div><h2>{e(t["before_h"])}</h2></div><div>{ps}</div></div></section>')

def requested(l):
    t = T[l]
    ps = "".join(f"<p>{e(x)}</p>" for x in t["dn_p"][:2])
    return (f'<section class="bank-section" id="hai-richiesto"><div class="container volunteer-grid"><div><h2>{e(t["dn_h"])}</h2></div><div>{ps}</div></div></section>')

def vurl(l): return f"{prefix(l)}/software/donorscribe/verifica/"

GIFT = {"it": "È il nostro regalo per tutti.", "en": "It is our gift to everyone.", "fr": "C'est notre cadeau à tous.", "de": "Es ist unser Geschenk an alle.", "es": "Es nuestro regalo para todos."}
def gift_split(l, txt):
    """Evidenzia la frase «regalo per tutti» (verde scuro su verde tenue): messaggio chiave della pagina, non un'azione di donazione (il corallo resta ai pulsanti)."""
    g = GIFT[l]
    if g not in txt: return f"<p>{e(txt)}</p>"
    a, b = txt.split(g, 1)
    return f'<p>{e(a.strip())}</p><p class="ifedt-gift">{e(g)}</p><p>{e(b.strip())}</p>'

def q1_section(l):
    N = NAT[l]
    items = "".join(f"<li>{e(N['q1_i'+str(i)])}</li>" for i in range(1, 6))
    return (f'<section class="volunteer-section" id="primi-mesi-2027"><div class="container volunteer-grid"><div><h2>{e(N["q1_h"])}</h2></div>'
            f'<div><p>{e(N["q1_intro"])}</p><ul class="ds-list">{items}</ul><p><strong>{e(N["dona_lead_cta"])}</strong></p></div></div></section>')

def page_dona(l):
    t = T[l]
    lead = RS(l, "do_lead", t["do_lead"]); slogan = RS(l, "do_slogan")
    hero = (f'<section class="page-hero support-page-hero{" sx-has-fig" if sx_on("dona") else ""}" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">{e(t["do_eyebrow"])}</p><h1>{e(t["do_h1"])}</h1><p class="page-lead">{e(lead)}</p>'
            + (f'<p class="page-lead"><strong>{e(slogan)}</strong></p>' if slogan else '') + f'</div>{sx_fig("dona", l)}</div></section>')
    req = requested(l)
    if RS(l, "dn_p1"):   # riquadro «Hai richiesto DonorScribe?»: licenza gratuita, chiave subito, donare facoltativo
        req = (f'<section class="bank-section" id="hai-richiesto" hidden data-ds-licenza><div class="container volunteer-grid"><div><h2>{e(t["dn_h"])}</h2></div><div><p>{e(RS(l, "dn_p1"))}</p></div></div></section>')
    story = ""
    if RS(l, "do_story_h"):
        story = (f'<section class="volunteer-section ifedt-callout-section" id="prima-di-iniziare"><div class="container"><aside class="ifedt-callout"><h2>{e(RS(l, "do_story_h"))}</h2>{gift_split(l, RS(l, "do_story_p"))}</aside></div></section>')
    else:
        story = before(l)
    thanks = (f'<section class="volunteer-section" id="grazie"><div class="container"><p class="ds-free"><strong>{e(RS(l, "do_thanks"))}</strong></p></div></section>' if RS(l, "do_thanks") else "")
    return (head(l, t["do_title"], t["do_desc"], "dona") + header(l, "dona") + hero + choose_block(l, "#dona")
     + req + q1_section(l) + payments(l, tax=True, emo=True, generic=True) + impact(l, "dona") + first(l, "dona") + story +
     f'<section class="volunteer-section"><div class="container"><p><a class="text-link" href="{url(l,"ds")}">{e(t["more"])}</a></p><p class="external-note ds-left">{e(t["member_note"])}</p></div></section>' + thanks + footer(l, mail="info@ilfuturoeditutti.it").replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script><script src="/donorscribe-badge.js" defer></script>'))

VER = json.load(open(os.path.join(ROOT, "tools", "testi_verifica.json"), encoding="utf-8"))


VERIFY_SCRIPTS = '<script src="/verifica-config.js"></script><script src="/donorscribe-verifica.js" defer></script>'


def page_verifica(l):
    t = T[l]; v = VER[l]
    steps = "".join(f"<li>{e(v[k])}</li>" for k in ("step1", "step2", "step3"))
    return (head(l, v["title"], v["lead"], "ver") + header(l, "ver") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(v["title"])}</h1><p class="page-lead">{e(v["lead"])}</p></div></div></section>'
     f'<section class="volunteer-section"><div class="container"><ol class="v-steps">{steps}</ol>'
     f'<p><a class="button button-coral" href="{url(l,"ds")}#licenza">{e(v["step1"])}</a></p>'
     f'<div id="verifica" data-testi="{_esc(json.dumps(v, ensure_ascii=False), quote=True)}">'
     f'<label id="v-drop" class="v-drop" for="v-file"><span class="v-big">{e(v["drop_text"])}</span><span class="button button-secondary-dark">{e(v["drop_btn"])}</span>'
     f'<input id="v-file" type="file" class="v-input"/></label>'
     f'<div id="v-out" class="v-out" role="status" aria-live="polite" tabindex="-1" hidden></div></div>'
     f'<p class="external-note ds-left">{e(v["privacy"])}</p></div></section>' + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/verifica-config.js"></script><script src="/donorscribe-verifica.js"></script>'))

MOD = json.load(open(os.path.join(ROOT, "tools", "testi_modulo.json"), encoding="utf-8"))
OFF = {"it": "Il modulo non è ancora attivo: la richiesta non è stata inviata.", "en": "The form is not active yet: your request has not been sent.", "fr": "Le formulaire n’est pas encore actif : votre demande n’a pas été envoyée.", "de": "Das Formular ist noch nicht aktiv: Ihre Anfrage wurde nicht gesendet.", "es": "El formulario aún no está activo: tu solicitud no se ha enviado."}

V63 = json.load(open(os.path.join(ROOT, "tools", "testi_v63_modulo.json"), encoding="utf-8"))
V65 = json.load(open(os.path.join(ROOT, "tools", "testi_v65_modulo.json"), encoding="utf-8"))
ANNO = json.load(open(os.path.join(ROOT, "tools", "testi_licenza_anno.json"), encoding="utf-8"))
def anno(l, key):
    """Dalla v6.6: licenza gratuita per un anno, rinnovabile in base alle risorse (testi ChatGPT, 5 lingue)."""
    if tuple(int(x) for x in COND_VERSION[1:].split(".")) < (6, 6): return ""
    return '<p class="ds-anno">' + re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(ANNO[l][key])) + "</p>"
def v65_on(): return tuple(int(x) for x in COND_VERSION[1:].split(".")) >= (6, 5)
def spec_texts(l):
    """Testi dell'approvazione specifica per la versione attiva. Dalla v6.5 servono tutte e 5 le lingue (ChatGPT): senza, la generazione si ferma."""
    if not v65_on(): return V63[l]
    if not V65[l]: raise SystemExit("Condizioni v6.5: mancano i testi del modulo in " + l + " (tools/testi_v65_modulo.json)")
    return V65[l]["spec"]

def specific_block(l):
    """Condizioni v6.3, art. 12: seconda casella (approvazione specifica ex artt. 1341-1342 c.c.). Nascosta finché modulo-config.js non porta conditions.version a v6.3
    (il server la richiede solo con v6.3). Formula e 12 clausole: testi delle Condizioni v6.3 (IT di riferimento; EN/FR/DE/ES tradotti da ChatGPT). Il codice monouso lo gestisce il server."""
    v = spec_texts(l); items = []
    for i, c in enumerate(v["clauses"]):
        num = re.search(r"(\d+(?:\.\d+)?)", c["art"]).group(1)
        href = f'{url(l, "aup")}#art-7' if i == len(v["clauses"]) - 1 else f'{url(l, "cond")}#art-{num.replace(".", "-")}'
        items.append(f'<li><a href="{href}"><strong>{e(c["art"])}</strong></a> — {e(c["text"])}</li>')
    return (f'<fieldset class="f-row" id="row-specific" hidden><legend class="f-label">{e(v["heading"])}</legend>'
            + (f'<p>{e(v["formula"])}</p>' if not v65_on() else "") + f'<ul>{"".join(items)}</ul>'
            f'<label class="f-chk"><input type="checkbox" name="accept_specific"/> <span>{e(v["formula"])}</span></label>'
            f'<p class="f-err" id="err-specific" role="alert" hidden></p></fieldset>')

def v65_attrs(l):
    if not v65_on(): return ""
    return f' data-errnonprof="{_esc(V65[l]["nonprof_err"])}" data-errlimits="{_esc(V65[l]["limits_err"])}"'

def usage_block(l, t):
    """Fino alla v6.4: tipo di utilizzo (3 scelte). Dalla v6.5 (art. 6-bis e 12): una sola dichiarazione di uso non professionale; il valore inviato al server resta 'personale'."""
    if not v65_on():
        return (f'<fieldset class="f-row" id="row-usage"><legend class="f-label">{e(t["usage_label"])}</legend>'
          + "".join(f'<label class="f-chk"><input type="radio" name="usage_type" value="{v}"/> <span>{e(t["usage_"+v])}</span></label>' for v in ("personale","professionale","promiscuo"))
          + f'<small class="f-help">{e(t["usage_help"])}</small><p class="f-err" id="err-usage" role="alert" hidden></p></fieldset>')
    if not V65[l]: raise SystemExit("Condizioni v6.5: mancano i testi del modulo in " + l)
    v = V65[l]
    return (f'<fieldset class="f-row" id="row-nonprof"><label class="f-chk"><input type="checkbox" name="nonprof"/> <span>{e(v["nonprof"])}</span></label>'
            f'<p class="f-err" id="err-nonprof" role="alert" hidden></p></fieldset>')

def terms_chk(l, m, chk):
    """Dalla v6.5: casella 1 breve («Ho letto e accetto le Condizioni d'uso e le Regole d'uso responsabile»), con i due nomi collegati ai testi."""
    if not v65_on(): return chk("terms", m["terms"])
    pr = V65[l]["terms_parts"]
    return (f'<label class="f-chk"><input type="checkbox" name="terms"/> <span>{e(pr[0])}<a href="{url(l, "cond")}">{e(pr[1])}</a>{e(pr[2])}'
            f'<a href="{url(l, "aup")}">{e(pr[3])}</a>{e(pr[4])}</span></label>')

def limits_block(l):
    """Dalla v6.5, art. 12 punto 1-2: limiti noti in chiaro sopra le caselle; seconda casella = presa d'atto."""
    if not v65_on(): return "", ""
    v = V65[l]
    shown = (f'<fieldset class="f-row" id="row-limitslist"><legend class="f-label">{e(v["limits_h"])}</legend>' + (f'<p>{e(v["limits_intro"])}</p>' if v["limits_intro"] else "") +
             f'<ul>{"".join("<li>" + e(x) + "</li>" for x in v["limits_items"])}</ul>'
             f'<p><a href="{url(l, "cond")}#art-7-1-bis">{e(v["limits_more"])}</a></p></fieldset>')
    box = (f'<fieldset class="f-row" id="row-limits"><label class="f-chk"><input type="checkbox" name="accept_limits"/> <span>{e(v["limits_ack"])}</span></label>'
           f'<p class="f-err" id="err-limits" role="alert" hidden></p></fieldset>')
    return shown, box

OPZ = json.load(open(os.path.join(ROOT, "tools", "testi_modulo_opz.json"), encoding="utf-8"))
def page_modulo(l):
    m = MOD[l]; t = T[l]
    def row(id, label, inner, help_="", extra=""):
        h = f'<small class="f-help">{e(help_)}</small>' if help_ else ""
        return f'<div class="f-row" id="row-{id}"{extra}><label class="f-label" for="{id}">{e(label)}</label>{inner}{h}<p class="f-err" id="err-{id}" role="alert" hidden></p></div>'
    def inp(id, typ="text", extra=""): return f'<input class="f-in" id="{id}" name="{id}" type="{typ}" {extra}/>'
    def chk(name, text, extra=""): return f'<label class="f-chk"><input type="checkbox" name="{name}" {extra}/> <span>{e(text)}</span></label>'
    ageopts = "".join(f'<option>{e(x.strip())}</option>' for x in m["age_options"].split(";"))
    uses = "".join(chk("use", m[f"use{i}"], f'value="{i}"') for i in range(1, 10))
    todo = lambda x: f'<span class="todo">{e(x)}</span>'
    body = (
     f'<p>{e(m["intro"])}</p><p class="external-note ds-left">{e(m["required"])}</p>'
     + anno(l, "page_richiedi") +
     f'<div class="ds-terr-box">{ml(t["terr_notice"])}</div>'
     f'<form id="modulo" novalidate data-off="{_esc(OFF[l])}" data-errspecific="{_esc(spec_texts(l)["err"])}" data-codenote="{_esc(spec_texts(l)["codenote"])}"{v65_attrs(l)} data-testi="{_esc(json.dumps(dict(m, review=T[l]["review_text"], usage_err=T[l]["usage_err"]), ensure_ascii=False), quote=True)}">'
     + row("first", m["first"], inp("first", extra='maxlength="80" autocomplete="given-name"'))
     + row("last", m["last"], inp("last", extra='maxlength="80" autocomplete="family-name"'))
     + row("country", m["country"], '<select class="f-in" id="country" name="country"><option value=""></option></select>', t["terr_help"])
     + rec_info(l)
     + f'<div id="terr-block" hidden class="f-err">{ml(t["terr_form"])}</div>'
     + row("email", m["email"], inp("email", "email", 'required autocomplete="email"'), m["emailhelp"])
     + f'<p class="external-note ds-left">{e(m["nochannel"])}</p>'
     + limits_block(l)[0]
     + anno(l, "modulo_summary")
     + (f'<div class="f-row ds-all" id="row-all"><label class="f-chk"><input type="checkbox" id="chk-all"/> <span><strong>{e(OPZ[l]["all_l"])}</strong></span></label><small class="f-help">{e(OPZ[l]["all_h"])}</small></div>' if v65_on() else "")
     + usage_block(l, t)
     + f'<fieldset class="f-row" id="row-decl"><legend class="f-label">{e(m["termslabel"])}</legend>'
       + chk("age_declaration", m["age_declaration"]) + f'<small class="f-help">{e(m["minor_help"])}</small>'
       + terms_chk(l, m, chk) + chk("privacy_ack", m["privacy_ack"]) + chk("territory_ok", t["terr_decl"])
       + f'<p class="ds-terr-box">{e(t["ip_note"])}</p><p><a href="{url(l,"cond")}">{e(t["l_terms"])}</a> <a href="{url(l,"priv")}">{e(t["l_priv"])}</a></p><p class="f-err" id="err-decl" role="alert" hidden></p></fieldset>'
     + limits_block(l)[1]
     + specific_block(l)
     + f'<details class="f-row f-opt" id="row-optional"><summary class="f-label">{e(OPZ[l]["opt_h"])}</summary><p>{e(OPZ[l]["opt_p"])}</p>'
       + chk("fundraising", m["fundraising"]) + chk("product", m["product"]) + chk("improve", m["improve"]) + chk("collabconsent", m["collabconsent"])
       + f'<small class="f-help">{e(m["revoke"])} {e(m["nopenalty"])}</small></details>'
     + f'<div class="f-trap" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"/></div>'
     + f'<button class="button button-coral" type="submit">{e(m["submit"])}</button></form><div id="modulo-out" class="v-out" role="status" aria-live="polite" hidden></div>')
    return (head(l, m["title"], m["intro"], "mod") + header(l, "mod") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(m["title"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container f-wrap">{body}</div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-modulo.js"></script>'))


REC = json.load(open(os.path.join(ROOT, "tools", "testi_recesso.json"), encoding="utf-8"))
def rec_info(l):
    """Blocco «Prima di accettare» (dalla v6.5): informazioni precontrattuali e recesso."""
    if not v65_on(): return ""
    r = REC[l]
    if not r: raise SystemExit("Condizioni v6.5: mancano i testi del recesso in " + l + " (tools/testi_recesso.json)")
    return (f'<div class="ds-terr-box" id="pre-info"><p>{r["info"]}</p><p><a href="{url(l,"ds")}">{e(r["info_more"])}</a> · '
            f'<a href="{url(l,"rec")}">{e(r["link"])}</a></p></div>')
def page_recesso(l):
    r = REC[l]
    if not r: raise SystemExit("Condizioni v6.5: mancano i testi del recesso in " + l + " (tools/testi_recesso.json)")
    def row(id, label, inner, help_=""): return f'<div class="f-row"><label class="f-label" for="{id}">{e(label)}</label>{inner}' + (f'<small class="f-help">{e(help_)}</small>' if help_ else "") + f'<p class="f-err" id="err-{id}" role="alert" hidden></p></div>'
    def inp(id, name, typ="text", extra=""): return f'<input class="f-in" id="{id}" name="{name}" type="{typ}" {extra}/>'
    formtxt = "".join(f"<p>{e(x)}</p>" for x in r["form"])
    body = (f'<p>{e(r["lead"])}</p>'
      f'<form id="recesso" novalidate data-testi="{_esc(json.dumps(r, ensure_ascii=False), quote=True)}">'
      + row("r-name", r["f_name"], inp("r-name", "name", extra='maxlength="120" autocomplete="name"'))
      + row("r-email", r["f_email"], inp("r-email", "email", "email", 'maxlength="200" autocomplete="email"'), r.get("f_email_help", ""))
      + row("r-ref", r["f_ref"], inp("r-ref", "ref", extra='maxlength="120"'))
      + row("r-date", r["f_date"], inp("r-date", "date", "date"))
      + row("r-note", r["f_note"], '<textarea class="f-in" id="r-note" name="note" rows="3" maxlength="1000"></textarea>')
      + '<div class="f-trap" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"/></div>'
      + f'<button class="button button-coral" type="submit">{e(r["submit"])}</button></form>'
      + '<div id="recesso-out" class="v-out" role="status" aria-live="polite" hidden></div>'
      + f'<p class="external-note ds-left">{e(r["note"])}</p><h2>{e(r["form_h"])}</h2><p>{e(r["form_intro"])}</p><div class="ds-terr-box">{formtxt}</div>')
    return (head(l, r["title"], r["lead"], "rec") + header(l, "rec") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(r["title"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container f-wrap">{body}</div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-recesso.js"></script>'))


SCA = json.load(open(os.path.join(ROOT, "tools", "testi_scarica.json"), encoding="utf-8"))

FFL = json.load(open(os.path.join(ROOT, "tools", "testi_ffmpeg_lgpl.json"), encoding="utf-8"))

def source_line(l):
    """Condizioni v6.4, art. 9: accanto al download, collegamento al sorgente corrispondente di FFmpeg (build LGPL dell'Associazione). Compare solo dalla v6.4."""
    if tuple(int(x) for x in COND_VERSION[1:].split(".")) < (6, 4): return ""
    x = FFL["testi"][l]
    return f'<p class="ds-ffmpeg-src">{e(x["pre"])}<a class="text-link" href="{FFL["url"]}" rel="noopener">{e(x["link"])}</a>.</p>'

AVS = json.load(open(os.path.join(ROOT, "tools", "testi_avvisi_scarica.json"), encoding="utf-8"))

def only_site(txt):
    """L'ultima frase («Scarica DonorScribe solo da questo sito») in rosso e grassetto."""
    head, _, last = txt.rstrip().rpartition(". ")
    return e(head + ". ") + '<strong class="ds-only">' + e(last) + '</strong>' if head else e(txt)

def page_scarica(l):
    t = T[l]
    return (head(l, t["dl_btn"], t["dl_btn"], "dl") + header(l, "dl") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(t["dl_btn"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container">{anno(l,"page_scarica")}<div id="dl-box" data-lang="{l}">'
     f'<div id="dl-notices"><div class="ds-terr-box ds-notice ds-notice-av"><p><strong>{e(AVS[l]["av_h"])}</strong><br/>{only_site(AVS[l]["av_p"])}</p></div><div class="ds-terr-box ds-notice ds-notice-vpn"><p><strong>{e(AVS[l]["vpn_h"])}</strong><br/>{e(AVS[l]["vpn_p"])}</p></div><div class="ds-terr-box ds-notice ds-notice-upd"><p><strong>{e(AVS[l]["up_h"])}</strong><br/>{e(AVS[l]["up_p"])}</p></div></div>'
     f'<div id="dl-need" class="ds-terr-box" hidden><h2>{e(SCA[l]["t1h"])}</h2><p>{e(SCA[l]["t1p"])}</p><p><a class="button button-coral" href="{url(l,"mod")}">{e(SCA[l]["t1b"])}</a></p>'
     f'<form id="dl-keyform" novalidate><p><label for="dl-key">{e(SCA[l]["key_label"])}</label><br/><input class="f-in" id="dl-key" name="key" type="text" placeholder="OMNI-XXXX-XXXX-XXXX-XXXX" autocomplete="off" maxlength="40"/></p>'
     f'<p><button class="button button-secondary-dark" type="submit" id="dl-keybtn">{e(t["dl_btn"])}</button></p><p id="dl-keyerr" class="f-err" role="alert" hidden>{e(SCA[l]["key_err"])}</p></form></div>'
     f'<p id="dl-ready" hidden><button type="button" class="button button-coral" id="dl-btn">{e(t["dl_btn"])}</button><br/>{e(t["dl_micro"])}</p>'
     +
     f'<div id="dl-err" class="v-out v-bad" role="alert" hidden><h2>{e(SCA[l]["t2h"])}</h2><p>{e(SCA[l]["t2p"])}</p><p><a class="button button-coral" href="{url(l,"mod")}">{e(SCA[l]["t2b"])}</a></p></div></div></div></section>'
     + payments(l) + f'<section class="volunteer-section"><div class="container">{nota_versione(l)}{avviso(l)}{cpc_link(l)}</div></section>'
     + f'<section class="volunteer-section"><div class="container">{source_line(l)}</div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-cambiopc-link.js" defer></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script><script src="/donorscribe-badge.js" defer></script><script src="/donorscribe-scarica.js" defer></script>'))

ATT = json.load(open(os.path.join(ROOT, "tools", "testi_attiva.json"), encoding="utf-8"))


def page_attiva(l):
    """Pagina del pulsante «Attiva DonorScribe» dell'email: la chiave arriva nel frammento (#k=...), che non va a nessun server.
    Il programma si apre con donorscribe://attiva?k=CHIAVE; la chiave resta comunque visibile e copiabile."""
    a = ATT[l]
    return (head(l, a["title"], a["desc"], "act") + header(l, "act") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(a["h1"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container">{anno(l,"page_attiva")}<div id="att-box" data-lang="{l}">'
     f'<div id="att-ok" hidden><p>{e(a["lead"])}</p><p><strong>{e(a["key_label"])}</strong></p>'
     f'<p><code id="att-key" class="ds-key"></code></p>'
     f'<p><button type="button" class="button button-coral" id="att-copy" data-done="{_esc(a["copied"])}">{e(a["copy"])}</button></p>'
     f'<p>{e(a["fallback"])}</p><p>{e(a["nodl"])}</p><p><button type="button" class="button button-coral" id="att-dl">{e(a["download"])}</button></p><p id="att-dlerr" class="f-err" role="alert" hidden>{e(SCA[l]["key_err"])}</p></div>'
     f'<div id="att-no" class="ds-terr-box" hidden><h2>{e(a["nokey_h"])}</h2><p>{e(a["nokey_p"])}</p><p><a class="button button-coral" href="{url(l,"mod")}">{e(a["request"])}</a></p><p>{e(a["nodl"])} <a class="text-link" href="{url(l,"dl")}">{e(a["download"])}</a></p></div>'
     f'<noscript><p>{e(a["noscript"])}</p></noscript></div></div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-attiva.js" defer></script>'))

BADGE = json.load(open(os.path.join(ROOT, "tools", "testi_badge.json"), encoding="utf-8"))
def page_badge(l):
    """Pagina del badge «Sostengo»: lo si prepara nel browser, senza dati inviati. Serve per il link nell'email di ringraziamento."""
    b = BADGE[l]
    return (head(l, b["title"] + " | Il Futuro è di Tutti APS-ETS", b["intro"], "badge") + header(l, "badge") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">Il Futuro è di Tutti APS-ETS</p><h1>{e(b["title"])}</h1><p class="page-lead">{e(b["intro"])}</p></div></div></section>'
     f'<section class="volunteer-section"><div class="container"><div id="ds-pay" data-lang="{l}" data-badge-page hidden></div><div id="ds-badge-host"></div></div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/donorscribe-badge.js" defer></script>'))

def page_natale(l):
    t = T[l]; N = NAT[l]
    build = "".join(f"<li>{e(N['nat_b'+str(i)])}</li>" for i in (1, 2, 3))
    hero = (f'<section class="page-hero support-page-hero{" sx-has-fig" if sx_on("nat") else ""}" id="contenuto"><div class="container support-hero-grid"><div><h1>{e(N["nat_h1"])}</h1>'
            f'<p class="page-lead">{e(N["nat_l1"])}</p><p class="page-lead">{e(N["nat_l2"])}</p>'
            f'<p class="ds-cta"><a class="button button-coral" href="#carta">{e(N["nat_cta"])}</a></p>{yearend(l)}<p class="external-note">{e(N["nat_note"])}</p></div>{sx_fig("nat", l)}</div></section>')
    built = (f'<section class="volunteer-section" id="costruiamo"><div class="container volunteer-grid"><div><h2>{e(N["nat_build_h"])}</h2></div><div><ul class="ds-list">{build}</ul></div></div></section>')
    gift = (f'<section class="bank-section" id="regalo"><div class="container volunteer-grid"><div><h2>{e(N["nat_gift_h"])}</h2></div><div><p>{e(N["nat_gift_p"])}</p>'
            f'<p><a class="button button-secondary-dark" href="{url(l,"ds")}">{e(N["nat_gift_btn"])}</a></p></div></div></section>')
    trust = (f'<section class="volunteer-section" id="trasparenza"><div class="container"><p class="ds-free"><strong>{e(N["nat_trust"])}</strong></p>'
             f'<p class="external-note ds-left">{e(N["nat_reg"])}</p></div></section>')
    return (head(l, N["nat_title"], N["nat_desc"], "nat") + header(l, "nat") + hero + built + q1_section(l)
            + payments(l, tax=True, emo=True, generic=True) + gift + trust
            + footer(l, mail="info@ilfuturoeditutti.it").replace('<script src="/donorscribe.js" defer></script>', PAY_SCRIPTS).replace("</body>", YEAREND_JS + "</body>"))

SWT = json.load(open(os.path.join(ROOT, "tools", "testi_software_sites.json"), encoding="utf-8"))


def page_software(l):
    x, r = SWT[l], REV[l]
    return (head(l, x["title"], x["desc"], "sw") + header(l, "sw")
        + f'<section class="page-hero support-page-hero{" sx-has-fig" if sx_on("sw") else ""}" id="contenuto"><div class="container support-hero-grid"><div><h1>{e(x["h1"])}</h1><p class="page-lead">{e(x["lead"])}</p></div>{sx_fig("sw", l)}</div></section>\n'
          f'<section class="section pale-section sx-sw-card"><div class="container"><article class="support-trust-card sw-card"><h2>DonorScribe</h2><p>{e(r["tool"])}</p><p class="donor-emphasis">{e(r["gift"])}</p>'
          f'<div class="ds-cta"><a class="button button-coral" href="{url(l,"dona")}">{e(T[l]["cta_don"])}</a><a class="plain-cta" href="{url(l,"ds")}">{e(x["b1"])}</a></div></article></div></section>\n'
        + footer(l))


def with_editable_content(page, route):
    fragment = "/contenuti/" + EMBEDS[route] + ".html"
    return page.replace('<main class=', f'<main data-editable-content="{fragment}" class=', 1).replace(
        '</body>', '<script src="/contenuti.js" defer></script></body>')


def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)


TAX_SOURCE = (
    "https://def.giustiziatributaria.gov.it/DocTribFrontend/executePrintArticolo.do?"
    "articolo=Articolo+83&codiceOrdinamento=0000000000000830000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
    "&id=%7B11E8A11F-F215-4B21-9EAA-60707A2C6864%7D"
)
FIVE_PER_MILLE = {
    "it": ("5 per mille", "Stiamo predisponendo gli adempimenti per permetterti di destinare il 5 per mille all’associazione per il 2027. Aggiorneremo questa pagina quando la procedura sarà attiva."),
    "en": ("Italy’s 5 per mille scheme", "We are preparing the paperwork to take part in Italy’s 5 per mille tax allocation scheme. We will update this page when it becomes available."),
    "fr": ("Le 5 pour mille en Italie", "Nous préparons les démarches pour participer au dispositif fiscal italien du 5 pour mille. Nous actualiserons cette page dès qu’il sera disponible."),
    "de": ("5 Promille in Italien", "Wir bereiten die Formalitäten für die Teilnahme am italienischen Steuerprogramm „5 Promille“ vor. Sobald das Verfahren verfügbar ist, aktualisieren wir diese Seite."),
    "es": ("El 5 por mil en Italia", "Estamos preparando los trámites para participar en el programa fiscal italiano del 5 por mil. Actualizaremos esta página cuando el procedimiento esté disponible."),
}
INFO = "mailto:info@ilfuturoeditutti.it"
PHONE = "tel:+393457782713"


def institutional(l, page, title, lead, content, hero_extra=""):
    return (head(l, f"{title} | {HOLDER}", lead, page) + header(l, page)
            + (f'<section class="page-hero support-page-hero sx-has-fig" id="contenuto"><div class="container support-hero-grid"><div class="page-copy">'
               f'<h1>{e(title)}</h1><p class="page-lead">{e(lead)}</p>{hero_extra}</div>{sx_fig(page, l)}</div></section>\n' if sx_on(page) else
               f'<section class="page-hero support-page-hero" id="contenuto"><div class="container"><div class="page-copy">'
               f'<h1>{e(title)}</h1><p class="page-lead">{e(lead)}</p>{hero_extra}</div></div></section>\n')
            + content + footer(l, software=False))


def text_section(title, paragraphs, section_id="", links=""):
    anchor = f' id="{section_id}"' if section_id else ""
    body = "".join(f"<p>{e(line)}</p>" for line in paragraphs)
    h2 = f'<h2>{e(title)}</h2>' if title else ""
    cls = "" if title else " no-h2"
    return (f'<section class="section text-section"{anchor}><div class="container volunteer-grid{cls}">'
            f'{h2}<div>{body}{links}</div></div></section>\n')


def link(href, label, emphasis=False, text=False):
    style = "plain-cta" if text else "button button-coral" if emphasis else "button button-secondary-dark"
    return f'<a class="{style}" href="{_esc(href)}">{e(label)}</a>'


def actions(*links):
    return '<div class="ds-cta">' + "".join(links) + '</div>'


def contacts(l, label=None, mailbox=INFO):
    _, _, email, phone, *_ = SITE[l]["ui"]
    return actions(link(mailbox, label or email, True), link(PHONE, f"{phone} · 345 778 2713", text=True))


def home_page(l):
    s = SITE[l]
    area, title, lead, alt, who_h, who_p, who_link = s["home"]
    _, _, _, _, ask, _, _ = s["ui"]
    n = s["nav"]
    lead = RS(l, "home_lead", lead)
    who_p = RS(l, "home_who", who_p)
    about = text_section(who_h, [who_p], "chi-siamo", actions(link(url(l, "about"), who_link, text=True)))
    a_title, a_text, *_ = s["accanto"]
    a_text = RS(l, "home_accanto", a_text)
    accanto = text_section(a_title, [a_text], "accanto", actions(link(url(l, "accanto"), n[2], text=True)))
    support = text_section(RS(l, "home_support_h", s["support"][0]), [s["support"][1]], "sostienici",
                           actions(link(url(l, "dona"), n[5], True), link(url(l, "support"), n[4], text=True)))
    return (head(l, f"{HOLDER} | {title}", lead, "home") + header(l, "home", home=True)
            + (f'<section class="hero sx-hero-home" id="inizio" data-sx="home"><picture><source media="(max-width:899px)" srcset="/immagini/sito/home-m-600.webp 600w, /immagini/sito/home-m-960.webp 960w" sizes="100vw"/>'
               f'<img class="hero-image sx-bg" src="/immagini/sito/home-1500.webp" fetchpriority="high" width="1500" height="1000" alt="{e(SX_ALT.get("home", {}).get(l, alt))}"/></picture>'
               f'<div class="container hero-inner" id="contenuto"><div class="hero-copy">'
               if sx_on("home") else
               f'<section class="hero" id="inizio"><img class="hero-image" src="/hero-community.jpg" fetchpriority="high" width="1674" height="940" alt="{e(alt)}"/>'
               f'<div class="hero-shade"></div><div class="container hero-inner" id="contenuto"><div class="hero-copy">')
            + (f'<p class="eyebrow">{e(area)}</p>' if area else '') + f'<h1>{e(title)}</h1><p class="hero-lead">{e(lead)}</p>'
            + actions(link(url(l, "dona"), n[5], True), link(url(l, "prog"), COLL[l]["menu_label"]), link(url(l, "sw"), n[6]), link(url(l, "work") + "#orientamento", ask, text=True))
            + yearend(l) + '</div></div></section>\n'
            + impact(l, "home") + home_projects(l) + accanto + about + support + text_section(RS(l, "home_contact_h", s["ui"][2]), [RS(l, "home_contact_p")] if RS(l, "home_contact_p") else [], "contatti", contacts(l, "info@ilfuturoeditutti.it"))
            + footer(l, software=False).replace("</body>", YEAREND_JS + "</body>"))


def work_page(l):
    heading, lead, how, details = SITE[l]["work"]
    heading = RS(l, "work_h1", heading); lead = RS(l, "work_lead", lead)
    how = RS(l, "work_how_h", how); details = RS(l, "work_how_p", details)
    paras = [details] + ([RS(l, "work_who")] if RS(l, "work_who") else [])
    steps = ""
    if RS(l, "work_s1_h"):
        steps = '<ol class="ds-list ifedt-steps">' + "".join(f'<li><strong>{e(RS(l, f"work_s{i}_h"))}</strong> {e(RS(l, f"work_s{i}_p"))}</li>' for i in (1, 2, 3)) + '</ol>'
    body = text_section(how, paras, "orientamento", steps + contacts(l))
    body += impact(l, "work") + first(l, "work")
    if RS(l, "work_close"):
        body += text_section(SITE[l]["ui"][6], [RS(l, "work_close")], "continuita", actions(link(url(l, "dona"), SITE[l]["nav"][5], True)))
    return institutional(l, "work", heading, lead, body,
                         actions(link("#orientamento", SITE[l]["ui"][4], True), link(url(l, "dona"), SITE[l]["nav"][5], text=True)))


ORI = json.load(open(os.path.join(ROOT, "tools", "testi_accanto_orientamento.json"), encoding="utf-8"))   # strumento sperimentale, solo in italiano


def accanto_page(l):
    heading, lead, listen, listen_p, guide, guide_p, connect, connect_p, contact = SITE[l]["accanto"]
    lead = RS(l, "acc_lead", lead); listen_p = RS(l, "acc_listen", listen_p); guide_p = RS(l, "acc_guide", guide_p); connect_p = RS(l, "acc_connect", connect_p)
    _ic = ["users", "route", "heart-handshake"]
    cards = "".join(f'<article class="feature-card">{icon(_ic[k], "") if sx_on("accanto") else ""}<h2>{e(title)}</h2><p>{e(body)}</p></article>'
                    for k, (title, body) in enumerate([(listen, listen_p), (guide, guide_p), (connect, connect_p)]))
    body = f'<section class="section pale-section"><div class="container feature-grid">{cards}</div></section>\n'
    if RS(l, "acc_intro"):
        body = text_section("", [RS(l, "acc_intro")], "presentazione") + body
        body += text_section(RS(l, "acc_for_h"), [RS(l, "acc_for_p")], "destinatari")
    body += text_section(ORI[l]["h"], [ORI[l]["p"]], "orientamento", actions(link("/accanto/orientamento/", ORI[l]["cta"], True)))
    body += text_section(RS(l, "acc_contact_h", contact), [RS(l, "acc_contact_p")] if RS(l, "acc_contact_p") else [], "contatti", contacts(l, mailbox=INFO + "?subject=ACCANTO"))
    if RS(l, "acc_support_p"):
        body += text_section(RS(l, "acc_cta2"), [RS(l, "acc_support_p")], "sostegno", actions(link(url(l, "dona"), RS(l, "acc_cta2"), False, True)))
    return institutional(l, "accanto", heading, lead, body,
                         actions(link("#contatti", contact, True), link(url(l, "dona"), RS(l, "acc_cta2", SITE[l]["nav"][5]), text=True)))


def about_page(l):
    heading, lead, mission, method, identity = SITE[l]["about"]
    lead = RS(l, "about_lead", lead); method = RS(l, "about_how_p", method)
    why = text_section(RS(l, "about_why_h"), [RS(l, "about_why_p")], "perche") if RS(l, "about_why_h") else ""
    close = text_section(SITE[l]["ui"][6], [RS(l, "about_close")], "chiusura", actions(link(url(l, "work"), SITE[l]["nav"][1], True), link(url(l, "dona"), SITE[l]["nav"][5], text=True))) if RS(l, "about_close") else ""
    body = (why + text_section(mission, [method], "missione") + first(l, "about") + close
            + text_section(SITE[l]["nav"][3], [identity], "associazione", contacts(l)))
    return institutional(l, "about", heading, lead, body,
                         actions(link(url(l, "work"), SITE[l]["nav"][1], True), link(url(l, "dona"), SITE[l]["nav"][5], text=True)))


def support_page(l):
    (heading, lead, donate, donate_p, member, member_p, apply, fee, volunteer, volunteer_p,
     volunteer_cta, suggest, tax) = SITE[l]["support"]
    lead = RS(l, "sup_lead", lead)
    modes = ""
    if RS(l, "sup_modes_h"):
        tgt = {1: "#donazione", 2: "#socio", 3: "#volontariato", 4: "#volontariato"}
        ic = {1: ("heart-handshake", "green"), 2: ("users", "blue"), 3: ("sun", "gold"), 4: ("route", "purple")}
        cards_ = "".join(f'<a class="ifedt-card ifedt-mode" data-tone="{ic[i][1]}" href="{tgt[i]}"><div class="ifedt-row">{icon(ic[i][0], ic[i][1])}<h3>{e(RS(l, f"sup_m{i}_h"))}</h3></div><p class="ifedt-copy">{e(RS(l, f"sup_m{i}_p"))}</p></a>' for i in (1, 2, 3, 4))
        modes = f'<section class="volunteer-section ifedt-impact" id="modi"><div class="container"><h2>{e(RS(l, "sup_modes_h"))}</h2><div class="ifedt-grid ifedt-grid-4">{cards_}</div></div></section>\n'
    body = modes
    body += choose_block(l, url(l, "dona"))
    body += text_section(RS(l, "sup_donate_h", donate), [RS(l, "sup_donate_p", donate_p)] + ([RS(l, "sup_costr")] if RS(l, "sup_costr") else []), "donazione", actions(link(url(l, "dona"), donate, True)))
    body += '<div id="come-usiamo-i-contributi">' + impact(l, "support") + '</div>'
    body += text_section(tax, [], "benefici-fiscali", actions(link(url(l, "tax"), REV[l]["tax"], text=True)))
    body += text_section(member, [member_p], "socio", actions(
        link(INFO + "?subject=Richiesta%20adesione", apply, True),
        link("https://pay.sumup.com/b2c/QKWM8775", fee, text=True)))
    body += text_section(RS(l, "sup_vol_h", volunteer), [volunteer_p] + ([RS(l, "sup_collab")] if RS(l, "sup_collab") else []), "volontariato", actions(
        link(INFO + "?subject=Proposta%20di%20collaborazione", volunteer_cta, True),
        link(INFO + "?subject=Segnalazione%20contatto", suggest, text=True)))
    five_title, five_notice = FIVE_PER_MILLE[l]
    body += text_section(five_title, [five_notice], "cinque-per-mille")
    return institutional(l, "support", heading, lead, body, actions(link(url(l, "dona"), donate, True), link("#socio", member, text=True)))


def tax_page(l):
    heading, rules, receipt, international, request, article = SITE[l]["tax"]
    return institutional(l, "tax", heading, international, text_section(
        "", [rules, receipt], "ricevuta",
        actions(link(INFO + "?subject=Attestazione%20donazione", request, True), link(TAX_SOURCE, article, text=True))))


def missing_page(l):
    title, lead = SITE[l]["not_found"]
    return institutional(l, "missing", title, lead, "", actions(link(url(l, "home"), SITE[l]["nav"][0], True)))


def _inl(x):
    parts = re.split(r"(\*\*[^*]+\*\*)", x)
    return "".join(f"<strong>{e(q[2:-2])}</strong>" if q.startswith("**") and q.endswith("**") and len(q) > 4 else e(q) for q in parts if q)

def md_html(src, anchors=False):
    """Markdown semplice (titoli, elenchi, tabelle, grassetto, righe) -> HTML già pronto nella pagina: non serve JavaScript."""
    L = src.replace("\r", "").split("\n"); i = 0; out = []; first = True
    while i < len(L):
        ln = L[i]
        if not ln.strip(): i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            if not (first and len(m.group(1)) == 1):
                n = min(max(len(m.group(1)) + 1, 2), 4)
                am = re.match(r"^(?:[^\W\d_]+\.?\s+)?(\d+(?:-bis)?(?:\.\d+(?:-bis)?)?)(?![\d])", m.group(2)) if anchors else None   # ancora stabile per articolo: art-7-5, art-12, art-6-bis (stessa in ogni lingua)
                aid = f' id="art-{am.group(1).replace(".", "-")}"' if am else ""
                out.append(f"<h{n}{aid}>{_inl(m.group(2))}</h{n}>")
            first = False; i += 1; continue
        first = False
        if re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < len(L) and re.match(r"^\s*[-*]\s+", L[i]): items.append("<li>" + _inl(re.sub(r"^\s*[-*]\s+", "", L[i])) + "</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        if re.match(r"^\s*\|", ln):
            rows = []
            while i < len(L) and re.match(r"^\s*\|", L[i]): rows.append(L[i]); i += 1
            tr = []
            for ri, r in enumerate(rows):
                if re.match(r"^\s*\|[\s:|-]+\|?\s*$", r): continue
                cells = re.sub(r"^\||\|$", "", r.strip()).split("|"); tag = "th" if ri == 0 else "td"
                tr.append("<tr>" + "".join(f"<{tag}>{_inl(c.strip())}</{tag}>" for c in cells) + "</tr>")
            out.append('<table class="ds-doc-table">' + "".join(tr) + "</table>"); continue
        para = []
        while i < len(L) and L[i].strip() and not re.match(r"^(#{1,4}\s|\s*[-*]\s+|\s*\|)", L[i]): para.append(_inl(L[i])); i += 1
        out.append("<p>" + "<br/>".join(para) + "</p>")
    return "".join(out)

def page_doc(l, key):
    f = f"/legale/{DOCS[key]}-{l}.txt"; title = doc_title(key, l)
    body = md_html(open(os.path.join(ROOT, "legale", f"{DOCS[key]}-{l}.txt"), encoding="utf-8").read(), anchors=key in ("cond", "aup"))
    body = body.replace('<h3>2bis.', '<h3 id="rapporti-tecnici">2bis.', 1) if key == "priv" else body   # ancora usata dal link del programma
    return (head(l, title, title, key) + header(l, key) +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(title)}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container"><article id="doc-text" class="ds-doc">{body}</article>'
     f'<p><a class="text-link" href="{f}">.txt</a></p></div></section>'
     + footer(l))




PAGES = {
    "home": home_page, "work": work_page, "accanto": accanto_page, "about": about_page, "support": support_page,
    "tax": tax_page, "missing": missing_page, "sw": page_software, "ds": page_ds, "dona": page_dona,
    "ver": page_verifica, "mod": page_modulo, "dl": page_scarica, "act": page_attiva, "nat": page_natale, "badge": page_badge,
}
if v65_on(): PAGES["rec"] = page_recesso
EMBEDS = {"home": "home", "work": "cosa-facciamo", "accanto": "accanto", "about": "chi-siamo", "support": "sostienici"}


V65P = json.load(open(os.path.join(ROOT, "tools", "testi_v65_pubblici.json"), encoding="utf-8"))
def apply_v65_public():
    """I testi pubblici senza uso professionale (approvati da Rosa il 17/12) sono già in tools/testi_tutto_sul_pc.json
    (introduzione, «A chi si rivolge», dichiarazione del paese) e valgono in ogni versione delle Condizioni: qui non c'è più nulla da sostituire.
    Resta il controllo che i testi v6.5 del modulo esistano in tutte le lingue."""
    if not v65_on(): return
    for l, p in V65P.items():
        if not p: raise SystemExit("Condizioni v6.5: mancano i testi pubblici in " + l + " (tools/testi_v65_pubblici.json)")

def generate():
    apply_v65_public()
    for l in LANGS:
        for route, render in PAGES.items():
            page = render(l)
            write(url(l, route), with_editable_content(page, route) if l == "it" and route in EMBEDS else page)
        for key in DOCS:
            write(url(l, key), page_doc(l, key))
    for route, filename in EMBEDS.items():
        page = PAGES[route]("it")
        with open(os.path.join(ROOT, "contenuti", f"{filename}.html"), "w", encoding="utf-8") as file:
            file.write("<!-- Contenuto italiano modificabile. Per rigenerarlo, aggiorna tools/testi_sito.py. -->\n"
                       + page[page.index("<main"):page.index("</main>") + len("</main>")] + "\n")
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as file:
        file.write(missing_page("it"))
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as file:
        file.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for l in LANGS:
            for route in (*PAGES, *DOCS):
                if route not in ("missing", "act"):
                    file.write(f"  <url><loc>{ORIGIN}{url(l, route)}</loc></url>\n")
        for l in LANGS:
            for sub in ("", "fonti-scientifiche/"):
                file.write(f"  <url><loc>{ORIGIN}{url(l, 'prog')}{sub}</loc></url>\n")
        for l in LANGS:  # pagina del cambio PC (scritta a mano, non nel generatore)
            file.write(f"  <url><loc>{ORIGIN}{url(l, 'cpc')}</loc></url>\n")
        file.write("</urlset>\n")
    print("ok", len(LANGS) * len(PAGES), "pagine generate in 5 lingue")


if __name__ == "__main__":
    generate()
