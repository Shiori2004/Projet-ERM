import { useMemo, useState } from 'react'
import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import FicheRisque from '../components/FicheRisque.jsx'
import { COSO, GrilleCoso } from '../components/Cours.jsx'
import { useT } from '../preferences.jsx'

const TYPES = { management: 'Management', operationnel: 'Opérationnel', support: 'Support' }

export default function Registre() {
  const etat = useApi('risques')
  const ref = useApi('referentiel')
  const FAMILLES = ref.donnees?.familles || {}
  const [famille, setFamille] = useState('')
  const [approche, setApproche] = useState('')
  const [recherche, setRecherche] = useState('')
  const [choisi, setChoisi] = useState(null)
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(risques) => {
        const filtres = risques.filter((r) => (!famille || r.famille === famille) && (!approche || r.approche === approche)
          && (!recherche || `${r.code} ${r.libelle} ${r.description}`.toLowerCase().includes(recherche.toLowerCase())))
        return (
          <>
            <EnTete etape="2" titre={t('Identifier les risques : registre codifié')}>
              {t("Risques identifiés à partir des objectifs stratégiques (approche descendante, direction) et des processus (approche ascendante, opérationnels), classés en sept familles. L'exhaustivité est contrôlée par le cube COSO (objectifs × niveaux de l'organisation) et par les grandes familles de risques : financiers, opérationnels, biométriques, humains, stratégiques. Code = famille + numéro.")}
            </EnTete>
            <div className="tuiles cascade">
              {Object.entries(FAMILLES).map(([k, v]) => (
                <button key={k} className={`tuile bouton reveal ${famille === k ? 'sel' : ''}`} aria-pressed={famille === k} onClick={() => setFamille(famille === k ? '' : k)}>
                  <div className="tuile-libelle">{k} · {v}</div>
                  <div className="tuile-valeur">{risques.filter((r) => r.famille === k).length}</div>
                </button>
              ))}
            </div>
            <div className="filtres">
              <input type="search" placeholder={t('Rechercher un risque…')} value={recherche} onChange={(e) => setRecherche(e.target.value)} />
              <select value={famille} onChange={(e) => setFamille(e.target.value)} aria-label={t('Famille')}>
                <option value="">{t('Toutes les familles')}</option>
                {Object.entries(FAMILLES).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
              </select>
              <select value={approche} onChange={(e) => setApproche(e.target.value)} aria-label={t('Approche')}>
                <option value="">{t('Les deux approches')}</option>
                <option value="descendante">{t('Descendante (direction)')}</option>
                <option value="ascendante">{t('Ascendante (opérationnels)')}</option>
              </select>
              <span className="compteur-filtre">{t('{n} risque(s)', { n: filtres.length })}</span>
            </div>
            <Carte titre={t('Registre des risques')}>
              <table className="tableau cliquable">
                <thead><tr><th>{t('Code')}</th><th>{t('Risque')}</th><th>{t('Famille')}</th><th>{t('Processus')}</th><th>{t('Objectifs')}</th><th>COSO</th><th>{t('Approche')}</th><th>{t('Propriétaire')}</th><th>{t('Brut')}</th></tr></thead>
                <tbody>
                  {filtres.map((r) => (
                    <tr key={r.code} onClick={() => setChoisi(r.code)} tabIndex={0} onKeyDown={(e) => e.key === 'Enter' && setChoisi(r.code)}>
                      <td className="nowrap"><strong>{r.code}</strong></td><td>{r.libelle}</td><td>{r.famille_libelle}</td>
                      <td>{t(TYPES[r.processus.type])} – {r.processus.nom}</td><td>{r.objectifs.join(', ')}</td><td>{t(COSO[r.coso])}</td>
                      <td>{t(r.approche)}</td><td>{r.proprietaire}</td><td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td>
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
