"""Accueil « comité des risques » : ce qu'il faut décider, puis ce qui justifie la décision.

``DECISIONS`` : par périmètre, cinq décisions au plus, la plus urgente d'abord. Chacune regroupe les limites franchies
qu'elle doit traiter (codes d'indicateurs, dont la valeur est relue à chaque calcul) et les risques visés.
Deux règles vérifiées par les tests : tout risque net hors tolérance et toute limite franchie suivie par le conseil
sont couverts par une décision ; aucune date de décision ne dépasse la date de retour sous la limite.
Hypothèse : aucune de ces décisions n'est encore prise. Recommandations, instances et dates sont des propositions.
"""

from .depassements import COMITE, CONSEIL
from .preuves import SANS_TEST


def _d(titre, recommandation, sinon, instance, avant, indicateurs, risques, page, apport=False):
    return {"titre": titre, "recommandation": recommandation, "sinon": sinon, "instance": instance, "avant": avant,
            "indicateurs": indicateurs, "risques": risques, "page": page, "apport": apport}


_AUDIT = ("Relancer l'audit interne",
          "Confier une première mission à un cabinet externe, rattaché au comité d'audit.",
          "Personne d'indépendant ne vérifie que les contrôles fonctionnent.")

DECISIONS = {
    "sanlamallianz": [
        _d("Renforcer les fonds propres",
           "Approuver le plan de rétablissement et demander au Groupe le capital qui manque.",
           "Une faillite bancaire suffirait à faire passer la marge CIMA sous la limite.",
           CONSEIL, "2027-01-31", ["KRI-SCR"], ["FI01"], "/capital", apport=True),
        _d("Corriger les comptes avant la clôture",
           "Constituer la PGG manquante, corriger les provisions en anomalie et présenter à part le résultat récurrent.",
           "Le commissaire aux comptes peut émettre une réserve, et la marge affichée reste trop optimiste.",
           CONSEIL, "2027-01-31", ["KRI22", "KRI14", "KRI10"], ["RP01", "TV02", "OP01"], "/indicateurs"),
        _d("Bloquer les commissions des MNS sans convention",
           "Arrêter les paiements dès maintenant, puis suspendre le code de production si rien n'est signé.",
           "La compagnie vend par des intermédiaires non conformes et s'expose à une sanction.",
           COMITE, "2027-01-31", ["KRI09"], ["CO01"], "/indicateurs"),
        _d("Redresser ou réduire le réseau individuel",
           "Radier les agents sans vente depuis six mois et concentrer les moyens sur le réemploi des capitaux échus.",
           "Les capitaux échus quittent la compagnie, qui dépend encore plus de ses grands comptes.",
           COMITE, "2027-03-31", ["KRI07", "KRI08"], ["ST03", "ST01", "TV01"], "/strategies"),
        _d("Revoir les tarifs des contrats collectifs",
           "Relever les chargements au renouvellement et fixer un plafond de frais par produit.",
           "Chaque nouveau contrat creuse la perte sur les frais.",
           COMITE, "2027-03-31", ["KRI06"], ["TV05"], "/indicateurs"),
    ],
    "belife-vie": [
        _d("Réduire les participations d'assurance",
           "Suspendre tout nouvel achat et approuver un calendrier de cession.",
           "Une nouvelle perte de la filiale IARD toucherait directement les fonds propres.",
           CONSEIL, "2027-01-31", ["KRI15"], ["FI07", "FI06"], "/finances"),
        _d("Renforcer les fonds propres",
           "Approuver le plan de rétablissement et l'apport de l'actionnaire.",
           "Le scénario combiné ferait passer la marge CIMA sous la limite.",
           CONSEIL, "2027-01-31", ["KRI-SCR"], ["FI01"], "/capital", apport=True),
        _d("Baisser le taux garanti des nouveaux contrats",
           "Aligner le taux sur le rendement réel des placements et placer l'excédent de dépôts en obligations.",
           "La compagnie continue de promettre plus que ce que ses placements rapportent.",
           COMITE, "2027-03-31", ["KRI17", "KPI07"], ["TV03", "FI05"], "/indicateurs"),
        _d(*_AUDIT, CONSEIL, "2027-03-31", ["KRI23"], ["OP06", "RP01"], "/risques-nets"),
        _d("Solder les prestations en attente",
           "Régler d'abord les dossiers complets les plus anciens et rechercher les bénéficiaires.",
           "Les litiges avec les assurés augmentent au moment du changement de marque.",
           COMITE, "2027-03-31", ["KRI16"], ["OP04", "IM01"], "/indicateurs"),
    ],
    "belife-iard": [
        _d("Reconstituer les capitaux propres",
           "Convoquer l'assemblée extraordinaire et voter l'apport de l'actionnaire.",
           "Les capitaux propres restent sous la moitié du capital, ce qui peut conduire à la dissolution (OHADA).",
           CONSEIL, "2027-01-31", ["KRI07", "KRI-SCR"], ["FI02", "FI01"], "/capital", apport=True),
        _d("Redresser la branche santé",
           "Majorer ou résilier les contrats déficitaires et imposer l'accord préalable.",
           "Une nouvelle perte annuelle effacerait l'apport en capital.",
           CONSEIL, "2027-01-31", ["KRI04", "KRI06", "KPI04", "KPI-RORAC"], ["TN01", "TN08"], "/strategies"),
        _d("Ramener les placements dans les limites CIMA",
           "Transférer l'excédent de dépôts vers des OPCVM et ne pas renouveler les obligations à l'échéance.",
           "La CRCA peut constater deux dépassements et sanctionner la compagnie.",
           COMITE, "2027-01-31", ["KRI05", "KRI12"], ["FI03", "FI07"], "/finances"),
        _d(*_AUDIT, CONSEIL, "2027-03-31", ["KRI11"], ["OP04", "RP01"], "/risques-nets"),
        _d("Trancher le litige avec ENEO",
           "Négocier une transaction et fixer la provision avec le commissaire aux comptes.",
           "Une décision défavorable absorberait une part importante de la marge disponible.",
           CONSEIL, "2027-03-31", ["KRI14"], ["CO06"], "/indicateurs"),
    ],
}


def comite(pid, indicateurs, cap, preuves):
    """``indicateurs`` : évalués ; ``cap`` : résultat de ``capital`` ; ``preuves`` : résultat de ``controles``."""
    par_code = {i["code"]: i for i in indicateurs}
    cles = ("code", "nom", "valeur", "limite", "unite", "sens", "statut")
    decisions = [{**{k: v for k, v in d.items() if k != "apport"},
                  "indicateurs": [{k: par_code[c][k] for k in cles} for c in d["indicateurs"]],
                  "montant": cap["plan"]["apport"] if d["apport"] else None} for d in DECISIONS[pid]]
    constats = [{"risque": l["code"], "controle": t["controle"], "resultat": t["resultat"], "constat": t["constat"]}
                for l in preuves["risques"] for t in l["tests"] if t["constat"] and t["nature"] not in SANS_TEST]
    return {
        "decisions": decisions,
        "vote_suppose": bool(cap["votes"]),
        "limites": [{k: i[k] for k in cles} for i in indicateurs if i["statut"] == "rouge"],
        "defaillants": [c for c in constats if c["resultat"] == "defaillant"],
        "a_renforcer": sum(1 for c in constats if c["resultat"] == "a_renforcer"),
    }
