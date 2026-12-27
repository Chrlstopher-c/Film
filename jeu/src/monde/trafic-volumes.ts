// Vehicules tenus par le module tant que leur piece d'atelier manque : silhouettes aux cotes des fiches, roues et helices en rotor.
// Repere d'une piece : +z vers l'avant, y = 0 au roulement (sous les galets pour la rame, a la flottaison pour la peniche).
import * as THREE from 'three'
import { Fabrique } from '../rendu/fabrique'
import type { Ancre, Emetteur, Lampe, Piece } from '../rendu/piece'

// matieres de production/atelier/matieres.json
const LAITON = 0, CUIVRE = 2, BRONZE = 3, FER = 4, FONTE = 5, POLI = 7, TOLE = 8, ROUILLE = 9, ZINC = 10, NOIR = 12, VERT = 13, ROUGE = 14, CREME = 15, BLEU = 16, VITRE = 27, CHARBON = 28, TOILE = 31, AMBRE = 26, LAMPE = 36, SIGNAL = 39, TROU = 42
type V = [number, number, number]
interface O { ao?: number; usure?: number; suie?: number }
interface Rotor { pos: V; axe: V; genre: 1 | 2; v: number; a: number; f: number }

class Atelier {
  F = new Fabrique(); lampes: Lampe[] = []; emetteurs: Emetteur[] = []; ancres: Ancre[] = []; rotors: Rotor[] = []; private plages: [number, number, number][] = []
  /** un os tournant ou coulissant ; les sommets crees par « dessin » lui sont lies */
  os(r: Rotor, dessin: () => void) { this.rotors.push(r); const a = this.F.p.length / 3; dessin(); this.plages.push([a, this.F.p.length / 3, this.rotors.length]) }
  boite(x: number, y: number, z: number, l: number, h: number, p: number, m: number, o: O = {}) { this.F.boite(x, y, z, l, h, p, m, o) }
  private sommet(p: THREE.Vector3, n: THREE.Vector3, u: number, v: number, m: number, o: O) { return this.F.sommet(p.x, p.y, p.z, n.x, n.y, n.z, u, v, m, o.ao ?? 1, o.usure ?? 0, o.suie ?? 0) }
  /** tube ou cone entre deux points, avec ou sans fonds */
  tube(a: V, b: V, r0: number, m: number, o: O = {}, r1 = r0, n = 12, fonds = true) {
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), L = d.length(); d.normalize()
    const u = new THREE.Vector3(Math.abs(d.y) > .9 ? 1 : 0, Math.abs(d.y) > .9 ? 0 : 1, 0).cross(d).normalize(), v = d.clone().cross(u), k: number[] = [], p = new THREE.Vector3(), nm = new THREE.Vector3()
    for (let i = 0; i <= n; i++) { const t = i / n * Math.PI * 2; nm.copy(u).multiplyScalar(Math.cos(t)).addScaledVector(v, Math.sin(t)); k.push(this.sommet(p.copy(A).addScaledVector(nm, r0), nm, i / n * 6.28 * r0, 0, m, o), this.sommet(p.copy(B).addScaledVector(nm, r1), nm, i / n * 6.28 * r1, L, m, o)) }
    for (let i = 0; i < n; i++) this.F.i.push(k[i * 2], k[i * 2 + 2], k[i * 2 + 3], k[i * 2], k[i * 2 + 3], k[i * 2 + 1])
    if (fonds) for (const [C, r, s] of [[A, r0, -1], [B, r1, 1]] as const) {
      if (r < .001) continue
      nm.copy(d).multiplyScalar(s); const c = this.sommet(C, nm, 0, 0, m, o), q: number[] = []
      for (let i = 0; i <= n; i++) { const t = i / n * Math.PI * 2; p.copy(C).addScaledVector(u, Math.cos(t) * r).addScaledVector(v, Math.sin(t) * r); q.push(this.sommet(p, nm, Math.cos(t) * r, Math.sin(t) * r, m, o)) }
      for (let i = 0; i < n; i++) this.F.i.push(c, q[i], q[i + 1])
    }
  }
  /** fuseau le long de z : couples [z, rayon] */
  fuseau(y: number, profil: [number, number][], m: number, o: O = {}, n = 16) { for (let i = 1; i < profil.length; i++) this.tube([0, y, profil[i - 1][0]], [0, y, profil[i][0]], profil[i - 1][1], m, o, profil[i][1], n, false) }
  /** quatre coins donnes dans le sens direct vus de l'exterieur */
  pan(a: V, b: V, c: V, d: V, m: number, o: O = {}) { this.F.quad(a, b, c, d, m, o) }
  /** roue a rayons d'axe x : elle tourne a la vitesse du vehicule */
  roue(x: number, y: number, z: number, r: number, vitesse: number, m = FONTE, rayons = 6) {
    this.os({ pos: [x, y, z], axe: [1, 0, 0], genre: 1, v: vitesse / (2 * Math.PI * r), a: 0, f: 0 }, () => {
      this.tube([x - .06, y, z], [x + .06, y, z], r, m, { usure: .6 }, r, 18, false); this.tube([x - .065, y, z], [x + .065, y, z], r - .07, FER, { suie: .5 }, r - .07, 18, false)
      for (let i = 0; i < rayons; i++) { const t = i / rayons * Math.PI * 2; this.tube([x, y, z], [x, y + Math.cos(t) * (r - .05), z + Math.sin(t) * (r - .05)], .028, m, {}, .022, 5, false) }
      this.tube([x - .09, y, z], [x + .09, y, z], r * .22, LAITON, { suie: .4 }); this.tube([x + Math.sign(x) * .1, y + r * .45, z], [x + Math.sign(x) * .14, y + r * .45, z], .05, POLI)
    })
  }
  /** lanterne : boitier de laiton, verre allume, faisceau vers dz */
  lampe(x: number, y: number, z: number, puissance: number, portee: number, angle = 70, dz = 1, rouge = false) {
    this.lampes.push({ pos: [x, y, z + .08 * dz], dir: [0, -.12, dz], os: 0, puissance, couleur: rouge ? [1, .08, .03] : [1, .62, .27], portee, angle, ombre: false, groupe: 'rue' })
    this.tube([x, y, z - .12 * dz], [x, y, z + .03 * dz], .13, rouge ? FER : LAITON, { suie: .3 }, .16); this.tube([x, y, z + .03 * dz], [x, y, z + .06 * dz], .12, rouge ? SIGNAL : LAMPE)
  }
  jet(genre: string, pos: V, dir: V, debit: number, taille: number, vitesse: number, rythme: number) { this.emetteurs.push({ pos, dir, os: 0, genre, debit, taille, vitesse, rythme }) }
  attelage(y: number, z: number) { this.ancres.push({ genre: 'attelage', pos: [0, y, z], dir: [0, 0, Math.sign(z)], droite: [1, 0, 0], os: 0 }) }
  finir(nom: string): Piece {
    const P = this.F.finir(nom, 'vehicule'); P.lampes.push(...this.lampes); P.emetteurs.push(...this.emetteurs); P.ancres.push(...this.ancres)
    if (!this.rotors.length) return P
    // meme format que l'atelier : une ligne de reglage des rotors, puis une image au repos
    const nb = this.rotors.length + 1, w = nb * 3, M = new Float32Array(w * 2 * 4)
    this.rotors.forEach((r, i) => M.set([...r.pos, r.genre, ...r.axe, r.v, r.a, r.f, 0, 0], (i + 1) * 12))
    for (let i = 0; i < nb; i++) { const k = w * 4 + i * 12; M[k] = M[k + 5] = M[k + 10] = 1 }
    const pos = P.attributs.aPos.array as Uint16Array
    for (const [a, b, os] of this.plages) for (let i = a; i < b; i++) pos[i * 4 + 3] = os
    P.os = Array.from({ length: nb }, (_, i) => ({ nom: i ? 'rotor_' + i : 'fixe', parent: 0, pos: [0, 0, 0], axe: [0, 1, 0] }))
    P.matrices = M; P.mouvement = new THREE.DataTexture(M, w, 2, THREE.RGBAFormat, THREE.FloatType); P.mouvement.needsUpdate = true
    return P
  }
}

