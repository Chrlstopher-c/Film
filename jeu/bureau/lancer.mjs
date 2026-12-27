// npm start : construit si besoin, puis ouvre l'application.
import { spawn } from 'node:child_process'
import { createRequire } from 'node:module'
import { construire, JEU } from './construire.mjs'

construire()
// au premier lancement, ce module télécharge le programme Electron (environ 110 Mo)
const electron = createRequire(import.meta.url)('electron')
const args = process.argv.slice(2); if (process.getuid?.() === 0) args.push('--no-sandbox')
spawn(electron, ['.', ...args], { cwd: JEU, stdio: 'inherit' }).on('close', code => process.exit(code ?? 1))
