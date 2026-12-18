import { useEffect, useState } from 'react'
import { Link, NavLink, Route, Routes, useLocation } from 'react-router-dom'
import { ArrowLeft, ArrowRight, Moon, Sun } from 'lucide-react'
import Synthese from './pages/Synthese.jsx'
import Contexte from './pages/Contexte.jsx'
import Registre from './pages/Registre.jsx'
import RisquesBruts from './pages/RisquesBruts.jsx'
import Strategies from './pages/Strategies.jsx'
import Indicateurs from './pages/Indicateurs.jsx'
import RisquesNets from './pages/RisquesNets.jsx'
import Gouvernance from './pages/Gouvernance.jsx'
import Finances from './pages/Finances.jsx'
import Sources from './pages/Sources.jsx'
import Capital from './pages/Capital.jsx'
import Comparaison from './pages/Comparaison.jsx'
import { ETAPES } from './etapes.js'
import { LOGOS, logoBelife, logoEnspy, logoSanlamAllianz } from './marque.js'
import { SelecteurPerimetre, usePerimetre } from './perimetre.jsx'
import { Avertissement } from './components/ui.jsx'
import { BulleJargon } from './components/Jargon.jsx'
import { usePreferences, useT } from './preferences.jsx'

const NAV = [
  { to: '/', label: 'Synthèse' },
  { to: '/contexte', label: 'Démarche ERM', inclut: ETAPES.map((e) => e.to) },
  { to: '/capital', label: 'Capital' },
  { to: '/comparaison', label: 'Comparaison' },
  { to: '/finances', label: 'Finances' },
  { to: '/sources', label: 'Sources' },
]

function useReveal(pathname) {
  // Chaque élément .reveal apparaît une seule fois, à sa première entrée à l'écran.
  useEffect(() => {
    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add('active'); obs.unobserve(e.target) }
      })
    }, { threshold: 0.08 })
    // À chaque changement du DOM, on relève les éléments .reveal pas encore suivis (React peut réutiliser
    // un nœud existant : se fier aux seuls nœuds ajoutés en oublie).
    const suivis = new WeakSet()
    const surveiller = () => {
      document.querySelectorAll('.reveal:not(.active)').forEach((el) => {
        if (!suivis.has(el)) { suivis.add(el); observer.observe(el) }
      })
    }
    surveiller()
    const mutations = new MutationObserver(surveiller)
    mutations.observe(document.body, { childList: true, subtree: true })
    return () => { observer.disconnect(); mutations.disconnect() }
  }, [])
  useEffect(() => { window.scrollTo(0, 0) }, [pathname])
}

/** Barre des 7 étapes, affichée sur les pages de la démarche. */
function BarreEtapes({ pathname }) {
  const t = useT()
  const courant = ETAPES.findIndex((e) => e.to === pathname)
  if (courant < 0) return null
  return (
    <nav className="etapes-barre" aria-label={t('Étapes de la démarche ERM')}>
      <ol className="container etapes">
        {ETAPES.map((e, k) => (
          <li key={e.to}>
            <Link to={e.to} className="etape-lien" aria-current={k === courant ? 'step' : undefined} data-fait={k < courant || undefined}>
              <span className="etape-num">{e.n}</span>
              <span className="etape-texte">{t(e.court)}</span>
            </Link>
          </li>
        ))}
      </ol>
    </nav>
  )
}

/** Liens « étape précédente / suivante » en bas des pages de la démarche. */
function Suite({ pathname }) {
  const t = useT()
  const k = ETAPES.findIndex((e) => e.to === pathname)
  if (k < 0) return null
  const prec = ETAPES[k - 1]
  const suiv = ETAPES[k + 1]
  return (
    <div className="container">
      <div className="suite">
        {prec ? (
          <Link to={prec.to} className="suite-lien">
            <ArrowLeft size={18} aria-hidden="true" className="fleche" />
            <span><span>{t('Étape {n}', { n: prec.n })}</span><strong>{t(prec.titre)}</strong></span>
          </Link>
        ) : <Link to="/" className="suite-lien"><ArrowLeft size={18} aria-hidden="true" className="fleche" /><span><span>{t('Retour')}</span><strong>{t('Synthèse')}</strong></span></Link>}
        {suiv ? (
          <Link to={suiv.to} className="suite-lien suite-lien--droite">
            <span><span>{t('Étape {n}', { n: suiv.n })}</span><strong>{t(suiv.titre)}</strong></span>
            <ArrowRight size={18} aria-hidden="true" className="fleche" />
          </Link>
        ) : <Link to="/finances" className="suite-lien suite-lien--droite"><span><span>{t('Annexe')}</span><strong>{t('Données financières')}</strong></span><ArrowRight size={18} aria-hidden="true" className="fleche" /></Link>}
      </div>
    </div>
  )
}

/** Langue (FR / EN) et mode nuit. */
function Reglages() {
  const { demandee: langue, setLangue, theme, basculerTheme, t } = usePreferences()
  const sombre = theme === 'sombre'
  return (
    <div className="reglages">
      <div className="selecteur-groupe" role="group" aria-label={t('Langue')}>
        {[['fr', 'FR', 'Français'], ['en', 'EN', 'English']].map(([code, court, nom]) => (
          <button key={code} type="button" className="selecteur-btn" lang={code} aria-pressed={langue === code} title={nom} onClick={() => setLangue(code)}>{court}</button>
        ))}
      </div>
      <button type="button" className="bouton-theme" onClick={basculerTheme} aria-pressed={sombre}
        aria-label={sombre ? t('Passer en mode clair') : t('Passer en mode nuit')} title={sombre ? t('Mode clair') : t('Mode nuit')}>
        <span className="bouton-theme-icone" key={theme}>{sombre ? <Sun size={17} aria-hidden="true" /> : <Moon size={17} aria-hidden="true" />}</span>
        <span className="bouton-theme-texte">{sombre ? t('Mode clair') : t('Mode nuit')}</span>
      </button>
    </div>
  )
}

