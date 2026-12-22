import { useEffect, useMemo, useState } from 'react'
import { usePerimetre } from './perimetre.jsx'
import { locale, traduireDonnees, usePreferences } from './preferences.jsx'

const BASE = import.meta.env.VITE_API_URL || ''
// Version statique (GitHub Pages) : les réponses de l'API sont des fichiers JSON exportés au build
// par backend/export_statique.py et copiés dans donnees/.
const STATIQUE = import.meta.env.VITE_STATIQUE === '1'

/** Adresse d'un point d'API ; `perimetre` vaut null pour les points communs (perimetres, comparaison-vie). */
export function urlApi(chemin, perimetre = null) {
  if (STATIQUE) {
    if (chemin.includes('?')) throw new Error(`Filtre non disponible en version statique : ${chemin}`)
    return `${import.meta.env.BASE_URL}donnees/${perimetre ? `${perimetre}/` : ''}${chemin}.json`
  }
  if (!perimetre) return `${BASE}/api/${chemin}`
  return `${BASE}/api/${chemin}${chemin.includes('?') ? '&' : '?'}perimetre=${perimetre}`
}

/** Appelle l'API pour le périmètre courant (?perimetre=), sauf si `global` est vrai. */
export function useApi(chemin, { global = false } = {}) {
  const { perimetre } = usePerimetre()
  const [etat, setEtat] = useState({ donnees: null, erreur: null, chargement: true })
  const url = urlApi(chemin, global ? null : perimetre)
  useEffect(() => {
    let actif = true
    setEtat({ donnees: null, erreur: null, chargement: true })
    fetch(url)
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((d) => actif && setEtat({ donnees: d, erreur: null, chargement: false }))
      .catch((e) => actif && setEtat({ donnees: null, erreur: e.message, chargement: false }))
    return () => { actif = false }
  }, [url])
  // Les contenus sont rédigés en français ; en anglais, chaque texte passe par le dictionnaire.
  const { langue } = usePreferences()
  const donnees = useMemo(() => traduireDonnees(langue, etat.donnees), [langue, etat.donnees])
  return { ...etat, donnees }
}

// Mise en forme selon la langue choisie (fr-FR ou en-GB).
const nf = (max, min = 0) => new Intl.NumberFormat(locale(), { maximumFractionDigits: max, minimumFractionDigits: min })
const en = () => locale().startsWith('en')

// Montants en millions de FCFA.
export const mds = (m) => `${nf(1).format(m / 1000)} ${en() ? 'bn' : 'Mds'}`
export const millions = (m) => `${nf(0).format(m)} M`
export const pct = (v, d = 1) => `${nf(d, d).format(v * 100)}${en() ? '%' : ' %'}`
export const nombre = (v, d = 1) => nf(d).format(v)
/** Décimale à la française (virgule) ou à l'anglaise (point). */
export const virgule = (v) => (en() ? String(v) : String(v).replace('.', ','))
export const date = (d) => new Date(d).toLocaleDateString(locale())

/** Valeur ou limite d'un indicateur, avec son unité ; « – » si la donnée reste à mesurer. */
export const valeurIndicateur = (v, u) => (v === null ? '–' : u === '%' ? pct(v) : `${nf(2).format(v)}${u === 'nombre' ? '' : ` ${u}`}`)

/** Met en forme une valeur selon le type de colonne envoyé par l'API. */
export function formater(v, type) {
  if (v === null || v === undefined) return '–'
  switch (type) {
    case 'millions': return millions(v)
    case 'mds': return mds(v)
    case 'pct0': return pct(v, 0)
    case 'pct': return pct(v)
    case 'ecart': return `${v > 0 ? '+' : ''}${pct(v)}`
    default: return v
  }
}


// Libellés en français : à faire passer par t() à l'affichage.
export const ZONES = {
  appetence: { libelle: 'Appétence', icone: '✓', classe: 'z-ok' },
  tolerance: { libelle: 'Tolérance', icone: '!', classe: 'z-warn' },
  hors_tolerance: { libelle: 'Hors tolérance', icone: '✕', classe: 'z-crit' },
}

export const zoneDe = (c) => (c <= 6 ? 'appetence' : c <= 12 ? 'tolerance' : 'hors_tolerance')
