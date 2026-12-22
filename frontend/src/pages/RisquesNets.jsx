import { useState } from 'react'
import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { useApi } from '../api.js'
import { Carte, Chargement, EnTete, Zone } from '../components/ui.jsx'
import CarteRisques from '../components/CarteRisques.jsx'
import FicheRisque from '../components/FicheRisque.jsx'
import CarteAnimee from '../components/CarteAnimee.jsx'
import { PreuveControles } from '../components/Controles.jsx'
import { virgule } from '../api.js'
import { useCouleursGraphiques, usePreferences, useT } from '../preferences.jsx'

export default function RisquesNets() {
  const brute = useApi('cartes/brute')
  const nette = useApi('cartes/nette')
  const risques = useApi('risques')
  const comp = useApi('comparaison')
  const [choisi, setChoisi] = useState(null)
  const t = useT()
  const g = useCouleursGraphiques()
  const { theme } = usePreferences()
  // Brut en ocre, net dans la couleur de la compagnie (éclaircie en mode nuit).
  const OCRE = '#c8901a'
  const NET = theme === 'sombre' ? '#5aa2e6' : '#003781'
  return (
    <>
      <EnTete etape="6" titre={t('Évaluer les risques nets')}>
        {t("L'efficacité des contrôles (inexistant, faible, moyen, fort) est notée pour chaque risque, puis la probabilité et l'impact sont réévalués après contrôles. Zones : appétence (1 à 6), tolérance (8 à 12), hors tolérance (15 à 25).")}
      </EnTete>
      <Chargement etat={comp}>
        {(c) => (
          <div className="tuiles cascade">
            <div className="tuile reveal"><div className="tuile-libelle">{t('Criticité moyenne')}</div><div className="tuile-valeur">{virgule(c.criticite_moyenne_brute)} → {virgule(c.criticite_moyenne_nette)}</div><div className="tuile-note">{t('−{b} % grâce aux contrôles', { b: virgule(c.baisse_moyenne_pct) })}</div></div>
            <div className="tuile tuile--rouge reveal"><div className="tuile-libelle">{t('Hors tolérance')}</div><div className="tuile-valeur">{c.zones_brutes.hors_tolerance} → {c.zones_nettes.hors_tolerance}</div><div className="tuile-note">{t('reste : {r}', { r: c.restent_hors_tolerance.join(', ') || t('aucun') })}</div></div>
            <div className="tuile tuile--vert reveal"><div className="tuile-libelle">{t("Dans l'appétence")}</div><div className="tuile-valeur">{c.zones_brutes.appetence} → {c.zones_nettes.appetence}</div></div>
          </div>
        )}
      </Chargement>
      <Carte titre={t('Du brut au net : effet des contrôles')}>
        <Chargement etat={risques}>{(d) => <CarteAnimee risques={d} onChoisir={setChoisi} />}</Chargement>
      </Carte>
      <div className="grille-2">
        <Carte titre={t('Carte brute')}>
          <Chargement etat={brute}>{(d) => <CarteRisques cellules={d} risques={risques.donnees} onChoisir={setChoisi} />}</Chargement>
        </Carte>
        <Carte titre={t('Carte nette (avec appétence et tolérance)')}>
          <Chargement etat={nette}>{(d) => <CarteRisques cellules={d} risques={risques.donnees} onChoisir={setChoisi} />}</Chargement>
        </Carte>
      </div>
      <Chargement etat={comp}>
        {(c) => (
          <>
            <Carte titre={t('Criticité moyenne par famille : brute et nette')}>
              <div style={{ width: '100%', height: 300 }}>
                <ResponsiveContainer>
                  <BarChart data={c.par_famille} barGap={2} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                    <CartesianGrid vertical={false} stroke={g.grille} />
                    <XAxis dataKey="libelle" tick={{ fill: g.texte, fontSize: 12 }} axisLine={{ stroke: g.axe }} tickLine={false} />
                    <YAxis domain={[0, 25]} ticks={[0, 5, 10, 15, 20, 25]} tick={{ fill: g.texte, fontSize: 12 }} axisLine={false} tickLine={false} />
                    <Tooltip cursor={{ fill: g.curseur }} formatter={(v) => virgule(v)} />
                    <Legend formatter={(v) => <span style={{ color: g.legende }}>{v}</span>} />
                    <Bar animationDuration={900} animationEasing="ease-out" dataKey="brute_moyenne" name={t('Brute')} fill={OCRE} radius={[4, 4, 0, 0]} maxBarSize={28} />
                    <Bar animationDuration={900} animationBegin={250} animationEasing="ease-out" dataKey="nette_moyenne" name={t('Nette')} fill={NET} radius={[4, 4, 0, 0]} maxBarSize={28} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </Carte>
            <Carte titre={t('Brut et net, risque par risque')}>
              <table className="tableau cliquable">
                <thead><tr><th>{t('Code')}</th><th>{t('Risque')}</th><th>{t('Brut')}</th><th>{t('Efficacité des contrôles')}</th><th className="num">{t('Résiduel théorique')}</th><th>{t('Net')}</th><th>{t('Évolution')}</th></tr></thead>
                <tbody>
                  {c.risques.map((r) => (
                    <tr key={r.code} onClick={() => setChoisi(r.code)}>
                      <td><strong>{r.code}</strong></td><td>{r.libelle}</td>
                      <td><Zone zone={r.zone_brute} criticite={r.criticite_brute} /></td>
                      <td>{r.efficacite_libelle}</td>
                      <td className="num">{virgule(r.criticite_residuelle_theorique)}</td>
                      <td><Zone zone={r.zone_nette} criticite={r.criticite_nette} /></td>
                      <td>{r.zone_brute === r.zone_nette ? t('Même zone') : <span className="change-zone">{t('Change de zone')}</span>}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <p className="muted petit">{t("Résiduel théorique = criticité brute × (1 − taux de réduction : 0 %, 25 %, 50 % ou 75 % selon l'efficacité). Il sert à vérifier la cohérence de la notation nette.")}</p>
            </Carte>
          </>
        )}
      </Chargement>
      <PreuveControles onChoisir={setChoisi} />
      {choisi && <FicheRisque code={choisi} onFermer={() => setChoisi(null)} />}
    </>
  )
}
