import { Bar, BarChart, CartesianGrid, Cell, Legend, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { formater, millions, useApi } from '../api.js'
import { Carte, Chargement, EnTete, Tableau } from '../components/ui.jsx'

const axe = { tick: { fill: '#5b6b80', fontSize: 12 }, tickLine: false }
const mdsTick = (v) => new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 1 }).format(v / 1000)

// Une ligne par année, une colonne par entité (sociétés absorbées, puis société actuelle).
function serie(points) {
  const annees = [...new Set(points.map((p) => p.annee))].sort()
  return annees.map((a) => {
    const ligne = { annee: a }
    points.filter((p) => p.annee === a).forEach((p) => { ligne[p.entite] = p.valeur })
    return ligne
  })
}

export default function Finances() {
  const etat = useApi('finances')
  return (
    <Chargement etat={etat}>
      {(f) => {
        const marge = f.marge.points.map((m) => ({ ...m, taux_pct: Math.round(m.taux * 1000) / 10 }))
        const max = Math.max(200, Math.ceil(Math.max(...marge.map((m) => m.taux_pct)) / 100) * 100)
        const ticks = Array.from({ length: max / 100 + 1 }, (_, k) => k * 100)
        return (
          <>
            <EnTete titre="Données financières utilisées">{f.intro}</EnTete>
            <Carte titre={f.marge.titre}>
              <div style={{ width: '100%', height: 300 }}>
                <ResponsiveContainer>
                  <BarChart data={marge} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                    <CartesianGrid vertical={false} stroke="rgba(6,36,79,0.08)" />
                    <XAxis dataKey="annee" {...axe} axisLine={{ stroke: '#c3ccd8' }} />
                    <YAxis {...axe} axisLine={false} unit=" %" ticks={ticks} domain={[0, max]} />
                    <Tooltip formatter={(v, n, p) => [`${String(v).replace('.', ',')} %`, p.payload.entite]} />
                    <ReferenceLine y={100} stroke="#c0392b" strokeDasharray="4 4" />
                    <Bar isAnimationActive={false} dataKey="taux_pct" name="Taux de couverture" radius={[4, 4, 0, 0]} maxBarSize={32}>
                      {marge.map((m) => <Cell key={`${m.annee}-${m.entite}`} fill={f.series[m.entite]} />)}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
              <p className="legende-simple">
                {[...new Set(marge.map((m) => m.entite))].map((e) => <span key={e}><span className="carre" style={{ background: f.series[e] }} /> {e} </span>)}
                <span style={{ color: '#c0392b' }}>- - -</span> Minimum CIMA (100 %)
              </p>
              {f.marge.note && <p className="muted petit">{f.marge.note}</p>}
            </Carte>
            <div className="grille-2">
              {f.courbes.map((courbe) => {
                const entites = [...new Set(courbe.points.map((p) => p.entite))]
                return (
                  <Carte key={courbe.titre} titre={courbe.titre}>
                    <div style={{ width: '100%', height: 260 }}>
                      <ResponsiveContainer>
                        <LineChart data={serie(courbe.points)} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                          <CartesianGrid vertical={false} stroke="rgba(6,36,79,0.08)" />
                          <XAxis dataKey="annee" {...axe} axisLine={{ stroke: '#c3ccd8' }} />
                          <YAxis {...axe} axisLine={false} tickFormatter={mdsTick} domain={[0, (m) => Math.ceil(m / 10000) * 10000]} tickCount={5} />
                          <Tooltip formatter={(v) => millions(v)} />
                          <Legend formatter={(v) => <span style={{ color: '#1b2533' }}>{v}</span>} />
                          {entites.map((n) => <Line key={n} dataKey={n} stroke={f.series[n]} strokeWidth={2} dot={{ r: 4 }} connectNulls={false} isAnimationActive={false} />)}
                        </LineChart>
                      </ResponsiveContainer>
                    </div>
                  </Carte>
                )
              })}
            </div>
            {f.tableaux.map((t) => (
              <Carte key={t.titre} titre={t.titre}>
                <Tableau colonnes={t.colonnes} lignes={t.lignes} formater={formater} />
                {t.note && <p className="muted petit">{t.note}</p>}
              </Carte>
            ))}
          </>
        )
      }}
    </Chargement>
  )
}
