"""Appétence exprimée en capital et plan de rétablissement.

L'appétence porte sur trois mesures : marge CIMA, marge CIMA après le pire stress test, ratio de solvabilité (SCR).
Chaque levier modifie les entrées du calcul (``capital.NEUTRE``) : le SCR et tous les stress tests sont recalculés
après chaque levier, dans l'ordre du plan. L'apport en capital vient en dernier : c'est le montant qui manque
encore pour respecter toutes les limites, une fois les autres leviers appliqués.

Propositions de l'équipe : la marge minimale CIMA est gardée constante et les leviers sont supposés réussir en entier.
"""

from math import ceil

from ..belife import donnees as bd
from ..donnees_financieres import COMPTE_RESULTAT_2025, COUVERTURE_ENGAGEMENTS_2025
from .capital import evaluer_capital

# (appétence, limite) : au-dessous de la limite, le plan de rétablissement s'applique. La marge CIMA garde ses
# propres seuils (KRI01), avant comme après stress test.
SEUILS_SCR = (1.50, 1.00)

_ER_VIE = bd.VIE_C4["engagements_reglementes"]
_ER_IARD = bd.IARD_C4["engagements_reglementes"]

LEVIERS = {
    "sanlamallianz": [
        {"libelle": "Plafonner les dépôts à 25 % des engagements et à 10 % par banque",
         "detail": "L'excédent est placé en obligations d'État. Le plafond actuel du plan d'action (20 % par banque) laisse une perte trop forte en cas de faillite.",
         "cout": "Moins de liquidité : la perte en cas de rachats massifs augmente un peu, tout comme l'exposition à l'État", "responsable": "Comité d'investissement", "echeance": "2027-06-30",
         "effet": {"depots": 0.25 * COUVERTURE_ENGAGEMENTS_2025["engagements_reglementes"], "part_banque": 0.10}},
        {"libelle": "Céder en réassurance la moitié de la surmortalité",
         "detail": "Traité en excédent de sinistres ou de mortalité couvrant une pandémie.",
         "cout": "Prime de réassurance à coter", "responsable": "Directeur Actuariat et Technique", "echeance": "2027-06-30",
         "effet": {"reass_deces": 0.5}},
    ],
    "belife-vie": [
        {"libelle": "Ramener les participations d'assurance à 25 % des engagements",
         "detail": "Cession progressive, supposée à la valeur du bilan, et achat d'obligations d'État.",
         "cout": "Moins de contrôle sur la filiale IARD ; perte possible si le prix de cession est plus bas", "responsable": "Conseil d'administration", "echeance": "2027-12-31",
         "effet": {"participations": 0.25 * _ER_VIE}},
        {"libelle": "Plafonner les dépôts à 30 % des engagements et à 15 % par banque",
         "detail": "Reprend la limite du plan d'action, avec une notation interne des banques.",
         "cout": "Moins de liquidité disponible immédiatement", "responsable": "Directeur Administratif et Financier", "echeance": "2027-06-30",
         "effet": {"depots": 0.30 * _ER_VIE, "part_banque": 0.15}},
    ],
    "belife-iard": [
        {"libelle": "Ramener les créances de primes à 10 % des primes",
         "detail": "Appliquer « pas de prime, pas de garantie » et suspendre les intermédiaires en retard.",
         "cout": "Perte possible de quelques affaires", "responsable": "Directeur commercial", "echeance": "2027-06-30",
         "effet": {"creances": 0.10 * bd.IARD_COMPTE_RESULTAT["primes_emises"]}},
        {"libelle": "Plafonner les dépôts à 35 % des engagements et à 10 % par banque",
         "detail": "L'excédent va en OPCVM obligataires, car les obligations détenues en direct dépassent déjà leur limite. Supposé sans charge de capital.",
         "cout": "Moins de liquidité disponible immédiatement", "responsable": "Directeur Administratif et Financier", "echeance": "2027-06-30",
         "effet": {"depots": 0.35 * _ER_IARD, "part_banque": 0.10}},
        {"libelle": "Céder 30 % de la santé en réassurance (quote-part)",
         "detail": "Partage les sinistres santé avec le réassureur. Provisions santé estimées au prorata des primes.",
         "cout": "30 % des primes santé cédées, contre une commission à négocier", "responsable": "Directeur Technique", "echeance": "2027-06-30",
         "effet": {"qp_sante": 0.30}},
    ],
}

APPORT = {
    "sanlamallianz": {"detail": "Augmentation de capital ou dette subordonnée souscrite par le Groupe.",
                      "responsable": "Conseil d'administration", "echeance": "2027-12-31"},
    "belife-vie": {"detail": "Apport de l'actionnaire familial. Il s'ajoute au soutien que la filiale IARD peut réclamer.",
                   "responsable": "Conseil d'administration", "echeance": "2027-12-31"},
    "belife-iard": {"detail": "À comparer aux 2,7 Mds FCFA déjà demandés à l'actionnaire dans le plan d'action.",
                    "responsable": "Conseil d'administration", "echeance": "2027-06-30"},
}


