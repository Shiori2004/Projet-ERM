"""Risques ajoutés grâce aux outils d'identification du cours ERM (ENSPY, M2 Actuariat).

Sources dans le cours :
- cube COSO (objectifs stratégiques, opérationnels, de reporting et de conformité × niveaux de l'organisation) ;
- taxonomie des risques (hasard, financiers, opérationnels, stratégiques) et risque opérationnel de Bâle II
  (personnes et crime, technologie et cyber, légal et réglementaire) ;
- décomposition du risque biométrique (niveau, tendance, volatilité, échantillonnage) ;
- risque lié aux personnes (risque d'agence, biais cognitifs, aléa moral).

Chaque risque porte ``origine = "cours"`` et ``outil_cours`` (l'outil qui l'a fait émerger). Les notations
suivent les mêmes échelles 1 à 5 que le registre initial. Les codes vie sont communs à SanlamAllianz Vie et à
Belife Vie (même code = même risque). Quand aucune donnée chiffrée n'existe, ``donnee`` le dit.
"""

COSO = "Cube COSO"
TAXO = "Taxonomie des risques"
BALE = "Risque opérationnel (Bâle II)"
BIO = "Décomposition du risque biométrique"
PERS = "Risque lié aux personnes"

INFLATION = "inflation au Cameroun au-dessus du critère CEMAC de 3 % en 2023 et 2024 (INS)"
LOI_DONNEES = ("loi n° 2024/017 du 23 décembre 2024 sur la protection des données à caractère personnel, "
               "en vigueur depuis le 23 juin 2026")


def N(code, libelle, description, causes, consequences, processus, objectifs, approche, donnee,
      brut, controles, efficacite, net, proprietaire, outil, coso, niveau):
    return {
        "code": code, "famille": code[:2], "libelle": libelle, "description": description,
        "causes": causes, "consequences": consequences, "processus": processus, "objectifs": objectifs,
        "approche": approche, "donnee": donnee,
        "proba_brute": brut[0], "impact_brut": brut[1], "controles": controles, "efficacite": efficacite,
        "proba_nette": net[0], "impact_net": net[1], "proprietaire": proprietaire,
        "origine": "cours", "outil_cours": outil, "coso": coso, "niveau": niveau,
    }