/** la tete du convoi : chaudiere piquee du nez, cheminee penchee, deux pignons bas (BES-ROUL-MINE) */
function motrice(A: Atelier) {
  const v = 1.2, pente = Math.tan(6.8 * Math.PI / 180), axe = (z: number) => 1.95 - (z - .9) * pente
  A.boite(0, .72, 0, 2.2, .24, 8.4, FER, { suie: .5 }); for (const x of [-1.12, 1.12]) A.boite(x, .72, 0, .06, .3, 8.4, LAITON, { suie: .6 })
  A.tube([0, axe(-1.6), -1.6], [0, axe(3.3), 3.3], .78, NOIR, { suie: .5, usure: .5 }, .78, 20)
  for (const z of [-1.2, -.1, 1, 2.1]) A.tube([0, axe(z - .05), z - .05], [0, axe(z + .05), z + .05], .81, LAITON, { suie: .5 }, .81, 20, false)
  // boite a fumee et visage de fonte : deux hublots, une bouche de grille
  A.tube([0, axe(3.3), 3.3], [0, axe(3.95), 3.95], .84, FONTE, { suie: .7 }, .84, 20); A.tube([0, axe(3.95), 3.95], [0, axe(4.05), 4.05], .66, FER, { usure: .6 }, .6, 20)
  for (const x of [-.27, .27]) { A.tube([x, axe(4) + .16, 4], [x, axe(4) + .16, 4.1], .15, LAITON); A.tube([x, axe(4) + .16, 4.1], [x, axe(4) + .16, 4.115], .09, AMBRE) }
  for (let k = -2; k <= 2; k++) A.boite(k * .14, axe(4) - .42, 4.07, .06, .26, .06, BRONZE)
  // cheminee penchee, dome, soupape, cloche
  A.tube([0, axe(3) + .7, 3], [-.14, 3.42, 3.22], .2, NOIR, { suie: .9 }); A.tube([-.14, 3.42, 3.22], [-.155, 3.55, 3.245], .29, FONTE, { suie: .8 })
  A.tube([0, axe(1) + .7, 1], [0, axe(1) + 1.02, 1], .3, LAITON, { suie: .4 }); A.tube([0, axe(1) + 1.02, 1], [0, axe(1) + 1.14, 1], .3, LAITON, { suie: .4 }, .08)
  A.tube([0, axe(-.4) + .7, -.4], [0, axe(-.4) + 1.05, -.4], .09, CUIVRE); for (const x of [-.2, .2]) A.tube([x, axe(2) + .72, 2], [x, axe(2) + 1.08, 2], .03, FER)
  A.tube([0, axe(2) + 1.06, 2], [0, axe(2) + .84, 2], .08, BRONZE, {}, .2)
  // cabine et foyer
  A.boite(0, .96, -3, 2.3, 1.1, 2.4, VERT, { suie: .6, usure: .5 }); for (const x of [-1.1, 1.1]) for (const z of [-4.14, -3, -1.86]) A.boite(x, 2.06, z, .1, .72, .1, FER)
  A.boite(0, 2.06, -3.9, 2.1, .72, .1, VERT, { suie: .6 }); for (const x of [-1.12, 1.12]) for (const z of [-3.57, -2.43]) A.boite(x, 2.1, z, .03, .62, .9, VITRE)
  A.tube([0, 1.6, -4.25], [0, 1.6, -1.75], .12, CUIVRE)
  A.boite(0, 2.78, -3, 2.3, .1, 2.8, FER, { suie: .7 }); A.boite(0, 2.88, -3, 1.6, .12, 2.6, FER, { suie: .7 }); A.boite(0, .3, -1.78, 1.4, .5, .12, ROUGE)
  // traverse, tampons, chasse-corps
  A.boite(0, .55, 4.26, 2.3, .34, .2, ROUGE, { usure: .6, suie: .5 }); for (const x of [-.75, .75]) A.tube([x, .72, 4.34], [x, .72, 4.56], .14, POLI)
  for (let k = -5; k <= 5; k++) A.tube([k * .2, .55, 4.34], [k * .23, .08, 4.62 - Math.abs(k) * .05], .035, FER, { usure: .7 }, .035, 5)
  for (const x of [-1.02, 1.02]) {
    for (const z of [-3.2, 2.9]) A.roue(x, .46, z, .46, v)
    for (const z of [-.9, .35]) A.roue(x, .52, z, .52, v, FONTE, 8)
    // pignon de traction, plus bas, dents visibles (module 20)
    A.os({ pos: [x * .8, .34, 1.7], axe: [1, 0, 0], genre: 1, v: v / (2 * Math.PI * .3), a: 0, f: 0 }, () => { A.tube([x * .8 - .06, .34, 1.7], [x * .8 + .06, .34, 1.7], .27, ROUILLE, { usure: .7 }, .27, 18); for (let i = 0; i < 18; i++) { const t = i / 18 * Math.PI * 2; A.tube([x * .8, .34 + Math.cos(t) * .26, 1.7 + Math.sin(t) * .26], [x * .8, .34 + Math.cos(t) * .33, 1.7 + Math.sin(t) * .33], .03, POLI, {}, .018, 4) } })
    // cylindre et bielle qui coulisse avec les roues
    A.tube([x * 1.03, .66, 1.75], [x * 1.03, .66, 2.45], .18, FONTE, { suie: .5 }); A.os({ pos: [x * 1.13, .55, .3], axe: [0, 0, 1], genre: 2, v: v / (2 * Math.PI * .52), a: .2, f: x > 0 ? 0 : .25 }, () => A.tube([x * 1.13, .52, -1.1], [x * 1.13, .62, 1.75], .045, POLI, {}, .045, 6))
  }
  A.lampe(0, axe(3.9) + .98, 3.95, 900, 24); for (const x of [-.95, .95]) A.lampe(x, 1.02, 4.34, 60, 9)
  A.lampe(0, 2.6, -4.3, 30, 7, 120, -1, true)
  A.jet('fumee', [-.155, 3.56, 3.25], [0, .97, -.24], 1.4, .45, 2.2, 1.4); A.jet('suie', [-.155, 3.56, 3.25], [0, .98, -.2], .5, .3, 2.6, .8)
  for (const x of [-1, 1]) A.jet('vapeur', [x * 1.18, .5, 2.4], [x * .7, -.3, .5], .8, .24, 2.4, 1.2)
  A.attelage(.95, -4.32)
}

