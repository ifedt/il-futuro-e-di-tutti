# -*- coding: utf-8 -*-
"""Genera le pagine statiche /software/donorscribe e /dona in 5 lingue.
Uso: python3 tools/genera_pagine.py   (dalla radice del repository)
Non tocca CNAME, .nojekyll, _next/ né le pagine esistenti."""
import os, sys, html, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from testi_donorscribe import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = "/donorscribe-base.css"  # copia del foglio di stile del sito, indipendente dal nome (con hash) che cambia a ogni esportazione di ChatGPT Sites
_esc = html.escape
def e(x, quote=True):
    x = _esc(x, quote)
    return f'<span class="todo">{x}</span>' if x.startswith('[TESTO DA INSERIRE') else x

def prefix(l): return "" if l == "it" else "/" + l
def url(l, page): return f"{prefix(l)}/{ {'ds':'software/donorscribe','dona':'dona','ver':'software/donorscribe/verifica','mod':'software/donorscribe/richiedi','cond':'legale/condizioni','dl':'software/donorscribe/scarica','sw':'software','priv':'legale/privacy','aup':'legale/aup','don':'legale/donatori'}[page] }/"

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
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="https://www.ilfuturoeditutti.it{url(x,page)}"/>' for x in LANGS)
    return (f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"/><link rel="stylesheet" href="{CSS}"/><link rel="stylesheet" href="/donorscribe.css"/>{alts}'
            f'<meta property="og:title" content="{e(title)}"/><meta property="og:description" content="{e(desc)}"/><meta property="og:locale" content="{LOCALE[l]}"/>'
            f'<meta property="og:image" content="https://www.ilfuturoeditutti.it/hero-community.jpg"/><meta property="og:type" content="website"/>'
            '</head><body>')

SWT = json.load(open(os.path.join(ROOT, 'tools', 'testi_software_sites.json'), encoding='utf-8'))

def header(l, page):
    t = T[l]
    swn = e(SWT[l]['nav'])
    sw = "".join(f'<a href="{url(x,page)}" hreflang="{x}" lang="{x}"' + (' aria-current="true" class="on"' if x == l else '') + f'>{NAMES[x]}</a>' for x in LANGS)
    return (f'<main class="inner-page support-page"><a class="skip-link" href="#contenuto">{e(t["skip"])}</a>'
            f'<div class="lang-bar"><div class="container"><nav aria-label="{e(t["lang_label"])}">{sw}</nav></div></div>'
            '<header class="site-header inner-header"><div class="container header-inner">'
            '<a class="brand" href="/" aria-label="Il Futuro è di Tutti APS-ETS, home"><img class="brand-logo" src="/logo-il-futuro.jpg" alt="" aria-hidden="true"/><span class="brand-name">Il Futuro è di Tutti APS-ETS</span></a>'
            f'<nav class="desktop-nav ds-nav"><a href="{url(l,"sw")}">{swn}</a><a href="{url(l,"ds")}">{e(t["nav_ds"])}</a><a class="button button-small" href="{url(l,"dona")}">{e(t["nav_donate"])}</a></nav>'
            f'<details class="mobile-menu"><summary>Menu</summary><nav><a href="{url(l,"sw")}">{swn}</a><a href="{url(l,"ds")}">{e(t["nav_ds"])}</a><a href="{url(l,"dona")}">{e(t["nav_donate"])}</a><a href="/sostienici/">{e(t["nav_support"])}</a></nav></details>'
            '</div></header>')

def footer(l):
    t = T[l]
    return (f'<footer class="site-footer"><div class="container footer-top"><div class="footer-brand"><a class="footer-home" href="/">Il Futuro è di Tutti APS-ETS</a></div>'
            f'<div><p>{e(t["f_assoc"])}<br/>{e(t["f_seat"])}<br/>{e(t["f_cf"])} {CF}</p></div>'
            f'<div><p><a href="mailto:{MAIL}">{MAIL}</a></p></div></div>'
            f'<div class="container ds-legal"><a href="{url(l,"cond")}">{e(t["l_terms"])}</a> <a href="{url(l,"priv")}">{e(t["l_priv"])}</a> <a href="{url(l,"aup")}">{e(doc_label("aup", l))}</a> <a href="{url(l,"don")}">{e(doc_label("don", l))}</a> <a href="/cosa-facciamo/">{e(t["l_proj"])}</a> <span class="ds-credit"><a href="https://db-ip.com" target="_blank" rel="noreferrer">IP Geolocation by DB-IP</a></span></div>'
            f'<div class="container footer-bottom"><p>© 2026 Il Futuro è di Tutti APS-ETS · {e(t["closing"])}</p></div></footer>'
            '</main><script src="/donorscribe.js" defer></script></body></html>')

