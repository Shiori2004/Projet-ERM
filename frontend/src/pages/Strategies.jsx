import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import { zoneDe } from '../api.js'
import { Reponses4T } from '../components/Cours.jsx'

export default function Strategies() {
  const etat = useApi('strategies')
  return (
    <Chargement etat={etat}>
      {(ss) => {
        const lignes = ss.flatMap((s) => s.actions.map((a, k) => ({ ...a, s, premier: k === 0, n: s.actions.length })))
        return (
          <>
            <EnTete etape="4" titre="Définir les stratégies de maîtrise">
              Pour chacun des {ss.length} risques prioritaires (criticité brute ≥ 12) : type de traitement, actions,
              responsable et échéance. Les échéances reprennent les engagements des rapports de la compagnie lorsqu'ils existent.
            </EnTete>
            <Carte>
              <table className="tableau">
                <thead><tr><th>Risque visé</th><th>Brut</th><th>Traitement</th><th>Action</th><th>Responsable</th><th>Échéance</th></tr></thead>
                <tbody>
                  {lignes.map((l) => (
                    <tr key={l.action} className={l.premier ? 'separe' : ''}>
                      {l.premier && <td rowSpan={l.n}><strong>{l.s.risque}</strong> {l.s.libelle}</td>}
                      {l.premier && <td rowSpan={l.n}><Zone zone={zoneDe(l.s.criticite_brute)} criticite={l.s.criticite_brute} /></td>}
                      {l.premier && <td rowSpan={l.n}>{l.s.traitement}</td>}
                      <td>{l.action}</td><td>{l.responsable}</td>
                      <td className="nowrap">{new Date(l.echeance).toLocaleDateString('fr-FR')}</td>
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
