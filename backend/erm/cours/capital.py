"""Quantification du capital (cours, partie IV.3 et IV.5) : SCR simplifié, diversification, ratio de solvabilité,
RORAC et stress tests (zones de surveillance et de stress).

Méthode : formule standard de Solvabilité II simplifiée. Chaque module est la perte de fonds propres sous un choc
calibré pour une probabilité de 1 sur 200 (VaR à 99,5 % sur un an), puis les modules sont agrégés par
SCR = √(Σ ρij · SCRi · SCRj). Les chocs reprennent ceux de Solvabilité II quand ils existent ; les autres sont des
hypothèses de l'équipe, affichées avec les résultats. C'est un ordre de grandeur pédagogique, pas un calcul
réglementaire : la CIMA applique encore une marge de solvabilité forfaitaire (état C11).
"""

from math import sqrt

from ..donnees_financieres import BILAN_2025, COMPTE_RESULTAT_2025, COUVERTURE_ENGAGEMENTS_2025, MARGE_SOLVABILITE
from ..belife import donnees as bd

# Corrélations de la formule standard (règlement délégué 2015/35).
RHO_MARCHE = {("actions", "immobilier"): 0.75, ("actions", "spread"): 0.75, ("immobilier", "spread"): 0.5}
RHO_VIE = {("mortalite", "rachat"): 0.0, ("mortalite", "frais"): 0.25, ("rachat", "frais"): 0.5}
RHO_NONVIE = {("primes_reserves", "catastrophe"): 0.25}
RHO_BSCR = {("marche", "defaut"): 0.25, ("marche", "vie"): 0.25, ("marche", "non_vie"): 0.25,
            ("defaut", "vie"): 0.25, ("defaut", "non_vie"): 0.5, ("vie", "non_vie"): 0.0}

HYPOTHESES_COMMUNES = [
    {"choc": "Actions cotées", "valeur": "−39 %", "origine": "Solvabilité II (type 1)"},
    {"choc": "Actions non cotées et participations", "valeur": "−49 %", "origine": "Solvabilité II (type 2)"},
    {"choc": "Immobilier", "valeur": "−25 %", "origine": "Solvabilité II"},
    {"choc": "Spread des obligations non souveraines", "valeur": "−3 % de la valeur", "origine": "Hypothèse (≈ 3 ans de duration × 1 point)"},
    {"choc": "Défaut d'une banque dépositaire", "valeur": "Perte de 50 % sur 20 % des dépôts", "origine": "Hypothèse calibrée sur le précédent BRM (provision de 3 089 M en 2024)"},
    {"choc": "Mortalité", "valeur": "+15 % des décès pendant 5 ans", "origine": "Solvabilité II (+15 %), durée hypothèse"},
    {"choc": "Rachat massif", "valeur": "40 % des PM", "origine": "Solvabilité II ; perte = 1 % des PM rachetées + décote de 5 % sur les actifs vendus au-delà des dépôts"},
    {"choc": "Frais", "valeur": "+10 % pendant 3 ans", "origine": "Solvabilité II (+10 %), durée hypothèse"},
    {"choc": "Primes et réserves non-vie", "valeur": "3 σ, σ primes 7 %, σ réserves 9 %", "origine": "Ordre de grandeur Solvabilité II (santé, automobile)"},
    {"choc": "Catastrophe non-vie", "valeur": "2 sinistres à la rétention", "origine": "Hypothèse sur le traité incendie"},
    {"choc": "Créances de primes", "valeur": "−15 %", "origine": "Hypothèse"},
    {"choc": "Opérationnel", "valeur": "4 % des primes vie, 3 % des primes non-vie (≤ 30 % du BSCR)", "origine": "Solvabilité II"},
]


def agreger(modules, rho):
    noms = list(modules)
    total = 0.0
    for i in noms:
        for j in noms:
            r = 1.0 if i == j else rho.get((i, j), rho.get((j, i), 0.0))
            total += r * modules[i] * modules[j]
    return sqrt(max(total, 0.0))


