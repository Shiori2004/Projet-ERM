import { Bar, BarChart, CartesianGrid, Cell, Legend, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { millions, pct, useApi } from '../api.js'
import { Carte, Chargement, EnTete } from '../components/ui.jsx'

const SERIES = { 'Allianz Vie': '#0075c9', 'Saham Life': '#c8901a', 'SanlamAllianz Vie': '#003781' }
const axe = { tick: { fill: '#5b6b80', fontSize: 12 }, tickLine: false }
const mdsTick = (v) => `${Math.round(v / 1000)}`

function serie(primes, cle) {
  const annees = [...new Set(primes.map((p) => p.annee))].sort()
  return annees.map((a) => {
    const ligne = { annee: a }
    primes.filter((p) => p.annee === a).forEach((p) => { ligne[p.entite] = p[cle] })
    return ligne
  })
}

export default function Finances() {
  const etat = useApi('finances')
  return (
    <Chargement etat={etat}>
      {(f) => {
        const marge = f.marge_solvabilite.map((m) => ({ ...m, taux_pct: Math.round(m.taux * 1000) / 10 }))
        const actifs = f.couverture_engagements_2025.actifs.map((a) => ({ ...a, ecart: a.realisation / a.achat - 1 }))
        return (
          <>
            <EnTete titre="Données financières utilisées">
              Séries extraites des états CIMA : Allianz Cameroun Assurances Vie (2012-2019), Saham Life (2015-2019) et
              SanlamAllianz Vie (2021-2025, données C25 en pro forma). Montants en millions de FCFA.
            </EnTete>
            <Carte titre="Taux de couverture de la marge de solvabilité (état C11)">
              <div style={{ width: '100%', height: 300 }}>
                <ResponsiveContainer>
                  <BarChart data={marge} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                    <CartesianGrid vertical={false} stroke="rgba(6,36,79,0.08)" />
                    <XAxis dataKey="annee" {...axe} axisLine={{ stroke: '#c3ccd8' }} />
                    <YAxis {...axe} axisLine={false} unit=" %" ticks={[0, 50, 100, 150, 200]} domain={[0, 200]} />
                    <Tooltip formatter={(v, n, p) => [`${String(v).replace('.', ',')} %`, p.payload.entite]} />
                    <ReferenceLine y={100} stroke="#c0392b" strokeDasharray="4 4" />
                    <Bar isAnimationActive={false} dataKey="taux_pct" name="Taux de couverture" radius={[4, 4, 0, 0]} maxBarSize={32}>
                      {marge.map((m) => <Cell key={m.annee} fill={SERIES[m.entite]} />)}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
              <p className="legende-simple"><span className="carre" style={{ background: SERIES['Allianz Vie'] }} /> Allianz Vie <span className="carre" style={{ background: SERIES['SanlamAllianz Vie'] }} /> SanlamAllianz Vie <span style={{ color: '#c0392b' }}>- - -</span> Minimum CIMA (100 %)</p>
              <p className="muted petit">En 2018 et 2019, Allianz Vie était en déficit de marge (40 % et 98 %) : le risque FI01 s'est déjà matérialisé dans l'histoire de la société.</p>
            </Carte>
            <div className="grille-2">
              {[['primes', 'Primes émises (Mds FCFA)'], ['pm', 'Provisions mathématiques (Mds FCFA)']].map(([cle, titre]) => (
                <Carte key={cle} titre={titre}>
                  <div style={{ width: '100%', height: 260 }}>
                    <ResponsiveContainer>
                      <LineChart data={serie(f.primes_pm, cle)} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                        <CartesianGrid vertical={false} stroke="rgba(6,36,79,0.08)" />
                        <XAxis dataKey="annee" {...axe} axisLine={{ stroke: '#c3ccd8' }} />
                        <YAxis {...axe} axisLine={false} tickFormatter={mdsTick} domain={[0, (m) => Math.ceil(m / 10000) * 10000]} tickCount={5} />
                        <Tooltip formatter={(v) => millions(v)} />
                        <Legend formatter={(v) => <span style={{ color: '#1b2533' }}>{v}</span>} />
                        {Object.entries(SERIES).map(([n, c]) => <Line key={n} dataKey={n} stroke={c} strokeWidth={2} dot={{ r: 4 }} connectNulls={false} />)}
                      </LineChart>
                    </ResponsiveContainer>
                  </div>
                </Carte>
              ))}
            </div>
            <Carte titre="Actifs admis en représentation des engagements 2025 (état C4)">
              <table className="tableau">
                <thead><tr><th>Classe d'actifs</th><th className="num">Prix de revient</th><th className="num">Valeur de réalisation</th><th className="num">Plus / moins-value latente</th><th className="num">Poids</th></tr></thead>
                <tbody>
                  {actifs.map((a) => (
                    <tr key={a.classe}><td>{a.classe}</td><td className="num">{millions(a.achat)}</td><td className="num">{millions(a.realisation)}</td>
                      <td className={`num ${a.ecart < -0.1 ? 'neg' : ''}`}>{a.ecart > 0 ? '+' : ''}{pct(a.ecart)}</td>
                      <td className="num">{pct(a.realisation / f.couverture_engagements_2025.actifs_admis)}</td></tr>
                  ))}
                </tbody>
              </table>
            </Carte>
            <Carte titre="Compte de résultat 2025 (extraits)">
              <table className="tableau compact"><tbody>
                {[['Primes émises', 'primes_emises'], ['Produits des placements', 'produits_placements'], ['Rachats', 'rachats'], ['Capitaux échus', 'capitaux_echus'],
                  ['Sinistres décès', 'sinistres_deces'], ['Dotation aux provisions mathématiques', 'dotation_provisions_math'], ['Commissions', 'commissions'],
                  ['Frais généraux', 'frais_generaux'], ['Impôt sur les bénéfices', 'impots_benefices'], ['Résultat net', 'resultat_net']].map(([l, k]) => (
                  <tr key={k}><td>{l}</td><td className="num">{millions(f.compte_resultat_2025[k])}</td></tr>
                ))}
              </tbody></table>
            </Carte>
          </>
        )
      }}
    </Chargement>
  )
}
