"""Tests des périmètres Belife (vie 2018 et IARD 2025) et de l'encart comparatif vie."""

import pytest

from app import create_app
from erm.perimetres import PERIMETRES

BELIFE = ("belife-vie", "belife-iard")


@pytest.fixture
def client():
    return create_app().test_client()


@pytest.mark.parametrize("pid", PERIMETRES)
def test_registres_codifies(pid):
    p = PERIMETRES[pid]
    codes = [r["code"] for r in p.registre]
    assert len(codes) == len(set(codes))
    for r in p.registre:
        for cle in ("proba_brute", "impact_brut", "proba_nette", "impact_net"):
            assert 1 <= r[cle] <= 5, (pid, r["code"], cle)
        assert r["proba_nette"] * r["impact_net"] <= r["proba_brute"] * r["impact_brut"], (pid, r["code"])
        assert r["famille"] in p.familles and r["code"][:2] == r["famille"]
        assert r["donnee"] and r["proprietaire"]
    assert {r["famille"] for r in p.registre} == set(p.familles)


@pytest.mark.parametrize("pid", PERIMETRES)
def test_toutes_les_pages_par_perimetre(client, pid):
    for e in ("synthese", "contexte", "sources", "referentiel", "risques", "cartes/brute", "cartes/nette",
              "strategies", "indicateurs", "comparaison", "gouvernance", "finances"):
        assert client.get(f"/api/{e}?perimetre={pid}").status_code == 200, e


@pytest.mark.parametrize("pid", PERIMETRES)
def test_strategies_et_limites(client, pid):
    q = f"?perimetre={pid}"
    prioritaires = {r["code"] for r in client.get(f"/api/risques{q}&prioritaires=1").get_json()}
    strategies = client.get(f"/api/strategies{q}").get_json()
    assert prioritaires <= {s["risque"] for s in strategies}
    for s in strategies:
        assert all(a["responsable"] and a["echeance"] for a in s["actions"])
    gouv = client.get(f"/api/gouvernance{q}").get_json()
    assert gouv["limites"] and len(gouv["gouvernance"]["trois_lignes"]) == 3


def test_perimetre_inconnu(client):
    assert client.get("/api/risques?perimetre=axa").status_code == 404
    liste = client.get("/api/perimetres").get_json()
    assert [c["id"] for c in liste["compagnies"]] == ["sanlamallianz", "belife"]


def test_kri_belife_iard(client):
    inds = {i["code"]: i for i in client.get("/api/indicateurs?perimetre=belife-iard").get_json()}
    assert inds["KRI01"]["valeur"] == pytest.approx(2350.1 / 1923.7, abs=1e-3)
    assert inds["KRI05"]["valeur"] == pytest.approx(0.450, abs=1e-3) and inds["KRI05"]["statut"] == "rouge"
    assert inds["KRI07"]["valeur"] == pytest.approx(0.470, abs=1e-3) and inds["KRI07"]["statut"] == "rouge"
    assert inds["KRI04"]["valeur"] == pytest.approx(3889.4 / 4447.6, abs=1e-3)


def test_kri_belife_vie_et_avertissement(client):
    inds = {i["code"]: i for i in client.get("/api/indicateurs?perimetre=belife-vie").get_json()}
    assert inds["KRI01"]["valeur"] == pytest.approx(6479.4 / 1238.4, abs=1e-3)
    assert inds["KRI05"]["valeur"] == pytest.approx(11875.7 / 30462.2, abs=1e-3)
    s = client.get("/api/synthese?perimetre=belife-vie").get_json()
    assert s["exercice"] == 2018 and "2018" in s["perimetre"]["avertissement"]


def test_comparaison_vie_limitee_aux_risques_communs(client):
    c = client.get("/api/comparaison-vie").get_json()
    codes = {r["code"] for r in c["risques"]}
    assert codes and all(r["famille"] in ("TV", "FI", "OP", "CO", "RP", "ST", "IM") for r in c["risques"])
    assert not codes & {r["code"] for r in PERIMETRES["belife-iard"].registre if r["famille"] == "TN"}
    assert {"KRI01", "KRI02", "KRI03"} <= {k["code"] for k in c["kri"]}
    for k in c["kri"]:
        assert set(k) >= {"sanlamallianz", "belife-vie"}
    assert "2018" in c["avertissement"]
