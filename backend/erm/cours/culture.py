"""Cube COSO, opportunités, culture du risque et plans de continuité d'activité (PCA).

Contenus tirés du cours ERM (ENSPY) et appliqués à chaque périmètre à partir des constats déjà présents dans le
registre (rapports de contrôle interne, états CIMA).
"""

CATEGORIES_COSO = [
    {"code": "strategique", "libelle": "Stratégiques", "definition": "Objectifs de haut niveau, alignés avec la mission et la vision."},
    {"code": "operationnel", "libelle": "Opérationnels", "definition": "Utilisation efficace et efficiente des ressources (performance, rentabilité)."},
    {"code": "reporting", "libelle": "Reporting", "definition": "Fiabilité des informations financières et non financières, internes et externes."},
    {"code": "conformite", "libelle": "Conformité", "definition": "Respect des lois et réglementations en vigueur."},
]

COMPOSANTES_COSO = [
    "Environnement interne", "Fixation des objectifs", "Identification des événements", "Évaluation des risques",
    "Réponse aux risques", "Activités de contrôle", "Information et communication", "Pilotage",
]

NIVEAUX = {
    "sanlamallianz": [
        {"code": "entite", "libelle": "Entité", "detail": "SanlamAllianz Vie dans son ensemble (direction générale, bilan)"},
        {"code": "division", "libelle": "Division", "detail": "Directions métiers : technique, opérations, finance, SI"},
        {"code": "unite", "libelle": "Unité commerciale", "detail": "Corporate, bancassurance, réseau d'agents, digital"},
        {"code": "filiale", "libelle": "Filiale / Groupe", "detail": "Liens avec le Groupe SanlamAllianz (actionnaire)"},
    ],
    "belife-vie": [
        {"code": "entite", "libelle": "Entité", "detail": "Belife Vie dans son ensemble"},
        {"code": "division", "libelle": "Division", "detail": "Directions technique, opérations, finance, SI"},
        {"code": "unite", "libelle": "Unité commerciale", "detail": "Réseau de conseillers, bancassurance"},
        {"code": "filiale", "libelle": "Filiale / Groupe", "detail": "Groupe Belife (famille Brown), filiale IARD, ex-Prudential"},
    ],
    "belife-iard": [
        {"code": "entite", "libelle": "Entité", "detail": "Belife IARD dans son ensemble"},
        {"code": "division", "libelle": "Division", "detail": "Branches santé, automobile, dommages ; directions support"},
        {"code": "unite", "libelle": "Unité commerciale", "detail": "Intermédiaires, prestataires, grands comptes"},
        {"code": "filiale", "libelle": "Filiale / Groupe", "detail": "Groupe Belife (famille Brown), filiale vie, ex-Prudential"},
    ],
}

# Risques positifs (« upside risks ») : le cours rappelle que l'ERM exploite aussi les opportunités.
OPPORTUNITES = {
    "sanlamallianz": [
        {"code": "OPP1", "libelle": "Vague de départs à la retraite des clients Corporate",
         "levier": "Transformer les capitaux de fin de carrière en rentes et en réemploi plutôt qu'en rachats (lié à TV01 et ST03).",
         "indicateur": "Taux de réemploi des capitaux échus (KRI08)"},
        {"code": "OPP2", "libelle": "Faible pénétration de l'assurance (≈ 1 % du PIB)",
         "levier": "Produits simples de prévoyance pour les ménages via la bancassurance et le paiement mobile.",
         "indicateur": "Part du segment Individuel et Digital dans le CA"},
        {"code": "OPP3", "libelle": "Taille et marque du Groupe après la fusion",
         "levier": "Leader du marché vie (31 %) : capacité à remporter les appels d'offres bancassurance (ex. Société Générale).",
         "indicateur": "Part de marché vie (KPI02)"},
    ],
    "belife-vie": [
        {"code": "OPP1", "libelle": "Nouvelle marque et actionnaire local",
         "levier": "Proximité avec les décideurs camerounais et décisions plus rapides qu'au sein d'un groupe international.",
         "indicateur": "Taux de rétention des contrats après le changement de marque"},
        {"code": "OPP2", "libelle": "Réseau de plus de 2 000 conseillers",
         "levier": "Vendre des garanties complémentaires et de la prévoyance au portefeuille existant.",
         "indicateur": "Nombre moyen de contrats par client"},
        {"code": "OPP3", "libelle": "Faible pénétration de l'assurance (≈ 1 % du PIB)",
         "levier": "Micro-assurance vie payée par mobile money.",
         "indicateur": "Primes collectées par paiement mobile"},
    ],
    "belife-iard": [
        {"code": "OPP1", "libelle": "Expertise en santé (46 % des primes)",
         "levier": "Devenir gestionnaire pour compte de tiers de régimes santé d'entreprises (revenus de gestion sans risque).",
         "indicateur": "Commissions de gestion perçues"},
        {"code": "OPP2", "libelle": "Synergies avec Belife Vie",
         "levier": "Offres combinées vie + santé pour les entreprises clientes.",
         "indicateur": "Nombre de clients communs"},
        {"code": "OPP3", "libelle": "Digitalisation de l'automobile",
         "levier": "Attestation et paiement en ligne pour réduire les coûts et les fraudes (lié à CO02).",
         "indicateur": "Part des polices émises en ligne"},
    ],
}

