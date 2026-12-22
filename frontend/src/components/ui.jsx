import { useEffect, useRef, useState } from 'react'
import { ZONES } from '../api.js'
import { usePerimetre } from '../perimetre.jsx'
import { locale, useT } from '../preferences.jsx'
import { J } from './Jargon.jsx'

export function Chargement({ etat, children }) {
  const t = useT()
  if (etat.chargement) {
    return (
      <div className="chargement" aria-busy="true" aria-label={t('Chargement')}>
        <div className="skeleton" style={{ height: 22, width: '40%' }} />
        <div className="skeleton" style={{ height: 120 }} />
      </div>
    )
  }
  if (etat.erreur) {
    return (
      <p className="notice notice--error">
        <strong>{t("Impossible de joindre l'API Flask")}</strong> ({etat.erreur}). {t('Lancez')} <code>python backend/app.py</code>.
      </p>
    )
  }
  return children(etat.donnees)
}

export function EnTete({ etape, titre, surtitre, children }) {
  const { meta } = usePerimetre()
  const t = useT()
  const nom = meta?.nom
  return (
    <header className="page-head">
      <span className="kicker">{etape ? `${nom ? `${nom} · ` : ''}${t('Étape {n} sur 7', { n: etape })}` : surtitre || meta?.textes.kicker || 'ERM'}</span>
      <h1>{titre}</h1>
      {children && <p className="lead"><J>{children}</J></p>}
    </header>
  )
}

export function Tuile({ libelle, valeur, note, icone: Icone, ton }) {
  return (
    <div className={`tuile reveal${ton ? ` tuile--${ton}` : ''}`}>
      <div className="tuile-tete">
        <div className="tuile-libelle"><J>{libelle}</J></div>
        {Icone && <Icone size={18} aria-hidden="true" className="tuile-icone" />}
      </div>
      <div className="tuile-valeur"><Compteur valeur={valeur} /></div>
      {note && <div className="tuile-note"><J>{note}</J></div>}
    </div>
  )
}

export function Zone({ zone, criticite }) {
  const t = useT()
  const z = ZONES[zone]
  return (
    <span className={`pastille ${z.classe}`} title={t(z.libelle)}>
      <span aria-hidden="true">{z.icone}</span> {criticite ?? t(z.libelle)}
    </span>
  )
}

const STATUTS = { vert: ['✓', 'Conforme', 'z-ok'], orange: ['!', 'Alerte', 'z-warn'], rouge: ['✕', 'Limite franchie', 'z-crit'], a_mesurer: ['?', 'À mesurer', 'z-neutre'] }
export function Statut({ statut, compact = false }) {
  const t = useT()
  const [i, l0, c] = STATUTS[statut]
  const l = t(l0)
  return <span className={`pastille ${c}`} title={l} aria-label={compact ? l : undefined}><span aria-hidden="true">{i}</span>{compact ? '' : ` ${l}`}</span>
}

export function Carte({ titre, children, className = '' }) {
  return (
    <section className={`carte reveal ${className}`}>
      {titre && <h2 className="carte-titre"><J>{titre}</J></h2>}
      {children}
    </section>
  )
}

/** Tableau générique : colonnes [{cle, libelle, type}] envoyées par l'API. */
export function Tableau({ colonnes, lignes, formater }) {
  return (
    <table className="tableau">
      <thead><tr>{colonnes.map((c) => <th key={c.cle} className={c.type ? 'num' : undefined}><J>{c.libelle}</J></th>)}</tr></thead>
      <tbody>
        {lignes.map((l, k) => (
          <tr key={k}>{colonnes.map((c) => (
            <td key={c.cle} className={`${c.type ? 'num' : ''}${c.type === 'ecart' && l[c.cle] < -0.1 ? ' neg' : ''}`}><J>{formater(l[c.cle], c.type)}</J></td>
          ))}</tr>
        ))}
      </tbody>
    </table>
  )
}

/** Mise en garde sur la date des données (Belife Vie : états 2018). */
export function Avertissement() {
  const { meta } = usePerimetre()
  const t = useT()
  if (!meta?.avertissement) return null
  return <p className="notice notice--date"><strong>{t('Données {annee}.', { annee: meta.exercice })}</strong> {meta.avertissement}</p>
}

const NOMBRE = /-?\d{1,3}(?:[ \u00a0\u202f,]\d{3})*(?:[.,]\d+)?|-?\d+(?:[.,]\d+)?/

/**
 * Valeur d'une tuile : le premier nombre du texte défile de 0 à sa valeur à la première apparition
 * (le reste du texte, unité comprise, ne bouge pas). Sans animation si l'utilisateur la refuse.
 */
export function Compteur({ valeur, duree = 900 }) {
  const ref = useRef(null)
  const [texte, setTexte] = useState(valeur)
  useEffect(() => {
    setTexte(valeur)
    if (typeof valeur !== 'string' && typeof valeur !== 'number') return undefined
    const brut = String(valeur)
    const m = brut.match(NOMBRE)
    if (!m || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return undefined
    // Séparateur décimal : virgule en français, point en anglais (les espaces et virgules anglaises groupent les milliers).
    const en = locale().startsWith('en')
    const dec = en ? '.' : ','
    const partie = m[0]
    const decimales = partie.includes(dec) ? partie.split(dec).pop().length : 0
    const cible = Number(partie.replace(en ? /[\s,]/g : /[\s.]/g, '').replace(',', '.'))
    if (!Number.isFinite(cible) || cible === 0) return undefined
    const fmt = new Intl.NumberFormat(locale(), { minimumFractionDigits: decimales, maximumFractionDigits: decimales, useGrouping: /[\s,\u00a0\u202f]\d{3}/.test(partie) })
    let raf = 0
    let depart = 0
    const pas = (temps) => {
      if (!depart) depart = temps
      const x = Math.min(1, (temps - depart) / duree)
      const e = 1 - (1 - x) ** 3
      setTexte(brut.replace(partie, fmt.format(cible * e)))
      if (x < 1) raf = requestAnimationFrame(pas)
    }
    const el = ref.current
    const obs = new IntersectionObserver(([entree]) => {
      if (entree.isIntersecting) { obs.disconnect(); raf = requestAnimationFrame(pas) }
    }, { threshold: 0.3 })
    if (el) { setTexte(brut.replace(partie, fmt.format(0))); obs.observe(el) }
    return () => { obs.disconnect(); cancelAnimationFrame(raf) }
  }, [valeur, duree])
  return <span ref={ref}>{texte}</span>
}
