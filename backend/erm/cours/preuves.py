"""Preuve de l'efficacité des contrôles (étape 6) : ce qui justifie le passage du risque brut au risque net.

- ``NATURES`` : une méthode de test, une preuve attendue et une fréquence par nature de contrôle. ``CONTROLES`` range
  chaque contrôle du registre dans une nature. Une « mesure » (budget, projet, ressource) n'est pas un contrôle : elle ne
  se teste pas et doit être remplacée par un contrôle.
- Testeur : jamais le propriétaire du risque. La 2e ligne teste ; pour ses propres risques, la 3e ligne.
- ``CONSTATS`` : résultats tirés des rapports et des états CIMA, avec le fait qui les prouve. Pour les autres contrôles,
  hypothèse : le résultat est conforme à la note d'efficacité. Un test réel s'enregistre de la même façon :
  ``CONSTATS["sanlamallianz"][("TV06", "Questionnaire médical")] = ("efficace", "Test du … : 25 dossiers, 0 anomalie")``.
- Un risque couvert seulement par des mesures, ou par rien, est « sans contrôle testable ».
- Net prudent : tant que la note n'est pas étayée par un constat, elle est abaissée d'un cran et la criticité nette est
  recalculée avec le taux de réduction de ce cran. La criticité nette du registre n'est pas modifiée.
"""

from math import ceil

from ..calculs import ECHELLES, zone

NATURES = {
    "limite": {"libelle": "Limite ou règle", "methode": "Recalculer le respect de la limite sur les quatre derniers trimestres et retrouver l'accord donné à chaque dépassement",
               "attendu": "Calcul signé et accords de dépassement", "frequence": "Trimestrielle"},
    "revue": {"libelle": "Revue périodique", "methode": "Lire les trois derniers comptes rendus : date, participants, écarts relevés et décisions suivies",
              "attendu": "Comptes rendus datés et suivi des décisions", "frequence": "Semestrielle"},
    "dossier": {"libelle": "Contrôle de dossiers", "methode": "Tirer 25 dossiers au hasard et refaire le contrôle ; au-delà d'une anomalie, le contrôle est à renforcer",
                "attendu": "Liste des 25 dossiers et anomalies", "frequence": "Trimestrielle"},
    "transfert": {"libelle": "Réassurance ou assurance", "methode": "Vérifier que le contrat est signé, la prime payée et le dernier sinistre bien récupéré",
                  "attendu": "Contrat signé, preuve de paiement et décompte de sinistre", "frequence": "Annuelle"},
    "informatique": {"libelle": "Dispositif informatique", "methode": "Faire un essai réel : restaurer une sauvegarde, simuler une alerte ou un accès interdit",
                     "attendu": "Compte rendu d'essai daté", "frequence": "Semestrielle"},
    "politique": {"libelle": "Politique ou procédure", "methode": "Vérifier l'approbation, la diffusion au personnel et l'application sur 10 cas réels",
                  "attendu": "Texte approuvé, accusés de réception et 10 cas vérifiés", "frequence": "Annuelle"},
    "formation": {"libelle": "Formation ou communication", "methode": "Comparer la liste des personnes touchées à l'effectif visé et mesurer ce qu'elles ont retenu",
                  "attendu": "Feuilles de présence et résultats du questionnaire", "frequence": "Annuelle"},
    "independant": {"libelle": "Regard indépendant", "methode": "Lire le dernier rapport et vérifier la correction de chaque anomalie signalée",
                    "attendu": "Rapport daté et tableau des recommandations", "frequence": "Annuelle"},
    "contrat": {"libelle": "Convention ou prestataire", "methode": "Contrôler 25 conventions ou factures : signature, validité, respect des engagements",
                "attendu": "Liste des 25 pièces et anomalies", "frequence": "Semestrielle"},
    "mesure": {"libelle": "Mesure, pas un contrôle", "methode": "Rien à tester : remplacer par un contrôle qui a un responsable, une fréquence et une preuve",
               "attendu": None, "frequence": None},
    "absent": {"libelle": "Aucun contrôle", "methode": "Rien à tester : créer un contrôle ou faire accepter le risque par le conseil d'administration",
               "attendu": None, "frequence": None},
}

