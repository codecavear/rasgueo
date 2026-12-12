import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App'
import '@fontsource/outfit/400.css'
import '@fontsource/outfit/500.css'
import '@fontsource/outfit/600.css'
import '@fontsource/outfit/700.css'
import '@fontsource/outfit/800.css'
import './index.css'
import { importBackup } from './store/db'

/** Canciones de ejemplo para las capturas de las tiendas: un backup dejado en localStorage se importa una vez. */
async function importSeed() {
  try {
    const seed = localStorage.getItem('rasgueo:seed')
    if (!seed) return
    localStorage.removeItem('rasgueo:seed')
    await importBackup(new File([seed], 'seed.json'))
  } catch {
    // sin semilla valida: la app arranca normal
  }
}

importSeed().then(() =>
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      <App />
    </StrictMode>,
  ),
)
