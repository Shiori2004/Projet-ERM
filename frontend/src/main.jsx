import React from 'react'
import ReactDOM from 'react-dom/client'
import { HashRouter } from 'react-router-dom'
import App from './App.jsx'
import { PerimetreProvider } from './perimetre.jsx'
import { PreferencesProvider } from './preferences.jsx'
import '@fontsource/inter/400.css'
import '@fontsource/inter/500.css'
import '@fontsource/inter/600.css'
import '@fontsource/inter/700.css'
import '@fontsource-variable/source-serif-4'
import './styles.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <HashRouter>
      <PreferencesProvider>
        <PerimetreProvider>
          <App />
        </PerimetreProvider>
      </PreferencesProvider>
    </HashRouter>
  </React.StrictMode>,
)
