import { Link } from 'react-router-dom'
import { millions, pct, useApi } from '../api.js'
import { Carte, Chargement, EnTete, Tuile } from '../components/ui.jsx'

const ZONES_STRESS = {
  appetence: ['✓', 'Appétence', 'z-ok'],
  surveillance: ['!', 'Surveillance', 'z-warn'],
  stress: ['✕', 'Stress', 'z-crit'],
}
function ZoneStress({ zone }) {
  const [i, l, c] = ZONES_STRESS[zone]
  return <span className={`pastille ${c}`}><span aria-hidden="true">{i}</span> {l}</span>
}

export default function Capital() {
  const etat = useApi('capital')
  return (
    <Chargement etat={etat}>
      {(c) => (
        <>
          <EnTete surtitre="Apport du cours · quantification" titre="Capital, solvabilité et stress tests">
            Le cours propose de quantifier les risques majeurs par la VaR à 99,5 % et de les agréger en un SCR avec effet
            de diversification, puis de piloter l'appétence par le ratio de solvabilité et le RORAC. Calcul simplifié, à
            visée pédagogique : la CIMA applique encore une marge de solvabilité forfaitaire.
          </EnTete>
          <div className="tuiles">
            <Tuile libelle="SCR simplifié" valeur={millions(c.scr)} note={`dont ${millions(c.operationnel.valeur)} de risque opérationnel`} />
            <Tuile libelle="Effet de diversification" valeur={`−${millions(c.diversification)}`} note={`${pct(c.diversification_pct, 0)} de la somme des modules`} />
            <Tuile libelle="Ratio de solvabilité (cours)" valeur={pct(c.ratio, 0)} note={`Fonds propres ${millions(c.fonds_propres)} / SCR`} ton={c.ratio >= 1.5 ? 'vert' : c.ratio >= 1 ? 'or' : 'rouge'} />
            <Tuile libelle="Marge CIMA (état C11)" valeur={pct(c.marge_cima.taux, 0)} note="Méthode forfaitaire réglementaire" ton={c.marge_cima.zone === 'appetence' ? 'vert' : c.marge_cima.zone === 'surveillance' ? 'or' : 'rouge'} />
            <Tuile libelle="RORAC" valeur={pct(c.rorac, 1)} note={`Résultat net ${millions(c.resultat_net)} / SCR`} ton={c.rorac >= 0.1 ? 'vert' : c.rorac >= 0 ? 'or' : 'rouge'} />
          </div>

          <Carte titre="Du risque par module au SCR global">
            <p className="section-intro">
              Chaque module est la perte de fonds propres sous un choc de probabilité 1 sur 200 (VaR à 99,5 % à un an).
              Agrégation : SCR = √(Σ ρ<sub>ij</sub> · SCR<sub>i</sub> · SCR<sub>j</sub>), avec les corrélations de la formule standard.
            </p>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>Module</th><th>Sous-module</th><th>Assiette</th><th className="num">VaR 99,5 %</th><th>Risques du registre</th></tr></thead>
                <tbody>
                  {c.modules.flatMap((m) => [
                    ...m.sous_modules.map((s, k) => (
                      <tr key={`${m.code}-${s.code}`} className={k === 0 ? 'separe' : ''}>
                        {k === 0 && <td rowSpan={m.sous_modules.length + 1}><strong>{m.libelle}</strong></td>}
                        <td>{s.libelle}</td><td className="petit">{s.assiette}</td><td className="num nowrap">{millions(s.valeur)}</td><td>{s.risques.join(', ')}</td>
                      </tr>
                    )),
                    <tr key={`${m.code}-total`} className="ligne-total">
                      <td colSpan={2}>Module agrégé{m.diversification > 0 && ` (diversification interne : −${millions(m.diversification)})`}</td>
                      <td className="num nowrap"><strong>{millions(m.valeur)}</strong></td><td />
                    </tr>,
                  ])}
                  <tr className="separe"><td colSpan={3}>Somme des modules</td><td className="num nowrap">{millions(c.somme_modules)}</td><td /></tr>
                  <tr><td colSpan={3}>Effet de diversification entre modules</td><td className="num nowrap">−{millions(c.diversification)}</td><td /></tr>
                  <tr><td colSpan={3}><strong>SCR de base (BSCR)</strong></td><td className="num nowrap"><strong>{millions(c.bscr)}</strong></td><td /></tr>
                  <tr><td colSpan={3}>Risque opérationnel ({c.operationnel.assiette}, plafonné à 30 % du BSCR)</td><td className="num nowrap">{millions(c.operationnel.valeur)}</td><td>{c.operationnel.risques.join(', ')}</td></tr>
                  <tr className="ligne-total"><td colSpan={3}><strong>SCR</strong></td><td className="num nowrap"><strong>{millions(c.scr)}</strong></td><td /></tr>
                </tbody>
              </table>
            </div>
          </Carte>

          <Carte titre="Zones de surveillance et de stress">
            <p className="section-intro">
              Le cours place l'entreprise dans la zone de surveillance pour saisir les opportunités sans entrer dans la zone
              de non-acceptabilité. Chaque scénario est appliqué à la marge de solvabilité CIMA (marge minimale inchangée)
              et au ratio du cours.
            </p>
            <div className="grille-3">
              {c.zones_stress.map((z) => (
                <div key={z.code} className="bloc"><ZoneStress zone={z.code} /><h3>{z.regle}</h3><p>{z.decision}</p></div>
              ))}
            </div>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>Scénario</th><th>Hypothèse</th><th>Risques</th><th className="num">Perte</th><th className="num">Marge CIMA après choc</th><th>Zone</th><th className="num">Ratio du cours après choc</th></tr></thead>
                <tbody>
                  <tr><td><strong>Situation actuelle</strong></td><td /><td /><td /><td className="num">{pct(c.marge_cima.taux, 0)}</td><td><ZoneStress zone={c.marge_cima.zone} /></td><td className="num">{pct(c.ratio, 0)}</td></tr>
                  {c.stress.map((s) => (
                    <tr key={s.scenario}>
                      <td><strong>{s.scenario}</strong></td><td>{s.hypothese}</td><td>{s.risques.join(', ')}</td>
                      <td className="num nowrap">{millions(s.perte)}</td><td className="num">{pct(s.marge_apres, 0)}</td>
                      <td><ZoneStress zone={s.zone} /></td><td className="num">{pct(s.ratio_scr_apres, 0)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Carte>

          <Carte titre="Hypothèses de calcul">
            <table className="tableau compact">
              <thead><tr><th>Choc</th><th>Valeur</th><th>Origine</th></tr></thead>
              <tbody>{c.hypotheses.map((h) => <tr key={h.choc}><td>{h.choc}</td><td>{h.valeur}</td><td className="petit">{h.origine}</td></tr>)}</tbody>
            </table>
            <p className="muted petit">
              Limites : pas de module de taux (aucune courbe des taux CEMAC ni duration publiée), pas de capacité d'absorption
              par la participation aux bénéfices, fonds propres approchés par la marge disponible de l'état C11. Les indicateurs
              KRI-SCR et KPI-RORAC sont repris à l'<Link to="/indicateurs">étape 5</Link>.
            </p>
          </Carte>
        </>
      )}
    </Chargement>
  )
}
