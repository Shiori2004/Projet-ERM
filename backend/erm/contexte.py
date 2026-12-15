"""Étape 1 : contexte de SanlamAllianz Cameroun Assurances Vie.

La vision et la mission ci-dessous sont des formulations proposées par l'équipe projet,
déduites du rapport d'activité 2025 ; elles ne sont pas des citations officielles.
"""

IDENTITE = {
    "raison_sociale": "SanlamAllianz Cameroun Assurances Vie",
    "forme": "Société anonyme avec conseil d'administration, régie par le Code CIMA et l'Acte uniforme OHADA",
    "capital": "3 337 875 000 FCFA entièrement libéré",
    "siege": "Rue Dinde, Bonanjo, B.P. 267 Douala",
    "origine": "Joint-venture issue de la fusion d'Allianz Cameroun Assurances Vie et de Sanlam Assurance "
               "Cameroun Vie (ex-Saham Life), effective en juillet 2024",
    "actionnariat": "Groupe SanlamAllianz (Sanlam et Allianz), BICEC administrateur",
    "effectif": 64,
    "rang": "N°1 du marché vie camerounais en 2025 (31 % de part de marché)",
}

VISION = (
    "Être l'assureur vie de référence au Cameroun, reconnu pour la solidité de ses engagements "
    "envers les assurés et pour une croissance rentable portée par l'innovation et le digital."
)

MISSION = (
    "Protéger les familles et les salariés camerounais et les aider à constituer leur épargne et leur "
    "retraite, en offrant des solutions de prévoyance, d'épargne et de retraite fiables, accessibles par "
    "tous les canaux (entreprises, banques, réseau, digital), dans le respect du Code CIMA."
)

OBJECTIFS_STRATEGIQUES = [
    {
        "code": "OS1",
        "titre": "Consolider le leadership par une croissance rentable et diversifiée",
        "cibles": [
            "Chiffre d'affaires 2026 : 34,9 Mds FCFA (+9 %)",
            "Part de marché vie ≥ 31 %",
            "Rééquilibrer le mix : Bancassurance 8,2 Mds, Individuel 4,5 Mds",
        ],
    },
    {
        "code": "OS2",
        "titre": "Renforcer la solidité financière et la conformité prudentielle",
        "cibles": [
            "Marge de solvabilité 2026 : 129 % (109 % en 2025)",
            "Couverture des engagements réglementés ≥ 104 %",
            "Résultat net récurrent ≥ 1,5 Md FCFA",
        ],
    },
    {
        "code": "OS3",
        "titre": "Réussir l'intégration post-fusion et la transformation digitale",
        "cibles": [
            "Migration AALIS → ORASS finalisée au T1 2026",
            "Plan de remédiation IT clôturé au 30/06/2026",
            "Déploiement MySallia Corporate et Power BI en 2026",
        ],
    },
]

# Écosystème interne : organigramme reconstitué (fiche RG, rapports 2025).
ECOSYSTEME_INTERNE = {
    "gouvernance": [
        {"organe": "Conseil d'administration", "role": "Arrête les comptes, approuve les politiques Groupe, "
                                                        "le budget et les rapports réglementaires (4 sessions en 2025)."},
        {"organe": "Direction générale", "role": "Pilotage stratégique et opérationnel ; responsable du contrôle interne."},
        {"organe": "Direction générale adjointe", "role": "Appui à la DG, supervision transverse."},
        {"organe": "Audit interne (Groupe)", "role": "3e ligne de défense, rattachement fonctionnel au CA."},
    ],
    "processus": {
        "management": [
            "Pilotage stratégique et budgétaire (Strategic Dialogue Groupe)",
            "Gestion des risques, conformité, contrôle et qualité",
            "Gestion actif-passif et du capital",
        ],
        "operationnels": [
            "Conception et tarification des produits (Actuariat)",
            "Distribution : Corporate, Bancassurance, réseau d'agents, digital (MTN Ayo)",
            "Souscription et gestion des contrats",
            "Prestations : rachats, capitaux échus, sinistres décès",
            "Provisionnement technique et réassurance",
            "Placements et trésorerie",
        ],
        "support": [
            "Comptabilité et reporting réglementaire (états CIMA)",
            "Systèmes d'information (ORASS, AALIS, MySallia, sécurité IT)",
            "Ressources humaines",
            "Juridique",
            "Moyens généraux",
        ],
    },
    "directions": [
        {"nom": "Direction Distribution", "activites": ["Bancassurance", "Corporate", "Réseau / agences", "Digital (MTN Ayo)"]},
        {"nom": "Direction des Opérations", "activites": ["Souscription", "Gestion des contrats", "Prestations (rachats, décès)"]},
        {"nom": "Direction Actuariat et Technique", "activites": ["Tarification", "Provisions", "Réassurance"]},
        {"nom": "Direction Administrative et Financière", "activites": ["Comptabilité", "Investissements & trésorerie", "Moyens généraux"]},
        {"nom": "Conformité, Risques, Contrôle & Qualité", "activites": ["2e ligne de défense", "LBC/FT", "Juridique"]},
        {"nom": "Systèmes d'information", "activites": ["ORASS / AALIS", "MySallia", "Sécurité IT"]},
    ],
}