def payments(l, tax=False):
    # Il collegamento SumUp (checkout dal server licenze) è ancora da attivare: pulsanti disabilitati.
    # Non riusare i link SumUp della quota associativa.
    t = T[l]
    cards = ""
    for i, (amt, name, text) in enumerate(t["cards"]):
        feat = i == 0
        cards += (f'<article class="donation-card{" featured" if feat else ""}">' + (f'<span class="recommended">{e(t["rec"])}</span>' if feat else "") +
                  f'<p class="donation-name">{e(name)}</p><p class="donation-amount"><span>€</span>{amt}</p>' + (f'<p class="donation-sugg"><small>{e(t["pay_sugg"])}</small></p>' if feat else '') + f'<p>{e(text)}</p>'
                  f'<span class="button {"button-coral" if feat else "button-secondary-dark"}" role="button" tabindex="0" data-pay="{amt}" data-on="{e(t["pay_btn"].replace("{importo}", amt + " €"))}">{e(t["pay_btn"].replace("{importo}", amt + " €"))}</span></article>')
    cards += (f'<article class="donation-card"><p class="donation-name">{e(t["other"])}</p><p class="donation-amount"><span>€</span><input class="f-in ds-other" id="pay-other" type="number" inputmode="numeric" min="5" max="10000" step="1" placeholder="{e(t["other_ph"])}" aria-label="{e(t["other"])}" data-err="{e(t["other_err"])}"/></p><p>{e(t["other_t"])}</p>'
              f'<p class="f-err" id="pay-other-err" role="alert" hidden></p>'
              f'<span class="button button-secondary-dark" role="button" tabindex="0" data-pay-other data-on="{e(t["pay_btn"])}">{e(t["pay_btn"].replace("{importo}", "… €"))}</span></article>')
    return (
     f'<div id="ds-pay" data-lang="{l}" data-err="{_esc(t["pay_err"])}" hidden></div>'
     f'<section class="donation-section" id="dona"><div class="container"><div class="section-heading donation-heading"><p class="eyebrow dark">{e(t["pay_eyebrow"])}</p><h2>{e(t["pay_h"])}</h2><p>{e(t["pay_intro"])}</p></div></div></section>'
     f'<section class="bank-section" id="bonifico"><div class="container bank-grid"><div><p class="eyebrow dark">{e(t["bank_eyebrow"])}</p><h2>{e(t["bank_h"])}</h2><p>{e(t["bank_p"])}</p>'
     f'<p><strong>{e(t["reason"])}:</strong> {e(t["reason_v"]).replace(" - [RIFERIMENTO]", "")}</p><p class="external-note ds-left">{e(t["bank_note"])}</p></div>'
     f'<div class="iban-box ds-iban"><div><small>{e(t["holder"])}</small><strong>{HOLDER}</strong></div>'
     f'<div><small>{e(t["iban"])}</small><strong id="iban-val">{IBAN_SP}</strong></div>'
     f'<div><small>{e(t["cf"])}</small><strong>{CF}</strong></div>'
     f'<button type="button" data-copy="{IBAN}" data-done="{e(t["copied"])}">{e(t["copy"])}</button></div></div></section>'
     f'<section class="donation-section" id="carta"><div class="container"><div class="section-heading donation-heading"><h2>{e(t["card_h"])}</h2></div>'
     f'<div class="donation-grid ds-grid">{cards}</div>'
     f'<p class="ds-free"><strong>{e(t["free"])}</strong></p><p class="external-note">{e(t["sup_note"])}</p><p class="external-note">{e(t["sumup_note"])}</p></div></section>' + (f'<section class="donation-section"><div class="container"><p class="external-note" id="note-fiscali">{e(t["tax_note"])}</p></div></section>' if tax else ""))

def impact(l):
    t = T[l]
    li = "".join(f"<li>{e(x)}</li>" for x in t["imp_items"])
    return (f'<section class="volunteer-section" id="impatto"><div class="container volunteer-grid"><div><p class="eyebrow dark">{e(t["imp_eyebrow"])}</p><h2>{e(t["imp_h"])}</h2></div>'
            f'<div><ul class="ds-list">{li}</ul><p>{e(t["imp_note"])}</p>'
            f'<p><strong>{e(t["fiscal"])}:</strong> <a class="text-link" href="/sostienici/#benefici-fiscali">{e(t["fiscal_link"])}</a></p></div></div></section>')