_PAR_NATURE = {
    "limite": [
        "Pénalités de rachat contractuelles", "Politique de participation aux bénéfices", "Règles de souscription Groupe",
        "Règles de dispersion CIMA", "Plafond CIMA de 40 %", "Diversification sur plusieurs banques",
        "Exigences ALM du Comité actuariel Groupe", "Approbation Groupe des investissements",
        "Règles de souscription héritées de Prudential", "Tarif réglementaire automobile", "Plafonds par acte",
        "Règles de souscription", "Politique de placement validée par le conseil", "Provision pour annulations",
        "Valorisation à 12 mois pour les actions cotées", "Reprise de commissions en cas de rachat précoce",
    ],
    "revue": [
        "Suivi mensuel des prestations vs budget", "Suivi budgétaire des frais généraux (FG/CA 14,2 %)", "Outils de gestion du capital",
        "Suivi trimestriel Groupe", "Comité d'investissement (4 fois/an)", "Avis de l'équipe Asset Management Groupe", "Plan de trésorerie",
        "Contrôle de conformité des placements (2e ligne)", "Travaux d'apurement des comptes 41, 46 et 56",
        "Cartographie LBC trimestrielle", "Veille juridique", "Programme de contrôle annuel", "Veille concurrentielle",
        "Revue actuarielle annuelle", "Suivi budgétaire des frais", "Comité d'investissement", "Rapprochements mensuels",
        "Suivi Groupe des fournisseurs IT", "Veille réglementaire de la conformité", "Reporting mensuel au Groupe",
        "Administrateurs locaux au conseil", "Suivi des chargements par catégorie (C26)", "Contrôle annuel de l'état C4",
        "Représentation au conseil de la filiale", "Suivi des échéances", "Direction Risque et Conformité", "Suivi budgétaire",
        "Reporting au conseil", "Revue des dossiers dans l'inventaire annuel", "Suivi trimestriel de la marge",
        "Information de l'actionnaire", "Suivi intégré des impayés avec la Direction financière", "Suivi annuel de l'état C4",
        "Comité des opérations d'investissement (placements jusqu'à 770 M)", "Suivi de trésorerie par la Direction financière",
        "Suivi mensuel des transactions", "Suivi juridique des dossiers", "Contrôle de gestion et validation des dépenses",
        "Enquêtes mensuelles et NPS", "Système de suivi des plaintes", "Revue annuelle des tarifs",
        "Reporting au conseil (3 réunions en 2025)", "Gouvernance IT et migration Active Directory",
    ],
    "dossier": [
        "Validation des bulletins par les gestionnaires", "Questionnaire médical", "Vérification de l'encaissement avant règlement",
        "Contrôle des dossiers de prestations", "Contrôle de caisse (bon dispositif)", "Check-list des pièces par type de contrat",
        "Contrôle hiérarchique", "Traitement des réclamations", "Contrôles de second regard", "Calcul des PM contrat par contrat",
        "Sélection médicale", "Validation des propositions par la souscription", "Encaissements bancaires",
        "Contrôle des pièces de prestations", "Avis de paiement aux assurés", "Sélection médicale à la souscription",
        "Médecin-conseil", "Contrôle de la production par la Direction technique", "Enquêteur maison", "Avis du médecin expert",
        "Recalcul de la PREC sur toutes les branches", "Suivi des attestations", "Contrôle des agréments", "Registre des conseillers",
        "Liste des intermédiaires agréés", "Recette des projets", "Registre de l'article 417 mis à jour",
        "Service client", "Service clients", "Call center", "Migration en 4 phases avec certification des données",
    ],
    "transfert": [
        "Traité XL par tête (priorité 80 M, plein 400 M)", "Traité XL catastrophe (rétention 160 M, portée 6 Mds)",
        "Traités XL par tête et catastrophe", "Assurance des locaux", "Traité de réassurance (574 M de primes cédées)",
        "Réassurance (574 M de primes cédées en 2018)", "Traité en excédent de plein", "Facultatives au-delà de la capacité",
        "Traité de réassurance incendie", "Panel de 6 réassureurs",
    ],
    "informatique": [
        "Filtrage Bridger LexisNexis", "Sauvegardes informatiques", "Sauvegardes", "Filtrage des tiers",
        "Plateforme SMART (contrôle des prises en charge)", "SMART Prolink", "Intégration dans le système Mercure",
        "Preuves de paiement automatisées", "Champs obligatoires dans Orass (NIU)",
    ],
    "politique": [
        "Politiques Groupe adoptées par le CA", "Politiques Groupe déployées", "Politique de communication Groupe",
        "Politique de sécurité de l'information du Groupe", "Politique de sécurité de l'information",
        "Politique de sécurité de l'information (novembre 2025)", "Procédures actualisées avec délais légaux", "Politique de réassurance",
    ],
    "formation": [
        "Formations (CA, personnel, intermédiaires)", "Retraite stratégique et communication interne", "Formation initiale",
        "Formation obligatoire en ligne", "Formation du réseau",
    ],
    "independant": [
        "Audit Groupe des provisions techniques", "Recalcul des PM par un cabinet actuariel indépendant (mai 2025)",
        "Revue par le commissaire aux comptes", "Conseils fiscaux agréés", "Recalcul des PM par un cabinet indépendant (2025)",
        "Commissaire aux comptes", "Audit Groupe", "Revue actuarielle indépendante", "Expertise immobilière périodique",
        "Conseil fiscal externe", "Audit qualité ISO 9001", "Conseils externes", "Appui juridique du Groupe",
    ],
    "contrat": [
        "Prestataire spécialisé (Orsys)", "Nouveau modèle de convention MNS", "Contrats de prestation", "Conventions MNS",
        "Contrats de transition", "Avenants aux conventions de courtage", "Conventions avec les prestataires",
    ],
    "mesure": [
        "29 % des placements en DAT et liquidités", "Rendement des placements de 5,6 %", "Budget 2026 à 129 %", "Plan de réallocation 2025",
        "Task force IT de 30 jours", "Plan de remédiation sécurité", "Plan d'action à échéance 30/04/2026",
        "Fidélisation des grands comptes par la DG", "Plan de diversification Bancassurance / Individuel",
        "Nouveaux partenaires (Ecobank, UBC, BGFI, CECAW)", "Bonus de réemploi (juillet 2025)",
        "Innovation produits (UC, maladies redoutées)", "Implication de la DG", "Appui des équipes du Groupe",
        "Projet MySallia et simulateurs (action ST04)", "Communication Groupe", "Plan de capital",
        "Avances sur contrats (2,4 Mds) proposées au lieu du rachat", "Produits accessoires (331 M)", "Capital social de 6,38 Mds",
        "Mise en réserve des résultats", "Trésorerie bancaire de 11,2 Mds", "Réseau d'agences dans les 10 régions",
        "Plan de communication de la nouvelle marque", "Maintien de l'équipe dirigeante", "Concours de performance",
        "Campagne de lancement de la marque", "Actions RSE", "Paiement mobile des primes", "Communication de marque",
        "Restructuration du département santé", "Soutien possible de l'actionnaire",
        "Possibilité de recapitalisation par le groupe Belife", "Feuille de route digitale", "Projets infrastructure et sécurité",
        "Plan de communication", "Équipe dirigeante maintenue", "Nouveaux agents généraux et partenariats",
        "Bancassurance et microassurance", "Développement de la multirisque et de la microassurance", "Recrutements en cours",
        "Projet de migration SI",
    ],
    "absent": [
        "Aucun contrôle spécifique", "Aucun contrôle possible au niveau de la compagnie",
        "Aucun contrôle spécifique (pas de contre-expertise formalisée)", "Aucun contrôle propre (risque subi)",
    ],
}
CONTROLES = {c: nature for nature, cs in _PAR_NATURE.items() for c in cs}
SANS_TEST = ("mesure", "absent")

