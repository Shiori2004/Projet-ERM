"""Éléments communs aux deux branches de Belife : groupe, sources, actualités, gouvernance.

La vision du groupe et le slogan sont ceux annoncés lors du changement de nom (presse, avril 2026).
Les visions et missions des filiales, les objectifs stratégiques et la gouvernance cible sont des
propositions de l'équipe projet, à partir des rapports CIMA 2025 de Belife Insurance General.
"""

FAMILLES_VIE = {
    "TV": "Technique vie", "FI": "Financier", "OP": "Opérationnel",
    "CO": "Conformité", "ST": "Stratégique", "IM": "Image",
}

def risque(code, libelle, description, causes, consequences, processus, objectifs, approche, donnee,
           brut, controles, efficacite, net, proprietaire):
    """Construit une fiche du registre (même format que le registre de SanlamAllianz Vie)."""
    return {
        "code": code, "famille": code[:2], "libelle": libelle, "description": description,
        "causes": causes, "consequences": consequences, "processus": processus, "objectifs": objectifs,
        "approche": approche, "donnee": donnee,
        "proba_brute": brut[0], "impact_brut": brut[1], "controles": controles, "efficacite": efficacite,
        "proba_nette": net[0], "impact_net": net[1], "proprietaire": proprietaire,
    }


FAMILLES_IARD = {
    "TN": "Technique non-vie", "FI": "Financier", "OP": "Opérationnel",
    "CO": "Conformité", "ST": "Stratégique", "IM": "Image",
}

GROUPE = {
    "titre": "Groupe Belife (actionnaire)",
    "citations": [
        {"titre": "Vision annoncée par Belife", "texte": "« Protéger chaque vie aujourd'hui, pour garantir chaque avenir demain »"},
        {"titre": "Signature et ambition", "texte": "« L'Audace d'Être » ; devenir « un leader de l'assurance sur le continent, "
                                                     "plus agile et plus proche de ses collaborateurs et de ses clients » (Eddie Brown)"},
    ],
    "details": {
        "Origine": "Groupe panafricain Beneficial, contrôlé par la famille Brown ; Beneficial Life est présente au Cameroun depuis 1974",
        "Historique": "Coentreprise avec Prudential plc à partir de juillet 2019 (« Prudential Beneficial ») ; en juillet 2025, "
                      "la famille Brown reprend toutes les parts de Prudential et lance la marque Belife Insurance",
        "Présence": "Cameroun, Côte d'Ivoire, Togo",
        "Entités au Cameroun": "Belife Insurance (vie) et Belife Insurance General (IARD, non-vie)",
        "Dirigeants": "Eddie Ford Brown, PDG du groupe et DG de Belife Insurance General ; Allyson Brown, présidente du conseil "
                      "de Belife Insurance General ; Brain Nkwenti, directeur général de Belife Insurance Cameroun (2026)",
        "Réseau": "Plus de 2 000 conseillers financiers en vie ; en non-vie, 13 bureaux directs, des agents généraux, des courtiers et des partenaires de bancassurance",
    },
}

