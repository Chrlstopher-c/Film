// Le jeu sans image, sous Node : le vrai quartier, ses collisions, le vrai corps, les vrais gestes, la foule, le trafic et le récit.
// L'interface et les séquences sont remplacées par des doublures qui notent ce que le joueur lirait, avec leurs vraies durées.
import { createServer, type ViteDevServer } from 'vite'
import fs from 'node:fs'
import { fileURLToPath } from 'node:url'

const JEU = fileURLToPath(new URL('../../', import.meta.url))

export interface Reponses { [titre: string]: number }
export interface Banc {
  jeu: any; M: any; scenario: any; textes: any; serveur: ViteDevServer; t: number
  journal: { t: number; genre: string; texte: string }[]
  invite: string
  appuis: Set<string>; tenus: Set<string>
  /** choix imposés, par identifiant de choix du récit */ reponses: Reponses
  pas(dt?: number): Promise<void>
  fermer(): Promise<void>
}

export async function monter(noms = ['trafic', 'foule', 'corps', 'interactions', 'recit'], qualite = 'legere'): Promise<Banc> {
  const serveur = await createServer({ root: JEU, configFile: false, logLevel: 'error', appType: 'custom', server: { middlewareMode: true, hmr: false, watch: null }, optimizeDeps: { noDiscovery: true, include: [] } })
  const charger = (f: string) => serveur.ssrLoadModule(f) as Promise<any>
  globalThis.fetch = (async (u: any) => { const f = JEU + 'public/' + String(u).replace(/^\.\//, ''); return fs.existsSync(f) ? new Response(fs.readFileSync(f)) : new Response(null, { status: 404 }) }) as typeof fetch
  const avertir = console.warn; console.warn = (...a: unknown[]) => { if (!/volumes de lumière|absent/.test(String(a[0]))) avertir(...a) }
  const THREE = await charger('three')
  const [{ Jeu }, { Bus }, { Jour }, { Monde, plan }, { Magasin }, { Joueur }] = await Promise.all(['/src/noyau/jeu.ts', '/src/noyau/bus.ts', '/src/noyau/jour.ts', '/src/monde/chargeur.ts', '/src/rendu/lots.ts', '/src/joueur/joueur.ts'].map(charger))
  const scenario = JSON.parse(fs.readFileSync(JEU + 'donnees/recit.json', 'utf8')), textes = JSON.parse(fs.readFileSync(JEU + 'donnees/dialogues.json', 'utf8')), films = JSON.parse(fs.readFileSync(JEU + 'donnees/sequences.json', 'utf8'))
  // tout réglage du nuanceur que le jeu écrit existe : le banc ne dessine rien
  const v3 = () => new THREE.Vector3(), reglages: Record<string, { value: any }> = {}, u = new Proxy(reglages, { get: (o, k: string) => o[k] ??= { value: new THREE.Vector4() } })
  const moteur: any = { u, ciel: v3(), ambre: v3(), feu: v3(), sources: [], avantRendu: [], avantOmbre: [], opaques: new THREE.Group(), ombres: new THREE.Group(), transparents: new THREE.Group(), camera: new THREE.PerspectiveCamera(), volumes() { } }
  const appuis = new Set<string>(), tenus = new Set<string>()
  const entrees: any = { avance: 0, cote: 0, course: false, regardX: 0, regardY: 0, zoom: 0, actif: true, verrou: false, tactile: false, lire() { }, fin() { appuis.clear() }, presse: (...c: string[]) => c.some(x => appuis.has(x)), tenu: (...c: string[]) => c.some(x => tenus.has(x)), appuyer: (c: string) => appuis.add(c), maintenir() { } }
  const jeu: any = Object.create(Jeu.prototype)
  Object.assign(jeu, { bus: new Bus(), services: {}, jour: new Jour(), moteur, magasin: new Magasin(moteur), entrees, modules: [], pause: false, temps: 0, ips: 60, cameraTenue: false, allure: 30, minuterie: true, r: { qualite, base: './', taille: 256, auto: false } })
  jeu.monde = new Monde(moteur, jeu.magasin, './')
  await jeu.monde.charger(() => { })
  const p = await jeu.monde.piece('anselme'), ex = jeu.magasin.lot(p).ajouter(); ex.fixe = false
  jeu.joueur = new Joueur(ex, jeu.monde.collisions); jeu.joueur.aller(plan.joueur.x, plan.joueur.y, plan.joueur.z, plan.joueur.cap)

  const banc: Banc = { jeu, M: null, scenario, textes, serveur, t: 0, journal: [], invite: '', appuis, tenus, reponses: {}, pas: null as any, fermer: async () => { console.warn = avertir; await serveur.close() } }
  const noter = (genre: string, texte: string) => banc.journal.push({ t: banc.t, genre, texte })
  const delais: { t: number; f: () => void }[] = []
  const apres = <T>(s: number, v?: T) => new Promise<T>(ok => delais.push({ t: banc.t + s, f: () => ok(v as T) }))
  jeu.services.ihm = {
    invite(t: string | null) { const n = t ?? ''; if (n && n !== banc.invite) noter('invite', n); banc.invite = n },
    soustitre: (qui: string, texte: string) => noter('soustitre', qui + ' ' + texte), avis() { },
    lire: (titre: string) => { noter('document', titre); return apres(3) },
    choix: (titre: string, options: string[]) => { const id = Object.keys(textes.choix).find(k => textes.choix[k].titre === titre); const i = (id !== undefined ? banc.reponses[id] : undefined) ?? 0; noter('choix', `${id ?? titre} -> ${i}`); return apres(2, Math.min(i, options.length - 1)) },
    fondu: (_: number, s: number) => apres(s), carton: (_: string, sous: string) => { noter('carton', sous); return apres(3.5) }, cinema() { }, racine: null,
  }
  jeu.services.sequences = { enCours: null as string | null, jouer(id: string) { noter('sequence', id); this.enCours = id; const d = films.sequences[id].plans.reduce((s: number, x: any) => s + x.duree, 0); return apres(d).then(() => { this.enCours = null }) }, passer() { } }
  jeu.services.son = { jouer: (nom: string) => noter('son', nom), demarrer: async () => { }, volume() { } }
  jeu.bus.sur('avis', (a: any) => noter('avis:' + (a.genre ?? 'info'), a.texte))
  jeu.bus.sur('parole', (p2: any) => noter('parole', `${p2.qui} : ${p2.texte}`))
  jeu.bus.sur('agir', (c: any) => noter('agir', `${c.action} ${c.info.recit ?? ''} ${c.pos.x.toFixed(1)} ; ${c.pos.z.toFixed(1)} q=${c.info.qualite?.toFixed(2) ?? ''} joueur ${jeu.joueur.pos.x.toFixed(1)} ; ${jeu.joueur.pos.z.toFixed(1)}`))
  jeu.bus.sur('objectif', (o: any) => { if (o) noter('objectif', `${o.titre} : ${o.texte}`) })

  const defs = await Promise.all(noms.map(async n => (await charger(`/src/${{ trafic: 'monde', foule: 'monde', ecosysteme: 'monde', organisations: 'monde', marche: 'monde', scenes: 'monde', corps: 'joueur', interactions: 'joueur', porteuse: 'joueur', recit: 'recit' }[n]}/${n}.module.ts`)).default))
  for (const d of defs.sort((a, b) => a.ordre - b.ordre)) { const m = await d.installer(jeu); if (m) jeu.brancher(m) }
  banc.M = jeu.services.recit?.moteur
  banc.pas = async (dt = .05) => {
    banc.t += dt
    for (let i = delais.length - 1; i >= 0; i--) if (delais[i].t <= banc.t) delais.splice(i, 1)[0].f()
    await null; await null; await null
    jeu.avancer(dt)
  }
  return banc
}
