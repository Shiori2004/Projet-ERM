import { useState } from 'react'
import { date, useApi, virgule } from '../api.js'
import { Carte, Chargement, Tuile, Zone } from './ui.jsx'
import { useT } from '../preferences.jsx'
import { J } from './Jargon.jsx'

const RESULTATS = {
  efficace: ['✓', 'Efficace', 'z-ok'],
  a_renforcer: ['!', 'À renforcer', 'z-warn'],
  defaillant: ['✕', 'Défaillant', 'z-crit'],
}
const PREUVES = {
  etayee: ['✓', 'Confirmée', 'z-ok'],
  contredite: ['✕', 'Contredite', 'z-crit'],
  hypothese: ['?', 'Hypothèse', 'z-neutre'],
  sans_controle: ['○', 'Sans contrôle testable', 'z-neutre'],
}

function Pastille({ def: [icone, libelle, classe] }) {
  const t = useT()
  return <span className={`pastille ${classe}`}><span aria-hidden="true">{icone}</span> {t(libelle)}</span>
}

/** Résultat du test d'un contrôle : constaté dans un rapport, ou supposé conforme à la note. */
export function ResultatTest({ test }) {
  const t = useT()
  if (!test.resultat) return <span className="muted">–</span>
  return (
    <>
      <Pastille def={RESULTATS[test.resultat]} />
      {test.hypothese && <small className="muted etat-hypothese">{t('Hypothèse')}</small>}
    </>
  )
}

const changeDeZone = (r) => r.zone_prudente !== r.zone_nette

function PlanDeTest({ donnees: d, onChoisir }) {
  const t = useT()
  const [filtre, setFiltre] = useState('zone')
  const options = [
    ['zone', t('Zone de risque en jeu'), changeDeZone],
    ...Object.keys(PREUVES).map((c) => [c, t('Note : {p}', { p: t(PREUVES[c][1]).toLowerCase() }), (r) => r.preuve === c]),
    ['', t('Tous les risques'), () => true],
  ]
  const visibles = d.risques.filter(options.find(([c]) => c === filtre)[2])
  return (
    <>
      <div className="filtres">
        <select value={filtre} onChange={(e) => setFiltre(e.target.value)} aria-label={t('Risques affichés')}>
          {options.map(([c, l]) => <option key={c} value={c}>{l}</option>)}
        </select>
        <span className="compteur-filtre">{t('{n} risque(s)', { n: visibles.length })}</span>
      </div>
      <div className="table-defile">
        <table className="tableau">
          <thead><tr><th>{t('Risque')}</th><th>{t('Note')}</th><th>{t('Net')}</th><th>{t('Net prudent')}</th><th>{t('Contrôle')}</th><th>{t('Test à faire')}</th><th>{t('Testeur et date')}</th><th>{t('Résultat')}</th></tr></thead>
          <tbody>
            {visibles.flatMap((r) => r.tests.map((x, k) => (
              <tr key={r.code + x.controle} className={k === 0 ? 'separe' : ''}>
                {k === 0 && (
                  <>
                    <td rowSpan={r.tests.length}><button type="button" className="lien-risque" onClick={() => onChoisir(r.code)}><strong>{r.code}</strong> {r.libelle}</button></td>
                    <td rowSpan={r.tests.length}>{r.efficacite_libelle}<br /><Pastille def={PREUVES[r.preuve]} /></td>
                    <td rowSpan={r.tests.length}><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td>
                    <td rowSpan={r.tests.length}><Zone zone={r.zone_prudente} criticite={r.criticite_prudente} /></td>
                  </>
                )}
                <td><J>{x.controle}</J><br /><span className="muted petit">{d.natures[x.nature].libelle}{d.natures[x.nature].frequence && ` · ${t(d.natures[x.nature].frequence)}`}</span></td>
                <td className="petit">{d.natures[x.nature].methode}{d.natures[x.nature].attendu && <><br /><span className="muted">{t('Preuve attendue')} : {d.natures[x.nature].attendu}</span></>}</td>
                <td>{x.testeur ? <>{x.testeur}<br /><span className="muted petit nowrap">{date(x.echeance)}</span></> : '–'}</td>
                <td><ResultatTest test={x} />{x.constat && <><br /><span className="muted petit"><J>{x.constat}</J></span></>}</td>
              </tr>
            )))}
          </tbody>
        </table>
      </div>
    </>
  )
}

/** Étape 6 : ce qui prouve la note d'efficacité, et ce que devient le risque net sans cette preuve. */
export function PreuveControles({ onChoisir }) {
  const etat = useApi('controles')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(d) => {
        const s = d.resume
        const enJeu = d.risques.filter(changeDeZone).length
        return (
          <>
            <Carte titre={t("Preuve de l'efficacité des contrôles")}>
              <p>{t("Un contrôle ne réduit un risque que s'il fonctionne. Chaque contrôle est donc testé par une personne différente du propriétaire du risque, et la note d'efficacité doit s'appuyer sur un résultat.")}</p>
              <div className="tuiles cascade">
                <Tuile libelle={t('Contrôles à tester')} valeur={String(s.controles)} note={t('dont {n} avec un constat dans les rapports', { n: s.constates })} />
                <Tuile libelle={t('Notes confirmées')} valeur={`${s.preuves.etayee} / ${d.risques.length}`} note={t('contredites par un constat : {n}', { n: s.preuves.contredite })} ton="vert" />
                <Tuile libelle={t('Zone de risque en jeu')} valeur={String(enJeu)} note={t('risques plus graves si la note baisse d’un cran')} ton="or" />
                <Tuile libelle={t('Hors tolérance')} valeur={`${s.hors_tolerance_nette} → ${s.hors_tolerance_prudente}`} note={t('du net au net prudent')} ton="rouge" />
              </div>
              <p className="notice"><strong>{t('Hypothèse')}.</strong> {t("Sans constat dans les rapports, le résultat du test est supposé conforme à la note. Le net prudent mesure ce que vaut cette hypothèse : tant qu'une note n'est pas confirmée, elle baisse d'un cran. La criticité moyenne passe alors de {n} à {p}, pour {b} en brut.", { n: virgule(s.moyenne_nette), p: virgule(s.moyenne_prudente), b: virgule(s.moyenne_brute) })}</p>
            </Carte>
            <Carte titre={t('Plan de test des contrôles')}>
              <PlanDeTest donnees={d} onChoisir={onChoisir} />
              <p className="muted petit">{t("Note confirmée : un constat existe et aucun ne la contredit. Un constat « à renforcer » limite la note à Faible, un constat « défaillant » à Inexistant. {n} éléments du registre sont des mesures (budget, projet, ressource) et non des contrôles : ils ne se testent pas. Testeurs et dates sont des propositions.", { n: s.mesures })}</p>
            </Carte>
          </>
        )
      }}
    </Chargement>
  )
}