# ------------------------------------------------------------------------------- Culture du risque
PILIERS = ["Transparence", "Responsabilité", "Compétence", "Diversité", "Intégration", "Leadership"]
NOTES = {1: "Faible", 2: "À renforcer", 3: "Satisfaisant", 4: "Fort"}

ENQUETE = [
    {"n": 1, "question": "Est-il important de « libérer la parole » (lever les tabous) sur les risques et les erreurs ?", "pilier": "Transparence"},
    {"n": 2, "question": "Comment les salariés voient-ils l'exemple donné par les dirigeants ?", "pilier": "Leadership"},
    {"n": 3, "question": "Les salariés se sentent-ils responsables de la gestion des risques ?", "pilier": "Responsabilité"},
    {"n": 4, "question": "Les contrôles de risque sont-ils respectés ?", "pilier": "Responsabilité"},
    {"n": 5, "question": "Les bonus incitent-ils à des comportements risqués ?", "pilier": "Intégration"},
]
ECHELLE_ENQUETE = "Réponses de 1 (pas du tout d'accord) à 5 (tout à fait d'accord), anonymes, par direction ; score cible ≥ 4."

INDICATEURS_CULTURE = [
    {"nom": "Salariés formés aux risques et à la conformité dans l'année", "cible": "≥ 90 %", "pilier": "Compétence"},
    {"nom": "Incidents déclarés par les opérationnels (base d'incidents)", "cible": "En hausse la première année (signe de parole libérée)", "pilier": "Transparence"},
    {"nom": "Délai de remontée d'un incident majeur au comité des risques", "cible": "≤ 48 heures", "pilier": "Transparence"},
    {"nom": "Recommandations d'audit closes dans les délais", "cible": "≥ 80 %", "pilier": "Responsabilité"},
    {"nom": "Part de la rémunération variable liée à des critères de risque", "cible": "≥ 20 % pour les cadres dirigeants", "pilier": "Intégration"},
    {"nom": "Score moyen de l'enquête culture (5 questions)", "cible": "≥ 4 sur 5", "pilier": "Leadership"},
]

