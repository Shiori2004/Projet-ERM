import { Link } from 'react-router-dom'
import { ArrowRight } from 'lucide-react'
import { date, millions, useApi, valeurIndicateur } from '../api.js'
import { Carte, Chargement } from './ui.jsx'
import { ActionsAccueil } from './Actions.jsx'
import { useT } from '../preferences.jsx'
import { J } from './Jargon.jsx'

const Fleche = () => <ArrowRight size={16} aria-hidden="true" />

/** Valeur d'un indicateur face à sa limite. */
function Mesure({ i }) {
  const t = useT()
  return (
    <li>
      <span><strong>{i.code}</strong> <J>{i.nom}</J></span>
      <span className="nowrap"><strong className="neg">{valeurIndicateur(i.valeur, i.unite)}</strong> <span className="muted">{t(i.sens === 'plancher' ? 'min. {l}' : 'max. {l}', { l: valeurIndicateur(i.limite, i.unite) })}</span></span>
    </li>
  )
}

function Decision({ d, rang }) {
  const t = useT()
  return (
    <li className="decision">
      <span className="decision-rang" aria-hidden="true">{rang}</span>
      <div>
        <h3>{d.titre}</h3>
        <p><J>{d.recommandation}</J>{d.montant > 0 && <> <strong className="nowrap">{t('Montant : {v} FCFA.', { v: millions(d.montant) })}</strong></>}</p>
        <p className="muted petit"><strong>{t('Sans décision')} :</strong> <J>{d.sinon}</J></p>
      </div>
      <ul className="decision-mesures">{d.indicateurs.map((i) => <Mesure key={i.code} i={i} />)}</ul>
      <div className="decision-qui">
        <strong>{d.instance}</strong>
        <span>{t('avant le {d}', { d: date(d.avant) })}</span>
        <span className="muted petit">{t('Risques')} : {d.risques.join(', ')}</span>
        <Link to={d.page} className="link-arrow" aria-label={t('Voir le détail : {d}', { d: d.titre })}>{t('Voir le détail')} <Fleche /></Link>
      </div>
    </li>
  )
}

/** Accueil : les décisions à prendre, puis les trois raisons de les prendre. */
export default function Comite() {
  const etat = useApi('comite')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(c) => (
        <>
          <section>
            <h2 className="section-title reveal">{t('Décisions à prendre')}</h2>
            <p className="section-intro reveal">{t("La plus urgente d'abord. Hypothèse : aucune n'a encore été prise. Les recommandations et les dates sont des propositions.")}{c.vote_suppose && ` ${t('Le montant à apporter suppose que tout le résultat 2025 est mis en réserve.')}`}</p>
            <ol className="decisions carte reveal">{c.decisions.map((d, k) => <Decision key={d.titre} d={d} rang={k + 1} />)}</ol>
          </section>
          <div className="grille-3 comite-raisons">
            <Carte titre={t('Limites franchies')}>
              <p className="bilan"><strong>{c.limites.length}</strong> {t('indicateurs au rouge')}</p>
              <ul className="decision-mesures">{c.limites.slice(0, 6).map((i) => <Mesure key={i.code} i={i} />)}</ul>
              {c.limites.length > 6 && <p className="muted petit">{t('et {n} autres', { n: c.limites.length - 6 })}</p>}
              <Link to="/indicateurs" className="link-arrow">{t('Voir tous les KPI et KRI')} <Fleche /></Link>
            </Carte>
            <ActionsAccueil />
            <Carte titre={t('Contrôles défaillants')}>
              <p className="bilan"><strong>{c.defaillants.length}</strong> {t('prouvé(s) par les rapports, et {n} à renforcer', { n: c.a_renforcer })}</p>
              <ul className="liste-alertes">
                {c.defaillants.slice(0, 4).map((x) => <li key={x.risque + x.controle}><strong>{x.risque}</strong> <J>{x.controle}</J> <span className="muted">(<J>{x.constat}</J>)</span></li>)}
              </ul>
              {c.defaillants.length > 4 && <p className="muted petit">{t('et {n} autres', { n: c.defaillants.length - 4 })}</p>}
              <Link to="/risques-nets" className="link-arrow">{t('Voir le plan de test')} <Fleche /></Link>
            </Carte>
          </div>
        </>
      )}
    </Chargement>
  )
}
