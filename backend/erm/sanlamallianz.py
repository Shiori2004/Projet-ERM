"""Périmètre SanlamAllianz Cameroun Assurances Vie (exercice 2025).

Assemble les modules d'origine (contexte, données financières, risques, stratégies, indicateurs,
gouvernance) dans le format commun des périmètres.
"""

from . import contexte as ctx
from . import donnees_financieres as df
from . import gouvernance as gv
from .indicateurs import DEFINITIONS
from .perimetres import Perimetre
from .risques import FAMILLES, REGISTRE
from .strategies import STRATEGIES

_cr, _c4, _b = df.COMPTE_RESULTAT_2025, df.COUVERTURE_ENGAGEMENTS_2025, df.BILAN_2025
_marge = next(m for m in df.MARGE_SOLVABILITE if m["annee"] == 2025)
_ca_segments = 32_219

CONTEXTE = {
    "intro": "Identité, vision, mission, objectifs stratégiques, écosystème interne et parties prenantes de "
             "SanlamAllianz Vie. La vision et la raison d'être du Groupe sont officielles ; celles de la filiale sont "
             "des déclinaisons proposées par l'équipe (sources : page « Sources et actualités »).",
    "identite": {
        "Raison sociale": ctx.IDENTITE["raison_sociale"], "Forme": ctx.IDENTITE["forme"],
        "Capital": ctx.IDENTITE["capital"], "Origine": ctx.IDENTITE["origine"],
        "Actionnariat": ctx.IDENTITE["actionnariat"], "Rang": ctx.IDENTITE["rang"],
        "Effectif": f"{ctx.IDENTITE['effectif']} collaborateurs",
    },
    "groupe": {
        "titre": "Groupe SanlamAllianz (actionnaire)",
        "citations": [
            {"titre": "Vision officielle du Groupe", "texte": ctx.GROUPE["vision_officielle"]},
            {"titre": "Raison d'être officielle", "texte": ctx.GROUPE["raison_etre_officielle"]},
        ],
        "details": {
            "Lancement": ctx.GROUPE["lancement"], "Présence": ctx.GROUPE["presence"],
            "Actionnariat": ctx.GROUPE["actionnariat"], "Gouvernance": ctx.GROUPE["gouvernance"],
            "Ambition": ctx.GROUPE["ambition"], "Piliers stratégiques": " · ".join(ctx.GROUPE["piliers"]),
        },
    },
    "vision": {"titre": "Vision de SanlamAllianz Vie (proposée)", "texte": ctx.VISION},
    "mission": {"titre": "Mission de SanlamAllianz Vie (proposée)", "texte": ctx.MISSION},
    "tuiles_marche": [
        {"libelle": "Marché camerounais 2025", "valeur": "296,88 Mds FCFA", "note": "Primes de toutes les assurances (vie et IARD). " + ctx.MARCHE_CAMEROUN_2025["rang_cima"] + "."},
        {"libelle": "Dont assurance vie", "valeur": "102,67 Mds FCFA", "note": "Hausse de 5,5 %. La vie fait 35 % du marché, avec 10 compagnies."},
        {"libelle": "Vie individuelle / collective", "valeur": "52,19 / 50,47", "note": "En Mds FCFA : contrats pris par des particuliers / contrats de groupe pris par des employeurs."},
        {"libelle": "Pénétration de l'assurance", "valeur": "≈ 1 %", "note": "Primes d'assurance rapportées au PIB du Cameroun : l'assurance reste peu répandue."},
    ],
    "objectifs": ctx.OBJECTIFS_STRATEGIQUES,
    "ecosysteme": ctx.ECOSYSTEME_INTERNE,
    "swot": ctx.SWOT,
    "parties_prenantes": ctx.PARTIES_PRENANTES,
    "activite": {
        "titre": "Chiffre d'affaires 2025 par segment",
        "colonnes": [
            {"cle": "segment", "libelle": "Segment"}, {"cle": "realise", "libelle": "Réalisé", "type": "millions"},
            {"cle": "budget", "libelle": "Budget", "type": "millions"}, {"cle": "pct_budget", "libelle": "% budget", "type": "pct0"},
            {"cle": "part", "libelle": "Part du CA", "type": "pct0"},
        ],
        "lignes": [{**s, "pct_budget": s["realise"] / s["budget"], "part": s["realise"] / _ca_segments} for s in df.SEGMENTS_2025],
    },
    "marche": {"titre": "Marché de l'assurance vie au Cameroun (2025, Mds FCFA)", "lignes": df.MARCHE_VIE_2025},
}

