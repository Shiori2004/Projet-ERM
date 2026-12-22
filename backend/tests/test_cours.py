"""Tests des apports du cours ERM : COSO, nouveaux risques, 4T, SCR / RORAC, stress tests, culture, PCA."""

import pytest

from app import create_app
from erm.cours.capital import agreger
from erm.cours.preuves import CONSTATS, CONTROLES, NOTE_MAX, SANS_TEST
from erm.cours.simulateur import leviers_du_plan, perte
from erm.cours.suivi import STATUTS
from erm.perimetres import PERIMETRES


@pytest.fixture
def client():
    return create_app().test_client()


@pytest.mark.parametrize("pid", PERIMETRES)
def test_plus_de_30_risques_et_reporting_couvert(client, pid):
    rs = client.get(f"/api/risques?perimetre={pid}").get_json()
    assert len(rs) > 35
    assert all(r["coso"] in ("strategique", "operationnel", "reporting", "conformite") for r in rs)
    assert all(r["niveau"] in ("entite", "division", "unite", "filiale") for r in rs)
    assert all(r["outil_cours"] for r in rs if r["origine"] == "cours")
    g = client.get(f"/api/coso?perimetre={pid}").get_json()
    rep = next(c for c in g["par_categorie"] if c["code"] == "reporting")
    assert rep["initiaux"] + rep["ajoutes"] >= 2
    assert g["cases_vides_apres"] < g["cases_vides_avant"]
    assert g["nombre_initial"] + g["nombre_ajoutes"] == len(rs)
    assert len(g["opportunites"]) >= 3


def test_codes_vie_communs():
    a = {r["code"]: r["libelle"] for r in PERIMETRES["sanlamallianz"].registre}
    b = {r["code"]: r["libelle"] for r in PERIMETRES["belife-vie"].registre}
    nouveaux = {r["code"] for r in PERIMETRES["belife-vie"].registre if r["origine"] == "cours"}
    for code in nouveaux & set(a):
        assert a[code] == b[code], code


@pytest.mark.parametrize("pid", PERIMETRES)
def test_reponses_4t(client, pid):
    d = client.get(f"/api/reponses?perimetre={pid}").get_json()
    assert sum(d["repartition"].values()) == len(d["risques"])
    for r in d["risques"]:
        assert r["perte_evitee"] >= 0
        if r["zone_nette"] == "appetence" and not r["plan"]:
            assert r["principale"] == "Accepter"


def test_agregation_diversifie():
    assert agreger({"a": 3, "b": 4}, {}) == pytest.approx(5)
    assert agreger({"a": 3, "b": 4}, {("a", "b"): 1.0}) == pytest.approx(7)


@pytest.mark.parametrize("pid", PERIMETRES)
def test_capital_et_stress(client, pid):
    c = client.get(f"/api/capital?perimetre={pid}").get_json()
    assert c["bscr"] < c["somme_modules"]
    assert c["scr"] == pytest.approx(c["bscr"] + c["operationnel"]["valeur"], abs=1)
    assert c["ratio"] == pytest.approx(c["fonds_propres"] / c["scr"], abs=1e-3)
    for m in c["modules"]:
        assert m["valeur"] <= m["somme"]
    assert len(c["stress"]) == 5
    assert {s["zone"] for s in c["stress"]} <= {"appetence", "surveillance", "stress"}
    inds = {i["code"]: i for i in client.get(f"/api/indicateurs?perimetre={pid}").get_json()}
    assert inds["KRI-SCR"]["valeur"] == pytest.approx(c["ratio"], abs=1e-3)
    assert inds["KPI-RORAC"]["valeur"] == pytest.approx(c["rorac"], abs=1e-3)


@pytest.mark.parametrize("pid", PERIMETRES)
def test_culture_et_pca(client, pid):
    d = client.get(f"/api/culture?perimetre={pid}").get_json()
    assert len(d["enquete"]) == 5
    assert {x["pilier"] for x in d["diagnostic"]} == set(d["piliers"])
    codes = {r["code"] for r in PERIMETRES[pid].registre}
    for plan in d["pca"]:
        assert set(plan["risques"]) <= codes and plan["responsable"]


