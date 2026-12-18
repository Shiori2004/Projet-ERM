// Analyses complémentaires : grille COSO, opportunités, réponses 4T, culture du risque, plans de continuité.
import { millions, useApi } from '../api.js'
import { Carte, Chargement, Zone } from './ui.jsx'

export const COSO = { strategique: 'Stratégique', operationnel: 'Opérationnel', reporting: 'Reporting', conformite: 'Conformité' }
export const NIVEAUX = { entite: 'Entité', division: 'Division', unite: 'Unité commerciale', filiale: 'Filiale / Groupe' }

/** Cube COSO : catégories d'objectifs × niveaux de l'organisation (contrôle d'exhaustivité). */
export function GrilleCoso({ onChoisir }) {
  const etat = useApi('coso')
  return (
    <Chargement etat={etat}>
      {(g) => (
        <>
          <Carte titre="Contrôle d'exhaustivité par le cube COSO">
            <p className="section-intro">
              Chacun des {g.nombre_initial + g.nombre_ajoutes} risques est rattaché à l'une des quatre catégories d'objectifs du
              référentiel COSO et au niveau de l'organisation où il naît. La grille vérifie que l'identification couvre tous
              les objectifs et tous les niveaux ; {g.cases_vides_apres} case(s) sur {g.cellules.length} ne contiennent aucun risque.
            </p>
            <div className="table-defile">
              <table className="tableau grille-coso">
                <thead>
                  <tr><th>Catégorie d'objectifs</th>{g.niveaux.map((n) => <th key={n.code} title={n.detail}>{n.libelle}<br /><small className="muted">{n.detail}</small></th>)}</tr>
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
                            {vide && <span className="muted petit">Aucun risque</span>}
                          </td>
                        )
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="legende-simple petit">
              Cliquer sur un code ouvre la fiche du risque · <span className="case-exemple case-vide" /> case sans risque ·
              {' '}{g.par_categorie.map((c) => `${c.libelle} : ${c.initiaux + c.ajoutes}`).join(' · ')}
            </p>
            <p className="muted petit">Composantes du COSO appliquées à chaque catégorie : {g.composantes.join(', ')}.</p>
          </Carte>
          <Carte titre="Opportunités (risques positifs)">
            <p className="section-intro">Le risque n'est pas seulement une menace : ces risques positifs ne sont pas notés sur la carte des menaces mais suivis par un indicateur.</p>
            <div className="grille-3">
              {g.opportunites.map((o) => (
                <div key={o.code} className="bloc bloc--opportunite">
                  <span className="etape">{o.code}</span>
                  <h3>{o.libelle}</h3>
                  <p>{o.levier}</p>
                  <p className="muted petit">Suivi : {o.indicateur}</p>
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
  return (
    <Chargement etat={etat}>
      {(d) => {
        const lib = Object.fromEntries(d.types.map((t) => [t.code, t.libelle]))
        return (
          <>
            <Carte titre="Les 4T : réduire, éviter, transférer, accepter">
              <p className="section-intro">
                Chaque risque du registre reçoit une réponse. Toute réponse doit être économique : le plan d'action doit
                coûter moins que la perte qu'il évite. La perte évitée sert donc de budget annuel maximal.
              </p>
              <div className="tuiles">
                {d.types.map((t) => (
                  <div key={t.code} className="tuile">
                    <div className="tuile-libelle">{t.libelle}</div>
                    <div className="tuile-valeur">{d.repartition[t.code]}</div>
                    <div className="tuile-note">{t.definition}</div>
                  </div>
                ))}
              </div>
              <p className="muted petit">Réponse principale ; {d.transferts} risques ont en plus un transfert (réassurance, assurance).</p>
            </Carte>
            <Carte titre="Réponse et test économique par risque">
              <div className="table-defile">
                <table className="tableau">
                  <thead><tr><th>Risque</th><th>Brut</th><th>Net</th><th>Réponse</th><th>Justification</th><th className="num">Perte attendue brute</th><th className="num">Perte évitée (budget max.)</th></tr></thead>
                  <tbody>
                    {d.risques.map((r) => (
                      <tr key={r.code}>
                        <td><strong>{r.code}</strong> {r.libelle}</td>
                        <td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td>
                        <td><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td>
                        <td className="nowrap">{r.reponses.map((t) => lib[t]).join(' + ')}</td>
                        <td className="petit">{r.justification}{r.transfert && <><br /><span className="muted">Transfert : {r.transfert}</span></>}{r.evitement && <><br /><span className="muted">Évitement : {r.evitement}</span></>}</td>
                        <td className="num nowrap">{millions(r.perte_brute)}</td>
                        <td className="num nowrap"><strong>{millions(r.perte_evitee)}</strong></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <p className="muted petit">
                Perte annuelle attendue = fréquence × coût moyen du niveau d'échelle (hypothèses de l'équipe : probabilité 1 à 5 =
                {' '}{Object.values(d.hypotheses.frequence).join(' ; ').replace(/\./g, ',')} événement(s) par an ; impact 1 à 5 =
                {' '}{Object.values(d.hypotheses.cout).map((v) => millions(v)).join(' ; ')}). Perte évitée = perte brute − perte nette.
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
  return (
    <Chargement etat={etat}>
      {(c) => (
        <>
          <Carte titre="Culture du risque : diagnostic des six piliers">
            <p className="section-intro">Une culture du risque défaillante rend les modèles et les contrôles inopérants. Diagnostic établi à partir des constats du registre.</p>
            <table className="tableau">
              <thead><tr><th>Pilier</th><th>Niveau</th><th>Constat</th><th>Action</th></tr></thead>
              <tbody>
                {c.diagnostic.map((d) => (
                  <tr key={d.pilier}>
                    <td><strong>{d.pilier}</strong></td>
                    <td className="nowrap"><span className={`pastille ${NOTE_CLASSE[d.note]}`}>{d.note}/4 · {c.notes[d.note]}</span></td>
                    <td>{d.constat}</td><td>{d.action}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </Carte>
          <div className="grille-2">
            <Carte titre="Enquête auprès des salariés (5 questions clés)">
              <ol className="liste">{c.enquete.map((q) => <li key={q.n}>{q.question} <span className="muted petit">({q.pilier})</span></li>)}</ol>
              <p className="muted petit">{c.echelle_enquete}</p>
              <h3>Questions de l'actuaire (ISAP 6)</h3>
              <ul className="liste">{c.isap6.map((q) => <li key={q}>{q}</li>)}</ul>
            </Carte>
            <Carte titre="Indicateurs de culture du risque">
              <table className="tableau compact">
                <thead><tr><th>Indicateur</th><th>Cible</th><th>Pilier</th></tr></thead>
                <tbody>{c.indicateurs.map((i) => <tr key={i.nom}><td>{i.nom}</td><td>{i.cible}</td><td>{i.pilier}</td></tr>)}</tbody>
              </table>
            </Carte>
          </div>
          <Carte titre="Plans de continuité d'activité (PCA) des risques critiques">
            <p className="section-intro">La cartographie est le préalable aux PCA : les risques de la zone critique reçoivent un plan de secours testé.</p>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>Scénario</th><th>Risques</th><th>Activités critiques</th><th>Délai maximal d'interruption</th><th>Solution de secours</th><th>Responsable</th><th>Test</th></tr></thead>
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
