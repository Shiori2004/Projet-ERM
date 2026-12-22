"""Simulateur de chocs (page Capital) : l'utilisateur règle chaque choc, l'interface recalcule la perte aussitôt.

Le site publié n'a pas de serveur : l'API fournit les paramètres et le navigateur fait le calcul
(``frontend/src/components/Simulateur.jsx``, même formule que ``perte`` ci-dessous). ``perte`` sert de référence :
les tests vérifient que chaque stress test de ``capital.py`` est retrouvé à partir des mêmes réglages.

- Choc linéaire : perte = ``coef`` (M FCFA par unité du curseur) × valeur.
- Rachats : 1 % des provisions rachetées, plus 5 % de décote sur les actifs vendus une fois les dépôts épuisés. Les dépôts
  perdus dans une faillite bancaire ne servent plus à payer les rachats : les deux chocs s'aggravent.
"""

from ..belife import donnees as bd
from ..donnees_financieres import BILAN_2025, COMPTE_RESULTAT_2025, COUVERTURE_ENGAGEMENTS_2025
from .capital import NEUTRE, _cible

FRAIS_RACHAT, DECOTE = 0.01, 0.05


def _c(code, libelle, unite, maximum, pas, coef, risques):
    return {"code": code, "libelle": libelle, "unite": unite, "max": maximum, "pas": pas, "coef": coef, "risques": risques}


def _rachats(risques, pm, depots):
    return {**_c("rachats", "Provisions rachetées par les assurés", "%", 60, 5, None, risques), "pm": pm, "depots": depots}


def _banque(lv, depots):
    return _c("banque", "Dépôts perdus dans la banque en faillite", "%", 100, 5, 0.01 * lv["part_banque"] * depots, ["FI03"])


def _sanlamallianz(lv):
    a = {x["classe"]: x["realisation"] for x in COUVERTURE_ENGAGEMENTS_2025["actifs"]}
    actions = sum(a[k] for k in ("Actions cotées", "Actions d'entreprises d'assurance",
                                 "Actions et obligations de sociétés commerciales", "Actions de sociétés d'investissement"))
    depots = _cible(a["Dépôts en banque"], lv["depots"])
    return [
        _rachats(["TV01", "FI04"], BILAN_2025["provisions_mathematiques"], depots),
        _c("actions", "Baisse des actions", "%", 60, 5, 0.01 * actions, ["FI05"]),
        _c("immobilier", "Baisse de l'immobilier", "%", 60, 5, 0.01 * a["Droits réels immobiliers"], ["FI05"]),
        _banque(lv, depots),
        _c("deces", "Hausse des décès sur un an", "%", 200, 10, 0.01 * COMPTE_RESULTAT_2025["sinistres_deces"] * (1 - lv["reass_deces"]), ["TV04", "TV09"]),
    ]


def _belife_vie(lv):
    a = {x["classe"]: x["realisation"] for x in bd.VIE_C4["actifs"]}
    depots = _cible(a["Dépôts en banque"], lv["depots"])
    return [
        _c("filiale", "Baisse de valeur des participations d'assurance", "%", 100, 5,
           0.01 * _cible(a["Actions d'entreprises d'assurance"], lv["participations"]), ["FI07"]),
        _c("immobilier", "Baisse de l'immobilier", "%", 60, 5, 0.01 * a["Droits réels immobiliers"], ["FI05"]),
        _rachats(["TV01", "FI04"], bd.VIE_BILAN["provisions_mathematiques"], depots),
        _banque(lv, depots),
        _c("deces", "Hausse des décès sur un an", "%", 200, 10, 0.01 * bd.VIE_COMPTE_RESULTAT["sinistres_deces"] * (1 - lv["reass_deces"]), ["TV04"]),
    ]


def _belife_iard(lv):
    sante = next(b for b in bd.IARD_BRANCHES if b["branche"] == "Maladie")["primes"] * (1 - lv["qp_sante"])
    depots = _cible(next(x["v2025"] for x in bd.IARD_C4["actifs"] if x["classe"] == "Dépôts en banque"), lv["depots"])
    return [
        _c("sante", "Hausse de la sinistralité santé", "points", 30, 1, 0.01 * sante, ["TN01", "TN08"]),
        _c("inondation", "Grands sinistres incendie ou inondation", "nombre", 6, 1, bd.IARD_FAITS["reassurance_retention_incendie"], ["TN05", "TN07"]),
        _c("impayes", "Créances de primes irrécouvrables", "%", 100, 5, 0.01 * _cible(bd.IARD_BILAN["creances_assures_agents"], lv["creances"]), ["FI04"]),
        _banque(lv, depots),
    ]


_CHOCS = {"sanlamallianz": _sanlamallianz, "belife-vie": _belife_vie, "belife-iard": _belife_iard}

# Réglages qui redonnent les stress tests de ``capital.py``.
SCENARIOS = {
    "sanlamallianz": {
        "Rachats massifs": {"rachats": 40}, "Krach financier": {"actions": 30, "immobilier": 25}, "Faillite d'une banque": {"banque": 50},
        "Pandémie": {"deces": 100}, "Scénario combiné": {"actions": 30, "immobilier": 25, "deces": 100, "rachats": 20},
    },
    "belife-vie": {
        "Pertes de la filiale IARD": {"filiale": 50}, "Baisse de l'immobilier": {"immobilier": 25}, "Rachats massifs": {"rachats": 40},
        "Faillite d'une banque": {"banque": 50}, "Scénario combiné": {"filiale": 30, "immobilier": 25, "deces": 100},
    },
    "belife-iard": {
        "Dérive santé": {"sante": 10}, "Inondation majeure": {"inondation": 2}, "Impayés": {"impayes": 30},
        "Faillite d'une banque": {"banque": 50}, "Scénario combiné": {"sante": 10, "inondation": 2, "impayes": 30},
    },
}


def perte(chocs, valeurs):
    """Perte totale (M FCFA) pour des valeurs de curseurs {code: valeur}."""
    total = sum(c["coef"] * valeurs.get(c["code"], 0) for c in chocs if c["coef"] is not None)
    for c in chocs:
        if c["code"] == "rachats":
            banque = next(x for x in chocs if x["code"] == "banque")
            rachete = c["pm"] * valeurs.get("rachats", 0) / 100
            total += FRAIS_RACHAT * rachete + DECOTE * max(0.0, rachete - (c["depots"] - banque["coef"] * valeurs.get("banque", 0)))
    return total


def leviers_du_plan(pid):
    """Leviers du plan de rétablissement, hors fonds propres (ils viennent du plan choisi à l'écran)."""
    from .retablissement import LEVIERS
    return {k: v for levier in LEVIERS[pid] for k, v in levier["effet"].items() if k != "fonds_propres"}


def simulateur(pid):
    return {
        "frais_rachat": FRAIS_RACHAT, "decote": DECOTE,
        "chocs": _CHOCS[pid](NEUTRE),
        "chocs_plan": _CHOCS[pid]({**NEUTRE, **leviers_du_plan(pid)}),
        "scenarios": [{"libelle": k, "valeurs": v} for k, v in SCENARIOS[pid].items()],
    }