/** une benne en entonnoir, chargee de houille ; la tringle brillante court de l'une a l'autre */
function benne(A: Atelier) {
  const y0 = .95, y1 = 2.3, a = .72, b = 1.16, c = 2.2, d = 2.72, o = { suie: .6, usure: .7 }
  A.boite(0, .72, 0, 1.9, .2, 5.7, FER, { suie: .6 })
  A.pan([a, y0, c], [a, y0, -c], [b, y1, -d], [b, y1, d], ROUILLE, o); A.pan([-a, y0, -c], [-a, y0, c], [-b, y1, d], [-b, y1, -d], ROUILLE, o)
  A.pan([-a, y0, c], [a, y0, c], [b, y1, d], [-b, y1, d], ROUILLE, o); A.pan([a, y0, -c], [-a, y0, -c], [-b, y1, -d], [b, y1, -d], ROUILLE, o)
  for (const s of [-1, 1]) { for (const z of [-2, -.7, .7, 2]) A.tube([s * a, y0, z], [s * b, y1, z * 1.22], .045, FER, {}, .045, 6); A.tube([s * b, y1, -d], [s * b, y1, d], .06, FONTE, { usure: .8 }, .06, 8); A.tube([s * 1.17, 1.55, -3.3], [s * 1.17, 1.55, 3.3], .03, POLI, {}, .03, 6) }
  for (const z of [-d, d]) A.tube([-b, y1, z], [b, y1, z], .06, FONTE, { usure: .8 }, .06, 8)
  // la houille : un tas a la crete irreguliere, meme dessin d'une benne a l'autre mais jamais lisse
  let g = 41; const al = () => (g = (g * 16807) % 2147483647) / 2147483647
  A.boite(0, 2.02, 0, 2, .18, 4.9, CHARBON)
  for (let k = 0; k < 46; k++) { const z = (al() - .5) * 4.6, x = (al() - .5) * 1.8, h = (1 - Math.abs(x) / 1.3) * (1 - (z / 3) ** 2) * .62, r = .14 + al() * .2; A.tube([x, 2.14 + h * al(), z], [x + (al() - .5) * .2, 2.14 + h + al() * .16, z + (al() - .5) * .2], r, CHARBON, {}, r * .35, 5) }
  for (const x of [-1.02, 1.02]) for (const z of [-1.8, 1.8]) A.roue(x, .42, z, .42, 1.2)
  for (const z of [-2.92, 2.92]) { A.boite(0, .78, z, 1.7, .2, .16, ROUGE, { suie: .7, usure: .6 }); A.tube([0, .95, z], [0, .95, z + Math.sign(z) * .26], .07, POLI) }
  // bec d'acier qui suit la voie en tapotant
  A.tube([0, .75, -2.3], [0, .06, -2.75], .05, POLI, {}, .02, 6)
  A.lampe(.86, 1.02, 3, 14, 5, 130, 1, true)
  A.attelage(.95, 3.18); A.attelage(.95, -3.18)
}

/** fiacre a ressort : barillet et train de laiton a nu, cabine pour deux corps (BES-ROUL-FIAC) */
function fiacre(A: Atelier) {
  const v = 3
  A.boite(0, .46, -.05, 1.02, .14, 2.3, FER, { suie: .4 })
  A.boite(0, .6, -.35, 1.14, .62, 1.2, VERT, { suie: .3, usure: .4 }); A.boite(0, 1.2, -.35, 1.18, .05, 1.24, LAITON)
  for (const x of [-.56, .56]) for (const z of [-.92, -.35, .22]) A.boite(x, 1.22, z, .06, .72, .06, VERT)
  A.boite(0, 1.22, -.92, 1.1, .72, .05, VERT, { suie: .3 }); for (const x of [-.57, .57]) for (const z of [-.64, -.07]) A.boite(x, 1.28, z, .02, .62, .46, VITRE)
  A.boite(0, 1.3, .22, 1.02, .56, .02, VITRE)
  for (let i = 0; i < 6; i++) { const t0 = (i / 6 - .5) * 1.9, t1 = ((i + 1) / 6 - .5) * 1.9, p = (t: number, z: number): V => [Math.sin(t) * .74, 1.55 + Math.cos(t) * .62, z]; A.pan(p(t0, .34), p(t1, .34), p(t1, -1.02), p(t0, -1.02), TOILE, { usure: .5 }); }
  for (const z of [-1.02, -.35, .34]) for (let i = 0; i < 6; i++) { const t0 = (i / 6 - .5) * 1.9, t1 = ((i + 1) / 6 - .5) * 1.9; A.tube([Math.sin(t0) * .75, 1.55 + Math.cos(t0) * .63, z], [Math.sin(t1) * .75, 1.55 + Math.cos(t1) * .63, z], .022, FER, {}, .022, 5) }
  // le barillet, derriere la cabine, tourne lentement ; son train descend vers l'essieu
  A.os({ pos: [0, 1.02, -1.14], axe: [1, 0, 0], genre: 1, v: .12, a: 0, f: 0 }, () => { A.tube([-.42, 1.02, -1.14], [.42, 1.02, -1.14], .25, LAITON, { suie: .2 }, .25, 20); for (let i = 0; i < 8; i++) { const t = i / 8 * Math.PI * 2; A.tube([-.43, 1.02 + Math.cos(t) * .17, -1.14 + Math.sin(t) * .17], [.43, 1.02 + Math.cos(t) * .17, -1.14 + Math.sin(t) * .17], .022, POLI, {}, .022, 5) } })
  for (const [y, z, r, s] of [[.72, -1.1, .15, -2], [.6, -.8, .1, 3]]) A.os({ pos: [.6, y, z], axe: [1, 0, 0], genre: 1, v: s * .12, a: 0, f: 0 }, () => { A.tube([.585, y, z], [.62, y, z], r, LAITON, {}, r, 16); for (let i = 0; i < 12; i++) { const t = i / 12 * Math.PI * 2; A.tube([.6, y + Math.cos(t) * r, z + Math.sin(t) * r], [.6, y + Math.cos(t) * (r + .04), z + Math.sin(t) * (r + .04)], .016, LAITON, {}, .01, 4) } })
  // avant : col de conduite, roue unique, visage de cadran
  A.tube([0, .55, .9], [0, 1.18, .72], .09, FER); A.tube([0, 1.18, .66], [0, 1.18, .84], .2, LAITON); A.tube([0, 1.18, .84], [0, 1.18, .855], .15, CREME); A.boite(0, 1.18, .862, .02, .12, .01, TROU)
  for (const x of [-.6, .6]) A.roue(x, .42, -.6, .42, v, BRONZE, 8)
  A.roue(0, .26, .98, .26, v, FONTE, 5); for (const x of [-.11, .11]) A.tube([x, .26, .98], [x, .78, .82], .03, FER, {}, .03, 6)
  for (const x of [-.55, .55]) A.lampe(x, 1.32, .34, 45, 9)
}

