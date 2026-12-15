import { Link } from 'react-router-dom'
import { mds, pct, useApi } from '../api.js'
import { Carte, Chargement, EnTete, Statut, Tuile } from '../components/ui.jsx'

export default function Synthese() {
  const etat = useApi('synthese')
  return (
    <Chargement etat={etat}>
      {(s) => {
        const k = s.chiffres_cles
        return (
          <>
            <EnTete titre="Tableau de bord ERM – SanlamAllianz Cameroun Assurances Vie">
              Synthèse de la démarche de gestion des risques de l'entreprise, exercice {s.exercice}. Chiffres
              issus des états CIMA et des rapports du dossier annuel 2025 (montants en FCFA).
            </EnTete>
            <div className="tuiles">
              <Tuile libelle="Chiffre d'affaires" valeur={mds(k.chiffre_affaires)} note={`+${pct(k.croissance_ca)} vs 2024`} />
              <Tuile libelle="Résultat net" valeur={mds(k.resultat_net)} note="dont ≈ 0,9 Md non récurrent" />
              <Tuile libelle="Provisions mathématiques" valeur={mds(k.provisions_mathematiques)} />
              <Tuile libelle="Marge de solvabilité" valeur={pct(k.taux_solvabilite, 0)} note="minimum CIMA : 100 %" />
              <Tuile libelle="Couverture des engagements" valeur={pct(k.taux_couverture, 0)} note="minimum CIMA : 100 %" />
              <Tuile libelle="Part de marché vie" valeur={pct(k.part_de_marche, 0)} note="1er sur 10 compagnies" />
            </div>
            <div className="grille-2">
              <Carte titre="Profil de risque">
                <table className="tableau compact">
                  <thead><tr><th>Zone</th><th className="num">Brut</th><th className="num">Net</th></tr></thead>
                  <tbody>
                    <tr><td>✓ Appétence</td><td className="num">{s.risques.zones_brutes.appetence}</td><td className="num">{s.risques.zones_nettes.appetence}</td></tr>
                    <tr><td>! Tolérance</td><td className="num">{s.risques.zones_brutes.tolerance}</td><td className="num">{s.risques.zones_nettes.tolerance}</td></tr>
                    <tr><td>✕ Hors tolérance</td><td className="num">{s.risques.zones_brutes.hors_tolerance}</td><td className="num">{s.risques.zones_nettes.hors_tolerance}</td></tr>
                  </tbody>
                </table>
                <p>{s.risques.nombre} risques identifiés, dont {s.risques.prioritaires} prioritaires (criticité brute ≥ 12). Les
                  contrôles réduisent la criticité moyenne de {s.risques.baisse_moyenne_pct.toString().replace('.', ',')} %.</p>
                <Link to="/risques-nets">Voir la comparaison brut / net →</Link>
              </Carte>
              <Carte titre="Indicateurs">
                <p>
                  <Statut statut="vert" /> {s.indicateurs.vert} &nbsp; <Statut statut="orange" /> {s.indicateurs.orange} &nbsp;
                  <Statut statut="rouge" /> {s.indicateurs.rouge}
                </p>
                <h3>Limites franchies</h3>
                <ul className="liste">
                  {s.alertes.map((a) => (
                    <li key={a.code}><strong>{a.code}</strong> {a.nom}</li>
                  ))}
                </ul>
                <Link to="/indicateurs">Voir tous les KPI et KRI →</Link>
              </Carte>
            </div>
          </>
        )
      }}
    </Chargement>
  )
}
