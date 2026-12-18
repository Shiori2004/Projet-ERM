"""Périmètres d'analyse du tableau de bord : une compagnie et une branche.

- ``sanlamallianz`` : SanlamAllianz Cameroun Assurances Vie, exercice 2025 ;
- ``belife-vie`` : Belife Insurance (vie, ex-Beneficial Life / Prudential Beneficial), derniers états CIMA 2018 ;
- ``belife-iard`` : Belife Insurance General (IARD, ex-Prudential Beneficial General), exercice 2025.

Chaque périmètre fournit les mêmes éléments (registre, stratégies, indicateurs, gouvernance, contexte,
données financières) : l'API et l'interface les traitent tous de la même façon. Les échelles (1 à 5)
et les zones d'appétence / tolérance sont communes (``calculs.py``).
"""

from dataclasses import dataclass, field


@dataclass
class Perimetre:
    id: str
    compagnie: str          # 'sanlamallianz' ou 'belife'
    branche: str            # 'vie' ou 'iard'
    nom: str                # libellé court affiché (« Belife IARD »)
    societe: str            # raison sociale
    exercice: int           # année des données financières
    familles: dict
    registre: list
    strategies: list
    definitions_indicateurs: list
    limites: list
    niveaux_engagement: list
    matrice_engagement: list
    gouvernance: dict
    contexte: dict
    finances: dict
    chiffres_cles: list
    sources: dict
    actualites: list
    textes: dict
    avertissement: str | None = None   # mise en garde sur la date des données
    comparable_vie: bool = False       # entre dans l'encart comparatif « risques vie communs »
    extra: dict = field(default_factory=dict)

    def resume(self):
        return {
            "id": self.id, "compagnie": self.compagnie, "branche": self.branche, "nom": self.nom,
            "societe": self.societe, "exercice": self.exercice, "avertissement": self.avertissement,
            "comparable_vie": self.comparable_vie, "textes": self.textes,
        }


def _charger():
    from . import sanlamallianz
    from .belife import iard, vie
    from .cours import enrichir  # apports du cours ERM : COSO, nouveaux risques, SCR, RORAC
    return {p.id: enrichir(p) for p in (sanlamallianz.PERIMETRE, vie.PERIMETRE, iard.PERIMETRE)}


PERIMETRES = _charger()
PAR_DEFAUT = "sanlamallianz"

COMPAGNIES = [
    {"id": "sanlamallianz", "nom": "SanlamAllianz", "perimetres": ["sanlamallianz"]},
    {"id": "belife", "nom": "Belife", "perimetres": ["belife-vie", "belife-iard"]},
]


def perimetre(pid):
    return PERIMETRES.get((pid or PAR_DEFAUT).lower())
