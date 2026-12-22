import { pct, useApi } from '../api.js'
import { Carte, Chargement, Statut, Zone } from './ui.jsx'
import { useT } from '../preferences.jsx'
import { nombre } from '../api.js'

const fmt = (v, u) => (v === null ? '–' : u === '%' ? pct(v, 0) : `${v}`)

/**
 * Encart comparatif SanlamAllianz Vie / Belife Vie : uniquement les risques vie communs (même code,
 * mêmes échelles) et les KRI communs (même formule, mêmes seuils). Les risques IARD n'y figurent jamais.
 */
export default function ComparaisonVie() {
  const etat = useApi('comparaison-vie', { global: true })
  const t = useT()
  return (
    <Carte titre={t('Comparaison des deux assureurs vie')} className="comparatif">
      <Chargement etat={etat}>
        {(c) => {
          const [a, b] = c.perimetres
          const top = [...c.risques].sort((x, y) => Math.abs(y.ecart_net) - Math.abs(x.ecart_net))
          return (
            <>
              <p className="muted">
                {t('{n} risques vie communs, mêmes échelles et mêmes zones. Criticité nette moyenne :', { n: c.nombre_risques_communs })}{' '}
                <strong>{nombre(c.moyennes[a.id].nette)}</strong> {t('pour')} {a.nom} ({a.exercice}),{' '}
                <strong>{nombre(c.moyennes[b.id].nette)}</strong> {t('pour')} {b.nom} ({b.exercice}).
              </p>
              <div className="grille-2">
                <div>
                  <h3>{t('KRI communs')}</h3>
                  <table className="tableau compact comparatif-table">
                    <thead><tr><th>KRI</th><th className="num">{a.nom}</th><th className="num">{b.nom}</th></tr></thead>
                    <tbody>
                      {c.kri.map((k) => (
                        <tr key={k.code}>
                          <td><strong>{k.code}</strong> {k.nom}</td>
                          {[a, b].map((p) => (
                            <td key={p.id} className="num nowrap">
                              {fmt(k[p.id].valeur, k.unite)} <Statut statut={k[p.id].statut} compact />
                              <small className="muted"> {k[p.id].annee}</small>
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
                <div>
                  <h3>{t('Criticité nette des risques communs (plus grands écarts en premier)')}</h3>
                  <table className="tableau compact comparatif-table">
                    <thead><tr><th>{t('Risque')}</th><th>{a.nom}</th><th>{b.nom}</th></tr></thead>
                    <tbody>
                      {top.map((r) => (
                        <tr key={r.code}>
                          <td><strong>{r.code}</strong> {r.libelle}</td>
                          <td><Zone zone={r[a.id].zone_nette} criticite={r[a.id].criticite_nette} /></td>
                          <td><Zone zone={r[b.id].zone_nette} criticite={r[b.id].criticite_nette} /></td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
              <p className="notice notice--date petit">{c.avertissement} {t('Les risques IARD de Belife sont présentés à part et ne sont pas comparés.')}</p>
            </>
          )
        }}
      </Chargement>
    </Carte>
  )
}
