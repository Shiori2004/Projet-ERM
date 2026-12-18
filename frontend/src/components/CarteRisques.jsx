import { useState } from 'react'
import { ZONES } from '../api.js'
import { useT } from '../preferences.jsx'

const PROBAS = ['Rare', 'Peu probable', 'Possible', 'Probable', 'Quasi certain']
const IMPACTS = ['Mineur', 'Modéré', 'Significatif', 'Majeur', 'Critique']

/** Carte des risques 5 × 5 : probabilité en ordonnée, impact en abscisse. */
export default function CarteRisques({ cellules, risques, onChoisir }) {
  const [survol, setSurvol] = useState(null)
  const t = useT()
  const libelles = Object.fromEntries((risques || []).map((r) => [r.code, r.libelle]))
  const cell = (p, i) => cellules.find((c) => c.probabilite === p && c.impact === i)
  return (
    <div className="heatmap-wrap">
      <div className="heatmap" role="table" aria-label={t('Carte des risques')}>
        {[5, 4, 3, 2, 1].map((p) => (
          <div className="ligne" role="row" key={p}>
            <div className="lib-y" role="rowheader">{p} · {t(PROBAS[p - 1])}</div>
            {[1, 2, 3, 4, 5].map((i) => {
              const c = cell(p, i)
              return (
                <div key={i} role="cell" className={`case ${ZONES[c.zone].classe}${c.risques.length ? ' case--pleine' : ''}`}
                  style={{ '--rang': (5 - p) + (i - 1) }}
                  title={`P${p} × I${i} = ${c.criticite} (${t(ZONES[c.zone].libelle)})`}>
                  <span className="crit">{c.criticite}</span>
                  <div className="puces">
                    {c.risques.map((code) => (
                      <button key={code} className={`puce ${survol === code ? 'actif' : ''}`}
                        onMouseEnter={() => setSurvol(code)} onMouseLeave={() => setSurvol(null)}
                        onFocus={() => setSurvol(code)} onBlur={() => setSurvol(null)}
                        onClick={() => onChoisir && onChoisir(code)}
                        title={`${code} – ${libelles[code] || ''}`}>{code}</button>
                    ))}
                  </div>
                </div>
              )
            })}
          </div>
        ))}
        <div className="ligne">
          <div className="lib-y"><em>{t('Probabilité ↑ / Impact →')}</em></div>
          {IMPACTS.map((l, k) => <div key={l} className="lib-x">{k + 1} · {t(l)}</div>)}
        </div>
      </div>
      <div className="legende">
        {Object.entries(ZONES).map(([k, z]) => (
          <span key={k}><span className={`carre ${z.classe}`}>{z.icone}</span> {t(z.libelle)}
            {k === 'appetence' ? t(' (1 à 6)') : k === 'tolerance' ? t(' (8 à 12)') : t(' (15 à 25)')}</span>
        ))}
      </div>
      <p className="muted info-survol">{survol ? `${survol} – ${libelles[survol]}` : t('Survolez ou cliquez un code pour voir le risque.')}</p>
    </div>
  )
}
