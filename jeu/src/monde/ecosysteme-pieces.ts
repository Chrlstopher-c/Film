// Pieces d'attente de l'ecosysteme, aux cotes des briefs (production/domaines/ecosysteme/pieces.json) : tant que l'atelier n'a pas
// livre le .bin, chaque machine a sa silhouette, ses organes et les memes noms de cycles que la piece attendue.
import * as THREE from 'three'
import { Fabrique } from '../rendu/fabrique'
import type { Cycle, Piece } from '../rendu/piece'

type V = [number, number, number]
const LAITON = 0, CUIVRE = 2, BRONZE = 3, FER = 4, FONTE = 5, ACIER = 6, TOLE = 8, ROUILLE = 9, NOIR = 12, VERT = 13, EMAIL = 22, AMBRE = 26, CHARBON = 28, LAINE = 33, BRAISE = 35, LUEUR = 37, TROU = 42

class Forge {
  F = new Fabrique(); os: number[] = []; courant = 0
  dans(os: number) { this.clore(); this.courant = os; return this }
  clore() { while (this.os.length < this.F.p.length / 3) this.os.push(this.courant) }
  tube(a: V, b: V, r: number, mat: number, n = 6, r1 = r, usure = .25) {
    const F = this.F, dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2], L = Math.hypot(dx, dy, dz) || 1e-4, d = new THREE.Vector3(dx / L, dy / L, dz / L)
    const u = new THREE.Vector3(Math.abs(d.y) < .9 ? 0 : 1, Math.abs(d.y) < .9 ? 1 : 0, 0).cross(d).normalize(), v = new THREE.Vector3().crossVectors(d, u)
    const k: number[] = [], f0: number[] = [], f1: number[] = []
    for (let i = 0; i <= n; i++) {
      const t = i / n * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), x = u.x * c + v.x * s, y = u.y * c + v.y * s, z = u.z * c + v.z * s
      k.push(F.sommet(a[0] + x * r, a[1] + y * r, a[2] + z * r, x, y, z, t * r, 0, mat, .85, usure, .2), F.sommet(b[0] + x * r1, b[1] + y * r1, b[2] + z * r1, x, y, z, t * r1, L, mat, 1, usure, .1))
      if (i < n) { f0.push(F.sommet(a[0] + x * r, a[1] + y * r, a[2] + z * r, -d.x, -d.y, -d.z, c * r, s * r, mat, .7, usure)); f1.push(F.sommet(b[0] + x * r1, b[1] + y * r1, b[2] + z * r1, d.x, d.y, d.z, c * r1, s * r1, mat, 1, usure)) }
    }
    for (let i = 0; i < n; i++) { const j = i * 2; F.i.push(k[j], k[j + 2], k[j + 3], k[j], k[j + 3], k[j + 1]) }
    for (let i = 1; i < n - 1; i++) F.i.push(f0[0], f0[i + 1], f0[i], f1[0], f1[i], f1[i + 1])
    return this
  }
  /** tube coude : une suite de points */
  fil(P: V[], r: number, mat: number, n = 6) { for (let i = 1; i < P.length; i++) this.tube(P[i - 1], P[i], r, mat, n); return this }
  bloc(x: number, y: number, z: number, l: number, h: number, p: number, mat: number, usure = .25) { this.F.boite(x, y - h / 2, z, l, h, p, mat, { usure }); return this }
  /** cercle de tube ; axe 0 x, 1 y, 2 z */
  anneau(c: V, axe: 0 | 1 | 2, R: number, r: number, mat: number, n = 10) {
    const pt = (i: number): V => { const t = i / n * Math.PI * 2, a = Math.cos(t) * R, b = Math.sin(t) * R; return axe === 0 ? [c[0], c[1] + a, c[2] + b] : axe === 1 ? [c[0] + a, c[1], c[2] + b] : [c[0] + a, c[1] + b, c[2]] }
    for (let i = 0; i < n; i++) this.tube(pt(i), pt(i + 1), r, mat, 4)
    return this
  }
  boule(c: V, r: number, mat: number, n = 8, sy = 1, sz = 1) {
    const F = this.F, m = Math.max(3, n >> 1), k: number[] = []
    for (let j = 0; j <= m; j++) { const p = j / m * Math.PI, y = -Math.cos(p), q = Math.sin(p); for (let i = 0; i <= n; i++) { const t = i / n * Math.PI * 2, x = Math.cos(t) * q, z = Math.sin(t) * q; k.push(F.sommet(c[0] + x * r, c[1] + y * r * sy, c[2] + z * r * sz, x, y / sy, z / sz, t * r, p * r, mat, .75 + .25 * j / m, .3, .1)) } }
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + n + 1; F.i.push(k[a], k[a + 1], k[b + 1], k[a], k[b + 1], k[b]) }
    return this
  }
}

