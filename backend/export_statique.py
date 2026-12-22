"""Exporte toutes les réponses de l'API en fichiers JSON, pour une version statique du tableau de bord.

Les données de l'ERM sont fixes (registres, notations, états CIMA écrits dans ``erm/``) : chaque réponse de
l'API peut donc être calculée une fois pour toutes au moment du build. Le site obtenu (GitHub Pages, Vercel…)
n'a besoin d'aucun serveur Python.

Usage : ``python backend/export_statique.py [dossier]``
(par défaut ``frontend/public/donnees``, que Vite copie dans ``frontend/dist`` au build).

Arborescence produite :
- ``perimetres.json`` et ``comparaison-vie.json`` (points communs à tous les périmètres) ;
- ``<perimetre>/<point>.json`` pour chaque point d'API et chaque périmètre,
  dont ``<perimetre>/risques/<code>.json`` pour la fiche de chaque risque.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app  # noqa: E402
from erm.perimetres import PERIMETRES  # noqa: E402

GLOBAUX = ["perimetres", "comparaison-vie"]
PAR_PERIMETRE = [
    "synthese", "comite", "contexte", "sources", "referentiel", "risques", "cartes/brute", "cartes/nette",
    "controles", "strategies", "indicateurs", "comparaison", "gouvernance", "coso", "reponses", "capital",
    "culture", "finances",
]
DOSSIER_DEFAUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frontend", "public", "donnees")


def exporter(dossier=DOSSIER_DEFAUT):
    """Écrit les fichiers JSON dans ``dossier`` et renvoie leur nombre."""
    client = create_app().test_client()
    nombre = 0

    def ecrire(chemin, url):
        nonlocal nombre
        r = client.get(url)
        if r.status_code != 200:
            raise RuntimeError(f"{url} a répondu {r.status_code}")
        fichier = os.path.join(dossier, f"{chemin}.json")
        os.makedirs(os.path.dirname(fichier), exist_ok=True)
        with open(fichier, "w", encoding="utf-8") as f:
            json.dump(r.get_json(), f, ensure_ascii=False, separators=(",", ":"))
        nombre += 1

    for point in GLOBAUX:
        ecrire(point, f"/api/{point}")
    for pid, p in PERIMETRES.items():
        for point in PAR_PERIMETRE:
            ecrire(f"{pid}/{point}", f"/api/{point}?perimetre={pid}")
        for r in p.registre:
            ecrire(f"{pid}/risques/{r['code']}", f"/api/risques/{r['code']}?perimetre={pid}")
    return nombre


if __name__ == "__main__":
    cible = sys.argv[1] if len(sys.argv) > 1 else DOSSIER_DEFAUT
    print(f"{exporter(cible)} fichiers JSON écrits dans {os.path.normpath(cible)}")
