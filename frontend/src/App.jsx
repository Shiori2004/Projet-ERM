import { NavLink, Route, Routes } from 'react-router-dom'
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

const MENU = [
  ['/', 'Synthèse', ''],
  ['/contexte', 'Contexte', '1'],
  ['/registre', 'Identification des risques', '2'],
  ['/risques-bruts', 'Risques bruts', '3'],
  ['/strategies', 'Stratégies de maîtrise', '4'],
  ['/indicateurs', 'KPI et KRI', '5'],
  ['/risques-nets', 'Risques nets', '6'],
  ['/gouvernance', 'Limites et gouvernance', '7'],
  ['/finances', 'Données financières', ''],
  ['/sources', 'Sources et actualités', ''],
]

export default function App() {
  return (
    <div className="appli">
      <nav className="menu" aria-label="Étapes de la démarche ERM">
        <div className="marque">
          <strong>ERM</strong>
          <span>SanlamAllianz Vie Cameroun</span>
        </div>
        {MENU.map(([to, label, n]) => (
          <NavLink key={to} to={to} end={to === '/'} className={({ isActive }) => (isActive ? 'actif' : '')}>
            <span className="num">{n || '•'}</span>{label}
          </NavLink>
        ))}
        <p className="pied">Projet 5-IFA1 · Mesure et gestion des risques · Exercice 2025</p>
      </nav>
      <main className="contenu">
        <Routes>
          <Route path="/" element={<Synthese />} />
          <Route path="/contexte" element={<Contexte />} />
          <Route path="/registre" element={<Registre />} />
          <Route path="/risques-bruts" element={<RisquesBruts />} />
          <Route path="/strategies" element={<Strategies />} />
          <Route path="/indicateurs" element={<Indicateurs />} />
          <Route path="/risques-nets" element={<RisquesNets />} />
          <Route path="/gouvernance" element={<Gouvernance />} />
          <Route path="/finances" element={<Finances />} />
          <Route path="/sources" element={<Sources />} />
        </Routes>
      </main>
    </div>
  )
}
