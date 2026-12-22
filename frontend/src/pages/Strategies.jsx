import { useState } from 'react'
import { date, millions, useApi } from '../api.js'
import { Carte, Chargement, EnTete, Tuile, Zone } from '../components/ui.jsx'
import { Reponses4T } from '../components/Cours.jsx'
import { ETATS, EtatAction, estDepassee, etatAction, toutesLesActions } from '../components/Actions.jsx'
import { useT } from '../preferences.jsx'
import { J } from '../components/Jargon.jsx'
import { zoneDe } from '../api.js'

/** Responsables à relancer : nombre d'échéances dépassées et date la plus ancienne. */
function relances(actions) {
  const par = {}
  actions.filter(estDepassee).forEach((a) => {
    const r = (par[a.responsable] ||= { responsable: a.responsable, risques: new Set(), n: 0, plusAncienne: a.echeance })
    r.n += 1
    r.risques.add(a.s.risque)
    if (a.echeance < r.plusAncienne) r.plusAncienne = a.echeance
  })
  return Object.values(par).sort((a, b) => b.n - a.n || a.plusAncienne.localeCompare(b.plusAncienne))
}

function SuiviActions({ strategies }) {
  const t = useT()
  const [etat, setEtat] = useState('')
  const [responsable, setResponsable] = useState('')
  const actions = toutesLesActions(strategies)
  const compte = (...codes) => actions.filter((a) => codes.includes(etatAction(a).code)).length
  const presents = Object.keys(ETATS).filter((c) => compte(c) > 0)
  const responsables = [...new Set(actions.map((a) => a.responsable))].sort()
  const visibles = actions.filter((a) => (!etat || etatAction(a).code === etat) && (!responsable || a.responsable === responsable))
  // Une cellule de risque couvre toutes ses actions visibles.
  const lignes = visibles.map((a, k) => ({
    ...a, premier: k === 0 || visibles[k - 1].s.risque !== a.s.risque, n: visibles.filter((b) => b.s.risque === a.s.risque).length,
  }))
  const aRelancer = relances(actions)
  return (
    <>
      <div className="tuiles cascade">
        <Tuile libelle={t('Actions du plan')} valeur={String(actions.length)} note={t('{n} risques prioritaires couverts', { n: strategies.length })} />
        <Tuile libelle={t('En retard')} valeur={String(compte('retard'))} note={actions.some((a) => a.statut === 'hypothese') ? t('hypothèse, au {d}', { d: date(new Date()) }) : t('au {d}', { d: date(new Date()) })} ton="rouge" />
        <Tuile libelle={t('Dans les 90 jours')} valeur={String(compte('proche'))} ton="or" />
        <Tuile libelle={t('Terminées')} valeur={String(compte('terminee'))} note={t('statut confirmé par une preuve')} ton="vert" />
      </div>
      {actions.some((a) => a.statut === 'hypothese') && (
        <p className="notice"><strong>{t('Hypothèse')}.</strong> {t("Les sources disponibles ne disent pas où en sont les actions. L'analyse suppose qu'aucune n'est encore réalisée : toute action dont l'échéance est passée est donc comptée en retard.")}</p>
      )}
      {aRelancer.length > 0 && (
        <Carte titre={t('Qui relancer')}>
          <div className="table-defile">
            <table className="tableau compact">
              <thead><tr><th>{t('Responsable')}</th><th className="num">{t('Échéances dépassées')}</th><th>{t('La plus ancienne')}</th><th>{t('Risques visés')}</th></tr></thead>
              <tbody>{aRelancer.map((r) => <tr key={r.responsable}><td><strong>{r.responsable}</strong></td><td className="num">{r.n}</td><td className="nowrap">{date(r.plusAncienne)}</td><td>{[...r.risques].join(', ')}</td></tr>)}</tbody>
            </table>
          </div>
        </Carte>
      )}
      <Carte titre={t("Plan d'action des risques prioritaires")}>
        <div className="filtres">
          <select value={etat} onChange={(e) => setEtat(e.target.value)} aria-label={t('État')}>
            <option value="">{t('Tous les états')}</option>
            {presents.map((c) => <option key={c} value={c}>{t(ETATS[c][1])}</option>)}
          </select>
          <select value={responsable} onChange={(e) => setResponsable(e.target.value)} aria-label={t('Responsable')}>
            <option value="">{t('Tous les responsables')}</option>
            {responsables.map((r) => <option key={r} value={r}>{r}</option>)}
          </select>
          <span className="compteur-filtre">{t('{n} action(s)', { n: lignes.length })}</span>
        </div>
        <div className="table-defile">
          <table className="tableau">
            <thead><tr><th>{t('Risque visé')}</th><th>{t('Brut')}</th><th>{t('Net')}</th><th>{t('Visé')}</th><th className="num">{t('Budget annuel max.')}</th><th>{t('Action')}</th><th>{t('Responsable')}</th><th>{t('Échéance')}</th><th>{t('État')}</th></tr></thead>
            <tbody>
              {lignes.map((l) => (
                <tr key={l.s.risque + l.action} className={l.premier ? 'separe' : ''}>
                  {l.premier && (
                    <>
                      <td rowSpan={l.n}><strong>{l.s.risque}</strong> {l.s.libelle}<br /><span className="muted petit">{l.s.traitement}</span></td>
                      <td rowSpan={l.n}><Zone zone={zoneDe(l.s.criticite_brute)} criticite={l.s.criticite_brute} /></td>
                      <td rowSpan={l.n}><Zone zone={zoneDe(l.s.criticite_nette)} criticite={l.s.criticite_nette} /></td>
                      <td rowSpan={l.n}><Zone zone={l.s.cible.zone} criticite={l.s.cible.criticite} /></td>
                      <td rowSpan={l.n} className="num nowrap">{l.s.budget_max > 0 ? millions(l.s.budget_max) : '–'}</td>
                    </>
                  )}
                  <td><J>{l.action}</J>{l.preuve && <><br /><span className="muted petit">{l.preuve}</span></>}</td>
                  <td>{l.responsable}</td>
                  <td className="nowrap">{date(l.echeance)}</td>
                  <td><EtatAction action={l} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="muted petit">{t("Visé : criticité nette ramenée dans la zone inférieure ; un risque accepté ou déjà dans l'appétence garde son niveau. Budget annuel max. : perte attendue que l'action peut encore éviter, toutes actions du risque comprises. Le coût réel reste à chiffrer par chaque responsable.")}</p>
      </Carte>
    </>
  )
}

export default function Strategies() {
  const etat = useApi('strategies')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(ss) => (
        <>
          <EnTete etape="4" titre={t('Définir les stratégies de maîtrise')}>
            {t("Pour chacun des {n} risques prioritaires (criticité brute ≥ 12) : type de traitement, actions, responsable et échéance. Les échéances reprennent les engagements des rapports de la compagnie lorsqu'ils existent.", { n: ss.length })}
          </EnTete>
          <SuiviActions strategies={ss} />
          <Reponses4T />
        </>
      )}
    </Chargement>
  )
}
