// node --test essais/son/moteurs.test.ts : les rouleurs ont un moteur, les voix ont un plafond, un contexte hors ligne n'est pas « repris ».
// Les sources du jeu importent sans extension : on les charge à travers Vite.
import { test, after } from 'node:test'
import assert from 'node:assert/strict'
import { fileURLToPath } from 'node:url'
import { createServer } from 'vite'

const serveur = await createServer({ root: fileURLToPath(new URL('../..', import.meta.url)), configFile: false, logLevel: 'silent', server: { middlewareMode: true, hmr: false, ws: false, watch: null }, appType: 'custom', optimizeDeps: { noDiscovery: true } })
after(() => serveur.close())
const son = await serveur.ssrLoadModule('/src/son/index.ts'), sonorisation = await serveur.ssrLoadModule('/src/son/sonorisation.ts'), trafic = await serveur.ssrLoadModule('/src/monde/trafic.ts')

/** un contexte audio muet : tout nœud accepte tout */
function contexte(horsLigne: boolean) {
  const compte = { reprises: 0 }
  const reglage = () => new Proxy({ value: 0 } as any, { get: (o, k) => k in o ? o[k] : () => undefined })
  const noeud = (): any => new Proxy({} as any, { get: (o, k) => { if (k === 'then') return undefined; if (!(k in o)) o[k] = /^(connect|disconnect|start|stop)$/.test(String(k)) ? () => undefined : /^set(Position|Orientation|PeriodicWave|ValueCurve)/.test(String(k)) ? () => undefined : reglage(); return o[k] } })
  const ctx: any = new Proxy({ sampleRate: 8000, currentTime: 0, destination: noeud(), listener: noeud(), resume: () => { compte.reprises++; return Promise.resolve() },
    createBuffer: (c: number, n: number, sr: number) => { const d = Array.from({ length: c }, () => new Float32Array(n)); return { duration: n / sr, length: n, sampleRate: sr, numberOfChannels: c, getChannelData: (i: number) => d[i], copyToChannel: (a: Float32Array, i: number) => d[i].set(a.subarray(0, n)) } },
    createPeriodicWave: () => ({}), ...(horsLigne && { startRendering: () => Promise.resolve() }) } as any, { get: (o, k) => k in o ? o[k] : typeof k === 'string' && k.startsWith('create') ? () => noeud() : undefined })
  return { ctx, compte }
}

test('chaque rouleur du trafic a un moteur qui existe dans la banque', () => {
  assert.equal(trafic.ROULEURS.length, 10)
  for (const n of trafic.ROULEURS) assert.ok(sonorisation.PIECES_SONORES.includes(n), n)
})

test('resume() : jamais sur un contexte hors ligne, toujours sur un contexte vivant', async () => {
  for (const [horsLigne, attendu] of [[true, 0], [false, 2]] as const) {
    const { ctx, compte } = contexte(horsLigne)
    const a = son.Son.demarrer({ contexte: ctx }); son.Son.demarrer()
    assert.equal(compte.reprises, attendu, horsLigne ? 'hors ligne' : 'vivant')
    await a; son.Son.arreter()
  }
})

test('jamais plus de voix que le plafond, quoi qu on demande', async () => {
  const { ctx } = contexte(true)
  await son.Son.demarrer({ contexte: ctx })
  const noms = Object.keys(son.COUPS)
  for (let i = 0; i < 80; i++) son.Son.boucle(noms[(i * 7) % noms.length], { position: [(i % 9) - 4, 0, -2 - (i % 13)] })
  for (let i = 0; i < 80; i++) son.Son.jouer(noms[i % noms.length], { position: [0, 0, -3] })
  son.Son.ambiance({ hauteur: 8, pression: 1, heure: 12, densite: 1 })
  son.Son.moteur.programmer(.3)
  const s = son.Son.stats()
  assert.ok(s.voix + s.couches <= son.VOIX_MAX, JSON.stringify(s))
  assert.ok(s.voix > 0)
  son.Son.arreter()
})
