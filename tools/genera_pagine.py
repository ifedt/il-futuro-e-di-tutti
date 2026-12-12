# -*- coding: utf-8 -*-
"""Genera le pagine statiche /software/donorscribe e /dona in 5 lingue.
Uso: python3 tools/genera_pagine.py   (dalla radice del repository)
Non tocca CNAME, .nojekyll, _next/ né le pagine esistenti."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from testi_donorscribe import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = "/_next/static/chunks/1k6n_zkvp4ied.css"
e = html.escape

def prefix(l): return "" if l == "it" else "/" + l
def url(l, page): return f"{prefix(l)}/{ {'ds':'software/donorscribe','dona':'dona','ver':'software/donorscribe/verifica'}[page] }/"

def head(l, title, desc, page):
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="https://www.ilfuturoeditutti.it{url(x,page)}"/>' for x in LANGS)
    return (f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"/><link rel="stylesheet" href="{CSS}"/><link rel="stylesheet" href="/donorscribe.css"/>{alts}'
            f'<meta property="og:title" content="{e(title)}"/><meta property="og:description" content="{e(desc)}"/><meta property="og:locale" content="{LOCALE[l]}"/>'
            f'<meta property="og:image" content="https://www.ilfuturoeditutti.it/hero-community.jpg"/><meta property="og:type" content="website"/>'
            '<meta name="robots" content="noindex"/></head><body>')  # noindex finché non approvato

def header(l, page):
    t = T[l]
    sw = "".join(f'<a href="{url(x,page)}" hreflang="{x}" lang="{x}"' + (' aria-current="true" class="on"' if x == l else '') + f'>{NAMES[x]}</a>' for x in LANGS)
    return (f'<main class="inner-page support-page"><a class="skip-link" href="#contenuto">{e(t["skip"])}</a>'
            f'<div class="lang-bar"><div class="container"><nav aria-label="{e(t["lang_label"])}">{sw}</nav></div></div>'
            '<header class="site-header inner-header"><div class="container header-inner">'
            '<a class="brand" href="/" aria-label="Il Futuro è di Tutti APS-ETS, home"><img class="brand-logo" src="/logo-il-futuro.jpg" alt="" aria-hidden="true"/><span class="brand-name">Il Futuro è di Tutti APS-ETS</span></a>'
            f'<nav class="desktop-nav ds-nav"><a href="{url(l,"ds")}">{e(t["nav_ds"])}</a><a class="button button-small" href="{url(l,"dona")}">{e(t["nav_donate"])}</a></nav>'
            f'<details class="mobile-menu"><summary>Menu</summary><nav><a href="{url(l,"ds")}">{e(t["nav_ds"])}</a><a href="{url(l,"dona")}">{e(t["nav_donate"])}</a><a href="/sostienici/">{e(t["nav_support"])}</a></nav></details>'
            '</div></header>')

def footer(l):
    t = T[l]
    return (f'<footer class="site-footer"><div class="container footer-top"><div class="footer-brand"><a class="footer-home" href="/">Il Futuro è di Tutti APS-ETS</a></div>'
            f'<div><p>{e(t["f_assoc"])}<br/>{e(t["f_seat"])}<br/>{e(t["f_cf"])} {CF}</p></div>'
            f'<div><p><a href="mailto:{MAIL}">{MAIL}</a></p></div></div>'
            f'<div class="container ds-legal"><span class="todo">{e(t["l_terms"])} [LINK — {e(t["todo"])}]</span> <span class="todo">{e(t["l_priv"])} [LINK — {e(t["todo"])}]</span> <span class="todo">{e(t["l_proj"])} [LINK — {e(t["todo"])}]</span> <span class="ds-credit"><a href="https://db-ip.com" target="_blank" rel="noreferrer">IP geolocation by DB-IP</a></span></div>'
            '<div class="container footer-bottom"><p>© 2026 Il Futuro è di Tutti APS-ETS · {e(t["closing"])}</p></div></footer>'
            '</main><script src="/donorscribe.js" defer></script></body></html>')

def payments(l, tax=False):
    # Il collegamento SumUp (checkout dal server licenze) è ancora da attivare: pulsanti disabilitati.
    # Non riusare i link SumUp della quota associativa.
    t = T[l]
    cards = ""
    for i, (amt, name, text) in enumerate(t["cards"]):
        feat = i == 0
        cards += (f'<article class="donation-card{" featured" if feat else ""}">' + (f'<span class="recommended">{e(t["rec"])}</span>' if feat else "") +
                  f'<p class="donation-name">{e(name)}</p><p class="donation-amount"><span>€</span>{amt}</p><p>{e(text)}</p>'
                  f'<span class="button {"button-coral" if feat else "button-secondary-dark"} is-disabled" role="link" aria-disabled="true">{e(t["sumup_off"])}</span></article>')
    cards += (f'<article class="donation-card"><p class="donation-name">{e(t["other"])}</p><p class="donation-amount"><span>€</span>…</p><p>{e(t["other_t"])}</p>'
              f'<span class="button button-secondary-dark is-disabled" role="link" aria-disabled="true">{e(t["sumup_off"])}</span></article>')
    return (
     f'<section class="donation-section" id="dona"><div class="container"><div class="section-heading donation-heading"><p class="eyebrow dark">{e(t["pay_eyebrow"])}</p><h2>{e(t["pay_h"])}</h2><p>{e(t["pay_intro"])}</p></div></div></section>'
     f'<section class="bank-section" id="bonifico"><div class="container bank-grid"><div><p class="eyebrow dark">{e(t["bank_eyebrow"])}</p><h2>{e(t["bank_h"])}</h2><p>{e(t["bank_p"])}</p>'
     f'<p><strong>{e(t["reason"])}:</strong> {e(t["reason_v"]).replace("[RIFERIMENTO]", '<span class="todo">[RIFERIMENTO]</span>')}</p><p class="external-note ds-left">{e(t["bank_note"])}</p></div>'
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
                 f'<h3>{e(t["content_h"])}</h3>' + "".join((f'<p><span class="todo">{e(x)}</span></p>' if x.startswith("[") else f"<p>{e(x)}</p>") for x in t["content_p"].split("\n")))
    what = f'<p>{e(t["what_p1"])}</p>' if t.get("what_p1") else ""
    free_line = f'<p><strong>{e(t["lic_free_line"])}</strong></p>' if t.get("lic_free_line") else ""
    free_line += f'<p class="ds-terr">{e(t["terr_notice"])}</p>'
    return (head(l, t["ds_title"], t["ds_desc"], "ds") + header(l, "ds") +
     f'<section class="page-hero support-page-hero" id="contenuto"><div class="container support-hero-grid"><div><p class="eyebrow light">{e(t["ds_eyebrow"])}</p><h1>{e(t["ds_h1"])}</h1><p class="page-lead">{e(t["ds_lead"])}</p>'
     f'<p class="ds-cta"><a class="button button-coral" href="#licenza">{e(t["cta_lic"])}</a> <a class="button button-secondary-dark" href="#dona">{e(t["cta_don"])}</a></p>{free_line}</div></div></section>'
     f'<section class="volunteer-section" id="cose"><div class="container volunteer-grid"><div><h2>{e(t["what_h"])}</h2></div><div>{what}{extra}</div></div></section>'
     f'<section class="bank-section" id="licenza"><div class="container volunteer-grid"><div><h2>{e(t["lic_h"])}</h2><{lt} class="ds-list">{li}</{lt}></div>'
     f'<div><h3>{e(t["lic_how"])}</h3><p>{e(t["lic_how_p"])}</p>{send}'
     f'<p class="ds-terr-box">{e(t["terr_form"])}</p>'
     f'<p><label class="ds-decl"><input type="checkbox" disabled/> {e(t["terr_decl"])}</label></p>'
     f'<p><span class="button button-secondary-dark is-disabled" role="link" aria-disabled="true">{e(t["lic_form"])}</span></p>'
     f'<p><a class="text-link" href="{url(l,"ver")}">{e(VER[l]["link_label"])}</a></p>'
     f'<p><span class="button button-coral is-disabled" role="link" aria-disabled="true">{e(t["dl_btn"])}</span><br/><span class="todo">{e(t["dl_micro"])}</span></p>'
     f'<p>{e(t["lic_mail_note"])}<br/><a class="text-link" href="mailto:{MAIL}?subject={subj}">{MAIL}</a></p></div></div></section>'
     + payments(l) + impact(l) + f'<section class="volunteer-section"><div class="container"><p class="ds-free"><strong>{e(t["closing"])}</strong></p></div></section>' + footer(l))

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
     f'<section class="volunteer-section"><div class="container"><p><a class="text-link" href="{url(l,"ds")}">{e(t["more"])}</a></p><p class="external-note ds-left">{e(t["member_note"])}</p></div></section>' + footer(l))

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
     f'<div id="verifica" data-testi="{e(json.dumps(v, ensure_ascii=False), quote=True)}">'
     f'<label id="v-drop" class="v-drop" for="v-file"><span class="v-big">{e(v["drop_text"])}</span><span class="button button-secondary-dark">{e(v["drop_btn"])}</span>'
     f'<input id="v-file" type="file" class="v-input"/></label>'
     f'<div id="v-out" class="v-out" role="status" aria-live="polite" tabindex="-1" hidden></div></div>'
     f'<p class="external-note ds-left">{e(v["privacy"])}</p></div></section>' + footer(l).replace('<script src="/donorscribe.js" defer></script>', '<script src="/verifica-config.js"></script><script src="/donorscribe-verifica.js"></script>'))

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

for l in LANGS:
    write(url(l, "ds"), page_ds(l)); write(url(l, "dona"), page_dona(l)); write(url(l, "ver"), page_verifica(l))
print("ok", len(LANGS) * 3, "pagine")
