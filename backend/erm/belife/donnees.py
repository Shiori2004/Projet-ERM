"""Chiffres de Belife (millions de FCFA sauf indication contraire).

Sources (dossier « Etats finaciers » fourni par l'équipe, base CIMA) :
- IARD 2025 : DOSSIERS ANNUELS2025\\IARD\\BELIFE GENERAL (rapport annuel de gestion, rapport sur le contrôle
  interne, politique de placement, politique de réassurance, rapport LBC/FT) et DATABASE\\2025\\IARD 2025\\PRUBGI
  (états C1, C4, C11…) ; historique DATABASE\\2016-2018\\IARD\\PRUBGI.
- VIE : aucun état 2025 n'est disponible dans la base. Les derniers états CIMA de la société vie
  (Beneficial Life Insurance S.A., devenue Prudential Beneficial puis Belife Insurance) sont ceux de 2018
  (DATABASE\\2018\\VIE\\PRUBGI : bilan, CEG, C1, C4, C11, C26) ; historique 2012-2017 dans les mêmes dossiers.
  Le chiffre d'affaires et la part de marché vie 2025 viennent de la presse (EcoMatin, ASAC).
"""

# =============================================================================== VIE (2018)
VIE_EXERCICE = 2018

VIE_COMPTE_RESULTAT = {
    "primes_emises": 12_830.1, "primes_cedees": 574.0,
    "produits_placements": 635.1, "charges_placements": 619.3, "produits_accessoires": 331.3,
    "sinistres_deces": 403.0, "capitaux_echus": 3_314.8, "rachats": 560.3, "participations_liquidees": 360.3,
    "prestations_totales": 4_638.5, "dotation_provisions_math": 2_151.7, "interets_credites_pm": 234.1,
    "commissions": 1_466.4, "frais_generaux": 3_625.4, "frais_personnel": 1_355.6,
    "resultat_net": 506.3,
}

VIE_BILAN = {
    "total_bilan": 38_803.2, "capitaux_propres": 5_982.8, "capital_social": 6_380.0,
    "provisions_techniques": 30_534.3, "provisions_mathematiques": 24_768.8, "provisions_math_ouverture": 22_617.1,
    "provisions_sinistres_a_payer": 5_765.5, "banques": 11_154.0, "immeubles_nets": 4_513.9,
    "immobilisations_en_cours": 4_785.7, "titres_participation": 11_611.5,
}

VIE_C4 = {
    "engagements_reglementes": 30_462.2,
    "actifs_admis": 36_419.6,
    "actifs": [
        {"classe": "Obligations d'État", "achat": 1_379.6, "realisation": 1_342.0},
        {"classe": "Obligations d'institutions financières", "achat": 708.3, "realisation": 708.3},
        {"classe": "Actions d'entreprises d'assurance", "achat": 11_421.5, "realisation": 11_421.5},
        {"classe": "Actions et obligations de sociétés commerciales", "achat": 454.0, "realisation": 190.0},
        {"classe": "Droits réels immobiliers", "achat": 11_626.8, "realisation": 8_496.2},
        {"classe": "Dépôts en banque", "achat": 12_271.3, "realisation": 11_875.7},
    ],
    "avances_sur_contrats": 2_385.9,
}

VIE_C26 = {"chargements": 5_714.8 + 1_752.3, "frais": 3_625.4 + 1_466.4}

VIE_PRIMES_CATEGORIES = [
    {"categorie": "Individuelle – mixte", "primes": 9_975.4},
    {"categorie": "Individuelle – décès", "primes": 1_116.5},
    {"categorie": "Individuelle – épargne", "primes": 786.2},
    {"categorie": "Collective – décès", "primes": 509.7},
    {"categorie": "Garanties complémentaires", "primes": 442.3},
]

# États C11 (marge disponible / marge minimale) et CEG (primes, PM de clôture).
VIE_HISTORIQUE = [
    {"annee": 2012, "disponible": 1_660.0, "minimale": 784.9, "primes": 7_808.4, "pm": 15_697.8},
    {"annee": 2013, "disponible": 1_729.5, "minimale": 851.2, "primes": 8_166.3, "pm": 17_024.9},
    {"annee": 2014, "disponible": 3_353.8, "minimale": 904.0, "primes": 8_533.1, "pm": 18_079.6},
    {"annee": 2015, "disponible": 4_454.7, "minimale": 956.0, "primes": 10_227.8, "pm": 19_119.6},
    {"annee": 2016, "disponible": 5_358.3, "minimale": 1_033.1, "primes": 10_322.9, "pm": 20_662.8},
    {"annee": 2017, "disponible": 6_038.3, "minimale": 1_130.9, "primes": 11_222.2, "pm": 22_617.2},
    {"annee": 2018, "disponible": 6_479.4, "minimale": 1_238.4, "primes": 12_830.1, "pm": 24_768.8},
]

# Marché vie 2025 et 2024 (presse, ASAC) : Belife y figure encore sous le nom « Prudential Beneficial ».
VIE_MARCHE_2025 = {"ca_mds": 26.7, "part": 0.26, "rang": 2, "ca_2024_mds": 24.0, "part_2024": 0.247}

# =============================================================================== IARD (2025)
IARD_EXERCICE = 2025