/** fourgon de refonte : noir, tenu propre, un liseré de laiton, le hayon et le bras replie */
function fourgon(A: Atelier) {
  const v = 1.5
  A.boite(0, .58, 0, 1.8, .22, 6.3, FER)
  A.boite(0, .82, -.9, 2.06, 1.62, 4.2, NOIR); A.tube([0, 2.02, -3], [0, 2.02, 1.2], 1.03, NOIR, {}, 1.03, 20)
  for (const x of [-1.045, 1.045]) { A.boite(x, 1.02, -.9, .02, .04, 4.1, LAITON); A.boite(x, 2.2, -.9, .02, .04, 4.1, LAITON); for (let k = 0; k < 4; k++) A.boite(x, 1.3, -2.35 + k * .97, .025, .7, .62, FER) }
  // hayon a deux vantaux, gonds et barre
  for (const x of [-.5, .5]) A.boite(x, .9, -3.03, .96, 1.66, .06, FER); A.tube([-.95, 1.6, -3.1], [.95, 1.6, -3.1], .035, POLI); for (const y of [1.05, 2.3]) for (const x of [-.98, .98]) A.boite(x, y, -3.08, .1, .12, .08, LAITON)
  // le bras, replie sur le toit
  A.tube([.3, 3, -2.7], [.3, 3.22, -.3], .07, POLI); A.tube([.3, 3.22, -.3], [.3, 3.06, 1], .055, POLI); for (const z of [-2.7, -.3]) A.tube([.18, z < -1 ? 3 : 3.22, z], [.42, z < -1 ? 3 : 3.22, z], .1, LAITON)
  A.tube([.3, 3.06, 1], [.3, 2.8, 1.12], .03, FER); A.tube([.3, 2.8, 1.12], [.3, 2.72, 1.04], .03, FER)
  // tete : chaudiere courte, cheminee droite, une seule fenetre
  A.tube([0, 1.42, 1.3], [0, 1.42, 3], .62, NOIR, {}, .62, 20); for (const z of [1.5, 2.2, 2.9]) A.tube([0, 1.42, z - .03], [0, 1.42, z + .03], .64, LAITON, {}, .64, 20, false)
  A.tube([0, 2, 2.6], [0, 2.95, 2.6], .13, NOIR, { suie: .4 }); A.tube([0, 2.95, 2.6], [0, 3.05, 2.6], .18, FER)
  A.tube([0, 1.42, 3], [0, 1.42, 3.08], .4, FER, {}, .34, 20); A.boite(0, 1.32, 3.1, .34, .05, .03, AMBRE)
  A.boite(0, .5, 3.14, 2, .26, .14, FER); for (const x of [-.99, .99]) for (const z of [-2.2, -1.1, 2.1]) A.roue(x, .42, z, .42, v, FER, 8)
  A.lampe(0, 2.2, 3.05, 200, 13); for (const x of [-.85, .85]) A.lampe(x, 2.3, -3.06, 20, 6, 130, -1, true)
  A.jet('fumee', [0, 3.06, 2.6], [0, 1, 0], .6, .2, 1.6, 1)
}

/** rame suspendue : la Bouillotte sans foyer et deux voitures eclairees, galets sur le rail */
function rame(A: Atelier) {
  const v = 4.8
  const suspente = (z: number) => { for (const dz of [-.45, .45]) A.roue(0, .22, z + dz, .22, v, FONTE, 4); A.boite(0, -.02, z, .5, .2, 1.4, FER); for (const x of [-.2, .2]) A.tube([x, .1, z], [x * 2.2, -1.02, z], .07, FONTE, { suie: .4 }) }
  for (const [z, l] of [[-8.9, 7.8], [-.2, 8]]) {
    A.boite(0, -3.5, z, 2.5, .95, l, VERT, { suie: .4, usure: .5 }); A.boite(0, -1.55, z, 2.5, .36, l, CREME, { suie: .5 }); A.boite(0, -1.19, z, 2.68, .12, l + .2, FER, { suie: .6 })
    for (let k = 0; k <= 7; k++) for (const x of [-1.22, 1.22]) A.boite(x, -2.56, z - l / 2 + .08 + k * (l - .16) / 7, .06, 1.02, .14, CREME, { suie: .4 })
    for (const x of [-1.2, 1.2]) A.boite(x, -2.56, z, .02, 1.02, l - .2, VITRE); for (const x of [-1.27, 1.27]) A.boite(x, -2.62, z, .04, .08, l, LAITON)
    for (const d of [-l / 2 + .04, l / 2 - .04]) A.boite(0, -2.56, z + d, 2.4, 1.02, .06, CREME, { suie: .4 })
    A.boite(0, -2.2, z, .5, .1, l - 1.4, AMBRE); for (const d of [-.3, .3]) suspente(z + d * l)
    A.boite(0, -3.62, z, 1.6, .14, l - 1, FER)
  }
  // la Bouillotte : un reservoir calorifuge, sans foyer ni cheminee, le visage en proue
  A.tube([0, -2.35, 4.5], [0, -2.35, 12.1], 1.15, ROUGE, { suie: .4, usure: .4 }, 1.15, 22); for (const z of [5, 6.7, 8.4, 10.1, 11.7]) A.tube([0, -2.35, z - .06], [0, -2.35, z + .06], 1.18, LAITON, {}, 1.18, 22, false)
  A.tube([0, -2.35, 12.1], [0, -2.35, 12.75], 1.15, ROUGE, { suie: .4 }, .5, 22); A.tube([0, -2.35, 12.75], [0, -2.35, 12.82], .46, LAITON)
  for (const x of [-.38, .38]) { A.tube([x, -2.1, 12.62], [x, -2.1, 12.86], .17, LAITON); A.tube([x, -2.1, 12.86], [x, -2.1, 12.875], .1, AMBRE) }
  A.boite(0, -3.62, 8.3, 1.8, .3, 7.4, FER, { suie: .6 }); for (const z of [6, 10.4]) suspente(z)
  A.tube([0, -1.25, 9], [0, -.8, 9], .2, CUIVRE)
  A.lampe(0, -3.1, 12.7, 900, 26); A.lampe(0, -1.7, -12.85, 90, 9, 120, -1, true)
  A.jet('vapeur', [0, -.75, 9], [0, -1, -.3], .5, .3, 1.8, .6); for (const x of [-1, 1]) A.jet('vapeur', [x * .9, -3.6, 9.5], [x * .5, -.8, 0], .7, .25, 2, 1.1)
}

