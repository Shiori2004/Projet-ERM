import { millions, pct, useApi } from '../api.js'
import { Carte, Chargement, EnTete } from '../components/ui.jsx'

const TYPES = { management: 'Processus de management', operationnels: 'Processus opérationnels', support: 'Processus support' }

export default function Contexte() {
  const etat = useApi('contexte')
  return (
    <Chargement etat={etat}>
      {(c) => (
        <>
          <EnTete etape="1" titre="Poser le contexte">
            Identité, vision, mission, objectifs stratégiques, écosystème interne et parties prenantes de
            SanlamAllianz Vie. La vision et la mission sont des formulations proposées par l'équipe.
          </EnTete>
          <Carte titre="Identité">
            <dl className="defs">
              {Object.entries({ 'Raison sociale': c.identite.raison_sociale, 'Forme': c.identite.forme, 'Capital': c.identite.capital,
                'Origine': c.identite.origine, 'Actionnariat': c.identite.actionnariat, 'Rang': c.identite.rang,
                'Effectif': `${c.identite.effectif} collaborateurs` }).map(([k, v]) => (
                <div key={k}><dt>{k}</dt><dd>{v}</dd></div>
              ))}
            </dl>
          </Carte>
          <div className="grille-2">
            <Carte titre="Vision"><p className="citation">{c.vision}</p></Carte>
            <Carte titre="Mission"><p className="citation">{c.mission}</p></Carte>
          </div>
          <Carte titre="Objectifs stratégiques">
            <div className="grille-3">
              {c.objectifs.map((o) => (
                <div key={o.code} className="objectif">
                  <span className="code">{o.code}</span>
                  <h3>{o.titre}</h3>
                  <ul className="liste">{o.cibles.map((x) => <li key={x}>{x}</li>)}</ul>
                </div>
              ))}
            </div>
          </Carte>
          <Carte titre="Écosystème interne : organisation">
            <div className="grille-3">
              {c.ecosysteme.directions.map((d) => (
                <div key={d.nom} className="bloc"><h3>{d.nom}</h3><p className="muted">{d.activites.join(' · ')}</p></div>
              ))}
            </div>
            <h3>Organes de gouvernance</h3>
            <ul className="liste">{c.ecosysteme.gouvernance.map((g) => <li key={g.organe}><strong>{g.organe}</strong> : {g.role}</li>)}</ul>
          </Carte>
          <Carte titre="Écosystème interne : cartographie des processus">
            <div className="grille-3">
              {Object.entries(c.ecosysteme.processus).map(([k, v]) => (
                <div key={k} className="bloc"><h3>{TYPES[k]}</h3><ul className="liste">{v.map((p) => <li key={p}>{p}</li>)}</ul></div>
              ))}
            </div>
          </Carte>
          <div className="grille-2">
            <Carte titre="Chiffre d'affaires 2025 par segment">
              <table className="tableau">
                <thead><tr><th>Segment</th><th className="num">Réalisé</th><th className="num">Budget</th><th className="num">% budget</th><th className="num">Part du CA</th></tr></thead>
                <tbody>
                  {c.segments.map((s) => (
                    <tr key={s.segment}><td>{s.segment}</td><td className="num">{millions(s.realise)}</td><td className="num">{millions(s.budget)}</td>
                      <td className="num">{pct(s.realise / s.budget, 0)}</td><td className="num">{pct(s.realise / 32219, 0)}</td></tr>
                  ))}
                </tbody>
              </table>
            </Carte>
            <Carte titre="Marché de l'assurance vie au Cameroun (2025, Mds FCFA)">
              <table className="tableau">
                <thead><tr><th>Compagnie</th><th className="num">CA</th><th className="num">Part</th></tr></thead>
                <tbody>{c.marche.map((m) => <tr key={m.compagnie}><td>{m.compagnie}</td><td className="num">{m.ca.toString().replace('.', ',')}</td><td className="num">{m.part} %</td></tr>)}</tbody>
              </table>
            </Carte>
          </div>
          <Carte titre="Analyse SWOT">
            <div className="swot">
              {[['forces', 'Forces'], ['faiblesses', 'Faiblesses'], ['opportunites', 'Opportunités'], ['menaces', 'Menaces']].map(([k, t]) => (
                <div key={k} className={`swot-${k}`}><h3>{t}</h3><ul className="liste">{c.swot[k].map((x) => <li key={x}>{x}</li>)}</ul></div>
              ))}
            </div>
          </Carte>
          <Carte titre="Parties prenantes">
            <table className="tableau">
              <thead><tr><th>Partie prenante</th><th>Type</th><th>Attentes</th><th className="num">Pouvoir</th><th className="num">Intérêt</th></tr></thead>
              <tbody>{c.parties_prenantes.map((p) => (
                <tr key={p.nom}><td>{p.nom}</td><td>{p.type}</td><td>{p.attentes}</td><td className="num">{p.pouvoir}/5</td><td className="num">{p.interet}/5</td></tr>
              ))}</tbody>
            </table>
          </Carte>
        </>
      )}
    </Chargement>
  )
}