# Note d'efficacité la plus haute qu'un résultat autorise (4 = Fort, 2 = Faible, 1 = Inexistant).
NOTE_MAX = {"efficace": 4, "a_renforcer": 2, "defaillant": 1}

CONSTATS = {
    "sanlamallianz": {
        ("TV01", "Pénalités de rachat contractuelles"): ("a_renforcer", "Rachats partiels 2025 : +68 % sur un an, 171 % du budget"),
        ("TV02", "Audit Groupe des provisions techniques"): ("efficace", "L'audit 2025 a trouvé une provision injustifiée de 936 M et la PGG manquante de 1 650 M"),
        ("TV03", "Politique de participation aux bénéfices"): ("efficace", "Participation 2025 de 7 095 M pour un minimum réglementaire de 3 755 M"),
        ("TV05", "Suivi budgétaire des frais généraux (FG/CA 14,2 %)"): ("defaillant", "Les frais 2025 atteignent 167 % des chargements (état C26)"),
        ("FI03", "Plafond CIMA de 40 %"): ("efficace", "Dépôts à 29 % des engagements réglementés fin 2025"),
        ("OP01", "Migration en 4 phases avec certification des données"): ("a_renforcer", "Écart de 350 M sur les provisions décès après la migration"),
        ("OP03", "Contrôle de caisse (bon dispositif)"): ("efficace", "Dispositif de caisse jugé bon par le rapport de contrôle interne 2025"),
        ("OP04", "Contrôle hiérarchique"): ("a_renforcer", "Audit Groupe 2025 : 4 dossiers réglés hors délai, jusqu'à 47 jours de retard"),
        ("OP05", "Travaux d'apurement des comptes 41, 46 et 56"): ("a_renforcer", "Analyse des comptes réalisée à 75 % seulement"),
        ("CO01", "Nouveau modèle de convention MNS"): ("a_renforcer", "127 MNS sur 278 ont une convention signée au 28/02/2025"),
        ("CO02", "Filtrage Bridger LexisNexis"): ("efficace", "469 alertes en 2025, toutes traitées"),
        ("CO04", "Politiques Groupe adoptées par le CA"): ("a_renforcer", "Code de conduite pas encore envoyé au personnel (rapport de contrôle interne)"),
        ("IM01", "Traitement des réclamations"): ("a_renforcer", "Partenariat avec la BEAC suspendu après un litige sur un ancien sinistre"),
        ("OP08", "Rapprochements mensuels"): ("a_renforcer", "Comptes anciens non justifiés et écart de 350 M relevés par l'audit 2025"),
        ("OP11", "Conventions MNS"): ("a_renforcer", "127 MNS sur 278 ont une convention signée au 28/02/2025"),
        ("RP01", "Audit Groupe"): ("efficace", "L'audit 2025 a trouvé les positions fictives de 227 M et la provision injustifiée de 936 M"),
    },
    "belife-vie": {
        ("TV01", "Pénalités de rachat contractuelles"): ("efficace", "Rachats 2018 limités à 2,5 % des provisions d'ouverture"),
        ("TV03", "Politique de participation aux bénéfices"): ("defaillant", "2018 : 594 M versés aux assurés pour 16 M de revenu net des placements"),
        ("TV04", "Sélection médicale"): ("efficace", "Sinistres décès 2018 : 3,1 % des primes"),
        ("TV05", "Suivi des chargements par catégorie (C26)"): ("efficace", "Frais 2018 : 68 % des chargements (état C26)"),
        ("FI03", "Plafond CIMA de 40 %"): ("efficace", "Dépôts 2018 à 39 % des engagements réglementés, tout près de la limite"),
        ("FI07", "Représentation au conseil de la filiale"): ("a_renforcer", "La filiale IARD perd 2 359 M en 2025"),
        ("OP04", "Suivi des échéances"): ("a_renforcer", "Fin 2018 : 5 766 M à payer pour 4 638 M réglés dans l'année"),
        ("OP06", "Direction Risque et Conformité"): ("a_renforcer", "Aucune mission d'audit interne n'a vérifié le dispositif en 2025"),
    },
    "belife-iard": {
        ("TN01", "Plateforme SMART (contrôle des prises en charge)"): ("a_renforcer", "Sinistres santé 2025 : 87 % des primes de la branche"),
        ("TN02", "Recalcul de la PREC sur toutes les branches"): ("efficace", "PREC portée de 1 326 M à 3 459 M en 2025 après l'inspection de la CRCA"),
        ("TN03", "Contrôle de la production par la Direction technique"): ("defaillant", "Sanction en 2025 pour sous-tarification automobile"),
        ("TN06", "Registre de l'article 417 mis à jour"): ("a_renforcer", "Injonctions de la CRCA en 2025 sur la réassurance"),
        ("TN08", "Médecin-conseil"): ("a_renforcer", "Sinistres santé 2025 : 87 % des primes de la branche"),
        ("FI01", "Suivi trimestriel de la marge"): ("a_renforcer", "Marge passée de 269 % à 122 % en un an"),
        ("FI02", "Information de l'actionnaire"): ("defaillant", "Aucune consultation des actionnaires dans les PV de mai 2026, malgré des capitaux propres à 47 % du capital"),
        ("FI03", "Politique de placement validée par le conseil"): ("defaillant", "Dépôts à 45 % des engagements réglementés pour une limite de 40 %"),
        ("FI05", "Suivi annuel de l'état C4"): ("a_renforcer", "Couverture des engagements passée de 176 % à 116 % en un an"),
        ("FI07", "Politique de placement validée par le conseil"): ("defaillant", "Obligations à 64,5 % des engagements réglementés pour une limite de 50 %"),
        ("OP03", "Procédures actualisées avec délais légaux"): ("a_renforcer", "Injonctions de la CRCA en 2025 sur les délais et la traçabilité des paiements"),
        ("OP04", "Direction Risque et Conformité"): ("defaillant", "Aucune mission d'audit interne en 2025"),
        ("OP04", "Audit qualité ISO 9001"): ("efficace", "Audit de surveillance de juillet 2025 réussi"),
        ("CO01", "Contrôle des agréments"): ("defaillant", "Sanction en 2025 pour collaboration avec des intermédiaires non autorisés"),
        ("CO02", "Suivi des attestations"): ("a_renforcer", "Contrôle de la DNA fin 2025 : irrégularités sur la production 2021-2024"),
        ("CO03", "Filtrage des tiers"): ("efficace", "49 865 polices filtrées en 2025 ; filtrage en temps réel pas encore intégré à Mercure"),
        ("ST04", "Contrôle de gestion et validation des dépenses"): ("defaillant", "Charges de gestion 2025 : +26 % sur un an"),
        ("OP05", "Contrôles de second regard"): ("a_renforcer", "433 M de provision pour annulations et 253 M de charges sur exercices antérieurs en 2025"),
        ("OP09", "Liste des intermédiaires agréés"): ("defaillant", "Sanction en 2025 pour collaboration avec des intermédiaires non autorisés"),
    },
}

