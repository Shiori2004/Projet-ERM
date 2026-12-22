import { useState } from 'react'
import { millions, nombre, pct } from '../api.js'
import { useT } from '../preferences.jsx'
import { ZoneStress } from './StressTests.jsx'
import { J } from './Jargon.jsx'

/** Perte de chaque choc, en millions. Même formule que `perte` dans backend/erm/cours/simulateur.py. */
function pertes(chocs, valeurs, s) {
  const v = (code) => valeurs[code] || 0
  const banque = chocs.find((c) => c.code === 'banque')
  return Object.fromEntries(chocs.map((c) => {
    if (c.code !== 'rachats') return [c.code, c.coef * v(c.code)]
    const rachete = (c.pm * v('rachats')) / 100
    return [c.code, s.frais_rachat * rachete + s.decote * Math.max(0, rachete - (c.depots - banque.coef * v('banque')))]
  }))
}
const somme = (o) => Object.values(o).reduce((a, b) => a + b, 0)
const arrondi = (x) => Math.ceil(Math.max(0, x) / 100) * 100
const zoneDe = (v, m) => (v >= m.appetence ? 'appetence' : v >= m.limite ? 'surveillance' : 'stress')

/** Réglage libre des chocs : perte, marge CIMA, ratio SCR et capital à apporter, recalculés à chaque mouvement. */
export default function Simulateur({ capital: c }) {
  const t = useT()
  const s = c.simulateur
  const [valeurs, setValeurs] = useState(s.scenarios[s.scenarios.length - 1].valeurs)
  const [plan, setPlan] = useState(false)
  const chocs = plan ? s.chocs_plan : s.chocs
  const apresPlan = c.plan.etapes[c.plan.etapes.length - 1].apres
  const fonds = plan ? apresPlan.fonds_propres : c.marge_cima.disponible
  const scr = plan ? apresPlan.scr : c.scr
  const minimale = c.marge_cima.minimale
  const [mMarge, mScr] = ['marge', 'scr'].map((code) => c.plan.mesures.find((m) => m.code === code))

  const parChoc = pertes(chocs, valeurs, s)
  const perte = somme(parChoc)
  const marge = (fonds - perte) / minimale
  const ratio = (fonds - perte) / scr
  // Même règle que le plan de rétablissement : marge CIMA à la limite après le choc, ratio SCR à la limite avant le choc.
  const besoin = (p) => arrondi(Math.max(mMarge.limite * minimale - (fonds - p), mScr.limite * scr - fonds))
  const apport = besoin(perte)
  const dejaManquant = besoin(0)

  const unite = (x, u) => (u === '%' ? pct(x / 100, 0) : u === 'points' ? t('{n} points', { n: x }) : nombre(x, 0))
  /** Premier cran où ce choc, seul, fait passer la marge sous la limite. */
  const rupture = (choc) => {
    for (let x = 0; x <= choc.max; x += choc.pas) {
      if ((fonds - somme(pertes(chocs, { [choc.code]: x }, s))) / minimale < mMarge.limite) return x
    }
    return null
  }
  const identique = (sc) => chocs.every((x) => (sc.valeurs[x.code] || 0) === (valeurs[x.code] || 0))
  const max = Math.max(mMarge.appetence, fonds / minimale) * 1.08
  const x = (v) => `${Math.min(100, Math.max(0, (v / max) * 100))}%`

  return (
    <div className="simulateur">
      <div className="filtres">
        <span className="selecteur-groupe" role="group" aria-label={t('Partir d’un scénario')}>
          {[{ libelle: t('Aucun choc'), valeurs: {} }, ...s.scenarios].map((sc) => (
            <button key={sc.libelle} type="button" className="selecteur-btn" aria-pressed={identique(sc)} onClick={() => setValeurs(sc.valeurs)}>{sc.libelle}</button>
          ))}
        </span>
        <label className="stress-case"><input type="checkbox" checked={plan} onChange={(e) => setPlan(e.target.checked)} /> {t('Avec le plan de rétablissement')}</label>
      </div>
      <div className="simulateur-corps">
        <ul className="simulateur-chocs">
          {chocs.map((choc) => {
            const v = valeurs[choc.code] || 0
            const r = rupture(choc)
            return (
              <li key={choc.code}>
                <label htmlFor={`choc-${choc.code}`}><strong>{choc.libelle}</strong> <span className="muted petit">{choc.risques.join(', ')}</span></label>
                <output htmlFor={`choc-${choc.code}`}>{unite(v, choc.unite)}</output>
                <input id={`choc-${choc.code}`} type="range" min="0" max={choc.max} step={choc.pas} value={v} aria-valuetext={unite(v, choc.unite)}
                  onChange={(e) => setValeurs({ ...valeurs, [choc.code]: Number(e.target.value) })} />
                <span className="muted petit">{r === null ? t('Seul, ce choc laisse la marge au-dessus de {l}.', { l: pct(mMarge.limite, 0) }) : r === 0 ? t('La marge est déjà sous la limite sans ce choc.') : t('Seul, ce choc fait passer la marge sous {l} à partir de {v}.', { l: pct(mMarge.limite, 0), v: unite(r, choc.unite) })}</span>
                <span className="petit nowrap simulateur-perte">{parChoc[choc.code] > 0 ? `−${millions(parChoc[choc.code])}` : '–'}</span>
              </li>
            )
          })}
        </ul>
        <div className="simulateur-bilan">
          <dl aria-live="polite">
            <div><dt>{t('Perte totale')}</dt><dd>{millions(perte)}</dd></div>
            <div><dt><J>{t('Marge CIMA après le choc')}</J></dt><dd>{pct(marge, 0)} <ZoneStress zone={zoneDe(marge, mMarge)} /></dd></div>
            <div><dt><J>{t('Ratio SCR après le choc')}</J></dt><dd>{pct(ratio, 0)} <ZoneStress zone={zoneDe(ratio, mScr)} /></dd></div>
            <div className="simulateur-apport"><dt>{t('Capital à apporter')}</dt><dd>{millions(apport)}</dd>
              {dejaManquant > 0 && <p className="muted petit">{t('dont {v} qui manquent déjà sans aucun choc', { v: millions(dejaManquant) })}</p>}
            </div>
          </dl>
          <div className="stress-piste" aria-hidden="true">
            <span className="stress-bande stress-bande--crit" style={{ left: 0, width: x(mMarge.limite) }} />
            <span className="stress-bande stress-bande--warn" style={{ left: x(mMarge.limite), width: `calc(${x(mMarge.appetence)} - ${x(mMarge.limite)})` }} />
            <span className="stress-bande stress-bande--ok" style={{ left: x(mMarge.appetence), right: 0 }} />
            <span className="stress-lien" style={{ left: x(marge), width: `calc(${x(fonds / minimale)} - ${x(marge)})` }} />
            <span className="stress-actuel" style={{ left: x(fonds / minimale) }} />
            <span className="stress-point" style={{ left: x(marge) }} />
          </div>
          <p className="muted petit">{t('Marge CIMA. Trait : avant le choc, {a}. Point : après le choc. Limite : {l}.', { a: pct(fonds / minimale, 0), l: pct(mMarge.limite, 0) })}</p>
        </div>
      </div>
      <p className="muted petit">{t('Capital à apporter : même règle que le plan de rétablissement, soit une marge CIMA d’au moins {l} après le choc et un ratio SCR d’au moins {s} avant le choc, arrondi à la centaine de millions supérieure. Les pertes s’additionnent. Les dépôts perdus dans une faillite ne servent plus à payer les rachats.', { l: pct(mMarge.limite, 0), s: pct(mScr.limite, 0) })}</p>
    </div>
  )
}
