"""Étape 1 : contexte de SanlamAllianz Cameroun Assurances Vie.

La vision et la raison d'être du Groupe SanlamAllianz sont officielles (site du Groupe).
La vision et la mission de la filiale vie camerounaise sont des déclinaisons proposées par
l'équipe projet à partir du rapport d'activité 2025 ; elles ne sont pas des citations officielles.
Les sources web sont listées dans ``SOURCES`` (consultées en décembre 2026).
"""

IDENTITE = {
    "raison_sociale": "SanlamAllianz Cameroun Assurances Vie",
    "forme": "Société anonyme avec conseil d'administration, régie par le Code CIMA et l'Acte uniforme OHADA",
    "capital": "3 337 875 000 FCFA entièrement libéré",
    "siege": "Rue Dinde, Bonanjo, B.P. 267 Douala",
    "origine": "Fusion-absorption de Sanlam Life Insurance Cameroon (ex-Saham Life) par Allianz Cameroun "
               "Assurances Vie, effective en juillet 2024. L'entité absorbée apportait un actif net négatif "
               "d'environ −3,2 Mds FCFA, d'où un besoin de recapitalisation estimé à 3,35 Mds FCFA",
    "actionnariat": "Groupe SanlamAllianz (Sanlam Emerging Markets 51 %, Allianz Europe 49 % au niveau de la "
                    "holding africaine) ; BICEC représentée au conseil d'administration",
    "effectif": 64,
    "rang": "N°1 du marché vie camerounais en 2025 (31 % de part de marché)",
}

GROUPE = {
    "nom": "SanlamAllianz (Sanlam Allianz Africa Proprietary Limited)",
    "lancement": "Septembre 2023, après les autorisations réglementaires (accord signé en mai 2022)",
    "presence": "27 pays d'Afrique (hors Afrique du Sud)",
    "actionnariat": "Sanlam Emerging Markets 51 %, Allianz Europe 49 % (annonce du 20/12/2024 ; environ 60/40 auparavant)",
    "gouvernance": "Présidence du conseil tournant tous les deux ans entre Sanlam et Allianz",
    "vision_officielle": "To be the most admired financial services group in Africa "
                         "(« Être le groupe de services financiers le plus admiré d'Afrique »)",
    "raison_etre_officielle": "To empower generations to be financially confident, secure and prosperous "
                              "(« Permettre aux générations d'être financièrement confiantes, en sécurité et prospères »)",
    "ambition": "Figurer parmi les trois premiers acteurs, en part de marché et en rentabilité, sur ses marchés",
    "piliers": [
        "Leadership de marché et expansion",
        "Innovation produits et distribution",
        "Collaborateurs et culture",
        "Croissance durable et inclusive",
    ],
}

MARCHE_CAMEROUN_2025 = {
    "primes_totales_mds": 296.88, "croissance_totale": 0.0323,
    "non_vie_mds": 194.0, "compagnies_non_vie": 17,
    "vie_mds": 102.67, "croissance_vie": 0.055, "part_vie": 0.35, "compagnies_vie": 10,
    "vie_individuelle_mds": 52.19, "vie_collective_mds": 50.47,
    "top3_vie": 0.69,
    "rang_cima": "2e marché de la zone CIMA après la Côte d'Ivoire",
    "penetration": "≈ 1 % du PIB (rapport d'activité SAZ Vie 2025)",
}

ACTUALITES = [
    {"date": "2022-05-04", "titre": "Accord Sanlam–Allianz pour créer une coentreprise panafricaine", "source": "allianz_2022"},
    {"date": "2023-09-05", "titre": "Lancement de SanlamAllianz dans 27 pays africains", "source": "allianz_2023"},
    {"date": "2024-03-20", "titre": "Détails de la fusion-absorption Sanlam / Allianz au Cameroun (vie et non-vie)", "source": "ecomatin_fusion"},
    {"date": "2024-10-30", "titre": "Lancement d'« Access SecureFuture » (rente, prévoyance, épargne) avec Access Bank Cameroun", "source": "atlas_access"},
    {"date": "2024-12-20", "titre": "Allianz porte sa participation dans la holding africaine à 49 %", "source": "allianz_2024"},
    {"date": "2025-10-25", "titre": "Agrément CIMA de la Directrice générale de SanlamAllianz Cameroun Assurances Vie", "source": "ecomatin_dg"},
    {"date": "2026-01-07", "titre": "Lancement de l'application mobile MySAllia", "source": "financialafrik_app"},
    {"date": "2026-03-25", "titre": "Marché camerounais 2025 : ≈ 297 Mds FCFA de primes ; vie 102,7 Mds (+5,5 %), SAZ Vie > 31 %", "source": "ecomatin_marche"},
    {"date": "2026-07-23", "titre": "CIMA : distribution de dividendes conditionnée à la marge de solvabilité, aux fonds propres et à la couverture des engagements", "source": "atlas_dividendes"},
]

