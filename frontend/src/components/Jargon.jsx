import { useEffect, useRef, useState } from 'react'
import { useT } from '../preferences.jsx'

// Glossaire : sigles et termes techniques expliqués au survol (ou au focus clavier).
// Chaque entrée : formes reconnues dans le texte (français puis anglais) et définition en français,
// traduite par le dictionnaire en.js.
const TERMES = [
  { formes: ['BSCR'], def: 'SCR de base : besoin en capital avant le risque opérationnel, après diversification entre modules.' },
  { formes: ['SCR'], def: "Solvency Capital Requirement : capital nécessaire pour absorber une perte d'une probabilité de 1 sur 200 à un an (VaR à 99,5 %)." },
  { formes: ['RORAC'], def: 'Return On Risk-Adjusted Capital : résultat net divisé par le capital consommé (SCR). Mesure la rentabilité ajustée au risque.' },
  { formes: ['VaR'], def: 'Value at Risk : perte maximale qui ne sera dépassée qu’avec une probabilité donnée (ici 0,5 % sur un an).' },
  { formes: ['ORSA'], def: 'Own Risk and Solvency Assessment : évaluation interne, par la compagnie, de ses risques et de son besoin de solvabilité.' },
  { formes: ['PREC', 'UPR'], def: 'Provision pour risques en cours : part des primes encaissées qui couvre la période restant à courir des contrats.' },
  { formes: ['PSAP', 'SAP', 'OCR'], def: 'Provision pour sinistres à payer : sinistres survenus mais pas encore réglés.' },
  { formes: ['PGG', 'GMR'], def: 'Provision globale de gestion : couvre les frais futurs de gestion des contrats non couverts par les chargements.' },
  { formes: ['PM', 'MR'], def: 'Provisions mathématiques : valeur des engagements de la compagnie envers les assurés vie (épargne et capitaux à verser).' },
  { formes: ['CIMA'], def: 'Conférence interafricaine des marchés d’assurances : régulateur des assurances de 14 pays d’Afrique, dont le Cameroun.' },
  { formes: ['CRCA'], def: 'Commission régionale de contrôle des assurances : organe de contrôle de la CIMA (inspections, injonctions, sanctions).' },
  { formes: ['DNA'], def: 'Direction nationale des assurances (ministère des Finances du Cameroun) : agréments et contrôle national.' },
  { formes: ['KRI'], def: 'Key Risk Indicator : indicateur d’alerte qui signale la hausse d’un risque avant qu’il ne se réalise.' },
  { formes: ['KPI'], def: 'Key Performance Indicator : indicateur de performance lié à un objectif stratégique.' },
  { formes: ['COSO'], def: 'Référentiel de contrôle interne et de gestion des risques (COSO ERM) : objectifs × composantes × niveaux de l’organisation.' },
  { formes: ['ALM'], def: 'Asset-Liability Management : gestion actif-passif, qui adosse les placements aux engagements (durées, taux, liquidité).' },
  { formes: ['LBC/FT', 'AML/CFT'], def: 'Lutte contre le blanchiment de capitaux et le financement du terrorisme.' },
  { formes: ['MNS'], def: 'Mandataires non-salariés : intermédiaires (souvent des microfinances) qui vendent des contrats pour la compagnie.' },
  { formes: ['OHADA'], def: 'Organisation pour l’harmonisation en Afrique du droit des affaires : droit des sociétés (capitaux propres, assemblées).' },
  { formes: ['BEAC'], def: 'Banque des États de l’Afrique centrale : fixe les taux directeurs de la zone CEMAC.' },
  { formes: ['CEMAC'], def: 'Communauté économique et monétaire de l’Afrique centrale (six pays, monnaie : franc CFA).' },
  { formes: ['NPS'], def: 'Net Promoter Score : part de clients prêts à recommander la compagnie moins la part de détracteurs.' },
  { formes: ['PCA', 'BCP', 'BCM'], def: 'Plan de continuité d’activité : solutions de secours testées pour maintenir les activités critiques après un sinistre.' },
  { formes: ['ISAP 6'], def: 'Norme actuarielle internationale sur le rôle de l’actuaire dans la gestion des risques (ERM).' },
  { formes: ['S/P'], def: 'Ratio sinistres sur primes : part des primes consommée par les sinistres.' },
  { formes: ['ERM'], def: 'Enterprise Risk Management : démarche globale d’identification, d’évaluation et de maîtrise des risques de l’entreprise.' },
]