export default function App() {
  const { pathname } = useLocation()
  const [menuOuvert, setMenuOuvert] = useState(false)
  const [routeMenu, setRouteMenu] = useState(pathname)
  if (routeMenu !== pathname) { setRouteMenu(pathname); setMenuOuvert(false) }
  useReveal(pathname)
  const { compagnie, perimetre, meta } = usePerimetre()
  const t = useT()

  return (
    <div className="site" data-compagnie={compagnie}>
      <header className="site-header">
        <div className="filet" aria-hidden="true" />
        <div className="site-header-inner">
          <Link to="/" className="brand" aria-label={t('Tableau de bord ERM — retour à la synthèse')}>
            <img src={LOGOS[compagnie]} alt="" className="brand-logo" />
            <span className="brand-text">
              <span className="brand-title">{t('Tableau de bord ERM')}</span>
              <span className="brand-sub">{meta?.textes.marque || '\u00a0'}</span>
            </span>
          </Link>

          <button type="button" className="nav-toggle" aria-expanded={menuOuvert} aria-controls="site-nav" onClick={() => setMenuOuvert((v) => !v)}>
            {menuOuvert ? t('Fermer') : t('Menu')}
          </button>

          <nav id="site-nav" className={`site-nav${menuOuvert ? ' is-open' : ''}`} aria-label={t('Navigation principale')}>
            {NAV.map((item) => (
              <NavLink key={item.to} to={item.to} end={item.to === '/'}
                className={({ isActive }) => (isActive || item.inclut?.includes(pathname) ? 'active' : '')}>
                {t(item.label)}
              </NavLink>
            ))}
          </nav>

          <div className="header-partner">
            <img src={logoEnspy} alt={t('École nationale supérieure polytechnique de Yaoundé')} />
          </div>
        </div>
        <div className="barre-perimetre">
          <div className="container barre-perimetre-inner">
            <span className="barre-perimetre-libelle">{t('Compagnie analysée')}</span>
            <SelecteurPerimetre />
            <Reglages />
          </div>
        </div>
        <BarreEtapes pathname={pathname} />
      </header>

      <main className="site-main">
        {pathname !== '/' && pathname !== '/comparaison' && <div className="container bandeau-date"><Avertissement /></div>}
        <div className="transition-page" key={`${pathname}|${perimetre}`}>
        <Routes>
          <Route path="/" element={<Synthese />} />
          <Route path="/contexte" element={<div className="container page"><Contexte /></div>} />
          <Route path="/registre" element={<div className="container page"><Registre /></div>} />
          <Route path="/risques-bruts" element={<div className="container page"><RisquesBruts /></div>} />
          <Route path="/strategies" element={<div className="container page"><Strategies /></div>} />
          <Route path="/indicateurs" element={<div className="container page"><Indicateurs /></div>} />
          <Route path="/risques-nets" element={<div className="container page"><RisquesNets /></div>} />
          <Route path="/gouvernance" element={<div className="container page"><Gouvernance /></div>} />
          <Route path="/capital" element={<div className="container page"><Capital /></div>} />
          <Route path="/comparaison" element={<div className="container page"><Comparaison /></div>} />
          <Route path="/finances" element={<div className="container page"><Finances /></div>} />
          <Route path="/sources" element={<div className="container page"><Sources /></div>} />
        </Routes>
        </div>
        <Suite pathname={pathname} />
      </main>

      <BulleJargon />

      <footer className="site-footer">
        <div className="container">
          <div className="footer-grid">
            <div>
              <h2 className="footer-title">{t('Réalisation')}</h2>
              <div className="footer-logos">
                <img src={logoEnspy} alt="ENSPY" />
                <img src={logoSanlamAllianz} alt="SanlamAllianz" className="logo-large" />
                <img src={logoBelife} alt="Belife Insurance" className="logo-large" />
              </div>
              <p className="footer-texte">{t('Projet du cours Mesure et gestion des risques (5-IFA1), École nationale supérieure polytechnique de Yaoundé.')}</p>
            </div>
            <div>
              <h2 className="footer-title">{t('Démarche ERM')}</h2>
              <ul className="footer-links">
                {ETAPES.map((e) => <li key={e.to}><Link to={e.to}>{e.n}. {t(e.titre)}</Link></li>)}
              </ul>
            </div>
            <div>
              <h2 className="footer-title">{t('Ressources')}</h2>
              <ul className="footer-links">
                <li><Link to="/">{t('Synthèse')}</Link></li>
                <li><Link to="/capital">{t('Capital et stress tests')}</Link></li>
                <li><Link to="/comparaison">{t('Comparaison des assureurs vie')}</Link></li>
                <li><Link to="/finances">{t('Données financières')}</Link></li>
                <li><Link to="/sources">{t('Sources et actualités')}</Link></li>
              </ul>
            </div>
            <div>
              <h2 className="footer-title">{t('Périmètre')}</h2>
              <p className="footer-texte">
                {(meta?.textes.pied || '').split('\n').map((l, k) => (k === 0 ? <strong key={k}>{l}</strong> : <span key={k}><br />{l}</span>))}
              </p>
            </div>
          </div>
          <div className="footer-bottom">
            <p>© 2026 Projet ERM · ENSPY, 5-IFA1</p>
            <p>{t('Données : états CIMA et dossiers annuels des compagnies. Travail académique, sans lien officiel avec les sociétés.')}</p>
          </div>
        </div>
      </footer>
    </div>
  )
}
