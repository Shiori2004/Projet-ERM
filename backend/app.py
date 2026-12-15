"""API Flask du tableau de bord ERM de SanlamAllianz Cameroun Assurances Vie."""

import os

from flask import Flask, abort, jsonify, request, send_from_directory
from flask_cors import CORS

from erm import contexte, donnees_financieres as df, gouvernance
from erm.calculs import ECHELLES, SEUIL_PRIORITAIRE, ZONES, carte, comparaison, registre_evalue
from erm.indicateurs import indicateurs
from erm.risques import FAMILLES
from erm.strategies import STRATEGIES

DIST = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")


def create_app():
    app = Flask(__name__, static_folder=None)
    app.json.ensure_ascii = False
    app.json.sort_keys = False
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    @app.get("/api/sante")
    def sante():
        return {"statut": "ok"}

    @app.get("/api/synthese")
    def synthese():
        cr, c4 = df.COMPTE_RESULTAT_2025, df.COUVERTURE_ENGAGEMENTS_2025
        marge = next(m for m in df.MARGE_SOLVABILITE if m["annee"] == 2025)
        inds = indicateurs()
        comp = comparaison()
        return jsonify({
            "societe": df.SOCIETE, "exercice": df.EXERCICE,
            "chiffres_cles": {
                "chiffre_affaires": cr["primes_emises"],
                "croissance_ca": round(cr["primes_emises"] / 28_622.9 - 1, 4),
                "resultat_net": cr["resultat_net"],
                "provisions_mathematiques": df.BILAN_2025["provisions_mathematiques"],
                "taux_solvabilite": round(marge["disponible"] / marge["minimale"], 4),
                "taux_couverture": round(c4["actifs_admis"] / c4["engagements_reglementes"], 4),
                "part_de_marche": 0.31,
            },
            "risques": {
                "nombre": comp["nombre_risques"],
                "prioritaires": sum(1 for r in registre_evalue() if r["prioritaire"]),
                "zones_brutes": comp["zones_brutes"], "zones_nettes": comp["zones_nettes"],
                "baisse_moyenne_pct": comp["baisse_moyenne_pct"],
            },
            "indicateurs": {s: sum(1 for i in inds if i["statut"] == s) for s in ("vert", "orange", "rouge")},
            "alertes": [i for i in inds if i["statut"] == "rouge"],
        })

    @app.get("/api/contexte")
    def get_contexte():
        return jsonify({
            "identite": contexte.IDENTITE, "vision": contexte.VISION, "mission": contexte.MISSION,
            "objectifs": contexte.OBJECTIFS_STRATEGIQUES, "ecosysteme": contexte.ECOSYSTEME_INTERNE,
            "swot": contexte.SWOT, "parties_prenantes": contexte.PARTIES_PRENANTES,
            "segments": df.SEGMENTS_2025, "marche": df.MARCHE_VIE_2025,
            "groupe": contexte.GROUPE, "marche_cameroun": contexte.MARCHE_CAMEROUN_2025,
        })

    @app.get("/api/sources")
    def sources():
        return jsonify({
            "sources": [{"cle": k, **v} for k, v in contexte.SOURCES.items()],
            "actualites": [{**a, "source": contexte.SOURCES[a["source"]]} for a in contexte.ACTUALITES],
        })

    @app.get("/api/referentiel")
    def referentiel():
        return jsonify({"familles": FAMILLES, "echelles": ECHELLES, "zones": ZONES,
                        "seuil_prioritaire": SEUIL_PRIORITAIRE})

    @app.get("/api/risques")
    def risques():
        rs = registre_evalue()
        famille = request.args.get("famille")
        if famille:
            rs = [r for r in rs if r["famille"] == famille.upper()]
        if request.args.get("prioritaires") == "1":
            rs = [r for r in rs if r["prioritaire"]]
        return jsonify(rs)

    @app.get("/api/risques/<code>")
    def risque(code):
        r = next((r for r in registre_evalue() if r["code"] == code.upper()), None)
        if r is None:
            abort(404, description=f"Risque {code} introuvable")
        r["strategie"] = next((s for s in STRATEGIES if s["risque"] == r["code"]), None)
        r["indicateurs"] = [i for i in indicateurs() if r["code"] in i["risques"]]
        return jsonify(r)

    @app.get("/api/cartes/<type_carte>")
    def get_carte(type_carte):
        if type_carte not in ("brute", "nette"):
            abort(404, description="Carte inconnue : utilisez 'brute' ou 'nette'")
        return jsonify(carte(type_carte))

    @app.get("/api/strategies")
    def strategies():
        idx = {r["code"]: r for r in registre_evalue()}
        return jsonify([{**s, "libelle": idx[s["risque"]]["libelle"],
                         "famille": idx[s["risque"]]["famille"],
                         "criticite_brute": idx[s["risque"]]["criticite_brute"],
                         "criticite_nette": idx[s["risque"]]["criticite_nette"]} for s in STRATEGIES])

    @app.get("/api/indicateurs")
    def get_indicateurs():
        inds = indicateurs()
        t = request.args.get("type")
        if t:
            inds = [i for i in inds if i["type"] == t.upper()]
        return jsonify(inds)

    @app.get("/api/comparaison")
    def get_comparaison():
        return jsonify(comparaison())

    @app.get("/api/gouvernance")
    def get_gouvernance():
        idx = {r["code"]: r["libelle"] for r in registre_evalue()}
        return jsonify({
            "limites": [{**l, "libelle": idx[l["risque"]]} for l in gouvernance.LIMITES],
            "niveaux_engagement": gouvernance.NIVEAUX_ENGAGEMENT,
            "matrice_engagement": gouvernance.MATRICE_ENGAGEMENT,
            "gouvernance": gouvernance.GOUVERNANCE,
        })

    @app.get("/api/finances")
    def finances():
        return jsonify({
            "compte_resultat_2025": df.COMPTE_RESULTAT_2025, "bilan_2025": df.BILAN_2025,
            "couverture_engagements_2025": df.COUVERTURE_ENGAGEMENTS_2025,
            "marge_solvabilite": [{**m, "taux": round(m["disponible"] / m["minimale"], 4)} for m in df.MARGE_SOLVABILITE],
            "primes_pm": df.PRIMES_PM, "autres": df.AUTRES_FAITS_2025,
        })

    @app.errorhandler(404)
    def introuvable(e):
        if request.path.startswith("/api/"):
            return jsonify({"erreur": e.description}), 404
        return e

    # En production, Flask sert aussi le front React compilé (frontend/dist).
    @app.get("/", defaults={"chemin": ""})
    @app.get("/<path:chemin>")
    def front(chemin):
        if chemin.startswith("api/") or not os.path.isdir(DIST):
            abort(404)
        if chemin and os.path.exists(os.path.join(DIST, chemin)):
            return send_from_directory(DIST, chemin)
        return send_from_directory(DIST, "index.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
