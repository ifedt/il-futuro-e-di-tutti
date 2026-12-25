#!/usr/bin/env python3
"""Controllo dell'IBAN dell'associazione sul sito.

Per ogni pagina:
  - cerca TUTTI gli IBAN di qualsiasi paese, nel testo e negli attributi (come quello che il pulsante «Copia IBAN» copia)
    (controllo a cifre di controllo; tra i caratteri possono esserci spazi, trattini, punti, tag HTML e caratteri
    invisibili, anche piu' d'uno) e segnala ogni IBAN diverso da quello atteso;
  - se la pagina mostra un IBAN, o e' una pagina con il riquadro dell'IBAN (id «iban-val»), deve mostrare quello atteso:
    altrimenti e' un'anomalia (IBAN tolto, spezzato o sostituito);
  - nelle pagine .html l'IBAN atteso deve stare nel testo visibile: se c'e' solo in parti nascoste (attributo «hidden»,
    display:none, visibility:hidden, commenti, script, style, template, noscript, attributi) e' un'anomalia.
In piu':
  - IBAN_PAGINE_MINIME (facoltativa): numero minimo di pagine .html che devono mostrare l'IBAN atteso, nel repository
    e, con --live, online. Va aggiornato quando si aggiungono pagine;
  - IMPRONTE_ATTESE (facoltativa): righe «sha256  percorso» di ogni file .js e di ogni <script> in linea delle pagine con
    IBAN, come stampate da --impronte. Ogni file cambiato, nuovo o mancante e' un'anomalia; con --live si confrontano
    anche i .js scaricati dal sito. Dopo una modifica voluta ai programmi l'elenco va rigenerato.
Con --live legge anche le pagine pubblicate. Senza pagine controllate il risultato e' un errore.
I valori attesi (IBAN_ATTESO, IMPRONTE_ATTESE) vanno tenuti FUORI da questo repository (segreti del controllo programmato):
chi puo' modificare il sito puo' modificare anche un file qui dentro.
Limiti rimasti (questo controllo NON vede):
  - un IBAN disegnato in un'immagine (il minimo di pagine si accorge solo se il testo vero sparisce) o scritto con lettere
    di altri alfabeti che somigliano a quelle latine;
  - gli script di terzi caricati da altri siti, e i gestori scritti negli attributi (onclick, onload...): non hanno impronta;
  - testo nascosto o aggiunto con i fogli di stile (classi CSS, opacita', posizione fuori schermo, «content»);
  - un IBAN falso scritto con altri separatori (barre, trattini bassi, virgole) o ricomposto da pezzi in ordine diverso;
  - chi puo' cambiare il workflow o questo script puo' spegnere il controllo.
Uso:  IBAN_ATTESO=IT.... python tools/verifica_iban.py [--live]
      python tools/verifica_iban.py --impronte
Esito: 0 tutto bene, 1 anomalie, 2 valore atteso mancante o non valido.
"""
import hashlib
import html
import os
import re
import sys
import unicodedata
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

LUNGHEZZE = {"AD": 24, "AT": 20, "BE": 16, "BG": 22, "CH": 21, "CY": 28, "CZ": 24, "DE": 22, "DK": 18, "EE": 20, "ES": 24,
             "FI": 18, "FR": 27, "GB": 22, "GI": 23, "GR": 27, "HR": 21, "HU": 28, "IE": 22, "IS": 26, "IT": 27, "LI": 21,
             "LT": 20, "LU": 20, "LV": 21, "MC": 27, "MT": 31, "NL": 18, "NO": 15, "PL": 28, "PT": 25, "RO": 24, "SE": 24,
             "SI": 19, "SK": 24, "SM": 27, "VA": 22}
SEPARATORI = r"[\s\-.·\u2010-\u2015\u2212]*"  # spazi (anche non separabili, a capo), trattini e punti, quanti che siano
# La ricerca in avanti (?=...) prova ogni punto di partenza: un candidato non valido non «mangia» l'IBAN che lo segue.
CANDIDATO = re.compile(r"(?<![A-Z0-9])(?=([A-Z]%s[A-Z](?:%s\d){2}(?:%s[A-Z0-9]){11,30}))" % ((SEPARATORI,) * 3))
RIQUADRO = "IBAN-VAL"                      # id del riquadro dell'IBAN nelle pagine di donazione (normalizzato in maiuscolo)
SOLO_TESTO = (".js", ".json", ".md", ".txt")
ROOT = Path(__file__).resolve().parent.parent
EXT = {".html", ".js", ".json", ".md", ".txt"}
SALTA = {".git", "node_modules", "_next", "tools", "tests", ".github"}
BASE = "https://ilfuturoeditutti.it/"
# elementi il cui contenuto non si vede nella pagina; VUOTI = elementi senza chiusura
NON_VISIBILI = {"script", "style", "template", "noscript", "title", "iframe"}
VUOTI = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "param"}
STILE_NASCOSTO = re.compile(r"(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*(?:hidden|collapse))\s*(?:!\s*important\s*)?(?=;|$)")