# Textes communs aux deux compagnies vie (les données et notations diffèrent).
_VIE = {
    "TV07": ("Tables de mortalité inadaptées (risque de niveau)",
             "La mortalité réelle du portefeuille s'écarte durablement des tables réglementaires utilisées pour tarifer et provisionner.",
             ["Tables CIMA non recalibrées sur l'expérience propre", "Portefeuilles hétérogènes (fusions, réseaux différents)"],
             ["Tarifs décès insuffisants", "Provisions mal évaluées"],
             ("operationnel", "Tarification"), ["OS2"], "descendante", BIO, "operationnel", "division"),
    "TV08": ("Longévité sur les rentes (risque de tendance)",
             "Amélioration continue de l'espérance de vie (« rectangularisation » des courbes de survie, modèle de Lee-Carter) "
             "qui renchérit les rentes viagères.",
             ["Développement de rentes de retraite", "Tables figées"],
             ["Provisions de rentes insuffisantes", "Perte sur toute la durée des rentes"],
             ("operationnel", "Provisionnement technique"), ["OS2"], "descendante", BIO, "operationnel", "division"),
    "TV09": ("Volatilité et échantillonnage de la sinistralité",
             "Fluctuations aléatoires de la charge décès d'une année sur l'autre, fortes sur un portefeuille concentré ou de petite taille.",
             ["Grands capitaux sur quelques têtes", "Nombre d'assurés trop faible pour la loi des grands nombres"],
             ["Résultat volatil", "Dépassement ponctuel du budget sinistres"],
             ("operationnel", "Souscription et prestations décès"), ["OS2"], "ascendante", BIO, "operationnel", "division"),
    "FI08": ("Inflation",
             "Hausse générale des prix qui augmente les frais de gestion et réduit le rendement réel de l'épargne des assurés.",
             ["Inflation importée", "Hausse des salaires et des loyers"],
             ["Frais supérieurs aux chargements", "Épargne moins attractive, rachats"],
             ("management", "Gestion actif-passif"), ["OS2"], "descendante", TAXO, "operationnel", "entite"),
    "FI09": ("Change (parité du FCFA)",
             "Remise en cause de la parité fixe FCFA / euro ou flux en devises (réassurance, prestations de services étrangers).",
             ["Réforme monétaire de la zone CEMAC", "Tensions sur les réserves de change"],
             ["Perte de valeur des actifs en FCFA pour l'actionnaire", "Renchérissement de la réassurance"],
             ("management", "Gestion actif-passif"), ["OS2"], "descendante", TAXO, "operationnel", "entite"),
    "FI10": ("Taux d'intérêt et réinvestissement",
             "Baisse des rendements des nouveaux titres publics CEMAC qui réduit l'écart entre rendement des actifs et taux servi.",
             ["Politique monétaire de la BEAC", "Marché obligataire étroit"],
             ["Marge financière réduite", "Taux servi non tenable"],
             ("operationnel", "Placements et trésorerie"), ["OS2"], "descendante", TAXO, "operationnel", "entite"),
    "OP07": ("Dépendance aux personnes clés et rotation du personnel",
             "Départ ou indisponibilité de collaborateurs clés (actuariat, investissements, SI) sans relève formée.",
             ["Petite équipe technique", "Concurrence pour les profils qualifiés"],
             ["Perte de savoir-faire", "Retards et erreurs"],
             ("support", "Ressources humaines"), ["OS3"], "ascendante", BALE, "operationnel", "entite"),
    "OP08": ("Erreurs de traitement et de saisie",
             "Erreurs humaines dans la saisie des contrats, des encaissements ou des prestations.",
             ["Saisies manuelles", "Volume de dossiers", "Changement d'outil"],
             ["Prestations erronées", "Écarts comptables à régulariser"],
             ("operationnel", "Gestion des contrats et prestations"), ["OS2"], "ascendante", BALE, "operationnel", "division"),
    "OP09": ("Sinistre sur les locaux ou événement externe",
             "Incendie, inondation, troubles ou coupure prolongée d'électricité touchant le siège et les archives.",
             ["Activité concentrée au siège", "Archives papier"],
             ["Interruption de l'activité", "Perte de dossiers"],
             ("support", "Moyens généraux"), ["OS3"], "descendante", TAXO, "operationnel", "entite"),
    "OP10": ("Défaillance d'un prestataire externe",
             "Défaillance d'un prestataire essentiel (éditeur du système de gestion, opérateur de paiement mobile, banque partenaire).",
             ["Dépendance à un seul fournisseur", "Contrats sans clause de réversibilité"],
             ["Arrêt d'un processus clé", "Encaissements bloqués"],
             ("support", "Achats et prestataires"), ["OS3"], "ascendante", BALE, "operationnel", "division"),
    "OP11": ("Risque d'agence des intermédiaires",
             "Conflit d'intérêts : l'intermédiaire rémunéré à la commission privilégie le volume ou ses intérêts "
             "(remplacement de contrats, souscription de mauvaise qualité) au détriment de la compagnie.",
             ["Rémunération à la commission sur la production", "Contrôle limité du réseau"],
             ["Rachats précoces", "Sinistralité et litiges accrus"],
             ("operationnel", "Distribution"), ["OS1"], "ascendante", PERS, "operationnel", "unite"),
    "OP12": ("Biais de décision (ancrage, représentativité)",
             "Décisions fondées sur la position existante ou sur des règles empiriques plutôt que sur les faits (hypothèses, budgets, taux servis).",
             ["Absence de contre-expertise", "Pression du budget"],
             ["Hypothèses trop optimistes", "Risques sous-estimés"],
             ("management", "Pilotage stratégique"), ["OS2"], "descendante", PERS, "strategique", "entite"),
    "CO05": ("Non-conformité à la protection des données personnelles",
             "Collecte, conservation ou partage de données d'assurés (santé, coordonnées bancaires) sans respecter la loi de 2024.",
             ["Données médicales des questionnaires", "Partage avec banques et partenaires"],
             ["Sanctions de l'autorité de protection des données", "Atteinte à la confiance"],
             ("management", "Conformité"), ["OS2"], "descendante", BALE, "conformite", "entite"),
    "CO06": ("Évolution de la réglementation",
             "Nouvelles règles CIMA ou nationales (solvabilité, dividendes, fiscalité, données) à appliquer rapidement.",
             ["Réformes du code CIMA", "Lois nationales"],
             ["Coûts de mise en conformité", "Dividendes bloqués"],
             ("management", "Conformité"), ["OS2"], "descendante", BALE, "conformite", "entite"),
    "RP01": ("Fiabilité des états CIMA et des comptes",
             "Erreurs ou retards dans les états réglementaires et les comptes annuels (provisions, rapprochements, positions comptables).",
             ["Rapprochements incomplets", "Changement de système", "Ajustements manuels"],
             ["Réserves du commissaire aux comptes", "Sanction ou injonction de la CIMA", "Décisions prises sur des chiffres faux"],
             ("support", "Comptabilité et reporting"), ["OS2"], "descendante", COSO, "reporting", "entite"),
    "RP02": ("Fiabilité du reporting interne de pilotage",
             "Tableaux de bord, budgets et indicateurs internes incomplets ou tardifs, qui retardent la détection des dérives.",
             ["Données éparpillées entre outils", "Indicateurs non définis"],
             ["Dérives détectées trop tard", "Mauvaise allocation des ressources"],
             ("support", "Contrôle de gestion"), ["OS3"], "ascendante", COSO, "reporting", "division"),
    "ST08": ("Obsolescence technologique et digitalisation",
             "Retard face aux offres digitales (paiement mobile, souscription en ligne) et aux nouveaux acteurs.",
             ["Investissements SI absorbés par la migration", "Faible culture digitale"],
             ["Perte de clients jeunes et urbains", "Coûts de distribution élevés"],
             ("management", "Pilotage stratégique"), ["OS1", "OS3"], "descendante", TAXO, "strategique", "entite"),
    "ST09": ("Risque pays (politique, sécuritaire et budgétaire)",
             "Dégradation du contexte national : tensions post-électorales, crises sécuritaires régionales, difficultés budgétaires de l'État.",
             ["Contexte post-électoral 2025", "Crises du Nord-Ouest, du Sud-Ouest et de l'Extrême-Nord", "Dette publique"],
             ["Baisse de la collecte", "Retards de paiement de l'État émetteur", "Agences fermées"],
             ("management", "Pilotage stratégique"), ["OS1", "OS2"], "descendante", COSO, "strategique", "entite"),
    "IM03": ("Rumeurs et réseaux sociaux",
             "Propagation rapide d'une rumeur ou d'une plainte sur les réseaux sociaux (solidité, refus de paiement).",
             ["Usage massif de WhatsApp et Facebook", "Réclamations non traitées"],
             ["Vague de rachats", "Perte de confiance"],
             ("management", "Communication"), ["OS1"], "ascendante", TAXO, "strategique", "entite"),
}