/** peniche halee sur sa chaine : coque plate, crete de houille, maisonnette au dernier tiers */
function peniche(A: Atelier) {
  const o = { suie: .5, usure: .7 }, l = 2.5
  A.boite(0, -.6, 0, l * 2, 1.7, 26, FER, o)
  for (const s of [-1, 1]) {
    const a: V = [-l, -.6, s * 13], b: V = [l, -.6, s * 13], c: V = [.7, -.4, s * 16], d: V = [-.7, -.4, s * 16], h = (p: V, y: number): V => [p[0], y, p[2]]
    if (s > 0) { A.pan(d, c, h(c, 1.5), h(d, 1.5), FER, o); A.pan(c, b, h(b, 1.1), h(c, 1.5), FER, o); A.pan(a, d, h(d, 1.5), h(a, 1.1), FER, o); A.pan(h(a, 1.1), h(d, 1.5), h(c, 1.5), h(b, 1.1), TOLE, o) }
    else { A.pan(c, d, h(d, 1.5), h(c, 1.5), FER, o); A.pan(b, c, h(c, 1.5), h(b, 1.1), FER, o); A.pan(d, a, h(a, 1.1), h(d, 1.5), FER, o); A.pan(h(b, 1.1), h(c, 1.5), h(d, 1.5), h(a, 1.1), TOLE, o) }
    A.tube([0, 1, s * 15.6], [0, 1, s * 16.1], .28, BRONZE)
  }
  for (const x of [-l - .02, l + .02]) { for (const y of [.15, .95]) A.boite(x, y, 0, .06, .08, 26, ROUILLE, { usure: .8 }); for (let k = -12; k <= 12; k += 2) A.boite(x, -.5, k, .05, 1.6, .1, FER) }
  for (const x of [-l + .12, l - .12]) A.boite(x, 1.1, -.0, .18, .2, 26, ROUILLE, o)
  let g = 97; const al = () => (g = (g * 16807) % 2147483647) / 2147483647
  A.boite(0, 1.08, 2.4, 3.9, .14, 17, CHARBON)
  for (let k = 0; k < 110; k++) { const z = -5.6 + al() * 16, x = (al() - .5) * 3.6, h = (1 - Math.abs(x) / 2.3) * Math.sin((z + 5.8) / 16.4 * Math.PI) * 1.25, r = .3 + al() * .45; A.tube([x, 1.1, z], [x + (al() - .5) * .4, 1.2 + h * (.55 + al() * .5), z + (al() - .5) * .4], r, CHARBON, {}, r * .25, 5) }
  A.boite(0, 1.1, -10.2, 2.7, 1.55, 3.2, ROUGE, { suie: .6, usure: .5 }); A.boite(0, 2.65, -10.2, 3, .14, 3.5, FER, { suie: .7 })
  for (const x of [-1.36, 1.36]) for (const z of [-11, -9.4]) { A.boite(x, 1.75, z, .03, .55, .6, AMBRE); A.boite(x, 2.3, z, .06, .06, .72, LAITON) }
  A.boite(0, 1.75, -8.59, 1.6, .55, .03, AMBRE)
  A.tube([.7, 2.75, -11], [.7, 3.9, -11], .17, FER, { suie: .8 }); A.tube([.7, 3.9, -11], [.7, 4.02, -11], .24, FER, { suie: .8 })
  // la chaine monte de l'eau a l'etrave et retombe a la poupe
  for (const s of [-1, 1]) for (let k = 0; k < 14; k++) { const t = (j: number): V => { const u = j / 14; return [0, 1 - 2.2 * (1 - (1 - u) ** 2), s * (16.1 + u * 4)] }; A.tube(t(k), t(k + .82), k % 2 ? .06 : .09, ROUILLE, { usure: .7 }, k % 2 ? .06 : .09, 5) }
  A.os({ pos: [2.6, .9, 0], axe: [1, 0, 0], genre: 1, v: 1.2 / (2 * Math.PI * .2), a: 0, f: 0 }, () => { A.tube([2.52, .9, 0], [2.74, .9, 0], .36, FONTE, {}, .36, 16); for (let i = 0; i < 6; i++) { const t = i / 6 * Math.PI * 2; A.tube([2.63, .9, 0], [2.63, .9 + Math.cos(t) * .5, Math.sin(t) * .5], .06, POLI, {}, .04, 5) } })
  A.tube([0, 1.1, 12.6], [0, 2.6, 12.6], .07, FER); A.lampe(0, 2.75, 12.6, 220, 16); A.lampe(0, 3.05, -8.5, 60, 9, 150); A.lampe(.9, 2.3, -11.85, 20, 7, 140, -1, true)
  A.jet('fumee', [.7, 4.05, -11], [0, 1, 0], 1, .3, 1.6, 1.1); A.jet('vapeur', [-2.3, 1.2, -6], [-1, .3, 0], .5, .3, 1.4, .35)
}

