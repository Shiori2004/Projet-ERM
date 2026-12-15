import { useApi } from '../api.js'
import { Carte, Chargement, EnTete } from '../components/ui.jsx'

export default function Sources() {
  const etat = useApi('sources')
  return (
    <Chargement etat={etat}>
      {(d) => (
        <>
          <EnTete titre="Sources et actualités">
            Documents internes de la société et recherches web (site du Groupe, communiqués d'Allianz, presse
            économique) utilisés pour le contexte et l'identification des risques.
          </EnTete>
          <Carte titre="Chronologie">
            <table className="tableau">
              <thead><tr><th>Date</th><th>Événement</th><th>Source</th></tr></thead>
              <tbody>
                {d.actualites.map((a) => (
                  <tr key={a.titre}>
                    <td className="nowrap">{new Date(a.date).toLocaleDateString('fr-FR')}</td><td>{a.titre}</td>
                    <td className="petit">{a.source.url ? <a href={a.source.url} target="_blank" rel="noreferrer">{a.source.titre}</a> : a.source.titre}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </Carte>
          <Carte titre="Bibliographie">
            <ul className="liste">
              {d.sources.map((s) => (
                <li key={s.cle}><span className="muted">[{s.type}]</span> {s.url ? <a href={s.url} target="_blank" rel="noreferrer">{s.titre}</a> : s.titre}</li>
              ))}
            </ul>
          </Carte>
        </>
      )}
    </Chargement>
  )
}
