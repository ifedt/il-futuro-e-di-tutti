import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import verifica_iban as v  # noqa: E402

OK = "IT53V3688801600100000106350"
ESTERI = ["DE89370400440532013000", "FR1420041010050500013M02606", "GB82WEST12345698765432", "IT60X0542811101000000123456"]


def pagina(iban, extra=""):
    return f"<html><body><p id='iban-val'>{iban}</p>{extra}</body></html>"


def test_iban_giusto_con_vari_aspetti_non_da_anomalie():
    for forma in [OK, "IT53 V368 8801 6001 0000 0106 350", "IT53&nbsp;V368&nbsp;8801&nbsp;6001&nbsp;0000&nbsp;0106&nbsp;350",
                  "IT53<span>V3688801600100000106350</span>", "it53v3688801600100000106350", "IT53-V368-8801-6001-0000-0106-350"]:
        assert v.esamina(pagina(forma), OK) == (True, []), forma


def test_iban_estero_o_italiano_diverso_e_segnalato_anche_da_solo():
    for x in ESTERI:
        pert, an = v.esamina(pagina(x), OK)
        assert pert and any("diverso" in a for a in an) and "IBAN atteso assente" in an, x


def test_iban_diverso_accanto_a_quello_giusto_e_segnalato():
    pert, an = v.esamina(pagina(OK, "<p>DE89 3704 0044 0532 0130 00</p>"), OK)
    assert an == ["IBAN diverso: DE89370400440532013000"]


def test_iban_tolto_o_cambiato_con_testo_nel_riquadro_e_segnalato():
    assert v.esamina(pagina("scrivici per l'IBAN"), OK) == (True, ["IBAN atteso assente"])
    assert v.esamina(pagina("IT53V36888016001000001063"), OK)[1] == ["IBAN atteso assente"]      # troncato: non vale


def test_numeri_che_non_sono_iban_non_danno_falsi_allarmi():
    assert v.esamina("<p>Codice DS-92AF0BF4879C, tel. 0382 123456, CF 93018390182</p>", OK) == (False, [])
    assert v.esamina("<p>IT53V3688801600100000106351</p>", OK)[0] is False       # cifre di controllo sbagliate


def test_pagine_senza_iban_non_contano_e_la_parola_da_sola_neppure():
    assert v.esamina("<p>conto, libretto o carta con IBAN</p>", OK) == (False, [])
    assert v.esamina("var x='iban-val'", OK, pagina_html=False) == (False, [])


def test_atteso_non_valido_e_nessuna_pagina_sono_errori(monkeypatch):
    monkeypatch.setenv("IBAN_ATTESO", "IT00X0000000000000000000000")
    assert v.main([]) == 2
    monkeypatch.setenv("IBAN_ATTESO", OK)
    monkeypatch.setattr(v, "pagine_locali", lambda: {"a.html": "<p>niente</p>"})
    assert v.main([]) == 1


def test_il_sito_com_e_oggi_e_pulito():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "verifica_iban.py")], env={"IBAN_ATTESO": OK, "PATH": ""}, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_iban_cambiato_solo_nel_pulsante_copia_e_segnalato():
    html_ko = f"<p id='iban-val'>IT53 V368 8801 6001 0000 0106 350</p><button data-copy=\"DE89370400440532013000\">Copia IBAN</button>"
    assert v.esamina(html_ko, OK)[1] == ["IBAN diverso: DE89370400440532013000"]
    html_ok = f"<p id='iban-val'>IT53 V368 8801 6001 0000 0106 350</p><button data-copy='{OK}'>Copia IBAN</button>"
    assert v.esamina(html_ok, OK) == (True, [])


# --- Aggiramenti chiusi: separatori e caratteri invisibili -----------------------------------------------------------

FALSO = "LT121000011101001000"


def nascosto_e_falso(forma):
    return pagina(forma, f"<span hidden>{OK}</span>")


def falso_segnalato(testo):
    return f"IBAN diverso: {FALSO}" in v.esamina(testo, OK)[1]


def test_falso_con_piu_separatori_tra_i_gruppi_e_segnalato():
    for forma in ["LT12  1000  0111  0100  1000", "LT12 - 1000 .. 0111 -- 0100 . 1000", "LT12\n      1000\t0111\n0100 1000",
                  "LT12<span> </span> 1000 <b> 0111 </b> 0100 <!-- x --> 1000", "L T 1 2  1 0 0 0  0 1 1 1  0 1 0 0  1 0 0 0"]:
        assert falso_segnalato(nascosto_e_falso(forma)), forma


