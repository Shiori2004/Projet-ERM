import { Link } from 'react-router-dom'
import { ArrowRight } from 'lucide-react'
import { date, useApi } from '../api.js'
import { Carte, Chargement } from './ui.jsx'
import { useT } from '../preferences.jsx'
import { J } from './Jargon.jsx'

const JOUR = 86400000
const PROCHE = 90 // jours

/** Jours entre aujourd'hui et l'échéance (AAAA-MM-JJ) ; négatif si elle est dépassée. */
function joursRestants(echeance) {
  const [a, m, j] = echeance.split('-').map(Number)
  const n = new Date()
  return Math.round((Date.UTC(a, m - 1, j) - Date.UTC(n.getFullYear(), n.getMonth(), n.getDate())) / JOUR)
}

/**
 * État affiché : le statut déclaré, croisé avec la date du jour. Sans statut déclaré, l'hypothèse retenue
 * est que l'action n'est pas réalisée : la mention « Hypothèse » accompagne alors le retard.
 */
export function etatAction(a) {
  const jours = joursRestants(a.echeance)
  if (a.statut === 'terminee') return { code: 'terminee', jours }
  if (jours < 0) return { code: 'retard', jours }
  return { code: jours <= PROCHE ? 'proche' : 'a_venir', jours }
}

export const ETATS = {
  retard: ['✕', 'En retard', 'z-crit'],
  proche: ['!', 'Dans les 90 jours', 'z-warn'],
  a_venir: ['○', 'Plus tard', 'z-neutre'],
  terminee: ['✓', 'Terminée', 'z-ok'],
}
export const estDepassee = (a) => etatAction(a).code === 'retard'

export function EtatAction({ action }) {
  const t = useT()
  const { code } = etatAction(action)
  const [i, l, c] = ETATS[code]
  return (
    <>
      <span className={`pastille ${c}`}><span aria-hidden="true">{i}</span> {t(l)}</span>
      {code === 'retard' && action.statut === 'hypothese' && <small className="muted etat-hypothese">{t('Hypothèse')}</small>}
    </>
  )
}

/** Actions de toutes les stratégies, une ligne par action, avec leur risque. */
export const toutesLesActions = (strategies) => strategies.flatMap((s) => s.actions.map((a) => ({ ...a, s })))

/** Accueil : échéances dépassées, les plus anciennes d'abord. */
export function ActionsAccueil() {
  const etat = useApi('strategies')
  const t = useT()
  return (
    <Carte titre={t("Plan d'action : échéances à relancer")} className="section">
      <Chargement etat={etat}>
        {(ss) => {
          const actions = toutesLesActions(ss)
          const depassees = actions.filter(estDepassee).sort((a, b) => a.echeance.localeCompare(b.echeance))
          const proches = actions.filter((a) => etatAction(a).code === 'proche').length
          return (
            <>
              <p><strong>{t('{n} action(s) sur {m} sont en retard.', { n: depassees.length, m: actions.length })}</strong> {t('{n} arrivent à échéance dans les 90 jours.', { n: proches })}{depassees.some((a) => a.statut === 'hypothese') && <> <span className="muted">{t('Hypothèse : une action dont l’échéance est passée n’est pas réalisée.')}</span></>}</p>
              {depassees.length > 0 && (
                <ul className="liste-alertes">
                  {depassees.slice(0, 4).map((a) => <li key={a.s.risque + a.action}><strong>{a.s.risque}</strong> <J>{a.action}</J> <span className="muted">({a.responsable}, {date(a.echeance)})</span></li>)}
                </ul>
              )}
              <Link to="/strategies" className="link-arrow">{t("Voir le suivi du plan d'action")} <ArrowRight size={16} aria-hidden="true" /></Link>
            </>
          )
        }}
      </Chargement>
    </Carte>
  )
}
