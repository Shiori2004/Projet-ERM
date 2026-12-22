"""Suivi des indicateurs : indicateurs ajoutés pour les risques prioritaires qui n'en avaient pas, et traitement
de chaque limite franchie (écart à combler, action, responsable, date de retour sous la limite, instance d'escalade).

Un indicateur sans donnée dans nos sources garde ``valeur = None`` (statut « à mesurer ») : aucune valeur n'est
inventée ; ``collecte`` dit où trouver la donnée. Seuils, responsables et dates sont des propositions de l'équipe.
"""

from ..belife import donnees as bd
from ..donnees_financieres import (
    AUTRES_FAITS_2025 as F, COMPTE_RESULTAT_2025 as CR, COUVERTURE_ENGAGEMENTS_2025 as C4,
    MARGE_SOLVABILITE, SEGMENTS_2025,
)

_MARGE_SAZ = MARGE_SOLVABILITE[-1]["disponible"]
_BANCA = next(s for s in SEGMENTS_2025 if s["segment"] == "Bancassurance")
_ANOMALIES = sum(abs(F[k]) for k in ("provision_pm_injustifiee", "positions_fictives_iroko",
                                     "pgg_non_constituee_ex_allianz", "ecart_provisions_migration"))
_V, _VB, _VC = bd.VIE_COMPTE_RESULTAT, bd.VIE_BILAN, bd.VIE_C4
_I, _IB, _IC, _IF = bd.IARD_COMPTE_RESULTAT, bd.IARD_BILAN, bd.IARD_C4, bd.IARD_FAITS
_MARGE_IARD = bd.IARD_HISTORIQUE[-1]["disponible"]
_ENEO = 720.0  # exposition estimée du contentieux ENEO (PV du CA du 4 mai 2026)


def _classe(actifs, debut, cle):
    return next(a[cle] for a in actifs if a["classe"].startswith(debut))


def _ind(code, nom, formule, valeur, sens, alerte, limite, risques, objectif, frequence="Trimestrielle", unite="%", **extra):
    return {"code": code, "type": "KRI", "nom": nom, "formule": formule, "unite": unite, "frequence": frequence,
            "valeur": valeur, "sens": sens, "alerte": alerte, "limite": limite, "risques": risques, "objectif": objectif, **extra}


def _etat(code, valeur, risques, objectif):
    return _ind(code, "Exposition aux obligations d'État", "Obligations d'État admises / Actifs admis (état C4)", valeur,
                "plafond", 0.40, 0.50, risques, objectif)


def _cyber(code, risques, objectif):
    return _ind(code, "Exigences de sécurité informatique clôturées", "Exigences clôturées / Exigences ouvertes par l'audit",
                None, "plancher", 0.95, 0.80, risques, objectif, "Mensuelle",
                collecte="Direction des Systèmes d'information : suivi du plan de remédiation")


def _donnees_perso(code, risques, objectif):
    return _ind(code, "Traitements de données inscrits au registre", "Traitements documentés / Traitements recensés",
                None, "plancher", 0.95, 0.80, risques, objectif, collecte="Conformité : registre des traitements de données")


def _retention(code, risques, objectif):
    return _ind(code, "Rétention des contrats après le changement de marque", "Contrats renouvelés ou maintenus / Contrats à échéance",
                None, "plancher", 0.90, 0.80, risques, objectif, "Mensuelle", collecte="Système de gestion des contrats")


def _succession(code, risques, objectif):
    return _ind(code, "Postes clés avec un successeur désigné", "Postes clés couverts / Postes clés recensés",
                None, "plancher", 0.80, 0.50, risques, objectif, "Semestrielle", collecte="Ressources humaines : plan de succession")


