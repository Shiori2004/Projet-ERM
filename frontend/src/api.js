import { useEffect, useState } from 'react'
import { usePerimetre } from './perimetre.jsx'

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
  return etat
}

const nf1 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 1 })
const nf0 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 0 })

// Montants en millions de FCFA.
export const mds = (m) => `${nf1.format(m / 1000)} Mds`
export const millions = (m) => `${nf0.format(m)} M`
export const pct = (v, d = 1) => `${new Intl.NumberFormat('fr-FR', { maximumFractionDigits: d, minimumFractionDigits: d }).format(v * 100)} %`
export const nombre = (v) => nf1.format(v)
export const virgule = (v) => String(v).replace('.', ',')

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


export const ZONES = {
  appetence: { libelle: 'Appétence', icone: '✓', classe: 'z-ok' },
  tolerance: { libelle: 'Tolérance', icone: '!', classe: 'z-warn' },
  hors_tolerance: { libelle: 'Hors tolérance', icone: '✕', classe: 'z-crit' },
}

export const zoneDe = (c) => (c <= 6 ? 'appetence' : c <= 12 ? 'tolerance' : 'hors_tolerance')