def _vie(code, donnee, brut, controles, efficacite, net, proprietaire):
    lib, desc, causes, cons, proc, obj, appr, outil, coso, niveau = _VIE[code]
    return N(code, lib, desc, causes, cons, proc, obj, appr, donnee, brut, controles, efficacite, net,
             proprietaire, outil, coso, niveau)


# ================================================================== SanlamAllianz Vie (2025)
SANLAMALLIANZ = [
    _vie("TV07", "Tarifs et provisions sur tables réglementaires CIMA ; les rapports 2025 ne citent aucune table d'expérience "
                 "propre au portefeuille fusionné (ex-Allianz et ex-Saham).",
         (3, 3), ["Revue actuarielle annuelle", "Recalcul des PM par un cabinet indépendant (2025)"], 2, (2, 3),
         "Directeur Actuariat et Technique"),
    _vie("TV08", "Portefeuille surtout en épargne et en décès ; l'action prévue sur TV01 (rentes pour les retraités) créerait une "
                 "exposition à la longévité.",
         (2, 3), ["Aucun contrôle spécifique"], 1, (2, 3), "Directeur Actuariat et Technique"),
    _vie("TV09", "Deux sinistres exceptionnels SONARA ont fait bondir la charge décès de 68 % en 2025 : charge très volatile sur "
                 "des contrats collectifs concentrés.",
         (3, 2), ["Traités XL par tête et catastrophe"], 3, (2, 2), "Directeur Actuariat et Technique"),
    _vie("FI08", f"Frais généraux 2025 : 4 568 M (14,2 % du CA) ; {INFLATION}.",
         (3, 3), ["Suivi budgétaire des frais"], 2, (3, 2), "Directeur Administratif et Financier"),
    _vie("FI09", "Parité fixe FCFA / euro (655,957) garantie par le Trésor français ; actifs et engagements en FCFA, "
                 "seuls les flux avec l'étranger (réassurance, Groupe) sont exposés.",
         (1, 5), ["Aucun contrôle possible au niveau de la compagnie"], 1, (1, 5), "Directeur Administratif et Financier"),
    _vie("FI10", "Obligations = 67 % des actifs admis ; rendement des placements 5,6 % pour un taux distribué de 3,76 % : "
                 "une baisse des taux des nouveaux titres réduirait l'écart.",
         (3, 3), ["Comité d'investissement", "Politique de participation aux bénéfices"], 3, (2, 3),
         "Chef du département Investissements & Trésorerie"),
    _vie("OP07", "Effectif de 64 collaborateurs pour 153 Mds de provisions mathématiques : actuariat, investissements et SI "
                 "reposent sur peu de personnes.",
         (3, 3), ["Appui des équipes du Groupe"], 2, (3, 2), "Directeur général"),
    _vie("OP08", "Écart de provisions de −350 M lié à la migration SI et comptes à forte antériorité relevés par l'audit 2025.",
         (4, 2), ["Contrôles de second regard", "Rapprochements mensuels"], 3, (3, 2), "Directeur des Opérations"),
    _vie("OP09", "Siège unique (Bonanjo, Douala) ; le plan de continuité (BCM) est encore en cours de test (action OP02).",
         (2, 4), ["Sauvegardes informatiques", "Assurance des locaux"], 2, (2, 3), "Directeur des Systèmes d'information"),
    _vie("OP10", "Dépendances : éditeur ORASS pendant la migration, banques partenaires et MTN (produit MTN Ayo) pour les encaissements.",
         (3, 3), ["Contrats de prestation", "Suivi Groupe des fournisseurs IT"], 2, (2, 3), "Directeur des Systèmes d'information"),
    _vie("OP11", "Commissions 2025 : 2 044 M ; 24 agents actifs sur 293 et 278 MNS dont 127 sous convention : la rémunération "
                 "au volume peut primer sur la qualité (aléa moral des intermédiaires).",
         (3, 3), ["Conventions MNS", "Reprise de commissions en cas de rachat précoce"], 2, (3, 2), "Directeur Distribution"),
    _vie("OP12", "Taux distribué 2025 fixé à 3,76 % pour 3,5 % budgétés et budget 2026 de marge à 129 % fondé sur la tendance "
                 "passée : risque d'ancrage sur les niveaux historiques.",
         (3, 3), ["Aucun contrôle spécifique (pas de contre-expertise formalisée)"], 1, (3, 3), "Directeur général"),
    _vie("CO05", f"{LOI_DONNEES[0].upper()}{LOI_DONNEES[1:]} ; données médicales et bancaires des assurés, partage avec les banques partenaires.",
         (3, 4), ["Politique de sécurité de l'information du Groupe"], 2, (2, 4),
         "Directeur Conformité, Risques, Contrôle & Qualité"),
    _vie("CO06", "Depuis 2026, la CIMA conditionne les dividendes à la marge de solvabilité et à la couverture des engagements ; "
                 "nouvelle loi sur les données personnelles.",
         (3, 3), ["Veille réglementaire de la conformité", "Appui juridique du Groupe"], 3, (2, 3),
         "Directeur Conformité, Risques, Contrôle & Qualité"),
    _vie("RP01", "Audit 2025 : provision de −936 M injustifiée, positions fictives de −227 M, PGG de 1 650 M non constituée, "
                 "écart de −350 M lié à la migration SI.",
         (4, 4), ["Commissaire aux comptes", "Audit Groupe", "Revue actuarielle indépendante"], 3, (2, 4),
         "Directeur Administratif et Financier"),
    _vie("RP02", "Migration AALIS → ORASS (deux bases à rapprocher) ; 19 recommandations de contrôle validées, 16 closes.",
         (3, 3), ["Reporting mensuel au Groupe"], 2, (3, 2), "Directeur Administratif et Financier"),
    _vie("ST08", "Digital (MTN Ayo) : 8 M de CA en 2025 pour un budget de 49 M.",
         (3, 3), ["Projet MySallia et simulateurs (action ST04)"], 2, (3, 3), "Directeur Distribution"),
    _vie("ST09", "Contexte post-électoral 2025, crises sécuritaires régionales ; l'État est le premier émetteur du portefeuille "
                 "(66,6 Mds d'obligations d'État).",
         (3, 4), ["Aucun contrôle propre (risque subi)"], 1, (3, 4), "Directeur général"),
    _vie("IM03", "Aucune veille des réseaux sociaux citée dans les rapports 2025.",
         (3, 3), ["Service clients", "Communication Groupe"], 2, (2, 3), "Directeur Distribution"),
    N("ST10", "Arbitrages du Groupe défavorables à la filiale",
      "Décisions de l'actionnaire (dividendes, allocation du capital, priorités informatiques) prises au niveau du Groupe et "
      "défavorables aux besoins de la filiale camerounaise.",
      ["Arbitrages entre 27 pays du Groupe", "Objectifs de rentabilité Groupe"],
      ["Capital insuffisant localement", "Projets locaux retardés"],
      ("management", "Pilotage stratégique"), ["OS2", "OS3"], "descendante",
      "Actionnaires : Sanlam Emerging Markets 51 %, Allianz Europe 49 % ; budget 2026 sans dividende pour viser 129 % de marge.",
      (2, 3), ["Administrateurs locaux au conseil", "Plan de capital"], 2, (2, 3), "Directeur général", COSO, "strategique", "filiale"),
]

