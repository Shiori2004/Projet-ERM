// Analyses complémentaires : grille COSO, opportunités, réponses 4T, culture du risque, plans de continuité.
import { millions, useApi, virgule } from '../api.js'
import { Carte, Chargement, Zone } from './ui.jsx'
import { useT } from '../preferences.jsx'
import { J } from './Jargon.jsx'

export const COSO = { strategique: 'Stratégique', operationnel: 'Opérationnel', reporting: 'Reporting', conformite: 'Conformité' }
export const NIVEAUX = { entite: 'Entité', division: 'Division', unite: 'Unité commerciale', filiale: 'Filiale / Groupe' }

/** Cube COSO : catégories d'objectifs × niveaux de l'organisation (contrôle d'exhaustivité). */
export function GrilleCoso({ onChoisir }) {
  const etat = useApi('coso')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(g) => (
        <>
          <Carte titre={t("Contrôle d'exhaustivité par le cube COSO")}>
            <p className="section-intro">
              {t("Chacun des {n} risques est rattaché à l'une des quatre catégories d'objectifs du référentiel COSO et au niveau de l'organisation où il naît. La grille vérifie que l'identification couvre tous les objectifs et tous les niveaux ; {v} case(s) sur {c} ne contiennent aucun risque.", { n: g.nombre_initial + g.nombre_ajoutes, v: g.cases_vides_apres, c: g.cellules.length })}
            </p>
            <div className="table-defile">
              <table className="tableau grille-coso">
                <thead>
                  <tr><th>{t("Catégorie d'objectifs")}</th>{g.niveaux.map((n) => <th key={n.code} title={n.detail}>{n.libelle}<br /><small className="muted">{n.detail}</small></th>)}</tr>
                </thead>
                <tbody>
                  {g.categories.map((c) => (
                    <tr key={c.code}>
                      <th scope="row">{c.libelle}<br /><small className="muted">{c.definition}</small></th>
                      {g.niveaux.map((n) => {
                        const cel = g.cellules.find((x) => x.categorie === c.code && x.niveau === n.code)
                        const codes = [...cel.initiaux, ...cel.ajoutes].sort()
                        const vide = !codes.length
                        return (
                          <td key={n.code} className={vide ? 'case-vide' : ''}>
                            {codes.map((code) => <button key={code} type="button" className="code-risque" onClick={() => onChoisir?.(code)}>{code}</button>)}
                            {vide && <span className="muted petit">{t('Aucun risque')}</span>}
                          </td>
                        )
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="legende-simple petit">
              {t('Cliquer sur un code ouvre la fiche du risque')} · <span className="case-exemple case-vide" /> {t('case sans risque')} ·
              {' '}{g.par_categorie.map((c) => `${c.libelle} : ${c.initiaux + c.ajoutes}`).join(' · ')}
            </p>
            <p className="muted petit">{t('Composantes du COSO appliquées à chaque catégorie :')} {g.composantes.join(', ')}.</p>
          </Carte>
          <Carte titre={t('Opportunités (risques positifs)')}>
            <p className="section-intro">{t("Le risque n'est pas seulement une menace : ces risques positifs ne sont pas notés sur la carte des menaces mais suivis par un indicateur.")}</p>
            <div className="grille-3">
              {g.opportunites.map((o) => (
                <div key={o.code} className="bloc bloc--opportunite">
                  <span className="etape">{o.code}</span>
                  <h3>{o.libelle}</h3>
                  <p>{o.levier}</p>
                  <p className="muted petit">{t('Suivi :')} {o.indicateur}</p>
                </div>
              ))}
            </div>
          </Carte>
        </>
      )}
    </Chargement>
  )
}

/** Les 4T : réponse de chaque risque et test économique. */
export function Reponses4T() {
  const etat = useApi('reponses')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(d) => {
        const lib = Object.fromEntries(d.types.map((t) => [t.code, t.libelle]))
        return (
          <>
            <Carte titre={t('Les 4T : réduire, éviter, transférer, accepter')}>
              <p className="section-intro">
                {t("Chaque risque du registre reçoit une réponse. Toute réponse doit être économique : le plan d'action doit coûter moins que la perte qu'il évite. La perte évitée sert donc de budget annuel maximal.")}
              </p>
              <div className="tuiles cascade">
                {d.types.map((x) => (
                  <div key={x.code} className="tuile reveal">
                    <div className="tuile-libelle">{x.libelle}</div>
                    <div className="tuile-valeur">{d.repartition[x.code]}</div>
                    <div className="tuile-note">{x.definition}</div>
                  </div>
                ))}
              </div>
              <p className="muted petit">{t('Réponse principale ; {n} risques ont en plus un transfert (réassurance, assurance).', { n: d.transferts })}</p>
            </Carte>
            <Carte titre={t('Réponse et test économique par risque')}>
              <div className="table-defile">
                <table className="tableau">
                  <thead><tr><th>{t('Risque')}</th><th>{t('Brut')}</th><th>{t('Net')}</th><th>{t('Réponse')}</th><th>{t('Justification')}</th><th className="num">{t('Perte attendue brute')}</th><th className="num">{t('Perte évitée (budget max.)')}</th></tr></thead>
                  <tbody>
                    {d.risques.map((r) => (
                      <tr key={r.code}>
                        <td><strong>{r.code}</strong> {r.libelle}</td>
                        <td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td>
                        <td><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td>
                        <td className="nowrap">{r.reponses.map((x) => lib[x]).join(' + ')}</td>
                        <td className="petit"><J>{r.justification}</J>{r.transfert && <><br /><span className="muted">{t('Transfert :')} {r.transfert}</span></>}{r.evitement && <><br /><span className="muted">{t('Évitement :')} {r.evitement}</span></>}</td>
                        <td className="num nowrap">{millions(r.perte_brute)}</td>
                        <td className="num nowrap"><strong>{millions(r.perte_evitee)}</strong></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <p className="muted petit">
                {t("Perte annuelle attendue = fréquence × coût moyen du niveau d'échelle (hypothèses de l'équipe : probabilité 1 à 5 =")}
                {' '}{Object.values(d.hypotheses.frequence).map((v) => virgule(v)).join(' ; ')} {t('événement(s) par an ; impact 1 à 5 =')}
                {' '}{Object.values(d.hypotheses.cout).map((v) => millions(v)).join(' ; ')}). {t('Perte évitée = perte brute − perte nette.')}
              </p>
            </Carte>
          </>
        )
      }}
    </Chargement>
  )
}

const NOTE_CLASSE = { 1: 'z-crit', 2: 'z-warn', 3: 'z-ok', 4: 'z-ok' }

/** Culture du risque et plans de continuité d'activité. */
export function CultureEtContinuite() {
  const etat = useApi('culture')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(c) => (
        <>
          <Carte titre={t('Culture du risque : diagnostic des six piliers')}>
            <p className="section-intro">{t('Une culture du risque défaillante rend les modèles et les contrôles inopérants. Diagnostic établi à partir des constats du registre.')}</p>
            <table className="tableau">
              <thead><tr><th>{t('Pilier')}</th><th>{t('Niveau')}</th><th>{t('Constat')}</th><th>{t('Action')}</th></tr></thead>
              <tbody>
                {c.diagnostic.map((d) => (
                  <tr key={d.pilier}>
                    <td><strong>{d.pilier}</strong></td>
                    <td className="nowrap"><span className={`pastille ${NOTE_CLASSE[d.note]}`}>{d.note}/4 · {c.notes[d.note]}</span></td>
                    <td><J>{d.constat}</J></td><td><J>{d.action}</J></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </Carte>
          <div className="grille-2">
            <Carte titre={t('Enquête auprès des salariés (5 questions clés)')}>
              <ol className="liste">{c.enquete.map((q) => <li key={q.n}>{q.question} <span className="muted petit">({q.pilier})</span></li>)}</ol>
              <p className="muted petit">{c.echelle_enquete}</p>
              <h3>{t("Questions de l'actuaire (ISAP 6)")}</h3>
              <ul className="liste">{c.isap6.map((q) => <li key={q}>{q}</li>)}</ul>
            </Carte>
            <Carte titre={t('Indicateurs de culture du risque')}>
              <table className="tableau compact">
                <thead><tr><th>{t('Indicateur')}</th><th>{t('Cible')}</th><th>{t('Pilier')}</th></tr></thead>
                <tbody>{c.indicateurs.map((i) => <tr key={i.nom}><td><J>{i.nom}</J></td><td><J>{i.cible}</J></td><td>{i.pilier}</td></tr>)}</tbody>
              </table>
            </Carte>
          </div>
          <Carte titre={t("Plans de continuité d'activité (PCA) des risques critiques")}>
            <p className="section-intro">{t('La cartographie est le préalable aux PCA : les risques de la zone critique reçoivent un plan de secours testé.')}</p>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>{t('Scénario')}</th><th>{t('Risques')}</th><th>{t('Activités critiques')}</th><th>{t("Délai maximal d'interruption")}</th><th>{t('Solution de secours')}</th><th>{t('Responsable')}</th><th>{t('Test')}</th></tr></thead>
                <tbody>{c.pca.map((p) => (
                  <tr key={p.scenario}><td><strong>{p.scenario}</strong></td><td>{p.risques.join(', ')}</td><td>{p.activites}</td><td>{p.dmia}</td><td className="petit">{p.secours}</td><td>{p.responsable}</td><td>{p.test}</td></tr>
                ))}</tbody>
              </table>
            </div>
          </Carte>
        </>
      )}
    </Chargement>
  )
}