def _module(code, libelle, sous, rho, risques):
    somme = sum(s["valeur"] for s in sous)
    valeur = agreger({s["code"]: s["valeur"] for s in sous}, rho)
    return {"code": code, "libelle": libelle, "sous_modules": sous, "somme": round(somme),
            "valeur": round(valeur), "diversification": round(somme - valeur), "risques": risques}


def _s(code, libelle, valeur, assiette, risques):
    return {"code": code, "libelle": libelle, "valeur": round(valeur), "assiette": assiette, "risques": risques}


def _rachat(pm, depots):
    rachete = 0.40 * pm
    return 0.01 * rachete + 0.05 * max(0.0, rachete - depots)


def _calculer(modules, primes, taux_op, fonds_propres, resultat, risques_op):
    bscr_modules = {m["code"]: m["valeur"] for m in modules}
    bscr = agreger(bscr_modules, RHO_BSCR)
    somme = sum(bscr_modules.values())
    op = min(taux_op * primes, 0.30 * bscr)
    scr = bscr + op
    return {
        "modules": modules,
        "somme_modules": round(somme), "bscr": round(bscr), "diversification": round(somme - bscr),
        "diversification_pct": round(1 - bscr / somme, 4),
        "operationnel": {"valeur": round(op), "assiette": f"{taux_op * 100:.0f} % des primes", "risques": risques_op},
        "scr": round(scr), "fonds_propres": round(fonds_propres), "ratio": round(fonds_propres / scr, 4),
        "resultat_net": resultat, "rorac": round(resultat / scr, 4),
    }


# ------------------------------------------------------------------------------- SanlamAllianz Vie
def _sanlamallianz():
    a = {x["classe"]: x["realisation"] for x in COUVERTURE_ENGAGEMENTS_2025["actifs"]}
    cotees = a["Actions cotées"]
    autres = a["Actions d'entreprises d'assurance"] + a["Actions et obligations de sociétés commerciales"] + a["Actions de sociétés d'investissement"]
    non_souv = a["Obligations d'organismes internationaux"] + a["Obligations d'institutions financières"] + a["Autres obligations"]
    depots = a["Dépôts en banque"]
    pm = BILAN_2025["provisions_mathematiques"]
    cr = COMPTE_RESULTAT_2025
    marge = next(m for m in MARGE_SOLVABILITE if m["annee"] == 2025)
    modules = [
        _module("marche", "Marché", [
            _s("actions", "Actions", 0.39 * cotees + 0.49 * autres, f"{cotees + autres:,.0f} M d'actions".replace(",", " "), ["FI05"]),
            _s("immobilier", "Immobilier", 0.25 * a["Droits réels immobiliers"], f"{a['Droits réels immobiliers']:,.0f} M".replace(",", " "), ["FI05"]),
            _s("spread", "Spread", 0.03 * non_souv, f"{non_souv:,.0f} M d'obligations non souveraines".replace(",", " "), ["FI02", "FI10"]),
        ], RHO_MARCHE, ["FI02", "FI05", "FI10"]),
        _module("defaut", "Défaut de contrepartie", [
            _s("banques", "Banques dépositaires", 0.5 * 0.2 * depots, f"{depots:,.0f} M de dépôts".replace(",", " "), ["FI03"]),
        ], {}, ["FI03"]),
        _module("vie", "Souscription vie", [
            _s("mortalite", "Mortalité", 0.15 * cr["sinistres_deces"] * 5, f"{cr['sinistres_deces']:,.0f} M de décès par an".replace(",", " "), ["TV04", "TV07", "TV09"]),
            _s("rachat", "Rachat massif", _rachat(pm, depots), f"{pm:,.0f} M de PM".replace(",", " "), ["TV01", "FI04"]),
            _s("frais", "Frais", 0.10 * cr["frais_generaux"] * 3, f"{cr['frais_generaux']:,.0f} M de frais par an".replace(",", " "), ["TV05", "FI08"]),
        ], RHO_VIE, ["TV01", "TV04", "TV05", "TV07", "TV09", "FI04", "FI08"]),
    ]
    return _calculer(modules, cr["primes_emises"], 0.04, marge["disponible"], cr["resultat_net"],
                     ["OP02", "OP03", "OP07", "OP08", "OP09", "OP10"])


