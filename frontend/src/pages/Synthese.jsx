import { Link } from 'react-router-dom'
import { Activity, ArrowRight, Banknote, ChartPie, Landmark, ShieldCheck, TrendingUp, Trophy } from 'lucide-react'
import { formater, useApi } from '../api.js'
import { Avertissement, Carte, Chargement, Statut, Tuile } from '../components/ui.jsx'
import { ETAPES } from '../etapes.js'
import { LOGOS, logoEnspy } from '../marque.js'
import { usePerimetre } from '../perimetre.jsx'
import { useT } from '../preferences.jsx'
import { virgule } from '../api.js'
import { J } from '../components/Jargon.jsx'
import { ActionsAccueil } from '../components/Actions.jsx'
import StressTests from '../components/StressTests.jsx'

const Fleche = () => <ArrowRight size={16} aria-hidden="true" />
const TONS = ['', 'ciel', 'or', 'rouge', 'ciel', 'vert', 'encre']
const ICONES = { croissance: TrendingUp, resultat: Banknote, provisions: Landmark, solvabilite: ShieldCheck, couverture: ChartPie, marche: Trophy }

function Hero({ exercice }) {
  const { meta, compagnie } = usePerimetre()
  const tr = useT()
  const t = meta?.textes
  return (
    <section className="hero">
      <div className="container hero-inner">
        <div className="hero-texte">
          <span className="kicker">Enterprise Risk Management · {exercice ? tr('Données {annee}', { annee: exercice }) : tr('Chargement')}</span>
          <h1>{t?.hero_titre || tr('Gestion des risques')}</h1>
          <p>{t?.hero_texte}</p>
          <div className="hero-actions">
            <Link to="/contexte" className="btn btn--light">{tr('Parcourir la démarche')} <Fleche /></Link>
            <Link to="/risques-nets" className="btn btn--outline-light">{tr('Voir la carte des risques')}</Link>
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

function StressAccueil() {
  const etat = useApi('capital')
  const t = useT()
  return (
    <Carte titre={t('Stress tests : que resterait-il de la marge ?')} className="section">
      <Chargement etat={etat}>
        {(c) => (
          <>
            <StressTests capital={c} compact />
            <Link to="/capital" className="link-arrow">{t('Voir le plan de rétablissement')} <Fleche /></Link>
          </>
        )}
      </Chargement>
    </Carte>
  )
}

export default function Synthese() {
  const etat = useApi('synthese')
  const { meta } = usePerimetre()
  const t = useT()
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
                  <h2 className="section-title reveal">{meta?.textes.chiffres_titre || t('Chiffres clés')}</h2>
                  <p className="section-intro reveal">{meta?.textes.chiffres_intro}</p>
                  <div className="tuiles cascade">
                    {s.chiffres_cles.map((k) => (
                      <Tuile key={k.libelle} icone={ICONES[k.icone]} ton={k.ton} libelle={k.libelle} valeur={formater(k.valeur, k.format)} note={k.note} />
                    ))}
                  </div>
                </section>

                <div className="grille-2 section">
                  <Carte titre={t('Profil de risque')}>
                    <div className="profil">
                      {[['appetence', 'Appétence', 'z-ok'], ['tolerance', 'Tolérance', 'z-warn'], ['hors_tolerance', 'Hors tolérance', 'z-crit']].map(([z, l, c]) => (
                        <div key={z} className={`profil-ligne ${c}`}>
                          <span className="profil-lib">{t(l)}</span>
                          <span className="profil-val"><small>{t('brut')}</small> {s.risques.zones_brutes[z]}</span>
                          <ArrowRight size={14} aria-hidden="true" />
                          <span className="profil-val"><small>{t('net')}</small> <strong>{s.risques.zones_nettes[z]}</strong></span>
                          <span className="profil-barre" aria-hidden="true"><span style={{ '--part': s.risques.zones_nettes[z] / Math.max(1, s.risques.nombre) }} /></span>
                        </div>
                      ))}
                    </div>
                    <p>{t('{n} risques identifiés, dont {p} prioritaires (criticité brute ≥ 12). Les contrôles réduisent la criticité moyenne de {b} %.', { n: s.risques.nombre, p: s.risques.prioritaires, b: virgule(s.risques.baisse_moyenne_pct) })}</p>
                    <Link to="/risques-nets" className="link-arrow">{t('Voir la comparaison brut / net')} <Fleche /></Link>
                  </Carte>
                  <Carte titre={t('Indicateurs (KPI et KRI)')}>
                    <div className="statuts">
                      <span><Statut statut="vert" /> <strong>{s.indicateurs.vert}</strong></span>
                      <span><Statut statut="orange" /> <strong>{s.indicateurs.orange}</strong></span>
                      <span><Statut statut="rouge" /> <strong>{s.indicateurs.rouge}</strong></span>
                      {s.indicateurs.a_mesurer > 0 && <span><Statut statut="a_mesurer" /> <strong>{s.indicateurs.a_mesurer}</strong></span>}
                    </div>
                    <h3 className="sous-titre"><Activity size={16} aria-hidden="true" /> {t('Limites franchies')}</h3>
                    <ul className="liste-alertes">
                      {s.alertes.map((a) => <li key={a.code}><strong>{a.code}</strong> <J>{a.nom}</J></li>)}
                    </ul>
                    <Link to="/indicateurs" className="link-arrow">{t('Voir tous les KPI et KRI')} <Fleche /></Link>
                  </Carte>
                </div>
                <ActionsAccueil />
                <StressAccueil />
              </>
            )
          }}
        </Chargement>

        <section className="section">
          <h2 className="section-title reveal">{t('Les sept étapes de la démarche')}</h2>
          <p className="section-intro reveal">{t("Chaque étape a sa page, alimentée par l'API Flask. Cliquez sur une carte pour l'ouvrir.")}</p>
          <div className="modules cascade">
            {ETAPES.map((e, i) => (
              <Link key={e.to} to={e.to} className={`module reveal${TONS[i] ? ` module--${TONS[i]}` : ''}`}>
                <span className="module-meta"><span className="module-num">{e.n}</span>{t('Étape {n}', { n: e.n })}</span>
                <h3>{t(e.titre)}</h3>
                <p>{t(e.resume)}</p>
                <div className="module-foot"><span className="link-arrow">{t('Ouvrir')} <Fleche /></span></div>
              </Link>
            ))}
            <Link to="/finances" className="module module--encre reveal">
              <span className="module-meta">{t('Annexe')}</span>
              <h3>{t('Données financières')}</h3>
              <p>{t('Séries CIMA : solvabilité, primes, provisions, actifs admis et compte de résultat.')}</p>
              <div className="module-foot"><span className="link-arrow">{t('Ouvrir')} <Fleche /></span></div>
            </Link>
          </div>
        </section>

        <section className="section band reveal">
          <div>
            <h2 className="section-title">{t('Une méthode lisible')}</h2>
            <p>{t("Criticité = probabilité × impact, sur des échelles de 1 à 5. Les zones d'appétence, de tolérance et hors tolérance guident les décisions ; chaque risque cite la donnée factuelle qui justifie sa notation.")}</p>
          </div>
          <div className="band-side">
            <div className="status-list">
              <span className="pastille z-ok">✓ {t('Appétence 1 à 6')}</span>
              <span className="pastille z-warn">! {t('Tolérance 8 à 12')}</span>
              <span className="pastille z-crit">✕ {t('Hors tolérance 15 à 25')}</span>
            </div>
            <Link to="/sources" className="btn btn--secondary">{t('Consulter les sources')} <Fleche /></Link>
          </div>
        </section>
      </div>
    </>
  )
}
