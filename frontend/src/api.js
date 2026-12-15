import { useEffect, useState } from 'react'

const BASE = import.meta.env.VITE_API_URL || ''

export function useApi(chemin) {
  const [etat, setEtat] = useState({ donnees: null, erreur: null, chargement: true })
  useEffect(() => {
    let actif = true
    setEtat({ donnees: null, erreur: null, chargement: true })
    fetch(`${BASE}/api/${chemin}`)
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((d) => actif && setEtat({ donnees: d, erreur: null, chargement: false }))
      .catch((e) => actif && setEtat({ donnees: null, erreur: e.message, chargement: false }))
    return () => { actif = false }
  }, [chemin])
  return etat
}

const nf1 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 1 })
const nf0 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 0 })

// Montants en millions de FCFA.
export const mds = (m) => `${nf1.format(m / 1000)} Mds`
export const millions = (m) => `${nf0.format(m)} M`
export const pct = (v, d = 1) => `${new Intl.NumberFormat('fr-FR', { maximumFractionDigits: d, minimumFractionDigits: d }).format(v * 100)} %`
export const nombre = (v) => nf1.format(v)

export const FAMILLES = {
  TV: 'Technique vie', FI: 'Financier', OP: 'Opérationnel', CO: 'Conformité', ST: 'Stratégique', IM: 'Image',
}

export const ZONES = {
  appetence: { libelle: 'Appétence', icone: '✓', classe: 'z-ok' },
  tolerance: { libelle: 'Tolérance', icone: '!', classe: 'z-warn' },
  hors_tolerance: { libelle: 'Hors tolérance', icone: '✕', classe: 'z-crit' },
}

export const zoneDe = (c) => (c <= 6 ? 'appetence' : c <= 12 ? 'tolerance' : 'hors_tolerance')
