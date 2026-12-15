"""Chiffres financiers de SanlamAllianz Cameroun Assurances Vie (SAZ Vie).

Toutes les valeurs sont en millions de FCFA, sauf indication contraire.

Sources (dossier « Etats financiers » fourni par l'équipe) :
- ETATS CIMA 2025 SAZ Cameroun Vie (Bilan, CEG, CGPP, C1, C4, C11, C20, C25, C26, RA1) ;
- Rapports du dossier annuel 2025 (rapport d'activité, rapport de contrôle interne,
  politique de placement, LBC/FT, politique de réassurance) ;
- États CIMA historiques des sociétés absorbées : Allianz Cameroun Assurances Vie
  (2012-2019) et Saham Life Cameroun (2015-2019), devenue Sanlam Vie.
"""

EXERCICE = 2025
SOCIETE = "SanlamAllianz Cameroun Assurances Vie"

# --- Compte de résultat 2025 (CEG / CGPP / C1-Vie) ---------------------------
COMPTE_RESULTAT_2025 = {
    "primes_emises": 32_219.4,
    "primes_cedees": 377.9,
    "produits_placements": 9_470.2,
    "charges_placements": 831.2,
    "sinistres_deces": 962.7,
    "capitaux_echus": 6_916.7,
    "rachats": 13_053.2,
    "prestations_totales": 20_933.7,
    "dotation_provisions_math": 11_216.1,
    "commissions": 2_043.7,
    "frais_generaux": 4_568.3,
    "frais_personnel": 1_425.5,
    "impots_benefices": 738.3,
    "resultat_exploitation": 1_733.2,
    "resultat_net": 1_509.2,
    "elements_non_recurrents": 910.0,  # rapport d'activité, synthèse exécutive
    "resultat_net_2024": 351.0,
}

# --- Bilan 2025 --------------------------------------------------------------
BILAN_2025 = {
    "total_bilan": 177_627.6,
    "capitaux_propres": 6_032.0,
    "capital_social": 3_337.9,
    "provisions_techniques": 155_959.5,
    "provisions_mathematiques": 152_964.3,
    "provisions_math_ouverture": 141_748.2,
    "provisions_sinistres_a_payer": 2_995.2,
    "banques_disponibilites": 47_370.8,
    "creances_assures_agents": 4_025.4,
}

# --- État C4 : engagements réglementés et leur couverture -------------------
COUVERTURE_ENGAGEMENTS_2025 = {
    "engagements_reglementes": 157_522.9,
    "actifs_admis": 170_784.4,
    "actifs": [
        # (libellé, prix d'achat, valeur de réalisation)
        {"classe": "Obligations d'État", "achat": 62_926.5, "realisation": 66_553.6},
        {"classe": "Obligations d'organismes internationaux", "achat": 8_614.1, "realisation": 8_556.9},
        {"classe": "Obligations d'institutions financières", "achat": 1_186.6, "realisation": 1_186.6},
        {"classe": "Autres obligations", "achat": 37_499.5, "realisation": 38_746.0},
        {"classe": "Actions cotées", "achat": 1_697.2, "realisation": 1_989.3},
        {"classe": "Actions d'entreprises d'assurance", "achat": 230.9, "realisation": 248.9},
        {"classe": "Actions et obligations de sociétés commerciales", "achat": 2_172.8, "realisation": 1_331.1},
        {"classe": "Actions de sociétés d'investissement", "achat": 337.0, "realisation": 276.3},
        {"classe": "Droits réels immobiliers", "achat": 8_535.9, "realisation": 5_037.4},
        {"classe": "Prêts", "achat": 1_110.9, "realisation": 783.2},
        {"classe": "Dépôts en banque", "achat": 47_960.6, "realisation": 46_207.4},
    ],
    "limite_cima_depots_bancaires": 0.40,  # art. 335.1 6° : 40 % des engagements
}

# --- État C11 : marge de solvabilité (méthode des provisions mathématiques) --
MARGE_SOLVABILITE = [
    # Allianz Cameroun Assurances Vie (2012-2019), puis SAZ Vie (2023-2025)
    {"annee": 2012, "entite": "Allianz Vie", "disponible": 5_304.1, "minimale": 3_088.6},
    {"annee": 2013, "entite": "Allianz Vie", "disponible": 5_570.7, "minimale": 3_342.8},
    {"annee": 2014, "entite": "Allianz Vie", "disponible": 5_959.5, "minimale": 3_610.0},
    {"annee": 2015, "entite": "Allianz Vie", "disponible": 5_991.5, "minimale": 3_969.4},
    {"annee": 2016, "entite": "Allianz Vie", "disponible": 6_346.4, "minimale": 4_274.4},
    {"annee": 2017, "entite": "Allianz Vie", "disponible": 5_564.0, "minimale": 4_528.1},
    {"annee": 2018, "entite": "Allianz Vie", "disponible": 1_895.7, "minimale": 4_784.7},
    {"annee": 2019, "entite": "Allianz Vie", "disponible": 4_887.6, "minimale": 5_002.6},
    {"annee": 2023, "entite": "SanlamAllianz Vie", "disponible": 6_341.0, "minimale": 5_822.5},
    {"annee": 2024, "entite": "SanlamAllianz Vie", "disponible": 7_933.1, "minimale": 7_070.8},
    {"annee": 2025, "entite": "SanlamAllianz Vie", "disponible": 8_272.5, "minimale": 7_584.8},
]

