import { pct, useApi } from '../api.js'
import { usePerimetre } from '../perimetre.jsx'
import { Chargement, Statut, Zone } from './ui.jsx'
import { COSO, NIVEAUX } from './Cours.jsx'

const fmt = (i) => (i.unite === '%' ? pct(i.valeur) : i.unite === 'nombre' ? `${i.valeur}` : `${String(Math.round(i.valeur * 100) / 100).replace('.', ',')} ${i.unite}`)

export default function FicheRisque({ code, onFermer }) {
  const etat = useApi(`risques/${code}`)
  const { meta } = usePerimetre()
  return (
    <div className="voile" onClick={onFermer}>
      <aside className="fiche" onClick={(e) => e.stopPropagation()} role="dialog" aria-label={`Fiche du risque ${code}`}>
        <button className="fermer" onClick={onFermer} aria-label="Fermer">×</button>
        <Chargement etat={etat}>
          {(r) => (
            <>
              <span className="etape">{r.code} · {r.famille_libelle}</span>
              <h2>{r.libelle}</h2>
              <p>{r.description}</p>
              <p className="muted petit">COSO : objectif {COSO[r.coso].toLowerCase()} · niveau {NIVEAUX[r.niveau].toLowerCase()}{r.origine === 'cours' && ` · ajouté grâce au cours (${r.outil_cours})`}</p>
              <h3>Donnée factuelle{meta ? ` (${meta.textes.annee_valeur})` : ''}</h3>
              <p className="citation">{r.donnee}</p>
              <div className="grille-2">
                <div><h3>Causes</h3><ul className="liste">{r.causes.map((x) => <li key={x}>{x}</li>)}</ul></div>
                <div><h3>Conséquences</h3><ul className="liste">{r.consequences.map((x) => <li key={x}>{x}</li>)}</ul></div>
              </div>
              <h3>Évaluation</h3>
              <table className="tableau compact">
                <thead><tr><th></th><th className="num">Probabilité</th><th className="num">Impact</th><th>Criticité</th></tr></thead>
                <tbody>
                  <tr><td>Brut</td><td className="num">{r.proba_brute}</td><td className="num">{r.impact_brut}</td><td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td></tr>
                  <tr><td>Net</td><td className="num">{r.proba_nette}</td><td className="num">{r.impact_net}</td><td><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td></tr>
                </tbody>
              </table>
              <h3>Contrôles existants (efficacité : {r.efficacite_libelle})</h3>
              <ul className="liste">{r.controles.map((x) => <li key={x}>{x}</li>)}</ul>
              {r.strategie && (<>
                <h3>Stratégie : {r.strategie.traitement}</h3>
                <ul className="liste">{r.strategie.actions.map((a) => <li key={a.action}>{a.action} <span className="muted">({a.responsable}, {new Date(a.echeance).toLocaleDateString('fr-FR')})</span></li>)}</ul>
              </>)}
              {r.indicateurs.length > 0 && (<>
                <h3>Indicateurs associés</h3>
                <ul className="liste">{r.indicateurs.map((i) => <li key={i.code}><strong>{i.code}</strong> {i.nom} : {fmt(i)} <Statut statut={i.statut} /></li>)}</ul>
              </>)}
              <p className="muted">Propriétaire : {r.proprietaire}</p>
            </>
          )}
        </Chargement>
      </aside>
    </div>
  )
}
