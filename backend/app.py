"""API Flask du tableau de bord ERM : SanlamAllianz Vie et Belife (vie et IARD).

Chaque point d'API accepte ``?perimetre=sanlamallianz|belife-vie|belife-iard`` (SanlamAllianz Vie par défaut).
"""

import os

from flask import Flask, abort, jsonify, request, send_from_directory
from flask_cors import CORS

from erm.calculs import ECHELLES, SEUIL_PRIORITAIRE, ZONES, carte, comparaison, evaluer_indicateurs, registre_evalue
from erm import cours
from erm.cours.comite import comite
from erm.cours.preuves import controles, prouver
from erm.cours.suivi import suivre
from erm.comparaison_vie import comparaison_vie
from erm.perimetres import COMPAGNIES, PERIMETRES, perimetre

DIST = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")


def create_app():
    app = Flask(__name__, static_folder=None)
    app.json.ensure_ascii = False
    app.json.sort_keys = False
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    @app.get("/api/sante")
    def sante():
        return {"statut": "ok"}

    def p_courant():
        """Périmètre demandé par ?perimetre= (SanlamAllianz Vie par défaut)."""
        p = perimetre(request.args.get("perimetre"))
        if p is None:
            abort(404, description=f"Périmètre inconnu : {request.args.get('perimetre')}")
        return p

    def indicateurs(p):
        """Indicateurs évalués ; chaque limite franchie porte son traitement (action, responsable, date de retour)."""
        plans = p.extra["traitements"]
        return [{**i, "traitement": plans.get(i["code"]) if i["statut"] == "rouge" else None}
                for i in evaluer_indicateurs(p.definitions_indicateurs)]

    @app.get("/api/perimetres")
    def perimetres():
        return jsonify({"compagnies": COMPAGNIES, "perimetres": [p.resume() for p in PERIMETRES.values()]})

    @app.get("/api/synthese")
    def synthese():
        p = p_courant()
        inds = indicateurs(p)
        comp = comparaison(p)
        return jsonify({
            "perimetre": p.resume(), "societe": p.societe, "exercice": p.exercice,
            "chiffres_cles": p.chiffres_cles,
            "risques": {
                "nombre": comp["nombre_risques"],
                "prioritaires": sum(1 for r in registre_evalue(p) if r["prioritaire"]),
                "zones_brutes": comp["zones_brutes"], "zones_nettes": comp["zones_nettes"],
                "baisse_moyenne_pct": comp["baisse_moyenne_pct"],
            },
            "indicateurs": {s: sum(1 for i in inds if i["statut"] == s) for s in ("vert", "orange", "rouge", "a_mesurer")},
            "alertes": [i for i in inds if i["statut"] == "rouge"],
        })

    @app.get("/api/contexte")
    def get_contexte():
        return jsonify(p_courant().contexte)

    @app.get("/api/sources")
    def sources():
        p = p_courant()
        return jsonify({
            "sources": [{"cle": k, **v} for k, v in p.sources.items()],
            "actualites": [{**a, "source": p.sources[a["source"]]} for a in p.actualites],
        })

    @app.get("/api/referentiel")
    def referentiel():
        p = p_courant()
        return jsonify({"familles": p.familles, "echelles": ECHELLES, "zones": ZONES,
                        "seuil_prioritaire": SEUIL_PRIORITAIRE})

    @app.get("/api/risques")
    def risques():
        rs = registre_evalue(p_courant())
        famille = request.args.get("famille")
        if famille:
            rs = [r for r in rs if r["famille"] == famille.upper()]
        if request.args.get("prioritaires") == "1":
            rs = [r for r in rs if r["prioritaire"]]
        return jsonify(rs)

    @app.get("/api/risques/<code>")
    def risque(code):
        p = p_courant()
        r = next((r for r in registre_evalue(p) if r["code"] == code.upper()), None)
        if r is None:
            abort(404, description=f"Risque {code} introuvable")
        s = next((s for s in p.strategies if s["risque"] == r["code"]), None)
        r["strategie"] = suivre(p.id, s, r) if s else None
        r.update(prouver(p.id, r))
        r["indicateurs"] = [i for i in indicateurs(p) if r["code"] in i["risques"]]
        return jsonify(r)

    @app.get("/api/cartes/<type_carte>")
    def get_carte(type_carte):
        if type_carte not in ("brute", "nette"):
            abort(404, description="Carte inconnue : utilisez 'brute' ou 'nette'")
        return jsonify(carte(p_courant(), type_carte))

    @app.get("/api/controles")
    def get_controles():
        p = p_courant()
        return jsonify(controles(p.id, registre_evalue(p)))

    @app.get("/api/comite")
    def get_comite():
        p = p_courant()
        return jsonify(comite(p.id, indicateurs(p), cours.capital(p), controles(p.id, registre_evalue(p))))

    @app.get("/api/strategies")
    def strategies():
        p = p_courant()
        idx = {r["code"]: r for r in registre_evalue(p)}
        return jsonify([{**suivre(p.id, s, idx[s["risque"]]), "libelle": idx[s["risque"]]["libelle"],
                         "famille": idx[s["risque"]]["famille"],
                         "criticite_brute": idx[s["risque"]]["criticite_brute"],
                         "criticite_nette": idx[s["risque"]]["criticite_nette"]} for s in p.strategies])

    @app.get("/api/indicateurs")
    def get_indicateurs():
        inds = indicateurs(p_courant())
        t = request.args.get("type")
        if t:
            inds = [i for i in inds if i["type"] == t.upper()]
        return jsonify(inds)

    @app.get("/api/comparaison")
    def get_comparaison():
        return jsonify(comparaison(p_courant()))

    @app.get("/api/comparaison-vie")
    def get_comparaison_vie():
        return jsonify(comparaison_vie())

    @app.get("/api/gouvernance")
    def get_gouvernance():
        p = p_courant()
        idx = {r["code"]: r["libelle"] for r in registre_evalue(p)}
        return jsonify({
            "limites": [{**l, "libelle": idx[l["risque"]]} for l in p.limites],
            "niveaux_engagement": p.niveaux_engagement,
            "matrice_engagement": p.matrice_engagement,
            "gouvernance": p.gouvernance,
        })

    # ------------------------------------------------------------ Apports du cours ERM
    @app.get("/api/coso")
    def get_coso():
        p = p_courant()
        return jsonify(cours.grille_coso(p, registre_evalue(p)))

    @app.get("/api/reponses")
    def get_reponses():
        p = p_courant()
        return jsonify(cours.reponses(p, registre_evalue(p)))

    @app.get("/api/capital")
    def get_capital():
        return jsonify(cours.capital(p_courant()))

    @app.get("/api/culture")
    def get_culture():
        return jsonify(cours.culture_du_risque(p_courant()))

    @app.get("/api/finances")
    def finances():
        return jsonify(p_courant().finances)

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
