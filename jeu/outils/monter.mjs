// Monte la bande-annonce : assemble les plans tournés par tourner.mjs, étalonne, calcule la bande-son hors ligne avec le moteur de son du jeu.
//   node outils/monter.mjs [--taille 1280x720] [--sortie film.mp4]                 le film entier (échoue s'il manque des images)
//   node outils/monter.mjs --essai 07,08 --images 0:47 --taille 640x360            essai court : ces plans, ces images
//   node outils/monter.mjs --animatique                                            tout le film avec les images fixes de la planche là où le plan n'est pas tourné
//   node outils/monter.mjs --son                                                   la bande-son seule (WAV)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module'; import { execSync, spawnSync } from 'node:child_process'
const SCRATCH = '/tmp/claude-0/s/438679989165/scratchpad', JEU = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), FILM = process.env.FILM ?? SCRATCH + '/film'
const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args[i + 1] }, a = n => args.includes('--' + n)
const DOC = JSON.parse(fs.readFileSync(path.join(JEU, 'donnees/bande-annonce.json'), 'utf8')), IPS = DOC.ips, [L, H] = opt('taille', '1280x720').split('x').map(Number)
const essai = opt('essai')?.split(','), plage = opt('images')?.split(':').map(Number), animatique = a('animatique')
const PLANS = DOC.plans.filter(p => !essai || essai.some(c => p.id.startsWith(c))), SON = path.join(FILM, 'son'); fs.mkdirSync(SON, { recursive: true })

// --- le découpage : pour chaque plan, ses images et sa durée dans le montage
let debut = 0
const COUPES = PLANS.map(p => {
  const N = Math.round(p.duree * IPS), [i0, i1] = plage ?? [0, N - 1], n = Math.min(i1, N - 1) - i0 + 1, D = path.join(FILM, `${L}x${H}`, p.id), f = i => path.join(D, `f${String(i).padStart(5, '0')}.png`)
  let manque = 0; for (let i = i0; i < i0 + n; i++) if (!fs.existsSync(f(i))) manque++
  const fixe = path.join(FILM, 'planche', p.id + '.png'); const c = { p, i0, n, debut, duree: n / IPS, motif: path.join(D, 'f%05d.png'), fixe: manque && animatique ? fixe : null, manque }
  debut += c.duree; return c
})
const DUREE = debut
if (!a('son')) for (const c of COUPES) if (c.manque && !(c.fixe && fs.existsSync(c.fixe))) { console.log(`ECHEC : ${c.p.id}, ${c.manque} images à tourner (node outils/tourner.mjs --plans ${c.p.id} --taille ${L}x${H}${plage ? ' --images ' + plage.join(':') : ''})`); process.exit(1) }

// --- la bande-son : le moteur du jeu dans une page, en contexte hors ligne
async function sonner() {
  const { build } = await import('vite'), dir = path.join(FILM, 'son-code'); fs.mkdirSync(dir, { recursive: true }); fs.writeFileSync(path.join(dir, 'e.ts'), `import { MoteurSon } from '${JEU}/src/son/moteur'; (globalThis as any).MoteurSon = MoteurSon`)
  const r = await build({ root: dir, configFile: false, logLevel: 'error', build: { write: false, minify: false, lib: { entry: path.join(dir, 'e.ts'), formats: ['iife'], name: 'son' } } }), code = (Array.isArray(r) ? r[0] : r).output[0].code
  const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/x.js')('playwright'), b = await chromium.launch(), page = await b.newPage(); page.on('pageerror', e => console.log('  page :', String(e))); await page.addScriptTag({ content: code })
  const rendre = async (nom, piste) => { const w = await page.evaluate(calculer, piste); fs.writeFileSync(path.join(SON, nom + '.wav'), Buffer.from(w, 'base64')); return path.join(SON, nom + '.wav') }
  try {
    const pistes = []
    for (const [k, c] of COUPES.entries()) {
      const s = c.p.son ?? {}, t0 = c.i0 / IPS, coups = (s.coups ?? []).filter(([t]) => t >= t0 && t < t0 + c.duree).map(([t, n, v]) => [t - t0, n, v])
      pistes.push({ f: await rendre(c.p.id, { duree: c.duree + .35, fin: c.duree + .1, graine: 417 + k, ambiance: s.ambiance, nappes: s.nappes ?? [], coups }), debut: c.debut })
    }
    // le lit continu : le réseau gronde sous tout le film, les marteaux gardent la même cadence d'une coupe à l'autre
    const T = DOC.rythme.periode, coups = []
    for (let i = 0; i * T < DUREE - .05; i++) {
      const t = i * T, c = COUPES.find(c => t >= c.debut && t < c.debut + c.duree), v = c?.p.marteaux ?? (['16-geste', '17-titre'].includes(c?.p.id) ? 0 : .22)
      if (!v) continue
      coups.push([t, 'marteau_lourd', .55 * v], [t + T / 2, 'marteau_leger', .4 * v]); if (i % 2) coups.push([t + T * .75, 'marteau_leger', .22 * v]); if (i % 4 === 0 && v > .5) coups.push([t, 'pilon', .5 * v])
    }
    const timbres = COUPES.flatMap(c => c.p.id === '04-dette' ? [[c.debut + .1, 392]] : c.p.id === '17-titre' ? [[c.debut + .2, 262]] : c.p.id === '01-mer' ? [[c.debut + .8, 196]] : c.p.id === '14-coupure' ? [[c.debut + .1, 440], [c.debut + 1.1, 440]] : [])
    pistes.push({ f: await rendre('lit', { duree: DUREE, fin: DUREE, graine: 94, nappes: [['grondement', .55, {}], ['conduites', .35, {}]], coups, timbres }), debut: 0 })
    return pistes
  } finally { await b.close() }
}
/** dans la page : une piste en 48 kHz stéréo, rendue en WAV 16 bits */
async function calculer(P) {
  const sr = 48000, ctx = new OfflineAudioContext(2, Math.ceil(P.duree * sr), sr), m = new globalThis.MoteurSon(ctx, { graine: P.graine, volume: .85 })
  await m.preparer(200)
  if (P.ambiance) m.ambiance({ interieur: 0, heure: 12, ...P.ambiance })
  for (const [nom, v, r] of P.nappes) m.boucle(nom, { ...r, volume: v, duree: P.fin })
  for (const [t, nom, v] of P.coups) m.jouer(nom, { retard: t, volume: v })
  m.programmer(P.duree)
  // le timbre : une cloche de bronze, partiels inharmoniques qui s'éteignent l'un après l'autre
  for (const [t, f] of P.timbres ?? []) for (const [k, g, d] of [[1, .22, 2.6], [2.76, .11, 1.6], [5.4, .05, .9], [8.9, .025, .4]]) { const o = ctx.createOscillator(), e = ctx.createGain(); o.frequency.value = f * k; e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g, t + .004); e.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(e).connect(ctx.destination); o.start(t); o.stop(t + d) }
  const B = await ctx.startRendering(), n = B.length, out = new DataView(new ArrayBuffer(44 + n * 4)), txt = (o, s) => [...s].forEach((c, i) => out.setUint8(o + i, c.charCodeAt(0)))
  txt(0, 'RIFF'); out.setUint32(4, 36 + n * 4, true); txt(8, 'WAVEfmt '); out.setUint32(16, 16, true); out.setUint16(20, 1, true); out.setUint16(22, 2, true); out.setUint32(24, sr, true); out.setUint32(28, sr * 4, true); out.setUint16(32, 4, true); out.setUint16(34, 16, true); txt(36, 'data'); out.setUint32(40, n * 4, true)
  const C = [B.getChannelData(0), B.getChannelData(1)]; for (let i = 0; i < n; i++) for (let c = 0; c < 2; c++) out.setInt16(44 + i * 4 + c * 2, Math.max(-1, Math.min(1, C[c][i])) * 32767, true)
  const u = new Uint8Array(out.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(s)
}

