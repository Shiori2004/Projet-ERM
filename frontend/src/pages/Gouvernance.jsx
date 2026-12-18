import { useApi } from '../api.js'
import { Carte, Chargement, EnTete } from '../components/ui.jsx'
import { CultureEtContinuite } from '../components/Cours.jsx'

export default function Gouvernance() {
  const etat = useApi('gouvernance')
  return (
    <Chargement etat={etat}>
      {(g) => (
        <>
          <EnTete etape="7" titre="Analyser les limites et organiser la gouvernance">
            Limites de chaque mesure et pistes d'amélioration, matrice d'engagement des parties prenantes et
            modèle de gouvernance des risques, culture du risque et plans de continuité d'activité.
          </EnTete>
          <Carte titre="Limites des mesures et pistes d'amélioration">
            <table className="tableau">
              <thead><tr><th>Risque</th><th>Limite de la mesure</th><th>Piste d'amélioration</th></tr></thead>
              <tbody>{g.limites.map((l) => <tr key={l.risque}><td><strong>{l.risque}</strong> {l.libelle}</td><td>{l.limite}</td><td>{l.piste}</td></tr>)}</tbody>
            </table>
          </Carte>
          <Carte titre="Matrice d'engagement des parties prenantes">
            <table className="tableau matrice">
              <thead><tr><th>Partie prenante</th>{g.niveaux_engagement.map((n) => <th key={n} className="centre">{n}</th>)}<th>Action pour combler l'écart</th></tr></thead>
              <tbody>
                {g.matrice_engagement.map((m) => (
                  <tr key={m.partie}>
                    <td>{m.partie}</td>
                    {g.niveaux_engagement.map((n, k) => {
                      const niv = k + 1
                      const a = m.actuel === niv, d = m.souhaite === niv
                      return <td key={n} className="centre">{a && d ? <span className="ad">A=D</span> : a ? <span className="a">A</span> : d ? <span className="d">D</span> : ''}</td>
                    })}
                    <td className="petit">{m.action}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            <p className="muted petit">A : niveau d'engagement actuel · D : niveau désiré.</p>
          </Carte>
          <Carte titre="Organes de gouvernance des risques">
            <div className="grille-2">
              {g.gouvernance.organes.map((o) => (
                <div key={o.organe} className="bloc">
                  <span className="etape">{o.ligne} · {o.frequence}</span>
                  <h3>{o.organe}</h3>
                  <ul className="liste">{o.roles.map((r) => <li key={r}>{r}</li>)}</ul>
                </div>
              ))}
            </div>
          </Carte>
          <Carte titre="Trois lignes de défense">
            <div className="lignes">
              {g.gouvernance.trois_lignes.map((l) => (
                <div key={l.ligne} className="bloc"><h3>{l.ligne}</h3><p><strong>{l.acteurs}</strong></p><p>{l.responsabilites}</p></div>
              ))}
            </div>
          </Carte>
          <Carte titre="Fréquence des revues">
            <table className="tableau">
              <thead><tr><th>Objet</th><th>Fréquence</th><th>Instance</th></tr></thead>
              <tbody>{g.gouvernance.revues.map((r) => <tr key={r.objet}><td>{r.objet}</td><td>{r.frequence}</td><td>{r.instance}</td></tr>)}</tbody>
            </table>
          </Carte>
          <CultureEtContinuite />
        </>
      )}
    </Chargement>
  )
}