_LIGNE_2 = {"sanlamallianz": "Directeur Conformité, Risques, Contrôle & Qualité"}
_LIGNE_3 = {"sanlamallianz": "Audit interne Groupe"}


def _testeur(pid, risque):
    ligne2 = _LIGNE_2.get(pid, "Directeur Risque et Conformité")
    ligne3 = _LIGNE_3.get(pid, "Cabinet d'audit externe")
    # Le conseil ne peut pas être contrôlé par un directeur qui lui rend compte.
    return ligne3 if risque["proprietaire"] in (ligne2, "Conseil d'administration") else ligne2


def _hypothese(note):
    """Résultat supposé, conforme à la note d'efficacité."""
    return "efficace" if note >= 3 else "a_renforcer" if note == 2 else "defaillant"


def _echeance(risque, prudente):
    """Les risques prioritaires qui changeraient de zone sans preuve passent en premier."""
    if risque["prioritaire"]:
        return "2027-03-31" if zone(prudente) != risque["zone_nette"] else "2027-06-30"
    return "2027-09-30" if zone(prudente) != risque["zone_nette"] else "2027-12-31"


def prouver(pid, r):
    """Tests des contrôles d'un risque évalué, solidité de la note et criticité nette prudente."""
    note = r["efficacite"]
    constats = {c: CONSTATS[pid][(r["code"], c)] for c in r["controles"] if (r["code"], c) in CONSTATS[pid]}
    if all(CONTROLES[c] in SANS_TEST for c in r["controles"]):
        preuve = "sans_controle"
    elif not constats:
        preuve = "hypothese"
    elif min(NOTE_MAX[res] for res, _ in constats.values()) < note:
        preuve = "contredite"
    else:
        preuve = "etayee"
    note_prudente = max(1, note - 1) if preuve != "etayee" else note
    prudente = r["criticite_nette"]
    if note_prudente != note:
        reduction = next(e["reduction"] for e in ECHELLES["efficacite"] if e["niveau"] == note_prudente)
        prudente = max(prudente, ceil(r["criticite_brute"] * (1 - reduction)))
    tests = []
    for c in r["controles"]:
        nature = CONTROLES[c]
        testable = nature not in SANS_TEST
        resultat, fait = constats.get(c, (_hypothese(note) if testable else None, None))
        tests.append({"controle": c, "nature": nature, "resultat": resultat, "constat": fait, "hypothese": testable and fait is None,
                      "testeur": _testeur(pid, r) if testable else None, "echeance": _echeance(r, prudente) if testable else None})
    return {"preuve": preuve, "note_prudente": note_prudente, "criticite_prudente": prudente,
            "zone_prudente": zone(prudente), "tests": tests}


