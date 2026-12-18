"""Encart comparatif entre les deux assureurs vie : SanlamAllianz Vie et Belife Vie.

Seuls les risques vie COMMUNS (même code, même définition, mêmes échelles) et les KRI communs
(même formule, mêmes seuils) sont comparés. Les risques IARD de Belife ne sont jamais comparés.
Attention : les données de Belife Vie datent de 2018 (derniers états CIMA disponibles).
"""

from .calculs import evaluer_indicateurs, registre_evalue
from .perimetres import PERIMETRES


def comparaison_vie(a="sanlamallianz", b="belife-vie"):
    pa, pb = PERIMETRES[a], PERIMETRES[b]
    ra = {r["code"]: r for r in registre_evalue(pa)}
    rb = {r["code"]: r for r in registre_evalue(pb)}
    communs = [code for code in ra if code in rb]
    ia = {i["code"]: i for i in evaluer_indicateurs(pa.definitions_indicateurs) if i["type"] == "KRI"}
    ib = {i["code"]: i for i in evaluer_indicateurs(pb.definitions_indicateurs) if i["type"] == "KRI"}
    kri = [code for code in ia if code in ib and ia[code]["formule"] == ib[code]["formule"]]

    def moyenne(rs, cle):
        return round(sum(r[cle] for r in rs) / len(rs), 1)

    return {
        "perimetres": [
            {"id": p.id, "nom": p.nom, "exercice": p.exercice} for p in (pa, pb)
        ],
        "avertissement": pb.avertissement or pa.avertissement,
        "nombre_risques_communs": len(communs),
        "moyennes": {
            a: {"brute": moyenne([ra[c] for c in communs], "criticite_brute"), "nette": moyenne([ra[c] for c in communs], "criticite_nette")},
            b: {"brute": moyenne([rb[c] for c in communs], "criticite_brute"), "nette": moyenne([rb[c] for c in communs], "criticite_nette")},
        },
        "risques": [
            {"code": c, "libelle": ra[c]["libelle"], "famille": ra[c]["famille"],
             a: {k: ra[c][k] for k in ("criticite_brute", "criticite_nette", "zone_brute", "zone_nette")},
             b: {k: rb[c][k] for k in ("criticite_brute", "criticite_nette", "zone_brute", "zone_nette")},
             "ecart_net": rb[c]["criticite_nette"] - ra[c]["criticite_nette"]}
            for c in communs
        ],
        "kri": [
            {"code": c, "nom": ia[c]["nom"], "formule": ia[c]["formule"], "unite": ia[c]["unite"], "sens": ia[c]["sens"],
             "alerte": ia[c]["alerte"], "limite": ia[c]["limite"],
             a: {"valeur": ia[c]["valeur"], "statut": ia[c]["statut"], "annee": pa.exercice},
             b: {"valeur": ib[c]["valeur"], "statut": ib[c]["statut"], "annee": ib[c].get("annee", pb.exercice)}}
            for c in kri
        ],
    }