AVV = json.load(open(os.path.join(ROOT, "tools", "testi_download_avviso.json"), encoding="utf-8"))

def avviso(l):
    a = AVV[l]; m = AVV["_meta"]
    return (f'<div class="ds-warn"><h3>{e(a["h"])}</h3><p>{e(a["p1"])}</p><p>{e(a["p2"])}</p>'
            f'<p><a class="text-link" href="{m["vt"]}" target="_blank" rel="noreferrer">{e(a["vt"])}</a></p>'
            f'<details class="ds-sha"><summary>{e(a["sha"])}</summary><code>{m["sha256"]}</code></details>'
            f'<p>{e(a["steps"])}</p></div>')

def page_ds(l):
    t = T[l]
    subj = t["lic_mail_subj"].replace(" ", "%20")
    li = "".join(f"<li>{e(x)}</li>" for x in t["lic_li"])
    send = "".join(f"<p>{e(x)}</p>" for x in t["send_p"])
    lt = "ol" if t.get("lic_ol") else "ul"
    extra = ""
    if t.get("what_items"):
        items = "".join(f"<li><strong>{e(a)}</strong>: {e(b)}</li>" for a, b in t["what_items"])
        extra = (f'<ul class="ds-list">{items}</ul><h3>{e(t["who_h"])}</h3><p>{e(t["who_p"])}</p>'
                 f'<h3>{e(t["content_h"])}</h3>' + "".join((f'<p><a class="text-link" href="{url(l,"priv")}">{e(x[7:-1])}</a></p>' if x.startswith("[LINK: ") else f'<p><span class="todo">{e(x)}</span></p>' if x.startswith("[") else f"<p>{e(x)}</p>") for x in t["content_p"].split("\n")))
    what = f'<p>{e(t["what_p1"])}</p>' if t.get("what_p1") else ""
    free_line = f'<p><strong>{e(t["lic_free_line"])}</strong></p>' if t.get("lic_free_line") else ""
    free_line += f'<div class="ds-terr">{ml(t["terr_notice"])}</div>'
    return (head(l, t["ds_title"], t["ds_desc"], "ds") + header(l, "ds") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">{e(t["ds_eyebrow"])}</p><h1>{e(t["ds_h1"])}</h1><p class="page-lead">{e(t["ds_lead"])}</p>'
     f'<p class="ds-cta"><a class="button button-coral" href="#licenza">{e(t["cta_lic"])}</a> <a class="button button-secondary-dark" href="#dona">{e(t["cta_don"])}</a></p>{free_line}</div></div></section>'
     f'<section class="volunteer-section" id="cose"><div class="container volunteer-grid"><div><h2>{e(t["what_h"])}</h2></div><div>{what}{extra}</div></div></section>'
     f'<section class="bank-section" id="licenza"><div class="container volunteer-grid"><div><h2>{e(t["lic_h"])}</h2><{lt} class="ds-list">{li}</{lt}></div>'
     f'<div><h3>{e(t["lic_how"])}</h3><p>{e(t["lic_how_p"])}</p>{send}'
     f'<div class="ds-terr-box">{ml(t["terr_notice"])}</div>'
     f'<p><label class="ds-decl"><input type="checkbox" disabled/> {e(t["terr_decl"])}</label></p>'
     f'<p><a class="button button-coral" href="{url(l,"mod")}">{e(t["cta_lic"])}</a></p>'
     f'<p><a class="text-link" href="{url(l,"ver")}">{e(VER[l]["link_label"])}</a></p>'
     f'<p>{e(t["dl_micro"])}</p>'
     + avviso(l) +
     f'<p>{e(t["lic_mail_note"])}<br/><a class="text-link" href="mailto:{MAIL}?subject={subj}">{MAIL}</a></p></div></div></section>'
     + payments(l) + impact(l) + f'<section class="volunteer-section"><div class="container"><p class="ds-free"><strong>{e(t["closing"])}</strong></p></div></section>' + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script>'))

def first(l):
    t = T[l]
    if not t.get("first_items"): return ""
    li = "".join(f"<li>{e(x)}</li>" for x in t["first_items"])
    return f'<section class="volunteer-section" id="primi-passi"><div class="container volunteer-grid"><div><h2>{e(t["first_h"])}</h2></div><div><ul class="ds-list">{li}</ul></div></div></section>'

def before(l):
    t = T[l]
    ps = "".join(f"<p>{e(x)}</p>" for x in t["before_p"])
    return (f'<section class="volunteer-section" id="prima-di-iniziare"><div class="container volunteer-grid"><div><h2>{e(t["before_h"])}</h2></div><div>{ps}</div></div></section>')

def requested(l):
    t = T[l]
    ps = "".join(f"<p>{e(x)}</p>" for x in t["dn_p"][:2])
    return (f'<section class="bank-section" id="hai-richiesto"><div class="container volunteer-grid"><div><h2>{e(t["dn_h"])}</h2></div><div>{ps}</div></div></section>')

def page_dona(l):
    t = T[l]
    return (head(l, t["do_title"], t["do_desc"], "dona") + header(l, "dona") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">{e(t["do_eyebrow"])}</p><h1>{e(t["do_h1"])}</h1><p class="page-lead">{e(t["do_lead"])}</p></div></div></section>'
     + requested(l) + before(l) + payments(l, tax=True) + impact(l) + first(l) +
     f'<section class="volunteer-section"><div class="container"><p><a class="text-link" href="{url(l,"ds")}">{e(t["more"])}</a></p><p class="external-note ds-left">{e(t["member_note"])}</p></div></section>' + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script>'))

import json
VER = json.load(open(os.path.join(ROOT, "tools", "testi_verifica.json"), encoding="utf-8"))
def vurl(l): return f"{prefix(l)}/software/donorscribe/verifica/"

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
     f'<div class="ds-terr-box">{ml(t["terr_notice"])}</div>'
     f'<form id="modulo" novalidate data-off="{_esc(OFF[l])}" data-testi="{_esc(json.dumps(dict(m, review=T[l]["review_text"], usage_err=T[l]["usage_err"]), ensure_ascii=False), quote=True)}">'
     + row("first", m["first"], inp("first", extra='maxlength="80" autocomplete="given-name"'))
     + row("last", m["last"], inp("last", extra='maxlength="80" autocomplete="family-name"'))
     + row("country", m["country"], '<select class="f-in" id="country" name="country"><option value=""></option></select>', t["terr_help"])
     + f'<fieldset class="f-row" id="row-usage"><legend class="f-label">{e(t["usage_label"])}</legend>'
       + "".join(f'<label class="f-chk"><input type="radio" name="usage_type" value="{v}"/> <span>{e(t["usage_"+v])}</span></label>' for v in ("personale","professionale","promiscuo"))
       + f'<small class="f-help">{e(t["usage_help"])}</small><p class="f-err" id="err-usage" role="alert" hidden></p></fieldset>'
     + f'<div id="terr-block" hidden class="f-err">{ml(t["terr_form"])}</div>'
     + f'<fieldset class="f-row" id="row-channel"><legend class="f-label">{e(m["channel"])}</legend><label class="f-chk"><input type="radio" name="channel" value="email"/> <span>{e(m["emailoption"])}</span></label>'
       f'<label class="f-chk"><input type="radio" name="channel" value="telegram"/> <span>{e(m["tgoption"])}</span></label><small class="f-help">{e(m["channelwhy"])}</small><p class="f-err" id="err-channel" role="alert" hidden></p></fieldset>'
     + row("email", m["email"], inp("email", "email", 'autocomplete="email"'), m["emailhelp"], " hidden")
     + f'<div class="f-row" id="row-tg" hidden><p>{e(m["tghelp"])}</p></div>'
     + f'<p class="external-note ds-left">{e(m["nochannel"])}</p>'
     + f'<fieldset class="f-row" id="row-decl"><legend class="f-label">{e(m["termslabel"])}</legend>'
       + chk("age_declaration", m["age_declaration"]) + f'<small class="f-help">{e(m["minor_help"])}</small>'
       + chk("terms", m["terms"]) + chk("privacy_ack", m["privacy_ack"]) + chk("territory_ok", t["terr_decl"])
       + f'<p class="ds-terr-box">{e(t["ip_note"])}</p><p><a href="{url(l,"cond")}">{e(t["l_terms"])}</a> <a href="{url(l,"priv")}">{e(t["l_priv"])}</a></p><p class="f-err" id="err-decl" role="alert" hidden></p></fieldset>'
     + f'<fieldset class="f-row"><legend class="f-label">{e(m["choices"])}</legend>'
       + chk("product", m["product"]) + chk("improve", m["improve"]) + chk("collabconsent", m["collabconsent"]) + chk("fundraising", m["fundraising"])
       + f'<small class="f-help">{e(m["revoke"])} {e(m["nopenalty"])}</small></fieldset>'
     + f'<div class="f-trap" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"/></div>'
     + f'<button class="button button-coral" type="submit">{e(m["submit"])}</button></form><div id="modulo-out" class="v-out" role="status" aria-live="polite" hidden></div>')
    return (head(l, m["title"], m["intro"], "mod") + header(l, "mod") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(m["title"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container f-wrap">{body}</div></section>'
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe-modulo.js"></script>'))


def _inl(x):
    parts = re.split(r"(\*\*[^*]+\*\*)", x)
    return "".join(f"<strong>{e(q[2:-2])}</strong>" if q.startswith("**") and q.endswith("**") and len(q) > 4 else e(q) for q in parts if q)

def md_html(src):
    """Markdown semplice (titoli, elenchi, tabelle, grassetto, righe) -> HTML già pronto nella pagina: non serve JavaScript."""
    L = src.replace("\r", "").split("\n"); i = 0; out = []; first = True
    while i < len(L):
        ln = L[i]
        if not ln.strip(): i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            if not (first and len(m.group(1)) == 1):
                n = min(max(len(m.group(1)) + 1, 2), 4); out.append(f"<h{n}>{_inl(m.group(2))}</h{n}>")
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
    body = md_html(open(os.path.join(ROOT, "legale", f"{DOCS[key]}-{l}.txt"), encoding="utf-8").read())
    return (head(l, title, title, key) + header(l, key) +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(title)}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container"><article id="doc-text" class="ds-doc">{body}</article>'
     f'<p><a class="text-link" href="{f}">.txt</a></p></div></section>'
     + footer(l))

SCA = json.load(open(os.path.join(ROOT, "tools", "testi_scarica.json"), encoding="utf-8"))

def page_scarica(l):
    t = T[l]
    return (head(l, t["dl_btn"], t["dl_btn"], "dl") + header(l, "dl") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">DonorScribe</p><h1>{e(t["dl_btn"])}</h1></div></div></section>'
     f'<section class="volunteer-section"><div class="container"><div id="dl-box" data-lang="{l}">'
     f'<div id="dl-need" class="ds-terr-box" hidden><h2>{e(SCA[l]["t1h"])}</h2><p>{e(SCA[l]["t1p"])}</p><p><a class="button button-coral" href="{url(l,"mod")}">{e(SCA[l]["t1b"])}</a></p></div>'
     f'<p id="dl-ready" hidden><button type="button" class="button button-coral" id="dl-btn">{e(t["dl_btn"])}</button><br/>{e(t["dl_micro"])}</p>'
     f'<div id="dl-err" class="v-out v-bad" role="alert" hidden><h2>{e(SCA[l]["t2h"])}</h2><p>{e(SCA[l]["t2p"])}</p><p><a class="button button-coral" href="{url(l,"mod")}">{e(SCA[l]["t2b"])}</a></p></div></div></div></section>'
     + payments(l) + avviso(l)
     + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/modulo-config.js"></script><script src="/donorscribe.js" defer></script><script src="/donorscribe-donazioni.js" defer></script><script src="/donorscribe-scarica.js" defer></script>'))

def page_software(l):
    x = SWT[l]
    return (head(l, x["title"], x["desc"], "sw") + header(l, "sw") +
     f'<section class="page-hero support-page-hero" id="contenuto" aria-labelledby="software-title"><div class="container support-hero-grid"><div><h1 id="software-title">{e(x["h1"])}</h1><p class="page-lead">{e(x["lead"])}</p></div>'
     f'<article class="support-trust-card" aria-labelledby="donorscribe-title"><h2 id="donorscribe-title">DonorScribe</h2><p>{e(x["p1"])}</p><p>{e(x["p2"])}</p>'
     f'<div class="ds-cta"><a class="button" href="{url(l,"ds")}">{e(x["b1"])}</a><a class="button button-secondary-dark" href="{url(l,"dona")}">{e(x["b2"])}</a></div></article></div></section>'
     + footer(l))

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

for l in LANGS:
    write(url(l, "sw"), page_software(l)); write(url(l, "ds"), page_ds(l)); write(url(l, "dona"), page_dona(l)); write(url(l, "ver"), page_verifica(l)); write(url(l, "mod"), page_modulo(l)); [write(url(l, k), page_doc(l, k)) for k in DOCS]; write(url(l, "dl"), page_scarica(l))
print("ok", len(LANGS) * 10, "pagine")