/** cycle : nom, images, duree (s), avance (m), boucle */
type C = [string, number, number, number]
function assembler(a: Forge, nom: string, genre: string, nbOs = 1, cycles: C[] = [], poser?: (cycle: string, p: number, M: THREE.Matrix4[]) => void): Piece {
  a.clore()
  const P = a.F.finir(nom, genre)
  if (nbOs < 2) return P
  const pos = P.attributs.aPos.array as Uint16Array
  for (let i = 0; i < a.os.length; i++) pos[i * 4 + 3] = a.os[i]
  const images = cycles.reduce((n, c) => n + c[1], 0), w = nbOs * 3, F = new Float32Array(w * (images + 1) * 4), clips: Cycle[] = [], M = Array.from({ length: nbOs }, () => new THREE.Matrix4())
  let debut = 0
  for (const [cycle, n, duree, avance] of cycles) {
    for (let i = 0; i < n; i++) {
      for (const m of M) m.identity()
      poser!(cycle, i / n, M)
      for (let o = 0; o < nbOs; o++) { const e = M[o].elements, k = (debut + i + 1) * w * 4 + o * 12; for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) F[k + r * 4 + c] = e[c * 4 + r] }
    }
    clips.push({ nom: cycle, debut, images: n, ips: n / duree, boucle: true, duree, avance }); debut += n
  }
  const tex = new THREE.DataTexture(F, w, images + 1, THREE.RGBAFormat, THREE.FloatType); tex.needsUpdate = true
  return { ...P, fiche: { doublure: true }, os: Array.from({ length: nbOs }, (_, i) => ({ nom: 'o' + i, parent: 0, pos: [0, 0, 0], axe: [1, 0, 0] })), clips, mouvement: tex, matrices: F }
}
const _t = new THREE.Matrix4(), _r = new THREE.Matrix4(), _e = new THREE.Euler()
/** rotation autour d'un pivot, avec deplacement */
function autour(M: THREE.Matrix4, p: V, rx: number, ry: number, rz: number, d: V = [0, 0, 0]) { return M.makeTranslation(p[0] + d[0], p[1] + d[1], p[2] + d[2]).multiply(_r.makeRotationFromEuler(_e.set(rx, ry, rz))).multiply(_t.makeTranslation(-p[0], -p[1], -p[2])) }
const T = Math.PI * 2