const echapper = (s) => s.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&')
const INDEX = new Map(TERMES.flatMap((e) => e.formes.map((f) => [f, e])))
// Formes les plus longues d'abord (BSCR avant SCR) ; mots entiers, sigles en majuscules.
const MOTIF = new RegExp(`(?<![\\w/])(${[...INDEX.keys()].sort((a, b) => b.length - a.length).map(echapper).join('|')})(?![\\w/])`, 'g')

/**
 * Entoure les sigles connus d'une infobulle (première occurrence de chaque sigle dans le texte).
 * Les autres valeurs (nombres, éléments React) sont rendues telles quelles.
 */
export function J({ children }) {
  const t = useT()
  if (typeof children !== 'string') return children ?? null
  const vus = new Set()
  const morceaux = []
  let dernier = 0
  for (const m of children.matchAll(MOTIF)) {
    const e = INDEX.get(m[1])
    if (vus.has(e)) continue
    vus.add(e)
    morceaux.push(children.slice(dernier, m.index))
    morceaux.push(<abbr key={m.index} className="terme" tabIndex={0} data-def={t(e.def)}>{m[1]}</abbr>)
    dernier = m.index + m[1].length
  }
  if (!morceaux.length) return children
  morceaux.push(children.slice(dernier))
  return <>{morceaux}</>
}

/**
 * Infobulle unique, en position fixe (non coupée par les cartes qui défilent), alimentée par
 * délégation d'événements sur tous les éléments .terme de la page.
 */
export function BulleJargon() {
  const [bulle, setBulle] = useState(null)
  const cible = useRef(null)
  useEffect(() => {
    const montrer = (e) => {
      const el = e.target.closest?.('.terme')
      if (!el) return
      cible.current = el
      const r = el.getBoundingClientRect()
      const largeur = Math.min(320, window.innerWidth - 24)
      const gauche = Math.max(12, Math.min(r.left + r.width / 2 - largeur / 2, window.innerWidth - largeur - 12))
      const dessous = r.top < 140
      setBulle({ texte: el.dataset.def, terme: el.textContent, gauche, largeur, haut: dessous ? r.bottom + 8 : r.top - 8, dessous })
    }
    const cacher = (e) => {
      const el = e.target.closest?.('.terme')
      if (el && el === cible.current && !el.contains(e.relatedTarget)) { cible.current = null; setBulle(null) }
    }
    const fermer = () => { cible.current = null; setBulle(null) }
    const echap = (e) => e.key === 'Escape' && fermer()
    document.addEventListener('mouseover', montrer)
    document.addEventListener('focusin', montrer)
    document.addEventListener('mouseout', cacher)
    document.addEventListener('focusout', cacher)
    document.addEventListener('keydown', echap)
    window.addEventListener('scroll', fermer, true)
    return () => {
      document.removeEventListener('mouseover', montrer)
      document.removeEventListener('focusin', montrer)
      document.removeEventListener('mouseout', cacher)
      document.removeEventListener('focusout', cacher)
      document.removeEventListener('keydown', echap)
      window.removeEventListener('scroll', fermer, true)
    }
  }, [])
  if (!bulle) return null
  return (
    <div role="tooltip" className={`bulle-jargon${bulle.dessous ? ' bulle-jargon--dessous' : ''}`}
      style={{ left: bulle.gauche, top: bulle.haut, width: bulle.largeur }}>
      <strong>{bulle.terme}</strong> {bulle.texte}
    </div>
  )
}