# ================================================================== Belife Vie (états 2018, presse 2025)
BELIFE_VIE = [
    _vie("TV07", "Tables CIMA ; contrats individuels mixtes = 78 % des primes 2018, vendus par un large réseau d'agents dont la "
                 "mortalité réelle n'est pas suivie dans les rapports disponibles.",
         (3, 3), ["Sélection médicale à la souscription"], 2, (2, 3), "Directeur Technique et Actuariat"),
    _vie("TV08", "Aucune rente significative dans les primes 2018 (mixte, décès, épargne).",
         (1, 3), ["Aucun contrôle spécifique"], 1, (1, 3), "Directeur Technique et Actuariat"),
    _vie("TV09", "Sinistres décès 2018 : 403 M sur un portefeuille individuel large, donc bien mutualisé.",
         (2, 2), ["Réassurance (574 M de primes cédées en 2018)"], 3, (2, 2), "Directeur Technique et Actuariat"),
    _vie("FI08", f"Frais généraux 2018 : 3 625 M, soit 28 % des primes ; {INFLATION}.",
         (3, 3), ["Suivi budgétaire"], 2, (3, 2), "Directeur Administratif et Financier"),
    _vie("FI09", "Parité fixe FCFA / euro (655,957) ; actifs et engagements en FCFA.",
         (1, 5), ["Aucun contrôle possible au niveau de la compagnie"], 1, (1, 5), "Directeur Administratif et Financier"),
    _vie("FI10", "Produits des placements 2018 : 635 M pour 36 Mds d'actifs admis (≈ 1,7 %) : marge financière déjà très faible.",
         (3, 3), ["Comité d'investissement"], 2, (3, 2), "Directeur Administratif et Financier"),
    _vie("OP07", "Départ des fonctions et des équipes liées à Prudential après la scission de juillet 2025 ; 3 administrateurs "
                 "démissionnaires.",
         (4, 3), ["Contrats de transition"], 2, (3, 3), "Directeur général"),
    _vie("OP08", "Plus de 2 000 conseillers et paiements en espèces : nombreuses saisies manuelles.",
         (3, 2), ["Contrôle des pièces de prestations"], 3, (2, 2), "Directeur des Opérations"),
    _vie("OP09", "Immeubles et immobilisations en cours de 9,3 Mds au bilan 2018 : siège et archives concentrés.",
         (2, 4), ["Sauvegardes", "Assurance des locaux"], 2, (2, 3), "Directeur des Systèmes d'information"),
    _vie("OP10", "Encaissements par paiement mobile ; outils encore fournis par Prudential sous contrat de transition.",
         (3, 3), ["Contrats de transition"], 2, (3, 2), "Directeur des Systèmes d'information"),
    _vie("OP11", "Réseau de plus de 2 000 conseillers ; commissions 2018 : 1 466 M (11 % des primes).",
         (4, 3), ["Registre des conseillers", "Formation initiale"], 2, (3, 3), "Responsable réseau commercial"),
    _vie("OP12", "Changement d'actionnaire : décisions stratégiques nouvelles sans historique de gouvernance propre.",
         (3, 3), ["Aucun contrôle spécifique"], 1, (3, 3), "Directeur général"),
    _vie("CO05", f"{LOI_DONNEES[0].upper()}{LOI_DONNEES[1:]} ; données médicales des questionnaires et données de paiement mobile.",
         (3, 4), ["Politique de sécurité de l'information (novembre 2025)"], 2, (2, 4), "Directeur Risque et Conformité"),
    _vie("CO06", "Depuis 2026, la CIMA conditionne les dividendes à la marge de solvabilité ; nouvelle loi sur les données.",
         (3, 3), ["Direction Risque et Conformité"], 3, (2, 3), "Directeur Risque et Conformité"),
    _vie("RP01", "Aucun état CIMA vie dans la base après 2018 ; avant la scission, l'audit était piloté par Prudential et Mazars.",
         (3, 4), ["Commissaire aux comptes"], 2, (3, 3), "Directeur Administratif et Financier"),
    _vie("RP02", "Reporting interne conçu pour le groupe Prudential, à refaire pour le nouvel actionnaire.",
         (3, 3), ["Reporting au conseil"], 2, (3, 2), "Directeur Administratif et Financier"),
    _vie("ST08", "Encaissements mobiles déjà en place ; pas de souscription en ligne mentionnée.",
         (3, 3), ["Paiement mobile des primes"], 2, (3, 2), "Directeur marketing et communication"),
    _vie("ST09", "Contexte post-électoral 2025, crises sécuritaires régionales ; réseau d'agents présent dans tout le pays.",
         (3, 4), ["Aucun contrôle propre (risque subi)"], 1, (3, 4), "Directeur général"),
    _vie("IM03", "Changement de nom (Prudential Beneficial → Belife) : terrain favorable aux rumeurs sur la solidité.",
         (3, 3), ["Communication de marque"], 2, (2, 3), "Directeur marketing et communication"),
]

