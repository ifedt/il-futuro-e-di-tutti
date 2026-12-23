# -*- coding: utf-8 -*-
"""Pubblica lo strumento di orientamento ACCANTO (sperimentale, solo italiano) in /accanto/orientamento/.
Legge tools/accanto_orientamento/strumento.html e applica solo trasformazioni testuali: per aggiornare lo strumento
basta sostituire quel file e rilanciare questo script. Se un punto da sostituire non si trova, si ferma."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "accanto_orientamento", "strumento.html")
OUT = os.path.join(ROOT, "accanto", "orientamento", "index.html")

TITOLO = "ACCANTO orientamento (versione sperimentale) | Il Futuro è di Tutti APS-ETS"
HEAD = (f'<title>{TITOLO}</title>\n'
        '<meta name="robots" content="noindex"/>\n'
        '<link rel="canonical" href="https://ilfuturoeditutti.it/accanto/orientamento/"/>\n'
        '<meta name="description" content="Strumento sperimentale di ACCANTO: orientamento sugli aiuti per le persone con disabilità, senza nome e cognome."/>')
FONT = '<style>\n@font-face{font-family:"Manrope";font-style:normal;font-weight:500 800;font-display:swap;src:url(/fonts/manrope-latin.woff2) format("woff2")}\n'
FASCIA = '''<style>
.sito-fascia,.sito-piede{font-size:15px;line-height:1.4;background:var(--bg);color:var(--ink)}
.sito-fascia{border-bottom:1px solid var(--line)}
.sito-fascia .w,.sito-piede .w{display:flex;flex-wrap:wrap;align-items:center;gap:0 20px}
.sito-fascia a,.sito-piede a{display:inline-flex;align-items:center;min-height:44px;min-width:44px;overflow-wrap:anywhere}
.sito-fascia .marchio{gap:8px;font-weight:800;color:var(--ink);text-decoration:none}
.sito-fascia img{width:32px;height:32px;object-fit:contain;background:#fff;border-radius:4px}
.sito-fascia .stato{margin-left:auto;border:1.5px solid var(--ink);border-radius:99px;padding:2px 10px;font-size:14px}
.sito-piede{border-top:1px solid var(--line);padding-block:14px}
@media(max-width:979px){.sito-piede{padding-bottom:calc(90px + env(safe-area-inset-bottom,0px))}}
</style>
<div class="sito-fascia"><div class="w"><a class="marchio" href="/"><img src="/logo-il-futuro.jpg" alt="" width="32" height="32">Il Futuro è di Tutti APS-ETS</a><a href="/accanto/">← ACCANTO</a><span class="stato">Versione sperimentale</span></div></div>
'''
PIEDE = '''<footer class="sito-piede"><div class="w"><span>Il Futuro è di Tutti APS-ETS · Codice fiscale 93018390182</span><a href="mailto:info@ilfuturoeditutti.it">info@ilfuturoeditutti.it</a><a href="/legale/donatori/">Informativa sulla privacy per i donatori</a></div></footer>
'''
# avvio dell'ambiente di prova (window.claude) -> sola chiamata iniziale, equivalente ad avvia({})
HOT = re.compile(r"const hot = window\.claude\?\.hot;\n.*?\nhot\?\.ready \? hot\.ready\(avvia\) : avvia\(hot\?\.data \?\? \{\}\);", re.S)


def sostituisci(testo, vecchio, nuovo):
    schema = vecchio if isinstance(vecchio, re.Pattern) else re.compile(re.escape(vecchio))
    testo, n = schema.subn(lambda _: nuovo, testo)
    assert n == 1, f"attesa una sostituzione, trovate {n}: {schema.pattern[:80]}"
    return testo


def genera():
    with open(SRC, encoding="utf-8") as f:
        h = f.read().replace("\r\n", "\n")
    h = sostituisci(h, re.compile(r"<title>[^<]*</title>"), HEAD)
    h = sostituisci(h, re.compile(r'<meta name="claude:search"[^>]*>\n'), "")
    h = sostituisci(h, re.compile(r'<link [^>]*href="https://fonts\.googleapis\.com/[^>]*>\n'), "")
    h = sostituisci(h, "<style>\n:root{", FONT + ":root{")
    h = sostituisci(h, '"Atkinson Hyperlegible Next",Verdana', '"Manrope",Verdana')
    h = sostituisci(h, HOT, "mostra(true);")
    h = sostituisci(h, "<body>\n", "<body>\n" + FASCIA)
    h = sostituisci(h, "</body>", PIEDE + "</body>")
    h = sostituisci(h, "Versione di prova.", "Versione sperimentale.")
    assert "window.claude" not in h and "fonts.googleapis" not in h
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(h)
    print("ok", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    genera()
