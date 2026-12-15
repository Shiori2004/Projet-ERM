import { ZONES } from '../api.js'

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
  return (
    <header className="page-head">
      <span className="kicker">{etape ? `Étape ${etape} sur 7` : surtitre || 'SanlamAllianz Vie · ERM'}</span>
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
export function Statut({ statut }) {
  const [i, l, c] = STATUTS[statut]
  return <span className={`pastille ${c}`}><span aria-hidden="true">{i}</span> {l}</span>
}

export function Carte({ titre, children, className = '' }) {
  return (
    <section className={`carte reveal ${className}`}>
      {titre && <h2 className="carte-titre">{titre}</h2>}
      {children}
    </section>
  )
}
