import { date, useApi } from '../api.js'
import { Carte, Chargement, EnTete } from '../components/ui.jsx'
import { useT } from '../preferences.jsx'

export default function Sources() {
  const etat = useApi('sources')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(d) => (
        <>
          <EnTete titre={t('Sources et actualités')}>
            {t("Documents internes de la société et recherches web (site du Groupe, communiqués d'Allianz, presse économique) utilisés pour le contexte et l'identification des risques.")}
          </EnTete>
          <Carte titre={t('Chronologie')}>
            <table className="tableau">
              <thead><tr><th>{t('Date')}</th><th>{t('Événement')}</th><th>{t('Source')}</th></tr></thead>
              <tbody>
                {d.actualites.map((a) => (
                  <tr key={a.titre}>
                    <td className="nowrap">{date(a.date)}</td><td>{a.titre}</td>
                    <td className="petit">{a.source.url ? <a href={a.source.url} target="_blank" rel="noreferrer">{a.source.titre}</a> : a.source.titre}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </Carte>
          <Carte titre={t('Bibliographie')}>
            <ul className="liste">
              {d.sources.map((s) => (
                <li key={s.cle}><span className="muted">[{t(s.type)}]</span> {s.url ? <a href={s.url} target="_blank" rel="noreferrer">{s.titre}</a> : s.titre}</li>
              ))}
            </ul>
          </Carte>
        </>
      )}
    </Chargement>
  )
}
