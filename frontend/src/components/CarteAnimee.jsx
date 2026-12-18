import { useEffect, useRef, useState } from 'react'
import { Pause, Play } from 'lucide-react'
import { ZONES, zoneDe } from '../api.js'
import { useT } from '../preferences.jsx'

const PROBAS = ['Rare', 'Peu probable', 'Possible', 'Probable', 'Quasi certain']
const IMPACTS = ['Mineur', 'Modéré', 'Significatif', 'Majeur', 'Critique']

/** Position (en % de la grille) de chaque risque, pour l'état brut ou net. */
function positions(risques, mode) {
  const cases = new Map()
  const tries = [...risques].sort((a, b) => a.code.localeCompare(b.code))
  for (const r of tries) {
    const p = mode === 'brut' ? r.proba_brute : r.proba_nette
    const i = mode === 'brut' ? r.impact_brut : r.impact_net
    const cle = `${p}-${i}`
    if (!cases.has(cle)) cases.set(cle, [])
    cases.get(cle).push(r.code)
  }
  const pos = {}
  for (const [cle, codes] of cases) {
    const [p, i] = cle.split('-').map(Number)
    // Jusqu'à 3 codes par ligne, 4 puis 5 quand la case est très chargée.
    const cols = codes.length <= 9 ? 3 : codes.length <= 20 ? 4 : 5
    const lignes = Math.ceil(codes.length / cols)
    const largeur = 0.92 / cols
    const pas = Math.min(0.2, 0.74 / Math.max(1, lignes))
    codes.forEach((code, k) => {
      const col = k % cols
      const lig = Math.floor(k / cols)
      pos[code] = {
        x: ((i - 1) + 0.04 + col * largeur) * 20,
        y: ((5 - p) + 0.22 + lig * pas) * 20,
        l: (largeur - 0.03) * 20,
      }
    })
  }
  return pos
}

/**
 * Carte des risques animée : chaque code glisse de sa case brute à sa case nette (effet des contrôles).
 * Bouton « Animer » pour rejouer, boutons Brut / Net pour figer un état.
 */
export default function CarteAnimee({ risques, onChoisir }) {
  const t = useT()
  const [mode, setMode] = useState('brut')
  const [lecture, setLecture] = useState(false)
  const [survol, setSurvol] = useState(null)
  const ref = useRef(null)
  const minuterie = useRef(0)
  const pos = positions(risques, mode)
  const libelles = Object.fromEntries(risques.map((r) => [r.code, r.libelle]))
  const compte = (m) => risques.reduce((acc, r) => {
    const z = zoneDe(m === 'brut' ? r.criticite_brute : r.criticite_nette)
    acc[z] = (acc[z] || 0) + 1
    return acc
  }, {})
  const comptes = compte(mode)

  // Lecture automatique : brut puis net, en boucle tant que la lecture est active.
  useEffect(() => {
    if (!lecture) return undefined
    minuterie.current = window.setTimeout(() => setMode((m) => (m === 'brut' ? 'net' : 'brut')), mode === 'brut' ? 1400 : 2600)
    return () => window.clearTimeout(minuterie.current)
  }, [lecture, mode])

  // Première apparition à l'écran : on joue une fois le passage brut → net.
  useEffect(() => {
    const el = ref.current
    if (!el || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return undefined
    const obs = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) { obs.disconnect(); window.setTimeout(() => setMode('net'), 700) }
    }, { threshold: 0.4 })
    obs.observe(el)
    return () => obs.disconnect()
  }, [])

  return (
    <div className="carte-animee" ref={ref}>
      <div className="carte-animee-barre">
        <div className="selecteur-groupe" role="group" aria-label={t('Évaluation')}>
          {[['brut', 'Brut'], ['net', 'Net']].map(([m, l]) => (
            <button key={m} type="button" className="selecteur-btn" aria-pressed={mode === m} onClick={() => { setLecture(false); setMode(m) }}>{t(l)}</button>
          ))}
        </div>
        <button type="button" className="bouton-theme" onClick={() => setLecture((v) => !v)} aria-pressed={lecture}>
          {lecture ? <Pause size={15} aria-hidden="true" /> : <Play size={15} aria-hidden="true" />}
          {lecture ? t('Pause') : t('Animer brut → net')}
        </button>
        <div className="carte-animee-comptes" aria-live="polite">
          {Object.entries(ZONES).map(([k, z]) => (
            <span key={k} className={`pastille ${z.classe}`}><span aria-hidden="true">{z.icone}</span> {t(z.libelle)} <strong key={`${k}-${mode}`} className="compte-anime">{comptes[k] || 0}</strong></span>
          ))}
        </div>
      </div>

      <div className="carte-animee-corps">
        <div className="carte-animee-axe-y" aria-hidden="true">
          {[5, 4, 3, 2, 1].map((p) => <span key={p}>{p} · {t(PROBAS[p - 1])}</span>)}
        </div>
        <div className="carte-animee-grille" role="img" aria-label={t('Carte des risques animée : passage de la criticité brute à la criticité nette')}>
          {[5, 4, 3, 2, 1].flatMap((p) => [1, 2, 3, 4, 5].map((i) => (
            <div key={`${p}-${i}`} className={`carte-animee-case ${ZONES[zoneDe(p * i)].classe}`}><span>{p * i}</span></div>
          )))}
          {risques.map((r, k) => {
            const q = pos[r.code]
            return (
              <button key={r.code} type="button" className={`puce puce-animee${survol === r.code ? ' actif' : ''}`}
                style={{ left: `${q.x}%`, top: `${q.y}%`, width: `${q.l}%`, transitionDelay: `${(k % 16) * 25}ms` }}
                onMouseEnter={() => setSurvol(r.code)} onMouseLeave={() => setSurvol(null)}
                onFocus={() => setSurvol(r.code)} onBlur={() => setSurvol(null)}
                onClick={() => onChoisir?.(r.code)} title={`${r.code} – ${r.libelle}`}>
                {r.code}
              </button>
            )
          })}
        </div>
        <div />
        <div className="carte-animee-axe-x" aria-hidden="true">
          {IMPACTS.map((l, k) => <span key={l}>{k + 1} · {t(l)}</span>)}
        </div>
      </div>
      <p className="muted info-survol">{survol ? `${survol} – ${libelles[survol]}` : t('Chaque code glisse de sa case brute à sa case nette : l’écart mesure l’effet des contrôles. Cliquez un code pour ouvrir sa fiche.')}</p>
    </div>
  )
}