SWOT = {
    "forces": [
        "Leader du marché vie (31 %), croissance de 13 %",
        "Soutien de deux groupes internationaux (Allianz et Sanlam)",
        "Corporate très performant (+21 %, 111 % du budget)",
        "Frais généraux maîtrisés (14,2 % du CA)",
        "Trois lignes de défense et politiques du Groupe adoptées",
    ],
    "faiblesses": [
        "Forte dépendance au Corporate (67 % du CA) et à quelques grands comptes",
        "Réseau individuel peu actif (24 agents actifs sur 293) ; réemploi en baisse de 50 %",
        "Résultat 2025 porté par environ 0,9 Md d'éléments non récurrents",
        "Marge de solvabilité juste suffisante (109 %, surplus de 0,69 Md)",
        "Migration SI inachevée, GRC IT à finaliser, écarts de provisions entre systèmes",
    ],
    "opportunites": [
        "Pénétration de l'assurance d'environ 1 % : fort potentiel",
        "Nouveaux partenaires de bancassurance (Ecobank, UBC, BGFI, CECAW)",
        "Produits en unités de compte et retraite complémentaire",
        "Digital : MySallia, MTN/HospiCare, simulateurs en ligne",
        "Développement du Grand Nord ; inflation en baisse",
    ],
    "menaces": [
        "Nouveaux entrants (Afrilife, Chanas Vie) ; Prudential proche (26 %)",
        "Tensions de liquidité chez les banques partenaires (SG, UBA)",
        "Exposition souveraine et sensibilité aux taux BEAC",
        "Hausse des rachats (départs à la retraite) et délais CIMA plus stricts",
        "Cybermenaces ; perte possible de l'appel d'offres SGC (portefeuille de 4,3 Mds)",
    ],
}

PARTIES_PRENANTES = [
    {"nom": "Actionnaires (Groupe SanlamAllianz, BICEC)", "type": "Interne", "attentes": "Rentabilité, dividendes, respect des politiques Groupe", "pouvoir": 5, "interet": 5},
    {"nom": "Conseil d'administration", "type": "Interne", "attentes": "Pilotage des risques, conformité, information fiable", "pouvoir": 5, "interet": 5},
    {"nom": "Direction générale et comité de direction", "type": "Interne", "attentes": "Atteinte du budget, intégration réussie", "pouvoir": 5, "interet": 5},
    {"nom": "Personnel (64 collaborateurs)", "type": "Interne", "attentes": "Stabilité post-fusion, formation, rémunération", "pouvoir": 2, "interet": 4},
    {"nom": "Régulateurs (CIMA / CRCA, DNA – MINFI)", "type": "Externe", "attentes": "Solvabilité, couverture des engagements, LBC/FT", "pouvoir": 5, "interet": 4},
    {"nom": "Assurés individuels et bénéficiaires", "type": "Externe", "attentes": "Paiement rapide des prestations, rendement de l'épargne", "pouvoir": 2, "interet": 5},
    {"nom": "Entreprises clientes (Corporate : SABC, SONARA…)", "type": "Externe", "attentes": "Gestion de la retraite complémentaire / IFC, service", "pouvoir": 4, "interet": 4},
    {"nom": "Banques partenaires (SGC, UBA, BICEC, Ecobank…)", "type": "Externe", "attentes": "Produits emprunteur, commissions, liquidité", "pouvoir": 4, "interet": 3},
    {"nom": "Intermédiaires (agents, MNS, courtiers)", "type": "Externe", "attentes": "Commissions, outils, habilitations", "pouvoir": 3, "interet": 4},
    {"nom": "Réassureurs (Africa Re, SanlamAllianz Re, CICA Re)", "type": "Externe", "attentes": "Qualité de souscription, paiement des PMD", "pouvoir": 3, "interet": 2},
    {"nom": "Commissaire aux comptes (KPMG)", "type": "Externe", "attentes": "Comptes sincères et justifiés", "pouvoir": 3, "interet": 3},
    {"nom": "Prestataires IT (Orsys…)", "type": "Externe", "attentes": "Cadrage clair de la migration ORASS", "pouvoir": 2, "interet": 2},
    {"nom": "ASAC et concurrents", "type": "Externe", "attentes": "Concurrence loyale, statistiques de marché", "pouvoir": 2, "interet": 2},
]
