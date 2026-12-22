import pytest

from app import create_app
from erm.calculs import zone
from erm.perimetres import PERIMETRES

REGISTRE = PERIMETRES["sanlamallianz"].registre


@pytest.fixture
def client():
    return create_app().test_client()


def test_registre_codifie_et_complet():
    codes = [r["code"] for r in REGISTRE]
    assert len(codes) == len(set(codes))
    for r in REGISTRE:
        for cle in ("proba_brute", "impact_brut", "proba_nette", "impact_net"):
            assert 1 <= r[cle] <= 5, (r["code"], cle)
        assert r["proba_nette"] * r["impact_net"] <= r["proba_brute"] * r["impact_brut"], r["code"]
        assert r["code"][:2] == r["famille"]


def test_zones():
    assert zone(6) == "appetence"
    assert zone(12) == "tolerance"
    assert zone(15) == "hors_tolerance"


def test_toutes_les_familles_couvertes(client):
    familles = {r["famille"] for r in client.get("/api/risques").get_json()}
    assert familles == {"TV", "FI", "OP", "CO", "RP", "ST", "IM"}


def test_chaque_risque_prioritaire_a_une_strategie(client):
    prioritaires = {r["code"] for r in client.get("/api/risques?prioritaires=1").get_json()}
    strategies = {s["risque"] for s in client.get("/api/strategies").get_json()}
    assert prioritaires <= strategies
    for s in client.get("/api/strategies").get_json():
        for a in s["actions"]:
            assert a["responsable"] and a["echeance"]


def test_cartes(client):
    for t in ("brute", "nette"):
        cellules = client.get(f"/api/cartes/{t}").get_json()
        assert len(cellules) == 25
        assert sum(len(c["risques"]) for c in cellules) == len(REGISTRE)
    assert client.get("/api/cartes/autre").status_code == 404


def test_indicateurs_calcules(client):
    inds = {i["code"]: i for i in client.get("/api/indicateurs").get_json()}
    assert inds["KRI01"]["valeur"] == pytest.approx(8272.5 / 7584.8, abs=1e-3)
    assert inds["KRI01"]["statut"] == "orange"
    assert inds["KRI02"]["valeur"] == pytest.approx(1.084, abs=1e-3)
    for i in inds.values():
        assert i["formule"] and i["frequence"] and i["statut"] in ("vert", "orange", "rouge", "a_mesurer")


def test_detail_et_synthese(client):
    r = client.get("/api/risques/fi01").get_json()
    assert r["criticite_brute"] == 15 and r["strategie"] is not None
    assert client.get("/api/risques/XX99").status_code == 404
    s = client.get("/api/synthese").get_json()
    tuiles = {t.get("cle"): t for t in s["chiffres_cles"]}
    assert tuiles["taux_solvabilite"]["valeur"] == pytest.approx(1.0907, abs=1e-3)


def test_comparaison(client):
    c = client.get("/api/comparaison").get_json()
    assert c["criticite_moyenne_nette"] < c["criticite_moyenne_brute"]
    assert sum(c["zones_brutes"].values()) == sum(c["zones_nettes"].values()) == len(REGISTRE)


def test_sources(client):
    d = client.get("/api/sources").get_json()
    assert all(a["source"]["titre"] for a in d["actualites"])
    assert any(s["url"] for s in d["sources"])
