// Le récit sous Node, à travers son module : node --test essais/recit/recit.test.ts
// Dix chapitres avec de faux services, puis avec aucun ; reprise de la sauvegarde et des modules inscrits.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import * as THREE from 'three'
import scenario from '../../donnees/recit.json' with { type: 'json' }
import textes from '../../donnees/dialogues.json' with { type: 'json' }
import sequences from '../../donnees/sequences.json' with { type: 'json' }
import definition, { type ServiceRecitEtendu } from '../../src/recit/recit.module.ts'
import { verifier } from '../../src/recit/moteur.ts'
import { Bus } from '../../src/noyau/bus.ts'
import type { Scenario, Textes } from '../../src/recit/types.ts'

const sc = scenario as unknown as Scenario, tx = textes as unknown as Textes, DT = .1
const etapes = sc.chapitres.flatMap(c => c.etapes)

/** un jeu sans moteur : un joueur qu'on déplace, un bus, une heure */
function monde(avecServices: boolean, fin: number) {
  const vu = { cibles: new Set<any>(), repliques: 0, documents: 0, choix: 0, sequences: [] as string[], acteurs: 0, sons: 0, etapes: [] as string[] }
  const presses = new Set<string>()
  const joueur = { pos: new THREE.Vector3(-5, 0, -44), vitesse: 0, marche: 1.4, course: 3, lacet: 0, geste: null as string | null, ex: { lot: { piece: { clips: [] } } }, aller(x: number, y: number, z: number) { this.pos.set(x, y, z) } }
  const jeu: any = { bus: new Bus(), services: {}, joueur, jour: { heure: 5.67, courant: 1, purge: 0 }, monde: { poses: [] }, r: { auto: false }, entrees: { presse: (...k: string[]) => k.some(x => presses.has(x)) } }
  jeu.bus.sur('parole', () => vu.repliques++); jeu.bus.sur('etape', (id: string) => vu.etapes.push(id))
  if (avecServices) {
    const oui = <T>(v?: T) => Promise.resolve(v as T)
    const acteur = () => ({ regarder() { }, pos: new THREE.Vector3(), piece: 'x' })
    jeu.services = {
      corps: { dette: 12520, lignes: [], payer(t: number) { this.dette += t }, gagner(t: number) { this.dette -= t }, recharger: () => 1, boire() { }, depenser() { }, etat() { return { dette: this.dette } }, reprendre(e: any) { this.dette = e.dette } },
      ihm: { invite() { }, soustitre() { vu.repliques++ }, avis() { }, lire: () => { vu.documents++; return oui() }, fondu: () => oui(), carton: () => oui(), cinema() { }, choix: (titre: string) => { vu.choix++; const id = Object.keys(tx.choix).find(k => tx.choix[k].titre === titre); return oui(id === 'fin' ? fin : id === 'somme' ? 1 : 0) } },
      sequences: { enCours: null, jouer: (id: string) => { vu.sequences.push(id); return oui() }, passer() { } },
      foule: { proche: () => [], creer: () => { vu.acteurs++; return acteur() }, retirer() { } },
      interactions: { cible: null, ajouter(c: any) { vu.cibles.add(c); return () => vu.cibles.delete(c) } },
      son: { jouer() { vu.sons++ } }, particules: { bouffee() { } }
    }
  }
  const m = definition.installer(jeu) as { avancer(dt: number): void }, recit = jeu.services.recit as ServiceRecitEtendu
  return { jeu, m, recit, vu, presses, fin }
}
type Monde = ReturnType<typeof monde>

/** un joueur qui suit l'objectif et utilise ce que l'étape demande */
async function derouler(w: Monde, aChaqueEtape?: () => void, aChaqueImage?: () => void) {
  const { jeu, m, recit, presses } = w, M = recit.moteur, chapitres = new Set<string>()
  let derniere = '', depuis = 0, t = 0, geste = 0
  for (let i = 0; i < 90000; i++) {
    m.avancer(DT); t += DT; await null; await null
    if (recit.etape !== derniere) { derniere = recit.etape; depuis = t; chapitres.add(recit.moteur.etat.chapitre); aChaqueEtape?.() }
    aChaqueImage?.()
    if (recit.etape === '10.fin' && M.libre) return { chapitres, t }
    assert.ok(t - depuis < 400, `bloqué à ${recit.etape} : ${JSON.stringify(recit.objectif)}`)
    const o = recit.objectif; if (!M.libre || !o?.pos) continue
    const e = etapes.find(x => x.id === recit.etape)!, f = e.fin
    jeu.joueur.pos.set(o.pos.x, o.pos.y, o.pos.z)
    if (f.immobile || f.atteindre) continue
    // un vrai geste du quartier : le joueur l'annonce, comme la pelle
    if (f.agir?.geste && jeu.services.interactions) { jeu.bus.dire('agir', { action: f.agir.geste, nom: f.agir.nom, pos: o.pos, info: {}, distance: 0 }); continue }
    const prefixes = f.agir ? ['fin'] : f.repeter ? ['rep'] : f.rythme ? ['lancer:'] : f.porter ? ['prendre', 'poser'] : []
    const nom = (f.agir ?? f.repeter)?.lieu, cap = nom ? sc.lieux[nom].cap : undefined
    if (cap !== undefined) { jeu.joueur.pos.x += Math.sin(cap * Math.PI / 180) * .2; jeu.joueur.pos.z += Math.cos(cap * Math.PI / 180) * .2 }
    if (jeu.services.interactions && (f.rythme || f.porter)) {
      // avec les gestes, la pelle et les caisses sont celles du quartier : le joueur les annonce
      if ((geste += DT) < 1.6) continue
      geste = 0
      const dire = (action: string, info: object) => jeu.bus.dire('agir', { action, nom: action, pos: o.pos, info, distance: 0 })
      if (f.rythme) dire('pelletee', { ouverte: true, qualite: .8 }); else dire('livraison', { compte: +(recit.drapeaux.caisses ?? 0) + 1 })
    } else if (jeu.services.interactions) {
      const c = [...w.vu.cibles].find(c => prefixes.some(p => String(c.info.recit).startsWith(p)) && c.actif())
      if (c) jeu.bus.dire('agir', { action: c.action, nom: c.nom, pos: c.pos, info: c.info, distance: 0 })
    } else if (prefixes.length) {
      // sans interactions, c'est la touche E du module ; devant une porte, seulement quand elle est ouverte
      const etat = (M as any).m
      if (!f.rythme || (etat.ouvert && etat.lance !== etat.cycle)) { presses.add('KeyE'); m.avancer(1e-3); presses.clear() }
    }
  }
  assert.fail(`jamais fini : ${recit.etape}`)
}