def _stress_sanlamallianz():
    a = {x["classe"]: x["realisation"] for x in COUVERTURE_ENGAGEMENTS_2025["actifs"]}
    actions = sum(a[k] for k in ("Actions cotées", "Actions d'entreprises d'assurance",
                                 "Actions et obligations de sociétés commerciales", "Actions de sociétés d'investissement"))
    immo = a["Droits réels immobiliers"]
    depots = a["Dépôts en banque"]
    pm = BILAN_2025["provisions_mathematiques"]
    deces = COMPTE_RESULTAT_2025["sinistres_deces"]
    krach = 0.30 * actions + 0.25 * immo
    return [
        {"scenario": "Rachats massifs", "hypothese": "40 % des PM rachetées dans l'année", "risques": ["TV01", "FI04"], "perte": _rachat(pm, depots)},
        {"scenario": "Krach financier", "hypothese": "Actions −30 %, immobilier −25 %", "risques": ["FI05"], "perte": krach},
        {"scenario": "Faillite d'une banque", "hypothese": "Perte de 50 % sur 20 % des dépôts", "risques": ["FI03"], "perte": 0.1 * depots},
        {"scenario": "Pandémie", "hypothese": "Décès multipliés par 2 pendant un an", "risques": ["TV04", "TV09"], "perte": deces},
        {"scenario": "Scénario combiné", "hypothese": "Krach + pandémie + 20 % de rachats", "risques": ["FI05", "TV04", "TV01"],
         "perte": krach + deces + 0.01 * 0.2 * pm},
    ]


# ------------------------------------------------------------------------------- Belife Vie (2018)
def _belife_vie():
    a = {x["classe"]: x["realisation"] for x in bd.VIE_C4["actifs"]}
    part = a["Actions d'entreprises d'assurance"]
    autres = a["Actions et obligations de sociétés commerciales"]
    oif = a["Obligations d'institutions financières"]
    depots = a["Dépôts en banque"]
    pm = bd.VIE_BILAN["provisions_mathematiques"]
    cr = bd.VIE_COMPTE_RESULTAT
    h = bd.VIE_HISTORIQUE[-1]
    modules = [
        _module("marche", "Marché", [
            _s("actions", "Actions et participations", 0.49 * (part + autres),
               f"{part + autres:,.0f} M, dont {part:,.0f} M d'actions d'entreprises d'assurance".replace(",", " "), ["FI05", "FI07"]),
            _s("immobilier", "Immobilier", 0.25 * a["Droits réels immobiliers"], f"{a['Droits réels immobiliers']:,.0f} M".replace(",", " "), ["FI05"]),
            _s("spread", "Spread", 0.03 * oif, f"{oif:,.0f} M".replace(",", " "), ["FI02"]),
        ], RHO_MARCHE, ["FI02", "FI05", "FI07"]),
        _module("defaut", "Défaut de contrepartie", [
            _s("banques", "Banques dépositaires", 0.1 * depots, f"{depots:,.0f} M de dépôts".replace(",", " "), ["FI03"]),
        ], {}, ["FI03"]),
        _module("vie", "Souscription vie", [
            _s("mortalite", "Mortalité", 0.15 * cr["sinistres_deces"] * 5, f"{cr['sinistres_deces']:,.0f} M de décès par an".replace(",", " "), ["TV04", "TV07"]),
            _s("rachat", "Rachat massif", _rachat(pm, depots), f"{pm:,.0f} M de PM".replace(",", " "), ["TV01", "FI04"]),
            _s("frais", "Frais", 0.10 * cr["frais_generaux"] * 3, f"{cr['frais_generaux']:,.0f} M de frais par an".replace(",", " "), ["TV05", "FI08"]),
        ], RHO_VIE, ["TV01", "TV04", "TV05", "TV07", "FI04", "FI08"]),
    ]
    return _calculer(modules, cr["primes_emises"], 0.04, h["disponible"], cr["resultat_net"],
                     ["OP02", "OP03", "OP06", "OP07", "OP08", "OP09", "OP10"])