SOURCES = {
    "belife_iard_2025": {"titre": "Belife Insurance General – états CIMA 2025, rapport annuel de gestion, rapports sur le contrôle interne, "
                                  "la politique de placement, la réassurance et la LBC/FT (dossier annuel 2025)", "url": None, "type": "Document interne"},
    "belife_iard_pv": {"titre": "Belife Insurance General – PV du conseil d'administration du 4 mai 2026 et de l'assemblée générale du 22 mai 2026 ; "
                               "rapports de Deloitte & Touche Afrique Centrale (commissaire aux comptes) sur l'exercice 2025", "url": None, "type": "Document interne"},
    "belife_vie_cima": {"titre": "Beneficial Life Insurance S.A. – états CIMA 2012-2018 (bilan, CEG, C1, C4, C11, C26), base de données de l'équipe",
                        "url": None, "type": "Document interne"},
    "ecomatin_brown": {"titre": "EcoMatin – Cameroun, Côte d'Ivoire, Togo : la famille Brown prend le contrôle total des filiales Prudential Beneficial (23/07/2025)",
                       "url": "https://ecomatin.net/cameroun-cote-divoire-togo-la-famille-brown-prend-le-controle-total-des-filiales-prudential-beneficial", "type": "Presse"},
    "vitrine_belife": {"titre": "Vitrine du Cameroun – Belife Insurance succède à Prudential Beneficial Insurance dans trois pays d'Afrique francophone (23/04/2026)",
                       "url": "https://vitrineducameroun.com/2026/04/23/belife-insurance-succede-a-prudential-beneficial-insurance-dans-trois-pays-dafrique-francophone/", "type": "Presse"},
    "prudential_2019": {"titre": "Prudential plc – Completion of the acquisition of a majority stake in Group Beneficial (2019)",
                        "url": "https://www.prudentialplc.com/en/newsroom/company-news/2019/prudential-plc-completes-acquisition-of-a-majority-stake-in-group-beneficial-a-leading-life-insurer-in-cameroon-c-te-d-ivoire-and-togo/",
                        "type": "Communiqué"},
    "ecomatin_vie": {"titre": "EcoMatin – SanlamAllianz, Prudential et Wafa contrôlent 69 % du marché de l'assurance vie à fin 2025 (25/03/2026)",
                     "url": "https://ecomatin.net/cameroun-sanlamallianz-prudential-et-wafa-controlent-69-du-marche-de-lassurance-vie-a-fin-2025", "type": "Presse"},
}

ACTUALITES = [
    {"date": "2019-07-10", "titre": "Prudential plc devient actionnaire majoritaire du groupe Beneficial (Cameroun, Côte d'Ivoire, Togo)", "source": "prudential_2019"},
    {"date": "2025-07-07", "titre": "Le conseil de Belife Insurance General autorise le transfert des actions de Prudential Africa Holdings à la société vie Belife", "source": "belife_iard_2025"},
    {"date": "2025-07-22", "titre": "La famille Brown reprend toutes les parts de Prudential et lance Belife Insurance", "source": "ecomatin_brown"},
    {"date": "2026-03-25", "titre": "Marché vie 2025 : « Prudential » (Belife) 2e avec 26,7 Mds FCFA, soit 26 % du marché", "source": "ecomatin_vie"},
    {"date": "2026-04-23", "titre": "Changement de nom officiel : Belife Insurance (vie) et Belife Insurance General (non-vie)", "source": "vitrine_belife"},
    {"date": "2026-05-04", "titre": "Rapport de gestion 2025 de Belife Insurance General : perte nette de 2,35 Mds FCFA", "source": "belife_iard_2025"},
    {"date": "2026-05-22", "titre": "L'assemblée générale de Belife Insurance General approuve les comptes 2025 : perte nette de 2,36 Mds FCFA", "source": "belife_iard_pv"},
]

NIVEAUX_ENGAGEMENT = ["Inconscient", "Résistant", "Neutre", "Favorable", "Moteur"]

MATRICE_ENGAGEMENT = [
    {"partie": "Conseil d'administration", "actuel": 3, "souhaite": 5,
     "action": "Recomposer le conseil après les démissions de 2025, nommer des administrateurs indépendants et créer un comité d'audit et des risques."},
    {"partie": "Actionnaire (famille Brown, groupe Belife)", "actuel": 4, "souhaite": 5,
     "action": "Valider l'appétence au risque du groupe et un plan de capital pour la filiale IARD."},
    {"partie": "Direction générale", "actuel": 4, "souhaite": 5,
     "action": "Présider un comité des risques mensuel et intégrer les KRI dans les revues de performance."},
    {"partie": "Managers opérationnels (1re ligne)", "actuel": 3, "souhaite": 4,
     "action": "Désigner des correspondants risques par direction ; KRI dans les objectifs annuels."},
    {"partie": "Réseau commercial (conseillers, agents généraux)", "actuel": 2, "souhaite": 4,
     "action": "Formation LBC/FT et conformité, commissions liées à la qualité des dossiers."},
    {"partie": "Courtiers", "actuel": 2, "souhaite": 4,
     "action": "Avenants LBC signés, transmission complète des données clients, reversement des primes dans les délais."},
    {"partie": "Régulateurs (CRCA, DNA)", "actuel": 3, "souhaite": 4,
     "action": "Suivi formel des injonctions de la CRCA et des contrôles DNA, avec échéancier partagé."},
    {"partie": "Réassureurs (Africa Re, CICA-RE…)", "actuel": 3, "souhaite": 4,
     "action": "Apurer les soldes après le changement d'apériteur et partager les statistiques de sinistres."},
    {"partie": "Prestataires de santé", "actuel": 2, "souhaite": 4,
     "action": "Conventions avec tarifs plafonds, contrôle médical a priori via SMART Prolink."},
    {"partie": "Commissaires aux comptes", "actuel": 3, "souhaite": 4,
     "action": "Plan de levée des observations partagé avec la direction financière."},
]


