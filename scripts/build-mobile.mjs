// Compila la web para la app movil y la copia a mobile/assets/web (la app la sirve en localhost).
import { execSync } from 'node:child_process'
import { cpSync, rmSync, mkdirSync } from 'node:fs'

execSync('npx tsc -b && npx vite build --outDir dist-mobile --emptyOutDir', {
  stdio: 'inherit',
  env: { ...process.env, MOBILE: '1', BASE_PATH: '/' },
})
rmSync('mobile/assets/web', { recursive: true, force: true })
mkdirSync('mobile/assets', { recursive: true })
cpSync('dist-mobile', 'mobile/assets/web', { recursive: true })
console.log('web copiada a mobile/assets/web')