# Vote de l'assemblée de 2026 sur le résultat 2025 : décision inconnue, donc simulée. Seule SanlamAllianz Vie est
# concernée (Belife Vie : comptes de 2018 ; Belife IARD : perte en 2025). La marge disponible de l'état C11 ne
# contient pas encore ce résultat : l'ajouter en entier donne les 129 % visés par la compagnie.
_DETAIL_VOTE = "Cas simulé : la décision de l'assemblée de 2026 n'est pas encore connue."
VOTES = {
    "sanlamallianz": [
        {"code": "reserve", "libelle": "Tout en réserve", "part": 1.0, "levier": "Mettre tout le résultat 2025 en réserve",
         "cout": "Dividende non versé aux actionnaires"},
        {"code": "moitie", "libelle": "Moitié en réserve", "part": 0.5, "levier": "Mettre la moitié du résultat 2025 en réserve",
         "cout": "Dividende réduit de moitié"},
        {"code": "dividende", "libelle": "Tout en dividende", "part": 0.0},
    ],
}


def _leviers(pid, vote):
    if not vote or not vote["part"]:
        return LEVIERS[pid]
    return [{"libelle": vote["levier"], "detail": _DETAIL_VOTE, "cout": vote["cout"],
             "responsable": "Conseil d'administration", "echeance": "2027-01-31",
             "effet": {"fonds_propres": vote["part"] * COMPTE_RESULTAT_2025["resultat_net"]}}] + LEVIERS[pid]


def _arrondi(x):
    """Montant à apporter, arrondi à la centaine de millions supérieure."""
    return int(ceil(max(0.0, x) / 100) * 100)


def _etat(e):
    return {"fonds_propres": round(e["disponible"]), "scr": e["scr"]["scr"], "ratio_scr": e["scr"]["ratio"],
            "marge": e["taux"], "marge_stress": e["pire"]["marge_apres"], "pire_scenario": e["pire"]["scenario"]}


def _besoin(pid, e, marge, stress, scr):
    """Fonds propres manquants pour atteindre les trois seuils (et la moitié du capital social pour l'IARD, OHADA)."""
    m, fp = e["minimale"], e["disponible"]
    besoins = [marge * m - fp, stress * m - (fp - e["pire"]["perte"]), scr * e["scr"]["scr"] - fp]
    if pid == "belife-iard":
        # Un apport x augmente à la fois les capitaux propres et le capital : (CP + x) / (CS + x) ≥ 50 %.
        besoins.append(bd.IARD_BILAN["capital_social"] - 2 * bd.IARD_BILAN["capitaux_propres"])
    return max(besoins)


def simulation_vote(pid, seuils_marge):
    """Un plan complet par vote possible, ou une liste vide si la question ne se pose pas."""
    resultat = COMPTE_RESULTAT_2025["resultat_net"]
    return [{"code": v["code"], "libelle": v["libelle"], "reserve": round(v["part"] * resultat),
             "dividende": round((1 - v["part"]) * resultat), "plan": retablissement(pid, seuils_marge, v)}
            for v in VOTES.get(pid, [])]


def retablissement(pid, seuils_marge, vote=None):
    """Plan de rétablissement. Sans ``vote``, le premier cas simulé (tout en réserve) sert de plan de base."""
    vote = vote or next(iter(VOTES.get(pid, [])), None)
    alerte, limite = seuils_marge
    depart = evaluer_capital(pid)
    cumul, etapes = {}, []
    for levier in _leviers(pid, vote):
        cumul = {**cumul, **levier["effet"]}
        etapes.append({**{k: v for k, v in levier.items() if k != "effet"}, "montant": None,
                       "apres": _etat(evaluer_capital(pid, cumul))})
    e = evaluer_capital(pid, cumul)
    apport = _arrondi(_besoin(pid, e, limite, limite, SEUILS_SCR[1]))
    if apport:
        cumul = {**cumul, "fonds_propres": cumul.get("fonds_propres", 0) + apport}
        e = evaluer_capital(pid, cumul)
        etapes.append({"libelle": "Apporter le capital qui manque encore", "cout": "Coût du capital demandé par l'actionnaire",
                       **APPORT[pid], "montant": apport, "apres": _etat(e)})
    avant, apres = _etat(depart), _etat(e)

    def mesure(code, libelle, cle, seuils):
        def zone(v):
            return "appetence" if v >= seuils[0] else "surveillance" if v >= seuils[1] else "stress"
        return {"code": code, "libelle": libelle, "appetence": seuils[0], "limite": seuils[1],
                "actuel": avant[cle], "zone": zone(avant[cle]), "apres_plan": apres[cle], "zone_plan": zone(apres[cle])}

    return {
        "mesures": [
            mesure("marge", "Marge de solvabilité CIMA", "marge", (alerte, limite)),
            mesure("stress", "Marge CIMA après le pire stress test", "marge_stress", (alerte, limite)),
            mesure("scr", "Ratio de solvabilité (SCR simplifié)", "ratio_scr", SEUILS_SCR),
        ],
        "perte_supportable": round(depart["disponible"] - limite * depart["minimale"]),
        "pire_perte": depart["pire"]["perte"], "pire_scenario": depart["pire"]["scenario"],
        "avant": avant, "etapes": etapes, "apport": apport,
        "apport_appetence": _arrondi(_besoin(pid, e, alerte, alerte, SEUILS_SCR[0])),
        "stress": e["stress"],
    }
