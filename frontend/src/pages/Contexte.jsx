import { formater, useApi, virgule } from '../api.js'
import { Carte, Chargement, EnTete, Tableau } from '../components/ui.jsx'
import { useT } from '../preferences.jsx'
import { J } from '../components/Jargon.jsx'

const TYPES = { management: 'Processus de management', operationnels: 'Processus opérationnels', support: 'Processus support' }

function Definitions({ valeurs }) {
  const t = useT()
  return (
    <dl className="defs">
      {Object.entries(valeurs).map(([k, v]) => <div key={k}><dt>{t(k)}</dt><dd>{v}</dd></div>)}
    </dl>
  )
}

export default function Contexte() {
  const etat = useApi('contexte')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(c) => (
        <>
          <EnTete etape="1" titre={t('Poser le contexte')}>{c.intro}</EnTete>
          <Carte titre={t('Identité')}><Definitions valeurs={c.identite} /></Carte>
          <Carte titre={c.groupe.titre}>
            <div className="grille-2">
              {c.groupe.citations.map((q) => <div key={q.titre}><h3>{q.titre}</h3><p className="citation">{q.texte}</p></div>)}
            </div>
            <Definitions valeurs={c.groupe.details} />
          </Carte>
          <div className="grille-2">
            <Carte titre={c.vision.titre}><p className="citation">{c.vision.texte}</p></Carte>
            <Carte titre={c.mission.titre}><p className="citation">{c.mission.texte}</p></Carte>
          </div>
          <div className="tuiles cascade">
            {c.tuiles_marche.map((x) => (
              <div key={x.libelle} className="tuile reveal"><div className="tuile-libelle">{x.libelle}</div><div className="tuile-valeur">{x.valeur}</div><div className="tuile-note">{x.note}</div></div>
            ))}
          </div>
          <Carte titre={t('Objectifs stratégiques')}>
            <div className="grille-3">
              {c.objectifs.map((o) => (
                <div key={o.code} className="objectif">
                  <span className="code">{o.code}</span>
                  <h3>{o.titre}</h3>
                  <ul className="liste">{o.cibles.map((x) => <li key={x}><J>{x}</J></li>)}</ul>
                </div>
              ))}
            </div>
          </Carte>
          <Carte titre={t('Écosystème interne : organisation')}>
            <div className="grille-3">
              {c.ecosysteme.directions.map((d) => (
                <div key={d.nom} className="bloc"><h3>{d.nom}</h3><p className="muted">{d.activites.join(' · ')}</p></div>
              ))}
            </div>
            <h3>{t('Organes de gouvernance')}</h3>
            <ul className="liste">{c.ecosysteme.gouvernance.map((g) => <li key={g.organe}><strong>{g.organe}</strong> : {g.role}</li>)}</ul>
          </Carte>
          <Carte titre={t('Écosystème interne : cartographie des processus')}>
            <div className="grille-3">
              {Object.entries(c.ecosysteme.processus).map(([k, v]) => (
                <div key={k} className="bloc"><h3>{t(TYPES[k])}</h3><ul className="liste">{v.map((p) => <li key={p}>{p}</li>)}</ul></div>
              ))}
            </div>
          </Carte>
          <div className="grille-2">
            <Carte titre={c.activite.titre}>
              <Tableau colonnes={c.activite.colonnes} lignes={c.activite.lignes} formater={formater} />
            </Carte>
            <Carte titre={c.marche.titre}>
              <table className="tableau">
                <thead><tr><th>{t('Compagnie')}</th><th className="num">{t('CA')}</th><th className="num">{t('Part')}</th></tr></thead>
                <tbody>{c.marche.lignes.map((m) => <tr key={m.compagnie}><td>{m.compagnie}</td><td className="num">{virgule(m.ca)}</td><td className="num">{virgule(m.part)}{t(' %')}</td></tr>)}</tbody>
              </table>
            </Carte>
          </div>
          <Carte titre={t('Analyse SWOT')}>
            <div className="swot">
              {[['forces', 'Forces'], ['faiblesses', 'Faiblesses'], ['opportunites', 'Opportunités'], ['menaces', 'Menaces']].map(([k, l]) => (
                <div key={k} className={`swot-${k}`}><h3>{t(l)}</h3><ul className="liste">{c.swot[k].map((x) => <li key={x}>{x}</li>)}</ul></div>
              ))}
            </div>
          </Carte>
          <Carte titre={t('Parties prenantes')}>
            <table className="tableau">
              <thead><tr><th>{t('Partie prenante')}</th><th>{t('Type')}</th><th>{t('Attentes')}</th><th className="num">{t('Pouvoir')}</th><th className="num">{t('Intérêt')}</th></tr></thead>
              <tbody>{c.parties_prenantes.map((p) => (
                <tr key={p.nom}><td>{p.nom}</td><td>{t(p.type)}</td><td>{p.attentes}</td><td className="num">{p.pouvoir}/5</td><td className="num">{p.interet}/5</td></tr>
              ))}</tbody>
            </table>
          </Carte>
        </>
      )}
    </Chargement>
  )
}
