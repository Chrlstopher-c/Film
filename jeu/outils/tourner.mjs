// Tourne la bande-annonce avec le moteur du jeu, image par image.
//   node outils/tourner.mjs [--plans 01,05] [--taille 1280x720] [--images 0:47] [--forcer]   les images d'un plan, reprend là où il s'était arrêté
//   node outils/tourner.mjs --planche [--plans ...] [--taille 960x540] [--a 2.5]              une image fixe par plan, puis la planche contact
//   node outils/tourner.mjs --mesure [--plans ...] [--taille 1920x1080] [--n 3]               temps par image
// Données : jeu/donnees/bande-annonce.json. Sortie : FILM (défaut scratchpad/film). Un navigateur et une image à la fois.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module'; import { execSync, spawnSync } from 'node:child_process'
const SCRATCH = '/tmp/claude-0/s/438679989165/scratchpad', JEU = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), FILM = process.env.FILM ?? SCRATCH + '/film'
const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args[i + 1] }, a = n => args.includes('--' + n)
// même file d'attente que filmer.mjs : deux rendus au plus sur la machine
if (!process.env.PLACE) { const V = SCRATCH + '/at/verrous'; fs.mkdirSync(V, { recursive: true }); const T = Date.now(); for (;;) for (const i of ['0', '1']) { const r = spawnSync('flock', ['-n', '-E', '75', `${V}/film${i}`, process.execPath, ...process.argv.slice(1)], { stdio: 'inherit', env: { ...process.env, PLACE: i } }); if (r.status !== 75) process.exit(r.status ?? 1); if (Date.now() - T > +(process.env.ATTENTE ?? 3600000)) { console.log('ECHEC : aucune place libre'); process.exit(1) } if (i === '1') spawnSync('sleep', ['2']) } }

const DOC = JSON.parse(fs.readFileSync(path.join(JEU, 'donnees/bande-annonce.json'), 'utf8')), SEQ = JSON.parse(fs.readFileSync(path.join(JEU, 'donnees/sequences.json'), 'utf8')).sequences, IPS = DOC.ips
const choix = opt('plans')?.split(','), PLANS = DOC.plans.filter(p => !choix || choix.some(c => p.id === c || p.id.startsWith(c)))
const planche = a('planche'), mesure = a('mesure'), [L, H] = opt('taille', planche ? '960x540' : '1280x720').split('x').map(Number), DOSSIER = path.join(FILM, `${L}x${H}`)

/** une séquence d'un seul plan, au format du lecteur du jeu ; l'amorce (simulation avant la première image) est ajoutée devant */
function sequenceDe(p) {
  const acteurs = {}, lampes = []
  for (const [nom, liste] of Object.entries(p.reprend ?? {})) { const s = SEQ[nom]; for (const [n, d] of Object.entries(s.acteurs ?? {})) if (liste === '*' || liste.includes(n)) acteurs[n] = d; if (p.lampes === undefined) lampes.push(...(s.lampes ?? [])) }
  for (const [n, d] of Object.entries(p.acteurs ?? {})) { if (d === null) delete acteurs[n]; else acteurs[n] = { ...acteurs[n], ...d } }
  const am = p.amorce ?? 1.5, evts = (p.evts ?? []).map(([t, g, ...r]) => { const r2 = ['vapeur', 'etincelles'].includes(g) ? r.map((x, i) => i === (g === 'vapeur' ? 3 : 2) && typeof x === 'number' ? x + am : x) : g === 'couronne' ? [r[0], r[1] + am] : r; return [Math.max(0, t + am), g, ...r2] })
  return { titre: p.titre, heure: p.heure, courant: p.courant ?? 1, brume: p.brume, cle: p.cle, acteurs, lampes: [...lampes, ...(p.lampes ?? [])], plans: [{ nom: p.id, ...p.camera, duree: am + p.duree + .5, film: [am, p.duree], heure: p.heure, purge: p.purge, evts }] }
}