FINANCES = {
    "intro": "Séries extraites des états CIMA : Allianz Cameroun Assurances Vie (2012-2019), Saham Life (2015-2019) et "
             "SanlamAllianz Vie (2021-2025, données C25 en pro forma). Montants en millions de FCFA.",
    "series": {"Allianz Vie": "#0075c9", "Saham Life": "#c8901a", "SanlamAllianz Vie": "#003781"},
    "marge": {
        "titre": "Taux de couverture de la marge de solvabilité (état C11)",
        "points": [{**m, "taux": round(m["disponible"] / m["minimale"], 4)} for m in df.MARGE_SOLVABILITE],
        "note": "En 2018 et 2019, Allianz Vie était en déficit de marge (40 % et 98 %) : le risque FI01 s'est déjà "
                "matérialisé dans l'histoire de la société.",
    },
    "courbes": [
        {"titre": "Primes émises (Mds FCFA)", "points": [{"annee": p["annee"], "entite": p["entite"], "valeur": p["primes"]} for p in df.PRIMES_PM]},
        {"titre": "Provisions mathématiques (Mds FCFA)", "points": [{"annee": p["annee"], "entite": p["entite"], "valeur": p["pm"]} for p in df.PRIMES_PM]},
    ],
    "tableaux": [
        {
            "titre": "Actifs admis en représentation des engagements 2025 (état C4)",
            "colonnes": [
                {"cle": "classe", "libelle": "Classe d'actifs"}, {"cle": "achat", "libelle": "Prix de revient", "type": "millions"},
                {"cle": "realisation", "libelle": "Valeur de réalisation", "type": "millions"},
                {"cle": "ecart", "libelle": "Plus / moins-value latente", "type": "ecart"},
                {"cle": "poids", "libelle": "Poids", "type": "pct"},
            ],
            "lignes": [{**a, "ecart": a["realisation"] / a["achat"] - 1, "poids": a["realisation"] / _c4["actifs_admis"]}
                       for a in _c4["actifs"]],
        },
        {
            "titre": "Compte de résultat 2025 (extraits)",
            "colonnes": [{"cle": "libelle", "libelle": "Poste"}, {"cle": "valeur", "libelle": "M FCFA", "type": "millions"}],
            "lignes": [{"libelle": l, "valeur": _cr[k]} for l, k in [
                ("Primes émises", "primes_emises"), ("Produits des placements", "produits_placements"), ("Rachats", "rachats"),
                ("Capitaux échus", "capitaux_echus"), ("Sinistres décès", "sinistres_deces"),
                ("Dotation aux provisions mathématiques", "dotation_provisions_math"), ("Commissions", "commissions"),
                ("Frais généraux", "frais_generaux"), ("Impôt sur les bénéfices", "impots_benefices"), ("Résultat net", "resultat_net")]],
        },
    ],
}

CHIFFRES_CLES = [
    {"icone": "croissance", "libelle": "Chiffre d'affaires", "valeur": _cr["primes_emises"], "format": "mds",
     "note": f"+{round((_cr['primes_emises'] / 28_622.9 - 1) * 100, 1)} % vs 2024".replace(".", ",")},
    {"icone": "resultat", "libelle": "Résultat net", "valeur": _cr["resultat_net"], "format": "mds", "note": "dont ≈ 0,9 Md non récurrent"},
    {"icone": "provisions", "libelle": "Provisions mathématiques", "valeur": _b["provisions_mathematiques"], "format": "mds"},
    {"icone": "solvabilite", "ton": "vert", "libelle": "Marge de solvabilité", "valeur": round(_marge["disponible"] / _marge["minimale"], 4),
     "format": "pct0", "note": "minimum CIMA : 100 %", "cle": "taux_solvabilite"},
    {"icone": "couverture", "ton": "vert", "libelle": "Couverture des engagements", "valeur": round(_c4["actifs_admis"] / _c4["engagements_reglementes"], 4),
     "format": "pct0", "note": "minimum CIMA : 100 %", "cle": "taux_couverture"},
    {"icone": "marche", "libelle": "Part de marché vie", "valeur": 0.31, "format": "pct0", "note": "1er sur 10 compagnies"},
]

PERIMETRE = Perimetre(
    id="sanlamallianz", compagnie="sanlamallianz", branche="vie", nom="SanlamAllianz Vie",
    societe="SanlamAllianz Cameroun Assurances Vie", exercice=2025,
    familles=FAMILLES, registre=REGISTRE, strategies=STRATEGIES, definitions_indicateurs=DEFINITIONS,
    limites=gv.LIMITES, niveaux_engagement=gv.NIVEAUX_ENGAGEMENT, matrice_engagement=gv.MATRICE_ENGAGEMENT,
    gouvernance=gv.GOUVERNANCE, contexte=CONTEXTE, finances=FINANCES, chiffres_cles=CHIFFRES_CLES,
    sources=ctx.SOURCES, actualites=ctx.ACTUALITES,
    textes={
        "marque": "SanlamAllianz Vie Cameroun · 2025",
        "hero_titre": "Gestion des risques de SanlamAllianz Vie Cameroun",
        "hero_texte": "Contexte, registre des risques, cartes brute et nette, stratégies de maîtrise, KPI et KRI calculés à "
                      "partir des états CIMA, et gouvernance : la démarche complète, étape par étape.",
        "kicker": "SanlamAllianz Vie · ERM",
        "chiffres_titre": "Chiffres clés 2025",
        "chiffres_intro": "Issus des états CIMA et des rapports du dossier annuel 2025 (montants en FCFA).",
        "pied": "SanlamAllianz Cameroun Assurances Vie\nExercice clos au 31 décembre 2025\nMontants en FCFA",
        "annee_valeur": "2025",
    },
    comparable_vie=True,
)
