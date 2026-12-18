import { ZONES } from '../api.js'
import { usePerimetre } from '../perimetre.jsx'

export function Chargement({ etat, children }) {
  if (etat.chargement) {
    return (
      <div className="chargement" aria-busy="true" aria-label="Chargement">
        <div className="skeleton" style={{ height: 22, width: '40%' }} />
        <div className="skeleton" style={{ height: 120 }} />
      </div>
    )
  }
  if (etat.erreur) {
    return (
      <p className="notice notice--error">
        <strong>Impossible de joindre l'API Flask</strong> ({etat.erreur}). Lancez <code>python backend/app.py</code>.
      </p>
    )
  }
  return children(etat.donnees)
}

export function EnTete({ etape, titre, surtitre, children }) {
  const { meta } = usePerimetre()
  const nom = meta?.nom
  return (
    <header className="page-head">
      <span className="kicker">{etape ? `${nom ? `${nom} · ` : ''}Étape ${etape} sur 7` : surtitre || meta?.textes.kicker || 'ERM'}</span>
      <h1>{titre}</h1>
      {children && <p className="lead">{children}</p>}
    </header>
  )
}

export function Tuile({ libelle, valeur, note, icone: Icone, ton }) {
  return (
    <div className={`tuile reveal${ton ? ` tuile--${ton}` : ''}`}>
      <div className="tuile-tete">
        <div className="tuile-libelle">{libelle}</div>
        {Icone && <Icone size={18} aria-hidden="true" className="tuile-icone" />}
      </div>
      <div className="tuile-valeur">{valeur}</div>
      {note && <div className="tuile-note">{note}</div>}
    </div>
  )
}

export function Zone({ zone, criticite }) {
  const z = ZONES[zone]
  return (
    <span className={`pastille ${z.classe}`} title={z.libelle}>
      <span aria-hidden="true">{z.icone}</span> {criticite ?? z.libelle}
    </span>
  )
}

const STATUTS = { vert: ['✓', 'Conforme', 'z-ok'], orange: ['!', 'Alerte', 'z-warn'], rouge: ['✕', 'Limite franchie', 'z-crit'] }
export function Statut({ statut, compact = false }) {
  const [i, l, c] = STATUTS[statut]
  return <span className={`pastille ${c}`} title={l} aria-label={compact ? l : undefined}><span aria-hidden="true">{i}</span>{compact ? '' : ` ${l}`}</span>
}

export function Carte({ titre, children, className = '' }) {
  return (
    <section className={`carte reveal ${className}`}>
      {titre && <h2 className="carte-titre">{titre}</h2>}
      {children}
    </section>
  )
}

/** Tableau générique : colonnes [{cle, libelle, type}] envoyées par l'API. */
export function Tableau({ colonnes, lignes, formater }) {
  return (
    <table className="tableau">
      <thead><tr>{colonnes.map((c) => <th key={c.cle} className={c.type ? 'num' : undefined}>{c.libelle}</th>)}</tr></thead>
      <tbody>
        {lignes.map((l, k) => (
          <tr key={k}>{colonnes.map((c) => (
            <td key={c.cle} className={`${c.type ? 'num' : ''}${c.type === 'ecart' && l[c.cle] < -0.1 ? ' neg' : ''}`}>{formater(l[c.cle], c.type)}</td>
          ))}</tr>
        ))}
      </tbody>
    </table>
  )
}

/** Mise en garde sur la date des données (Belife Vie : états 2018). */
export function Avertissement() {
  const { meta } = usePerimetre()
  if (!meta?.avertissement) return null
  return <p className="notice notice--date"><strong>Données {meta.exercice}.</strong> {meta.avertissement}</p>
}