// ---------------------------------------------------------------- le lierre : des reparations empilees contre le mur (z = 0)
function lierreCourant(): Piece {
  const a = new Forge()
  // trois tubes d'age different, brides identiques aux deux bouts
  a.tube([-1.8, -.3, .07], [1.8, -.3, .07], .021, ROUILLE)
  a.tube([-1.8, 0, .14], [-.9, 0, .14], .021, CUIVRE).tube([-.9, 0, .14], [.8, 0, .14], .052, LAINE, 8).tube([.8, 0, .14], [1.8, 0, .14], .021, CUIVRE)
  for (const x of [-.9, -.35, .25, .8]) a.anneau([x, 0, .14], 0, .056, .006, FER, 8)
  a.tube([-1.8, .3, .1], [1.8, .3, .1], .021, CUIVRE)
  // contournement d'acier clair a deux coudes, par-dessus
  a.fil([[-.7, .3, .1], [-.7, .42, .15], [-.62, .47, .16], [.62, .47, .16], [.7, .42, .15], [.7, .3, .1]], .021, ACIER)
  // le bras mort, sous son bouchon
  a.fil([[.35, -.3, .07], [.35, -.46, .12], [.62, -.46, .12]], .019, ROUILLE).tube([.62, -.46, .12], [.68, -.46, .12], .031, BRONZE, 6).boule([.7, -.46, .12], .026, EMAIL, 6)
  for (const x of [-1.78, 1.78]) for (const y of [-.3, 0, .3]) { const z = y === 0 ? .14 : y < 0 ? .07 : .1; a.tube([x - .02, y, z], [x + .02, y, z], .043, FONTE, 8); for (let k = 0; k < 4; k++) a.bloc(x, y + Math.cos(k * T / 4 + .7) * .034, z + Math.sin(k * T / 4 + .7) * .034, .06, .01, .01, ACIER) }
  // suspentes toutes differentes : bielle, chaine, feuillard, tige filetee
  a.tube([-1.3, -.34, .07], [-1.3, .52, .02], .012, ACIER).anneau([-1.3, -.3, .07], 0, .032, .007, FER, 6)
  for (let k = 0; k < 9; k++) a.anneau([-.45, -.3 + k * .1, .03 + k % 2 * .012], k % 2 ? 0 : 2, .03, .006, FER, 6)
  a.bloc(.45, .1, .03, .05, .9, .012, ROUILLE).bloc(1.25, .1, .025, .016, .9, .016, ACIER)
  for (const x of [-1.3, -.45, .45, 1.25]) a.bloc(x, .56, .04, .1, .07, .08, FONTE)
  return assembler(a, 'lierre_courant', 'structure')
}
function lierreMontant(): Piece {
  const a = new Forge()
  a.bloc(0, .012, .14, .3, .024, .28, ROUILLE).tube([0, 0, .12], [0, 1.22, .12], .023, CUIVRE).tube([0, 1.18, .12], [0, 1.42, .12], .05, FONTE, 8)
  // le noeud a brides et ses cinq departs, chacun son volant
  a.bloc(0, 1.3, .11, .4, .18, .18, FONTE); for (const x of [-.17, .17]) for (const y of [1.24, 1.36]) a.bloc(x, y, .21, .025, .025, .03, ACIER)
  const departs: [number, number, number][] = [[-.14, 2.9, -1], [-.07, 3.2, 0], [0, 3.5, 1]]
  for (const [x, h] of departs) { const z = h === 3.2 ? .14 : h < 3 ? .07 : .1; for (const s of [-1, 1]) a.tube([x, h, z], [s * .56, h, z], .021, CUIVRE).tube([s * .56, h, z], [s * .6, h, z], .043, FONTE, 8); a.fil([[x, 1.38, .12], [x, 1.7, .16], [x, h, z]], .021, CUIVRE) }
  for (const x of [.08, .15]) { const h = 1.9 + (x - .08) * 9; a.fil([[x, 1.38, .12], [x, h, .16], [x + .2, h + .1, .14], [x + .2, h + .1, -.02]], .019, ROUILLE).anneau([x + .2, h + .1, .01], 2, .035, .009, BRONZE, 8) }
  for (let k = 0; k < 5; k++) { const x = -.14 + k * .07 + (k > 2 ? .02 : 0), y = 1.56 + (k % 2) * .13, z = .2; a.tube([x, y, .13], [x, y, z + .02], .007, ACIER, 5); if (k === 3) a.bloc(x, y, z + .03, .15, .022, .022, ACIER); else { a.anneau([x, y, z + .03], 2, .05, .007, LAITON, 10); a.bloc(x, y, z + .03, .1, .008, .008, LAITON).bloc(x, y, z + .03, .008, .1, .008, LAITON) } }
  // purgeur a flotteur et son seau
  a.fil([[-.18, 1.22, .12], [-.3, 1.15, .14], [-.3, .9, .16]], .012, CUIVRE).boule([-.3, .84, .16], .065, LAITON, 8, 1.1).tube([-.3, .77, .16], [-.3, .62, .16], .008, CUIVRE, 5)
  a.tube([-.3, 0, .17], [-.3, .26, .17], .1, TOLE, 10, .12).anneau([-.3, .26, .17], 1, .122, .006, FER, 10).anneau([-.3, .3, .17], 2, .11, .004, FER, 10)
  for (const y of [.45, 2.3, 3.05]) a.bloc(0, y, .06, .12, .05, .12, FONTE)
  return assembler(a, 'lierre_montant', 'structure')
}
/** couronne d'un collier qui fuit : origine au point de fuite, la croute descend le long du mur */
function mousse(): Piece {
  const a = new Forge()
  let g = 7; const r = () => (g = (g * 16807) % 2147483647) / 2147483647
  a.anneau([0, .06, .07], 0, .032, .016, VERT, 10).anneau([0, .06, .07], 0, .048, .007, VERT, 10)
  // coussin blanc hérissé d'aiguilles, plus large vers le bas
  for (let k = 0; k < 16; k++) { const v = k / 16, x = (r() - .5) * (.16 + .34 * v), y = -.08 - v * .62 - r() * .06, z = .012 + .03 * r(); a.boule([x, y, z], .045 + .05 * r() * (1 - Math.abs(v - .5)), EMAIL, 7, .8, .45) }
  for (let k = 0; k < 70; k++) { const v = r(), x = (r() - .5) * (.18 + .34 * v), y = -.06 - v * .64, z = .045; a.tube([x, y, z], [x + (r() - .5) * .04, y - .015 - r() * .04, z + .025 + r() * .045], .006, EMAIL, 3, .001) }
  for (let k = 0; k < 5; k++) a.boule([.17 + r() * .09, -.28 - k * .09, .02], .022 + .016 * r(), ROUILLE, 6, .9, .7)
  a.tube([.2, -.05, .008], [.23, -.95, .008], .018, ROUILLE, 4, .006)
  a.bloc(-.14, -.83, .015, .17, .14, .025, NOIR).tube([.03, -.7, .04], [.035, -1.08, .045], .028, EMAIL, 7, .006)
  for (let k = 0; k < 4; k++) a.anneau([.031, -.76 - k * .075, .041], 1, .026 - k * .004, .004, EMAIL, 6)
  return assembler(a, 'mousse_de_condensation', 'objet')
}
/** tube neuf pose par le reparateur : un contournement d'acier clair au-dessus du collier */
function tubeNeuf(): Piece {
  const a = new Forge()
  a.fil([[-.42, .36, .1], [-.42, .62, .2], [-.34, .7, .22], [.34, .7, .22], [.42, .62, .2], [.42, .36, .1]], .024, ACIER, 8)
  for (const x of [-.42, .42]) { a.tube([x, .34, .1], [x, .39, .11], .045, ACIER, 8).anneau([x, .39, .11], 1, .045, .006, LAITON, 8) }
  a.bloc(0, .7, .12, .05, .03, .2, FONTE)
  return assembler(a, 'eco_tube_neuf', 'objet')
}
/** boite de tole collee a une bride de l'Artere (selle a 5,4 m), monte-limaille et tiroir au sol. Dos en z = 0, selle vers +z. */
function mouleNid(): Piece {
  const a = new Forge()
  a.bloc(0, 5.3, .14, .4, .3, .26, TOLE, .5).bloc(0, 5.47, .14, .44, .04, .3, FONTE).bloc(0, 5.4, .31, .3, .34, .06, FONTE)
  for (const x of [-.17, .17]) for (const y of [5.18, 5.3, 5.42]) a.bloc(x, y, .275, .018, .018, .012, LAITON)
  a.tube([-.14, 5.56, .14], [.14, 5.56, .14], .07, BRONZE, 10); for (let k = 0; k < 4; k++) a.tube([-.11 + k * .07, 5.62, .14], [-.11 + k * .07, 5.74, .14], .014, ACIER, 5)
  for (const x of [-.11, .11]) a.bloc(x, 2.57, .06, .025, 5.16, .1, ROUILLE)
  for (let k = 0; k < 18; k++) { const y = .22 + k * .28; a.anneau([0, y, .08], 0, .03, .005, FER, 5).bloc(0, y + .09, .1 + (k % 2) * .015, .08, .06, .06, TOLE, .6) }
  a.tube([-.12, .04, .14], [.12, .04, .14], .008, ACIER, 4).bloc(.16, .09, .12, .1, .14, .16, TOLE).bloc(.16, .09, .206, .05, .016, .01, LAITON)
  a.bloc(0, .012, .14, .42, .024, .3, FONTE).bloc(-.15, .06, .24, .09, .09, .012, NOIR)
  return assembler(a, 'moule_nid', 'structure')
}