SOURCES = {
    "etats_cima_2025": {"titre": "États CIMA 2025 et rapports du dossier annuel 2025 – SanlamAllianz Cameroun Assurances Vie", "url": None, "type": "Document interne"},
    "groupe_site": {"titre": "SanlamAllianz – Our story (vision, raison d'être, piliers)", "url": "https://www.sanlamallianz.com/en/about-us/our-story", "type": "Site officiel"},
    "allianz_2022": {"titre": "Allianz – Sanlam and Allianz join forces to create African insurance giant (04/05/2022)", "url": "https://www.allianz.com/en/press/news/financials/stakes_investments/220504_Allianz-Sanlam-join-forces-to-create-African-insurance-giant.html", "type": "Communiqué"},
    "allianz_2023": {"titre": "Allianz – Newly launched SanlamAllianz to provide insurance and financial services in 27 African markets (05/09/2023)", "url": "https://www.allianz.com/en/mediacenter/news/financials/stakes_investments/230905_Allianz-SanlamAllianz-to-provide-insurance-and-financial-services.html", "type": "Communiqué"},
    "allianz_2024": {"titre": "Allianz – Allianz Europe BV increases its shareholding to 49% in Sanlam Allianz Africa (20/12/2024)", "url": "https://www.allianz.com/en/mediacenter/news/articles/241220-voluntary-announcement.html", "type": "Communiqué"},
    "ecomatin_fusion": {"titre": "EcoMatin – Assurances : détails sur la fusion-absorption de Sanlam et Allianz au Cameroun (20/03/2024)", "url": "https://ecomatin.net/assurances-details-sur-la-fusion-absorption-de-sanlam-et-allianz-au-cameroun", "type": "Presse"},
    "ecomatin_marche": {"titre": "EcoMatin – Assurances : le marché camerounais frôle 300 milliards FCFA en 2025 (25/03/2026)", "url": "https://ecomatin.net/assurances-le-marche-camerounais-frole-300-milliards-fcfa-en-2025-porte-par-lauto-et-la-sante", "type": "Presse"},
    "ecomatin_vie": {"titre": "EcoMatin – SanlamAllianz, Prudential et Wafa contrôlent 69 % du marché de l'assurance vie à fin 2025 (25/03/2026)", "url": "https://ecomatin.net/cameroun-sanlamallianz-prudential-et-wafa-controlent-69-du-marche-de-lassurance-vie-a-fin-2025", "type": "Presse"},
    "ecomatin_dg": {"titre": "EcoMatin – CIMA : Laya Sidibé obtient son agrément de DG de SanlamAllianz Cameroun Assurances Vie", "url": "https://ecomatin.net/cima-laya-sidibe-obtient-son-agrement-de-dg-de-sanlamallianz-cameroun-assurances-vie", "type": "Presse"},
    "atlas_access": {"titre": "Atlas Magazine – SanlamAllianz Assurances Vie and Access Bank introduce new bancassurance product (30/10/2024)", "url": "https://atlas-mag.net/en/articles/sanlamallianz-assurances-vie-and-access-bank-introduce-new-bancassurance-product-0", "type": "Presse"},
    "financialafrik_app": {"titre": "Financial Afrik – Cameroun : SanlamAllianz digitalise son offre avec une application mobile (07/01/2026)", "url": "https://www.financialafrik.com/2026/01/07/cameroun-sanlamallianz-digitalise-son-offre-avec-une-application-mobile/", "type": "Presse"},
    "atlas_dividendes": {"titre": "Atlas Magazine – CIMA : réformes réglementaires pour les dividendes et la micro-assurance (23/07/2026)", "url": "https://atlas-mag.net/fr/articles/cima-reformes-reglementaires-pour-les-dividendes-et-la-micro-assurance", "type": "Presse"},
}

# Déclinaison locale (proposition de l'équipe), alignée sur la vision officielle du Groupe.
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