IARD_COMPTE_RESULTAT = {
    "primes_emises": 9_713.9, "primes_emises_2024": 9_238.7, "budget_primes": 10_015.4,
    "variation_prec": -2_133.0, "primes_cedees": 616.6,
    "sinistres_payes": 4_825.8, "variation_sap": 182.8, "commissions": 1_724.0, "charges_gestion": 2_853.2,
    "frais_personnel": 864.7, "produits_financiers": 479.3, "charges_placement": 68.8,
    "resultat_exploitation": -2_549.1, "resultat_avant_impot": -2_138.6,
    "resultat_net": -2_359.2,  # montant approuvé par l'AG du 22/05/2026 (rapport de gestion : −2 352,4 ; CAC : −2 145) "resultat_net_2024": 193.8,
    "provision_annulations": 432.5, "charges_exercices_anterieurs": 252.6,
}

IARD_BILAN = {
    "total_bilan": 14_485.9, "capital_social": 5_000.0, "pertes_cumulees": 2_648.8,
    "capitaux_propres": 2_351.2, "provisions_techniques": 6_715.1, "prec": 3_459.0, "psap": 3_446.2,
    "creances_assures_agents": 1_773.5, "tresorerie": 2_302.2,
}

IARD_C4 = {
    "engagements_reglementes": 5_653.5, "engagements_2024": 3_711.5,
    "actifs_admis": 6_569.5, "actifs_admis_2024": 6_533.4,
    "actifs": [
        {"classe": "Obligations d'État", "v2024": 3_140.2, "v2025": 3_080.0},
        {"classe": "Obligations d'institutions financières", "v2024": 501.6, "v2025": 475.0},
        {"classe": "Obligations d'organismes internationaux", "v2024": 17.2, "v2025": 17.2},
        {"classe": "Autres obligations", "v2024": 0.0, "v2025": 73.9},
        {"classe": "Actions d'entreprises d'assurance", "v2024": 240.2, "v2025": 240.2},
        {"classe": "Actions et obligations de sociétés commerciales", "v2024": 0.0, "v2025": 85.7},
        {"classe": "Autres prêts", "v2024": 52.5, "v2025": 52.5},
        {"classe": "Dépôts en banque", "v2024": 2_581.8, "v2025": 2_545.1},
    ],
}

# Primes et sinistres payés par branche (rapport annuel de gestion 2025).
IARD_BRANCHES = [
    {"branche": "Maladie", "primes_2024": 4_512.1, "primes": 4_447.6, "sinistres": 3_889.4, "commissions": 591.8},
    {"branche": "Automobile", "primes_2024": 2_917.7, "primes": 3_637.3, "sinistres": 837.2, "commissions": 636.4},
    {"branche": "Incendie et multirisques", "primes_2024": 499.9, "primes": 548.8, "sinistres": 84.7, "commissions": 113.9},
    {"branche": "Autres dommages aux biens", "primes_2024": 478.1, "primes": 366.1, "sinistres": 19.3, "commissions": 73.4},
    {"branche": "Dommages corporels", "primes_2024": 225.5, "primes": 243.2, "sinistres": 0.7, "commissions": 38.4},
    {"branche": "Responsabilité civile", "primes_2024": 201.8, "primes": 214.3, "sinistres": 5.3, "commissions": 42.1},
    {"branche": "Crédit-caution", "primes_2024": 287.7, "primes": 187.2, "sinistres": 20.0, "commissions": 25.5},
    {"branche": "Transport (facultés et corps)", "primes_2024": 115.8, "primes": 69.4, "sinistres": 17.2, "commissions": 12.2},
]

# État C11 : marge disponible et marge minimale à retenir.
IARD_HISTORIQUE = [
    {"annee": 2016, "disponible": 1_334.7, "minimale": 451.0, "primes": 2_214.8},
    {"annee": 2017, "disponible": 1_418.8, "minimale": 597.9, "primes": 3_151.6},
    {"annee": 2018, "disponible": 1_416.3, "minimale": 629.9, "primes": 3_280.8},
    {"annee": 2024, "disponible": 4_699.3, "minimale": 1_747.6, "primes": 9_238.7},
    {"annee": 2025, "disponible": 2_350.1, "minimale": 1_923.7, "primes": 9_713.9},
]

IARD_REASSUREURS = [
    {"reassureur": "Africa Re (apériteur)", "part": 0.50}, {"reassureur": "CICA-RE", "part": 0.20},
    {"reassureur": "Continentale Re", "part": 0.10}, {"reassureur": "Avenir Re", "part": 0.10},
    {"reassureur": "Ghana Re", "part": 0.05}, {"reassureur": "SCG Re", "part": 0.05},
]

IARD_MARCHE_2025 = [
    {"compagnie": "SanlamAllianz", "ca": 26.2, "part": 13.5},
    {"compagnie": "AXA Assurance", "ca": 22.9, "part": 11.8},
    {"compagnie": "Chanas Assurances", "ca": 21.3, "part": 10.9},
    {"compagnie": "SAAR Assurances", "ca": 19.8, "part": 10.2},
    {"compagnie": "Zenithe Insurance", "ca": 15.0, "part": 7.7},
    {"compagnie": "Activa Assurances", "ca": 13.6, "part": 7.0},
    {"compagnie": "GMC", "ca": 13.5, "part": 6.9},
    {"compagnie": "Belife Insurance General", "ca": 9.7, "part": 5.0},
    {"compagnie": "Atlantique Assurance", "ca": 9.6, "part": 4.9},
    {"compagnie": "Autres (8 sociétés)", "ca": 42.6, "part": 22.1},
]

IARD_FAITS = {
    "reassurance_retention_incendie": 100, "reassurance_capacite_incendie": 4_000,
    "pmd_reassurance": 140.4, "apurement_reassurance": 50,
    "polices_filtrees_lbc": 49_865, "conseil_reunions": 3,
    "administrateurs_demissionnaires": 3, "recrues": 12, "departs": 6,
    "nps_cible": 0.55, "honoraires_medecin_mensuels": 1.5,
}
