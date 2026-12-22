"""Suivi du plan d'action (étape 4) : statut de chaque action, criticité visée et budget maximal.

- Statut : aucun rapport disponible ne dit où en sont les actions. ``STATUTS`` est donc vide et l'analyse
  retient une hypothèse : l'action n'est pas réalisée. Passé l'échéance (comparée à la date du jour par l'interface),
  elle est « En retard », avec la mention « Hypothèse ». Pour enregistrer un avancement réel :
  ``STATUTS["sanlamallianz"][("TV01", 0)] = {"statut": "en_cours", "preuve": "PV du comité du …"}``
  (code du risque, rang de l'action à partir de 0 ; statuts : ``a_faire``, ``en_cours``, ``terminee``).
- Criticité visée : ramener le risque net dans la zone inférieure (hors tolérance → tolérance → appétence), avec le
  moins de crans possible. Un risque accepté ou déjà dans l'appétence garde sa criticité nette.
- Budget maximal : perte annuelle attendue encore évitable (nette − visée). Le coût réel des actions reste à chiffrer.
"""

from ..calculs import ZONES, zone
from .complements import perte_attendue

STATUTS = {"sanlamallianz": {}, "belife-vie": {}, "belife-iard": {}}

_MAX = {z["code"]: z["max"] for z in ZONES}
# Plafonds réels des produits probabilité × impact : 6 pour l'appétence, 12 pour la tolérance.
_PLAFOND = {"hors_tolerance": _MAX["tolerance"], "tolerance": _MAX["appetence"]}


def cible(risque, traitement):
    p, i = risque["proba_nette"], risque["impact_net"]
    plafond = _PLAFOND.get(risque["zone_nette"])
    if plafond and "Accepter" not in traitement:
        # Le plus petit effort d'abord (crans), puis la criticité la plus haute, puis la baisse de la probabilité.
        p, i = min(((a, b) for a in range(1, p + 1) for b in range(1, i + 1) if a * b <= plafond),
                   key=lambda c: (p + i - c[0] - c[1], -c[0] * c[1], c[0]))
    return {"probabilite": p, "impact": i, "criticite": p * i, "zone": zone(p * i)}


def suivre(pid, strategie, risque):
    """Stratégie complétée : statut des actions, criticité visée, budget annuel maximal."""
    c = cible(risque, strategie["traitement"])
    actions = []
    for k, a in enumerate(strategie["actions"]):
        s = STATUTS[pid].get((strategie["risque"], k), {})
        actions.append({**a, "statut": s.get("statut", "hypothese"), "preuve": s.get("preuve")})
    return {**strategie, "actions": actions, "cible": c,
            "budget_max": round(perte_attendue(risque["proba_nette"], risque["impact_net"])
                                - perte_attendue(c["probabilite"], c["impact"]))}
