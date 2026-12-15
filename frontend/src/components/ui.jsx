import { ZONES } from '../api.js'

export function Chargement({ etat, children }) {
  if (etat.chargement) return <p className="muted">Chargement…</p>
  if (etat.erreur) return <p className="erreur">Impossible de joindre l'API Flask ({etat.erreur}). Lancez <code>python backend/app.py</code>.</p>
  return children(etat.donnees)
}

export function EnTete({ etape, titre, children }) {
  return (
    <header className="entete">
      {etape && <span className="etape">Étape {etape}</span>}
      <h1>{titre}</h1>
      {children && <p className="intro">{children}</p>}
    </header>
  )
}

export function Tuile({ libelle, valeur, note }) {
  return (
    <div className="tuile">
      <div className="tuile-libelle">{libelle}</div>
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
export function Statut({ statut }) {
  const [i, l, c] = STATUTS[statut]
  return <span className={`pastille ${c}`}><span aria-hidden="true">{i}</span> {l}</span>
}

export function Carte({ titre, children, className = '' }) {
  return (
    <section className={`carte ${className}`}>
      {titre && <h2>{titre}</h2>}
      {children}
    </section>
  )
}
