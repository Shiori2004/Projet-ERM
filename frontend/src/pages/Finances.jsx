import { Bar, BarChart, CartesianGrid, Cell, Legend, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { formater, millions, useApi } from '../api.js'
import { Carte, Chargement, EnTete, Tableau } from '../components/ui.jsx'
import { locale, useCouleursGraphiques, usePreferences, useT } from '../preferences.jsx'
import { virgule } from '../api.js'

const mdsTick = (v) => new Intl.NumberFormat(locale(), { maximumFractionDigits: 1 }).format(v / 1000)

/** En mode nuit, les couleurs de série trop sombres (bleu marine, bordeaux) sont éclaircies pour rester visibles. */
function eclaircir(hex) {
  const m = /^#([0-9a-f]{6})$/i.exec(hex || '')
  if (!m) return hex
  const v = parseInt(m[1], 16)
  const rgb = [v >> 16, (v >> 8) & 255, v & 255]
  const lum = (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255
  if (lum > 0.35) return hex
  return `rgb(${rgb.map((c) => Math.round(c + (255 - c) * 0.45)).join(',')})`
}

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
  const t = useT()
  const g = useCouleursGraphiques()
  const axe = { tick: { fill: g.texte, fontSize: 12 }, tickLine: false }
  const { theme } = usePreferences()
  const couleur = (f, e) => (theme === 'sombre' ? eclaircir(f.series[e]) : f.series[e])
  return (
    <Chargement etat={etat}>
      {(f) => {
        const marge = f.marge.points.map((m) => ({ ...m, taux_pct: Math.round(m.taux * 1000) / 10 }))
        const max = Math.max(200, Math.ceil(Math.max(...marge.map((m) => m.taux_pct)) / 100) * 100)
        const ticks = Array.from({ length: max / 100 + 1 }, (_, k) => k * 100)
        return (
          <>
            <EnTete titre={t('Données financières utilisées')}>{f.intro}</EnTete>
            <Carte titre={f.marge.titre}>
              <div style={{ width: '100%', height: 300 }}>
                <ResponsiveContainer>
                  <BarChart data={marge} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                    <CartesianGrid vertical={false} stroke={g.grille} />
                    <XAxis dataKey="annee" {...axe} axisLine={{ stroke: g.axe }} />
                    <YAxis {...axe} axisLine={false} unit={t(' %')} ticks={ticks} domain={[0, max]} />
                    <Tooltip cursor={{ fill: g.curseur }} formatter={(v, n, p) => [`${virgule(v)}${t(' %')}`, p.payload.entite]} />
                    <ReferenceLine y={100} stroke={g.rouge} strokeDasharray="4 4" />
                    <Bar animationDuration={900} animationEasing="ease-out" dataKey="taux_pct" name={t('Taux de couverture')} radius={[4, 4, 0, 0]} maxBarSize={32}>
                      {marge.map((m) => <Cell key={`${m.annee}-${m.entite}`} fill={couleur(f, m.entite)} />)}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
              <p className="legende-simple">
                {[...new Set(marge.map((m) => m.entite))].map((e) => <span key={e}><span className="carre" style={{ background: couleur(f, e) }} /> {e} </span>)}
                <span style={{ color: g.rouge }}>- - -</span> {t('Minimum CIMA (100 %)')}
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
                          <CartesianGrid vertical={false} stroke={g.grille} />
                          <XAxis dataKey="annee" {...axe} axisLine={{ stroke: g.axe }} />
                          <YAxis {...axe} axisLine={false} tickFormatter={mdsTick} domain={[0, (m) => Math.ceil(m / 10000) * 10000]} tickCount={5} />
                          <Tooltip formatter={(v) => millions(v)} />
                          <Legend formatter={(v) => <span style={{ color: g.legende }}>{v}</span>} />
                          {entites.map((n) => <Line key={n} dataKey={n} stroke={couleur(f, n)} strokeWidth={2} dot={{ r: 4 }} connectNulls={false} animationDuration={1100} animationEasing="ease-out" />)}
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
