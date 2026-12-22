import { date, pct, useApi, virgule } from '../api.js'
import { useT } from '../preferences.jsx'
import { usePerimetre } from '../perimetre.jsx'
import { Chargement, Statut, Zone } from './ui.jsx'
import { COSO, NIVEAUX } from './Cours.jsx'
import { J } from './Jargon.jsx'
import { EtatAction } from './Actions.jsx'
import { ResultatTest } from './Controles.jsx'

const fmt = (i) => (i.valeur === null ? '–' : i.unite === '%' ? pct(i.valeur) : i.unite === 'nombre' ? `${i.valeur}` : `${virgule(Math.round(i.valeur * 100) / 100)} ${i.unite}`)

export default function FicheRisque({ code, onFermer }) {
  const etat = useApi(`risques/${code}`)
  const { meta } = usePerimetre()
  const t = useT()
  return (
    <div className="voile" onClick={onFermer}>
      <aside className="fiche" onClick={(e) => e.stopPropagation()} role="dialog" aria-label={t('Fiche du risque {code}', { code })}>
        <button className="fermer" onClick={onFermer} aria-label={t('Fermer')}>×</button>
        <Chargement etat={etat}>
          {(r) => (
            <>
              <span className="etape">{r.code} · {r.famille_libelle}</span>
              <h2>{r.libelle}</h2>
              <p><J>{r.description}</J></p>
              <p className="muted petit">{t('COSO : objectif {o} · niveau {n}', { o: t(COSO[r.coso]).toLowerCase(), n: t(NIVEAUX[r.niveau]).toLowerCase() })}</p>
              <h3>{t('Donnée factuelle')}{meta ? ` (${meta.textes.annee_valeur})` : ''}</h3>
              <p className="citation"><J>{r.donnee}</J></p>
              <div className="grille-2">
                <div><h3>{t('Causes')}</h3><ul className="liste">{r.causes.map((x) => <li key={x}><J>{x}</J></li>)}</ul></div>
                <div><h3>{t('Conséquences')}</h3><ul className="liste">{r.consequences.map((x) => <li key={x}>{x}</li>)}</ul></div>
              </div>
              <h3>{t('Évaluation')}</h3>
              <table className="tableau compact">
                <thead><tr><th></th><th className="num">{t('Probabilité')}</th><th className="num">{t('Impact')}</th><th>{t('Criticité')}</th></tr></thead>
                <tbody>
                  <tr><td>{t('Brut')}</td><td className="num">{r.proba_brute}</td><td className="num">{r.impact_brut}</td><td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td></tr>
                  <tr><td>{t('Net')}</td><td className="num">{r.proba_nette}</td><td className="num">{r.impact_net}</td><td><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td></tr>
                </tbody>
              </table>
              <h3>{t('Contrôles existants (efficacité : {e})', { e: r.efficacite_libelle })}</h3>
              <ul className="liste">{r.tests.map((x) => <li key={x.controle}>{x.controle} {x.resultat && <ResultatTest test={x} />}{x.constat && <span className="muted petit"> {x.constat}</span>}</li>)}</ul>
              {r.criticite_prudente > r.criticite_nette && <p className="petit">{t('Net prudent, tant que la note n’est pas confirmée')} : <Zone zone={r.zone_prudente} criticite={r.criticite_prudente} /></p>}
              {r.strategie && (<>
                <h3>{t('Stratégie : {s}', { s: r.strategie.traitement })}</h3>
                <p className="petit">{t('Criticité visée')} : <Zone zone={r.strategie.cible.zone} criticite={r.strategie.cible.criticite} /></p>
                <ul className="liste">{r.strategie.actions.map((a) => <li key={a.action}>{a.action} <span className="muted">({a.responsable}, {date(a.echeance)})</span> <EtatAction action={a} /></li>)}</ul>
              </>)}
              {r.indicateurs.length > 0 && (<>
                <h3>{t('Indicateurs associés')}</h3>
                <ul className="liste">{r.indicateurs.map((i) => <li key={i.code}><strong>{i.code}</strong> <J>{i.nom}</J> : {fmt(i)} <Statut statut={i.statut} /></li>)}</ul>
              </>)}
              <p className="muted">{t('Propriétaire : {p}', { p: r.proprietaire })}</p>
            </>
          )}
        </Chargement>
      </aside>
    </div>
  )
}
