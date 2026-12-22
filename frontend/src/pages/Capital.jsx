import { useState } from 'react'
import { Link } from 'react-router-dom'
import { date, millions, pct, useApi } from '../api.js'
import { Carte, Chargement, EnTete, Tuile } from '../components/ui.jsx'
import { useT } from '../preferences.jsx'
import { J } from '../components/Jargon.jsx'
import Simulateur from '../components/Simulateur.jsx'
import StressTests, { ZoneStress } from '../components/StressTests.jsx'

/** Cinq cellules : fonds propres, SCR, ratio, marge et marge après le pire scénario (rouge sous 100 %). */
function Etat({ e }) {
  const c = (v) => `num nowrap${v < 1 ? ' neg' : ''}`
  return (
    <>
      <td className="num nowrap">{millions(e.fonds_propres)}</td><td className="num nowrap">{millions(e.scr)}</td>
      <td className={c(e.ratio_scr)}>{pct(e.ratio_scr, 0)}</td><td className={c(e.marge)}>{pct(e.marge, 0)}</td><td className={c(e.marge_stress)}>{pct(e.marge_stress, 0)}</td>
    </>
  )
}

export default function Capital() {
  const etat = useApi('capital')
  const [vote, setVote] = useState('reserve')
  const t = useT()
  return (
    <Chargement etat={etat}>
      {(base) => {
        // Le vote simulé remplace le plan et les stress tests « avec plan » ; la situation actuelle ne change pas.
        const choisi = base.votes.find((v) => v.code === vote)
        const c = choisi ? { ...base, plan: choisi.plan, stress: choisi.stress } : base
        return (
        <>
          <EnTete surtitre={t('Quantification du capital')} titre={t('Capital, solvabilité et stress tests')}>
            {t("Les risques majeurs sont quantifiés par la VaR à 99,5 % et agrégés en un SCR avec effet de diversification ; l'appétence est pilotée par le ratio de solvabilité et le RORAC. Calcul simplifié, à visée pédagogique : la CIMA applique encore une marge de solvabilité forfaitaire.")}
          </EnTete>
          <div className="tuiles cascade">
            <Tuile libelle={t('SCR simplifié')} valeur={millions(c.scr)} note={t('dont {v} de risque opérationnel', { v: millions(c.operationnel.valeur) })} />
            <Tuile libelle={t('Effet de diversification')} valeur={`−${millions(c.diversification)}`} note={t('{p} de la somme des modules', { p: pct(c.diversification_pct, 0) })} />
            <Tuile libelle={t('Ratio de solvabilité (SCR)')} valeur={pct(c.ratio, 0)} note={t('Fonds propres {v} / SCR', { v: millions(c.fonds_propres) })} ton={c.ratio >= 1.5 ? 'vert' : c.ratio >= 1 ? 'or' : 'rouge'} />
            <Tuile libelle={t('Marge CIMA (état C11)')} valeur={pct(c.marge_cima.taux, 0)} note={t('Méthode forfaitaire réglementaire')} ton={c.marge_cima.zone === 'appetence' ? 'vert' : c.marge_cima.zone === 'surveillance' ? 'or' : 'rouge'} />
            <Tuile libelle="RORAC" valeur={pct(c.rorac, 1)} note={t('Résultat net {v} / SCR', { v: millions(c.resultat_net) })} ton={c.rorac >= 0.1 ? 'vert' : c.rorac >= 0 ? 'or' : 'rouge'} />
          </div>

          {c.votes.length > 0 && (
            <Carte titre={t('Simulation : que décide l’assemblée pour le résultat 2025 ?')}>
              <p className="section-intro">
                {t('Le vote de 2026 n’est pas encore connu. Choisissez un cas : l’appétence, les stress tests et le plan de rétablissement ci-dessous se mettent à jour.')}
              </p>
              <div className="filtres">
                <span className="selecteur-groupe" role="group" aria-label={t('Affectation du résultat 2025')}>
                  {c.votes.map((v) => <button key={v.code} type="button" className="selecteur-btn" aria-pressed={vote === v.code} onClick={() => setVote(v.code)}>{v.libelle}</button>)}
                </span>
              </div>
              <div className="table-defile">
                <table className="tableau">
                  <thead><tr><th>{t('Cas')}</th><th className="num">{t('Mis en réserve')}</th><th className="num">{t('Dividende')}</th><th className="num">{t('Marge CIMA après le vote')}</th><th className="num">{t('Marge après le pire stress, sans apport')}</th><th className="num">{t('Capital à apporter')}</th></tr></thead>
                  <tbody>
                    {c.votes.map((v) => {
                      const sansApport = v.plan.etapes[v.plan.etapes.length - 2].apres
                      return (
                        <tr key={v.code} className={vote === v.code ? 'ligne-total' : ''}>
                          <td><strong>{v.libelle}</strong></td><td className="num nowrap">{millions(v.reserve)}</td><td className="num nowrap">{millions(v.dividende)}</td>
                          <td className="num nowrap">{pct(sansApport.marge, 0)}</td><td className={`num nowrap${sansApport.marge_stress < 1 ? ' neg' : ''}`}>{pct(sansApport.marge_stress, 0)}</td>
                          <td className="num nowrap"><strong>{millions(v.plan.apport)}</strong></td>
                        </tr>
                      )
                    })}
                  </tbody>
                </table>
              </div>
              <p className="muted petit">{t('Marge après le pire stress : une fois les dépôts plafonnés et la réassurance en place. Le capital à apporter est arrondi à la centaine de millions supérieure.')}</p>
            </Carte>
          )}

          <Carte titre={t("L'appétence au risque, exprimée en capital")}>
            <p className="section-intro">
              {t('Aujourd’hui, la compagnie peut perdre {s} avant de passer sous la marge minimale. Le pire scénario ({p}) coûterait {v}.', { s: millions(c.plan.perte_supportable), p: c.plan.pire_scenario, v: millions(c.plan.pire_perte) })}
            </p>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>{t('Mesure')}</th><th className="num">{t('Appétence')}</th><th className="num">{t('Limite')}</th><th className="num">{t('Actuel')}</th><th>{t('Zone')}</th><th className="num">{t('Après le plan')}</th><th>{t('Zone')}</th></tr></thead>
                <tbody>
                  {c.plan.mesures.map((m) => (
                    <tr key={m.code}>
                      <td><strong><J>{m.libelle}</J></strong></td><td className="num nowrap">≥ {pct(m.appetence, 0)}</td><td className="num nowrap">≥ {pct(m.limite, 0)}</td>
                      <td className="num"><strong>{pct(m.actuel, 0)}</strong></td><td><ZoneStress zone={m.zone} /></td>
                      <td className="num"><strong>{pct(m.apres_plan, 0)}</strong></td><td><ZoneStress zone={m.zone_plan} /></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Carte>

          <Carte titre={t('Stress tests : que resterait-il de la marge ?')}>
            <StressTests capital={c} />
          </Carte>

          <Carte titre={t('Simulateur : réglez vous-même les chocs')}>
            <p className="section-intro">{t('Partez d’un scénario ou déplacez les curseurs. La perte, la marge et le capital à apporter se recalculent aussitôt.')}</p>
            <Simulateur capital={c} />
          </Carte>

          <Carte titre={t('Plan de rétablissement')}>
            <p className="section-intro">
              {t('Les leviers sont appliqués dans cet ordre et tout est recalculé à chaque étape. Le capital à apporter vient en dernier : c’est ce qui manque encore pour respecter toutes les limites.')}
            </p>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>{t('Levier')}</th><th>{t('Contrepartie')}</th><th>{t('Responsable')}</th><th>{t('Échéance')}</th><th className="num">{t('Fonds propres')}</th><th className="num">SCR</th><th className="num">{t('Ratio SCR')}</th><th className="num">{t('Marge CIMA')}</th><th className="num">{t('Marge après le pire stress')}</th></tr></thead>
                <tbody>
                  <tr><td colSpan={4}><strong>{t('Situation actuelle')}</strong></td><Etat e={c.plan.avant} /></tr>
                  {c.plan.etapes.map((e, k) => (
                    <tr key={e.libelle}>
                      <td><strong>{k + 1}. {e.libelle}{e.montant ? ` : ${millions(e.montant)}` : ''}</strong><br /><span className="muted petit"><J>{e.detail}</J></span></td>
                      <td className="petit">{e.cout}</td><td>{e.responsable}</td><td className="nowrap">{date(e.echeance)}</td><Etat e={e.apres} />
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            {c.plan.apport_appetence > 0 && <p>{t("Pour passer de la limite à la zone d'appétence sur les trois mesures, il faudrait encore {v} de fonds propres, par exemple par la mise en réserve des résultats suivants.", { v: millions(c.plan.apport_appetence) })}</p>}
            <p className="muted petit">{t('Propositions à valider par le conseil. Hypothèses : marge minimale constante et leviers réalisés en entier. Les montants sont en millions de FCFA.')}</p>
          </Carte>

          <Carte titre={t('Du risque par module au SCR global')}>
            <p className="section-intro">
              {t('Chaque module est la perte de fonds propres sous un choc de probabilité 1 sur 200 (VaR à 99,5 % à un an).')}{' '}
              {t('Agrégation :')} SCR = √(Σ ρ<sub>ij</sub> · SCR<sub>i</sub> · SCR<sub>j</sub>), {t('avec les corrélations de la formule standard.')}
            </p>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>{t('Module')}</th><th>{t('Sous-module')}</th><th>{t('Assiette')}</th><th className="num">{t('VaR 99,5 %')}</th><th>{t('Risques du registre')}</th></tr></thead>
                <tbody>
                  {c.modules.flatMap((m) => [
                    ...m.sous_modules.map((s, k) => (
                      <tr key={`${m.code}-${s.code}`} className={k === 0 ? 'separe' : ''}>
                        {k === 0 && <td rowSpan={m.sous_modules.length + 1}><strong>{m.libelle}</strong></td>}
                        <td>{s.libelle}</td><td className="petit"><J>{s.assiette}</J></td><td className="num nowrap">{millions(s.valeur)}</td><td>{s.risques.join(', ')}</td>
                      </tr>
                    )),
                    <tr key={`${m.code}-total`} className="ligne-total">
                      <td colSpan={2}>{t('Module agrégé')}{m.diversification > 0 && t(' (diversification interne : −{v})', { v: millions(m.diversification) })}</td>
                      <td className="num nowrap"><strong>{millions(m.valeur)}</strong></td><td />
                    </tr>,
                  ])}
                  <tr className="separe"><td colSpan={3}>{t('Somme des modules')}</td><td className="num nowrap">{millions(c.somme_modules)}</td><td /></tr>
                  <tr><td colSpan={3}>{t('Effet de diversification entre modules')}</td><td className="num nowrap">−{millions(c.diversification)}</td><td /></tr>
                  <tr><td colSpan={3}><strong>{t('SCR de base (BSCR)')}</strong></td><td className="num nowrap"><strong>{millions(c.bscr)}</strong></td><td /></tr>
                  <tr><td colSpan={3}>{t('Risque opérationnel ({a}, plafonné à 30 % du BSCR)', { a: c.operationnel.assiette })}</td><td className="num nowrap">{millions(c.operationnel.valeur)}</td><td>{c.operationnel.risques.join(', ')}</td></tr>
                  <tr className="ligne-total"><td colSpan={3}><strong>SCR</strong></td><td className="num nowrap"><strong>{millions(c.scr)}</strong></td><td /></tr>
                </tbody>
              </table>
            </div>
          </Carte>

          <Carte titre={t('Zones de surveillance et de stress')}>
            <p className="section-intro">
              {t("L'objectif est d'opérer dans la zone de surveillance pour saisir les opportunités sans entrer dans la zone de non-acceptabilité. Chaque scénario est appliqué à la marge de solvabilité CIMA (marge minimale inchangée) et au ratio de solvabilité fondé sur le SCR.")}
            </p>
            <div className="grille-3">
              {c.zones_stress.map((z) => (
                <div key={z.code} className="bloc"><ZoneStress zone={z.code} /><h3>{z.regle}</h3><p>{z.decision}</p></div>
              ))}
            </div>
            <div className="table-defile">
              <table className="tableau">
                <thead><tr><th>{t('Scénario')}</th><th>{t('Hypothèse')}</th><th>{t('Risques')}</th><th className="num">{t('Perte')}</th><th className="num">{t('Marge CIMA après choc')}</th><th>{t('Zone')}</th><th className="num">{t('Ratio SCR après choc')}</th></tr></thead>
                <tbody>
                  <tr><td><strong>{t('Situation actuelle')}</strong></td><td /><td /><td /><td className="num">{pct(c.marge_cima.taux, 0)}</td><td><ZoneStress zone={c.marge_cima.zone} /></td><td className="num">{pct(c.ratio, 0)}</td></tr>
                  {c.stress.map((s) => (
                    <tr key={s.scenario}>
                      <td><strong>{s.scenario}</strong></td><td><J>{s.hypothese}</J></td><td>{s.risques.join(', ')}</td>
                      <td className="num nowrap">{millions(s.perte)}</td><td className="num">{pct(s.marge_apres, 0)}</td>
                      <td><ZoneStress zone={s.zone} /></td><td className="num">{pct(s.ratio_scr_apres, 0)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Carte>

          <Carte titre={t('Hypothèses de calcul')}>
            <table className="tableau compact">
              <thead><tr><th>{t('Choc')}</th><th>{t('Valeur')}</th><th>{t('Origine')}</th></tr></thead>
              <tbody>{c.hypotheses.map((h) => <tr key={h.choc}><td><J>{h.choc}</J></td><td><J>{h.valeur}</J></td><td className="petit"><J>{h.origine}</J></td></tr>)}</tbody>
            </table>
            <p className="muted petit">
              {t("Limites : pas de module de taux (aucune courbe des taux CEMAC ni duration publiée), pas de capacité d'absorption par la participation aux bénéfices, fonds propres approchés par la marge disponible de l'état C11. Les indicateurs KRI-SCR et KPI-RORAC sont repris à l'")}<Link to="/indicateurs">{t('étape 5')}</Link>.
            </p>
          </Carte>
        </>
        )
      }}
    </Chargement>
  )
}