const recent = d => Math.max(0, ...fs.readdirSync(d, { withFileTypes: true }).map(e => e.isDirectory() ? recent(path.join(d, e.name)) : fs.statSync(path.join(d, e.name)).mtimeMs))
const DIST = path.join(FILM, 'dist'), MODULES = ['particules', 'foule', 'trafic', 'pancartes', 'canal', 'ecosysteme', 'marche', 'organisations', 'sequences']
async function construire() {
  if (fs.existsSync(DIST + '/index.html') && fs.statSync(DIST + '/index.html').mtimeMs > Math.max(fs.statSync(JEU + '/donnees/bande-annonce.json').mtimeMs, recent(JEU + '/src'), recent(JEU + '/donnees/'), fs.statSync(fileURLToPath(import.meta.url)).mtimeMs)) return
  const { build } = await import('vite'), O = path.join(FILM, 'b' + process.pid), remplace = (c, de, par, id) => { if (!c.includes(de)) throw new Error(`motif absent de ${id} : ${de}`); return c.replace(de, par) }
  // trois retouches à la construction, sans toucher aux sources : les modules utiles, les plans du film, la caméra qui attend la fin de l'amorce
  await build({ root: JEU, logLevel: 'error', plugins: [{ name: 'film', enforce: 'pre', transform(c, id) {
    // les plaques propres au film (le titre) rejoignent l'atlas du quartier, à la construction seulement
    if (id.endsWith('pancartes-du-quartier.json') && DOC.panneaux) { const j = JSON.parse(c); j.panneaux.push(...DOC.panneaux); j.reserve.push(...DOC.panneaux.map(p => p.id)); return JSON.stringify(j) }
    if (id.endsWith('noyau/modules.ts')) return remplace(c, "'../*/*.module.ts'", JSON.stringify(MODULES.map(m => `../*/${m}.module.ts`)), id)
    if (id.endsWith('recit/sequences.module.ts')) { c = remplace(c, 'const DEF = brut as unknown as Donnees', 'const DEF = brut as unknown as Donnees; Object.assign(DEF.sequences, (globalThis as any).__film ?? {})', id); return remplace(c, 'const pl = this.plan!, m = this.jeu.moteur, c = m.camera, k = this.t / pl.duree,', 'const pl = this.plan!, m = this.jeu.moteur, c = m.camera, fi = (pl as any).film, k = fi ? Math.max(0, this.t - fi[0]) / fi[1] : this.t / pl.duree,', id) }
  } }], build: { outDir: O, emptyOutDir: true, copyPublicDir: false, minify: false, rollupOptions: { input: JEU + '/index.html' } } })
  fs.rmSync(DIST, { recursive: true, force: true }); fs.renameSync(O, DIST)
}

async function ouvrir(plans) {
  const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/x.js')('playwright'), mime = { '.js': 'text/javascript', '.webp': 'image/webp', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css' }
  const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), f = [path.join(DIST, u === '/' ? 'index.html' : path.normalize(u)), path.join(JEU, 'public', path.normalize(u))].find(x => fs.existsSync(x) && fs.statSync(x).isFile()); if (!f) { r.statusCode = 404; return r.end() } r.setHeader('content-type', mime[path.extname(f)] ?? 'application/octet-stream'); fs.createReadStream(f).pipe(r) }).listen(0, '127.0.0.1'); await new Promise(o => srv.on('listening', o))
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--js-flags=--max-old-space-size=4096'] }), p = await b.newPage({ viewport: { width: 640, height: 360 } }), err = new Map()
  const note = t => { if (!/ReadPixels|Failed to load resource|GPU stall/.test(t)) err.set(t.slice(0, 300), (err.get(t.slice(0, 300)) ?? 0) + 1) }; p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') note(m.text()) }); p.on('pageerror', e => note(String(e.stack ?? e)))
  await p.addInitScript(s => { globalThis.__film = s }, Object.fromEntries(plans.map(x => ['film_' + x.id, sequenceDe(x)])))
  await p.goto(`http://127.0.0.1:${srv.address().port}/?auto=1&q=${process.env.Q ?? 'haute'}&taille=${process.env.TAILLE ?? 1024}`); await p.waitForFunction('window.pret', null, { timeout: 300000 }); await p.evaluate(() => window.pret)
  return { p, fermer: async () => { for (const [t, n] of err) console.log(`  console (${n}) :`, t); await b.close(); srv.close() } }
}

