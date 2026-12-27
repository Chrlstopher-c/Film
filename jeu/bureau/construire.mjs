// Construit dist/ s'il manque ou si une source est plus récente que lui.
import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

export const JEU = path.join(path.dirname(fileURLToPath(import.meta.url)), '..')
const recent = chemin => { let s; try { s = fs.statSync(chemin) } catch { return 0 } return s.isDirectory() ? Math.max(s.mtimeMs, ...fs.readdirSync(chemin).map(n => recent(path.join(chemin, n)))) : s.mtimeMs }

export function construire() {
  const fait = recent(path.join(JEU, 'dist', 'index.html'))
  if (fait && ['src', 'public', 'donnees', 'index.html', 'visionneuse.html', 'vite.config.ts', 'package.json', '../production/atelier/matieres.json'].every(f => recent(path.join(JEU, f)) <= fait)) return
  console.log('Construction du jeu…')
  const r = spawnSync(process.execPath, [path.join(JEU, 'node_modules', 'vite', 'bin', 'vite.js'), 'build'], { cwd: JEU, stdio: 'inherit' })
  if (r.status !== 0) process.exit(r.status ?? 1)
}
