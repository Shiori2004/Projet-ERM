"""Stratégies et limites des nouveaux risques prioritaires (criticité brute ≥ 12) et réponses « 4T ».

Les 4T du cours : Réduire, Éviter, Transférer, Accepter. « Toute réponse doit être économique (coûter moins que
le risque évité) et en adéquation avec l'appétence de l'entreprise. »
"""

STRATEGIES = {
    "sanlamallianz": [
        {"risque": "CO05", "traitement": "Réduire", "actions": [
            {"action": "Tenir le registre des traitements de données, désigner un délégué à la protection des données et revoir les "
                       "conventions de partage avec les banques partenaires", "responsable": "Directeur Conformité, Risques, Contrôle & Qualité", "echeance": "2027-03-31"},
        ]},
        {"risque": "RP01", "traitement": "Réduire", "actions": [
            {"action": "Formaliser une procédure de clôture avec rapprochements PM / fichiers d'assurés et justification de chaque "
                       "compte d'attente, revue par l'actuariat avant envoi des états CIMA", "responsable": "Directeur Administratif et Financier", "echeance": "2027-03-31"},
        ]},
        {"risque": "ST09", "traitement": "Accepter / Réduire", "actions": [
            {"action": "Suivre un indicateur d'exposition à l'État (obligations d'État / actifs admis) et tester un scénario de "
                       "retard de paiement public dans le plan de capital", "responsable": "Comité d'investissement", "echeance": "2027-06-30"},
        ]},
    ],
    "belife-vie": [
        {"risque": "OP07", "traitement": "Réduire", "actions": [
            {"action": "Établir un plan de succession des postes clés (actuariat, finance, SI) et documenter les procédures héritées "
                       "de Prudential", "responsable": "Directeur général", "echeance": "2027-03-31"},
        ]},
        {"risque": "OP11", "traitement": "Réduire", "actions": [
            {"action": "Lier une partie des commissions à la persistance des contrats (reprise en cas de rachat avant 2 ans)", "responsable": "Directeur commercial", "echeance": "2027-06-30"},
        ]},
        {"risque": "CO05", "traitement": "Réduire", "actions": [
            {"action": "Registre des traitements, délégué à la protection des données et sécurisation des données de paiement mobile", "responsable": "Directeur Risque et Conformité", "echeance": "2027-03-31"},
        ]},
        {"risque": "RP01", "traitement": "Réduire", "actions": [
            {"action": "Publier des états CIMA vie à jour et faire certifier la première clôture sous le nouvel actionnaire", "responsable": "Directeur Administratif et Financier", "echeance": "2027-06-30"},
        ]},
        {"risque": "ST09", "traitement": "Accepter / Réduire", "actions": [
            {"action": "Plan de continuité par région (encaissements mobiles, agents de relais) pour les zones en crise", "responsable": "Directeur des Opérations", "echeance": "2027-06-30"},
        ]},
    ],
    "belife-iard": [
        {"risque": "TN08", "traitement": "Réduire", "actions": [
            {"action": "Introduire un ticket modérateur et des plafonds par famille d'actes dans les contrats santé au renouvellement", "responsable": "Directeur Technique", "echeance": "2027-03-31"},
        ]},
        {"risque": "TN09", "traitement": "Réduire", "actions": [
            {"action": "Indexer les tarifs santé et automobile sur un indice de coût des sinistres revu chaque semestre", "responsable": "Directeur Technique", "echeance": "2027-06-30"},
        ]},
        {"risque": "OP06", "traitement": "Réduire", "actions": [
            {"action": "Plan de succession et de formation pour les fonctions clés (technique, prestations, finance)", "responsable": "Directeur général", "echeance": "2027-03-31"},
        ]},
        {"risque": "OP08", "traitement": "Réduire", "actions": [
            {"action": "Contrôles a posteriori des factures des prestataires (échantillon mensuel) et déréférencement des abus", "responsable": "Directeur des Prestations", "echeance": "2027-03-31"},
        ]},
        {"risque": "CO04", "traitement": "Réduire", "actions": [
            {"action": "Cloisonner l'accès aux données médicales (médecin-conseil seul) et désigner un délégué à la protection des données", "responsable": "Directeur Risque et Conformité", "echeance": "2027-03-31"},
        ]},
        {"risque": "RP01", "traitement": "Réduire", "actions": [
            {"action": "Procédure de clôture trimestrielle (annulations, provisions) revue par un auditeur externe en attendant l'audit interne", "responsable": "Directeur Administratif et Financier", "echeance": "2027-03-31"},
        ]},
        {"risque": "ST06", "traitement": "Accepter / Réduire", "actions": [
            {"action": "Limiter les créances sur l'État et les entreprises publiques et suivre leur antériorité chaque mois", "responsable": "Directeur Administratif et Financier", "echeance": "2027-06-30"},
        ]},
    ],
}