def test_falso_con_caratteri_invisibili_e_segnalato():
    for c in ["\u200b", "\u200c", "\u200d", "\u2060", "\ufeff", "\u00ad", "\u200e", "&shy;", "&#8203;", "&zwnj;"]:
        forma = c.join(["LT12", "1000", "0111", "0100", "1000"])
        assert falso_segnalato(nascosto_e_falso(forma)), ascii(c)


def test_falso_dopo_un_candidato_non_valido_e_segnalato():
    assert falso_segnalato(pagina(OK, f"<p>AB12 {FALSO}</p>"))


def test_falso_spezzato_da_un_tag_con_maggiore_nell_attributo_e_segnalato():
    assert falso_segnalato(pagina(OK, '<p>LT12<span title="a>b">1000</span>011101001000</p>'))


def test_falso_in_un_attributo_senza_virgolette_e_segnalato():
    assert falso_segnalato(pagina(OK, f"<button data-copy={FALSO}>Copia IBAN</button>"))


# --- Aggiramenti chiusi: IBAN atteso solo in parti nascoste ----------------------------------------------------------

SOLO_NASCOSTO = "IBAN atteso solo in parti nascoste"


def test_iban_atteso_solo_in_parti_nascoste_e_segnalato():
    for blocco in [f"<span hidden>{OK}</span>", f'<div style="color:red; DISPLAY : none !important"><b>{OK}</b></div>',
                   f"<div style='visibility:hidden'><p>{OK}</p></div>", f"<!-- {OK} -->", f"<script>var a='{OK}'</script>",
                   f"<style>/* {OK} */</style>", f"<template><p>{OK}</p></template>", f"<noscript>{OK}</noscript>",
                   f"<div hidden><br><div>x</div>{OK}</div>", f"<div hidden/>{OK}", f"<button data-copy='{OK}'>Copia</button>"]:
        pert, an = v.esamina(pagina("scrivici", blocco), OK)
        assert an == [SOLO_NASCOSTO] or (blocco.startswith("<!--") and an == ["IBAN atteso assente"]), (blocco, an)


def test_iban_atteso_visibile_accanto_a_parti_nascoste_va_bene():
    extra = f"<div hidden><br><img src=a></div><p style='display:block'>{OK}</p><svg><path style='display:none'/></svg><span hidden>{OK}</span>"
    assert v.esamina(pagina("qui sotto", extra), OK) == (True, [])
    assert v.esamina(pagina(OK, "<svg><path hidden /></svg>"), OK) == (True, [])


# --- Aggiramenti chiusi: numero minimo di pagine ---------------------------------------------------------------------

def sito(monkeypatch, tmp_path, file, **env):
    for nome, testo in file.items():
        p = tmp_path / nome
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(testo.encode("utf-8"))
    monkeypatch.setattr(v, "ROOT", tmp_path)
    monkeypatch.setenv("IBAN_ATTESO", OK)
    for k in ("IBAN_PAGINE_MINIME", "IMPRONTE_ATTESE"):
        monkeypatch.delenv(k, raising=False)
    for k, val in env.items():
        monkeypatch.setenv(k, val)


SPARITA = "<html><body><p id='conto'><img src='iban.png'></p></body></html>"


def test_pagine_con_iban_sotto_il_minimo_sono_un_anomalia(monkeypatch, tmp_path, capsys):
    sito(monkeypatch, tmp_path, {"a.html": pagina(OK), "b.html": SPARITA, "c.md": OK}, IBAN_PAGINE_MINIME="2")
    assert v.main([]) == 1
    assert "1 pagine locali" in capsys.readouterr().out
    monkeypatch.setenv("IBAN_PAGINE_MINIME", "1")
    assert v.main([]) == 0


def test_minimo_non_numerico_e_un_errore(monkeypatch, tmp_path):
    sito(monkeypatch, tmp_path, {"a.html": pagina(OK)}, IBAN_PAGINE_MINIME="tante")
    assert v.main([]) == 2


