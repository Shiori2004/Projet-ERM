"""Apports du cours ERM (ENSPY, M2 Actuariat) appliqués aux trois périmètres.

``enrichir(p)`` complète un périmètre :
- registre : classement COSO (catégorie d'objectifs, niveau de l'organisation) et risques ajoutés grâce au
  cube COSO, aux taxonomies, à la décomposition biométrique et au risque lié aux personnes ;
- famille « RP · Reporting » (catégorie COSO absente du registre initial) ;
- stratégies et limites des nouveaux risques prioritaires ;
- indicateurs d'appétence du cours : ratio de solvabilité (SCR simplifié) et RORAC ;
- indicateurs des risques prioritaires non couverts et traitement des limites franchies (``depassements.py``).

Les autres apports (4T, capital et stress tests, culture du risque, PCA, opportunités) sont calculés à la demande
par l'API à partir du périmètre enrichi.
"""

from . import capital as cap
from . import complements, culture, depassements
from .simulateur import simulateur
from .nouveaux_risques import AJOUTS, COSO_INITIAL

FAMILLE_REPORTING = ("RP", "Reporting")


def _familles(familles):
    out = {}
    for k, v in familles.items():
        out[k] = v
        if k == "CO":
            out[FAMILLE_REPORTING[0]] = FAMILLE_REPORTING[1]
    out.setdefault(*FAMILLE_REPORTING)
    return out


def _indicateurs(p, c):
    return [
        {"code": "KRI-SCR", "type": "KRI", "nom": "Ratio de solvabilité (SCR simplifié)",
         "formule": "Fonds propres éligibles / SCR (formule standard simplifiée, VaR 99,5 % à un an)", "unite": "%",
         "frequence": "Trimestrielle", "valeur": c["ratio"], "sens": "plancher", "alerte": 1.5, "limite": 1.0,
         "risques": ["FI01"], "objectif": "OS2", "origine": "cours"},
        {"code": "KPI-RORAC", "type": "KPI", "nom": "RORAC (rentabilité du capital consommé)",
         "formule": "Résultat net / SCR", "unite": "%", "frequence": "Annuelle", "valeur": c["rorac"],
         "sens": "plancher", "alerte": 0.10, "limite": 0.0, "risques": ["FI01"], "objectif": "OS2", "origine": "cours"},
    ]


def seuils_marge(p):
    kri = next(d for d in p.definitions_indicateurs if d["code"] == "KRI01")
    return kri["alerte"], kri["limite"]


def enrichir(p):
    coso = COSO_INITIAL[p.id]
    initial = [{**r, "origine": "initial", "outil_cours": None, "coso": coso[r["code"]][0], "niveau": coso[r["code"]][1]}
               for r in p.registre]
    p.registre = initial + [dict(r) for r in AJOUTS[p.id]]
    p.familles = _familles(p.familles)
    p.strategies = list(p.strategies) + complements.STRATEGIES[p.id]
    p.limites = list(p.limites) + complements.LIMITES[p.id]
    c = cap.capital(p.id, seuils_marge(p))
    p.definitions_indicateurs = list(p.definitions_indicateurs) + depassements.AJOUTS[p.id] + _indicateurs(p, c)
    p.extra["traitements"] = depassements.traitements(p.id, c)
    p.extra["nombre_initial"] = len(initial)
    return p


def grille_coso(p, evalues):
    """Matrice catégories d'objectifs × niveaux de l'organisation, avant et après les ajouts du cours."""
    niveaux = culture.NIVEAUX[p.id]
    cellules = []
    for cat in culture.CATEGORIES_COSO:
        for niv in niveaux:
            rs = [r for r in evalues if r["coso"] == cat["code"] and r["niveau"] == niv["code"]]
            cellules.append({"categorie": cat["code"], "niveau": niv["code"],
                             "initiaux": [r["code"] for r in rs if r["origine"] == "initial"],
                             "ajoutes": [r["code"] for r in rs if r["origine"] == "cours"]})
    par_categorie = [{**cat,
                      "initiaux": sum(1 for r in evalues if r["coso"] == cat["code"] and r["origine"] == "initial"),
                      "ajoutes": sum(1 for r in evalues if r["coso"] == cat["code"] and r["origine"] == "cours")}
                     for cat in culture.CATEGORIES_COSO]
    outils = {}
    for r in evalues:
        if r["origine"] == "cours":
            outils.setdefault(r["outil_cours"], []).append(r["code"])
    return {
        "categories": culture.CATEGORIES_COSO, "niveaux": niveaux, "composantes": culture.COMPOSANTES_COSO,
        "cellules": cellules, "par_categorie": par_categorie,
        "nombre_initial": sum(1 for r in evalues if r["origine"] == "initial"),
        "nombre_ajoutes": sum(1 for r in evalues if r["origine"] == "cours"),
        "cases_vides_avant": sum(1 for c in cellules if not c["initiaux"]),
        "cases_vides_apres": sum(1 for c in cellules if not c["initiaux"] and not c["ajoutes"]),
        "outils": [{"outil": k, "risques": v} for k, v in outils.items()],
        "opportunites": culture.OPPORTUNITES[p.id],
    }


def reponses(p, evalues):
    lignes = complements.reponses_4t(evalues, p.strategies)
    return {
        "types": complements.T4,
        "repartition": {t["code"]: sum(1 for l in lignes if l["principale"] == t["code"]) for t in complements.T4},
        "transferts": sum(1 for l in lignes if "Transferer" in l["reponses"]),
        "hypotheses": {"frequence": complements.FREQUENCE, "cout": complements.COUT},
        "risques": lignes,
    }


def capital(p):
    return {**cap.capital(p.id, seuils_marge(p)), "simulateur": simulateur(p.id)}


def culture_du_risque(p):
    return {
        "piliers": culture.PILIERS, "notes": culture.NOTES, "diagnostic": culture.DIAGNOSTIC[p.id],
        "enquete": culture.ENQUETE, "echelle_enquete": culture.ECHELLE_ENQUETE,
        "indicateurs": culture.INDICATEURS_CULTURE, "isap6": culture.ISAP6, "pca": culture.PCA[p.id],
    }
