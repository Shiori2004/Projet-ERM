# Projet ERM – SanlamAllianz Vie et Belife (Vie et IARD)

Tableau de bord de gestion des risques de l'entreprise (ERM) réalisé dans le cadre du cours
**Mesure et gestion des risques (5-IFA1)**. Trois périmètres, au choix dans le sélecteur « Compagnie analysée » :

- **SanlamAllianz Cameroun Assurances Vie**, exercice 2025 ;
- **Belife Vie** (ex-Beneficial Life, groupe Prudential, repris par la famille Brown en 2025) : derniers états CIMA
  disponibles, **exercice 2018** (la base ne contient aucun état Vie Belife plus récent ; la date est signalée sur
  chaque page), complétés par les chiffres de marché 2025 de la presse ;
- **Belife IARD** (ex-Prudential Beneficial General Insurance), exercice 2025.

Les sept étapes sont refaites pour chaque périmètre avec les mêmes échelles et zones. Un encart de la synthèse compare
SanlamAllianz Vie et Belife Vie sur les seuls risques et KRI communs (mêmes codes, mêmes formules). Les risques IARD
sont présentés à part, sans comparaison.

- **API** : Flask (`backend/`) – contient le registre des risques, les échelles, les calculs de criticité,
  les stratégies, les KPI/KRI (calculés à partir des états CIMA) et la gouvernance.
- **Interface** : React + Vite + Recharts (`frontend/`) – une page par étape de la démarche.
  Design repris de l'Observatoire de la mobilité de Yaoundé (Inter + Source Serif 4, icônes lucide-react),
  aux couleurs de SanlamAllianz et de l'ENSPY. Logos : `frontend/src/assets/` (voir `frontend/src/marque.js`).

## Démarche (une page par étape)

| Étape | Page | Contenu |
|---|---|---|
| 1 | Contexte | Identité, vision, mission, 3 objectifs stratégiques, organisation, processus, SWOT, parties prenantes |
| 2 | Identification des risques | Registre codifié de 28 risques (TV, FI, OP, CO, ST, IM), approche descendante / ascendante, processus, objectifs |
| 3 | Risques bruts | Échelles 1 à 5, criticité = probabilité × impact, carte des risques bruts |
| 4 | Stratégies de maîtrise | 15 risques prioritaires (criticité ≥ 12) : traitement, actions, responsable, échéance |
| 5 | KPI et KRI | 22 indicateurs : formule, fréquence, seuil d'alerte, limite, valeur 2025 calculée, statut |
| 6 | Risques nets | Efficacité des contrôles, carte nette avec zones d'appétence / tolérance, comparaison brut / net |
| 7 | Limites et gouvernance | Limites et pistes d'amélioration, matrice d'engagement, CA, comités, 3 lignes de défense, revues |

Zones : appétence (criticité 1 à 6), tolérance (8 à 12), hors tolérance (15 à 25).

## Sources des données

Dossier « États financiers » fourni par l'équipe :
états CIMA 2025 de SanlamAllianz Cameroun Vie (bilan, CEG, CGPP, C1, C4, C11, C20, C25, C26, RA1),
rapports du dossier annuel 2025 (activité, contrôle interne, placements, LBC/FT, réassurance) et
états CIMA historiques d'Allianz Cameroun Assurances Vie (2012-2019) et de Saham Life (2015-2019).
Recherches web (site du Groupe SanlamAllianz, communiqués d'Allianz, EcoMatin, Atlas Magazine, Financial Afrik) :
vision officielle du Groupe, actionnariat, fusion au Cameroun, marché 2025, actualités. Liste complète dans la page
« Sources et actualités » et dans `backend/erm/contexte.py` (`SOURCES`).
Les chiffres sont regroupés dans `backend/erm/donnees_financieres.py` ; chaque risque cite sa donnée factuelle.

Belife : états CIMA Vie 2012-2018 (dossiers `DATABASE\<année>\VIE\PRUBGI`, mal nommés), états et rapport IARD 2025
(`DOSSIERS ANNUELS2025\IARD\BELIFE GENERAL`, `DATABASE\2025\IARD 2025\PRUBGI`), presse (EcoMatin) et site de
Belife. Chiffres dans `backend/erm/belife/donnees.py` (millions de FCFA).

## Lancer le projet

Prérequis : Python 3.10+ et Node.js 18+.

```bash
# 1. API Flask (port 5000)
cd backend
pip install -r requirements.txt
python app.py

# 2. Interface React (port 5173), dans un autre terminal
cd frontend
npm install
npm run dev
```

Ouvrir http://localhost:5173. En développement, Vite redirige `/api` vers Flask.

Version « tout-en-un » : `cd frontend && npm run build`, puis `python backend/app.py` et ouvrir
http://localhost:5000 (Flask sert alors le front compilé).

Tests de l'API : `cd backend && python -m pytest`.

## Points d'API

Chaque point accepte `?perimetre=sanlamallianz|belife-vie|belife-iard` (par défaut `sanlamallianz`).
`/api/perimetres` liste les périmètres ; `/api/comparaison-vie` renvoie la comparaison SanlamAllianz Vie / Belife Vie.

`/api/synthese`, `/api/contexte`, `/api/referentiel`, `/api/risques` (`?famille=FI`, `?prioritaires=1`),
`/api/risques/<code>`, `/api/cartes/brute`, `/api/cartes/nette`, `/api/strategies`,
`/api/indicateurs` (`?type=KRI`), `/api/comparaison`, `/api/gouvernance`, `/api/finances`, `/api/sources`.

## Modifier l'analyse

Les notations (probabilité, impact, efficacité) se changent dans `backend/erm/risques.py`
(SanlamAllianz) et `backend/erm/belife/vie.py` / `iard.py` (Belife), les seuils des
indicateurs dans `backend/erm/indicateurs.py` : l'interface se met à jour automatiquement.
La vision et la raison d'être du Groupe sont officielles ; la vision et la mission de la filiale vie sont des
déclinaisons proposées par l'équipe.
