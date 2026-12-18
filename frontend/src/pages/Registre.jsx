import { useMemo, useState } from 'react'
import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import FicheRisque from '../components/FicheRisque.jsx'
import { BadgeCours, COSO, GrilleCoso } from '../components/Cours.jsx'

const TYPES = { management: 'Management', operationnel: 'Opérationnel', support: 'Support' }

export default function Registre() {
  const etat = useApi('risques')
  const ref = useApi('referentiel')
  const FAMILLES = ref.donnees?.familles || {}
  const [famille, setFamille] = useState('')
  const [approche, setApproche] = useState('')
  const [origine, setOrigine] = useState('')
  const [recherche, setRecherche] = useState('')
  const [choisi, setChoisi] = useState(null)
  return (
    <Chargement etat={etat}>
      {(risques) => {
        const filtres = risques.filter((r) => (!famille || r.famille === famille) && (!approche || r.approche === approche) && (!origine || r.origine === origine)
          && (!recherche || `${r.code} ${r.libelle} ${r.description}`.toLowerCase().includes(recherche.toLowerCase())))
        return (
          <>
            <EnTete etape="2" titre="Identifier les risques : registre codifié">
              Risques identifiés à partir des objectifs stratégiques (approche descendante, direction) et des
              processus (approche ascendante, opérationnels), classés en sept familles, puis complétés grâce aux outils du cours (cube COSO, taxonomies, risque biométrique,
              risque lié aux personnes). Code = famille + numéro ; un même code désigne le même risque chez SanlamAllianz Vie et Belife Vie.
            </EnTete>
            <div className="tuiles">
              {Object.entries(FAMILLES).map(([k, v]) => (
                <button key={k} className={`tuile bouton ${famille === k ? 'sel' : ''}`} onClick={() => setFamille(famille === k ? '' : k)}>
                  <div className="tuile-libelle">{k} · {v}</div>
                  <div className="tuile-valeur">{risques.filter((r) => r.famille === k).length}</div>
                </button>
              ))}
            </div>
            <div className="filtres">
              <input type="search" placeholder="Rechercher un risque…" value={recherche} onChange={(e) => setRecherche(e.target.value)} />
              <select value={famille} onChange={(e) => setFamille(e.target.value)} aria-label="Famille">
                <option value="">Toutes les familles</option>
                {Object.entries(FAMILLES).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
              </select>
              <select value={approche} onChange={(e) => setApproche(e.target.value)} aria-label="Approche">
                <option value="">Les deux approches</option>
                <option value="descendante">Descendante (direction)</option>
                <option value="ascendante">Ascendante (opérationnels)</option>
              </select>
              <select value={origine} onChange={(e) => setOrigine(e.target.value)} aria-label="Origine">
                <option value="">Registre complet</option>
                <option value="initial">Registre initial</option>
                <option value="cours">Ajoutés grâce au cours</option>
              </select>
              <span className="muted">{filtres.length} risque(s)</span>
            </div>
            <Carte>
              <table className="tableau cliquable">
                <thead><tr><th>Code</th><th>Risque</th><th>Famille</th><th>Processus</th><th>Objectifs</th><th>COSO</th><th>Approche</th><th>Propriétaire</th><th>Brut</th></tr></thead>
                <tbody>
                  {filtres.map((r) => (
                    <tr key={r.code} onClick={() => setChoisi(r.code)} tabIndex={0} onKeyDown={(e) => e.key === 'Enter' && setChoisi(r.code)}>
                      <td className="nowrap"><strong>{r.code}</strong>{r.origine === 'cours' && <> <BadgeCours outil={r.outil_cours} /></>}</td><td>{r.libelle}</td><td>{r.famille_libelle}</td>
                      <td>{TYPES[r.processus.type]} – {r.processus.nom}</td><td>{r.objectifs.join(', ')}</td><td>{COSO[r.coso]}</td>
                      <td>{r.approche}</td><td>{r.proprietaire}</td><td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </Carte>
            <GrilleCoso onChoisir={setChoisi} />
            {choisi && <FicheRisque code={choisi} onFermer={() => setChoisi(null)} />}
          </>
        )
      }}
    </Chargement>
  )
}