/** dans la page : chauffe le monde, lance le plan, et s'arrête juste avant la première image */
async function preparer({ plan, l, h }) {
  const jeu = window.jeu, S = jeu.services.sequences, cv = jeu.moteur.rendu.domElement
  if (cv.width !== l || cv.height !== h) { cv.style.width = l + 'px'; cv.style.height = h + 'px'; jeu.tailler(l, h) }
  if (S.enCours) S.passer()
  jeu.minuterie = false; jeu.jour.heure = plan.heure ?? 12; jeu.jour.courant = jeu.jour.tension = plan.courant ?? 1
  const c0 = plan.camera.cam[0], cible = plan.camera.vise[0]; if (Array.isArray(c0) && Array.isArray(cible)) jeu.viser(c0, cible, 45)
  for (let t = 0; t < (plan.chauffe ?? 12); t += .1) jeu.avancer(.1)
  // la foule simulée est relevée avant que le plan n'ajoute ses figurants : « ecarte » ne retire qu'elle
  const F = jeu.services.foule; for (const x of window.__caches ?? []) x.pose.ex.visible = true
  window.__caches = plan.ecarte ? (F?.acteurs ?? []).slice() : []; window.__ecarte = plan.ecarte
  S.jouer('film_' + plan.id); while (!S.etat()) await new Promise(r => setTimeout(r, 30))
  for (const [id, p, d, l] of plan.plaques ?? []) jeu.services.pancartes.montrer(id, jeu.moteur.camera.position.clone().set(...p), jeu.moteur.camera.position.clone().set(...d), l)
  window.__t = 0
}
/** dans la page : avance jusqu'à l'instant voulu (pas fixe), dessine jusqu'à ce que l'image tienne, rend le PNG */
function photographier({ t, pas, min, max, seuil, expo, premiere, rendre }) {
  const jeu = window.jeu, m = jeu.moteur
  while (window.__t < t - 1e-6) { const d = Math.min(pas, t - window.__t); jeu.avancer(d); window.__t += d }
  if (!rendre) return null
  jeu.avancer(0)
  for (const x of window.__caches) if (window.__ecarte.some(([cx, cz, r]) => Math.hypot(x.pos.x - cx, x.pos.z - cz) < r)) x.pose.ex.visible = false
  m.bande = 0; m.voile = 0; m.grainFilm = 0; m.temps = 300 + t
  if (premiere) m.couper()
  if (expo !== null) { m.expoAuto = false; m.exposition = expo } else m.expoAuto = true
  const petit = window.__petit ??= Object.assign(document.createElement('canvas'), { width: 160, height: 90 }), g = petit.getContext('2d', { willReadFrequently: true }), cv = m.rendu.domElement
  let avant = null, n = 0, ecart = 99
  while (n < max) {
    jeu.dessiner(0); n++; if (n < min - 1) continue
    g.drawImage(cv, 0, 0, 160, 90); const d = g.getImageData(0, 0, 160, 90).data
    if (avant) { let s = 0; for (let i = 0; i < d.length; i += 4) s += Math.abs(d[i] - avant[i]) + Math.abs(d[i + 1] - avant[i + 1]) + Math.abs(d[i + 2] - avant[i + 2]); ecart = s / (160 * 90 * 3) }
    avant = d; if (n >= min && ecart < seuil) break
  }
  return { png: cv.toDataURL('image/png'), n, ecart: +ecart.toFixed(2), expo: m.exposition }
}

const ecrire = (f, url) => { fs.writeFileSync(f + '.tmp', Buffer.from(url.split(',')[1], 'base64')); fs.renameSync(f + '.tmp', f) }
const lire = (f, d) => fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : d

async function tourner(plan) {
  const D = path.join(DOSSIER, plan.id), N = Math.round(plan.duree * IPS), am = plan.amorce ?? 1.5; fs.mkdirSync(D, { recursive: true })
  const [i0, i1] = opt('images')?.split(':').map(Number) ?? [0, N - 1], nom = i => path.join(D, `f${String(i).padStart(5, '0')}.png`)
  // un plan modifié dans le fichier de données repart de zéro
  const signe = JSON.stringify(sequenceDe(plan)) + plan.chauffe, meta = lire(path.join(D, 'meta.json'), {})
  if (a('forcer') || meta.signe !== signe) { for (const f of fs.readdirSync(D)) fs.rmSync(path.join(D, f)); delete meta.expo; meta.temps = []; meta.signe = signe }
  const manque = []; for (let i = i0; i <= Math.min(i1, N - 1); i++) if (!fs.existsSync(nom(i))) manque.push(i)
  if (!manque.length) { console.log(`${plan.id} : déjà tourné (${i1 - i0 + 1} images)`); return }
  const T = Date.now(), s = await ouvrir([plan])
  try {
    await s.p.evaluate(preparer, { plan, l: L, h: H }); console.log(`${plan.id} : ${manque.length} images à tourner, prêt en ${((Date.now() - T) / 1000).toFixed(0)} s`)
    let premiere = true
    for (const i of manque) {
      const t0 = Date.now(), r = await s.p.evaluate(photographier, { t: am + i / IPS, pas: 1 / IPS, min: premiere ? 10 : 3, max: premiere ? 24 : 8, seuil: premiere ? .8 : 1.2, expo: plan.expo ?? meta.expo ?? null, premiere, rendre: true })
      ecrire(nom(i), r.png); const dt = (Date.now() - t0) / 1000; meta.expo ??= r.expo; meta.temps.push({ i, s: +dt.toFixed(1), n: r.n, premiere }); premiere = false; fs.writeFileSync(path.join(D, 'meta.json'), JSON.stringify(meta))
      console.log(`  ${plan.id} image ${i}/${N - 1} : ${dt.toFixed(1)} s, ${r.n} passes, écart ${r.ecart}`)
    }
  } finally { await s.fermer() }
}