def _stress_belife_vie():
    a = {x["classe"]: x["realisation"] for x in bd.VIE_C4["actifs"]}
    part = a["Actions d'entreprises d'assurance"]
    immo = a["Droits réels immobiliers"]
    depots = a["Dépôts en banque"]
    pm = bd.VIE_BILAN["provisions_mathematiques"]
    deces = bd.VIE_COMPTE_RESULTAT["sinistres_deces"]
    return [
        {"scenario": "Pertes de la filiale IARD", "hypothese": "Actions d'entreprises d'assurance −50 %", "risques": ["FI07"], "perte": 0.5 * part},
        {"scenario": "Baisse de l'immobilier", "hypothese": "Immobilier −25 %", "risques": ["FI05"], "perte": 0.25 * immo},
        {"scenario": "Rachats massifs", "hypothese": "40 % des PM rachetées dans l'année", "risques": ["TV01", "FI04"], "perte": _rachat(pm, depots)},
        {"scenario": "Faillite d'une banque", "hypothese": "Perte de 50 % sur 20 % des dépôts", "risques": ["FI03"], "perte": 0.1 * depots},
        {"scenario": "Scénario combiné", "hypothese": "Filiale IARD −30 %, immobilier −25 %, décès × 2", "risques": ["FI07", "FI05", "TV04"],
         "perte": 0.3 * part + 0.25 * immo + deces},
    ]


# ------------------------------------------------------------------------------- Belife IARD (2025)
def _belife_iard():
    a = {x["classe"]: x["v2025"] for x in bd.IARD_C4["actifs"]}
    actions = a["Actions d'entreprises d'assurance"] + a["Actions et obligations de sociétés commerciales"]
    non_souv = a["Obligations d'institutions financières"] + a["Obligations d'organismes internationaux"] + a["Autres obligations"]
    depots = a["Dépôts en banque"]
    cr, bil = bd.IARD_COMPTE_RESULTAT, bd.IARD_BILAN
    primes_nettes = cr["primes_emises"] - cr["primes_cedees"]
    pr, re = 0.07 * primes_nettes, 0.09 * bil["psap"]
    primes_reserves = 3 * sqrt(pr ** 2 + 2 * 0.5 * pr * re + re ** 2)
    cat = 2 * bd.IARD_FAITS["reassurance_retention_incendie"]
    modules = [
        _module("marche", "Marché", [
            _s("actions", "Actions", 0.49 * actions, f"{actions:,.0f} M".replace(",", " "), ["FI05"]),
            _s("spread", "Spread", 0.03 * non_souv, f"{non_souv:,.0f} M d'obligations non souveraines".replace(",", " "), ["FI05"]),
        ], RHO_MARCHE, ["FI05"]),
        _module("defaut", "Défaut de contrepartie", [
            _s("banques", "Banques dépositaires", 0.1 * depots, f"{depots:,.0f} M de dépôts".replace(",", " "), ["FI03"]),
            _s("creances", "Créances de primes", 0.15 * bil["creances_assures_agents"], f"{bil['creances_assures_agents']:,.0f} M de créances".replace(",", " "), ["FI04"]),
        ], {("banques", "creances"): 0.25}, ["FI03", "FI04", "FI06"]),
        _module("non_vie", "Souscription non-vie", [
            _s("primes_reserves", "Primes et réserves", primes_reserves,
               f"{primes_nettes:,.0f} M de primes nettes, {bil['psap']:,.0f} M de PSAP".replace(",", " "), ["TN01", "TN02", "TN03", "TN08", "TN09"]),
            _s("catastrophe", "Catastrophe", cat, "Rétention incendie de 100 M", ["TN05", "TN07"]),
        ], RHO_NONVIE, ["TN01", "TN02", "TN03", "TN05", "TN07", "TN08", "TN09"]),
    ]
    h = bd.IARD_HISTORIQUE[-1]
    return _calculer(modules, cr["primes_emises"], 0.03, h["disponible"], cr["resultat_net"],
                     ["OP01", "OP02", "OP05", "OP06", "OP07", "OP08"])


