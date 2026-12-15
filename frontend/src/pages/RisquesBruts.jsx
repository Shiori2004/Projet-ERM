import { useState } from 'react'
import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import CarteRisques from '../components/CarteRisques.jsx'
import FicheRisque from '../components/FicheRisque.jsx'

export function Echelles({ referentiel }) {
  return (
    <div className="grille-2">
      {['probabilite', 'impact'].map((k) => (
        <Carte key={k} titre={k === 'probabilite' ? 'Échelle de probabilité' : 'Échelle d\'impact'}>
          <table className="tableau compact"><tbody>
            {referentiel.echelles[k].map((e) => <tr key={e.niveau}><td className="num"><strong>{e.niveau}</strong></td><td>{e.libelle}</td><td className="muted">{e.definition}</td></tr>)}
          </tbody></table>
        </Carte>
      ))}
    </div>
  )
}

export default function RisquesBruts() {
  const carte = useApi('cartes/brute')
  const risques = useApi('risques')
  const ref = useApi('referentiel')
  const [choisi, setChoisi] = useState(null)
  return (
    <>
      <EnTete etape="3" titre="Évaluer les risques bruts">
        Probabilité et impact estimés avant toute mesure de contrôle. Criticité brute = probabilité × impact (de 1 à 25).
      </EnTete>
      <Chargement etat={ref}>{(r) => <Echelles referentiel={r} />}</Chargement>
      <Carte titre="Carte des risques bruts">
        <Chargement etat={carte}>{(c) => <CarteRisques cellules={c} risques={risques.donnees} onChoisir={setChoisi} />}</Chargement>
      </Carte>
      <Carte titre="Classement par criticité brute">
        <Chargement etat={risques}>
          {(rs) => (
            <table className="tableau cliquable">
              <thead><tr><th>Code</th><th>Risque</th><th className="num">P</th><th className="num">I</th><th>Criticité</th><th>Justification</th></tr></thead>
              <tbody>
                {[...rs].sort((a, b) => b.criticite_brute - a.criticite_brute).map((r) => (
                  <tr key={r.code} onClick={() => setChoisi(r.code)}>
                    <td><strong>{r.code}</strong></td><td>{r.libelle}</td><td className="num">{r.proba_brute}</td><td className="num">{r.impact_brut}</td>
                    <td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td><td className="muted petit">{r.donnee}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </Chargement>
      </Carte>
      {choisi && <FicheRisque code={choisi} onFermer={() => setChoisi(null)} />}
    </>
  )
}
