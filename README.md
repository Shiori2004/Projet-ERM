# Projet ERM – SanlamAllianz Vie et Belife (Vie et IARD)

Tableau de bord de gestion des risques de l'entreprise (ERM) réalisé dans le cadre du cours
**Mesure et gestion des risques (5-IFA1)**. Trois périmètres, au choix dans le sélecteur « Compagnie analysée » :

- **SanlamAllianz Cameroun Assurances Vie**, exercice 2025 ;
- **Belife Vie** (ex-Beneficial Life, groupe Prudential, repris par la famille Brown en 2025) : derniers états CIMA
  disponibles, **exercice 2018** (la base ne contient aucun état Vie Belife plus récent ; la date est signalée sur
  chaque page), complétés par les chiffres de marché 2025 de la presse ;
- **Belife IARD** (ex-Prudential Beneficial General Insurance), exercice 2025.

Les sept étapes sont refaites pour chaque périmètre avec les mêmes échelles et zones. Chaque tableau de bord est centré
sur sa compagnie : la comparaison SanlamAllianz Vie / Belife Vie (risques et KRI communs) n'apparaît que sur la page
« Comparaison ». Belife IARD n'est pas comparée.

- **API** : Flask (`backend/`) – contient le registre des risques, les échelles, les calculs de criticité,
  les stratégies, les KPI/KRI (calculés à partir des états CIMA) et la gouvernance.
- **Interface** : React + Vite + Recharts (`frontend/`) – une page par étape de la démarche.
  Design repris de l'Observatoire de la mobilité de Yaoundé (Inter + Source Serif 4, icônes lucide-react),
  aux couleurs de SanlamAllianz et de l'ENSPY. Logos : `frontend/src/assets/` (voir `frontend/src/marque.js`).

## Démarche (une page par étape)

| Étape | Page | Contenu |
|---|---|---|
| 1 | Contexte | Identité, vision, mission, 3 objectifs stratégiques, organisation, processus, SWOT, parties prenantes |
| 2 | Identification des risques | Registre codifié (48 risques pour SanlamAllianz Vie, 44 pour Belife Vie, 43 pour Belife IARD ; familles TV/TN, FI, OP, CO, RP, ST, IM), approche descendante / ascendante, processus, objectifs, grille COSO, opportunités |
| 3 | Risques bruts | Échelles 1 à 5, criticité = probabilité × impact, carte des risques bruts |
| 4 | Stratégies de maîtrise | Risques prioritaires (criticité ≥ 12) : traitement, actions, responsable, échéance, état à la date du jour, criticité visée, budget maximal, responsables à relancer ; réponse 4T et test économique pour tous les risques |
| 5 | KPI et KRI | Formule, fréquence, seuil d'alerte, limite, valeur calculée, statut ; traitement de chaque limite franchie (écart, action, responsable, date de retour) ; indicateurs à mesurer quand la donnée manque |
| 6 | Risques nets | Efficacité des contrôles, carte nette avec zones d'appétence / tolérance, comparaison brut / net |
| 7 | Limites et gouvernance | Limites et pistes d'amélioration, matrice d'engagement, CA, comités, 3 lignes de défense, revues, culture du risque, plans de continuité |

Annexe « Capital et stress » : SCR simplifié (VaR 99,5 %, agrégation avec diversification), ratio de solvabilité,
RORAC, appétence exprimée en capital, cinq stress tests par périmètre (graphique, aussi sur l'accueil) et plan de
rétablissement recalculé levier par levier.

### Apports du cours ERM (ENSPY, M2 Actuariat)

Module `backend/erm/cours/`, appliqué aux trois périmètres :
- **Cube COSO** : chaque risque est classé par catégorie d'objectifs (stratégique, opérationnel, reporting,
  conformité) et par niveau (entité, division, unité commerciale, filiale / Groupe) ; la grille montre les cases vides
  avant et après les ajouts.