test('les données renvoient toutes à quelque chose qui existe', () => {
  assert.deepEqual(verifier(sc, tx, Object.keys((sequences as any).sequences)), [])
  assert.equal(sc.chapitres.length, 10)
})

for (const avec of [true, false]) for (const [fin, nom] of [[0, 'restitution'], [1, 'meule']] as const) {
  test(`dix chapitres ${avec ? 'avec de faux services' : 'sans aucun service'}, fin ${nom}`, async () => {
    const w = monde(avec, fin); if (!avec) w.recit.moteur.forcer = { fin }
    const x = await derouler(w)
    assert.equal(x.chapitres.size, 10)
    assert.equal(w.recit.drapeaux.fin, nom)
    if (avec) { assert.ok(w.vu.sequences.includes('ouverture') && w.vu.sequences.length >= 8); assert.ok(w.vu.documents > 0 && w.vu.choix > 0 && w.vu.acteurs > 0 && w.vu.repliques > 220) }
  })
}

test('la sauvegarde reprend le corps et les modules inscrits, même à chaque étape', async () => {
  let w = monde(true, 0)
  const marche = { n: 0, etat() { return { n: this.n } }, reprendre(e: any) { this.n = e.n } }
  const panne = { etat() { throw new Error('panne voulue') }, reprendre() { } }
  w.jeu.services.sauvables = { marche, panne }
  const avertir = console.warn; console.warn = () => { }
  try {
    let premiere = true
    await derouler(w, () => {
      // vue une image trop tard, l'entrée de la première étape a déjà commencé : la sauvegarde rend alors le repère
      if (premiere) { premiere = false; return }
      marche.n++
      const s = w.recit.sauver(), n = marche.n, dette = w.jeu.services.corps.dette, etape = w.recit.etape
      marche.n = -1; w.jeu.services.corps.dette = 0
      w.recit.charger(s)
      assert.equal(marche.n, n); assert.equal(w.jeu.services.corps.dette, dette); assert.equal(w.recit.etape, etape)
    })
  } finally { console.warn = avertir }
})

test('un état dont le module est absent est gardé, puis rendu quand il arrive', () => {
  const a = monde(false, 0); a.jeu.services.sauvables = { marche: { etat: () => ({ n: 7 }), reprendre() { } } }
  a.m.avancer(DT)
  const b = monde(false, 0); b.recit.charger(a.recit.sauver())
  assert.deepEqual(JSON.parse(b.recit.sauver()).autres, { marche: { n: 7 } })
  let rendu = 0; b.jeu.services.sauvables = { marche: { etat: () => ({ n: rendu }), reprendre: (e: any) => { rendu = e.n } } }
  b.m.avancer(DT)
  assert.equal(rendu, 7)
})

test('rien avant le départ, et une reprise au milieu d’une étape ne fait pas payer deux fois', async () => {
  assert.equal(monde(true, 0).recit.sauver(), '')
  const temoin = monde(true, 0); await derouler(temoin)
  for (const delai of [3, 25, 90]) {
    const w = monde(true, 0); let etape = '', n = 0
    await derouler(w, undefined, () => {
      if (w.recit.etape !== etape) { etape = w.recit.etape; n = 0 }
      if (++n === delai) { const dette = w.jeu.services.corps.dette; w.recit.charger(w.recit.sauver()); assert.ok(w.jeu.services.corps.dette <= dette, `${etape} : la reprise a fait payer`) }
    })
    assert.equal(w.jeu.services.corps.dette, temoin.jeu.services.corps.dette, `reprise à l'image ${delai} de chaque étape`)
  }
})

test('ce qui se compte ou gèle se lit dans l’objectif', () => {
  const w = monde(false, 0), M = w.recit.moteur
  for (const [etape, motif] of [['5.tenir', /\(\d+ s sur 18\)/], ['5.noir', /Joints : \d+ %/], ['4.quai', /sur 3\)/]] as const) {
    w.recit.allerA(etape)
    for (let i = 0; i < 600 && !motif.test(w.recit.objectif?.texte ?? ''); i++) { w.m.avancer(DT); M.passer() }
    assert.match(w.recit.objectif!.texte, motif, etape)
  }
})
