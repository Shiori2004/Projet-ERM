import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// En développement, les appels /api sont redirigés vers Flask (port 5000).
// `vite build --mode statique` produit le site sans serveur (GitHub Pages) : chemins relatifs, données JSON
// lues dans donnees/ (voir .env.statique et backend/export_statique.py).
export default defineConfig(({ mode }) => ({
  base: mode === 'statique' ? './' : '/',
  plugins: [react()],
  server: { port: 5173, proxy: { '/api': 'http://127.0.0.1:5000' } },
}))