def iban_valido(s: str) -> bool:
    s = s.upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", s) or LUNGHEZZE.get(s[:2]) != len(s):
        return False
    n = "".join(str(int(c, 36)) for c in s[4:] + s[:4])
    return int(n) % 97 == 1


class Pagina(HTMLParser):
    """Separa il testo di una pagina: tutto, solo quello visibile, valori degli attributi, script in linea."""

    def __init__(self, testo: str):
        super().__init__(convert_charrefs=True)
        self.aperti = []                 # (nome, nascosto) degli elementi non ancora chiusi
        self.testo, self.visibile, self.attributi, self.script = [], [], [], []
        self.in_script = None
        self.feed(testo)
        self.close()

    def _nascosto(self) -> bool:
        return bool(self.aperti) and self.aperti[-1][1]

    def handle_starttag(self, tag, attrs):
        valori = {}
        for nome, valore in attrs:
            valori.setdefault(nome, valore or "")       # come il browser: vale il primo attributo ripetuto
            self.attributi.append(valore or "")
        if tag == "script" and "src" not in valori:
            self.in_script = []
        if tag not in VUOTI:
            stile = re.sub(r"/\*.*?\*/", "", valori.get("style", ""), flags=re.S).lower()
            nascosto = (self._nascosto() or tag in NON_VISIBILI or "hidden" in valori or bool(STILE_NASCOSTO.search(stile))
                        or (tag == "dialog" and "open" not in valori))
            self.aperti.append((tag, nascosto))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if any(n in ("svg", "math") for n, _ in self.aperti):     # solo li' «<x />» chiude davvero; in HTML <div /> resta aperto
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "script" and self.in_script is not None:
            self.script.append("".join(self.in_script))
            self.in_script = None
        for i in range(len(self.aperti) - 1, -1, -1):
            if self.aperti[i][0] == tag:
                del self.aperti[i:]
                break

    def handle_data(self, data):
        if self.in_script is not None:
            self.in_script.append(data)
        self.testo.append(data)
        if not self._nascosto():
            self.visibile.append(data)


def pulisci(testo: str) -> str:
    """Toglie i caratteri invisibili (categoria «Cf»: U+200B-U+200D, U+2060, U+FEFF, trattino morbido U+00AD...)."""
    t = unicodedata.normalize("NFKC", testo)          # cifre e lettere «larghe» o compatibili diventano quelle normali
    return "".join(c for c in t if unicodedata.category(c) != "Cf" and c not in "\u034f\ufe0e\ufe0f").upper()


def normalizza(testo: str) -> str:
    """Testo senza tag + valori degli attributi (es. data-copy del pulsante «Copia IBAN»), separati da spazi."""
    attributi = " ".join(a or b for a, b in re.findall(r'=\s*"([^"]*)"|=\s*\'([^\']*)\'', testo))
    return pulisci(html.unescape(re.sub(r"<[^>]+>", " ", testo) + " \n " + attributi))


def cerca(normale: str) -> set:
    out = set()
    for m in CANDIDATO.finditer(normale):
        pulito = re.sub(SEPARATORI[:-1] + "+", "", m.group(1))
        L = LUNGHEZZE.get(pulito[:2])
        if L and len(pulito) >= L and iban_valido(pulito[:L]):
            out.add(pulito[:L])
    return out


def ibans_in(testo: str, pagina_html: bool = True) -> set:
    out = cerca(normalizza(testo))
    if pagina_html:             # lettura come il browser: attributi senza virgolette, «>» dentro un attributo, ecc.
        p = Pagina(testo)
        out |= cerca(pulisci(" ".join(p.testo))) | cerca(pulisci(" | ".join(p.attributi)))
    return out


def esamina(testo: str, atteso: str, pagina_html: bool = True):
    """Ritorna (pertinente, anomalie): la pagina e' pertinente se mostra un IBAN o ha il riquadro dell'IBAN."""
    trovati = ibans_in(testo, pagina_html)
    pertinente = bool(trovati) or (pagina_html and RIQUADRO in testo.upper())
    anomalie = [f"IBAN diverso: {x}" for x in sorted(trovati - {atteso})]
    if pertinente and atteso not in trovati:
        anomalie.append("IBAN atteso assente")
    elif pertinente and pagina_html and not mostra(testo, atteso):
        anomalie.append("IBAN atteso solo in parti nascoste")
    return pertinente, anomalie


def mostra(testo: str, atteso: str) -> bool:
    """L'IBAN atteso si legge nel testo visibile della pagina."""
    return atteso in cerca(pulisci(" ".join(Pagina(testo).visibile)))


def pagine_locali() -> dict:
    out = {}
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_file() and p.suffix in EXT and not (set(rel.parts) & SALTA):
            try:
                out[rel.as_posix()] = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
    return out


def scarica(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "controllo-iban"}), timeout=20) as r:
        return r.read()