/** aerostat laveur : fuseau de soixante metres a cotes, nacelle vitree, six balais pendus, deux helices (BES-VOL-AERO) */
function aerostat(A: Atelier) {
  const R = 6.6, profil: [number, number][] = [[-30, .25], [-27, 2.4], [-22, 4.4], [-15, 5.8], [-6, R], [6, R], [15, 5.9], [22, 4.6], [27, 2.9], [30, .3]]
  A.fuseau(0, profil, ZINC, { suie: .45, usure: .5 }, 20)
  for (const [z, r] of profil.slice(1, -1)) A.tube([0, 0, z - .12], [0, 0, z + .12], r + .07, ROUILLE, { suie: .5 }, r + .07, 20, false)
  for (let i = 0; i < 8; i++) { const t = i / 8 * Math.PI * 2 + .2; for (let k = 1; k < profil.length; k++) { const [z0, r0] = profil[k - 1], [z1, r1] = profil[k]; A.tube([Math.cos(t) * (r0 + .04), Math.sin(t) * (r0 + .04), z0], [Math.cos(t) * (r1 + .04), Math.sin(t) * (r1 + .04), z1], .09, FER, {}, .09, 4, false) } }
  // nacelle vitree sous le ventre
  A.boite(0, -9.2, 1, 2.8, .9, 20, BLEU, { suie: .5 }); A.boite(0, -7.2, 1, 2.8, .5, 20, FER, { suie: .6 }); A.boite(0, -8.3, 1, 2.6, 1.1, 19.6, VITRE); for (let z = -9; z <= 11; z += 2) for (const x of [-1.38, 1.38]) A.boite(x, -8.3, z, .12, 1.1, .16, LAITON)
  A.boite(0, -7.9, 1, .9, .2, 17, AMBRE); for (const x of [-1.1, 1.1]) for (const z of [-7, 1, 9]) A.tube([x, -6.8, z], [x * 2.6, -5.6, z], .08, FER)
  // six fleches a balais, comme les dents d'un peigne
  for (let k = 0; k < 6; k++) { const z = -10 + k * 4.4, s = k % 2 ? 1 : -1; A.tube([s * .8, -9.1, z], [s * 2.6, -14.5, z - .4], .09, POLI, {}, .09, 6); A.tube([s * 2.6 - 1.1, -14.5, z - .4], [s * 2.6 + 1.1, -14.5, z - .4], .12, FER); for (let i = -5; i <= 5; i++) A.tube([s * 2.6 + i * .2, -14.5, z - .4], [s * 2.6 + i * .24, -15.6, z - .55], .05, FER, {}, .02, 4) }
  // helices a deux pales de 3 m, 200 tours par minute
  for (const x of [-4.6, 4.6]) { A.tube([x * .55, -4.6, -20], [x, -4.6, -23], .14, FER); A.tube([x, -4.6, -22.4], [x, -4.6, -24], .45, LAITON, {}, .25)
    A.os({ pos: [x, -4.6, -24.15], axe: [0, 0, 1], genre: 1, v: 200 / 60 * (x < 0 ? 1 : -1), a: 0, f: 0 }, () => { A.tube([x - 1.5, -4.6, -24.15], [x + 1.5, -4.6, -24.15], .09, TOLE, {}, .22, 6) }) }
  for (const [x, y] of [[0, 5.4], [-5.4, 0], [5.4, 0]]) A.pan([x * .5, y * .5, -23], [x * 1.55, y * 1.55, -28], [x * 1.55, y * 1.55, -30.5], [x * .15, y * .15, -29.5], TOLE, { suie: .5 })
  A.tube([0, 0, 30], [0, -.6, 33], .16, POLI); A.tube([0, -.6, 33], [0, -1.6, 32.7], .14, POLI, {}, .04)
  A.lampe(0, -9, 11.2, 1500, 45, 50); A.lampe(0, -9.6, -9, 80, 12, 160, -1, true)
}

// ----- les rouleurs des files (bestiaire/rouleurs) : largeurs de production/domaines/vehicules/jeu.md -----

/** porteuse de vapeur : une gelule rivee, museau bas, lance repliee en trois, cadran large au flanc */
function porteuse(A: Atelier) {
  const v = 1.8
  A.boite(0, .5, 0, 1.1, .14, 3, FER, { suie: .5 })
  A.tube([0, 1.12, -1.35], [0, .98, 1.3], .52, VERT, { suie: .4, usure: .5 }, .46, 18)
  A.tube([0, 1.12, -1.55], [0, 1.12, -1.35], .28, VERT, {}, .52, 18); A.tube([0, .98, 1.3], [0, .96, 1.62], .46, VERT, {}, .16, 18)
  for (const z of [-1.1, -.35, .4, 1.1]) A.tube([0, 1.05 - z * .053, z - .04], [0, 1.05 - z * .053, z + .04], .545, LAITON, { suie: .5 }, .545, 18, false)
  A.tube([0, 1.6, -1.1], [0, 2.22, -.6], .07, CUIVRE); A.tube([0, 2.22, -.6], [0, 1.76, .35], .06, CUIVRE); A.tube([0, 1.76, .35], [0, 2.26, 1.1], .05, CUIVRE); A.tube([0, 2.26, 1.1], [0, 2.3, 1.45], .06, LAITON, {}, .02)
  A.tube([.5, 1.15, -.1], [.6, 1.15, -.1], .34, LAITON); A.tube([.6, 1.15, -.1], [.615, 1.15, -.1], .29, CREME); A.boite(.63, 1.12, -.02, .015, .06, .2, TROU)
  for (const x of [-.66, .66]) for (const z of [-1, 1]) A.roue(x, .36, z, .36, v, FONTE, 8)
  A.lampe(0, .8, 1.55, 90, 10); A.jet('vapeur', [-.4, .5, -1.2], [-.6, -.3, -.4], .5, .2, 1.4, .7)
}

/** triporteur : huit caisses basses entre les deux roues avant, un buste penche dessus */
function triporteur(A: Atelier) {
  const v = 2.5
  A.boite(0, .25, .35, .84, .08, 1.1, FER)
  for (let k = 0; k < 8; k++) { const x = (k % 2 ? .2 : -.2), z = .02 + Math.floor(k / 2) * .24; A.boite(x, .33, z, .34, .3, .2, k % 3 ? TOLE : ROUILLE, { usure: .7, suie: .3 }); A.boite(x, .63, z, .1, .04, .05, LAITON) }
  for (const x of [-.5, .5]) A.roue(x, .34, .45, .34, v, FER, 8)
  A.roue(0, .3, -.82, .3, v, FER, 6); A.tube([0, .3, -.82], [0, .95, -.55], .05, FER); A.tube([0, .9, -.55], [0, 1.45, -.2], .2, LAITON, { suie: .4, usure: .5 }, .16)
  A.tube([0, 1.55, -.2], [0, 1.78, .02], .12, BRONZE); A.tube([0, 1.68, .08], [0, 1.68, .15], .05, AMBRE)
  for (const x of [-.24, .24]) { A.tube([x, 1.4, -.22], [x * 1.3, 1.05, .14], .035, POLI); A.tube([x * 1.3, 1.05, .14], [x * .9, .7, .38], .03, POLI) }
  A.lampe(0, .5, 1, 20, 5)
}

/** citerne : trois cuves bout a bout, la pompe a bras, les robinets au flanc */
function citerne(A: Atelier) {
  const v = 1.5
  A.boite(0, .52, 0, 1.2, .18, 3.7, FER, { suie: .5 })
  for (const [z0, z1, r] of [[-1.8, -.72, .52], [-.66, .36, .57], [.42, 1.55, .5]]) { A.tube([0, 1.3, z0], [0, 1.3, z1], r, ZINC, { suie: .35, usure: .5 }, r, 18); for (const z of [z0 + .08, z1 - .08]) A.tube([0, 1.3, z - .03], [0, 1.3, z + .03], r + .02, LAITON, {}, r + .02, 18, false) }
  for (const z of [-1.3, -.15, .95]) { A.tube([.5, 1, z], [.72, 1, z], .03, CUIVRE); A.tube([.72, 1, z], [.72, .86, z], .025, CUIVRE) }
  A.tube([0, 1.84, -.15], [0, 2.3, -.15], .08, FONTE); A.tube([0, 2.3, -.15], [0, 2.36, .7], .03, POLI)
  A.tube([0, 1.2, 1.55], [0, 1.2, 1.9], .22, FONTE, { suie: .6 }); A.tube([0, 1.42, 1.75], [0, 1.98, 1.75], .07, NOIR, { suie: .8 })
  for (const x of [-.68, .68]) for (const z of [-1.35, 1.2]) A.roue(x, .4, z, .4, v)
  A.lampe(0, .9, 1.95, 60, 8); A.jet('fumee', [0, 2, 1.75], [0, 1, 0], .3, .1, 1.2, 1)
}

