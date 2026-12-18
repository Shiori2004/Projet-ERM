import { useApi } from '../api.js'
import { Carte, Chargement, EnTete } from '../components/ui.jsx'
import { CultureEtContinuite } from '../components/Cours.jsx'
import { useT } from '../preferences.jsx'
import { J } from '../components/Jargon.jsx'

export default function Gouvernance() {
  const etat = useApi('gouvernance')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(g) => (
        <>
          <EnTete etape="7" titre={t('Analyser les limites et organiser la gouvernance')}>
            {t("Limites de chaque mesure et pistes d'amélioration, matrice d'engagement des parties prenantes et modèle de gouvernance des risques, culture du risque et plans de continuité d'activité.")}
          </EnTete>
          <Carte titre={t("Limites des mesures et pistes d'amélioration")}>
            <table className="tableau">
              <thead><tr><th>{t('Risque')}</th><th>{t('Limite de la mesure')}</th><th>{t("Piste d'amélioration")}</th></tr></thead>
              <tbody>{g.limites.map((l) => <tr key={l.risque}><td><strong>{l.risque}</strong> {l.libelle}</td><td><J>{l.limite}</J></td><td><J>{l.piste}</J></td></tr>)}</tbody>
            </table>
          </Carte>
          <Carte titre={t("Matrice d'engagement des parties prenantes")}>
            <table className="tableau matrice">
              <thead><tr><th>{t('Partie prenante')}</th>{g.niveaux_engagement.map((n) => <th key={n} className="centre">{n}</th>)}<th>{t("Action pour combler l'écart")}</th></tr></thead>
              <tbody>
                {g.matrice_engagement.map((m) => (
                  <tr key={m.partie}>
                    <td>{m.partie}</td>
                    {g.niveaux_engagement.map((n, k) => {
                      const niv = k + 1
                      const a = m.actuel === niv, d = m.souhaite === niv
                      return <td key={n} className="centre">{a && d ? <span className="ad">{t('A=D')}</span> : a ? <span className="a">{t('A')}</span> : d ? <span className="d">D</span> : ''}</td>
                    })}
                    <td className="petit">{m.action}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            <p className="muted petit">{t("A : niveau d'engagement actuel · D : niveau désiré.")}</p>
          </Carte>
          <Carte titre={t('Organes de gouvernance des risques')}>
            <div className="grille-2">
              {g.gouvernance.organes.map((o) => (
                <div key={o.organe} className="bloc">
                  <span className="etape">{o.ligne} · {o.frequence}</span>
                  <h3>{o.organe}</h3>
                  <ul className="liste">{o.roles.map((r) => <li key={r}><J>{r}</J></li>)}</ul>
                </div>
              ))}
            </div>
          </Carte>
          <Carte titre={t('Trois lignes de défense')}>
            <div className="lignes">
              {g.gouvernance.trois_lignes.map((l) => (
                <div key={l.ligne} className="bloc"><h3>{l.ligne}</h3><p><strong>{l.acteurs}</strong></p><p><J>{l.responsabilites}</J></p></div>
              ))}
            </div>
          </Carte>
          <Carte titre={t('Fréquence des revues')}>
            <table className="tableau">
              <thead><tr><th>{t('Objet')}</th><th>{t('Fréquence')}</th><th>{t('Instance')}</th></tr></thead>
              <tbody>{g.gouvernance.revues.map((r) => <tr key={r.objet}><td>{r.objet}</td><td>{r.frequence}</td><td>{r.instance}</td></tr>)}</tbody>
            </table>
          </Carte>
          <CultureEtContinuite />
        </>
      )}
    </Chargement>
  )
}
