import { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react'

// Préférences d'affichage : langue (français / anglais) et thème (clair / nuit), gardées dans le navigateur.
const CLE_LANGUE = 'erm-langue'
const CLE_THEME = 'erm-theme'

function lire(cle, valides, defaut) {
  try {
    const v = window.localStorage.getItem(cle)
    return valides.includes(v) ? v : defaut
  } catch { return defaut }
}
function ecrire(cle, v) {
  try { window.localStorage.setItem(cle, v) } catch { /* stockage indisponible */ }
}

function themeInitial() {
  const prefere = typeof window !== 'undefined' && window.matchMedia?.('(prefers-color-scheme: dark)').matches ? 'sombre' : 'clair'
  return lire(CLE_THEME, ['clair', 'sombre'], prefere)
}

// Dictionnaire anglais (≈ 2 500 textes), chargé à la demande pour ne pas alourdir la version française.
let EN = {}
const chargerAnglais = () => import('./i18n/en.js').then((m) => { EN = m.default })

// Locale des nombres et des dates, lue par les fonctions de mise en forme (api.js).
let localeCourante = 'fr-FR'
export const locale = () => localeCourante

/** Remplace {cle} par vars.cle. */
const interpoler = (s, vars) => (vars ? s.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m)) : s)

/** Traduit un texte français (clé du dictionnaire) ; le texte français est renvoyé s'il n'a pas de traduction. */
export function traduire(langue, fr, vars) {
  if (typeof fr !== 'string') return fr
  return interpoler(langue === 'en' ? EN[fr] ?? fr : fr, vars)
}

// Champs servant d'identifiants (filtres, jointures, séries des graphiques) : jamais traduits.
const IDENTIFIANTS = new Set(['id', 'code', 'cle', 'type', 'statut', 'zone', 'zone_brute', 'zone_nette', 'sens', 'unite', 'niveau',
  'coso', 'famille', 'risque', 'risques', 'reponses', 'entite', 'approche', 'format', 'icone', 'ton', 'perimetre'])

// Montant isolé écrit à la française (« 5 037 M », « 12,8 Mds », « 109 % ») : réécrit à l'anglaise.
const MONTANT = /^([−+-]?)(\d{1,3}(?:[ \u00a0\u202f]\d{3})*|\d+)(?:,(\d+))?(\s?)(M FCFA|Mds FCFA|M|Mds|%)?$/
function nombreAnglais(s) {
  const m = s.match(MONTANT)
  if (!m) return s
  const [, signe, entier, decimales, , unite] = m
  // Les milliers ne sont regroupés que s'ils l'étaient en français (une année « 2025 » reste telle quelle).
  const n = /[ \u00a0\u202f]/.test(entier) ? entier.replace(/[ \u00a0\u202f]/g, ',') : entier
  const u = unite === '%' ? '%' : unite ? ` ${unite.replace('Mds', 'bn')}` : ''
  return `${signe}${n}${decimales ? `.${decimales}` : ''}${u}`
}

/** Traduit toutes les chaînes d'une réponse de l'API (les clés des objets et les identifiants sont conservés). */
export function traduireDonnees(langue, d, cle) {
  if (langue !== 'en' || d === null || d === undefined) return d
  if (typeof d === 'string') return IDENTIFIANTS.has(cle) ? d : EN[d] ?? nombreAnglais(d)
  if (Array.isArray(d)) return d.map((x) => traduireDonnees(langue, x, cle))
  if (typeof d === 'object') return Object.fromEntries(Object.entries(d).map(([k, v]) => [k, traduireDonnees(langue, v, k)]))
  return d
}

const Contexte = createContext({ langue: 'fr', theme: 'clair', t: (s) => s })

export function PreferencesProvider({ children }) {
  // Langue demandée, et langue appliquée une fois son dictionnaire chargé (pas de mélange pendant le chargement).
  const [demandee, setLangue] = useState(() => lire(CLE_LANGUE, ['fr', 'en'], 'fr'))
  const [langue, setLangueAppliquee] = useState('fr')
  const [theme, setTheme] = useState(themeInitial)
  localeCourante = langue === 'en' ? 'en-GB' : 'fr-FR'

  useEffect(() => {
    let actif = true
    ecrire(CLE_LANGUE, demandee)
    if (demandee === 'en') chargerAnglais().then(() => actif && setLangueAppliquee('en')).catch(() => {})
    else setLangueAppliquee('fr')
    return () => { actif = false }
  }, [demandee])
  useEffect(() => { document.documentElement.lang = langue }, [langue])
  useEffect(() => {
    const racine = document.documentElement
    racine.dataset.theme = theme
    racine.style.colorScheme = theme === 'sombre' ? 'dark' : 'light'
    ecrire(CLE_THEME, theme)
  }, [theme])

  const basculerTheme = useCallback(() => {
    // Transition douce des couleurs pendant le changement, puis retrait pour ne pas ralentir le reste.
    const racine = document.documentElement
    racine.classList.add('theme-transition')
    setTheme((v) => (v === 'sombre' ? 'clair' : 'sombre'))
    window.setTimeout(() => racine.classList.remove('theme-transition'), 450)
  }, [])

  const valeur = useMemo(() => ({
    langue, demandee, theme, setLangue, basculerTheme,
    t: (fr, vars) => traduire(langue, fr, vars),
  }), [langue, demandee, theme, basculerTheme])
  return <Contexte.Provider value={valeur}>{children}</Contexte.Provider>
}

export const usePreferences = () => useContext(Contexte)
export const useT = () => useContext(Contexte).t

/** Couleurs des graphiques Recharts (attributs SVG : pas de variables CSS). */
export function useCouleursGraphiques() {
  const { theme } = usePreferences()
  return theme === 'sombre'
    ? { texte: '#a9b6c8', axe: '#3a4a63', grille: 'rgba(255,255,255,0.08)', legende: '#e3e9f1', curseur: 'rgba(255,255,255,0.06)', rouge: '#ff7a6b' }
    : { texte: '#5b6b80', axe: '#c3ccd8', grille: 'rgba(6,36,79,0.08)', legende: '#1b2533', curseur: 'rgba(0,0,0,0.04)', rouge: '#c0392b' }
}