- **Nouveaux risques** (`nouveaux_risques.py`, champ `origine`, non affiché dans l'interface) trouvés grâce au cube COSO, à la taxonomie des risques,
  au risque opérationnel de Bâle II, à la décomposition du risque biométrique (niveau, tendance, volatilité) et au risque
  lié aux personnes (agence, biais, aléa moral). Nouvelle famille **RP · Reporting**.
- **4T** (réduire, éviter, transférer, accepter) avec perte évitée comme budget maximal (`complements.py`).
- **SCR, ratio de solvabilité, RORAC, stress tests** (`capital.py`) : hypothèses affichées sur la page ; ordre de grandeur
  pédagogique, pas un calcul réglementaire.
- **Plan de rétablissement** (`retablissement.py`) : leviers, effet recalculé sur le SCR et les stress tests, apport en
  capital restant. **Limites franchies** (`depassements.py`) : traitement proposé et indicateurs ajoutés pour que chaque
  risque prioritaire soit suivi. Pour SanlamAllianz, la page Capital simule le vote de
  l'assemblée de 2026 sur le résultat 2025 (réserve, moitié, dividende : `VOTES`). Seuils, responsables et dates sont des propositions de l'équipe.
- **Suivi du plan d'action** (`suivi.py`) : pour enregistrer l'avancement réel d'une action, compléter `STATUTS`
  (statut et preuve). Sans statut, hypothèse : l'action n'est pas réalisée ; passé l'échéance,
  elle s'affiche « En retard » avec la mention « Hypothèse ».
- **Preuve des contrôles** (`preuves.py`) : méthode de test, testeur et date pour chaque contrôle ; `CONSTATS` tient les
  résultats tirés des rapports, avec leur preuve. Pour les autres, hypothèse : résultat conforme à la note. Le « net
  prudent » baisse d'un cran toute note non confirmée, sans modifier la criticité nette du registre.
- **Accueil « comité des risques »** (`comite.py`) : cinq décisions au plus par périmètre, avec recommandation, instance et
  date, puis limites franchies, actions en retard et contrôles défaillants. Un test vérifie que chaque risque hors
  tolérance est couvert par une décision.
- **Simulateur de chocs** (`simulateur.py`) : l'API fournit les paramètres, le navigateur calcule la perte, la marge et le
  capital à apporter. Un test vérifie que les réglages prédéfinis redonnent les stress tests.
- **Culture du risque** (six piliers, enquête en 5 questions, ISAP 6, indicateurs), **PCA** et **opportunités** (`culture.py`).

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

## Mise en ligne (GitHub Pages)

Les données de l'ERM sont fixes : le site en ligne est une version statique, sans serveur Python.
`backend/export_statique.py` enregistre chaque réponse de l'API en fichier JSON (`frontend/public/donnees/`),
puis `npm run build:statique` compile l'interface pour qu'elle lise ces fichiers au lieu d'appeler Flask.

Le workflow `.github/workflows/pages.yml` fait tout cela (tests compris) et publie le site à chaque mise à jour de
`main`, à l'adresse https://shiori2004.github.io/Projet-ERM/. À faire une seule fois dans le dépôt :
**Settings > Pages > Build and deployment > Source : GitHub Actions**.

Tester la version statique en local :

```bash
python backend/export_statique.py
cd frontend
npm run build:statique
npm run preview -- --mode statique
```

Après une modification des notations ou des données, il suffit de pousser sur `main` : le site se met à jour seul.

### Hébergement de secours (Netlify)

Si GitHub Pages ne s'ouvre pas sur un réseau (certaines connexions mobiles), le même site peut aussi être publié
sur Netlify. Le fichier `netlify.toml` contient déjà la commande de build et le dossier à publier. À faire une
seule fois : sur https://app.netlify.com, **Add new project > Import an existing project > GitHub**, choisir
`Shiori2004/Projet-ERM`, puis **Deploy**. Netlify republie ensuite le site à chaque mise à jour de `main`.

## Points d'API

Chaque point accepte `?perimetre=sanlamallianz|belife-vie|belife-iard` (par défaut `sanlamallianz`).
`/api/perimetres` liste les périmètres ; `/api/comparaison-vie` renvoie la comparaison SanlamAllianz Vie / Belife Vie.

`/api/synthese`, `/api/contexte`, `/api/referentiel`, `/api/risques` (`?famille=FI`, `?prioritaires=1`),
`/api/risques/<code>`, `/api/cartes/brute`, `/api/cartes/nette`, `/api/strategies`,
`/api/indicateurs` (`?type=KRI`), `/api/comparaison`, `/api/gouvernance`, `/api/finances`, `/api/sources`,
`/api/coso`, `/api/reponses` (4T), `/api/capital` (SCR et stress tests), `/api/culture` (culture du risque et PCA).

## Modifier l'analyse

Les notations (probabilité, impact, efficacité) se changent dans `backend/erm/risques.py`
(SanlamAllianz) et `backend/erm/belife/vie.py` / `iard.py` (Belife), les seuils des
indicateurs dans `backend/erm/indicateurs.py` : l'interface se met à jour automatiquement.
La vision et la raison d'être du Groupe sont officielles ; la vision et la mission de la filiale vie sont des
déclinaisons proposées par l'équipe.

## Infobulles de jargon et carte animée

Les sigles (SCR, RORAC, VaR, PREC, PSAP, KRI, CIMA…) sont soulignés en pointillés : au survol ou au clavier, une
infobulle les définit. La liste et les définitions sont dans `frontend/src/components/Jargon.jsx` (chaque définition
doit aussi avoir son entrée dans `en.js`).

La page « Risques nets » ouvre sur une carte animée : chaque code glisse de sa case brute à sa case nette. Boutons
Brut / Net pour figer un état, bouton « Animer brut → net » pour rejouer en boucle.

## Langue (FR / EN) et mode nuit

Les boutons **FR / EN** et **Mode nuit** sont dans la barre « Compagnie analysée » ; le choix est gardé
dans le navigateur. Le mode nuit suit d'abord le réglage du système.

Les contenus restent rédigés en français dans le backend. En anglais, le front traduit l'interface et chaque
texte reçu de l'API avec le dictionnaire `frontend/src/i18n/en.js` (clé = texte français exact, chargé
seulement quand on passe en anglais). Un texte ajouté ou modifié en français sans entrée dans ce dictionnaire
s'affiche en français : ajouter la ligne correspondante. Les identifiants (codes, zones, statuts…) ne sont
jamais traduits (liste `IDENTIFIANTS` dans `frontend/src/preferences.jsx`).