# ================================================================== Belife IARD (2025)
BELIFE_IARD = [
    N("TN07", "Catastrophes naturelles et climat",
      "Inondations, tempêtes ou glissements de terrain qui touchent en même temps de nombreux risques assurés.",
      ["Changement climatique", "Urbanisation en zones inondables"], ["Cumul de sinistres incendie et automobile"],
      ("operationnel", "Souscription dommages"), ["OS1"], "descendante",
      "Traité incendie : rétention de 100 M par sinistre, capacité de 4 000 M ; inondations récurrentes à Douala.",
      (2, 4), ["Traité de réassurance incendie", "Règles de souscription"], 3, (2, 3), "Directeur Technique", TAXO, "operationnel", "division"),
    N("TN08", "Aléa moral et surconsommation en santé",
      "Les assurés couverts consomment davantage de soins et certains prestataires multiplient les actes.",
      ["Garanties sans franchise", "Tiers payant"], ["Sinistralité santé en hausse", "Primes insuffisantes"],
      ("operationnel", "Prestations santé"), ["OS1"], "ascendante",
      "Sinistres santé 2025 : 3 889 M pour 4 448 M de primes (87 %).",
      (5, 3), ["Médecin-conseil", "Plafonds par acte"], 2, (4, 3), "Directeur des Prestations", PERS, "operationnel", "division"),
    N("TN09", "Inflation du coût des sinistres",
      "Hausse du coût des soins, des pièces automobiles importées et des réparations, plus rapide que les tarifs.",
      ["Inflation importée", "Tarifs revus tardivement"], ["Sous-provisionnement", "Pertes techniques"],
      ("operationnel", "Tarification"), ["OS1"], "descendante", f"{INFLATION[0].upper()}{INFLATION[1:]} ; tarifs santé et automobile annuels.",
      (4, 3), ["Revue annuelle des tarifs"], 2, (3, 3), "Directeur Technique", TAXO, "operationnel", "division"),
    N("FI06", "Défaut d'un réassureur",
      "Un réassureur ne paie pas sa part des sinistres (difficultés financières, litige).",
      ["Concentration sur l'apériteur", "Réassureurs régionaux peu notés"], ["Sinistre non récupéré", "Résultat et marge dégradés"],
      ("operationnel", "Réassurance"), ["OS2"], "descendante",
      "Africa Re apériteur à 50 % ; 6 réassureurs ; primes cédées 2025 : 617 M.",
      (2, 4), ["Panel de 6 réassureurs", "Politique de réassurance"], 3, (1, 4), "Directeur Technique", TAXO, "operationnel", "entite"),
    N("OP05", "Erreurs de traitement et de saisie",
      "Erreurs dans l'émission des polices, les annulations ou le règlement des sinistres.",
      ["Saisies manuelles", "Volumes automobile en hausse"], ["Provisions et primes à corriger"],
      ("operationnel", "Production automobile"), ["OS2"], "ascendante",
      "2025 : provision pour annulations de 433 M et charges sur exercices antérieurs de 253 M.",
      (4, 2), ["Contrôles de second regard"], 2, (3, 2), "Directeur Technique", BALE, "operationnel", "division"),
    N("OP06", "Dépendance aux personnes clés et rotation du personnel",
      "Départs et recrutements nombreux, perte de compétences clés après la sortie de Prudential.",
      ["Scission de 2025", "Marché de l'emploi qualifié étroit"], ["Perte de savoir-faire", "Erreurs et retards"],
      ("support", "Ressources humaines"), ["OS3"], "ascendante",
      "2025 : 12 recrues et 6 départs ; 3 administrateurs démissionnaires ; une vingtaine de stagiaires et d'intérimaires ; plans de succession en cours.",
      (4, 3), ["Recrutements en cours"], 2, (3, 3), "Directeur général", BALE, "operationnel", "entite"),
    N("OP07", "Sinistre sur les locaux ou événement externe",
      "Incendie, inondation, troubles ou coupure prolongée touchant le siège et les archives.",
      ["Activité concentrée au siège", "Archives papier"], ["Interruption de l'activité"],
      ("support", "Moyens généraux"), ["OS3"], "descendante",
      "Aucun plan de continuité testé mentionné dans le rapport de contrôle interne 2025.",
      (2, 4), ["Sauvegardes", "Assurance des locaux"], 2, (2, 3), "Directeur des Systèmes d'information", TAXO, "operationnel", "entite"),
    N("OP08", "Défaillance ou dérive des prestataires",
      "Prestataires de soins, garages et experts qui facturent trop, tardent ou cessent leur activité.",
      ["Tiers payant santé", "Peu d'alternatives locales"], ["Coût des sinistres en hausse", "Insatisfaction des assurés"],
      ("operationnel", "Gestion des sinistres"), ["OS1"], "ascendante",
      "Réseau de prestataires santé contrôlé par un seul médecin-conseil (honoraires : 1,5 M par mois).",
      (4, 3), ["Médecin-conseil", "Conventions avec les prestataires"], 2, (3, 3), "Directeur des Prestations", BALE, "operationnel", "unite"),
    N("OP09", "Risque d'agence des intermédiaires et des experts",
      "Intermédiaires et experts qui privilégient leur propre intérêt (commissions, honoraires) au détriment de la compagnie.",
      ["Rémunération au volume", "Contrôle limité"], ["Souscription de mauvaise qualité", "Coûts de sinistres gonflés"],
      ("operationnel", "Distribution"), ["OS1", "OS3"], "ascendante",
      "Commissions 2025 : 1 724 M (18 % des primes) ; sanction en 2025 pour collaboration avec des intermédiaires non autorisés.",
      (3, 3), ["Liste des intermédiaires agréés"], 2, (3, 2), "Directeur commercial", PERS, "operationnel", "unite"),
    N("OP10", "Biais de décision (ancrage, représentativité)",
      "Décisions guidées par l'objectif de volume ou par l'historique plutôt que par la rentabilité réelle.",
      ["Objectifs commerciaux en primes", "Pas de contre-expertise actuarielle"], ["Croissance non rentable"],
      ("management", "Pilotage stratégique"), ["OS1"], "descendante",
      "Primes automobile +25 % en 2025 alors que la compagnie perd 2 359 M.",
      (3, 3), ["Aucun contrôle spécifique"], 1, (3, 3), "Directeur général", PERS, "strategique", "entite"),
    N("CO04", "Non-conformité à la protection des données personnelles (santé)",
      "Traitement de données de santé sensibles (prescriptions, diagnostics) sans les garanties exigées par la loi de 2024.",
      ["Dossiers médicaux partagés avec les prestataires", "Archives papier"], ["Sanctions", "Atteinte à la confiance des entreprises clientes"],
      ("management", "Conformité"), ["OS2"], "descendante",
      f"{LOI_DONNEES[0].upper()}{LOI_DONNEES[1:]} ; la santé représente 46 % des primes.",
      (4, 4), ["Politique de sécurité de l'information (novembre 2025)"], 2, (3, 4), "Directeur Risque et Conformité", BALE, "conformite", "entite"),
    N("CO05", "Évolution de la réglementation",
      "Nouvelles règles CIMA ou nationales (solvabilité, dividendes, données) à appliquer rapidement.",
      ["Réformes du code CIMA", "Lois nationales"], ["Coûts de mise en conformité"],
      ("management", "Conformité"), ["OS2"], "descendante",
      "Depuis 2026, la CIMA conditionne les dividendes à la marge de solvabilité ; nouvelle loi sur les données.",
      (3, 3), ["Direction Risque et Conformité"], 3, (2, 3), "Directeur Risque et Conformité", BALE, "conformite", "entite"),
    N("RP01", "Fiabilité des états CIMA et des comptes",
      "Erreurs ou retards dans les comptes et états réglementaires (annulations, provisions, exercices antérieurs).",
      ["Absence d'audit interne", "Régularisations tardives"], ["Réserves du commissaire aux comptes", "Sanction CIMA"],
      ("support", "Comptabilité et reporting"), ["OS2"], "descendante",
      "2025 : provision pour annulations de 433 M, charges sur exercices antérieurs de 253 M, aucune mission d'audit interne.",
      (4, 4), ["Commissaire aux comptes"], 2, (3, 4), "Directeur Administratif et Financier", COSO, "reporting", "entite"),
    N("RP02", "Fiabilité du reporting interne de pilotage",
      "Indicateurs internes qui n'ont pas permis d'anticiper la dégradation du résultat.",
      ["Budget fondé sur les primes", "Indicateurs de rentabilité absents"], ["Dérives découvertes à la clôture"],
      ("support", "Contrôle de gestion"), ["OS2"], "ascendante",
      "Primes 2025 à 97 % du budget mais résultat net de −2 359 M contre +194 M en 2024.",
      (3, 3), ["Reporting au conseil (3 réunions en 2025)"], 2, (3, 2), "Directeur Administratif et Financier", COSO, "reporting", "division"),
    N("ST05", "Obsolescence technologique et digitalisation",
      "Retard face aux offres digitales (attestation et souscription automobile en ligne, gestion santé dématérialisée).",
      ["Investissements limités", "Système en migration"], ["Perte de parts de marché", "Coûts de gestion élevés"],
      ("management", "Pilotage stratégique"), ["OS3"], "descendante",
      "Part de marché IARD 2025 : 5 % (8e) ; aucune offre digitale citée dans le rapport annuel.",
      (3, 3), ["Projet de migration SI"], 2, (3, 2), "Directeur des Systèmes d'information", TAXO, "strategique", "entite"),
    N("ST06", "Risque pays (politique, sécuritaire et budgétaire)",
      "Dégradation du contexte national ou régional : tensions post-électorales, crises sécuritaires, retards de paiement publics, difficultés budgétaires des États CEMAC dont la compagnie détient les obligations.",
      ["Contexte post-électoral 2025", "Crises régionales"], ["Baisse des affaires nouvelles", "Créances impayées"],
      ("management", "Pilotage stratégique"), ["OS2"], "descendante",
      "Contexte post-électoral 2025 ; obligations d'État = 47 % des actifs admis, uniquement d'États CEMAC hors Cameroun (RCA, Tchad, Gabon, Congo).",
      (3, 4), ["Aucun contrôle propre (risque subi)"], 1, (3, 4), "Directeur général", COSO, "strategique", "entite"),
    N("IM02", "Rumeurs et réseaux sociaux",
      "Plainte virale d'un assuré santé ou automobile, rumeur sur la solidité après les pertes 2025.",
      ["Réclamations non traitées", "Pertes publiées"], ["Perte de grands comptes"],
      ("management", "Communication"), ["OS3"], "ascendante",
      "Aucune veille des réseaux sociaux citée dans les rapports 2025.",
      (3, 3), ["Service clients"], 2, (2, 3), "Directeur commercial", TAXO, "strategique", "entite"),
]