def pagine_live(rels, base=BASE) -> dict:
    out = {}
    for rel in rels:
        url = base + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        try:
            out[url] = scarica(url).decode("utf-8", "ignore")
        except Exception as e:
            out[url] = f"@@ERRORE {type(e).__name__}"
    return out


def controlla(pagine: dict, atteso: str) -> tuple:
    """Ritorna (pagine_pertinenti, {pagina: [anomalie]})."""
    male, pertinenti = {}, 0
    for nome, testo in pagine.items():
        if testo.startswith("@@ERRORE"):
            male[nome] = [testo[2:]]
            pertinenti += 1
            continue
        pert, an = esamina(testo, atteso, not nome.endswith(SOLO_TESTO))
        pertinenti += pert
        if an:
            male[nome] = an
    return pertinenti, male


def impronta(dati: bytes) -> str:
    return hashlib.sha256(dati.replace(b"\r\n", b"\n")).hexdigest()      # uguale su Windows e su Linux


def impronte_locali(pagine: dict) -> dict:
    """{percorso: sha256} dei file .js del sito e degli <script> in linea (percorso#n) delle pagine con IBAN."""
    out = {}
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        if p.is_file() and p.suffix.lower() == ".js" and not (set(rel.parts) & SALTA):
            out[rel.as_posix()] = impronta(p.read_bytes())
    for nome, testo in pagine.items():
        if nome.endswith(".html") and (RIQUADRO in testo.upper() or ibans_in(testo)):
            for n, blocco in enumerate(Pagina(testo).script, 1):
                out[f"{nome}#{n}"] = impronta(blocco.encode("utf-8"))
    return dict(sorted(out.items()))


def leggi_impronte(testo: str) -> dict:
    out = {}
    for riga in testo.splitlines():
        if not riga.strip():
            continue
        m = re.fullmatch(r"\s*([0-9a-fA-F]{64})\s+(.+?)\s*", riga)
        if not m:
            raise ValueError("riga non valida")
        out[m.group(2)] = m.group(1).lower()
    return out


def confronta_impronte(attese: dict, trovate: dict) -> list:
    return ([f"cambiato: {k}" for k in sorted(attese.keys() & trovate.keys()) if attese[k] != trovate[k]]
            + [f"nuovo: {k}" for k in sorted(trovate.keys() - attese.keys())]
            + [f"mancante: {k}" for k in sorted(attese.keys() - trovate.keys())])


def confronta_online(attese: dict, base=BASE) -> list:
    out = []
    for rel in sorted(k for k in attese if k.lower().endswith(".js")):
        try:
            if impronta(scarica(base + rel)) != attese[rel]:
                out.append(f"cambiato online: {rel}")
        except Exception as e:
            out.append(f"non scaricato: {rel} ({type(e).__name__})")
    return out


def main(argv) -> int:
    if "--impronte" in argv:
        for percorso, sha in impronte_locali(pagine_locali()).items():
            print(f"{sha}  {percorso}")
        return 0
    atteso = os.environ.get("IBAN_ATTESO", "").replace(" ", "").upper()
    if not iban_valido(atteso):
        print("IBAN_ATTESO mancante o non valido.")
        return 2
    try:
        minime = int(os.environ.get("IBAN_PAGINE_MINIME", "").strip() or 0)
    except ValueError:
        print("IBAN_PAGINE_MINIME non e' un numero.")
        return 2
    try:
        attese = leggi_impronte(os.environ.get("IMPRONTE_ATTESE", ""))
    except ValueError:
        print("IMPRONTE_ATTESE non valida: servono righe «sha256  percorso» come quelle di --impronte.")
        return 2
    locali = pagine_locali()
    pertinenti, male = controlla(locali, atteso)

    def conta_minimo(pagine, dove):
        buone = sum(mostra(t, atteso) for t in pagine)
        if buone < minime:
            male[f"sito ({dove})"] = [f"solo {buone} pagine {dove} mostrano l'IBAN atteso, ne servono almeno {minime}"]

    conta_minimo([t for n, t in locali.items() if n.endswith(".html")], "locali")
    if "--live" in argv:
        rels = [n for n, t in locali.items() if n.endswith(".html") and esamina(t, atteso)[0]]
        online = pagine_live(rels)
        p2, m2 = controlla(online, atteso)
        pertinenti += p2
        male.update(m2)
        conta_minimo([t for t in online.values() if not t.startswith("@@ERRORE")], "online")
    if attese:
        differenze = confronta_impronte(attese, impronte_locali(locali))
        if "--live" in argv:
            differenze += confronta_online(attese)
        if differenze:
            male["impronte dei programmi"] = differenze
    else:
        print("Avviso: impronte non controllate (IMPRONTE_ATTESE non impostata).")
    for k, v in male.items():
        print(f"ANOMALIA in {k}: {v}")
    if pertinenti == 0:
        print("Nessuna pagina con IBAN controllata: errore.")
        return 1
    print(f"{pertinenti} pagine con IBAN controllate; {len(male)} anomalie.")
    return 1 if male else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
