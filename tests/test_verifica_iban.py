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