def test_pagine_online_sotto_il_minimo_sono_un_anomalia(monkeypatch, tmp_path, capsys):
    sito(monkeypatch, tmp_path, {"a.html": pagina(OK), "b.html": pagina(OK)}, IBAN_PAGINE_MINIME="2")
    monkeypatch.setattr(v, "pagine_live", lambda rels: {"https://x/a": pagina(OK), "https://x/b": SPARITA})
    assert v.main(["--live"]) == 1
    assert "1 pagine online" in capsys.readouterr().out


# --- Aggiramenti chiusi: impronte dei file di programma --------------------------------------------------------------

SITO_JS = {"a.html": pagina(OK, "<script src='/s.js'></script><script>var x=1;</script>"), "s.js": "var a=1;\n",
           "js/altro.js": "var b=2;\n", "tools/t.js": "no", "b.html": "<script>nulla()</script>"}


def impronte(monkeypatch, tmp_path, capsys):
    sito(monkeypatch, tmp_path, SITO_JS)
    assert v.main(["--impronte"]) == 0
    return capsys.readouterr().out


def test_impronte_elenca_js_e_script_in_linea_in_ordine(monkeypatch, tmp_path, capsys):
    righe = impronte(monkeypatch, tmp_path, capsys).splitlines()
    assert [r.split("  ")[1] for r in righe] == ["a.html#1", "js/altro.js", "s.js"]
    assert righe[2].split("  ")[0] == hashlib.sha256(b"var a=1;\n").hexdigest()


def test_impronte_senza_iban_atteso_e_con_fine_riga_di_windows(monkeypatch, tmp_path, capsys):
    prima = impronte(monkeypatch, tmp_path, capsys)
    (tmp_path / "s.js").write_bytes(b"var a=1;\r\n")
    monkeypatch.delenv("IBAN_ATTESO")
    assert v.main(["--impronte"]) == 0
    assert capsys.readouterr().out == prima


def test_senza_impronte_attese_avvisa_ma_non_fallisce(monkeypatch, tmp_path, capsys):
    sito(monkeypatch, tmp_path, SITO_JS, IMPRONTE_ATTESE="")
    assert v.main([]) == 0
    assert "impronte non controllate" in capsys.readouterr().out


def test_impronte_uguali_vanno_bene_e_ogni_differenza_e_segnalata(monkeypatch, tmp_path, capsys):
    attese = impronte(monkeypatch, tmp_path, capsys)
    monkeypatch.setenv("IMPRONTE_ATTESE", attese)
    assert v.main([]) == 0
    capsys.readouterr()
    (tmp_path / "s.js").write_bytes(b"document.getElementById('iban-val').textContent=['LT12','1000'].join('')")
    (tmp_path / "nuovo.js").write_bytes(b"x()")
    (tmp_path / "js/altro.js").unlink()
    (tmp_path / "a.html").write_text(SITO_JS["a.html"].replace("var x=1;", "var x=2;"), encoding="utf-8")
    assert v.main([]) == 1
    out = capsys.readouterr().out
    for atteso in ["cambiato: s.js", "nuovo: nuovo.js", "mancante: js/altro.js", "cambiato: a.html#1"]:
        assert atteso in out, atteso


def test_impronte_attese_scritte_male_sono_un_errore(monkeypatch, tmp_path):
    sito(monkeypatch, tmp_path, SITO_JS, IMPRONTE_ATTESE="s.js abc")
    assert v.main([]) == 2


def test_live_confronta_i_js_scaricati(monkeypatch, tmp_path, capsys):
    attese = impronte(monkeypatch, tmp_path, capsys)
    monkeypatch.setenv("IMPRONTE_ATTESE", attese)
    monkeypatch.setattr(v, "pagine_live", lambda rels: {"https://x/a": SITO_JS["a.html"]})
    online = {"s.js": b"var a=1;\n", "js/altro.js": b"var b=2;\n"}
    monkeypatch.setattr(v, "scarica", lambda url: online[url.split(".it/", 1)[1]], raising=False)
    assert v.main(["--live"]) == 0
    online["s.js"] = b"riscrivi()"
    del online["js/altro.js"]
    capsys.readouterr()
    assert v.main(["--live"]) == 1
    out = capsys.readouterr().out
    assert "cambiato online: s.js" in out and "non scaricato: js/altro.js" in out