# --- État C25 : primes et provisions mathématiques ---------------------------
PRIMES_PM = [
    {"annee": 2015, "entite": "Allianz Vie", "primes": 14_102.0, "pm": 73_134.7},
    {"annee": 2016, "entite": "Allianz Vie", "primes": 15_094.2, "pm": 79_591.6},
    {"annee": 2017, "entite": "Allianz Vie", "primes": 17_983.7, "pm": 85_139.0},
    {"annee": 2018, "entite": "Allianz Vie", "primes": 19_603.7, "pm": 94_924.6},
    {"annee": 2019, "entite": "Allianz Vie", "primes": 19_933.6, "pm": 100_468.9},
    {"annee": 2015, "entite": "Saham Life", "primes": 3_221.6, "pm": 9_541.2},
    {"annee": 2016, "entite": "Saham Life", "primes": 3_258.9, "pm": 10_479.8},
    {"annee": 2017, "entite": "Saham Life", "primes": 3_441.1, "pm": 11_280.2},
    {"annee": 2018, "entite": "Saham Life", "primes": 3_647.2, "pm": 12_246.7},
    {"annee": 2019, "entite": "Saham Life", "primes": 3_320.0, "pm": 12_760.3},
    {"annee": 2021, "entite": "SanlamAllianz Vie", "primes": 24_566.7, "pm": 121_872.3},
    {"annee": 2022, "entite": "SanlamAllianz Vie", "primes": 28_872.8, "pm": 134_032.2},
    {"annee": 2023, "entite": "SanlamAllianz Vie", "primes": 26_320.3, "pm": 136_446.8},
    {"annee": 2024, "entite": "SanlamAllianz Vie", "primes": 28_622.9, "pm": 141_748.2},
    {"annee": 2025, "entite": "SanlamAllianz Vie", "primes": 32_219.4, "pm": 152_964.3},
]

# --- Activité commerciale 2025 (rapport d'activité) --------------------------
SEGMENTS_2025 = [
    {"segment": "Corporate", "realise": 21_508, "budget": 19_344, "realise_2024": 17_742},
    {"segment": "Bancassurance", "realise": 6_797, "budget": 7_786, "realise_2024": 6_534},
    {"segment": "Individuel", "realise": 3_906, "budget": 4_581, "realise_2024": 4_136},
    {"segment": "Digital (MTN Ayo)", "realise": 8, "budget": 49, "realise_2024": 4},
]

MARCHE_VIE_2025 = [
    {"compagnie": "SanlamAllianz Vie", "ca": 32.2, "part": 31},
    {"compagnie": "Prudential Beneficial", "ca": 26.7, "part": 26},
    {"compagnie": "Wafa Vie", "ca": 11.5, "part": 11},
    {"compagnie": "Activa Vie", "ca": 8.3, "part": 8},
    {"compagnie": "Sunu Vie", "ca": 8.1, "part": 8},
    {"compagnie": "Saar Vie", "ca": 6.2, "part": 6},
    {"compagnie": "Autres (4 sociétés)", "ca": 9.6, "part": 10},
]

AUTRES_FAITS_2025 = {
    "reemploi": 1_160, "reemploi_2024": 2_327, "reemploi_budget": 2_800,
    "agents_total": 293, "agents_actifs": 24,
    "nouvelles_affaires": 12_202, "vnb": 1_133,
    "portefeuille_sgc": 4_300,  # appel d'offres bancassurance Société Générale
    "mns_total": 278, "mns_conventions": 127, "mns_habilites": 7,
    "recommandations_validees": 19, "recommandations_closes": 16,
    "alertes_lbc": 469, "alertes_lbc_traitees": 469,
    "dossiers_prestations_hors_delai": 4,
    "ecart_provisions_migration": -350,
    "provision_pm_injustifiee": -936,
    "positions_fictives_iroko": -227,
    "pgg_non_constituee_ex_allianz": 1_650,
    "obligations_hors_etat_debut_2025": 0.65,  # limite CIMA 50 %
    "chargements_total": 3_912.6,  # C26 : chargements de gestion + d'acquisition
    "frais_total": 6_540.4,  # C26 : frais de gestion + d'acquisition
    "effectif": 64,
    "rendement_placements": 0.056,  # 9 045 / 162 692 (politique de placement)
}