def controles(pid, evalues):
    lignes = [{**{k: r[k] for k in ("code", "libelle", "proprietaire", "prioritaire", "efficacite", "efficacite_libelle", "criticite_brute",
                                    "zone_brute", "criticite_nette", "zone_nette")}, **prouver(pid, r)} for r in evalues]
    tests = [t for l in lignes for t in l["tests"]]
    n = len(lignes)
    return {
        "natures": NATURES,
        "resume": {
            "controles": sum(1 for t in tests if t["nature"] not in SANS_TEST),
            "constates": sum(1 for t in tests if t["constat"]),
            "mesures": sum(1 for t in tests if t["nature"] == "mesure"),
            "preuves": {c: sum(1 for l in lignes if l["preuve"] == c) for c in ("etayee", "contredite", "hypothese", "sans_controle")},
            "moyenne_brute": round(sum(l["criticite_brute"] for l in lignes) / n, 1),
            "moyenne_nette": round(sum(l["criticite_nette"] for l in lignes) / n, 1),
            "moyenne_prudente": round(sum(l["criticite_prudente"] for l in lignes) / n, 1),
            "hors_tolerance_nette": sum(1 for l in lignes if l["zone_nette"] == "hors_tolerance"),
            "hors_tolerance_prudente": sum(1 for l in lignes if l["zone_prudente"] == "hors_tolerance"),
        },
        # En tête : les risques qui changeraient de zone sans preuve, prioritaires d'abord, puis le plus grand écart.
        "risques": sorted(lignes, key=lambda l: (l["zone_prudente"] == l["zone_nette"], not l["prioritaire"],
                                                 l["criticite_nette"] - l["criticite_prudente"], -l["criticite_brute"], l["code"])),
    }
