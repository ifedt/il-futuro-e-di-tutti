# -*- coding: utf-8 -*-
"""Genera le pagine statiche del sito in cinque lingue."""
import os, sys, html, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from testi_donorscribe import *
from testi_sito import SITE
from testi_revisione_donorscribe import REV

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = "/donorscribe-base.css"  # copia del foglio di stile del sito, indipendente dal nome (con hash) che cambia a ogni esportazione di ChatGPT Sites
_esc = html.escape
def e(x, quote=True):
    x = _esc(x, quote)
    return f'<span class="todo">{x}</span>' if x.startswith('[TESTO DA INSERIRE') else x

ROUTES = {
    "home": "", "work": "cosa-facciamo", "accanto": "accanto", "about": "chi-siamo",
    "support": "sostienici", "tax": "sostienici/benefici-fiscali",
    "ds": "software/donorscribe", "dona": "dona", "ver": "software/donorscribe/verifica",
    "mod": "software/donorscribe/richiedi", "cond": "legale/condizioni",
    "dl": "software/donorscribe/scarica", "sw": "software", "priv": "legale/privacy",
    "aup": "legale/aup", "don": "legale/donatori", "missing": "404",
}
ORIGIN = "https://ilfuturoeditutti.it"


def prefix(l):
    return "" if l == "it" else "/" + l


def url(l, page):
    path = ROUTES[page]
    return prefix(l) + "/" + (path + "/" if path else "")


def ml(x):
    return ''.join(f'<p>{e(r)}</p>' for r in x.split('\n'))



DOCS = {"cond": "condizioni-v6.2", "priv": "informativa-privacy-v3.1", "aup": "aup-v1.0", "don": "informativa-donatori-v1"}

def doc_title(key, l):
    first = open(os.path.join(ROOT, "legale", f"{DOCS[key]}-{l}.txt"), encoding="utf-8").readline().lstrip("# ").strip()
    return first

def doc_label(key, l):
    # etichetta breve = parte centrale del titolo del documento (nessun testo scritto da noi)
    return doc_title(key, l).split(" — ")[1].strip()

def head(l, title, desc, page):
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{ORIGIN}{url(x,page)}"/>' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{url("it",page)}"/>'
    robots = '<meta name="robots" content="noindex"/>' if page == "missing" else ""
    return (f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"/><link rel="stylesheet" href="{CSS}"/><link rel="stylesheet" href="/donorscribe.css"/>'
            f'<link rel="stylesheet" href="/sito.css"/><link rel="canonical" href="{ORIGIN}{url(l,page)}"/>{alts}{robots}'
            f'<meta property="og:title" content="{e(title)}"/><meta property="og:description" content="{e(desc)}"/><meta property="og:locale" content="{LOCALE[l]}"/>'
            f'<meta property="og:image" content="{ORIGIN}/hero-community.jpg"/><meta property="og:type" content="website"/>'
            '</head><body>\n')