/** chevre a vapeur : chaudiere et tambour, la fleche couchee sur le dos */
function chevre(A: Atelier) {
  const v = 1
  A.boite(0, .7, 0, 1.3, .26, 5, FER, { suie: .6 })
  A.tube([0, .96, -1.6], [0, 2.1, -1.6], .55, NOIR, { suie: .6, usure: .5 }, .55, 18); for (const y of [1.2, 1.85]) A.tube([0, y - .04, -1.6], [0, y + .04, -1.6], .57, LAITON, {}, .57, 18, false)
  A.tube([0, 2.1, -1.6], [0, 2.75, -1.6], .14, NOIR, { suie: .9 }); A.boite(0, .96, -2.3, 1.1, .7, .5, TOLE, { suie: .7 })
  A.tube([-.45, 1.4, -.35], [.45, 1.4, -.35], .3, FONTE, { usure: .6 }, .3, 16); for (const x of [-.5, .5]) A.boite(x, .96, -.35, .08, .5, .3, FER)
  for (const x of [-.34, .34]) { A.tube([x, 2.9, -2.45], [x * .6, 2.7, 2.45], .09, ROUILLE, { usure: .7 }, .08, 8); A.tube([x * 1.6, .96, .2], [x, 2.82, .2], .07, FER) }
  for (let k = 0; k < 9; k++) { const z = -2.1 + k * .52, y = 2.89 - (z + 2.45) * .041; A.tube([-.32, y, z], [.32, y, z + .26], .03, FER, {}, .03, 5) }
  A.tube([0, 2.7, 2.45], [0, 1.9, 2.5], .015, POLI); A.tube([0, 1.9, 2.5], [0, 1.72, 2.4], .06, FONTE)
  for (const x of [-.72, .72]) for (const z of [-1.9, 1.9]) A.roue(x, .52, z, .52, v, FONTE, 8)
  A.lampe(0, 1.2, 2.55, 80, 10); A.jet('fumee', [0, 2.8, -1.6], [0, 1, 0], .8, .25, 1.6, 1.1)
}

/** colmateuse : chaudiere debout au milieu, deux eventails de colliers, l'echelle couchee a deux mains, le cornet */
function colmateuse(A: Atelier) {
  const v = 5
  A.boite(0, .56, 0, 1.1, .18, 4.2, FER, { suie: .4 })
  A.tube([0, .74, 0], [0, 2.1, 0], .5, ROUGE, { suie: .4, usure: .4 }, .5, 18); for (const y of [.95, 1.8]) A.tube([0, y - .04, 0], [0, y + .04, 0], .52, LAITON, {}, .52, 18, false)
  A.tube([0, 2.1, 0], [0, 2.45, 0], .13, NOIR, { suie: .9 }, .19); A.boite(0, .9, .5, .36, .36, .04, AMBRE)
  for (const x of [-.62, .62]) for (let k = 0; k < 7; k++) { const z = -1.75 + k * .2, r = .12 + k * .028; for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2, b = (i + 1) / 8 * Math.PI * 2; A.tube([x, 1.15 + Math.cos(a) * r, z + Math.sin(a) * r], [x, 1.15 + Math.cos(b) * r, z + Math.sin(b) * r], .025, FER, { usure: .6 }, .025, 4) } }
  for (const x of [-.24, .24]) A.tube([x, 2.5, -2.05], [x, 2.62, 2], .04, POLI, {}, .04, 6); for (let k = 0; k <= 12; k++) { const z = -2.05 + k * 4.05 / 12; A.tube([-.24, 2.5 + (z + 2.05) * .03, z], [.24, 2.5 + (z + 2.05) * .03, z], .022, FER, {}, .022, 5) }
  for (const x of [-.24, .24]) for (const d of [-.07, 0, .07]) A.tube([x, 2.62, 2], [x + d, 2.55, 2.18], .016, LAITON)
  for (const z of [-1.9, 1.7]) A.boite(0, .74, z, .1, 1.8, .1, FER)
  A.boite(0, .6, 2.14, 1.4, 1, .06, TOLE, { usure: .7 }); for (let i = -2; i <= 2; i++) for (let k = 0; k < 3; k++) A.boite(i * .22, .9 + k * .2, 2.172, .06, .06, .004, TROU)
  A.tube([.45, 1.75, 1.7], [.45, 1.75, 2.2], .05, LAITON, {}, .2)
  for (const x of [-.66, .66]) for (const z of [-1.4, 1.4]) A.roue(x, .46, z, .46, v, FONTE, 8)
  A.lampe(0, 1.75, 2.18, 300, 16); A.jet('fumee', [0, 2.5, 0], [0, 1, 0], .7, .2, 1.8, 1.4); A.jet('vapeur', [-.5, .7, -.6], [-.8, -.2, 0], .4, .2, 1.6, 1)
}

/** roue de pli : une seule roue, son volant sous grille, deux sacoches a fentes et une tete */
function rouePli(A: Atelier) {
  const v = 4
  A.roue(.001, .72, 0, .72, v, FER, 10)
  A.os({ pos: [0, .72, 0], axe: [1, 0, 0], genre: 1, v: 6, a: 0, f: 0 }, () => { A.tube([-.14, .72, 0], [-.1, .72, 0], .35, FONTE, { usure: .4 }, .35, 20); A.tube([-.15, .72, -.3], [-.15, .72, .3], .02, POLI) })
  for (const x of [-.27, .27]) { A.boite(x, .55, -.05, .2, .42, .7, BRONZE, { usure: .7, suie: .3 }); for (let k = 0; k < 4; k++) A.boite(x * 1.38, .68 + k * .06, -.05, .01, .022, .5, TROU); A.tube([x, .72, 0], [x * .5, 1.55, 0], .035, FER) }
  A.tube([0, 1.52, 0], [0, 1.72, 0], .11, LAITON); A.tube([0, 1.72, 0], [0, 1.8, 0], .11, LAITON, {}, .04); A.tube([0, 1.63, .08], [0, 1.63, .13], .05, AMBRE)
  A.lampe(0, 1.45, .12, 25, 7)
}