AJOUTS = {"sanlamallianz": SANLAMALLIANZ, "belife-vie": BELIFE_VIE, "belife-iard": BELIFE_IARD}

# ------------------------------------------------------------ Classement COSO des risques du registre initial
# Catégorie d'objectifs (strategique, operationnel, reporting, conformite) et niveau de l'organisation
# (entite, division, unite, filiale). Les risques ajoutés portent ces champs eux-mêmes.
_S, _O, _R, _C = "strategique", "operationnel", "reporting", "conformite"
_E, _D, _U, _F = "entite", "division", "unite", "filiale"

COSO_INITIAL = {
    "sanlamallianz": {
        "TV01": (_O, _U), "TV02": (_O, _D), "TV03": (_O, _D), "TV04": (_O, _D), "TV05": (_O, _D), "TV06": (_O, _U),
        "FI01": (_C, _E), "FI02": (_O, _E), "FI03": (_O, _E), "FI04": (_O, _E), "FI05": (_O, _E), "FI06": (_C, _E),
        "OP01": (_O, _D), "OP02": (_O, _E), "OP03": (_O, _U), "OP04": (_O, _D), "OP05": (_R, _D),
        "CO01": (_C, _U), "CO02": (_C, _E), "CO03": (_C, _E), "CO04": (_C, _D),
        "ST01": (_S, _U), "ST02": (_S, _U), "ST03": (_S, _U), "ST04": (_S, _E), "ST05": (_S, _E),
        "IM01": (_S, _E), "IM02": (_S, _F),
    },
    "belife-vie": {
        "TV01": (_O, _U), "TV02": (_O, _D), "TV03": (_O, _D), "TV04": (_O, _D), "TV05": (_O, _D), "TV06": (_O, _U),
        "FI01": (_C, _E), "FI02": (_O, _E), "FI03": (_O, _E), "FI04": (_O, _E), "FI05": (_O, _E), "FI06": (_C, _E),
        "FI07": (_O, _F), "OP02": (_O, _E), "OP03": (_O, _U), "OP04": (_O, _D), "OP06": (_O, _F),
        "CO01": (_C, _U), "CO02": (_C, _E), "CO03": (_C, _E),
        "ST04": (_S, _E), "ST06": (_S, _F), "ST07": (_S, _U), "IM01": (_S, _E), "IM02": (_S, _F),
    },
    "belife-iard": {
        "TN01": (_O, _D), "TN02": (_O, _D), "TN03": (_O, _U), "TN04": (_O, _U), "TN05": (_O, _D), "TN06": (_O, _D),
        "FI01": (_C, _E), "FI02": (_C, _E), "FI03": (_O, _E), "FI04": (_O, _U), "FI05": (_C, _E), "FI07": (_C, _E), "FI08": (_O, _E),
        "OP01": (_O, _D), "OP02": (_O, _E), "OP03": (_O, _D), "OP04": (_C, _E),
        "CO01": (_C, _U), "CO02": (_C, _U), "CO03": (_C, _E), "CO06": (_C, _E),
        "ST01": (_S, _F), "ST02": (_S, _E), "ST03": (_S, _D), "ST04": (_O, _D), "IM01": (_S, _U),
    },
}