AJOUTS = {
    "sanlamallianz": [
        _etat("KRI18", _classe(C4["actifs"], "Obligations d'État", "realisation") / C4["actifs_admis"], ["ST09"], "OS2"),
        _cyber("KRI19", ["OP02"], "OS3"),
        _donnees_perso("KRI20", ["CO05"], "OS2"),
        _ind("KRI21", "Réalisation du budget de bancassurance", "Primes de bancassurance / Budget de bancassurance",
             _BANCA["realise"] / _BANCA["budget"], "plancher", 0.95, 0.85, ["ST02"], "OS1", "Mensuelle"),
        _ind("KRI22", "Anomalies comptables à corriger", "Somme des anomalies relevées par l'audit (valeurs absolues) / Marge de solvabilité disponible",
             _ANOMALIES / _MARGE_SAZ, "plafond", 0.05, 0.10, ["RP01", "TV02"], "OS2"),
    ],
    "belife-vie": [
        _etat("KRI18", _classe(_VC["actifs"], "Obligations d'État", "realisation") / _VC["actifs_admis"], ["ST09"], "OS2"),
        _cyber("KRI19", ["OP02"], "OS3"),
        _donnees_perso("KRI20", ["CO05"], "OS2"),
        _ind("KRI23", "Missions d'audit interne réalisées", "Nombre de missions d'audit interne dans l'année [2025]",
             0, "plancher", 3, 1, ["OP06"], "OS3", "Semestrielle", "nombre", annee=2025),
        _retention("KRI24", ["ST06"], "OS1"),
        _succession("KRI25", ["OP07"], "OS3"),
        _ind("KRI26", "Commissions / primes", "Commissions / Primes émises", _V["commissions"] / _V["primes_emises"],
             "plafond", 0.12, 0.15, ["OP11"], "OS1"),
        _ind("KRI27", "États CIMA transmis dans les délais", "États transmis à temps / États dus", None, "plancher", 1.0, 0.90,
             ["RP01"], "OS2", "Annuelle", collecte="Direction financière : accusés de réception des états"),
    ],
    "belife-iard": [
        _ind("KRI13", "Rattrapage de la PREC", "Hausse de la PREC sur l'exercice / Primes émises",
             -_I["variation_prec"] / _I["primes_emises"], "plafond", 0.05, 0.10, ["TN02"], "OS2"),
        _ind("KRI14", "Exposition aux litiges / marge disponible", "Exposition estimée du litige ENEO / Marge de solvabilité disponible",
             _ENEO / _MARGE_IARD, "plafond", 0.10, 0.25, ["CO06"], "OS2"),
        _ind("KRI15", "Corrections comptables / primes", "(Provision pour annulations + charges sur exercices antérieurs) / Primes émises",
             (_I["provision_annulations"] + _I["charges_exercices_anterieurs"]) / _I["primes_emises"], "plafond", 0.03, 0.05, ["RP01"], "OS2"),
        _etat("KRI16", _classe(_IC["actifs"], "Obligations d'État", "v2025") / _IC["actifs_admis"], ["ST06"], "OS2"),
        _cyber("KRI17", ["OP02"], "OS3"),
        _donnees_perso("KRI18", ["CO04"], "OS2"),
        _ind("KRI19", "Injonctions de la CRCA clôturées", "Injonctions clôturées / Injonctions reçues", None, "plancher", 1.0, 0.80,
             ["OP03"], "OS1", collecte="Conformité : suivi des injonctions de l'inspection 2025"),
        _ind("KRI20", "Intermédiaires dont l'agrément est vérifié", "Intermédiaires vérifiés / Intermédiaires actifs", None, "plancher", 1.0, 0.95,
             ["CO01"], "OS2", "Mensuelle", collecte="Conformité : dossiers d'agrément des intermédiaires"),
        _retention("KRI21", ["ST01"], "OS3"),
        _ind("KRI22", "Satisfaction des assurés santé (NPS)", "Part de clients promoteurs − part de détracteurs", None, "plancher", 0.55, 0.30,
             ["IM01"], "OS3", "Mensuelle", collecte="Direction des Prestations : enquêtes mensuelles"),
        _ind("KRI23", "Hausse du coût moyen des sinistres", "(Coût moyen N / Coût moyen N-1) − 1", None, "plafond", 0.03, 0.06,
             ["TN09"], "OS1", collecte="Direction Technique : statistiques de sinistres par branche"),
        _succession("KRI24", ["OP06"], "OS3"),
        _ind("KRI25", "Factures de prestataires contrôlées", "Factures santé vérifiées après paiement / Factures santé payées", None, "plancher", 0.10, 0.05,
             ["OP08"], "OS1", "Mensuelle", collecte="Direction des Prestations : échantillon mensuel de factures"),
    ],
}

COMITE, CONSEIL = "Comité des risques exécutif", "Conseil d'administration"


def _t(ecart, unite, mesure, action, responsable, echeance, instance=COMITE):
    """``ecart`` : variation nécessaire pour revenir à la limite (négatif = à réduire), aux données de l'exercice."""
    return {"ecart": round(ecart), "ecart_unite": unite, "mesure": mesure, "action": action,
            "responsable": responsable, "echeance": echeance, "instance": instance}


M = "M FCFA"


def _net_vie():
    return _V["produits_placements"] - _V["charges_placements"]