DIAGNOSTIC = {
    "sanlamallianz": [
        {"pilier": "Transparence", "note": 3, "constat": "Le rapport de contrôle interne 2025 expose franchement les anomalies (provisions injustifiées, positions fictives).",
         "action": "Créer une base d'incidents ouverte à tous les salariés."},
        {"pilier": "Responsabilité", "note": 3, "constat": "Chaque risque a un propriétaire ; 16 des 19 recommandations de contrôle sont closes.",
         "action": "Inscrire les objectifs de maîtrise des risques dans l'évaluation annuelle des propriétaires."},
        {"pilier": "Compétence", "note": 2, "constat": "Petite équipe (64 personnes) et fonctions techniques concentrées sur peu de personnes (OP07).",
         "action": "Plan de formation actuarielle et conformité ; binômes sur les postes clés."},
        {"pilier": "Diversité", "note": 2, "constat": "Deux cultures d'entreprise à fusionner (ex-Allianz, ex-Saham) ; procédures non harmonisées (CO04).",
         "action": "Ateliers croisés de cartographie des risques entre anciennes équipes."},
        {"pilier": "Intégration", "note": 2, "constat": "Rémunération des intermédiaires au volume (OP11) ; pas de lien bonus / risques documenté.",
         "action": "Introduire des critères de qualité (persistance, conformité) dans les commissions et les bonus."},
        {"pilier": "Leadership", "note": 3, "constat": "Gouvernance Groupe structurée ; budget 2026 sans dividende pour renforcer la solvabilité.",
         "action": "Déclaration d'appétence au risque signée par le conseil et diffusée à tous."},
    ],
    "belife-vie": [
        {"pilier": "Transparence", "note": 2, "constat": "Aucun état CIMA vie récent disponible ; information limitée depuis la scission.",
         "action": "Publier un rapport annuel complet sous le nouvel actionnaire."},
        {"pilier": "Responsabilité", "note": 2, "constat": "Fonctions de contrôle fournies par Prudential jusqu'en 2025 (OP06), à reconstruire.",
         "action": "Nommer un propriétaire pour chaque risque du registre et le faire valider par le conseil."},
        {"pilier": "Compétence", "note": 2, "constat": "Départ des équipes liées à Prudential (OP07).",
         "action": "Plan de succession et formation des nouveaux responsables."},
        {"pilier": "Diversité", "note": 3, "constat": "Mélange d'anciens de Prudential et de nouveaux profils locaux.",
         "action": "Associer les deux cultures dans le comité des risques."},
        {"pilier": "Intégration", "note": 2, "constat": "Réseau de plus de 2 000 conseillers rémunérés à la commission (OP11).",
         "action": "Commissions liées à la persistance des contrats."},
        {"pilier": "Leadership", "note": 2, "constat": "Nouvel actionnaire familial ; gouvernance des risques encore à formaliser.",
         "action": "Le conseil définit et publie l'appétence au risque (ISAP 6)."},
    ],
    "belife-iard": [
        {"pilier": "Transparence", "note": 2, "constat": "Dégradation du résultat 2025 découverte à la clôture (RP02).",
         "action": "Reporting mensuel de la sinistralité par branche au comité des risques."},
        {"pilier": "Responsabilité", "note": 1, "constat": "Aucune mission d'audit interne en 2025 (OP04) ; sanction pour intermédiaires non autorisés.",
         "action": "Reconstituer la 3e ligne et suivre la clôture des recommandations."},
        {"pilier": "Compétence", "note": 2, "constat": "12 recrues et 6 départs en 2025 (OP06).",
         "action": "Parcours d'intégration incluant les risques et la conformité."},
        {"pilier": "Diversité", "note": 3, "constat": "Équipe renouvelée, nouveaux points de vue.",
         "action": "Revue contradictoire des tarifs par une personne extérieure à la direction technique."},
        {"pilier": "Intégration", "note": 1, "constat": "Course au volume en automobile malgré les pertes (OP10, TN03).",
         "action": "Objectifs commerciaux exprimés en marge technique et non en primes."},
        {"pilier": "Leadership", "note": 2, "constat": "3 administrateurs démissionnaires ; 3 réunions du conseil en 2025.",
         "action": "Comité des risques du conseil réuni chaque trimestre."},
    ],
}

ISAP6 = [
    "La culture et le système de rémunération génèrent-ils, amplifient-ils ou atténuent-ils les risques ?",
    "Existe-t-il un processus d'escalade des risques et d'alerte (whistleblowing) ?",
    "La direction est-elle prête à mettre en œuvre des mesures d'atténuation si nécessaire ?",
]

