// Les 7 étapes de la démarche ERM (ordre du plan de l'équipe).
export const ETAPES = [
  { n: 1, to: '/contexte', court: 'Contexte', titre: 'Poser le contexte', resume: 'Vision, mission, objectifs stratégiques, organisation, processus, SWOT et parties prenantes.' },
  { n: 2, to: '/registre', court: 'Identification', titre: 'Identifier les risques', resume: 'Registre codifié des risques, approches descendante et ascendante, sept familles, contrôle d\'exhaustivité par le cube COSO.' },
  { n: 3, to: '/risques-bruts', court: 'Risques bruts', titre: 'Évaluer les risques bruts', resume: 'Échelles de probabilité et d\'impact, criticité brute et carte des risques.' },
  { n: 4, to: '/strategies', court: 'Stratégies', titre: 'Définir les stratégies de maîtrise', resume: 'Traitement, actions, responsables et échéances pour les risques prioritaires.' },
  { n: 5, to: '/indicateurs', court: 'KPI et KRI', titre: 'Fixer les KPI et les KRI', resume: 'Formules, fréquences, seuils d\'alerte et limites, valeurs calculées à partir des états CIMA.' },
  { n: 6, to: '/risques-nets', court: 'Risques nets', titre: 'Évaluer les risques nets', resume: 'Efficacité des contrôles, carte nette avec appétence et tolérance, évolution brut / net.' },
  { n: 7, to: '/gouvernance', court: 'Gouvernance', titre: 'Limites et gouvernance', resume: 'Limites, pistes d\'amélioration, matrice d\'engagement et trois lignes de défense.' },
]