@pytest.mark.parametrize("pid", PERIMETRES)
def test_chaque_limite_franchie_a_un_traitement(client, pid):
    inds = client.get(f"/api/indicateurs?perimetre={pid}").get_json()
    assert len({i["code"] for i in inds}) == len(inds)
    codes = {r["code"] for r in PERIMETRES[pid].registre}
    rouges = {i["code"] for i in inds if i["statut"] == "rouge"}
    # Ni limite franchie sans plan, ni plan orphelin.
    assert rouges == set(PERIMETRES[pid].extra["traitements"])
    for i in inds:
        assert set(i["risques"]) <= codes
        if i["statut"] == "rouge":
            tr = i["traitement"]
            assert tr["responsable"] and tr["echeance"] and tr["instance"] and tr["ecart"] != 0
        if i["statut"] == "a_mesurer":
            assert i["valeur"] is None and i["collecte"]


@pytest.mark.parametrize("pid", PERIMETRES)
def test_chaque_risque_prioritaire_a_un_indicateur(client, pid):
    suivis = {x for i in client.get(f"/api/indicateurs?perimetre={pid}").get_json() for x in i["risques"]}
    prioritaires = {r["code"] for r in client.get(f"/api/risques?perimetre={pid}&prioritaires=1").get_json()}
    assert prioritaires <= suivis


@pytest.mark.parametrize("pid", PERIMETRES)
def test_plan_de_retablissement_ramene_dans_les_limites(client, pid):
    c = client.get(f"/api/capital?perimetre={pid}").get_json()
    p = c["plan"]
    assert p["avant"]["scr"] == c["scr"] and p["etapes"][-1]["apres"]["marge"] == p["mesures"][0]["apres_plan"]
    for m in p["mesures"]:
        assert m["apres_plan"] >= m["limite"] and m["appetence"] > m["limite"]
    assert all(s["marge_plan"] >= 1 for s in c["stress"])
    assert p["pire_perte"] > p["perte_supportable"]  # le plan se justifie : un scénario dépasse la capacité d'absorption
    # L'apport est le minimum (à la centaine de millions près) : sans lui, au moins une limite reste franchie.
    avant = p["etapes"][-2]["apres"]
    assert min(avant["marge"], avant["marge_stress"], avant["ratio_scr"]) < 1


def test_mise_en_reserve_du_resultat_2025(client):
    """129 % de marge : chiffre visé par la compagnie dans son plan d'action."""
    e = client.get("/api/capital").get_json()["plan"]["etapes"][0]
    assert e["apres"]["marge"] == pytest.approx(1.29, abs=2e-3)


def test_simulation_du_vote_sur_le_resultat_2025(client):
    c = client.get("/api/capital").get_json()
    votes = {v["code"]: v for v in c["votes"]}
    assert votes["reserve"]["plan"] == c["plan"] and votes["reserve"]["stress"] == c["stress"]
    apports = [votes[k]["plan"]["apport"] for k in ("reserve", "moitie", "dividende")]
    assert apports == sorted(apports) and apports[0] < apports[2]
    for v in votes.values():
        assert v["reserve"] + v["dividende"] == pytest.approx(1509.2, abs=2)
        assert all(m["apres_plan"] >= m["limite"] for m in v["plan"]["mesures"])
    # Sans mise en réserve, le premier levier est le plafond des dépôts.
    assert "dépôts" in votes["dividende"]["plan"]["etapes"][0]["libelle"]
    for pid in ("belife-vie", "belife-iard"):
        assert client.get(f"/api/capital?perimetre={pid}").get_json()["votes"] == []


@pytest.mark.parametrize("pid", PERIMETRES)
def test_suivi_du_plan_d_action(client, pid):
    rangs = {"appetence": 0, "tolerance": 1, "hors_tolerance": 2}
    risques = {r["code"]: r for r in client.get(f"/api/risques?perimetre={pid}").get_json()}
    for s in client.get(f"/api/strategies?perimetre={pid}").get_json():
        r, c = risques[s["risque"]], s["cible"]
        assert c["criticite"] == c["probabilite"] * c["impact"] <= r["criticite_nette"]
        assert c["probabilite"] <= r["proba_nette"] and c["impact"] <= r["impact_net"]
        if "Accepter" in s["traitement"] or r["zone_nette"] == "appetence":
            assert c["criticite"] == r["criticite_nette"] and s["budget_max"] == 0
        else:
            assert rangs[c["zone"]] == rangs[r["zone_nette"]] - 1 and s["budget_max"] > 0
        assert all(a["statut"] in ("hypothese", "a_faire", "en_cours", "terminee") for a in s["actions"])


