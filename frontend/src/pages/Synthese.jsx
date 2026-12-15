import { Link } from 'react-router-dom'
import { Activity, ArrowRight, Banknote, ChartPie, Landmark, ShieldCheck, TrendingUp, Trophy } from 'lucide-react'
import { mds, pct, useApi } from '../api.js'
import { Carte, Chargement, Statut, Tuile } from '../components/ui.jsx'
import { ETAPES } from '../etapes.js'
import { logoEnspy, logoSanlamAllianz } from '../marque.js'

const Fleche = () => <ArrowRight size={16} aria-hidden="true" />
const TONS = ['', 'ciel', 'or', 'rouge', 'ciel', 'vert', 'encre']

function Hero({ exercice }) {
  return (
    <section className="hero">
      <div className="container hero-inner">
        <div className="hero-texte">
          <span className="kicker">Enterprise Risk Management · Exercice {exercice}</span>
          <h1>Gestion des risques de SanlamAllianz Vie Cameroun</h1>
          <p>
            Contexte, registre des risques, cartes brute et nette, stratégies de maîtrise, KPI et KRI calculés à partir
            des états CIMA, et gouvernance : la démarche complète, étape par étape.
          </p>
          <div className="hero-actions">
            <Link to="/contexte" className="btn btn--light">Parcourir la démarche <Fleche /></Link>
            <Link to="/risques-nets" className="btn btn--outline-light">Voir la carte des risques</Link>
          </div>
        </div>
        <div className="hero-logos" aria-hidden="true">
          <div className="hero-logo"><img src={logoSanlamAllianz} alt="" /></div>
          <div className="hero-logo hero-logo--rond"><img src={logoEnspy} alt="" /></div>
        </div>
      </div>
    </section>
  )
}

export default function Synthese() {
  const etat = useApi('synthese')
  return (
    <>
      <Hero exercice={etat.donnees?.exercice ?? 2025} />
      <div className="container page page--accueil">
        <Chargement etat={etat}>
          {(s) => {
            const k = s.chiffres_cles
            return (
              <>
                <section>
                  <h2 className="section-title reveal">Chiffres clés 2025</h2>
                  <p className="section-intro reveal">Issus des états CIMA et des rapports du dossier annuel 2025 (montants en FCFA).</p>
                  <div className="tuiles">
                    <Tuile icone={TrendingUp} libelle="Chiffre d'affaires" valeur={mds(k.chiffre_affaires)} note={`+${pct(k.croissance_ca)} vs 2024`} />
                    <Tuile icone={Banknote} libelle="Résultat net" valeur={mds(k.resultat_net)} note="dont ≈ 0,9 Md non récurrent" />
                    <Tuile icone={Landmark} libelle="Provisions mathématiques" valeur={mds(k.provisions_mathematiques)} />
                    <Tuile icone={ShieldCheck} ton="vert" libelle="Marge de solvabilité" valeur={pct(k.taux_solvabilite, 0)} note="minimum CIMA : 100 %" />
                    <Tuile icone={ChartPie} ton="vert" libelle="Couverture des engagements" valeur={pct(k.taux_couverture, 0)} note="minimum CIMA : 100 %" />
                    <Tuile icone={Trophy} libelle="Part de marché vie" valeur={pct(k.part_de_marche, 0)} note="1er sur 10 compagnies" />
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
              <p>Séries CIMA 2012-2025 : solvabilité, primes, provisions, actifs admis et compte de résultat.</p>
              <div className="module-foot"><span className="link-arrow">Ouvrir <Fleche /></span></div>
            </Link>
          </div>
        </section>

        <section className="section band reveal">
          <div>
            <h2 className="section-title">Une méthode lisible</h2>
            <p>
              Criticité = probabilité × impact, sur des échelles de 1 à 5. Les zones d'appétence, de tolérance et hors
              tolérance guident les décisions ; chaque risque cite la donnée factuelle 2025 qui justifie sa notation.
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