async function vignettes() {
  const D = path.join(FILM, 'planche'); fs.mkdirSync(D, { recursive: true })
  const s = await ouvrir(PLANS)
  try {
    for (const plan of PLANS) {
      const t0 = Date.now(), am = plan.amorce ?? 1.5, t = +(opt('a') ?? plan.vignette ?? plan.duree / 2)
      await s.p.evaluate(preparer, { plan, l: L, h: H })
      const r = await s.p.evaluate(photographier, { t: am + t, pas: 1 / IPS, min: 10, max: 20, seuil: .8, expo: plan.expo ?? null, premiere: true, rendre: true })
      ecrire(path.join(D, plan.id + '.png'), r.png); console.log(`${plan.id} : ${((Date.now() - t0) / 1000).toFixed(0)} s, ${r.n} passes, exposition ${r.expo.toFixed(2)}`)
    }
  } finally { await s.fermer() }
  assembler(D)
}
/** planche contact : trois colonnes, le numéro et le titre sur chaque vignette */
function assembler(D) {
  const l = 640, h = 360, F = DOC.plans.filter(p => fs.existsSync(path.join(D, p.id + '.png'))), lig = Math.ceil(F.length / 3), sortie = path.join(FILM, 'planche.jpg'), police = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
  const filtres = F.map((p, i) => `[${i}:v]scale=${l}:${h}` + (fs.existsSync(police) ? `,drawtext=fontfile=${police}:text='${p.id.replaceAll("'", '')}  ${p.duree} s':x=8:y=8:fontsize=16:fontcolor=0xffd36a:box=1:boxcolor=black@0.7` : '') + `[v${i}]`)
  const pos = F.map((_, i) => `${(i % 3) * l}_${Math.floor(i / 3) * h}`).join('|')
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', ...F.flatMap(p => ['-i', path.join(D, p.id + '.png')]), '-filter_complex', filtres.join(';') + ';' + F.map((_, i) => `[v${i}]`).join('') + `xstack=inputs=${F.length}:layout=${pos}:fill=black`, '-frames:v', '1', '-q:v', '3', sortie], { stdio: 'inherit' })
  if (!r.status) console.log('planche :', sortie, `(${3 * l} × ${lig * h})`)
}

await construire()
if (a('assembler')) assembler(path.join(FILM, 'planche'))
else if (planche) await vignettes()
else if (mesure) {
  const s = await ouvrir(PLANS), n = +opt('n', 3), R = []
  try {
    for (const plan of PLANS) {
      const am = plan.amorce ?? 1.5; let t0 = Date.now(); await s.p.evaluate(preparer, { plan, l: L, h: H }); await s.p.evaluate(photographier, { t: am + plan.duree / 2, pas: 1 / IPS, rendre: false }); const prep = (Date.now() - t0) / 1000, T = []; let expo = null
      for (let i = 0; i < n; i++) { t0 = Date.now(); const r = await s.p.evaluate(photographier, { t: am + plan.duree / 2 + i / IPS, pas: 1 / IPS, min: i ? 3 : 10, max: i ? 8 : 24, seuil: i ? 1.2 : .8, expo, premiere: !i, rendre: true }); expo = r.expo; T.push({ s: (Date.now() - t0) / 1000, n: r.n, ecart: r.ecart }) }
      const x = { plan: plan.id, taille: `${L}x${H}`, prep, premiere: T[0].s, suivantes: T.slice(1).reduce((a, b) => a + b.s, 0) / (n - 1), passes: T.map(t => t.n), charge: +fs.readFileSync('/proc/loadavg', 'utf8').split(' ')[0] }; R.push(x); console.log(JSON.stringify(x))
    }
  } finally { await s.fermer() }
  const f = path.join(FILM, 'mesures.json'), tout = lire(f, []).filter(x => !R.some(y => y.plan === x.plan && y.taille === x.taille)).concat(R); fs.writeFileSync(f, JSON.stringify(tout, null, 1))
  const S = R.reduce((a, b) => a + b.suivantes, 0) / R.length, total = DOC.plans.reduce((a, p) => a + Math.round(p.duree * IPS), 0)
  console.log(`${L}x${H} : ${S.toFixed(1)} s par image en moyenne, ${total} images, soit ${(S * total / 3600).toFixed(1)} h`)
} else for (const plan of PLANS) await tourner(plan)