def gouvernance(entite):
    """Gouvernance cible proposée (le dispositif décrit dans le rapport de contrôle interne 2025 en est la base)."""
    return {
        "organes": [
            {"organe": "Conseil d'administration", "ligne": "Supervision",
             "roles": ["Fixe l'appétence et les limites de tolérance", "Approuve les rapports CIMA (contrôle interne, placements, réassurance, LBC/FT)",
                       "Arrête les comptes et décide des mesures de recapitalisation"],
             "frequence": "3 réunions en 2025 ; cible : 4 par an"},
            {"organe": "Comité d'audit et des risques (à créer)", "ligne": "Supervision",
             "roles": ["Examine la cartographie et les KRI hors seuil", "Suit les injonctions de la CRCA et de la DNA", "Pilote l'audit interne externalisé"],
             "frequence": "Trimestrielle, avant chaque conseil"},
            {"organe": "Comité des risques exécutif (DG)", "ligne": "Pilotage",
             "roles": ["Suit le tableau de bord ERM et les plans d'action", "Arbitre les dépassements de seuils", "Valide les nouveaux produits et partenariats"],
             "frequence": "Mensuelle"},
            {"organe": "Comité d'investissement", "ligne": "Pilotage",
             "roles": ["Approuve les placements", "Contrôle la dispersion CIMA (dépôts ≤ 40 % des engagements) et les limites internes"],
             "frequence": "Trimestrielle"},
            {"organe": "Revue de direction qualité (ISO 9001)", "ligne": "Pilotage",
             "roles": ["Suit les écarts d'audit et les SLA", "Analyse les plaintes clients"],
             "frequence": "Annuelle, audit de surveillance en juin"},
        ],
        "trois_lignes": [
            {"ligne": "1re ligne", "acteurs": f"Directions opérationnelles de {entite} : commercial, technique, prestations, finances, SI",
             "responsabilites": "Contrôles de premier niveau (matrice des contrôles, fiches de contrôles comptables), renseignement des KRI."},
            {"ligne": "2e ligne", "acteurs": "Direction Risque et Conformité (créée en 2019), service Qualité (2023), contrôle de gestion",
             "responsabilites": "Animer la cartographie, surveiller l'appétence, LBC/FT, veille réglementaire, contrôles qualité."},
            {"ligne": "3e ligne", "acteurs": "Audit interne : assuré par le Groupe Prudential (GWIA, cabinet Mazars) jusqu'à la scission ; aucune mission en 2025 (rapport de contrôle interne de Belife Insurance General)",
             "responsabilites": "À reconstituer : audit interne du groupe Belife ou cabinet externe rattaché au comité d'audit."},
        ],
        "revues": [
            {"objet": "KRI et tableau de bord", "frequence": "Mensuelle", "instance": "Comité des risques exécutif"},
            {"objet": "Arrêtés mensuels et revues de performance", "frequence": "Mensuelle", "instance": "Direction financière, contrôle de gestion"},
            {"objet": "Suivi des injonctions CRCA et des contrôles DNA", "frequence": "Trimestrielle", "instance": "Comité d'audit et des risques"},
            {"objet": "Appétence, tolérance et cartographie", "frequence": "Annuelle", "instance": "Conseil d'administration"},
            {"objet": "Rapports CIMA (contrôle interne, placements, réassurance, LBC/FT)", "frequence": "Annuelle", "instance": "Conseil d'administration"},
            {"objet": "Audit du dispositif ERM", "frequence": "Tous les 2 ans", "instance": "Audit interne (à reconstituer)"},
        ],
    }
