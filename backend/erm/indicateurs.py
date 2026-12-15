"""Étape 5 : indicateurs clés de performance (KPI) et de risque (KRI).

Chaque valeur 2025 est CALCULÉE à partir des chiffres de ``donnees_financieres``.
``sens`` indique si l'indicateur doit rester au-dessus ('plancher') ou au-dessous ('plafond')
de ses seuils. Statut : 'vert' (conforme), 'orange' (seuil d'alerte franchi), 'rouge' (limite franchie).
"""

from .donnees_financieres import (
    AUTRES_FAITS_2025 as F,
    BILAN_2025 as B,
    COMPTE_RESULTAT_2025 as CR,
    COUVERTURE_ENGAGEMENTS_2025 as C4,
    MARGE_SOLVABILITE,
    SEGMENTS_2025,
)

_marge_2025 = next(m for m in MARGE_SOLVABILITE if m["annee"] == 2025)
_corporate = next(s for s in SEGMENTS_2025 if s["segment"] == "Corporate")["realise"]
_ca_segments = sum(s["realise"] for s in SEGMENTS_2025)

DEFINITIONS = [
    # ------------------------------------------------------------------ KPI
    {"code": "KPI01", "type": "KPI", "nom": "Croissance du chiffre d'affaires",
     "formule": "(Primes émises N / Primes émises N-1) − 1", "unite": "%", "frequence": "Trimestrielle",
     "valeur": CR["primes_emises"] / 28_622.9 - 1, "sens": "plancher", "alerte": 0.09, "limite": 0.0,
     "risques": ["ST04"], "objectif": "OS1"},
    {"code": "KPI02", "type": "KPI", "nom": "Part de marché vie",
     "formule": "CA SAZ Vie / CA du marché vie (ASAC)", "unite": "%", "frequence": "Annuelle",
     "valeur": 0.31, "sens": "plancher", "alerte": 0.30, "limite": 0.27,
     "risques": ["ST04"], "objectif": "OS1"},
    {"code": "KPI03", "type": "KPI", "nom": "Ratio frais généraux / CA",
     "formule": "Frais généraux / Primes émises", "unite": "%", "frequence": "Mensuelle",
     "valeur": CR["frais_generaux"] / CR["primes_emises"], "sens": "plafond", "alerte": 0.15, "limite": 0.17,
     "risques": ["TV05"], "objectif": "OS2"},
    {"code": "KPI04", "type": "KPI", "nom": "Marge nette",
     "formule": "Résultat net / Primes émises", "unite": "%", "frequence": "Trimestrielle",
     "valeur": CR["resultat_net"] / CR["primes_emises"], "sens": "plancher", "alerte": 0.04, "limite": 0.02,
     "risques": ["FI01"], "objectif": "OS2"},
    {"code": "KPI05", "type": "KPI", "nom": "Rentabilité des capitaux propres (ROE)",
     "formule": "Résultat net / Capitaux propres", "unite": "%", "frequence": "Annuelle",
     "valeur": CR["resultat_net"] / B["capitaux_propres"], "sens": "plancher", "alerte": 0.15, "limite": 0.08,
     "risques": ["FI01"], "objectif": "OS2"},
    {"code": "KPI06", "type": "KPI", "nom": "Marge sur affaires nouvelles",
     "formule": "Valeur des affaires nouvelles (VNB) / Affaires nouvelles", "unite": "%", "frequence": "Trimestrielle",
     "valeur": F["vnb"] / F["nouvelles_affaires"], "sens": "plancher", "alerte": 0.08, "limite": 0.05,
     "risques": ["TV05", "ST04"], "objectif": "OS1"},
    {"code": "KPI07", "type": "KPI", "nom": "Rendement net des placements",
     "formule": "Revenus nets des placements / Encours moyen des placements", "unite": "%", "frequence": "Trimestrielle",
     "valeur": F["rendement_placements"], "sens": "plancher", "alerte": 0.045, "limite": 0.038,
     "risques": ["TV03"], "objectif": "OS2"},
    {"code": "KPI08", "type": "KPI", "nom": "Mise en œuvre des recommandations de contrôle",
     "formule": "Recommandations clôturées / Recommandations validées", "unite": "%", "frequence": "Trimestrielle",
     "valeur": F["recommandations_closes"] / F["recommandations_validees"], "sens": "plancher", "alerte": 0.90, "limite": 0.75,
     "risques": ["CO04"], "objectif": "OS3"},
    # ------------------------------------------------------------------ KRI
    {"code": "KRI01", "type": "KRI", "nom": "Couverture de la marge de solvabilité",
     "formule": "Marge disponible / Marge minimale réglementaire (5 % des PM)", "unite": "%", "frequence": "Trimestrielle",
     "valeur": _marge_2025["disponible"] / _marge_2025["minimale"], "sens": "plancher", "alerte": 1.15, "limite": 1.00,
     "risques": ["FI01"], "objectif": "OS2"},
    {"code": "KRI02", "type": "KRI", "nom": "Couverture des engagements réglementés",
     "formule": "Actifs admis en représentation / Engagements réglementés (état C4)", "unite": "%", "frequence": "Trimestrielle",
     "valeur": C4["actifs_admis"] / C4["engagements_reglementes"], "sens": "plancher", "alerte": 1.05, "limite": 1.00,
     "risques": ["FI01", "FI02"], "objectif": "OS2"},
    {"code": "KRI03", "type": "KRI", "nom": "Taux de rachat",
     "formule": "Rachats de l'exercice / Provisions mathématiques d'ouverture", "unite": "%", "frequence": "Mensuelle",
     "valeur": CR["rachats"] / B["provisions_math_ouverture"], "sens": "plafond", "alerte": 0.08, "limite": 0.12,
     "risques": ["TV01", "FI04"], "objectif": "OS2"},
    {"code": "KRI04", "type": "KRI", "nom": "Concentration du CA sur le Corporate",
     "formule": "Primes Corporate / Primes totales", "unite": "%", "frequence": "Trimestrielle",
     "valeur": _corporate / _ca_segments, "sens": "plafond", "alerte": 0.60, "limite": 0.70,
     "risques": ["ST01"], "objectif": "OS1"},
    {"code": "KRI05", "type": "KRI", "nom": "Dépôts bancaires / engagements réglementés",
     "formule": "Dépôts en banque (valeur de couverture) / Engagements réglementés", "unite": "%", "frequence": "Mensuelle",
     "valeur": 46_207.4 / C4["engagements_reglementes"], "sens": "plafond", "alerte": 0.25, "limite": 0.40,
     "risques": ["FI03"], "objectif": "OS2"},
    {"code": "KRI06", "type": "KRI", "nom": "Frais / chargements",
     "formule": "(Frais de gestion + d'acquisition) / (Chargements de gestion + d'acquisition) (état C26)", "unite": "%", "frequence": "Semestrielle",
     "valeur": F["frais_total"] / F["chargements_total"], "sens": "plafond", "alerte": 1.20, "limite": 1.50,
     "risques": ["TV05"], "objectif": "OS2"},
    {"code": "KRI07", "type": "KRI", "nom": "Taux d'agents actifs",
     "formule": "Agents ayant vendu dans le mois / Agents inscrits", "unite": "%", "frequence": "Mensuelle",
     "valeur": F["agents_actifs"] / F["agents_total"], "sens": "plancher", "alerte": 0.50, "limite": 0.30,
     "risques": ["ST03"], "objectif": "OS1"},
    {"code": "KRI08", "type": "KRI", "nom": "Taux de réemploi des capitaux échus",
     "formule": "Réemploi / Capitaux échus", "unite": "%", "frequence": "Mensuelle",
     "valeur": F["reemploi"] / CR["capitaux_echus"], "sens": "plancher", "alerte": 0.30, "limite": 0.20,
     "risques": ["ST03", "TV01"], "objectif": "OS1"},
    {"code": "KRI09", "type": "KRI", "nom": "MNS disposant d'une convention signée",
     "formule": "MNS avec convention / MNS actifs", "unite": "%", "frequence": "Trimestrielle",
     "valeur": F["mns_conventions"] / F["mns_total"], "sens": "plancher", "alerte": 0.95, "limite": 0.80,
     "risques": ["CO01"], "objectif": "OS2"},
    {"code": "KRI10", "type": "KRI", "nom": "Part non récurrente du résultat",
     "formule": "Éléments exceptionnels / Résultat net", "unite": "%", "frequence": "Annuelle",
     "valeur": CR["elements_non_recurrents"] / CR["resultat_net"], "sens": "plafond", "alerte": 0.30, "limite": 0.50,
     "risques": ["FI01", "TV02"], "objectif": "OS2"},
    {"code": "KRI11", "type": "KRI", "nom": "Moins-value latente sur l'immobilier",
     "formule": "1 − Valeur de réalisation / Prix de revient des immeubles", "unite": "%", "frequence": "Annuelle",
     "valeur": 1 - 5_037.4 / 8_535.9, "sens": "plafond", "alerte": 0.20, "limite": 0.35,
     "risques": ["FI05"], "objectif": "OS2"},
    {"code": "KRI12", "type": "KRI", "nom": "Alertes LBC/FT traitées",
     "formule": "Alertes Bridger traitées / Alertes générées", "unite": "%", "frequence": "Trimestrielle",
     "valeur": F["alertes_lbc_traitees"] / F["alertes_lbc"], "sens": "plancher", "alerte": 0.98, "limite": 0.90,
     "risques": ["CO02"], "objectif": "OS2"},
    {"code": "KRI13", "type": "KRI", "nom": "Dossiers de prestations réglés hors délai",
     "formule": "Nombre de dossiers réglés après le délai contractuel", "unite": "nombre", "frequence": "Mensuelle",
     "valeur": F["dossiers_prestations_hors_delai"], "sens": "plafond", "alerte": 1, "limite": 5,
     "risques": ["OP04", "IM01"], "objectif": "OS1"},
    {"code": "KRI14", "type": "KRI", "nom": "Écart de provisions lié à la migration SI",
     "formule": "|Provisions ORASS − Provisions AALIS| (M FCFA)", "unite": "M FCFA", "frequence": "Mensuelle",
     "valeur": abs(F["ecart_provisions_migration"]), "sens": "plafond", "alerte": 50, "limite": 200,
     "risques": ["OP01", "TV02"], "objectif": "OS3"},
]


def statut(ind):
    v, a, l = ind["valeur"], ind["alerte"], ind["limite"]
    if ind["sens"] == "plancher":
        return "rouge" if v < l else "orange" if v < a else "vert"
    return "rouge" if v > l else "orange" if v > a else "vert"


def indicateurs():
    res = []
    for d in DEFINITIONS:
        res.append({**d, "valeur": round(d["valeur"], 4), "statut": statut(d)})
    return res