_ACQUISES = _I["primes_emises"] + _I["variation_prec"]
_CHARGES_IARD = _I["sinistres_payes"] + _I["variation_sap"] + _I["commissions"] + _I["charges_gestion"]
_MALADIE = next(b for b in bd.IARD_BRANCHES if b["branche"] == "Maladie")
_OBLIGATIONS = sum(a["v2025"] for a in _IC["actifs"] if "bligations" in a["classe"] and "Actions" not in a["classe"])


def _plus(x):
    """Arrondi à l'unité supérieure (nombre d'agents, de conventions)."""
    return int(-(-x // 1))


def traitements(pid, cap):
    """Traitement proposé, par code d'indicateur. ``cap`` : résultat de ``capital`` (SCR et fonds propres)."""
    manque_scr = cap["scr"] - cap["fonds_propres"]
    if pid == "sanlamallianz":
        return {
            "KRI06": _t(1.5 * F["chargements_total"] - F["frais_total"], M, "frais de gestion et d'acquisition",
                        "Revoir les chargements des contrats collectifs au renouvellement et réduire les frais des produits les moins rentables",
                        "Directeur Actuariat et Technique", "2027-12-31"),
            "KRI07": _t(_plus(0.30 * F["agents_total"]) - F["agents_actifs"], "agents", "agents actifs dans le mois",
                        "Radier les agents sans vente depuis six mois, puis former et suivre chaque semaine les autres",
                        "Responsable Réseau commercial", "2027-09-30"),
            "KRI08": _t(0.20 * CR["capitaux_echus"] - F["reemploi"], M, "capitaux échus réemployés",
                        "Appeler chaque client 12 mois avant l'échéance et proposer un bonus de réemploi ou une rente",
                        "Directeur des Opérations", "2027-06-30"),
            "KRI09": _t(_plus(0.80 * F["mns_total"]) - F["mns_conventions"], "conventions", "conventions à signer",
                        "Bloquer les commissions des MNS sans convention signée, puis suspendre leur code de production",
                        "Responsable Réseau commercial", "2027-03-31"),
            "KRI10": _t(CR["elements_non_recurrents"] - (CR["resultat_net"] - CR["elements_non_recurrents"]), M, "résultat récurrent",
                        "Présenter au conseil un résultat récurrent séparé et rattacher le budget à ce seul résultat",
                        "Directeur Administratif et Financier", "2027-12-31", CONSEIL),
            "KRI11": _t(0.65 * 8_535.9 - 5_037.4, M, "valeur de réalisation des immeubles",
                        "Faire expertiser les immeubles, puis décider immeuble par immeuble : rénover, louer ou céder",
                        "Comité d'investissement", "2027-12-31"),
            "KRI14": _t(200 - abs(F["ecart_provisions_migration"]), M, "écart de provisions entre ORASS et AALIS",
                        "Rapprocher les provisions contrat par contrat et faire valider l'écart restant par le commissaire aux comptes",
                        "Directeur Actuariat et Technique", "2027-03-31"),
            "KRI22": _t(0.10 * _MARGE_SAZ - _ANOMALIES, M, "anomalies à corriger",
                        "Corriger les provisions et les comptes en anomalie avant la prochaine clôture et constituer la PGG manquante",
                        "Directeur Administratif et Financier", "2027-03-31", CONSEIL),
            "KRI-SCR": _t(manque_scr, M, "fonds propres (ou baisse du SCR)",
                          "Appliquer le plan de rétablissement de la page Capital", "Directeur Administratif et Financier", "2027-06-30", CONSEIL),
        }
    if pid == "belife-vie":
        return {
            "KPI03": _t(0.17 * _V["primes_emises"] - _V["frais_generaux"], M, "frais généraux",
                        "Fixer un budget de frais par direction et geler les dépenses non liées à la nouvelle marque",
                        "Directeur Administratif et Financier", "2027-12-31"),
            "KPI07": _t(0.038 * _VC["actifs_admis"] - _net_vie(), M, "revenus nets des placements",
                        "Placer l'excédent de dépôts et le produit des cessions en obligations CEMAC", "Comité d'investissement", "2027-12-31"),
            "KRI15": _t(0.25 * _VC["engagements_reglementes"] - _classe(_VC["actifs"], "Actions d'entreprises d'assurance", "realisation"), M,
                        "participations d'assurance", "Céder progressivement une partie des participations et suspendre tout nouvel achat",
                        CONSEIL, "2027-12-31", CONSEIL),
            "KRI16": _t(1.0 * _V["prestations_totales"] - _VB["provisions_sinistres_a_payer"], M, "prestations en attente",
                        "Régler les dossiers complets les plus anciens et rechercher les bénéficiaires des capitaux échus",
                        "Directeur des Opérations", "2027-06-30"),
            "KRI17": _t(_V["interets_credites_pm"] + _V["participations_liquidees"] - _net_vie(), M, "revenus nets des placements",
                        "Baisser le taux garanti des nouveaux contrats et relever le rendement des placements",
                        "Directeur Technique et Actuariat", "2027-12-31"),
            "KRI23": _t(1, "mission", "audit interne à réaliser", "Confier une première mission d'audit à un cabinet externe rattaché au comité d'audit",
                        CONSEIL, "2027-06-30", CONSEIL),
            "KRI-SCR": _t(manque_scr, M, "fonds propres (ou baisse du SCR)",
                          "Appliquer le plan de rétablissement de la page Capital", "Directeur Administratif et Financier", "2027-12-31", CONSEIL),
        }
    return {
        "KPI03": _t(0.27 * _I["primes_emises"] - _I["charges_gestion"], M, "charges de gestion",
                    "Bâtir le budget 2027 en base zéro et suivre les charges par centre de coûts", "Contrôleur de gestion", "2027-12-31"),
        "KPI04": _t(-_I["resultat_net"], M, "résultat net", "Suivre chaque mois un plan de retour à l'équilibre : tarifs santé, frais, impayés",
                    "Directeur général", "2027-12-31", CONSEIL),
        "KRI04": _t(0.80 * _MALADIE["primes"] - _MALADIE["sinistres"], M, "sinistres santé",
                    "Majorer ou résilier les contrats santé déficitaires et imposer l'accord préalable", "Directeur Technique", "2027-06-30"),
        "KRI05": _t(0.40 * _IC["engagements_reglementes"] - _classe(_IC["actifs"], "Dépôts en banque", "v2025"), M, "dépôts bancaires",
                    "Transférer l'excédent de dépôts vers des OPCVM, car les obligations dépassent aussi leur limite",
                    "Directeur Administratif et Financier", "2027-03-31"),
        "KRI06": _t(1.05 * _ACQUISES - _CHARGES_IARD, M, "sinistres, commissions et frais",
                    "Combiner hausse des tarifs santé, baisse des commissions et économies de gestion", "Directeur général", "2027-12-31", CONSEIL),
        "KRI07": _t(_IB["capital_social"] - 2 * _IB["capitaux_propres"], M, "apport en capital",
                    "Convoquer l'assemblée extraordinaire et reconstituer les capitaux propres", CONSEIL, "2027-06-30", CONSEIL),
        "KRI11": _t(1, "mission", "audit interne à réaliser", "Confier une première mission d'audit à un cabinet externe rattaché au comité d'audit",
                    CONSEIL, "2027-06-30", CONSEIL),
        "KRI12": _t(0.50 * _IC["engagements_reglementes"] - _OBLIGATIONS, M, "obligations",
                    "Ne pas renouveler les titres arrivant à échéance et réinvestir en OPCVM", "Comité des opérations d'investissement", "2027-12-31"),
        "KRI13": _t(0.10 * _I["primes_emises"] + _I["variation_prec"], M, "dotation annuelle à la PREC",
                    "Calculer la PREC chaque trimestre par branche pour éviter un nouveau rattrapage en fin d'année", "Directeur Technique", "2027-03-31"),
        "KRI14": _t(0.25 * _MARGE_IARD - _ENEO, M, "exposition au litige",
                    "Négocier une transaction et décider avec le commissaire aux comptes de la provision à constituer",
                    "Directeur Risque et Conformité", "2027-06-30", CONSEIL),
        "KRI15": _t(0.05 * _I["primes_emises"] - _I["provision_annulations"] - _I["charges_exercices_anterieurs"], M, "corrections comptables",
                    "Clôturer les comptes chaque trimestre et annuler les primes impayées dès 90 jours", "Directeur Administratif et Financier", "2027-06-30"),
        "KRI-SCR": _t(manque_scr, M, "fonds propres (ou baisse du SCR)",
                      "Appliquer le plan de rétablissement de la page Capital", "Directeur Administratif et Financier", "2027-06-30", CONSEIL),
        "KPI-RORAC": _t(-_I["resultat_net"], M, "résultat net", "Suivre chaque mois un plan de retour à l'équilibre : tarifs santé, frais, impayés",
                        "Directeur général", "2027-12-31", CONSEIL),
    }