LIMITES = {
    "sanlamallianz": [
        {"risque": "RP01", "limite": "Une procédure de clôture ne corrige pas les erreurs de données héritées des deux anciens systèmes.",
         "piste": "Faire auditer la qualité des données après la migration ORASS (échantillon de contrats)."},
        {"risque": "ST09", "limite": "Le risque pays ne peut pas être réduit par la compagnie : il ne peut qu'être mesuré.",
         "piste": "Intégrer le risque pays dans les stress tests et dans l'appétence (part maximale de l'État)."},
    ],
    "belife-vie": [
        {"risque": "OP11", "limite": "Reprendre les commissions peut faire partir des conseillers vers la concurrence.",
         "piste": "Associer la reprise à un bonus de persistance pour les meilleurs conseillers."},
        {"risque": "RP01", "limite": "Sans états récents, l'analyse de Belife Vie repose sur 2018.",
         "piste": "Obtenir les états CIMA 2024-2025 auprès de la compagnie ou de la DNA."},
    ],
    "belife-iard": [
        {"risque": "TN08", "limite": "Un ticket modérateur peut faire perdre des contrats d'entreprises.",
         "piste": "Proposer deux niveaux de garantie au lieu d'un ticket imposé."},
        {"risque": "CO04", "limite": "Les archives papier des prestataires échappent au contrôle de la compagnie.",
         "piste": "Dématérialiser les feuilles de soins et imposer des clauses de confidentialité."},
    ],
}

# --------------------------------------------------------------------------------------- 4T
# Fréquence annuelle et coût moyen associés aux niveaux des échelles (milieux de classe, hypothèses de l'équipe).
FREQUENCE = {1: 0.05, 2: 0.15, 3: 0.35, 4: 1.0, 5: 2.0}          # événements par an
COUT = {1: 25, 2: 150, 3: 625, 4: 2_000, 5: 5_000}                # millions de FCFA

# Risques pour lesquels un transfert existe ou est recommandé (réassurance, assurance), en plus du traitement principal.
TRANSFERTS = {
    "TV04": "Traités XL par tête et catastrophe", "TV09": "Traités XL par tête et catastrophe",
    "TN05": "Traité incendie (rétention 100 M)", "TN07": "Traité incendie et couverture catastrophe",
    "TN06": "Panel de réassureurs", "OP02": "Police cyber-risques", "OP09": "Assurance multirisque des locaux",
    "OP07": "Assurance multirisque des locaux",
}
# Risques hors tolérance ou d'activité à abandonner : éviter (retirer l'activité).
EVITEMENTS = {
    "CO01": "Suspendre les intermédiaires non conformes",
    "TN03": "Refuser les flottes automobile déficitaires",
}

T4 = [
    {"code": "Reduire", "libelle": "Réduire", "definition": "Diminuer la fréquence ou l'impact : contrôles internes, diversification, systèmes plus robustes, couverture."},
    {"code": "Eviter", "libelle": "Éviter", "definition": "Retirer l'activité ou le projet si le risque est hors tolérance (arrêter un produit, quitter un marché)."},
    {"code": "Transferer", "libelle": "Transférer", "definition": "Déplacer les conséquences vers un tiers : assurance, réassurance, titrisation, couverture."},
    {"code": "Accepter", "libelle": "Accepter", "definition": "Retenir le risque si l'impact est faible ou s'il fait partie du modèle d'affaires et reste dans l'appétence."},
]


def perte_attendue(proba, impact):
    return FREQUENCE[proba] * COUT[impact]


def reponses_4t(evalues, strategies):
    """Réponse 4T de chaque risque et test économique (coût du plan < perte évitée)."""
    par_risque = {s["risque"]: s for s in strategies}
    lignes = []
    for r in evalues:
        s = par_risque.get(r["code"])
        ts = []
        if s:
            for mot, code in (("Réduire", "Reduire"), ("Éviter", "Eviter"), ("Transférer", "Transferer"), ("Accepter", "Accepter")):
                if mot in s["traitement"]:
                    ts.append(code)
        elif r["zone_nette"] == "appetence":
            ts.append("Accepter")
        else:
            ts.append("Reduire")
        if r["code"] in TRANSFERTS and "Transferer" not in ts:
            ts.append("Transferer")
        if r["code"] in EVITEMENTS and "Eviter" not in ts:
            ts.append("Eviter")
        brute = perte_attendue(r["proba_brute"], r["impact_brut"])
        nette = perte_attendue(r["proba_nette"], r["impact_net"])
        lignes.append({
            "code": r["code"], "libelle": r["libelle"], "famille": r["famille"],
            "criticite_brute": r["criticite_brute"], "criticite_nette": r["criticite_nette"],
            "zone_brute": r["zone_brute"], "zone_nette": r["zone_nette"],
            "reponses": ts, "principale": ts[0],
            "justification": (s["traitement"] + " (plan d'action de l'étape 4)") if s else
                             ("Risque net dans la zone d'appétence : rétention et surveillance" if ts[0] == "Accepter"
                              else "Contrôles existants maintenus, suivi par KRI"),
            "transfert": TRANSFERTS.get(r["code"]), "evitement": EVITEMENTS.get(r["code"]),
            "perte_brute": round(brute), "perte_nette": round(nette), "perte_evitee": round(brute - nette),
            "plan": bool(s),
        })
    return lignes
