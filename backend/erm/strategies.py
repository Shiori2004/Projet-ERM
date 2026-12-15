"""Étape 4 : stratégies de maîtrise des risques prioritaires (criticité brute ≥ 12).

Les échéances reprennent, quand ils existent, les engagements des rapports 2025
(migration ORASS au T1 2026, remédiation IT au 30/06/2026, conventions MNS au 30/04/2026…).
"""

STRATEGIES = [
    {"risque": "TV01", "traitement": "Réduire", "actions": [
        {"action": "Mettre en place un suivi mensuel des rachats par client Corporate avec alerte au-delà de 8 % de l'encours", "responsable": "Directeur des Opérations", "echeance": "2026-03-31"},
        {"action": "Proposer des solutions de rente et de réemploi aux salariés partant à la retraite (sessions « retraite 55+ »)", "responsable": "Directeur Distribution", "echeance": "2026-06-30"},
    ]},
    {"risque": "TV02", "traitement": "Réduire", "actions": [
        {"action": "Reprendre la provision injustifiée de 936 M et apurer les positions fictives IROKO (227 M)", "responsable": "Directeur Actuariat et Technique", "echeance": "2026-03-31"},
        {"action": "Calculer et constituer la PGG du portefeuille ex-Allianz ; inventaire des PM adhérent par adhérent", "responsable": "Directeur Actuariat et Technique", "echeance": "2026-12-31"},
    ]},
    {"risque": "TV05", "traitement": "Réduire", "actions": [
        {"action": "Revoir la tarification (chargements) des contrats collectifs décès et épargne lors des renouvellements", "responsable": "Directeur Actuariat et Technique", "echeance": "2026-09-30"},
        {"action": "Réaliser une analyse analytique des coûts par produit pour cibler les frais", "responsable": "Directeur Administratif et Financier", "echeance": "2026-06-30"},
    ]},
    {"risque": "FI01", "traitement": "Réduire", "actions": [
        {"action": "Mettre en réserve l'intégralité du résultat 2025 (pas de dividende) pour viser 129 % de marge en 2026", "responsable": "Conseil d'administration", "echeance": "2026-04-30"},
        {"action": "Élaborer un plan de capital à 3 ans avec scénarios de stress (rachats, baisse des plus-values)", "responsable": "Directeur Administratif et Financier", "echeance": "2026-06-30"},
    ]},
    {"risque": "FI02", "traitement": "Réduire", "actions": [
        {"action": "Fixer des limites internes par émetteur et par pays (au plus 10 % des actifs admis hors État du Cameroun)", "responsable": "Comité d'investissement", "echeance": "2026-06-30"},
    ]},
    {"risque": "FI03", "traitement": "Réduire", "actions": [
        {"action": "Plafonner les dépôts à 25 % des engagements et à 20 % par banque, selon une notation interne des banques", "responsable": "Chef du département Investissements & Trésorerie", "echeance": "2026-06-30"},
    ]},
    {"risque": "OP01", "traitement": "Réduire", "actions": [
        {"action": "Réaliser une recette complète et une double exécution AALIS / ORASS avant le basculement définitif", "responsable": "Directeur des Systèmes d'information", "echeance": "2026-04-26"},
        {"action": "Faire certifier les provisions post-migration par l'actuariat et le commissaire aux comptes", "responsable": "Directeur Actuariat et Technique", "echeance": "2026-06-30"},
    ]},
    {"risque": "OP02", "traitement": "Réduire / Transférer", "actions": [
        {"action": "Finaliser la GRC IT, tester le plan de continuité (BCM) et déployer un SIEM", "responsable": "Directeur des Systèmes d'information", "echeance": "2026-06-30"},
        {"action": "Étudier une police cyber-risques avec le Groupe", "responsable": "Directeur Conformité, Risques, Contrôle & Qualité", "echeance": "2026-09-30"},
    ]},
    {"risque": "OP04", "traitement": "Réduire", "actions": [
        {"action": "Suivre un tableau des délais de règlement avec alerte à J+15 et objectif de 100 % dans les délais CIMA", "responsable": "Directeur des Opérations", "echeance": "2026-03-31"},
    ]},
    {"risque": "CO01", "traitement": "Réduire / Éviter", "actions": [
        {"action": "Signer les conventions et obtenir l'agrément DNA de tous les MNS actifs ; suspendre les MNS non conformes", "responsable": "Responsable Réseau commercial", "echeance": "2026-04-30"},
    ]},
    {"risque": "ST01", "traitement": "Réduire", "actions": [
        {"action": "Fixer une limite d'appétence : Corporate ≤ 60 % du CA et aucun client > 10 % du CA d'ici 2028", "responsable": "Directeur général", "echeance": "2026-12-31"},
        {"action": "Mettre en place un plan de fidélisation des 10 premiers comptes (revue annuelle DG)", "responsable": "Directeur Distribution", "echeance": "2026-06-30"},
    ]},
    {"risque": "ST02", "traitement": "Réduire", "actions": [
        {"action": "Accélérer les nouveaux partenariats (Ecobank, UBC, BGFI, CECAW) pour atteindre 8,2 Mds en bancassurance", "responsable": "Directeur Distribution", "echeance": "2026-12-31"},
    ]},
    {"risque": "ST03", "traitement": "Réduire", "actions": [
        {"action": "Créer un bonus structurel de réemploi (1 % de la prime) et anticiper les départs avec les DRH clients 12 mois à l'avance", "responsable": "Directeur des Opérations", "echeance": "2026-03-31"},
        {"action": "Recruter et animer le réseau : passer à 182 agents actifs", "responsable": "Responsable Réseau commercial", "echeance": "2026-12-31"},
    ]},
    {"risque": "ST04", "traitement": "Réduire", "actions": [
        {"action": "Lancer les produits en unités de compte et les simulateurs MySallia", "responsable": "Directeur Distribution", "echeance": "2026-09-30"},
    ]},
    {"risque": "IM01", "traitement": "Réduire", "actions": [
        {"action": "Solder les litiges anciens (dont BEAC) et créer un comité trimestriel des réclamations", "responsable": "Directeur général", "echeance": "2026-06-30"},
    ]},
]