def header(l, page, home=False):
    t = T[l]
    n = SITE[l]["nav"]
    label, menu, *_ = SITE[l]["ui"]
    sw = "".join(f'<a href="{url(x,page)}" hreflang="{x}" lang="{x}"' + (' aria-current="true" class="on"' if x == l else '') + f'>{NAMES[x]}</a>' for x in LANGS)
    links = (
        ("work", n[1]), ("accanto", n[2]), ("about", n[3]),
        ("support", n[4]), ("sw", n[6]), ("dona", n[5]),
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


def footer(l, software=True):
    t = T[l]
    sub, seat, cf, contact = SITE[l]["footer"]
    legal = (f'<a href="{url(l,"cond")}">{e(t["l_terms"])}</a> <a href="{url(l,"priv")}">{e(t["l_priv"])}</a>'
             f' <a href="{url(l,"aup")}">{e(doc_label("aup", l))}</a>'
             f' <a href="{url(l,"don")}">{e(doc_label("don", l))}</a>'
             f' <a href="{url(l,"work")}">{e(t["l_proj"])}</a>'
             ' <span class="ds-credit"><a href="https://db-ip.com" target="_blank" rel="noreferrer">IP Geolocation by DB-IP</a></span>') if software else (
             f'<a href="{url(l,"don")}">{e(doc_label("don", l))}</a> <a href="{url(l,"work")}">{e(t["l_proj"])}</a>'
             ' <a href="https://www.facebook.com/1216656081533587" target="_blank" rel="noreferrer">Facebook</a>')
    mail = MAIL if software else "info@ilfuturoeditutti.it"
    return (f'<footer class="site-footer"><div class="container footer-top"><div class="footer-brand"><a class="footer-home" href="{url(l,"home")}">{HOLDER}</a><p>{e(sub)}</p></div>'
            f'<div><p>{e(t["f_assoc"])}<br/>{e(seat)} · Pinarolo Po (PV)<br/>{e(cf)} {CF}</p></div>'
            f'<div><p><a href="mailto:{mail}">{mail}</a></p></div></div>'
            f'<div class="container ds-legal">{legal}</div>'
            f'<div class="container footer-bottom"><p>© 2026 {HOLDER}</p><p>{e(contact)}</p></div></footer>'
            '</main><script src="/donorscribe.js" defer></script></body></html>\n')


def payments(l, tax=False):
    t, r = T[l], REV[l]
    cards = []
    for amount, _, description in t["cards"]:
        label = t["pay_btn"].replace("{importo}", amount + " €")
        cards.append(
            f'<article class="donation-card"><p class="donation-amount">{amount} €</p><p>{e(description)}</p>'
            f'<button type="button" class="button button-secondary-dark" data-pay="{amount}">{e(label)}</button></article>'
        )
    cards.append(
        f'<article class="donation-card"><label class="donation-name" for="pay-other">{e(t["other"])}</label>'
        f'<div class="donation-custom"><span aria-hidden="true">€</span><input class="f-in ds-other" id="pay-other" type="number"'
        f' inputmode="numeric" min="5" max="10000" step="1" placeholder="5" aria-describedby="pay-other-err" data-err="{e(t["other_err"])}"/></div>'
        f'<p>{e(t["other_t"])}</p><p class="f-err" id="pay-other-err" role="alert" hidden></p>'
        f'<button type="button" class="button button-secondary-dark" data-pay-other data-on="{e(t["pay_btn"])}">{e(t["pay_btn"].replace("{importo}", "… €"))}</button></article>'
    )
    fiscal = f'<p class="payment-note">{e(t["tax_note"])} <a href="{url(l,"tax")}">{e(r["tax"])}</a></p>' if tax else ""
    return (
        f'<section class="donation-section" id="carta"><div class="container" id="dona"><div class="section-heading donation-heading">'
        f'<h2>{e(t["card_h"])}</h2><p>{e(t["pay_intro"])}</p></div><div class="donation-grid ds-grid">{"".join(cards)}</div>'
        f'<div id="ds-pay" data-lang="{l}" data-err="{e(t["pay_err"])}" data-title="{e(r["checkout"])}"'
        f' data-pending="{e(r["checkout_pending"])}" data-disabled="{e(r["checkout_unavailable"])}" data-edit="{e(r["checkout_edit"])}" hidden></div>'
        f'<p class="payment-note">{e(t["sumup_note"])}</p>{fiscal}</div></section>\n'
        f'<section class="bank-section" id="bonifico"><div class="container bank-grid"><div><h2>{e(t["bank_h"])}</h2><p>{e(t["bank_p"])}</p>'
        f'<p><strong>{e(t["reason"])}</strong> · {e(t["reason_v"]).replace(" - [RIFERIMENTO]", "")}</p><p>{e(t["bank_note"])}</p></div>'
        f'<div class="iban-box ds-iban"><div><small>{e(t["holder"])}</small><strong>{HOLDER}</strong></div>'
        f'<div><small>{e(t["iban"])}</small><strong id="iban-val">{IBAN_SP}</strong></div>'
        f'<div><small>{e(t["cf"])}</small><strong>{CF}</strong></div>'
        f'<button type="button" data-copy="{IBAN}" data-done="{e(t["copied"])}">{e(t["copy"])}</button></div></div></section>\n'
    )


def impact(l):
    heading, *values = SITE[l]["projects"]
    cards = "".join(f'<article class="feature-card"><h3>{e(name)}</h3><p>{e(description)}</p></article>' for name, description in values)
    return (f'<section class="section pale-section" id="impatto"><div class="container"><h2>{e(heading)}</h2>'
            f'<div class="feature-grid project-cards">{cards}</div><p class="accountability">{e(SITE[l]["accountability"])}</p></div></section>\n')


AVV = json.load(open(os.path.join(ROOT, "tools", "testi_download_avviso.json"), encoding="utf-8"))


def avviso(l):
    a = AVV[l]
    m = AVV["_meta"]
    return (f'<details class="ds-warn"><summary>{e(a["h"])}</summary><p>{e(a["p1"])}</p><p>{e(REV[l]["scan"])}</p>'
            f'<p><a class="text-link" href="{m["vt"]}" target="_blank" rel="noreferrer">{e(a["vt"])}</a></p></details>')


PAY_SCRIPTS = '<script src="/modulo-config.js"></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script>'


def page_ds(l):
    t, r = T[l], REV[l]
    steps = "".join(f"<li>{e(step)}</li>" for step in r["licence_steps"])
    features = "".join(f'<li><strong>{e(name)}</strong><p>{e(description)}</p></li>' for name, description in r["functions"])
    privacy1, privacy2, privacy_link = r["privacy"]
    return (head(l, t["ds_title"], t["ds_desc"], "ds") + header(l, "ds")
        + f'<section class="page-hero support-page-hero" id="contenuto"><div class="container"><div class="page-copy">'
          f'<h1>{e(t["ds_h1"])}</h1><p class="page-lead">{e(r["tool"])}</p><p class="donor-emphasis">{e(r["gift"])}</p>'
          f'<div class="ds-cta"><a class="button button-coral" href="{url(l,"dona")}">{e(t["cta_don"])}</a>'
          f'<a class="plain-cta" href="{url(l,"mod")}">{e(t["cta_lic"])}</a></div></div></div></section>\n'
        + f'<section class="volunteer-section" id="cose"><div class="container volunteer-grid"><div><h2>{e(t["what_h"])}</h2></div>'
          f'<div><ul class="ds-list ds-features">{features}</ul><h3>{e(t["who_h"])}</h3><p>{e(t["who_p"])}</p>'
          f'<h3>{e(t["content_h"])}</h3><p>{e(privacy1)}</p><p>{e(privacy2)}</p>'
          f'<p><a class="text-link" href="{url(l,"priv")}">{e(privacy_link)}</a></p></div></div></section>\n'
        + f'<section class="bank-section" id="licenza"><div class="container volunteer-grid"><div><h2>{e(t["lic_h"])}</h2>'
          f'<ol class="ds-list">{steps}</ol><p><a class="text-link" href="{url(l,"mod")}">{e(t["cta_lic"])}</a></p></div>'
          f'<div><p>{e(r["licence_line"])} {e(t["dl_micro"])}.</p>{ml(t["terr_notice"])}<p>{e(r["requested"][1])}</p>'
          f'<p>{e(r["licence_help"])} <a href="mailto:{MAIL}">{MAIL}</a></p></div></div></section>\n'
        + payments(l) + impact(l) + footer(l).replace('<script src="/donorscribe.js" defer></script>', PAY_SCRIPTS))


def first(l):
    heading, *items = SITE[l]["first"]
    li = "".join(f"<li>{e(item)}</li>" for item in items)
    return f'<section class="volunteer-section" id="primi-passi"><div class="container volunteer-grid"><h2>{e(heading)}</h2><ul class="ds-list">{li}</ul></div></section>\n'


def page_dona(l):
    t, r = T[l], REV[l]
    return (head(l, t["do_title"], r["donation_lead"], "dona") + header(l, "dona")
        + f'<section class="page-hero support-page-hero" id="contenuto"><div class="container"><div class="page-copy">'
          f'<h1>{e(r["donation_head"])}</h1><p class="page-lead">{e(r["donation_lead"])}</p>'
          f'<div class="ds-cta"><a class="button button-coral" href="#carta">{e(t["nav_donate"])}</a></div></div></div></section>\n'
        + payments(l, tax=True) + impact(l) + first(l)
        + f'<section class="bank-section" id="hai-richiesto"><div class="container volunteer-grid"><h2>{e(t["dn_h"])}</h2>'
          f'<div><p>{e(r["requested"][0])}</p><p>{e(r["requested"][1])}</p>'
          f'<p><a class="text-link" href="{url(l,"mod")}">{e(t["cta_lic"])}</a></p></div></div></section>\n'
        + f'<section class="volunteer-section" id="prima-di-iniziare"><div class="container volunteer-grid"><h2>{e(t["before_h"])}</h2>'
          f'<div><p>{e(r["tool"])}</p><p><a class="text-link" href="{url(l,"ds")}">{e(t["more"])}</a></p></div></div></section>\n'
        + footer(l).replace('<script src="/donorscribe.js" defer></script>', PAY_SCRIPTS))


VER = json.load(open(os.path.join(ROOT, "tools", "testi_verifica.json"), encoding="utf-8"))


def verifier(l):
    v = VER[l]
    return (f'<div id="verifica" data-testi="{_esc(json.dumps(v, ensure_ascii=False), quote=True)}">'
            f'<label id="v-drop" class="v-drop" for="v-file"><span class="v-big">{e(v["drop_text"])}</span>'
            f'<span class="button button-secondary-dark">{e(v["drop_btn"])}</span><input id="v-file" type="file" class="v-input"/></label>'
            f'<div id="v-out" class="v-out" role="status" aria-live="polite" tabindex="-1" hidden></div></div>'
            f'<p class="external-note ds-left">{e(v["privacy"])}</p>')


VERIFY_SCRIPTS = '<script src="/verifica-config.js"></script><script src="/donorscribe-verifica.js" defer></script>'


def page_verifica(l):
    v = VER[l]
    return (head(l, v["title"], v["lead"], "ver") + header(l, "ver")
        + f'<section class="page-hero support-page-hero" id="contenuto"><div class="container"><h1>{e(v["title"])}</h1><p class="page-lead">{e(v["lead"])}</p></div></section>\n'
        + f'<section class="volunteer-section"><div class="container f-wrap">{verifier(l)}{avviso(l)}</div></section>\n'
        + footer(l).replace('<script src="/donorscribe.js" defer></script>', VERIFY_SCRIPTS))


MOD = json.load(open(os.path.join(ROOT, "tools", "testi_modulo.json"), encoding="utf-8"))
OFF = {"it": "Il modulo non è ancora attivo: la richiesta non è stata inviata.", "en": "The form is not active yet: your request has not been sent.", "fr": "Le formulaire n’est pas encore actif : votre demande n’a pas été envoyée.", "de": "Das Formular ist noch nicht aktiv: Ihre Anfrage wurde nicht gesendet.", "es": "El formulario aún no está activo: tu solicitud no se ha enviado."}

def page_modulo(l):
    m = MOD[l]; t = T[l]
    def row(id, label, inner, help_="", extra=""):
        h = f'<small class="f-help">{e(help_)}</small>' if help_ else ""
        return f'<div class="f-row" id="row-{id}"{extra}><label class="f-label" for="{id}">{e(label)}</label>{inner}{h}<p class="f-err" id="err-{id}" role="alert" hidden></p></div>'
    def inp(id, typ="text", extra=""): return f'<input class="f-in" id="{id}" name="{id}" type="{typ}" {extra}/>'
    def chk(name, text, extra=""): return f'<label class="f-chk"><input type="checkbox" name="{name}" {extra}/> <span>{e(text)}</span></label>'
    r = REV[l]
    client_text = {key: m[key] for key in ("firsthelp", "max80", "lasthelp", "countryerror", "emailerror", "errterms", "errsend", "almost", "sent", "sentemail", "errnetwork")}
    client_text.update(review=t["review_text"], usage_err=t["usage_err"], residence_err=r["residence_err"])
    territory = chk("territory_ok", r["residence"], 'required aria-describedby="err-territory"')
    body = (
     f'<p>{e(m["intro"])}</p>'
     f'<div class="ds-terr-box">{ml(t["terr_notice"])}</div>'
     f'<form id="modulo" novalidate data-off="{_esc(OFF[l])}" data-testi="{_esc(json.dumps(client_text, ensure_ascii=False), quote=True)}">'
     + row("first", m["first"], inp("first", extra='maxlength="80" autocomplete="given-name"'))
     + row("last", m["last"], inp("last", extra='maxlength="80" autocomplete="family-name"'))
     + row("country", m["country"], '<select class="f-in" id="country" name="country"><option value=""></option></select>', t["terr_help"])
     + f'<div id="row-territory" class="f-row">{territory}'
       '<p class="f-err" id="err-territory" role="alert" hidden></p></div>'
     + f'<fieldset class="f-row" id="row-usage"><legend class="f-label">{e(t["usage_label"])}</legend>'
       + "".join(f'<label class="f-chk"><input type="radio" name="usage_type" value="{v}"/> <span>{e(t["usage_"+v])}</span></label>' for v in ("personale","professionale","promiscuo"))
       + f'<small class="f-help">{e(t["usage_help"])}</small><p class="f-err" id="err-usage" role="alert" hidden></p></fieldset>'
     + f'<div id="terr-block" hidden class="f-err">{ml(t["terr_form"])}</div>'
     + row("email", m["email"], inp("email", "email", 'required autocomplete="email"'), m["emailhelp"])
     + f'<p class="external-note ds-left">{e(r["licence_help"])} <a href="mailto:{MAIL}">{MAIL}</a></p>'
     + f'<fieldset class="f-row" id="row-decl"><legend class="f-label">{e(m["termslabel"])}</legend>'
       + chk("age_declaration", m["age_declaration"]) + f'<small class="f-help">{e(m["minor_help"])}</small>'
       + chk("terms", m["terms"]) + chk("privacy_ack", m["privacy_ack"])
       + f'<p><a href="{url(l,"cond")}">{e(t["l_terms"])}</a> <a href="{url(l,"priv")}">{e(t["l_priv"])}</a></p><p class="f-err" id="err-decl" role="alert" hidden></p></fieldset>'
     + f'<fieldset class="f-row"><legend class="f-label">{e(m["choices"])}</legend>'
       + chk("product", m["product"]) + chk("improve", m["improve"]) + chk("collabconsent", m["collabconsent"]) + chk("fundraising", m["fundraising"])
       + f'<small class="f-help">{e(m["revoke"])} {e(m["nopenalty"])}</small></fieldset>'
     + f'<div class="f-trap" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"/></div>'
     + f'<button class="button button-coral" type="submit">{e(m["submit"])}</button></form><div id="modulo-out" class="v-out" role="status" aria-live="polite" hidden></div>')
    return (head(l, m["title"], m["intro"], "mod") + header(l, "mod") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(m["title"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container f-wrap">{body}</div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-modulo.js"></script>'))



SCA = json.load(open(os.path.join(ROOT, "tools", "testi_scarica.json"), encoding="utf-8"))

def page_scarica(l):
    t, r = T[l], REV[l]
    help_link = f"mailto:{MAIL}"
    return (head(l, t["dl_btn"], t["dl_btn"], "dl") + header(l, "dl")
        + f'<section class="page-hero support-page-hero" id="contenuto"><div class="container"><h1>{e(t["dl_btn"])}</h1></div></section>\n'
        + f'<section class="volunteer-section"><div class="container f-wrap"><div id="dl-box" data-lang="{l}">'
          f'<div id="dl-need" class="ds-terr-box" hidden><h2>{e(SCA[l]["t1h"])}</h2><p>{e(SCA[l]["t1p"])}</p>'
          f'<p><a class="button button-coral" href="{url(l,"mod")}">{e(SCA[l]["t1b"])}</a></p></div>'
          f'<p id="dl-ready" hidden><button type="button" class="button button-coral" id="dl-btn">{e(t["dl_btn"])}</button><br/>{e(t["dl_micro"])}</p>'
          f'<div id="dl-err" class="v-out v-warn" role="alert" hidden><h2>{e(r["download_error_title"])}</h2><p>{e(r["download_error"])}</p>'
          f'<p><a class="text-link" href="{help_link}">{e(r["download_error_button"])}</a></p></div></div>'
          f'<div class="download-verify"><h2>{e(r["download_verify"])}</h2>{verifier(l)}'
          f'<p>{e(r["download_activate"])}</p>{avviso(l)}</div><p><a class="text-link" href="{url(l,"dona")}">{e(t["cta_don"])}</a></p></div></section>\n'
        + footer(l).replace('<script src="/donorscribe.js" defer></script>',
            '<script src="/modulo-config.js"></script><script src="/donorscribe-scarica.js" defer></script>' + VERIFY_SCRIPTS))


SWT = json.load(open(os.path.join(ROOT, "tools", "testi_software_sites.json"), encoding="utf-8"))


def page_software(l):
    x, r = SWT[l], REV[l]
    return (head(l, x["title"], x["desc"], "sw") + header(l, "sw")
        + f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><h1>{e(x["h1"])}</h1><p class="page-lead">{e(x["lead"])}</p></div>'
          f'<article class="support-trust-card"><h2>DonorScribe</h2><p>{e(r["tool"])}</p><p class="donor-emphasis">{e(r["gift"])}</p>'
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
    "it": ("5 per mille", "Stiamo predisponendo gli adempimenti per permetterti di destinare il 5 per mille all’associazione. Aggiorneremo questa pagina quando la procedura sarà attiva."),
    "en": ("Italy’s 5 per mille scheme", "We are preparing the paperwork to take part in Italy’s 5 per mille tax allocation scheme. We will update this page when it becomes available."),
    "fr": ("Le 5 pour mille en Italie", "Nous préparons les démarches pour participer au dispositif fiscal italien du 5 pour mille. Nous actualiserons cette page dès qu’il sera disponible."),
    "de": ("5 Promille in Italien", "Wir bereiten die Formalitäten für die Teilnahme am italienischen Steuerprogramm „5 Promille“ vor. Sobald das Verfahren verfügbar ist, aktualisieren wir diese Seite."),
    "es": ("El 5 por mil en Italia", "Estamos preparando los trámites para participar en el programa fiscal italiano del 5 por mil. Actualizaremos esta página cuando el procedimiento esté disponible."),
}
INFO = "mailto:info@ilfuturoeditutti.it"
PHONE = "tel:+393457782713"


def institutional(l, page, title, lead, content, hero_extra=""):
    return (head(l, f"{title} | {HOLDER}", lead, page) + header(l, page)
            + f'<section class="page-hero support-page-hero" id="contenuto"><div class="container"><div class="page-copy">'
              f'<h1>{e(title)}</h1><p class="page-lead">{e(lead)}</p>{hero_extra}</div></div></section>\n'
            + content + footer(l, software=False))


def text_section(title, paragraphs, section_id="", links=""):
    anchor = f' id="{section_id}"' if section_id else ""
    body = "".join(f"<p>{e(line)}</p>" for line in paragraphs)
    return (f'<section class="section text-section"{anchor}><div class="container volunteer-grid">'
            f'<h2>{e(title)}</h2><div>{body}{links}</div></div></section>\n')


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
    about = text_section(who_h, [who_p], "chi-siamo", actions(link(url(l, "about"), who_link, text=True)))
    a_title, a_text, *_ = s["accanto"]
    accanto = text_section(a_title, [a_text], "accanto", actions(link(url(l, "accanto"), n[2], text=True)))
    support = text_section(s["support"][0], [s["support"][1]], "sostienici",
                           actions(link(url(l, "dona"), n[5], True), link(url(l, "support"), n[4], text=True)))
    return (head(l, f"{HOLDER} | {title}", lead, "home") + header(l, "home", home=True)
            + f'<section class="hero" id="inizio"><img class="hero-image" src="/hero-community.jpg" fetchpriority="high" width="1674" height="940" alt="{e(alt)}"/>'
              f'<div class="hero-shade"></div><div class="container hero-inner" id="contenuto"><div class="hero-copy">'
              f'<p class="eyebrow">{e(area)}</p><h1>{e(title)}</h1><p class="hero-lead">{e(lead)}</p>'
            + actions(link(url(l, "dona"), n[5], True), link(url(l, "sw"), n[6]), link(url(l, "work") + "#orientamento", ask, text=True))
            + '</div></div></section>\n'
            + impact(l) + accanto + about + support + text_section(s["ui"][2], [], "contatti", contacts(l, "info@ilfuturoeditutti.it"))
            + footer(l, software=False))


def work_page(l):
    heading, lead, how, details = SITE[l]["work"]
    body = text_section(how, [details], "orientamento", contacts(l))
    body += impact(l) + first(l)
    return institutional(l, "work", heading, lead, body,
                         actions(link("#orientamento", SITE[l]["ui"][4], True), link(url(l, "dona"), SITE[l]["nav"][5], text=True)))


def accanto_page(l):
    heading, lead, listen, listen_p, guide, guide_p, connect, connect_p, contact = SITE[l]["accanto"]
    cards = "".join(f'<article class="feature-card"><h2>{e(title)}</h2><p>{e(body)}</p></article>'
                    for title, body in [(listen, listen_p), (guide, guide_p), (connect, connect_p)])
    body = f'<section class="section pale-section"><div class="container feature-grid">{cards}</div></section>\n'
    body += text_section(contact, [], "contatti", contacts(l, mailbox=INFO + "?subject=ACCANTO"))
    return institutional(l, "accanto", heading, lead, body,
                         actions(link("#contatti", contact, True), link(url(l, "dona"), SITE[l]["nav"][5], text=True)))


def about_page(l):
    heading, lead, mission, method, identity = SITE[l]["about"]
    body = (text_section(mission, [method], "missione") + first(l)
            + text_section(SITE[l]["nav"][3], [identity], "associazione", contacts(l)))
    return institutional(l, "about", heading, lead, body,
                         actions(link(url(l, "work"), SITE[l]["nav"][1], True), link(url(l, "dona"), SITE[l]["nav"][5], text=True)))


def support_page(l):
    (heading, lead, donate, donate_p, member, member_p, apply, fee, volunteer, volunteer_p,
     volunteer_cta, suggest, tax) = SITE[l]["support"]
    body = text_section(donate, [donate_p], "donazione", actions(link(url(l, "dona"), donate, True)))
    body += '<div id="come-usiamo-i-contributi">' + impact(l) + '</div>'
    body += text_section(tax, [], "benefici-fiscali", actions(link(url(l, "tax"), REV[l]["tax"], text=True)))
    body += text_section(member, [member_p], "socio", actions(
        link(INFO + "?subject=Richiesta%20adesione", apply, True),
        link("https://pay.sumup.com/b2c/QKWM8775", fee, text=True)))
    body += text_section(volunteer, [volunteer_p], "volontariato", actions(
        link(INFO + "?subject=Proposta%20di%20collaborazione", volunteer_cta, True),
        link(INFO + "?subject=Segnalazione%20contatto", suggest, text=True)))
    five_title, five_notice = FIVE_PER_MILLE[l]
    body += text_section(five_title, [five_notice], "cinque-per-mille")
    return institutional(l, "support", heading, lead, body, actions(link(url(l, "dona"), donate, True), link("#socio", member, text=True)))


def tax_page(l):
    heading, rules, receipt, international, request, article = SITE[l]["tax"]
    return institutional(l, "tax", heading, international, text_section(
        heading, [rules, receipt], "ricevuta",
        actions(link(INFO + "?subject=Attestazione%20donazione", request, True), link(TAX_SOURCE, article, text=True))))


def missing_page(l):
    title, lead = SITE[l]["not_found"]
    return institutional(l, "missing", title, lead, "", actions(link(url(l, "home"), SITE[l]["nav"][0], True)))


PAGES = {
    "home": home_page, "work": work_page, "accanto": accanto_page, "about": about_page, "support": support_page,
    "tax": tax_page, "missing": missing_page, "sw": page_software, "ds": page_ds, "dona": page_dona,
    "ver": page_verifica, "mod": page_modulo, "dl": page_scarica,
}
EMBEDS = {"home": "home", "work": "cosa-facciamo", "accanto": "accanto", "about": "chi-siamo", "support": "sostienici"}


def generate():
    for l in LANGS:
        for route, render in PAGES.items():
            page = render(l)
            write(url(l, route), with_editable_content(page, route) if l == "it" and route in EMBEDS else page)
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
                if route != "missing":
                    file.write(f"  <url><loc>{ORIGIN}{url(l, route)}</loc></url>\n")
        file.write("</urlset>\n")
    print("ok", len(LANGS) * len(PAGES), "pagine generate in 5 lingue")


if __name__ == "__main__":
    generate()
