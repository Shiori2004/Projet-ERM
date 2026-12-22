import { useState } from 'react'
import { millions, pct } from '../api.js'
import { useT } from '../preferences.jsx'
import { J } from './Jargon.jsx'

const ZONES_STRESS = {
  appetence: ['✓', 'Appétence', 'z-ok'],
  surveillance: ['!', 'Surveillance', 'z-warn'],
  stress: ['✕', 'Stress', 'z-crit'],
}
export function ZoneStress({ zone }) {
  const t = useT()
  const [i, l, c] = ZONES_STRESS[zone]
  return <span className={`pastille ${c}`}><span aria-hidden="true">{i}</span> {t(l)}</span>
}

const zoneDe = (v, [appetence, limite]) => (v >= appetence ? 'appetence' : v >= limite ? 'surveillance' : 'stress')

/**
 * Stress tests sur une échelle commune : trait vertical = situation actuelle, point plein = après le choc,
 * anneau = après le même choc une fois le plan de rétablissement appliqué. Les bandes de fond sont les zones.
 * `compact` (accueil) : marge CIMA seule, sans réglages ni effet du plan.
 */
export default function StressTests({ capital: c, compact = false }) {
  const t = useT()
  const [mesure, setMesure] = useState('marge')
  const [plan, setPlan] = useState(false)
  const scr = mesure === 'scr'
  const reglage = c.plan.mesures.find((m) => m.code === mesure)
  const seuils = [reglage.appetence, reglage.limite]
  const actuel = scr ? c.ratio : c.marge_cima.taux
  const lignes = c.stress.map((s) => ({
    ...s,
    apres: scr ? s.ratio_scr_apres : s.marge_apres,
    avecPlan: scr ? s.ratio_scr_plan : s.marge_plan,
  })).sort((a, b) => a.apres - b.apres)
  // L'échelle compte toujours les valeurs « avec plan » : elle ne bouge pas quand on coche la case.
  const max = Math.max(actuel, seuils[0], ...lignes.flatMap((l) => [l.apres, l.avecPlan])) * 1.08
  const x = (v) => `${Math.min(100, Math.max(0, (v / max) * 100))}%`
  const sous = lignes.filter((l) => (plan ? l.avecPlan : l.apres) < seuils[1]).length
  const nom = scr ? t('Ratio SCR') : t('Marge CIMA')

  return (
    <div className="stress">
      {!compact && (
        <div className="filtres">
          <span className="selecteur-groupe" role="group" aria-label={t('Mesure')}>
            {[['marge', 'Marge CIMA'], ['scr', 'Ratio SCR']].map(([k, l]) => (
              <button key={k} type="button" className="selecteur-btn" aria-pressed={mesure === k} onClick={() => setMesure(k)}>{t(l)}</button>
            ))}
          </span>
          <label className="stress-case"><input type="checkbox" checked={plan} onChange={(e) => setPlan(e.target.checked)} /> {t('Avec le plan de rétablissement')}</label>
        </div>
      )}
      <p className="stress-bilan" aria-live="polite">
        <strong>{t('{n} scénario(s) sur {m} sous la limite de {l}.', { n: sous, m: lignes.length, l: pct(seuils[1], 0) })}</strong>{' '}
        {t('{mesure} actuelle : {v}.', { mesure: nom, v: pct(actuel, 0) })}
      </p>
      <div className="stress-legende" aria-hidden="true">
        <span><i className="stress-trait" /> {t('Situation actuelle')}</span>
        <span><i className="stress-point" /> {t('Après le choc')}</span>
        {plan && <span><i className="stress-point stress-point--plan" /> {t('Après le choc, avec le plan')}</span>}
      </div>
      <ul className="stress-lignes">
        {lignes.map((l) => {
          const fin = plan ? l.avecPlan : l.apres
          return (
            <li key={l.scenario} className="stress-ligne" tabIndex={0}>
              <div className="stress-nom"><strong>{l.scenario}</strong><span className="muted petit"><J>{l.hypothese}</J></span></div>
              <div className="stress-piste" aria-hidden="true">
                <span className="stress-bande stress-bande--crit" style={{ left: 0, width: x(seuils[1]) }} />
                <span className="stress-bande stress-bande--warn" style={{ left: x(seuils[1]), width: `calc(${x(seuils[0])} - ${x(seuils[1])})` }} />
                <span className="stress-bande stress-bande--ok" style={{ left: x(seuils[0]), right: 0 }} />
                <span className="stress-lien" style={{ left: x(Math.min(l.apres, actuel)), width: `calc(${x(actuel)} - ${x(l.apres)})` }} />
                <span className="stress-actuel" style={{ left: x(actuel) }} />
                <span className="stress-point" style={{ left: x(l.apres) }} />
                {plan && <span className="stress-point stress-point--plan" style={{ left: x(l.avecPlan) }} />}
              </div>
              <div className="stress-valeur"><strong>{pct(fin, 0)}</strong> <ZoneStress zone={zoneDe(fin, seuils)} /></div>
              <div className="stress-bulle" role="tooltip">
                <strong>{l.scenario}</strong>
                <span>{t('Perte')} : {millions(l.perte)}{plan && l.perte_plan !== l.perte && ` → ${millions(l.perte_plan)}`}</span>
                <span>{nom} : {pct(actuel, 0)} → {pct(l.apres, 0)}</span>
                {plan && <span>{t('Avec le plan')} : {pct(l.avecPlan, 0)}</span>}
                <span>{t('Risques')} : {l.risques.join(', ')}</span>
              </div>
            </li>
          )
        })}
      </ul>
      <div className="stress-axe" aria-hidden="true">
        <div>{seuils[1] / max > 0.3 && <span style={{ left: 0 }}>{pct(0, 0)}</span>}<span className="stress-axe-limite" style={{ left: x(seuils[1]) }}>{pct(seuils[1], 0)}</span><span className="stress-axe-appetence" style={{ left: x(seuils[0]) }}>{pct(seuils[0], 0)}</span></div>
      </div>
      <p className="muted petit">{t('Fond rouge : sous la limite. Fond jaune : surveillance. Fond vert : appétence (à partir de {a}).', { a: pct(seuils[0], 0) })}</p>
    </div>
  )
}
