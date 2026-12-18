import { useState } from 'react'
import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import CarteRisques from '../components/CarteRisques.jsx'
import FicheRisque from '../components/FicheRisque.jsx'

const BLEU = '#c8901a'
const ORANGE = '#003781'

export default function RisquesNets() {
  const brute = useApi('cartes/brute')
  const nette = useApi('cartes/nette')
  const risques = useApi('risques')
  const comp = useApi('comparaison')
  const [choisi, setChoisi] = useState(null)
  return (
    <>
      <EnTete etape="6" titre="Évaluer les risques nets">
        L'efficacité des contrôles (inexistant, faible, moyen, fort) est notée pour chaque risque, puis la probabilité
        et l'impact sont réévalués après contrôles. Zones : appétence (1 à 6), tolérance (8 à 12), hors tolérance (15 à 25).
      </EnTete>
      <Chargement etat={comp}>
        {(c) => (
          <div className="tuiles">
            <div className="tuile"><div className="tuile-libelle">Criticité moyenne</div><div className="tuile-valeur">{String(c.criticite_moyenne_brute).replace('.', ',')} → {String(c.criticite_moyenne_nette).replace('.', ',')}</div><div className="tuile-note">−{String(c.baisse_moyenne_pct).replace('.', ',')} % grâce aux contrôles</div></div>
            <div className="tuile"><div className="tuile-libelle">Hors tolérance</div><div className="tuile-valeur">{c.zones_brutes.hors_tolerance} → {c.zones_nettes.hors_tolerance}</div><div className="tuile-note">reste : {c.restent_hors_tolerance.join(', ') || 'aucun'}</div></div>
            <div className="tuile"><div className="tuile-libelle">Dans l'appétence</div><div className="tuile-valeur">{c.zones_brutes.appetence} → {c.zones_nettes.appetence}</div></div>
          </div>
        )}
      </Chargement>
      <div className="grille-2">
        <Carte titre="Carte brute">
          <Chargement etat={brute}>{(d) => <CarteRisques cellules={d} risques={risques.donnees} onChoisir={setChoisi} />}</Chargement>
        </Carte>
        <Carte titre="Carte nette (avec appétence et tolérance)">
          <Chargement etat={nette}>{(d) => <CarteRisques cellules={d} risques={risques.donnees} onChoisir={setChoisi} />}</Chargement>
        </Carte>
      </div>
      <Chargement etat={comp}>
        {(c) => (
          <>
            <Carte titre="Criticité moyenne par famille : brute et nette">
              <div style={{ width: '100%', height: 300 }}>
                <ResponsiveContainer>
                  <BarChart data={c.par_famille} barGap={2} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                    <CartesianGrid vertical={false} stroke="rgba(6,36,79,0.08)" />
                    <XAxis dataKey="libelle" tick={{ fill: '#5b6b80', fontSize: 12 }} axisLine={{ stroke: '#c3ccd8' }} tickLine={false} />
                    <YAxis domain={[0, 25]} ticks={[0, 5, 10, 15, 20, 25]} tick={{ fill: '#5b6b80', fontSize: 12 }} axisLine={false} tickLine={false} />
                    <Tooltip cursor={{ fill: 'rgba(0,0,0,0.04)' }} formatter={(v) => String(v).replace('.', ',')} />
                    <Legend formatter={(v) => <span style={{ color: '#1b2533' }}>{v}</span>} />
                    <Bar isAnimationActive={false} dataKey="brute_moyenne" name="Brute" fill={BLEU} radius={[4, 4, 0, 0]} maxBarSize={28} />
                    <Bar isAnimationActive={false} dataKey="nette_moyenne" name="Nette" fill={ORANGE} radius={[4, 4, 0, 0]} maxBarSize={28} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </Carte>
            <Carte titre="Brut et net, risque par risque">
              <table className="tableau cliquable">
                <thead><tr><th>Code</th><th>Risque</th><th>Brut</th><th>Efficacité des contrôles</th><th className="num">Résiduel théorique</th><th>Net</th><th>Évolution</th></tr></thead>
                <tbody>
                  {c.risques.map((r) => (
                    <tr key={r.code} onClick={() => setChoisi(r.code)}>
                      <td><strong>{r.code}</strong></td><td>{r.libelle}</td>
                      <td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td>
                      <td>{r.efficacite_libelle}</td>
                      <td className="num">{String(r.criticite_residuelle_theorique).replace('.', ',')}</td>
                      <td><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td>
                      <td>{r.zone_brute === r.zone_nette ? 'Même zone' : 'Change de zone'}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <p className="muted petit">Résiduel théorique = criticité brute × (1 − taux de réduction : 0 %, 25 %, 50 % ou 75 % selon l'efficacité). Il sert à vérifier la cohérence de la notation nette.</p>
            </Carte>
          </>
        )}
      </Chargement>
      {choisi && <FicheRisque code={choisi} onFermer={() => setChoisi(null)} />}
    </>
  )
}
