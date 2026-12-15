"""Échelles de notation, criticité et zones d'appétence / tolérance."""

from .risques import FAMILLES, REGISTRE

ECHELLES = {
    "probabilite": [
        {"niveau": 1, "libelle": "Rare", "definition": "Moins d'une fois en 10 ans"},
        {"niveau": 2, "libelle": "Peu probable", "definition": "Une fois en 5 à 10 ans"},
        {"niveau": 3, "libelle": "Possible", "definition": "Une fois en 2 à 5 ans"},
        {"niveau": 4, "libelle": "Probable", "definition": "Environ une fois par an"},
        {"niveau": 5, "libelle": "Quasi certain", "definition": "Plusieurs fois par an ou déjà en cours"},
    ],
    "impact": [
        {"niveau": 1, "libelle": "Mineur", "definition": "< 50 M FCFA, sans effet externe"},
        {"niveau": 2, "libelle": "Modéré", "definition": "50 à 250 M FCFA ou gêne pour quelques clients"},
        {"niveau": 3, "libelle": "Significatif", "definition": "250 M à 1 Md FCFA ou remarque du régulateur"},
        {"niveau": 4, "libelle": "Majeur", "definition": "1 à 3 Mds FCFA (≈ résultat annuel) ou perte d'un grand compte"},
        {"niveau": 5, "libelle": "Critique", "definition": "> 3 Mds FCFA, marge < 100 % ou sanction CIMA"},
    ],
    # Taux de réduction de la criticité associé à l'efficacité des contrôles.
    "efficacite": [
        {"niveau": 1, "libelle": "Inexistant", "reduction": 0.0},
        {"niveau": 2, "libelle": "Faible", "reduction": 0.25},
        {"niveau": 3, "libelle": "Moyen", "reduction": 0.50},
        {"niveau": 4, "libelle": "Fort", "reduction": 0.75},
    ],
}

# Zones de la carte des risques (criticité = probabilité × impact, de 1 à 25).
ZONES = [
    {"code": "appetence", "libelle": "Appétence (risque accepté)", "min": 1, "max": 6,
     "decision": "Accepter et surveiller lors de la revue annuelle"},
    {"code": "tolerance", "libelle": "Tolérance (sous surveillance)", "min": 7, "max": 12,
     "decision": "Plan d'action et KRI suivis trimestriellement"},
    {"code": "hors_tolerance", "libelle": "Hors tolérance (inacceptable)", "min": 13, "max": 25,
     "decision": "Traitement prioritaire, remontée au comité des risques et au CA"},
]

SEUIL_PRIORITAIRE = 12  # criticité brute ≥ 12 : risque prioritaire


def zone(criticite):
    for z in ZONES:
        if z["min"] <= criticite <= z["max"]:
            return z["code"]
    raise ValueError(f"Criticité hors échelle : {criticite}")


def _efficacite(niveau):
    return next(e for e in ECHELLES["efficacite"] if e["niveau"] == niveau)


def evaluer(risque):
    """Ajoute au risque ses criticités brute et nette et leurs zones."""
    brute = risque["proba_brute"] * risque["impact_brut"]
    nette = risque["proba_nette"] * risque["impact_net"]
    eff = _efficacite(risque["efficacite"])
    type_processus, nom_processus = risque["processus"]
    return {
        **risque,
        "famille_libelle": FAMILLES[risque["famille"]],
        "processus": {"type": type_processus, "nom": nom_processus},
        "criticite_brute": brute,
        "zone_brute": zone(brute),
        "criticite_nette": nette,
        "zone_nette": zone(nette),
        "efficacite_libelle": eff["libelle"],
        # Criticité « théorique » : brute diminuée du taux de réduction des contrôles.
        "criticite_residuelle_theorique": round(brute * (1 - eff["reduction"]), 1),
        "reduction": brute - nette,
        "prioritaire": brute >= SEUIL_PRIORITAIRE,
    }


def registre_evalue():
    return [evaluer(r) for r in REGISTRE]


def carte(type_carte):
    """Matrice 5 × 5 : pour chaque case, la liste des codes de risques."""
    if type_carte not in ("brute", "nette"):
        raise ValueError("type_carte doit valoir 'brute' ou 'nette'")
    suffixe_p, suffixe_i = ("proba_brute", "impact_brut") if type_carte == "brute" else ("proba_nette", "impact_net")
    cellules = []
    for p in range(1, 6):
        for i in range(1, 6):
            codes = [r["code"] for r in REGISTRE if r[suffixe_p] == p and r[suffixe_i] == i]
            cellules.append({"probabilite": p, "impact": i, "criticite": p * i, "zone": zone(p * i), "risques": codes})
    return cellules


def repartition_zones(evalues, cle_zone):
    return {z["code"]: sum(1 for r in evalues if r[cle_zone] == z["code"]) for z in ZONES}


def comparaison():
    evalues = registre_evalue()
    n = len(evalues)
    moy_brute = sum(r["criticite_brute"] for r in evalues) / n
    moy_nette = sum(r["criticite_nette"] for r in evalues) / n
    par_famille = []
    for code, libelle in FAMILLES.items():
        rs = [r for r in evalues if r["famille"] == code]
        par_famille.append({
            "famille": code, "libelle": libelle, "nombre": len(rs),
            "brute_moyenne": round(sum(r["criticite_brute"] for r in rs) / len(rs), 1),
            "nette_moyenne": round(sum(r["criticite_nette"] for r in rs) / len(rs), 1),
        })
    return {
        "nombre_risques": n,
        "criticite_moyenne_brute": round(moy_brute, 1),
        "criticite_moyenne_nette": round(moy_nette, 1),
        "baisse_moyenne_pct": round(100 * (1 - moy_nette / moy_brute), 1),
        "zones_brutes": repartition_zones(evalues, "zone_brute"),
        "zones_nettes": repartition_zones(evalues, "zone_nette"),
        "par_famille": par_famille,
        "restent_hors_tolerance": [r["code"] for r in evalues if r["zone_nette"] == "hors_tolerance"],
        "risques": [
            {k: r[k] for k in ("code", "libelle", "famille", "criticite_brute", "criticite_nette",
                               "zone_brute", "zone_nette", "efficacite", "efficacite_libelle",
                               "criticite_residuelle_theorique")}
            for r in sorted(evalues, key=lambda r: -r["criticite_brute"])
        ],
    }
