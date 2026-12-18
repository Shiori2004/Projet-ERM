import { Link } from 'react-router-dom'
import { Activity, ArrowRight, Banknote, ChartPie, Landmark, ShieldCheck, TrendingUp, Trophy } from 'lucide-react'
import { formater, useApi } from '../api.js'
import { Avertissement, Carte, Chargement, Statut, Tuile } from '../components/ui.jsx'
import ComparaisonVie from '../components/ComparaisonVie.jsx'
import { ETAPES } from '../etapes.js'
import { LOGOS, logoEnspy } from '../marque.js'
import { usePerimetre } from '../perimetre.jsx'

const Fleche = () => <ArrowRight size={16} aria-hidden="true" />
const TONS = ['', 'ciel', 'or', 'rouge', 'ciel', 'vert', 'encre']
const ICONES = { croissance: TrendingUp, resultat: Banknote, provisions: Landmark, solvabilite: ShieldCheck, couverture: ChartPie, marche: Trophy }

function Hero({ exercice }) {
  const { meta, compagnie } = usePerimetre()
  const t = meta?.textes
  return (
    <section className="hero">
      <div className="container hero-inner">
        <div className="hero-texte">
          <span className="kicker">Enterprise Risk Management · {exercice ? `Données ${exercice}` : 'Chargement'}</span>
          <h1>{t?.hero_titre || 'Gestion des risques'}</h1>
          <p>{t?.hero_texte}</p>
          <div className="hero-actions">
            <Link to="/contexte" className="btn btn--light">Parcourir la démarche <Fleche /></Link>
            <Link to="/risques-nets" className="btn btn--outline-light">Voir la carte des risques</Link>
          </div>
        </div>
        <div className="hero-logos" aria-hidden="true">
          <div className="hero-logo"><img src={LOGOS[compagnie]} alt="" /></div>
          <div className="hero-logo hero-logo--rond"><img src={logoEnspy} alt="" /></div>
        </div>
      </div>
    </section>
  )
}

export default function Synthese() {
  const etat = useApi('synthese')
  const { meta } = usePerimetre()
  return (
    <>
      <Hero exercice={etat.donnees?.exercice} />
      <div className="container page page--accueil">
        <Avertissement />
        <Chargement etat={etat}>
          {(s) => {
            const k = s.chiffres_cles
            return (
              <>
                <section>
                  <h2 className="section-title reveal">{meta?.textes.chiffres_titre || 'Chiffres clés'}</h2>
                  <p className="section-intro reveal">{meta?.textes.chiffres_intro}</p>
                  <div className="tuiles">
                    {s.chiffres_cles.map((k) => (
                      <Tuile key={k.libelle} icone={ICONES[k.icone]} ton={k.ton} libelle={k.libelle} valeur={formater(k.valeur, k.format)} note={k.note} />
                    ))}
                  </div>
                </section>

                <div className="grille-2 section">
                  <Carte titre="Profil de risque">
                    <div className="profil">
                      {[['appetence', 'Appétence', 'z-ok'], ['tolerance', 'Tolérance', 'z-warn'], ['hors_tolerance', 'Hors tolérance', 'z-crit']].map(([z, l, c]) => (
                        <div key={z} className={`profil-ligne ${c}`}>
                          <span className="profil-lib">{l}</span>
                          <span className="profil-val"><small>brut</small> {s.risques.zones_brutes[z]}</span>
                          <ArrowRight size={14} aria-hidden="true" />
                          <span className="profil-val"><small>net</small> <strong>{s.risques.zones_nettes[z]}</strong></span>
                        </div>
                      ))}
                    </div>
                    <p>{s.risques.nombre} risques identifiés, dont {s.risques.prioritaires} prioritaires (criticité brute ≥ 12). Les
                      contrôles réduisent la criticité moyenne de {s.risques.baisse_moyenne_pct.toString().replace('.', ',')} %.</p>
                    <Link to="/risques-nets" className="link-arrow">Voir la comparaison brut / net <Fleche /></Link>
                  </Carte>
                  <Carte titre="Indicateurs (KPI et KRI)">
                    <div className="statuts">
                      <span><Statut statut="vert" /> <strong>{s.indicateurs.vert}</strong></span>
                      <span><Statut statut="orange" /> <strong>{s.indicateurs.orange}</strong></span>
                      <span><Statut statut="rouge" /> <strong>{s.indicateurs.rouge}</strong></span>
                    </div>
                    <h3 className="sous-titre"><Activity size={16} aria-hidden="true" /> Limites franchies</h3>
                    <ul className="liste-alertes">
                      {s.alertes.map((a) => <li key={a.code}><strong>{a.code}</strong> {a.nom}</li>)}
                    </ul>
                    <Link to="/indicateurs" className="link-arrow">Voir tous les KPI et KRI <Fleche /></Link>
                  </Carte>
                </div>
                {s.perimetre.comparable_vie && <section className="section"><ComparaisonVie /></section>}
              </>
            )
          }}
        </Chargement>

        <section className="section">
          <h2 className="section-title reveal">Les sept étapes de la démarche</h2>
          <p className="section-intro reveal">Chaque étape a sa page, alimentée par l'API Flask. Cliquez sur une carte pour l'ouvrir.</p>
          <div className="modules">
            {ETAPES.map((e, i) => (
              <Link key={e.to} to={e.to} className={`module reveal${TONS[i] ? ` module--${TONS[i]}` : ''}`}>
                <span className="module-meta">Étape {e.n}</span>
                <h3>{e.titre}</h3>
                <p>{e.resume}</p>
                <div className="module-foot"><span className="link-arrow">Ouvrir <Fleche /></span></div>
              </Link>
            ))}
            <Link to="/finances" className="module module--encre reveal">
              <span className="module-meta">Annexe</span>
              <h3>Données financières</h3>
              <p>Séries CIMA : solvabilité, primes, provisions, actifs admis et compte de résultat.</p>
              <div className="module-foot"><span className="link-arrow">Ouvrir <Fleche /></span></div>
            </Link>
          </div>
        </section>

        <section className="section band reveal">
          <div>
            <h2 className="section-title">Une méthode lisible</h2>
            <p>
              Criticité = probabilité × impact, sur des échelles de 1 à 5, identiques pour SanlamAllianz et Belife. Les zones
              d'appétence, de tolérance et hors tolérance guident les décisions ; chaque risque cite la donnée factuelle qui
              justifie sa notation.
            </p>
          </div>
          <div className="band-side">
            <div className="status-list">
              <span className="pastille z-ok">✓ Appétence 1 à 6</span>
              <span className="pastille z-warn">! Tolérance 8 à 12</span>
              <span className="pastille z-crit">✕ Hors tolérance 15 à 25</span>
            </div>
            <Link to="/sources" className="btn btn--secondary">Consulter les sources <Fleche /></Link>
          </div>
        </section>
      </div>
    </>
  )
}