// ---------------------------------------------------------------- les betes
/** phalene a chaleur : au mur elle a la tete en bas, le ventre et l'email blanc contre la paroi */
function phalene(): Piece {
  const a = new Forge(), F = a.F
  a.dans(0).tube([0, .025, .008], [0, -.02, .008], .008, FER, 6, .006).boule([0, -.03, .008], .009, LAITON, 6)
  a.tube([0, .025, .008], [0, .055, .012], .002, ACIER, 3).bloc(0, .056, .012, .002, .02, .012, ACIER)
  for (const s of [-1, 1]) a.fil([[s * .004, -.035, .01], [s * .025, -.07, .014], [s * .05, -.082, .012]], .0016, LAITON, 3).tube([s * .004, -.01, .006], [s * .018, -.016, 0], .0012, ACIER, 3)
  for (const [os, s] of [[1, 1], [2, -1]] as const) {
    a.dans(os)
    for (const [y0, l, h, dz] of [[-.02, .098, .05, .011], [.012, .074, .04, .008]] as const) {
      const P: V[] = [[0, y0, dz], [s * l * .72, y0 - h * .55, dz], [s * l, y0 - h * .05, dz], [s * l * .62, y0 + h * .45, dz]]
      for (const [mat, ec, nz] of [[LAITON, .0007, 1], [EMAIL, -.0007, -1]] as const) { const k = P.map(p => F.sommet(p[0], p[1], p[2] + ec, 0, 0, nz, p[0], p[1], mat, 1, .4, .25)); F.i.push(k[0], k[1], k[2], k[0], k[2], k[3]) }
      for (const i of [1, 2, 3]) a.tube([0, y0, dz], P[i], .0011, BRONZE, 3)
    }
  }
  const battre = (M: THREE.Matrix4[], v: number) => { autour(M[1], [0, 0, .01], 0, -v, 0); autour(M[2], [0, 0, .01], 0, v, 0) }
  return assembler(a, 'phalene_a_chaleur', 'menuaille', 3, [['repos', 16, 2.6, 0], ['marche', 10, .9, 0], ['travail', 6, .084, 0], ['froid', 2, 1, 0]], (c, p, M) => battre(M, c === 'repos' ? .09 + .07 * Math.sin(T * p) : c === 'marche' ? .24 + .05 * Math.sin(T * p) : c === 'travail' ? .15 + .85 * Math.sin(T * p) : 0))
}
/** goutteuse : petite brouette couronnee d'une roue a dix godets, entonnoir devant */
function goutteuse(): Piece {
  const a = new Forge()
  a.dans(0).bloc(0, .05, 0, .09, .03, .13, CUIVRE).bloc(0, .072, -.03, .06, .018, .05, BRONZE).tube([-.02, .07, -.03], [.02, .07, -.03], .016, LAITON, 8)
  for (const [x, z] of [[-.05, -.045], [.05, -.045], [0, .058]]) a.tube([x - .008, .022, z], [x + .008, .022, z], .022, FER, 9).tube([x * .7, .03, z], [x * .7, .055, z], .004, ACIER, 4)
  for (const x of [-.028, .028]) a.tube([x, .06, 0], [x, .14, 0], .004, ACIER, 4)
  a.tube([0, .085, .055], [0, .145, .085], .006, LAITON, 6, .034).anneau([0, .147, .086], 1, .034, .003, LAITON, 10)
  a.tube([-.03, .065, -.06], [-.035, .15, -.075], .002, ACIER, 3).bloc(-.036, .14, -.09, .002, .022, .03, EMAIL)
  a.dans(1).anneau([0, .14, 0], 0, .045, .004, CUIVRE, 14).tube([-.03, .14, 0], [.03, .14, 0], .005, ACIER, 5)
  for (let k = 0; k < 10; k++) { const t = k / 10 * T, y = .14 + Math.cos(t) * .045, z = Math.sin(t) * .045; a.bloc(0, y, z, .03, .014, .014, k === 4 ? ACIER : CUIVRE, .5).tube([0, .14, 0], [0, y, z], .0018, ACIER, 3) }
  return assembler(a, 'goutteuse', 'menuaille', 2, [['repos', 20, 4, 0], ['marche', 8, .8, 0], ['travail', 12, 1.2, 0], ['froid', 2, 1, 0]], (c, p, M) => { autour(M[1], [0, .14, 0], c === 'travail' ? T * p : c === 'marche' ? p * T / 10 : c === 'repos' ? (p < .85 ? p * .12 : .1 + (p - .85) / .15 * (T / 10 - .1)) : 0, 0, 0) })
}
/** pince-nez : une pince posee debout, un barillet vitre, deux lames pliees */
function pinceNez(): Piece {
  const a = new Forge()
  a.dans(0).tube([-.022, .052, -.012], [.022, .052, -.012], .022, AMBRE, 10).anneau([-.023, .052, -.012], 0, .023, .003, LAITON, 10).anneau([.023, .052, -.012], 0, .023, .003, LAITON, 10)
  a.tube([0, .052, .008], [0, .052, .04], .0035, ACIER, 4).anneau([.027, .058, -.002], 0, .014, .002, BRONZE, 12).anneau([.027, .046, -.012], 0, .006, .002, LAITON, 8)
  for (const x of [-.02, .02]) a.fil([[x, .045, -.02], [x * 1.3, .035, -.058], [x * 1.2, .004, -.032]], .0035, ACIER, 4).bloc(x * 1.2, .003, -.02, .012, .006, .03, FER)
  for (const [os, s] of [[1, 1], [2, -1]] as const) a.dans(os).fil([[0, .052 + s * .008, .012], [0, .052 + s * .034, .034], [0, .052 + s * .022, .066], [0, .052 + s * .006, .07]], .0055, NOIR, 4).tube([0, .052 + s * .006, .07], [0, .052 + s * .002, .072], .0025, ACIER, 3)
  return assembler(a, 'pince_nez', 'menuaille', 3, [['repos', 16, 2.4, 0], ['marche', 10, .5, .4], ['travail', 16, 1, 0], ['froid', 2, 1, 0]], (c, p, M) => { const o = c === 'repos' ? .22 + .04 * Math.sin(T * p) : c === 'marche' ? .35 : c === 'travail' ? .03 + .03 * Math.sin(T * p * 3) : -.14; autour(M[1], [0, .052, .01], -o, 0, 0); autour(M[2], [0, .052, .01], o, 0, 0) })
}
/** filtreur : tambour a seize nervures, axe le long de x a 30 cm de l'eau, deux cheminees sorties des moyeux */
function filtreur(): Piece {
  const a = new Forge()
  a.dans(1)
  const n = 16, y = .3
  for (let k = 0; k < n; k++) {
    const t = k / n * T, u = (k + 1) / n * T, p = (x: number, an: number, r = .43): V => [x, y + Math.cos(an) * r, Math.sin(an) * r]
    a.F.quad(p(-.27, t), p(.27, t), p(.27, u), p(-.27, u), LAITON, { usure: .6, suie: .3 })
    a.tube(p(-.27, t, .45), p(.27, t, .45), .013, k % 5 ? BRONZE : VERT, 5)
    for (const x of [-.27, .27]) { a.tube(p(x, t), p(x, u), .012, BRONZE, 4); if (k % 2 === 0) a.tube(p(x, t, .1), p(x, t, .42), .016, LAITON, 4) }
  }
  for (const x of [-.27, .27]) a.anneau([x, y, 0], 0, .1, .02, CUIVRE, 12)
  a.dans(0).tube([-.36, y, 0], [.36, y, 0], .045, FONTE, 8)
  a.bloc(0, y - .24, 0, .2, .11, .16, BRAISE).bloc(0, y - .31, 0, .24, .04, .2, FONTE).tube([0, y, 0], [0, y - .2, 0], .02, FER, 5)
  a.bloc(0, y + .46, .06, .5, .025, .05, BRONZE).tube([-.3, y, 0], [-.27, y + .47, .06], .012, FER, 4).tube([.3, y, 0], [.27, y + .47, .06], .012, FER, 4)
  for (const x of [-.34, .34]) a.tube([x, y, 0], [x, y + .27, 0], .025, FER, 8).tube([x, y + .27, 0], [x, y + .29, 0], .035, CUIVRE, 8).tube([x, y + .288, 0], [x, y + .296, 0], .018, TROU, 8)
  a.tube([.33, y, 0], [.41, y, 0], .05, LAITON, 10).tube([.405, y, .012], [.418, y, .012], .022, LUEUR, 8).tube([.37, y + .03, -.03], [.37, y + .08, -.05], .009, LAITON, 6)
  return assembler(a, 'filtreur', 'creature', 2, [['repos', 24, 14, 0], ['marche', 24, 5.45, 2.83], ['travail', 24, 3.6, 0]], (_c, p, M) => { autour(M[1], [0, y, 0], T * p, 0, 0) })
}
/** scolopendre de conduite : cinq troncons arques sur un tube de 82 cm (l'axe est a l'origine, le long de z), vingt pinces, une couronne */
function scolopendre(): Piece {
  const a = new Forge(), F = a.F, R = .5
  a.dans(0)
  for (let s = 0; s < 5; s++) {
    const z0 = -2.95 + s * 1.2, z1 = z0 + 1.08, couronne = s === 3
    for (const x of [-.2, .2]) a.tube([x, R, z0], [x, R, z1], .028, ACIER, 5)
    if (!couronne) for (let k = 0; k < 6; k++) {
      const t = -1.25 + k * .5, u = t + .5, p = (an: number, z: number, r: number): V => [Math.sin(an) * r, Math.cos(an) * r, z]
      for (const [zz0, zz1, r] of [[z0 + .04, (z0 + z1) / 2, R + .06], [(z0 + z1) / 2, z1 - .04, R + .035]] as const) F.quad(p(t, zz0, r), p(t, zz1, r + .02), p(u, zz1, r + .02), p(u, zz0, r), LAITON, { usure: .45, suie: .45 })
      a.tube(p(t, z0 + .04, R + .062), p(u, z0 + .04, R + .062), .014, BRONZE, 4)
    }
    if (!couronne) a.bloc(0, R + .17, (z0 + z1) / 2, .2, .17, .42, FONTE).bloc(0, R + .27, (z0 + z1) / 2, .05, .04, .06, LAITON).bloc(.101, R + .17, (z0 + z1) / 2, .004, .06, .14, EMAIL)
    a.tube([0, R, z1], [0, R, z1 + .12], .05, FER, 6)
  }
  // les vingt pattes-pinces, en quatre vagues et deux cotes
  for (let k = 0; k < 10; k++) for (const [s, c] of [[1, 0], [-1, 1]] as const) {
    const z = -2.66 + k * .57
    a.dans(1 + (k % 4) * 2 + c).fil([[s * .42, .2, z], [s * .64, -.08, z + .03], [s * .52, -.34, z + .02], [s * .25, -.45, z]], .032, FER, 5).tube([s * .42, .2, z - .07], [s * .42, .2, z + .07], .05, BRONZE, 7).tube([s * .46, .28, z], [s * .6, -.02, z + .03], .016, ACIER, 5).bloc(s * .24, -.455, z, .15, .06, .12, BRONZE, .7)
  }
  // la couronne ouverte du deuxieme troncon et ses deux bobines
  const zc = -2.95 + 3 * 1.2 + .54
  a.dans(9).anneau([0, 0, zc], 2, R + .12, .038, BRONZE, 24)
  for (let k = 0; k < 36; k++) { const t = k / 36 * T; a.tube([Math.cos(t) * .65, Math.sin(t) * .65, zc], [Math.cos(t) * .7, Math.sin(t) * .7, zc], .014, BRONZE, 4) }
  a.tube([0, R + .12, zc + .05], [0, R + .12, zc + .24], .12, LAINE, 10).tube([0, -R - .12, zc + .05], [0, -R - .12, zc + .2], .09, ACIER, 10)
  a.dans(0).tube([-.3, R, zc], [-.22, R + .25, zc], .03, FER, 6).tube([.3, R, zc], [.22, R + .25, zc], .03, FER, 6)
  // tateurs
  for (const x of [-.22, .22]) a.fil([[x, R - .08, 3.02], [x * 1.5, R + .02, 3.45], [x * 1.3, R - .2, 3.7]], .016, ACIER, 4).boule([x * 1.3, R - .2, 3.71], .03, BRONZE, 6)
  a.bloc(0, R - .06, 3.05, .42, .14, .16, FONTE).bloc(-.1, R - .05, 3.135, .07, .05, .012, LUEUR).bloc(.1, R - .05, 3.135, .07, .05, .012, LUEUR)
  const pattes = (M: THREE.Matrix4[], p: number, marche: boolean) => { for (let k = 0; k < 4; k++) for (const [s, c] of [[1, 0], [-1, 1]] as const) { const q = (p + k / 4 + c * .5) % 1, leve = marche && q < .25 ? Math.sin(q * 4 * Math.PI) : 0, dz = !marche ? 0 : q < .25 ? .55 * (q * 4 - .5) : .55 * (.5 - (q - .25) / .75); autour(M[1 + k * 2 + c], [s * .42, .2, 0], 0, 0, s * leve * .42, [0, 0, dz * .45]) } }
  return assembler(a, 'scolopendre_de_conduite', 'creature', 10, [['repos', 8, 4, 0], ['marche', 32, 2.75, .55], ['travail', 48, 10, 0]], (c, p, M) => { pattes(M, p, c === 'marche'); if (c === 'travail') autour(M[9], [0, 0, zc], 0, 0, T * p) })
}
/** reparateur de fuites : un corps-collier sur quatre crampons, qui finit boulonne sur le tube */
function reparateur(): Piece {
  const a = new Forge()
  a.dans(0).tube([-.13, .16, 0], [.13, .16, 0], .1, LAITON, 10).anneau([-.13, .16, 0], 0, .112, .014, FONTE, 10).anneau([.13, .16, 0], 0, .112, .014, FONTE, 10).boule([0, .2, .11], .06, CUIVRE, 8).boule([-.028, .22, .165], .014, LUEUR, 6).boule([.028, .22, .165], .014, LUEUR, 6)
  for (let k = 0; k < 4; k++) a.tube([-.08 + k * .053, .26, -.02], [-.08 + k * .053, .3, -.02], .012, ACIER, 5)
  for (const [i, x, z] of [[1, -.11, .08], [2, .11, .08], [2, -.11, -.08], [1, .11, -.08]] as const) a.dans(i).fil([[x * .7, .14, z * .7], [x * 1.55, .17, z * 1.5], [x * 1.75, .006, z * 1.9]], .014, FER, 5).bloc(x * 1.75, .008, z * 1.9, .04, .016, .05, ACIER)
  return assembler(a, 'eco_reparateur', 'creature', 3, [['repos', 8, 3, 0], ['marche', 12, .6, .3], ['travail', 12, 1, 0]], (c, p, M) => { for (const i of [1, 2]) { const f = T * p + (i - 1) * Math.PI; autour(M[i], [0, .14, 0], c === 'marche' ? .22 * Math.sin(f) : 0, 0, 0, [0, c === 'marche' ? .03 * Math.max(0, Math.cos(f)) : 0, 0]) } if (c === 'travail') autour(M[0], [0, .16, 0], .12 * Math.sin(T * p), 0, 0) })
}
/** colmateuse : un chariot a vapeur, un mat jusqu'a l'Artere, des colliers en reserve. Avant : +z. */
function colmateuse(): Piece {
  const a = new Forge()
  a.bloc(0, .62, 0, 1.3, .22, 2.6, FONTE).tube([0, 1.12, -1.1], [0, 1.12, .1], .42, CUIVRE, 14).bloc(0, 1.0, .75, 1.1, .5, .8, TOLE, .5)
  for (const z of [-.95, -.55, -.15]) a.anneau([0, 1.12, z], 2, .43, .02, LAITON, 14)
  a.tube([0, 1.4, -.85], [0, 2.35, -.85], .09, NOIR, 8).tube([0, 2.35, -.85], [0, 2.4, -.85], .12, CUIVRE, 8).bloc(0, 1.0, -1.16, .4, .28, .04, BRAISE)
  for (const x of [-.74, .74]) for (const z of [-.85, .85]) { a.anneau([x, .36, z], 0, .32, .045, FONTE, 14).tube([x - .06, .36, z], [x + .06, .36, z], .09, FER, 8); for (let k = 0; k < 4; k++) { const t = k * Math.PI / 4; a.tube([x, .36 - Math.cos(t) * .31, z - Math.sin(t) * .31], [x, .36 + Math.cos(t) * .31, z + Math.sin(t) * .31], .014, ACIER, 4) } }
  // mat en treillis et bras a collier, tendu vers la droite (+x) ou court l'Artere
  for (const x of [-.14, .14]) a.tube([x, 1.2, .45], [x, 5.35, .45], .035, ACIER, 5)
  for (let k = 0; k < 9; k++) a.tube([-.14, 1.45 + k * .45, .45], [.14, 1.9 + k * .45, .45], .016, FER, 4)
  a.tube([0, 5.35, .45], [1.35, 5.45, .45], .045, ACIER, 6).tube([0, 4.4, .45], [1.0, 5.38, .45], .02, ACIER, 5).anneau([1.75, 5.4, .45], 2, .45, .04, BRONZE, 16)
  for (let k = 0; k < 5; k++) a.anneau([-.66, 1.0, -.4 + k * .11], 2, .26, .03, BRONZE, 12)
  a.boule([.4, 1.34, 1.14], .09, LAITON, 8).boule([.4, 1.34, 1.22], .045, LUEUR, 6).bloc(0, 1.3, .9, .5, .06, .3, CHARBON)
  return assembler(a, 'eco_colmateuse', 'vehicule')
}

export const ATTENTE: Record<string, () => Piece> = { lierre_courant: lierreCourant, lierre_montant: lierreMontant, mousse_de_condensation: mousse, eco_tube_neuf: tubeNeuf, moule_nid: mouleNid, phalene_a_chaleur: phalene, goutteuse, pince_nez: pinceNez, filtreur, scolopendre_de_conduite: scolopendre, eco_reparateur: reparateur, eco_colmateuse: colmateuse }