def test_statuts_declares_visent_une_action_existante():
    for pid, statuts in STATUTS.items():
        actions = {(s["risque"], k) for s in PERIMETRES[pid].strategies for k in range(len(s["actions"]))}
        assert set(statuts) <= actions
        assert all(x["statut"] in ("a_faire", "en_cours", "terminee") and x.get("preuve") for x in statuts.values())


@pytest.mark.parametrize("pid", PERIMETRES)
def test_preuve_des_controles(client, pid):
    d = client.get(f"/api/controles?perimetre={pid}").get_json()
    risques = {r["code"]: r for r in client.get(f"/api/risques?perimetre={pid}").get_json()}
    assert {l["code"] for l in d["risques"]} == set(risques)
    for l in d["risques"]:
        r = risques[l["code"]]
        assert [t["controle"] for t in l["tests"]] == r["controles"]
        assert r["criticite_nette"] == l["criticite_nette"] <= l["criticite_prudente"] <= r["criticite_brute"]
        assert (l["preuve"] == "etayee") <= (l["criticite_prudente"] == l["criticite_nette"])
        for t in l["tests"]:
            testable = t["nature"] not in SANS_TEST
            assert bool(t["resultat"]) == bool(t["testeur"]) == bool(t["echeance"]) == testable
            assert t["testeur"] != r["proprietaire"]  # personne ne teste ses propres contrôles
            assert t["hypothese"] == (testable and not t["constat"])


def test_controles_classes_et_constats_rattaches():
    """Un contrôle renommé ou ajouté doit garder sa nature et son constat."""
    presents = {pid: {(r["code"], c) for r in p.registre for c in r["controles"]} for pid, p in PERIMETRES.items()}
    assert {c for cles in presents.values() for _, c in cles} == set(CONTROLES)
    for pid, constats in CONSTATS.items():
        assert set(constats) <= presents[pid]
        assert all(CONTROLES[c] not in SANS_TEST and res in NOTE_MAX and fait for (_, c), (res, fait) in constats.items())


@pytest.mark.parametrize("pid", PERIMETRES)
def test_decisions_du_comite(client, pid):
    c = client.get(f"/api/comite?perimetre={pid}").get_json()
    risques = {r["code"]: r for r in client.get(f"/api/risques?perimetre={pid}").get_json()}
    rouges = {i["code"]: i["traitement"] for i in client.get(f"/api/indicateurs?perimetre={pid}").get_json() if i["statut"] == "rouge"}
    ds = c["decisions"]
    assert 3 <= len(ds) <= 5 and {i["code"] for i in c["limites"]} == set(rouges)
    codes = {i["code"] for d in ds for i in d["indicateurs"]}
    assert codes <= set(rouges)  # une décision ne cite que des limites encore franchies
    assert {k for k, t in rouges.items() if t["instance"] == "Conseil d'administration"} <= codes
    vises = {r for d in ds for r in d["risques"]}
    assert vises <= set(risques)
    assert {k for k, r in risques.items() if r["zone_nette"] == "hors_tolerance"} <= vises
    for d in ds:
        assert d["avant"] <= min(rouges[i["code"]]["echeance"] for i in d["indicateurs"])
    assert sum(1 for d in ds if d["montant"]) == 1


@pytest.mark.parametrize("pid", PERIMETRES)
def test_simulateur_redonne_les_stress_tests(client, pid):
    """Avec et sans le plan, chaque scénario prédéfini du simulateur redonne la perte du stress test."""
    c = client.get(f"/api/capital?perimetre={pid}").get_json()
    s = c["simulateur"]
    assert [x["libelle"] for x in s["scenarios"]] == [x["scenario"] for x in c["stress"]]
    for sc, st in zip(s["scenarios"], c["stress"]):
        assert perte(s["chocs"], sc["valeurs"]) == pytest.approx(st["perte"], abs=0.51)
        assert perte(s["chocs_plan"], sc["valeurs"]) == pytest.approx(st["perte_plan"], abs=0.51)
        for choc in s["chocs"]:
            v = sc["valeurs"].get(choc["code"], 0)
            assert 0 <= v <= choc["max"] and v % choc["pas"] == 0
        assert set(sc["valeurs"]) <= {x["code"] for x in s["chocs"]}
    assert leviers_du_plan(pid) and perte(s["chocs"], {}) == 0


def test_simulateur_une_faillite_bancaire_aggrave_les_rachats(client):
    chocs = client.get("/api/capital").get_json()["simulateur"]["chocs"]
    ensemble = perte(chocs, {"rachats": 40, "banque": 50})
    assert ensemble > perte(chocs, {"rachats": 40}) + perte(chocs, {"banque": 50})
