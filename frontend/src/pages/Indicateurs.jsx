import { useState } from 'react'
import { Link } from 'react-router-dom'
import { pct, useApi } from '../api.js'
import { usePerimetre } from '../perimetre.jsx'
import { locale, useT } from '../preferences.jsx'
import { Carte, Chargement, EnTete, Statut } from '../components/ui.jsx'
import { J } from '../components/Jargon.jsx'

const fmt = (v, u) => (u === '%' ? pct(v) : `${new Intl.NumberFormat(locale(), { maximumFractionDigits: 2 }).format(v)}${u === 'nombre' ? '' : ' ' + u}`)

export default function Indicateurs() {
  const etat = useApi('indicateurs')
  const { meta } = usePerimetre()
  const annee = meta?.textes.annee_valeur || ''
  const [type, setType] = useState('')
  const [statut, setStatut] = useState('')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(inds) => {
        const liste = inds.filter((i) => (!type || i.type === type) && (!statut || i.statut === statut))
        return (
          <>
            <EnTete etape="5" titre={t('Fixer les KPI et les KRI')}>
              {t("Indicateurs de performance (KPI) et indicateurs d'alerte (KRI). Chaque indicateur a une formule, une fréquence, un seuil d'alerte et une limite ; la valeur {annee} est calculée par l'API à partir des états CIMA.", { annee })}
            </EnTete>
            <div className="filtres">
              <select value={type} onChange={(e) => setType(e.target.value)} aria-label={t('Type')}>
                <option value="">{t('KPI et KRI')}</option><option value="KPI">{t('KPI (performance)')}</option><option value="KRI">{t('KRI (risque)')}</option>
              </select>
              <select value={statut} onChange={(e) => setStatut(e.target.value)} aria-label={t('Statut')}>
                <option value="">{t('Tous les statuts')}</option><option value="vert">{t('Conforme')}</option><option value="orange">{t('Alerte')}</option><option value="rouge">{t('Limite franchie')}</option>
              </select>
              <span className="compteur-filtre">{t('{n} indicateur(s)', { n: liste.length })}</span>
            </div>
            <Carte titre={t('Tableau des indicateurs')}>
              <table className="tableau">
                <thead><tr><th>{t('Code')}</th><th>{t('Indicateur')}</th><th>{t('Formule')}</th><th>{t('Fréquence')}</th><th className="num">{t("Seuil d'alerte")}</th><th className="num">{t('Limite')}</th><th className="num">{t('Valeur {annee}', { annee })}</th><th>{t('Statut')}</th><th>{t('Risques')}</th></tr></thead>
                <tbody>
                  {liste.map((i) => (
                    <tr key={i.code}>
                      <td><strong>{i.code}</strong></td><td><J>{i.nom}</J></td><td className="muted petit"><J>{i.formule}</J></td><td>{i.frequence}</td>
                      <td className="num nowrap">{i.sens === 'plancher' ? '< ' : '> '}{fmt(i.alerte, i.unite)}</td>
                      <td className="num nowrap">{i.sens === 'plancher' ? '< ' : '> '}{fmt(i.limite, i.unite)}</td>
                      <td className="num nowrap"><strong>{fmt(i.valeur, i.unite)}</strong>{i.annee && String(i.annee) !== annee && <small className="muted"> ({i.annee})</small>}</td>
                      <td className="nowrap"><Statut statut={i.statut} /></td><td>{i.risques.join(', ')}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <p className="muted petit">{t("KRI-SCR et KPI-RORAC : indicateurs d'appétence (solvabilité et rentabilité ajustée au risque), calculés sur la page")} <Link to="/capital">{t('Capital et stress tests')}</Link>.</p>
              <p className="muted petit">{t("Seuil d'alerte : déclenche une analyse par le propriétaire du risque. Limite : remontée immédiate au comité des risques et plan d'action.")}</p>
            </Carte>
          </>
        )
      }}
    </Chargement>
  )
}