/** dameur : le cylindre de fonte a l'avant, la chaudiere couchee, la soute */
function dameur(A: Atelier) {
  const v = 1
  A.os({ pos: [0, .75, 1.3], axe: [1, 0, 0], genre: 1, v: v / (2 * Math.PI * .75), a: 0, f: 0 }, () => { A.tube([-.85, .75, 1.3], [.85, .75, 1.3], .75, FONTE, { usure: .7, suie: .3 }, .75, 24); for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; A.tube([-.87, .75 + Math.cos(a) * .5, 1.3 + Math.sin(a) * .5], [.87, .75 + Math.cos(a) * .5, 1.3 + Math.sin(a) * .5], .06, ROUILLE, {}, .06, 6) } })
  for (const x of [-.9, .9]) A.boite(x, .65, .9, .08, .24, 1.5, FER)
  A.boite(0, .85, -.4, 1.5, .22, 2.6, FER, { suie: .6 })
  A.tube([0, 1.55, -.6], [0, 1.55, .75], .48, NOIR, { suie: .6, usure: .5 }, .48, 18); for (const z of [-.4, .5]) A.tube([0, 1.55, z - .04], [0, 1.55, z + .04], .5, LAITON, {}, .5, 18, false)
  A.tube([0, 2, .5], [0, 3, .5], .12, NOIR, { suie: .9 }); A.tube([0, 3, .5], [0, 3.1, .5], .18, FER)
  A.boite(0, 1.07, -1.45, 1.6, 1.1, .9, TOLE, { suie: .7, usure: .6 }); A.boite(0, 2.17, -1.45, 1.3, .12, .7, CHARBON)
  for (const x of [-.82, .82]) A.roue(x, .6, -1.2, .6, v, FONTE, 8)
  A.lampe(0, 2.1, .9, 250, 14); A.jet('fumee', [0, 3.12, .5], [0, 1, 0], 1, .25, 1.6, 1)
}

/** porte-corps : le tapis de lames qui mene les roues, garde-corps et optique de tete */
function porteCorps(A: Atelier) {
  const v = .6
  A.boite(0, .5, 0, 1.2, .14, 3.5, FER, { suie: .4 })
  for (let k = 0; k < 22; k++) A.boite(0, .72 + k * .007, -1.6 + k * .15, 1.1, .04, .12, k % 2 ? TOLE : ZINC, { usure: .8 })
  for (const x of [-.62, .62]) { for (const z of [-1.6, -.5, .6, 1.7]) A.tube([x, .64, z], [x, 1.7, z], .035, FER); A.tube([x, 1.7, -1.6], [x, 1.7, 1.7], .03, LAITON) }
  A.boite(0, 1.45, 1.72, .5, .42, .04, LAITON); A.tube([0, 1.7, 1.72], [0, 1.7, 1.8], .07, AMBRE)
  for (const x of [-.64, .64]) for (const z of [-1.2, 1.2]) A.roue(x, .36, z, .36, v, FER, 8)
  A.lampe(0, 2.1, 1.7, 60, 8)
}

/** draisine a balancier : deux demi-corps boulonnes de part et d'autre, la lanterne d'inspection */
function draisine(A: Atelier) {
  const v = 3
  A.boite(0, .34, 0, 1.3, .12, 2.2, FER, { suie: .5 })
  A.boite(0, .46, 0, .18, .8, .24, FONTE)
  A.os({ pos: [0, 1.28, 0], axe: [0, 1, 0], genre: 2, v: .8, a: .14, f: 0 }, () => { A.tube([0, 1.28, -.75], [0, 1.28, .75], .035, POLI); for (const z of [-.75, .75]) A.tube([-.3, 1.28, z], [.3, 1.28, z], .03, BRONZE) })
  for (const s of [-1, 1]) { A.boite(0, .46, s * .9, .36, .18, .3, ROUILLE, { usure: .7 }); A.tube([0, .64, s * .9], [0, 1.3, s * .9], .19, LAITON, { suie: .5, usure: .6 }, .15); A.tube([0, 1.42, s * .9], [0, 1.62, s * .9], .11, BRONZE); A.tube([0, 1.52, s * .8], [0, 1.52, s * .74], .045, AMBRE); for (const x of [-.22, .22]) A.tube([x, 1.22, s * .9], [x, 1.28, s * .75], .035, POLI) }
  for (const x of [-.6, .6]) for (const z of [-.75, .75]) A.roue(x, .25, z, .25, v, FONTE, 5)
  A.lampe(0, .62, 1.18, 120, 9, 110)
}

/** berline de la Verriere : une cabine haute et vernie sur ses lames, sans cloche */
function berline(A: Atelier) {
  const v = 1.2
  A.boite(0, .34, 0, 1.2, .1, 3, FER)
  for (const x of [-.55, .55]) for (const z of [-.7, .7]) for (let k = 0; k < 3; k++) A.boite(x, .48 + k * .05, z, .08, .025, .9 - k * .2, POLI)
  A.boite(0, .66, -.15, 1.42, .8, 2, BLEU, { usure: .2 }); for (const x of [-.7, .7]) for (const z of [-1.13, -.15, .83]) A.boite(x, 1.46, z, .06, .9, .06, BLEU)
  for (const x of [-.7, .7]) { A.boite(x, 1.46, -.15, .02, .86, 1.9, VITRE); A.boite(x * 1.02, 1.42, -.15, .02, .05, 2, LAITON) }
  A.boite(0, 1.46, -1.14, 1.4, .9, .04, BLEU); A.boite(0, 1.46, .84, 1.36, .86, .02, VITRE)
  A.boite(0, 2.36, -.15, 1.5, .1, 2.1, LAITON); A.tube([0, 2.46, -.15], [0, 2.7, -.15], .2, LAITON, {}, .06)
  A.tube([0, 1.8, -.15], [0, 1.86, -.15], .26, POLI)
  A.boite(0, .46, 1.2, 1, .6, .55, FONTE, { suie: .3 }); for (const x of [-.6, .6]) A.tube([x, .46, 1.2], [x, 1, 1.2], .09, LAITON)
  for (const x of [-.72, .72]) for (const z of [-1.05, 1.05]) A.roue(x, .3, z, .3, v, BRONZE, 10)
  A.lampe(0, .9, 1.5, 60, 9); A.lampe(0, 1.2, -1.2, 15, 5, 130, -1, true)
}

const DESSINS: Record<string, (A: Atelier) => void> = { porteuse_de_vapeur: porteuse, triporteur, citerne, chevre_a_vapeur: chevre, colmateuse, roue_de_pli: rouePli, dameur, porte_corps: porteCorps, draisine, berline, convoi_locomotive: motrice, convoi_wagon: benne, fiacre, fourgon_de_refonte: fourgon, rame_aerienne: rame, peniche, aerostat }

/** la piece tenue par le module, ou null s'il n'a pas de dessin pour ce nom */
export function volume(nom: string): Piece | null { const d = DESSINS[nom]; if (!d) return null; const A = new Atelier(); d(A); return A.finir(nom) }
