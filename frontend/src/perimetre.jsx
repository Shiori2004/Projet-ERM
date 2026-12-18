import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { traduireDonnees, usePreferences, useT } from './preferences.jsx'

// Périmètres d'analyse : une compagnie et une branche. L'API Flask sert les données de chacun
// (paramètre ?perimetre=). Les métadonnées complètes (textes, avertissement) viennent de /api/perimetres.
export const COMPAGNIES = [
  { id: 'sanlamallianz', nom: 'SanlamAllianz', perimetres: [{ id: 'sanlamallianz', branche: 'Vie', annee: '2025' }] },
  { id: 'belife', nom: 'Belife', perimetres: [{ id: 'belife-vie', branche: 'Vie', annee: '2018' }, { id: 'belife-iard', branche: 'IARD', annee: '2025' }] },
]
const VALIDES = COMPAGNIES.flatMap((c) => c.perimetres.map((p) => p.id))
const CLE = 'erm-perimetre'
const BASE = import.meta.env.VITE_API_URL || ''

const Contexte = createContext({ perimetre: 'sanlamallianz', meta: null, choisir: () => {} })

function initial() {
  try {
    const v = window.localStorage.getItem(CLE)
    return VALIDES.includes(v) ? v : 'sanlamallianz'
  } catch { return 'sanlamallianz' }
}

export function PerimetreProvider({ children }) {
  const [perimetre, setPerimetre] = useState(initial)
  const [metas, setMetas] = useState({})
  useEffect(() => {
    fetch(`${BASE}/api/perimetres`)
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => d && setMetas(Object.fromEntries(d.perimetres.map((p) => [p.id, p]))))
      .catch(() => {})
  }, [])
  const choisir = (id) => {
    if (!VALIDES.includes(id)) return
    setPerimetre(id)
    try { window.localStorage.setItem(CLE, id) } catch { /* stockage indisponible */ }
  }
  const compagnie = COMPAGNIES.find((c) => c.perimetres.some((p) => p.id === perimetre))
  const { langue } = usePreferences()
  const meta = useMemo(() => traduireDonnees(langue, metas[perimetre] || null), [langue, metas, perimetre])
  return (
    <Contexte.Provider value={{ perimetre, compagnie: compagnie.id, meta, choisir }}>
      {children}
    </Contexte.Provider>
  )
}

export const usePerimetre = () => useContext(Contexte)

/** Sélecteur de compagnie (SanlamAllianz / Belife) puis, pour Belife, de branche (Vie / IARD). */
export function SelecteurPerimetre() {
  const { perimetre, compagnie, choisir } = usePerimetre()
  const t = useT()
  const courante = COMPAGNIES.find((c) => c.id === compagnie)
  return (
    <div className="selecteur" role="group" aria-label={t('Compagnie analysée')}>
      <div className="selecteur-groupe">
        {COMPAGNIES.map((c) => (
          <button key={c.id} type="button" className={`selecteur-btn selecteur-btn--${c.id}`} aria-pressed={c.id === compagnie}
            onClick={() => c.id !== compagnie && choisir(c.perimetres[0].id)}>
            {c.nom}
          </button>
        ))}
      </div>
      {courante.perimetres.length > 1 && (
        <div className="selecteur-groupe selecteur-groupe--branche" role="group" aria-label={t('Branche')}>
          {courante.perimetres.map((p) => (
            <button key={p.id} type="button" className="selecteur-btn" aria-pressed={p.id === perimetre} onClick={() => choisir(p.id)}>
              {t(p.branche)} <small>{p.annee}</small>
            </button>
          ))}
        </div>
      )}
    </div>
  )
}
