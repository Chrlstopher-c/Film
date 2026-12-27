// Planche-contact d'une séquence : node outils/sequence.mjs <id> <sortie.jpg> [pas en secondes | p1, p2... images par plan | t=1,4.5,9]
// Variables : MODULES (défaut sequences), L et H (taille d'une image), COL (colonnes), et celles de filmer.mjs.
// node outils/sequence.mjs --controle [id] : vérifie les trajectoires sans rien dessiner.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { spawnSync } from 'node:child_process'
const ICI = path.dirname(fileURLToPath(import.meta.url)), TMP = process.env.JEU_TMP ?? '/tmp/claude-0/s/438679989165/scratchpad/mod-sequences'
const [, , id, sortie, mode = '3'] = process.argv
if (!id) { console.log('usage : node outils/sequence.mjs <id> <sortie.jpg> [pas | pN | t=a,b,c]  ou  --controle [id]'); process.exit(1) }
const L = +(process.env.L ?? 384), H = +(process.env.H ?? 216), COL = +(process.env.COL ?? 4)

// exécuté dans la page
async function planche({ id, mode, L, H, COL }) {
  const jeu = window.jeu, S = jeu.services.sequences, cv = jeu.moteur.rendu.domElement
  cv.style.width = L + 'px'; cv.style.height = H + 'px'; jeu.tailler(L, H)
  const fiche = S.liste().find(s => s.id === id); if (!fiche) return 'séquence inconnue : ' + S.liste().map(s => s.id).join(', ')
  S.jouer(id); while (!S.etat()) await new Promise(r => setTimeout(r, 30))
  let T = []
  if (mode.startsWith('t=')) T = mode.slice(2).split(',').map(Number)
  else if (mode.startsWith('p')) { const n = +mode.slice(1) || 1; let a = 0; for (const d of window.durees) { for (let i = 0; i < n; i++) T.push(a + d * (n === 1 ? .6 : .12 + .8 * i / (n - 1))); a += d } }
  else for (let t = +mode / 2; t < fiche.duree; t += +mode) T.push(t)
  const k = document.createElement('canvas'), lig = Math.ceil(T.length / COL); k.width = L * COL; k.height = H * lig; const g = k.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, k.width, k.height)
  let t = 0
  for (let i = 0; i < T.length; i++) {
    while (t < T[i] - 1e-6 && S.enCours) { const d = Math.min(.05, T[i] - t); jeu.avancer(d); t += d }
    const e = S.etat(); if (!e) break
    jeu.moteur.couper(); for (let n = 0; n < 4; n++) { jeu.avancer(0); jeu.dessiner(0) }
    const x = (i % COL) * L, y = Math.floor(i / COL) * H; g.drawImage(cv, x, y)
    const nom = `${T[i].toFixed(1)} s  ${e.plan}`; g.font = '12px monospace'; g.fillStyle = '#000b'; g.fillRect(x, y, g.measureText(nom).width + 10, 16); g.fillStyle = '#ffd36a'; g.fillText(nom, x + 5, y + 12)
    g.strokeStyle = '#333'; g.strokeRect(x + .5, y + .5, L - 1, H - 1)
  }
  S.passer()
  window.filmer = async () => k.toDataURL('image/jpeg', .9)
  return `${T.length} images`
}

const durees = (() => { const D = JSON.parse(fs.readFileSync(path.join(ICI, '../donnees/sequences.json'), 'utf8')).sequences; return D[id]?.plans.map(p => p.duree) ?? [] })()
const vue = id === '--controle'
  ? { sans: true, js: `jeu.services.sequences.verifier(${sortie ? JSON.stringify(sortie) : ''}).then(m => { for (const l of m) console.log('> ' + l); return m.length + ' défauts' })` }
  : { nom: 'planche', l: L, h: H, js: `window.durees=${JSON.stringify(durees)};(${planche.toString()})(${JSON.stringify({ id, mode, L, H, COL })})` }
fs.mkdirSync(TMP, { recursive: true }); const f = path.join(TMP, `vue-${process.pid}.json`); fs.writeFileSync(f, JSON.stringify([vue]))
const r = spawnSync(process.execPath, [path.join(ICI, 'filmer.mjs'), sortie && id !== '--controle' ? sortie : path.join(TMP, 'rien.jpg'), '@' + f], { stdio: 'inherit', env: { MODULES: 'sequences', TAILLE: '256', ...process.env, JEU_TMP: TMP } })
fs.rmSync(f, { force: true }); process.exit(r.status ?? 1)