# ------------------------------------------------------------------------------- Plans de continuité d'activité
PCA = {
    "sanlamallianz": [
        {"scenario": "Cyberattaque ou panne du système de gestion", "risques": ["OP02", "OP01", "OP10"],
         "activites": "Encaissement des primes, paiement des prestations, calcul des provisions", "dmia": "48 heures",
         "secours": "Sauvegarde hors site quotidienne, retour sur AALIS en lecture seule pendant la migration, procédure manuelle de paiement des sinistres urgents",
         "responsable": "Directeur des Systèmes d'information", "test": "Exercice de bascule semestriel"},
        {"scenario": "Indisponibilité du siège de Bonanjo", "risques": ["OP09", "ST09"],
         "activites": "Accueil des clients, gestion des contrats, trésorerie", "dmia": "5 jours",
         "secours": "Télétravail des fonctions support, site de repli chez un partenaire du Groupe, archives numérisées",
         "responsable": "Directeur général", "test": "Exercice annuel d'évacuation et de télétravail"},
        {"scenario": "Rachats massifs ou crise de liquidité", "risques": ["TV01", "FI04", "IM03"],
         "activites": "Paiement des rachats sans vente d'actifs en perte", "dmia": "Paiement dans les délais contractuels",
         "secours": "Réserve de liquidité (dépôts à vue), ligne de crédit Groupe, communication de crise",
         "responsable": "Directeur Administratif et Financier", "test": "Stress test de liquidité annuel"},
        {"scenario": "Pandémie", "risques": ["TV04", "TV09", "OP07"],
         "activites": "Règlement des sinistres décès, continuité des équipes", "dmia": "Aucune interruption",
         "secours": "Traité catastrophe, télétravail, suppléants désignés pour chaque poste clé",
         "responsable": "Directeur des Opérations", "test": "Revue annuelle du plan"},
    ],
    "belife-vie": [
        {"scenario": "Perte des outils fournis par Prudential", "risques": ["OP06", "OP10", "OP02"],
         "activites": "Gestion des contrats, encaissements mobiles", "dmia": "72 heures",
         "secours": "Copie des données sur un serveur propre, contrat de réversibilité, procédure manuelle d'encaissement",
         "responsable": "Directeur des Systèmes d'information", "test": "Test de restauration trimestriel"},
        {"scenario": "Indisponibilité du siège", "risques": ["OP09", "ST09"],
         "activites": "Gestion des contrats, paiement des prestations", "dmia": "5 jours",
         "secours": "Agences régionales comme sites de repli, archives numérisées",
         "responsable": "Directeur général", "test": "Exercice annuel"},
        {"scenario": "Crise de confiance après le changement de marque", "risques": ["ST06", "IM02", "IM03", "TV01"],
         "activites": "Rétention des contrats, paiement des rachats", "dmia": "Réponse publique sous 24 heures",
         "secours": "Cellule de communication de crise, message aux conseillers, réserve de liquidité",
         "responsable": "Directeur marketing et communication", "test": "Simulation annuelle de crise médiatique"},
    ],
    "belife-iard": [
        {"scenario": "Panne du système ou cyberattaque", "risques": ["OP01", "OP02"],
         "activites": "Émission des attestations automobiles, prise en charge santé (tiers payant)", "dmia": "24 heures",
         "secours": "Attestations de secours numérotées, liste des assurés santé transmise aux prestataires",
         "responsable": "Directeur des Systèmes d'information", "test": "Exercice de bascule semestriel"},
        {"scenario": "Catastrophe naturelle (inondation à Douala)", "risques": ["TN07", "TN05", "OP07"],
         "activites": "Déclaration et règlement des sinistres en masse", "dmia": "Cellule de crise ouverte sous 48 heures",
         "secours": "Experts mobilisés à l'avance, avances sur sinistres, déclaration immédiate aux réassureurs",
         "responsable": "Directeur des Prestations", "test": "Exercice annuel avec les réassureurs"},
        {"scenario": "Défaillance du réseau de prestataires santé", "risques": ["OP08", "TN08"],
         "activites": "Accès aux soins des assurés", "dmia": "48 heures",
         "secours": "Prestataires de remplacement conventionnés, remboursement direct des assurés",
         "responsable": "Directeur des Prestations", "test": "Revue annuelle du réseau"},
    ],
}
