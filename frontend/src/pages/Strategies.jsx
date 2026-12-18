import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import { zoneDe } from '../api.js'
import { Reponses4T } from '../components/Cours.jsx'
import { date } from '../api.js'
import { useT } from '../preferences.jsx'
import { J } from '../components/Jargon.jsx'

export default function Strategies() {
  const etat = useApi('strategies')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(ss) => {
        const lignes = ss.flatMap((s) => s.actions.map((a, k) => ({ ...a, s, premier: k === 0, n: s.actions.length })))
        return (
          <>
            <EnTete etape="4" titre={t('Définir les stratégies de maîtrise')}>
              {t("Pour chacun des {n} risques prioritaires (criticité brute ≥ 12) : type de traitement, actions, responsable et échéance. Les échéances reprennent les engagements des rapports de la compagnie lorsqu'ils existent.", { n: ss.length })}
            </EnTete>
            <Carte titre={t("Plan d'action des risques prioritaires")}>
              <table className="tableau">
                <thead><tr><th>{t('Risque visé')}</th><th>{t('Brut')}</th><th>{t('Traitement')}</th><th>{t('Action')}</th><th>{t('Responsable')}</th><th>{t('Échéance')}</th></tr></thead>
                <tbody>
                  {lignes.map((l) => (
                    <tr key={l.action} className={l.premier ? 'separe' : ''}>
                      {l.premier && <td rowSpan={l.n}><strong>{l.s.risque}</strong> {l.s.libelle}</td>}
                      {l.premier && <td rowSpan={l.n}><Zone zone={zoneDe(l.s.criticite_brute)} criticite={l.s.criticite_brute} /></td>}
                      {l.premier && <td rowSpan={l.n}>{l.s.traitement}</td>}
                      <td><J>{l.action}</J></td><td>{l.responsable}</td>
                      <td className="nowrap">{date(l.echeance)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </Carte>
            <Reponses4T />
          </>
        )
      }}
    </Chargement>
  )
}
