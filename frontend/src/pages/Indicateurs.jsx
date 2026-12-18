import { useState } from 'react'
import { Link } from 'react-router-dom'
import { pct, useApi } from '../api.js'
import { usePerimetre } from '../perimetre.jsx'
import { Carte, Chargement, EnTete, Statut } from '../components/ui.jsx'

const fmt = (v, u) => (u === '%' ? pct(v) : `${new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 2 }).format(v)}${u === 'nombre' ? '' : ' ' + u}`)

export default function Indicateurs() {
  const etat = useApi('indicateurs')
  const { meta } = usePerimetre()
  const annee = meta?.textes.annee_valeur || ''
  const [type, setType] = useState('')
  const [statut, setStatut] = useState('')
  return (
    <Chargement etat={etat}>
      {(inds) => {
        const liste = inds.filter((i) => (!type || i.type === type) && (!statut || i.statut === statut))
        return (
          <>
            <EnTete etape="5" titre="Fixer les KPI et les KRI">
              Indicateurs de performance (KPI) et indicateurs d'alerte (KRI). Chaque indicateur a une formule, une
              fréquence, un seuil d'alerte et une limite ; la valeur {annee} est calculée par l'API à partir des états CIMA.
            </EnTete>
            <div className="filtres">
              <select value={type} onChange={(e) => setType(e.target.value)} aria-label="Type">
                <option value="">KPI et KRI</option><option value="KPI">KPI (performance)</option><option value="KRI">KRI (risque)</option>
              </select>
              <select value={statut} onChange={(e) => setStatut(e.target.value)} aria-label="Statut">
                <option value="">Tous les statuts</option><option value="vert">Conforme</option><option value="orange">Alerte</option><option value="rouge">Limite franchie</option>
              </select>
              <span className="muted">{liste.length} indicateur(s)</span>
            </div>
            <Carte>
              <table className="tableau">
                <thead><tr><th>Code</th><th>Indicateur</th><th>Formule</th><th>Fréquence</th><th className="num">Seuil d'alerte</th><th className="num">Limite</th><th className="num">Valeur {annee}</th><th>Statut</th><th>Risques</th></tr></thead>
                <tbody>
                  {liste.map((i) => (
                    <tr key={i.code}>
                      <td><strong>{i.code}</strong></td><td>{i.nom}</td><td className="muted petit">{i.formule}</td><td>{i.frequence}</td>
                      <td className="num nowrap">{i.sens === 'plancher' ? '< ' : '> '}{fmt(i.alerte, i.unite)}</td>
                      <td className="num nowrap">{i.sens === 'plancher' ? '< ' : '> '}{fmt(i.limite, i.unite)}</td>
                      <td className="num nowrap"><strong>{fmt(i.valeur, i.unite)}</strong>{i.annee && String(i.annee) !== annee && <small className="muted"> ({i.annee})</small>}</td>
                      <td className="nowrap"><Statut statut={i.statut} /></td><td>{i.risques.join(', ')}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <p className="muted petit">KRI-SCR et KPI-RORAC : indicateurs d'appétence recommandés par le cours (solvabilité et rentabilité ajustée au risque), calculés sur la page <Link to="/capital">Capital et stress tests</Link>.</p>
              <p className="muted petit">Seuil d'alerte : déclenche une analyse par le propriétaire du risque. Limite : remontée immédiate au comité des risques et plan d'action.</p>
            </Carte>
          </>
        )
      }}
    </Chargement>
  )
}