def _stress_belife_iard():
    cr, bil = bd.IARD_COMPTE_RESULTAT, bd.IARD_BILAN
    sante = next(b for b in bd.IARD_BRANCHES if b["branche"] == "Maladie")["primes"]
    depots = next(x["v2025"] for x in bd.IARD_C4["actifs"] if x["classe"] == "Dépôts en banque")
    cat = 2 * bd.IARD_FAITS["reassurance_retention_incendie"]
    return [
        {"scenario": "Dérive santé", "hypothese": "Sinistralité santé +10 points", "risques": ["TN01", "TN08"], "perte": 0.10 * sante},
        {"scenario": "Inondation majeure", "hypothese": "Deux sinistres à la rétention du traité incendie", "risques": ["TN05", "TN07"], "perte": cat},
        {"scenario": "Impayés", "hypothese": "30 % des créances de primes irrécouvrables", "risques": ["FI04"], "perte": 0.30 * bil["creances_assures_agents"]},
        {"scenario": "Faillite d'une banque", "hypothese": "Perte de 50 % sur 20 % des dépôts", "risques": ["FI03"], "perte": 0.1 * depots},
        {"scenario": "Scénario combiné", "hypothese": "Dérive santé + inondation + impayés", "risques": ["TN01", "TN07", "FI04"],
         "perte": 0.10 * sante + cat + 0.30 * bil["creances_assures_agents"]},
    ]


_CALCULS = {
    "sanlamallianz": (_sanlamallianz, _stress_sanlamallianz, lambda: next(m for m in MARGE_SOLVABILITE if m["annee"] == 2025)),
    "belife-vie": (_belife_vie, _stress_belife_vie, lambda: bd.VIE_HISTORIQUE[-1]),
    "belife-iard": (_belife_iard, _stress_belife_iard, lambda: bd.IARD_HISTORIQUE[-1]),
}


def capital(pid, seuils_marge):
    """SCR simplifié et stress tests du périmètre. ``seuils_marge`` = (alerte, limite) du KRI de marge CIMA."""
    f_scr, f_stress, f_marge = _CALCULS[pid]
    scr = f_scr()
    marge = f_marge()
    alerte, limite = seuils_marge
    base = marge["disponible"] / marge["minimale"]

    def zone(t):
        return "appetence" if t >= alerte else "surveillance" if t >= limite else "stress"

    stress = []
    for s in f_stress():
        perte = round(s["perte"])
        taux = (marge["disponible"] - perte) / marge["minimale"]
        ratio_scr = (scr["fonds_propres"] - perte) / scr["scr"]
        stress.append({**s, "perte": perte, "marge_apres": round(taux, 4), "zone": zone(taux), "ratio_scr_apres": round(ratio_scr, 4)})
    return {
        **scr,
        "hypotheses": HYPOTHESES_COMMUNES,
        "marge_cima": {"disponible": marge["disponible"], "minimale": marge["minimale"], "taux": round(base, 4), "zone": zone(base)},
        "zones_stress": [
            {"code": "appetence", "libelle": "Zone d'appétence", "regle": f"Marge ≥ {alerte * 100:.0f} %", "decision": "Pilotage normal"},
            {"code": "surveillance", "libelle": "Zone de surveillance", "regle": f"{limite * 100:.0f} % ≤ marge < {alerte * 100:.0f} %",
             "decision": "Plan de redressement interne, comité des risques alerté"},
            {"code": "stress", "libelle": "Zone de stress (non acceptable)", "regle": f"Marge < {limite * 100:.0f} %",
             "decision": "Plan de redressement CIMA, recapitalisation, conseil d'administration saisi"},
        ],
        "stress": stress,
    }