const ff = list => { const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', ...list], { stdio: 'inherit' }); if (r.status) { console.log('ECHEC ffmpeg'); process.exit(1) } }
const pistes = await sonner(), melange = path.join(SON, 'melange.wav')
ff([...pistes.flatMap(p => ['-i', p.f]), '-filter_complex', pistes.map((p, i) => `[${i}:a]${i < pistes.length - 1 ? 'afade=t=out:st=' + Math.max(0, COUPES[i].duree - .05).toFixed(3) + ':d=0.35,' : ''}adelay=${Math.round(p.debut * 1000)}:all=1[a${i}]`).join(';') + ';' + pistes.map((_, i) => `[a${i}]`).join('') + `amix=inputs=${pistes.length}:normalize=0,afade=t=in:d=0.4,afade=t=out:st=${(DUREE - .8).toFixed(3)}:d=0.8,loudnorm=I=-16:TP=-1.5:LRA=14,aresample=48000[a]`, '-map', '[a]', '-t', String(DUREE), melange])
console.log('bande-son :', melange)
if (!a('son')) {
  const sortie = opt('sortie', path.join(FILM, essai ? 'essai.mp4' : animatique ? 'animatique.mp4' : `bande-annonce-${H}p.mp4`))
  const entrees = COUPES.flatMap(c => c.fixe ? ['-loop', '1', '-framerate', String(IPS), '-t', String(c.duree), '-i', c.fixe] : ['-framerate', String(IPS), '-start_number', String(c.i0), '-t', String(c.duree), '-i', c.motif])
  // étalonnage léger : un peu de contraste, ombres froides et hautes lumières chaudes, coins fermés, grain
  const teinte = "eq=contrast=1.05:saturation=1.03,curves=r='0/0 0.25/0.235 0.75/0.77 1/1':b='0/0.018 0.25/0.262 0.75/0.73 1/0.965',vignette=angle=PI/5.5,noise=c0s=3:c0f=t+u"
  const plans = COUPES.map((c, i) => { const [fe, fs] = c.p.fondu ?? [0, 0]; return `[${i}:v]scale=${L}:${H}:flags=lanczos,setsar=1,fps=${IPS}` + (fe && !plage ? `,fade=t=in:d=${fe}` : '') + (fs && !plage ? `,fade=t=out:st=${(c.duree - fs).toFixed(3)}:d=${fs}` : '') + `[v${i}]` })
  ff([...entrees, '-i', melange, '-filter_complex', plans.join(';') + ';' + COUPES.map((_, i) => `[v${i}]`).join('') + `concat=n=${COUPES.length}:v=1:a=0,${teinte},format=yuv420p[v]`, '-map', '[v]', '-map', `${COUPES.length}:a`, '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', String(DUREE), sortie])
  console.log(`film : ${sortie} (${DUREE.toFixed(1)} s, ${COUPES.filter(c => c.fixe).length} plans en image fixe)`)
}
