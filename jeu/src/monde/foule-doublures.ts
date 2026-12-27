// Doublures : tant qu'une creature n'est pas sortie de l'atelier, une machine articulee a sa silhouette tient son role.
// Chaque doublure a sa chaudiere, ses cheminees, ses membres a genoux et ses cycles, au format des vraies pieces.
import * as THREE from 'three'
import { Fabrique } from '../rendu/fabrique'
import type { Cycle, Emetteur, Lampe, Piece } from '../rendu/piece'

type V = [number, number, number]
const LAITON = 0, MAT = 1, CUIVRE = 2, BRONZE = 3, FER = 4, FONTE = 5, ACIER = 6, TOLE = 8, ROUILLE = 9, NOIR = 12, VERT = 13, MINIUM = 14, CREME = 15, BLEU = 16, PORCELAINE = 24, AMBRE = 26, CHARBON = 28, MAILLES = 32, BRAISE = 35, LAMPE = 36, LUEUR = 37, TROU = 42
// os : le 0 ne bouge jamais, le nuanceur l'ignore
const ZINC = 10
const TRONC = 1, TETE = 2, BG = 3, AG = 4, BD = 5, AD = 6, CG = 7, TG = 8, PG = 9, CD = 10, TD = 11, PD = 12, ROUE = 13, CR = 14, TR = 15, PR = 16, NB = 17

/** mesures du squelette, en metres, pour un corps d'environ 1,8 m */
interface Squelette {
  /** demi-ecart des hanches */ ecart: number; /** cuisse */ l1: number; /** tibia */ l2: number; cheville: number; /** 1 : genou devant, -1 : genou derriere */ genou: number
  /** longueur du pas */ pas: number; leve: number; /** buste penche en permanence (rad) */ penche: number; /** balancement lateral */ roulis: number
  /** pivot d'epaule : demi-largeur, hauteur, avancee */ ex: number; ey: number; ez: number; bras: number; avant: number; cou: V
  /** duree d'un cycle de marche (s) */ duree: number; /** rayon des roues d'un corps sans jambes */ roue?: number; /** une troisieme jambe a l'arriere : un seul pied leve a la fois */ tiers?: boolean; /** pieds ronds */ disque?: number
}
const BASE: Squelette = { ecart: .15, l1: .42, l2: .42, cheville: .09, genou: 1, pas: .5, leve: .09, penche: .04, roulis: .025, ex: .31, ey: 1.42, ez: 0, bras: .34, avant: .34, cou: [0, 1.52, 0], duree: 1.15 }
const hanche = (s: Squelette) => s.cheville + s.l1 + s.l2
/** chaque jambe : ecart lateral, avancee, decalage dans le cycle, premier os */
const pattes = (s: Squelette): [number, number, number, number][] => s.tiers ? [[s.ecart, .07, 0, CG], [-s.ecart, .07, 1 / 3, CD], [0, -.19, 2 / 3, CR]] : [[s.ecart, 0, 0, CG], [-s.ecart, 0, .5, CD]]
/** part du cycle ou le pied porte */
const appui = (s: Squelette) => s.tiers ? 2 / 3 : .5

class Atelier {
  F = new Fabrique(); os: number[] = []; courant = TRONC; lampes: Lampe[] = []; emetteurs: Emetteur[] = []
  /** les sommets ajoutes ensuite suivent cet os */
  dans(os: number) { this.clore(); this.courant = os; return this }
  clore() { while (this.os.length < this.F.p.length / 3) this.os.push(this.courant) }
  /** cylindre ou cone entre deux points, avec ses fonds */
  tube(a: V, b: V, r: number, mat: number, r1 = r, n = 8, usure = .2) {
    const F = this.F, d = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]), L = d.length() || 1e-4; d.divideScalar(L)
    const u = new THREE.Vector3(Math.abs(d.y) < .9 ? 0 : 1, Math.abs(d.y) < .9 ? 1 : 0, 0).cross(d).normalize(), v = new THREE.Vector3().crossVectors(d, u)
    const cote: number[] = [], f0: number[] = [], f1: number[] = []
    for (let i = 0; i <= n; i++) {
      const t = i / n * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), nx = u.x * c + v.x * s, ny = u.y * c + v.y * s, nz = u.z * c + v.z * s
      cote.push(F.sommet(a[0] + nx * r, a[1] + ny * r, a[2] + nz * r, nx, ny, nz, t * r, 0, mat, .85, usure, .15), F.sommet(b[0] + nx * r1, b[1] + ny * r1, b[2] + nz * r1, nx, ny, nz, t * r1, L, mat, 1, usure, .05))
      if (i < n) { f0.push(F.sommet(a[0] + nx * r, a[1] + ny * r, a[2] + nz * r, -d.x, -d.y, -d.z, c * r, s * r, mat, .7, usure)); f1.push(F.sommet(b[0] + nx * r1, b[1] + ny * r1, b[2] + nz * r1, d.x, d.y, d.z, c * r1, s * r1, mat, 1, usure)) }
    }
    for (let i = 0; i < n; i++) { const k = i * 2; F.i.push(cote[k], cote[k + 2], cote[k + 3], cote[k], cote[k + 3], cote[k + 1]) }
    for (let i = 1; i < n - 1; i++) F.i.push(f0[0], f0[i + 1], f0[i], f1[0], f1[i], f1[i + 1])
    return this
  }
  boule(c: V, r: number, mat: number, n = 8, sy = 1) {
    const F = this.F, m = Math.max(3, n >> 1), k: number[] = []
    for (let j = 0; j <= m; j++) { const p = j / m * Math.PI, y = -Math.cos(p), q = Math.sin(p); for (let i = 0; i <= n; i++) { const t = i / n * Math.PI * 2, x = Math.cos(t) * q, z = Math.sin(t) * q; k.push(F.sommet(c[0] + x * r, c[1] + y * r * sy, c[2] + z * r, x, y / sy, z, t * r, p * r, mat, .75 + .25 * j / m, .25, .08)) } }
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + n + 1; F.i.push(k[a], k[a + 1], k[b + 1], k[a], k[b + 1], k[b]) }
    return this
  }
  /** pave centre en c */
  bloc(c: V, l: number, h: number, p: number, mat: number, usure = .2) { this.F.boite(c[0], c[1] - h / 2, c[2], l, h, p, mat, { usure }); return this }
  /** cercle de tubes : cerclage, lunette, volant. axe : 0 x, 1 y, 2 z */
  anneau(c: V, axe: 0 | 1 | 2, R: number, r: number, mat: number, n = 10) {
    const pt = (i: number): V => { const t = i / n * Math.PI * 2, a = Math.cos(t) * R, b = Math.sin(t) * R; return axe === 0 ? [c[0], c[1] + a, c[2] + b] : axe === 1 ? [c[0] + a, c[1], c[2] + b] : [c[0] + a, c[1] + b, c[2]] }
    for (let i = 0; i < n; i++) this.tube(pt(i), pt(i + 1), r, mat, r, 4)
    return this
  }
  /** tetes de rivets sur un cercle horizontal */
  rivets(c: V, R: number, n: number, mat = LAITON) { for (let i = 0; i < n; i++) { const t = (i + .5) / n * Math.PI * 2; this.bloc([c[0] + Math.cos(t) * R, c[1], c[2] + Math.sin(t) * R], .022, .022, .022, mat) } return this }
  /** roue dentee : disque, moyeu et dents */
  dents(c: V, axe: 0 | 2, R: number, ep: number, n: number, mat: number) {
    const e: V = axe === 0 ? [ep / 2, 0, 0] : [0, 0, ep / 2], a: V = [c[0] - e[0], c[1], c[2] - e[2]], b: V = [c[0] + e[0], c[1], c[2] + e[2]]
    this.tube(a, b, R * .82, mat, R * .82, 12).tube([a[0] - e[0] * .5, a[1], a[2] - e[2] * .5], [b[0] + e[0] * .5, b[1], b[2] + e[2] * .5], R * .22, FER, R * .22, 6)
    for (let i = 0; i < n; i++) { const t = i / n * Math.PI * 2, u = Math.cos(t), v = Math.sin(t); this.tube(axe === 0 ? [c[0], c[1] + u * R * .78, c[2] + v * R * .78] : [c[0] + u * R * .78, c[1] + v * R * .78, c[2]], axe === 0 ? [c[0], c[1] + u * R * 1.06, c[2] + v * R * 1.06] : [c[0] + u * R * 1.06, c[1] + v * R * 1.06, c[2]], Math.min(ep * .5, R * .13), mat, Math.min(ep * .35, R * .09), 4) }
    return this
  }
  /** cheminee coiffee, qui fume pour de bon */
  cheminee(pied: V, h: number, r: number, mat = FER, genre = 'vapeur', debit = .25, rythme = .6) {
    const haut: V = [pied[0], pied[1] + h, pied[2]]
    this.tube(pied, haut, r, mat, r * .92, 7).tube([haut[0], haut[1] - .02, haut[2]], [haut[0], haut[1] + .025, haut[2]], r * 1.35, CUIVRE, r * 1.2, 7).tube([haut[0], haut[1] + .02, haut[2]], [haut[0], haut[1] + .03, haut[2]], r * .7, TROU, r * .7, 7)
    this.emetteurs.push({ pos: [haut[0], haut[1] + .05, haut[2]], dir: [0, 1, 0], os: this.courant, genre, debit, taille: r * 1.1, vitesse: genre === 'fumee' ? .6 : .8, rythme })
    return this
  }
  /** foyer vu a travers une grille */
  foyer(c: V, l: number, h: number) {
    this.bloc([c[0], c[1], c[2] - .02], l, h, .03, BRAISE); for (let i = 0; i <= 4; i++) this.bloc([c[0] - l / 2 + l * i / 4, c[1], c[2] + .005], .018, h + .03, .025, FER)
    return this.bloc([c[0], c[1] + h / 2 + .015, c[2]], l + .05, .035, .05, LAITON).bloc([c[0], c[1] - h / 2 - .015, c[2]], l + .05, .035, .05, LAITON)
  }
  /** oeil a monture : la lueur est au fond de la lunette */
  oeil(c: V, r: number, mat = LAITON) { return this.tube([c[0], c[1], c[2] - .035], [c[0], c[1], c[2] + .012], r * 1.45, mat, r * 1.3, 8).tube([c[0], c[1], c[2] + .006], [c[0], c[1], c[2] + .02], r, LUEUR, r * .8, 8) }
  /** les jambes : cuisse, verin, rotule, tibia et semelle */
  jambes(s: Squelette, r: number, mat: number, mat2 = FER, semelle: V = [.15, .07, .27]) {
    const H = hanche(s), G = H - s.l1
    for (const [x, z, , c] of pattes(s)) {
      this.dans(c).boule([x, H, z], r * 1.25, mat2, 6).tube([x, H, z], [x, G, z], r * 1.1, mat, r * .85).tube([x, H - .05, z - s.genou * r * 1.5], [x, G + .08, z - s.genou * r * .9], r * .3, ACIER, r * .3, 5)
      this.dans(c + 1).tube([x - r * 1.2, G, z], [x + r * 1.2, G, z], r * .75, LAITON).tube([x, G, z], [x, s.cheville, z], r * .85, mat2, r * .65).tube([x, G - .09, z], [x, G - .14, z], r * 1.1, mat, r * 1.1)
      this.dans(c + 2).boule([x, s.cheville, z], r * .8, LAITON, 6)
      if (s.disque) this.tube([x, 0, z], [x, .035, z], s.disque, TOLE, s.disque * .96, 12, .6).anneau([x, .045, z], 1, s.disque * .95, .012, ROUILLE, 12).tube([x, .03, z], [x, s.cheville, z], r, BRONZE, r * .6)
      else this.bloc([x, semelle[1] / 2, z + semelle[2] * .17], semelle[0], semelle[1], semelle[2], FER, .5).bloc([x, semelle[1] + .012, z + semelle[2] * .1], semelle[0] * .75, .025, semelle[2] * .6, mat)
    }
    return this
  }
  /** un bras : epauliere, deux segments, coude et pince */
  bras(s: Squelette, signe: 1 | -1, r: number, mat: number, mat2 = FER, pince = true) {
    const x = signe * s.ex, coude = s.ey - s.bras, main = coude - s.avant
    this.dans(signe > 0 ? BG : BD).boule([x, s.ey, s.ez], r * 1.7, mat, 8, .9).tube([x, s.ey, s.ez], [x, coude, s.ez], r, mat2, r * .85).tube([x, s.ey - s.bras * .25, s.ez], [x, s.ey - s.bras * .65, s.ez], r * 1.35, mat, r * 1.25)
    this.dans(signe > 0 ? AG : AD).tube([x - r * 1.25, coude, s.ez], [x + r * 1.25, coude, s.ez], r * .8, LAITON).tube([x, coude, s.ez], [x, main, s.ez], r * .9, mat, r * 1.15).tube([x, main, s.ez], [x, main - .03, s.ez], r * 1.35, LAITON, r * 1.2)
    if (pince) for (const k of [-1, 1]) this.tube([x + k * r * .7, main - .02, s.ez], [x + k * r * .25, main - .13, s.ez + .035], r * .38, ACIER, r * .18, 5)
    return this
  }
}

// ---------------------------------------------------------------- les silhouettes
interface Modele { s: Partial<Squelette>; monter(a: Atelier, s: Squelette): void; travail?: 'pelle' | 'leve' | 'tire' | 'outil' }

const CREATURES: Record<string, Modele> = {
  // grand, noir de charbon, bras demesures dont l'un finit en pelle, tete reduite a une fente
  chauffeur: {
    s: { ex: .4, ey: 1.45, bras: .42, avant: .42, ecart: .18, pas: .46, penche: .12, cou: [0, 1.53, .05], duree: 1.5 }, travail: 'pelle',
    monter(a, s) {
      a.dans(TRONC).tube([0, .86, 0], [0, 1.02, 0], .17, FER, .22).tube([0, 1.0, 0], [0, 1.45, 0], .25, NOIR, .31, 10).tube([0, 1.45, 0], [0, 1.56, 0], .31, FER, .2, 10).anneau([0, 1.05, 0], 1, .262, .016, BRONZE).anneau([0, 1.4, 0], 1, .312, .016, BRONZE).rivets([0, 1.44, 0], .318, 14, BRONZE).foyer([0, 1.18, .285], .22, .17)
      a.cheminee([-.13, 1.38, -.26], .5, .06, FER, 'fumee', .35, 0).tube([.14, 1.02, -.28], [.14, 1.46, -.28], .09, CUIVRE, .09, 8).cheminee([.14, 1.46, -.28], .14, .032, CUIVRE, 'vapeur', .25, .5)
      // le masque pare-feu, poli, tient a deux charnieres d'epaule : le feu vient toujours de devant
      a.bloc([0, 1.64, .3], .38, .3, .02, LAITON, .7).bloc([0, 1.68, .312], .27, .05, .006, AMBRE).bloc([0, 1.68, .316], .24, .012, .004, LUEUR).rivets([0, 1.52, .3], .1, 6, FER)
      for (const x of [-.21, .21]) a.tube([x, 1.52, .16], [x * .9, 1.64, .3], .016, FER, .016, 5).tube([x - .04, 1.52, .16], [x + .04, 1.52, .16], .025, BRONZE)
      a.dans(TETE).bloc([0, 1.66, .05], .24, .2, .22, FER, .4).bloc([0, 1.67, .165], .18, .032, .01, LUEUR).bloc([0, 1.72, .17], .2, .03, .02, BRONZE).tube([0, 1.76, .02], [0, 1.82, 0], .1, FER, .05)
      a.jambes(s, .075, NOIR, FER, [.18, .08, .29]).bras(s, 1, .065, NOIR, FER).bras(s, -1, .07, FER, NOIR, false)
      const m = s.ey - s.bras - s.avant, x = -s.ex
      a.dans(AD).tube([x, m, 0], [x, m - .1, .05], .03, ACIER).bloc([x, m - .12, .14], .27, .03, .26, ACIER, .7).bloc([x - .13, m - .08, .14], .02, .08, .24, TOLE, .6).bloc([x + .13, m - .08, .14], .02, .08, .24, TOLE, .6).bloc([x, m - .08, .02], .27, .1, .02, TOLE, .6)
    },
  },
  // gabarit commun de serie V : tonneau rouge minium, tete derriere une grille, yeux depareilles, genoux inverses
  ouvre_serie_v: {
    s: { ex: .4, ey: 1.3, bras: .3, avant: .34, ecart: .19, l1: .34, l2: .34, genou: -1, pas: .36, roulis: .075, cou: [0, 1.45, .03], duree: 1.05 }, travail: 'tire',
    monter(a, s) {
      a.dans(TRONC).tube([0, .72, 0], [0, .86, 0], .2, FER, .3, 10).tube([0, .84, 0], [0, 1.16, 0], .3, MINIUM, .36, 12).tube([0, 1.16, 0], [0, 1.44, 0], .36, MINIUM, .29, 12).tube([0, 1.44, 0], [0, 1.52, 0], .29, FER, .16, 12)
      for (const y of [.9, 1.16, 1.4]) a.anneau([0, y, 0], 1, y === 1.16 ? .368 : .32, .018, FER, 12).rivets([0, y + .032, 0], y === 1.16 ? .365 : .318, 16)
      a.dents([.355, 1.0, .02], 0, .11, .04, 10, LAITON).dents([.355, .9, .11], 0, .052, .04, 7, BRONZE).bloc([0, 1.04, .34], .16, .2, .03, MAT).tube([0, 1.04, .36], [0, 1.04, .372], .06, PORCELAINE).bloc([0, 1.06, .376], .008, .05, .004, NOIR)
      a.cheminee([.12, 1.42, -.2], .28, .05, FER, 'vapeur', .3, .55).tube([-.3, 1.1, -.24], [-.13, 1.5, -.22], .035, CUIVRE).tube([-.3, 1.1, -.24], [-.18, .92, -.26], .035, CUIVRE)
      a.dans(TETE).tube([0, 1.46, .02], [0, 1.66, .02], .17, FONTE, .15, 10).boule([0, 1.66, .02], .15, FONTE, 10, .55).oeil([-.062, 1.585, .19], .042).oeil([.07, 1.56, .185], .027, BRONZE)
      for (const y of [1.51, 1.625]) a.bloc([0, y, .2], .27, .016, .018, LAITON)
      for (const x of [-.135, 0, .135]) a.bloc([x, 1.567, .2], .016, .13, .018, LAITON)
      a.jambes(s, .08, FER, MINIUM, [.2, .08, .26]).bras(s, -1, .062, MINIUM, FER)
      // le bras gauche vient d'une autre serie : fer noir, plus long, plus lourd
      a.bras({ ...s, avant: .42 }, 1, .082, FER, FONTE)
    },
  },
  // maigre, bati pour la vitesse : jambes a ressort, tubes a cartouches au dos, tete profilee
  coursier: {
    s: { ex: .24, ey: 1.45, bras: .3, avant: .3, ecart: .11, l1: .45, l2: .48, genou: -1, pas: .72, leve: .2, penche: .34, roulis: .015, cou: [0, 1.52, .02], duree: .62 }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).tube([0, .98, 0], [0, 1.14, 0], .09, FER, .075).tube([0, 1.12, 0], [0, 1.48, 0], .1, LAITON, .17, 9).anneau([0, 1.3, 0], 1, .138, .012, FER).boule([0, 1.48, 0], .17, LAITON, 9, .5).dents([0, 1.06, .02], 2, .08, .09, 9, BRONZE).dents([.105, 1.01, .02], 2, .045, .09, 7, ACIER)
      for (const x of [-.1, 0, .1]) { const y = x ? 1.5 : 1.58; a.tube([x, 1.12, -.2], [x, y, -.2], .042, CUIVRE, .042, 7).tube([x, y, -.2], [x, y + .04, -.2], .05, LAITON, .03, 7) }
      a.cheminee([.14, 1.4, -.1], .16, .025, CUIVRE, 'vapeur', .2, 1.6)
      a.dans(TETE).tube([0, 1.53, .02], [0, 1.66, .02], .035, ACIER).tube([0, 1.69, -.12], [0, 1.69, .08], .075, MAT, .085, 9).tube([0, 1.69, .08], [0, 1.66, .25], .085, MAT, .012, 9).bloc([0, 1.705, .15], .13, .018, .04, LUEUR).bloc([0, 1.79, -.08], .014, .13, .17, CUIVRE)
      a.jambes(s, .045, ACIER, FER, [.09, .05, .24]).bras(s, -1, .038, FER, ACIER)
      // l'autre epaule porte le tambour a plis, et la tige lestee fouette derriere
      a.dans(TRONC).tube([.16, 1.44, 0], [.38, 1.44, 0], .12, BRONZE, .12, 11).anneau([.21, 1.44, 0], 0, .125, .012, LAITON, 11).anneau([.33, 1.44, 0], 0, .125, .012, LAITON, 11).bloc([.27, 1.555, 0], .12, .025, .08, FER)
      a.tube([0, 1.06, -.06], [0, 1.0, -.62], .016, ACIER, .011, 6).boule([0, .995, -.66], .055, FONTE, 8)
      const H = hanche(s), G = H - s.l1
      for (const [x, t] of [[s.ecart, TG], [-s.ecart, TD]] as const) { a.dans(t); for (let k = 0; k < 6; k++) a.anneau([x, G - .2 - k * .045, 0], 1, .06, .009, CUIVRE, 8) }
    },
  },
  // trepied trapu, torse carre ou la piece se tient, deux bras de force et deux bras fins, tambour a lentilles
  ajusteur: {
    s: { ex: .34, ey: 1.3, bras: .26, avant: .3, ecart: .2, l1: .4, l2: .4, pas: .34, leve: .07, penche: .04, roulis: .015, cou: [0, 1.5, 0], duree: 1.25, tiers: true }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).tube([0, .84, -.04], [0, 1.0, -.02], .2, FER, .17).bloc([0, 1.21, 0], .5, .46, .3, VERT, .6).bloc([0, 1.45, 0], .54, .035, .34, LAITON).bloc([0, .975, 0], .54, .035, .34, LAITON)
      for (const x of [-.21, .21]) for (const y of [1.02, 1.4]) a.bloc([x, y, .155], .03, .03, .012, LAITON)
      // le marbre de tracage, sur la poitrine, avec la came en cours
      a.bloc([0, 1.22, .175], .34, .3, .04, ACIER, .9).bloc([0, 1.065, .22], .36, .02, .07, LAITON).dents([.03, 1.2, .215], 2, .07, .025, 11, BRONZE).tube([-.1, 1.12, .205], [-.04, 1.3, .21], .006, ACIER, .002, 4)
      a.cheminee([-.16, 1.46, -.12], .2, .035, CUIVRE, 'vapeur', .2, .7).tube([.14, 1.0, -.17], [.14, 1.4, -.17], .07, CUIVRE, .07, 8)
      // les deux bras fins, replies par-dessus comme des compas
      for (const k of [-1, 1]) a.boule([k * .24, 1.49, -.04], .04, LAITON, 6).tube([k * .24, 1.49, -.04], [k * .44, 1.78, .02], .018, ACIER).boule([k * .44, 1.78, .02], .028, BRONZE, 6).tube([k * .44, 1.78, .02], [k * .14, 1.36, .25], .015, ACIER).tube([k * .14, 1.36, .25], [k * .07, 1.26, .23], .009, BRONZE, .002, 5)
      a.dans(TETE).tube([0, 1.47, 0], [0, 1.54, 0], .07, FER).tube([0, 1.54, 0], [0, 1.72, 0], .13, MAT, .13, 12).tube([0, 1.72, 0], [0, 1.75, 0], .14, LAITON, .1, 12)
      for (const [t, r] of [[0, .055], [1.15, .035], [-1.15, .03], [2.4, .04]] as const) { const x = Math.sin(t), z = Math.cos(t); a.tube([x * .11, 1.63, z * .11], [x * (.17 + r), 1.63, z * (.17 + r)], r * .8, LAITON, r, 9).tube([x * (.17 + r), 1.63, z * (.17 + r)], [x * (.176 + r), 1.63, z * (.176 + r)], r * .82, AMBRE, r * .82, 9) }
      a.jambes(s, .065, VERT, FER, [.16, .06, .2]).bras(s, 1, .065, VERT, FER).bras(s, -1, .065, VERT, FER)
    },
  },
  // 2,35 m, une haute cloche sur des echasses : falot au sommet, couvertures au dos, pas d'yeux, il ecoute
  veilleur: {
    s: { ex: .24, ey: 1.4, bras: .36, avant: .4, ecart: .11, l1: .52, l2: .5, pas: .6, leve: .14, penche: .08, cou: [0, 1.56, 0], duree: 1.9 }, travail: 'leve',
    monter(a, s) {
      a.dans(TRONC).tube([0, 1.06, 0], [0, 1.12, 0], .23, LAITON, .22, 12).tube([0, 1.1, 0], [0, 1.45, 0], .22, BRONZE, .14, 12).boule([0, 1.45, 0], .14, BRONZE, 12, .6).rivets([0, 1.14, 0], .222, 14, FER).foyer([0, 1.22, .215], .13, .11)
      for (const [y, l] of [[1.5, .5], [1.36, .56], [1.22, .46]] as const) a.tube([-l / 2, y, -.22], [l / 2, y, -.22], .07, MAILLES, .07, 9).anneau([-l / 4, y, -.22], 0, .074, .008, FER, 8).anneau([l / 4, y, -.22], 0, .074, .008, FER, 8)
      // la tige d'ecoute descend de l'epaule jusqu'au pave
      a.tube([.2, 1.5, .02], [.34, .9, .2], .014, ACIER, .012, 5).tube([.34, .9, .2], [.38, .09, .3], .012, ACIER, .01, 5).tube([.38, .09, .3], [.39, .01, .31], .015, LAITON, .075, 9).tube([.2, 1.5, .02], [.05, 1.57, .05], .012, CUIVRE).boule([.2, 1.5, .02], .032, LAITON, 6)
      a.dans(TETE).tube([0, 1.52, 0], [0, 1.6, 0], .05, FER).tube([0, 1.6, 0], [0, 1.63, 0], .12, LAITON, .11, 10).tube([0, 1.63, 0], [0, 1.82, 0], .078, LAMPE, .078, 10).tube([0, 1.82, 0], [0, 1.9, 0], .14, FER, .03, 10).anneau([0, 1.94, 0], 2, .035, .008, LAITON, 8)
      for (let k = 0; k < 4; k++) { const t = (k + .5) / 4 * Math.PI * 2; a.tube([Math.cos(t) * .1, 1.62, Math.sin(t) * .1], [Math.cos(t) * .1, 1.83, Math.sin(t) * .1], .008, LAITON, .008, 4) }
      a.jambes(s, .036, FER, ACIER, [.1, .045, .26]).bras(s, 1, .032, FER, ACIER).bras(s, -1, .032, FER, ACIER)
      a.lampes.push({ pos: [0, 1.72, 0], dir: [0, -1, 0], os: TETE, puissance: 34, couleur: [1, .66, .3], portee: 7, angle: 360, ombre: false, groupe: 'rue' })
    },
  },
  // trois corps en un : deux chaudieres et un coffre, trois bras, des jambes qui ne sont pas soeurs
  chimere: {
    s: { ex: .34, ey: 1.38, bras: .36, avant: .36, ecart: .2, pas: .34, roulis: .1, penche: .1, cou: [.12, 1.5, .03], duree: 1.7 }, travail: 'tire',
    monter(a, s) {
      a.dans(TRONC).tube([0, .84, 0], [0, .98, 0], .2, FER, .24).tube([-.05, .96, -.02], [-.14, 1.36, -.04], .23, ROUILLE, .2, 10).boule([-.14, 1.36, -.04], .2, ROUILLE, 10, .7).bloc([.15, 1.18, .06], .3, .34, .3, BLEU, .7).tube([.12, 1.34, -.14], [.2, 1.6, -.2], .12, CUIVRE, .1, 9).boule([.2, 1.6, -.2], .1, CUIVRE, 8)
      a.anneau([-.07, 1.04, -.02], 1, .235, .016, LAITON).rivets([-.11, 1.24, -.04], .222, 11, FER).dents([.31, 1.12, .08], 0, .09, .035, 9, BRONZE).dents([.31, 1.0, .13], 0, .05, .035, 7, LAITON).tube([-.1, 1.28, .16], [.14, 1.04, .22], .03, CUIVRE).foyer([-.08, 1.12, .215], .12, .09)
      a.cheminee([-.2, 1.44, -.08], .34, .055, TOLE, 'fumee', .2, 0).cheminee([.22, 1.66, -.2], .12, .025, FER, 'vapeur', .3, .9)
      // le troisieme bras, greffe sur le coffre
      a.tube([.27, 1.2, .14], [.34, 1.02, .28], .03, FER).tube([.34, 1.02, .28], [.2, .92, .38], .024, BRONZE).tube([.2, .92, .38], [.17, .86, .4], .016, ACIER, .004, 5)
      a.dans(TETE).boule([.12, 1.66, .06], .14, PORCELAINE, 10).oeil([.08, 1.68, .2], .03, FER).oeil([.19, 1.64, .17], .018).bloc([.12, 1.6, .185], .13, .02, .02, FER).tube([.02, 1.73, .02], [-.08, 1.9, -.02], .02, BRONZE).boule([-.08, 1.9, -.02], .04, BRONZE, 6)
      a.dans(CG).boule([.2, .93, 0], .09, FER, 6).tube([.2, .93, 0], [.2, .51, 0], .085, ROUILLE, .07).dans(TG).tube([.11, .51, 0], [.29, .51, 0], .06, LAITON).tube([.2, .51, 0], [.2, .09, 0], .07, FER, .055).dans(PG).bloc([.2, .04, .05], .2, .08, .3, FONTE, .6)
      a.dans(CD).boule([-.2, .93, 0], .06, FER, 6).tube([-.2, .93, 0], [-.2, .51, 0], .045, ACIER).tube([-.2, .9, -.09], [-.2, .58, -.06], .02, CUIVRE).dans(TD).tube([-.26, .51, 0], [-.14, .51, 0], .045, BRONZE).tube([-.2, .51, 0], [-.2, .09, 0], .038, ACIER).dans(PD).tube([-.2, .09, 0], [-.2, 0, .01], .05, FER, .08)
      a.bras(s, 1, .06, BLEU, FER).bras({ ...s, ey: 1.3, bras: .28, avant: .46 }, -1, .044, BRONZE, ACIER)
    },
  },
  // un buste sans jambes sur un chariot bas, qui se pousse et tient la cle
  demi_corps: {
    s: { ex: .36, ey: 1.13, bras: .34, avant: .4, penche: .08, roulis: .02, cou: [0, 1.26, 0], duree: 1.6, roue: .17, ecart: .2 }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).bloc([0, .33, 0], .62, .07, .72, TOLE, .7).bloc([0, .385, 0], .54, .05, .6, FER, .4).anneau([0, .42, 0], 1, .24, .02, BRONZE, 12).tube([0, .4, 0], [0, .72, 0], .2, FER, .17).tube([0, .7, 0], [0, 1.2, 0], .2, MAT, .28, 10).tube([0, 1.2, 0], [0, 1.28, 0], .28, FER, .14, 10).anneau([0, .78, 0], 1, .212, .016, FER).rivets([0, 1.16, 0], .28, 13, FER).tube([0, .95, .24], [0, .95, .262], .075, PORCELAINE).cheminee([-.12, 1.2, -.18], .3, .045, FER, 'vapeur', .2, .4)
      a.dans(TETE).tube([0, 1.28, 0], [0, 1.34, 0], .06, FER).boule([0, 1.45, 0], .14, CUIVRE, 10).oeil([-.055, 1.46, .13], .03).oeil([.055, 1.46, .13], .03).bloc([0, 1.385, .125], .11, .02, .03, FER)
      for (const x of [-.3, .3]) for (const z of [-.25, .25]) { a.dans(TRONC).tube([x * .7, .3, z], [x * 1.12, .17, z], .022, FER) }
      a.dans(ROUE); for (const x of [-.34, .34]) { a.anneau([x, .17, 0], 0, .155, .022, FONTE, 12).tube([x - .03, .17, 0], [x + .03, .17, 0], .045, LAITON); for (let k = 0; k < 6; k++) { const t = k / 6 * Math.PI * 2; a.tube([x, .17, 0], [x, .17 + Math.cos(t) * .15, Math.sin(t) * .15], .012, ACIER, .012, 4) } }
      a.bras(s, 1, .055, MAT, FER).bras(s, -1, .055, MAT, FER)
      const m = s.ey - s.bras - s.avant
      a.dans(AD).tube([-s.ex, m - .08, .03], [-s.ex, m - .08, .2], .014, LAITON).bloc([-s.ex, m - .08, .23], .12, .03, .05, LAITON)
    },
  },
  // enorme, des cles au bout des bras, un volant demultiplie a l'epaule : un outil avant un corps
  vannier: {
    s: { ex: .5, ey: 1.42, bras: .34, avant: .42, ecart: .24, l1: .36, l2: .36, pas: .38, roulis: .07, penche: .16, cou: [0, 1.45, .12], duree: 1.7 }, travail: 'tire',
    monter(a, s) {
      a.dans(TRONC).tube([0, .74, 0], [0, .9, 0], .24, FER, .3, 10).tube([0, .88, 0], [0, 1.52, 0], .33, FONTE, .43, 12).boule([0, 1.52, 0], .43, FONTE, 12, .36).anneau([0, .98, 0], 1, .35, .024, BRONZE, 12).anneau([0, 1.44, 0], 1, .425, .024, BRONZE, 12).rivets([0, 1.49, 0], .43, 18, BRONZE).rivets([0, .94, 0], .345, 14, BRONZE)
      a.dents([.3, 1.68, -.06], 2, .15, .05, 14, LAITON).dents([.11, 1.66, -.06], 2, .075, .05, 9, BRONZE).anneau([-.28, 1.74, -.1], 0, .2, .025, MINIUM, 14)
      for (let k = 0; k < 4; k++) { const t = k / 4 * Math.PI; a.tube([-.28, 1.74 + Math.cos(t) * .2, -.1 + Math.sin(t) * .2], [-.28, 1.74 - Math.cos(t) * .2, -.1 - Math.sin(t) * .2], .012, FER, .012, 4) }
      a.tube([-.28, 1.45, -.1], [-.28, 1.74, -.1], .03, ACIER)
      // les cles du quartier pendent au dos
      for (const [x, l] of [[-.2, .42], [-.07, .34], [.06, .46], [.19, .3]] as const) a.tube([x, 1.32, -.42], [x, 1.32 - l, -.44], .016, ACIER, .016, 5).bloc([x, 1.32 - l, -.44], .08, .03, .03, ACIER).anneau([x, 1.35, -.42], 2, .03, .007, LAITON, 8)
      a.cheminee([0, 1.56, -.3], .36, .08, FER, 'fumee', .3, 0)
      a.dans(TETE).tube([0, 1.52, .14], [0, 1.68, .16], .13, FER, .12, 10).boule([0, 1.68, .16], .12, FER, 10, .6).bloc([0, 1.615, .285], .16, .03, .02, LUEUR)
      a.jambes(s, .1, FONTE, FER, [.24, .1, .34]).bras(s, 1, .09, FONTE, FER, false).bras(s, -1, .09, FONTE, FER, false)
      const m = s.ey - s.bras - s.avant
      for (const [x, os] of [[s.ex, AG], [-s.ex, AD]] as const) a.dans(os).tube([x, m, 0], [x, m - .2, 0], .034, ACIER).bloc([x, m - .22, 0], .2, .05, .06, ACIER, .6).bloc([x - .09, m - .27, 0], .035, .08, .06, ACIER, .6).bloc([x + .09, m - .27, 0], .035, .08, .06, ACIER, .6)
    },
  },
  // series III et IV : fer noir rivete, lentille a volet, tuyau de poele et verins a nu
  ouvre_serie_iii: {
    s: { ex: .33, ey: 1.44, bras: .36, avant: .36, ecart: .15, pas: .42, penche: .09, roulis: .045, cou: [0, 1.52, .02], duree: 1.3 }, travail: 'tire',
    monter(a, s) {
      a.dans(TRONC).tube([0, .9, 0], [0, 1.04, 0], .14, ROUILLE, .2).tube([0, 1.02, 0], [0, 1.5, 0], .23, FER, .25, 9, .7).tube([0, 1.5, 0], [0, 1.55, 0], .25, FER, .1, 9)
      for (const y of [1.06, 1.26, 1.46]) a.rivets([0, y, 0], .245, 15, FER).anneau([0, y - .03, 0], 1, .24, .009, ACIER, 9)
      a.bloc([0, 1.24, .245], .2, .26, .02, ROUILLE, .8).tube([0, 1.3, .25], [0, 1.3, .268], .055, PORCELAINE).bloc([.012, 1.31, .272], .006, .042, .003, NOIR).tube([-.07, 1.15, .25], [.07, 1.15, .25], .012, CUIVRE)
      a.cheminee([-.13, 1.46, -.18], .46, .052, TOLE, 'fumee', .18, 0).tube([.2, 1.4, -.14], [.27, 1.0, -.1], .024, CUIVRE).tube([.27, 1.0, -.1], [.16, .94, .05], .024, CUIVRE)
      a.dans(TETE).tube([0, 1.53, .02], [0, 1.6, .02], .055, FER).bloc([0, 1.7, .02], .25, .2, .23, FER, .6).tube([.02, 1.7, .12], [.02, 1.7, .2], .068, ACIER, .058, 10).tube([.02, 1.7, .199], [.02, 1.7, .205], .045, TROU, .045, 10).boule([.02, 1.69, .204], .018, LAMPE, 6).bloc([.02, 1.76, .2], .13, .035, .012, ROUILLE, .8).bloc([-.085, 1.67, .14], .03, .09, .012, TROU)
      a.jambes(s, .058, FER, ACIER, [.14, .065, .28]).bras(s, 1, .055, FER, ACIER).bras({ ...s, avant: .32 }, -1, .048, ROUILLE, FER)
    },
  },
  // soutier : une cloche a trois pieds-raquettes, coiffee d'une tremie, qui sonde le tas a la perche
  soutier: {
    s: { ex: .4, ey: 1.18, bras: .32, avant: .36, ecart: .25, l1: .31, l2: .31, pas: .3, leve: .08, penche: .1, roulis: .025, cou: [0, 1.28, .12], duree: 1.8, tiers: true, disque: .19 }, travail: 'tire',
    monter(a, s) {
      a.dans(TRONC).tube([0, .6, 0], [0, .7, 0], .43, FER, .42, 14).tube([0, .7, 0], [0, 1.16, 0], .39, CHARBON, .28, 14).boule([0, 1.16, 0], .28, FER, 14, .6).anneau([0, .7, 0], 1, .41, .022, BRONZE, 14).anneau([0, .98, 0], 1, .325, .014, ROUILLE, 14).rivets([0, .75, 0], .395, 18, ROUILLE)
      a.tube([0, 1.3, -.06], [0, 1.66, -.06], .13, ROUILLE, .33, 10, .8).anneau([0, 1.66, -.06], 1, .33, .022, FER, 12).boule([0, 1.63, -.06], .29, CHARBON, 10, .3).cheminee([-.3, .96, -.2], .34, .038, FER, 'fumee', .15, 0)
      // la perche telescopique sur sa fourche d'epaule : trois tubes
      a.tube([-.36, 1.28, -.3], [-.4, .98, .2], .024, ACIER).tube([-.4, .98, .2], [-.43, .56, .7], .018, ACIER).tube([-.43, .56, .7], [-.46, .03, 1.02], .012, ACIER, .006).tube([-.36, 1.22, -.08], [-.36, 1.34, -.14], .018, FER)
      a.dans(TETE).tube([0, 1.2, .2], [0, 1.34, .36], .035, FER).tube([0, 1.34, .36], [0, 1.36, .46], .05, BRONZE).boule([0, 1.36, .48], .048, LAMPE, 7)
      for (const r of [.072, .09]) a.anneau([0, 1.36, .48], 1, r, .005, LAITON, 10).anneau([0, 1.36, .48], 0, r, .005, LAITON, 10).anneau([0, 1.36, .48], 2, r, .005, LAITON, 10)
      a.jambes(s, .075, FER, ROUILLE).bras(s, 1, .06, ROUILLE, FER).bras(s, -1, .06, ROUILLE, FER)
    },
  },
  // grosse-tete : un crane de laiton, des tambours de compte sur le ventre, des membres grêles
  grosse_tete: {
    s: { ex: .27, ey: .99, bras: .26, avant: .27, ecart: .13, l1: .27, l2: .27, cheville: .08, pas: .3, leve: .07, roulis: .07, cou: [0, 1.06, 0], duree: .95 }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).tube([0, .58, 0], [0, .7, 0], .1, FER, .16).tube([0, .68, 0], [0, 1.04, 0], .2, VERT, .21, 10).tube([0, 1.04, 0], [0, 1.09, 0], .21, FER, .08, 10).anneau([0, .72, 0], 1, .205, .012, LAITON)
      a.bloc([0, .86, .2], .3, .16, .04, LAITON, .6); for (const x of [-.09, -.03, .03, .09]) a.tube([x - .024, .86, .225], [x + .024, .86, .225], .045, PORCELAINE, .045, 9).bloc([x, .86, .272], .03, .012, .004, NOIR)
      a.cheminee([0, 1.02, -.17], .17, .032, CUIVRE, 'vapeur', .12, 1.2)
      a.dans(TETE).tube([0, 1.07, 0], [0, 1.16, 0], .06, FER).boule([0, 1.46, 0], .36, MAT, 12, .95).anneau([0, 1.38, 0], 1, .35, .016, FER, 16).anneau([0, 1.62, 0], 1, .3, .016, BRONZE, 14).rivets([0, 1.66, 0], .275, 14, BRONZE)
      for (const x of [-.11, .11]) a.anneau([x, 1.45, .345], 2, .075, .012, LAITON, 12).tube([x, 1.45, .32], [x, 1.45, .345], .065, AMBRE, .065, 12).bloc([x, 1.45, .352], .022, .022, .004, LUEUR)
      a.bloc([0, 1.45, .35], .07, .012, .012, LAITON).bloc([0, 1.27, .32], .14, .022, .03, FER).dents([.37, 1.46, 0], 0, .09, .035, 10, BRONZE).dents([.37, 1.34, .06], 0, .045, .035, 7, LAITON).tube([0, 1.8, 0], [0, 1.9, 0], .02, FER).boule([0, 1.91, 0], .035, LAITON, 6)
      // le poids de plomb dans le dos, sans lequel la tete l'emporterait
      a.dans(TRONC).tube([0, 1.0, -.2], [0, .74, -.3], .008, ACIER, .008, 4).tube([0, .74, -.3], [0, .58, -.3], .08, FONTE, .095, 9).anneau([0, .75, -.3], 2, .022, .007, FER, 8)
      a.jambes(s, .04, TOLE, FER, [.11, .055, .2]).bras(s, 1, .03, VERT, ACIER).bras(s, -1, .03, VERT, ACIER)
    },
  },
  // la petite : grosse tete, deux cheminees inegales, yeux de compteur, la place vide de l'accumulateur
  soixante_deux: {
    s: { ex: .25, ey: 1.04, bras: .24, avant: .25, ecart: .12, l1: .25, l2: .25, cheville: .08, pas: .3, leve: .07, cou: [0, 1.13, 0], duree: .8, roulis: .06 }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).tube([0, .55, 0], [0, .68, 0], .11, FER, .14).tube([0, .66, 0], [0, 1.1, 0], .17, MAT, .19, 10).tube([0, 1.1, 0], [0, 1.15, 0], .19, FER, .09, 10).anneau([0, .72, 0], 1, .178, .012, ACIER).bloc([0, .92, -.17], .2, .28, .02, TROU).anneau([0, .92, -.19], 2, .1, .012, LAITON, 8).bloc([0, .84, .2], .2, .24, .035, BRONZE, .6).rivets([0, 1.06, 0], .19, 9, ACIER)
      a.dans(TETE).boule([0, 1.45, 0], .32, LAITON, 12, .95).anneau([0, 1.45, 0], 1, .322, .014, FER, 14)
      for (const x of [-.12, .12]) a.tube([x, 1.46, .26], [x, 1.46, .315], .095, ACIER, .09, 12).tube([x, 1.46, .31], [x, 1.46, .322], .075, PORCELAINE, .075, 12).bloc([x + .018, 1.48, .326], .01, .055, .004, NOIR).bloc([x, 1.46, .326], .02, .02, .006, LUEUR)
      a.cheminee([-.12, 1.68, -.05], .22, .045, FER, 'vapeur', .2, .8).cheminee([.13, 1.69, -.02], .11, .032, CUIVRE, 'vapeur', .12, 1.3)
      a.jambes(s, .042, TOLE, FER, [.11, .06, .19]).bras(s, 1, .032, ROUILLE, FER).bras(s, -1, .032, ACIER, FER)
    },
  },
  // premiere chauffeuse : large, basse, masque de chauffe a mica, tablier de mailles, toles bleuies
  tisonne: {
    s: { ex: .43, ey: 1.36, bras: .32, avant: .36, ecart: .2, l1: .36, l2: .36, pas: .4, roulis: .06, penche: .09, cou: [0, 1.47, .06], duree: 1.4 }, travail: 'pelle',
    monter(a, s) {
      a.dans(TRONC).tube([0, .74, 0], [0, .9, 0], .25, FER, .29, 10).tube([0, .88, 0], [0, 1.46, 0], .32, BLEU, .39, 12).boule([0, 1.46, 0], .39, BLEU, 12, .38).anneau([0, .95, 0], 1, .33, .02, ACIER, 12).rivets([0, 1.4, 0], .385, 18, ACIER)
      a.bloc([0, .72, .35], .5, .52, .025, MAILLES).bloc([0, 1.0, .355], .54, .06, .04, ACIER).cheminee([-.17, 1.5, -.24], .36, .065, FER, 'fumee', .25, 0).cheminee([.17, 1.5, -.24], .24, .045, FER, 'vapeur', .25, .5)
      a.dans(TETE).boule([0, 1.64, .06], .15, FER, 10).bloc([0, 1.63, .21], .27, .24, .025, ACIER, .7).bloc([0, 1.66, .227], .2, .06, .01, AMBRE).bloc([0, 1.66, .222], .18, .03, .006, LUEUR).tube([-.16, 1.66, .08], [-.14, 1.65, .2], .022, LAITON).tube([.16, 1.66, .08], [.14, 1.65, .2], .022, LAITON)
      a.jambes(s, .09, BLEU, FER, [.21, .09, .3]).bras(s, 1, .08, BLEU, FER).bras(s, -1, .08, BLEU, FER)
      for (const [x, os] of [[s.ex, AG], [-s.ex, AD]] as const) a.dans(os).tube([x, s.ey - s.bras - .06, 0], [x, s.ey - s.bras - .26, 0], .13, ACIER, .12, 9)
    },
  },
  // souffleuse clandestine : chalumeau, miroirs a loupe, sacoches, un cote du visage cache
  octavie: {
    s: { ex: .3, ey: 1.4, bras: .33, avant: .35, penche: .14, pas: .46, cou: [0, 1.5, .02], duree: 1.2 }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).tube([0, .9, 0], [0, 1.04, 0], .13, FER, .16).tube([0, .62, 0], [0, 1.5, 0], .3, NOIR, .17, 11).tube([0, 1.48, 0], [0, 1.56, 0], .19, FER, .1)
      for (const [x, y, z, l] of [[-.26, 1.02, .08, .14], [.27, .94, .02, .17], [-.2, .88, -.2, .12], [.16, 1.12, -.2, .15]] as const) a.bloc([x, y, z], l, l * 1.2, l * .7, BRONZE, .7).bloc([x, y + l * .55, z], l * 1.1, .03, l * .8, FER)
      a.tube([-.12, 1.02, -.24], [-.12, 1.5, -.24], .08, CUIVRE, .08, 9).tube([-.12, 1.5, -.24], [-.12, 1.56, -.24], .03, LAITON).cheminee([.12, 1.46, -.18], .2, .028, FER, 'vapeur', .15, .9)
      a.dans(TETE).boule([0, 1.66, .03], .13, MAT, 10).bloc([.07, 1.67, .13], .13, .17, .03, FER, .7).oeil([-.055, 1.68, .15], .025).anneau([-.13, 1.76, .17], 2, .04, .008, LAITON, 9).tube([-.13, 1.76, .165], [-.13, 1.76, .172], .034, PORCELAINE, .034, 9).tube([-.13, 1.72, .15], [-.1, 1.68, .08], .007, LAITON, .007, 4).tube([0, 1.75, .03], [0, 1.82, .03], .15, NOIR, .06, 11)
      a.jambes(s, .05, FER, ACIER, [.12, .06, .24]).bras(s, 1, .045, NOIR, FER).bras(s, -1, .045, NOIR, FER, false)
      const m = s.ey - s.bras - s.avant
      a.dans(AD).tube([-s.ex, m + .02, 0], [-s.ex, m - .08, .1], .024, LAITON).tube([-s.ex, m - .08, .1], [-s.ex, m - .11, .2], .012, CUIVRE, .006, 6).boule([-s.ex, m - .112, .215], .016, LAMPE, 6).tube([-s.ex, m, 0], [-.14, 1.0, -.3], .012, CUIVRE, .012, 4)
    },
  },
  // tenanciere a trois bras, tablier de laiton poli, burettes a la ceinture
  eulalie: {
    s: { ex: .42, ey: 1.4, bras: .32, avant: .34, ecart: .2, pas: .36, roulis: .05, cou: [0, 1.52, .02], duree: 1.3 }, travail: 'outil',
    monter(a, s) {
      a.dans(TRONC).tube([0, .86, 0], [0, 1.0, 0], .2, FER, .25, 10).tube([0, .98, 0], [0, 1.5, 0], .28, CUIVRE, .35, 12).boule([0, 1.5, 0], .35, CUIVRE, 12, .35).anneau([0, 1.04, 0], 1, .292, .018, LAITON, 12).rivets([0, 1.45, 0], .35, 16)
      a.bloc([0, .93, .3], .42, .5, .03, LAITON, .9).bloc([0, 1.19, .31], .48, .045, .05, FER)
      for (const x of [-.29, -.17, .17, .29]) { const z = Math.abs(x) > .2 ? .2 : .32; a.tube([x, .98, z], [x, 1.08, z], .035, AMBRE, .035, 7).tube([x, 1.08, z], [x, 1.14, z + .02], .008, LAITON, .005, 5) }
      // le troisieme bras coulisse sur un rail d'epaule
      a.tube([-.3, 1.72, -.14], [.3, 1.72, -.14], .022, ACIER).tube([-.24, 1.55, -.14], [-.24, 1.72, -.14], .018, FER).tube([.24, 1.55, -.14], [.24, 1.72, -.14], .018, FER).bloc([.1, 1.72, -.14], .1, .07, .07, LAITON).tube([.1, 1.74, -.12], [.18, 1.98, .06], .03, CUIVRE).tube([.18, 1.98, .06], [.12, 1.86, .3], .025, CUIVRE).tube([.12, 1.86, .3], [.12, 1.78, .32], .035, AMBRE, .035, 7)
      a.dans(TETE).boule([0, 1.68, .03], .15, MAT, 11).bloc([0, 1.62, .165], .17, .075, .03, FER).anneau([-.06, 1.71, .16], 2, .035, .008, LAITON, 8).anneau([.06, 1.71, .16], 2, .035, .008, LAITON, 8).oeil([-.06, 1.71, .15], .02).oeil([.06, 1.71, .15], .02).tube([0, 1.82, .02], [0, 1.88, .02], .07, LAITON, .03)
      a.jambes(s, .085, CUIVRE, FER, [.19, .08, .28]).bras(s, 1, .07, CUIVRE, FER).bras(s, -1, .07, CUIVRE, FER)
    },
  },
}

// ---------------------------------------------------------------- les cycles
const P = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z)
const R = new THREE.Matrix4(), E = new THREE.Euler()
/** tourne autour d'un pivot, puis deplace de t */
const autour = (p: V, rx: number, ry = 0, rz = 0, t: V = [0, 0, 0]) => P(p[0] + t[0], p[1] + t[1], p[2] + t[2]).multiply(R.makeRotationFromEuler(E.set(rx, ry, rz))).multiply(P(-p[0], -p[1], -p[2]))
const adouci = (t: number) => t * t * (3 - 2 * t)

/** les matrices de chaque os a la phase p (0..1) d'un cycle */
function poser(s: Squelette, cycle: string, p: number, travail: Modele['travail']): THREE.Matrix4[] {
  const M = Array.from({ length: NB }, () => new THREE.Matrix4()), T = Math.PI * 2, L = s.l1 + s.l2, H = hanche(s), marche = cycle === 'marche', onde = Math.sin(T * p)
  let bob = 0, lean = s.penche, roulis = 0, lacet = 0, tx = 0, tz = 0, tl = 0
  const br = [[0, -.12, .06], [0, -.12, -.06]] // epaule, coude, ecartement
  if (marche) {
    bob = -.022 * Math.cos(2 * T * p) * (s.roue ? 0 : 1); roulis = s.roulis * onde; lean += .03
    const amp = Math.min(.6, s.pas * .8); br[0][0] = amp * onde; br[1][0] = -amp * onde; br[0][1] = br[1][1] = -.3 - (s.duree < .9 ? .9 : 0)
    // sans jambes : les deux bras poussent ensemble
    if (s.roue) { br[0][0] = br[1][0] = -.35 + .55 * onde; br[0][1] = br[1][1] = -.5 }
  } else if (cycle === 'repos') {
    bob = .007 * onde; tl = .42 * Math.sin(T * p) ** 3; tx = .03 * Math.sin(2 * T * p); br[0][0] = .03 * onde; br[1][0] = -.02 * onde
  } else if (cycle === 'parle') {
    bob = .006 * Math.sin(2 * T * p); tx = .11 * Math.sin(3 * T * p); tl = .12 * onde; br[1][0] = -.55 - .3 * Math.sin(2 * T * p); br[1][1] = -1.0 + .3 * Math.sin(3 * T * p); br[1][2] = -.2; br[0][1] = -.35
  } else if (cycle === 'froid') {
    const f = Math.sin(8 * T * p); lean += .17; tx = .28; roulis = .012 * f; bob = -.015 + .004 * f
    br[0] = [-.42 + .05 * f, -1.5, -.28]; br[1] = [-.5 - .05 * f, -1.35, .28]
  } else if (cycle === 'travail') {
    const u = .5 - .5 * Math.cos(T * p)
    if (travail === 'pelle') { lean += .42 - .34 * u; lacet = .45 * onde; br[0] = [-.35 - .9 * u, -.55 + .3 * u, -.1]; br[1] = [-.35 - .9 * u, -.55 + .3 * u, .1]; tx = .12 * (1 - u) }
    else if (travail === 'leve') { lean -= .08 * u; br[0] = [.02, -.2, .08]; br[1] = [-.5 - 1.6 * u, -.5, -.1]; tl = .5 * onde }
    else if (travail === 'tire') { const v = .5 - .5 * Math.cos(2 * T * p); lean += .1 + .12 * v; br[0] = [-2.0 + 1.1 * v, -.3 - .9 * v, .05]; br[1] = [-2.0 + 1.1 * v, -.3 - .9 * v, -.05]; bob = -.03 * v }
    else { const f = Math.sin(6 * T * p); lean += .2; tx = .26; br[0] = [-.55 + .09 * f, -.95 - .12 * f, -.05]; br[1] = [-.6 - .09 * f, -.9 + .12 * f, .05]; tl = .08 * onde }
  }
  if (s.tiers && travail === 'outil' && !marche && cycle !== 'froid') tl = Math.floor(p * 4) % 2 ? .6 : 0
  const hp: V = [0, H - .06, 0], tronc = autour(hp, lean, lacet, roulis, [0, bob - (s.roue ? 0 : L * (marche ? .055 : .006)), 0])
  M[TRONC].copy(tronc)
  M[TETE].copy(tronc).multiply(autour(s.cou, tx - lean * .6, tl - lacet * .6, -roulis * .6))
  for (const [i, k, signe] of [[0, BG, 1], [1, BD, -1]] as const) {
    const ep: V = [signe * s.ex, s.ey, s.ez], co: V = [signe * s.ex, s.ey - s.bras, s.ez]
    M[k].copy(tronc).multiply(autour(ep, br[i][0], 0, br[i][2]))
    M[k + 1].copy(M[k]).multiply(autour(co, br[i][1]))
  }
  if (s.roue) { const a = marche ? T * p : 0; M[ROUE].copy(autour([0, s.roue, 0], a)); return M }
  // jambes : la cheville suit sa trajectoire, le genou se deduit
  const hy = H + bob - L * (marche ? .055 : .006)
  const porte = appui(s)
  for (const [x, z0, decal, c] of pattes(s)) {
    let z = 0, y = s.cheville
    // tant qu'il porte, le pied recule exactement a la vitesse du corps : il ne glisse pas
    if (marche) { const q = (p + decal) % 1; if (q < porte) z = s.pas * (.5 - q / porte); else { const t = (q - porte) / (1 - porte); z = s.pas * (adouci(t) - .5); y += s.leve * Math.sin(Math.PI * t) } }
    else if (cycle === 'travail' && travail === 'pelle') z = Math.sign(x) * .09
    const dy = y - hy, d = Math.min(L - .001, Math.max(Math.abs(s.l1 - s.l2) + .001, Math.hypot(z, dy)))
    const vers = Math.atan2(z, -dy), a1 = vers + s.genou * Math.acos((s.l1 * s.l1 + d * d - s.l2 * s.l2) / (2 * s.l1 * d))
    const kz = s.l1 * Math.sin(a1), ky = hy - s.l1 * Math.cos(a1), az = d * Math.sin(vers), ay = hy - d * Math.cos(vers), a2 = Math.atan2(az - kz, ky - ay)
    const hr: V = [x, H, z0], gr: V = [x, H - s.l1, z0], cr: V = [x, s.cheville, z0]
    M[c].copy(autour(hr, -a1, 0, 0, [0, hy - H, 0]))
    M[c + 1].copy(autour(gr, -a2, 0, 0, [0, ky - gr[1], kz]))
    M[c + 2].copy(P(0, ay - cr[1], az))
  }
  return M
}

const CYCLES: [string, number, number][] = [['repos', 24, 5.5], ['marche', 20, 0], ['travail', 24, 2.6], ['parle', 20, 3.2], ['froid', 32, 1.3]]

/** assemble une piece au format du jeu : les matrices de chaque cycle sont calculees une fois */
function piece(nom: string, genre: string, a: Atelier, cycles: [string, number, number, number][], matrices: (cycle: string, p: number) => THREE.Matrix4[], reperes: Record<number, [string, V]> = {}): Piece {
  a.clore()
  const P0 = a.F.finir(nom, genre), pos = P0.attributs.aPos.array as Uint16Array
  for (let i = 0; i < a.os.length; i++) pos[i * 4 + 3] = a.os[i]
  const images = cycles.reduce((n, c) => n + c[1], 0), w = NB * 3, F = new Float32Array(w * (images + 1) * 4), clips: Cycle[] = []
  let debut = 0
  for (const [cycle, n, duree, avance] of cycles) {
    for (let i = 0; i < n; i++) {
      const M = matrices(cycle, i / n)
      for (let k = 0; k < NB; k++) { const e = M[k].elements, o = (w * (1 + debut + i) + k * 3) * 4; F.set([e[0], e[4], e[8], e[12], e[1], e[5], e[9], e[13], e[2], e[6], e[10], e[14]], o) }
    }
    clips.push({ nom: cycle, debut, images: n, ips: n / duree, boucle: true, duree, avance })
    debut += n
  }
  const tex = new THREE.DataTexture(F, w, images + 1, THREE.RGBAFormat, THREE.FloatType); tex.needsUpdate = true
  return { ...P0, fiche: { doublure: true }, os: Array.from({ length: NB }, (_, i) => ({ nom: reperes[i]?.[0] ?? 'o' + i, parent: 0, pos: reperes[i]?.[1] ?? [0, 0, 0], axe: [1, 0, 0] })), clips, lampes: a.lampes, emetteurs: a.emetteurs, mouvement: tex, matrices: F }
}


// ---------------------------------------------------------------- la menuaille et la balayeuse
interface Bestiole { monter(a: Atelier): void; cycles: [string, number, number, number][]; anime(M: THREE.Matrix4[], cycle: string, p: number): void }
const T2 = Math.PI * 2
/** deux ailes plates qui battent autour de l'axe du corps */
const battre = (M: THREE.Matrix4[], y: number, x: number, a: number) => { M[BG].copy(autour([x, y, 0], 0, 0, a)); M[BD].copy(autour([-x, y, 0], 0, 0, -a)) }
const patter = (M: THREE.Matrix4[], p: number, a: number) => { M[CG].copy(autour([0, 0, 0], 0, a * Math.sin(T2 * p))); M[CD].copy(autour([0, 0, 0], 0, -a * Math.sin(T2 * p))) }

const BESTIOLES: Record<string, Bestiole> = {
  // fer-blanc : ailes a lames, bobine au dos, bague de message
  pigeon_telegraphe: {
    cycles: [['repos', 24, 3.4, 0], ['marche', 8, .34, 0]],
    monter(a) {
      a.dans(TRONC).boule([0, .12, 0], .075, 11, 8, .85).tube([0, .12, -.05], [0, .1, -.2], .045, 11, .008, 6).bloc([0, .1, -.19], .09, .008, .09, ACIER).tube([0, .17, -.03], [0, .215, -.03], .035, CUIVRE, .035, 8).anneau([0, .192, -.03], 1, .04, .007, BRONZE, 8)
      for (const x of [-.03, .03]) a.tube([x, .07, 0], [x, .005, .01], .006, FER, .006, 4).bloc([x, .004, .025], .02, .008, .05, FER)
      a.anneau([.03, .03, .007], 1, .011, .004, LAITON, 6)
      a.dans(TETE).tube([0, .15, .05], [0, .2, .09], .024, 11, .02, 6).boule([0, .215, .095], .036, 11, 8).tube([0, .212, .12], [0, .2, .165], .012, LAITON, .002, 5)
      for (const x of [-.026, .026]) a.boule([x, .225, .112], .008, AMBRE, 5)
      for (const [os, c] of [[BG, 1], [BD, -1]] as const) { a.dans(os); for (let k = 0; k < 4; k++) a.bloc([c * (.11 + k * .012), .145 - k * .004, .035 - k * .03], .12 - k * .012, .007, .026, k % 2 ? ACIER : 11); a.tube([c * .06, .15, .04], [c * .18, .14, .03], .008, FER, .005, 4) }
    },
    anime(M, c, p) {
      if (c === 'marche') { battre(M, .145, .06, .95 * Math.sin(T2 * p)); return }
      battre(M, .145, .06, -.12)
      // il picore, puis releve la tete et la tourne
      const bec = p < .35 ? Math.abs(Math.sin(p / .35 * Math.PI * 3)) : 0
      M[TETE].copy(autour([0, .15, .05], .9 * bec, p > .5 ? .6 * Math.sin((p - .5) * 2 * T2) : 0))
    },
  },
  // elytres de laiton, marteau au front, six pattes
  scarabee_riveur: {
    cycles: [['repos', 8, 2, 0], ['marche', 8, .3, .05], ['travail', 8, .42, 0]],
    monter(a) {
      a.dans(TRONC).boule([0, .022, -.008], .03, LAITON, 8, .6).bloc([0, .041, -.008], .002, .004, .05, NOIR).boule([0, .018, .024], .015, FER, 6)
      a.dans(TETE).tube([0, .022, .03], [0, .024, .048], .004, ACIER, .004, 4).bloc([0, .024, .052], .018, .012, .009, ACIER)
      for (const [os, c] of [[CG, 1], [CD, -1]] as const) { a.dans(os); for (const z of [-.022, 0, .02]) a.tube([c * .016, .018, z], [c * .036, .02, z + .004], .0028, FER, .0028, 4).tube([c * .036, .02, z + .004], [c * .042, .001, z + .008], .0025, ACIER, .0015, 4) }
    },
    anime(M, c, p) {
      if (c === 'marche') patter(M, p, .3)
      else if (c === 'travail') M[TETE].copy(autour([0, .022, .03], -.6 * Math.abs(Math.sin(Math.PI * p))))
    },
  },
  // ailes de feuille ajourees, attirees par les lampes
  phalene: {
    cycles: [['repos', 4, 1, 0], ['marche', 6, .12, 0]],
    monter(a) {
      a.dans(TRONC).tube([0, .012, -.016], [0, .012, .012], .005, FER, .006, 5).boule([0, .012, .016], .006, BRONZE, 5)
      for (const [os, c] of [[BG, 1], [BD, -1]] as const) { a.dans(os).tube([c * .004, .013, .004], [c * .034, .013, .02], .0012, BRONZE, .0012, 3).tube([c * .034, .013, .02], [c * .03, .013, -.016], .0012, BRONZE, .0012, 3).bloc([c * .019, .013, .006], .028, .001, .012, TOLE).bloc([c * .017, .013, -.01], .02, .001, .012, ROUILLE) }
    },
    anime(M, c, p) { battre(M, .013, .004, c === 'marche' ? 1.1 * Math.sin(T2 * p) : 1.2) },
  },
  // lanterne pendue (BES-VOL-ALLUM) : vessie d'hydrogene, poulie pincee sur le cable, un seul bras qui descend, deux helices repliees
  allumeur: {
    cycles: [['repos', 12, 2.4, 0], ['marche', 12, .75, 0], ['travail', 24, 3, 0]],
    monter(a) {
      // l'origine est la gorge de la poulie, sur le cable
      const R_ = (z: number) => .8 * Math.sqrt(Math.max(0, 1 - (z / 1.1) ** 2)), N = 10
      a.dans(TRONC)
      for (let k = 0; k < N; k++) { const z0 = -1.1 + 2.2 * k / N, z1 = z0 + 2.2 / N; a.tube([0, .96, z0], [0, .96, z1], Math.max(.02, R_(z0)), ZINC, Math.max(.02, R_(z1)), 14, .7) }
      for (const z of [-.66, -.22, .22, .66]) a.anneau([0, .96, z], 2, R_(z) + .004, .008, FER, 16)
      a.tube([0, 1.76, 0], [0, 1.82, 0], .035, LAITON).bloc([.5, .42, .3], .16, .02, .2, TOLE, .8).bloc([-.42, .38, -.36], .2, .02, .14, ROUILLE, .8)
      a.tube([0, .17, 0], [0, .03, 0], .025, FER).bloc([0, -.09, 0], .12, .14, .2, BRONZE).anneau([0, -.09, .11], 2, .045, .008, LAITON, 8).tube([0, -.16, 0], [0, -.55, 0], .014, ACIER, .014, 5)
      for (const x of [-.14, .14]) a.tube([0, .2, -.92], [x, .5, -1.08], .008, ACIER, .008, 4).bloc([x, .5, -1.09], .03, .2, .008, LAITON)
      a.dans(ROUE).tube([-.02, -.03, 0], [.02, -.03, 0], .055, BRONZE, .055, 12).bloc([0, -.03, 0], .048, .09, .012, FER).bloc([0, -.03, 0], .048, .012, .09, FER)
      a.dans(BG).boule([0, -.55, 0], .032, LAITON, 8).tube([0, -.55, 0], [0, -.93, .34], .013, ACIER, .012, 5).boule([0, -.93, .34], .025, BRONZE, 6).tube([0, -.93, .34], [0, -1.32, .14], .012, ACIER, .01, 5)
      a.tube([0, -1.34, .12], [0, -1.39, .12], .03, LAITON, .05, 8).boule([0, -1.36, .12], .022, BRAISE, 6)
    },
    anime(M, c, p) {
      // elle se balance a peine ; la poulie tourne en route ; au robinet, le bras se deploie et donne son quart de tour
      M[TRONC].copy(autour([0, 0, 0], 0, 0, .012 * Math.sin(T2 * p)))
      M[ROUE].copy(autour([0, -.03, 0], c === 'marche' ? T2 * p : 0))
      const geste = c === 'travail' ? Math.sin(Math.PI * p) ** .5 : 0
      M[BG].copy(M[TRONC]).multiply(autour([0, -.55, 0], c === 'travail' ? -.34 * geste : .16, c === 'travail' ? .9 * Math.sin(T2 * p) * geste : 0))
    },
  },
  // chaudiere couchee, tremie a cendre, deux brosses d'acier, mine renfrognee entre les phares
  balayeuse: {
    cycles: [['repos', 16, 3, 0], ['marche', 12, .9, 1.45], ['travail', 12, .6, 0]],
    monter(a) {
      a.dans(TRONC).bloc([0, .42, -.05], .86, .12, 1.7, FER, .5).tube([0, .78, -.1], [0, .78, .62], .34, VERT, .34, 14).boule([0, .78, .62], .34, VERT, 14).foyer([0, .62, -.13], .28, .18)
      for (const z of [.02, .28, .54]) a.anneau([0, .78, z], 2, .346, .016, LAITON, 16)
      a.bloc([0, .9, -.62], .92, .76, .66, ROUILLE, .7).bloc([0, 1.3, -.62], .98, .05, .72, FER).bloc([0, 1.0, -.952], .56, .4, .02, TOLE, .8).anneau([0, 1.0, -.97], 2, .07, .014, LAITON, 8)
      a.cheminee([-.18, 1.05, .14], .62, .075, FER, 'fumee', .45, 0).cheminee([.19, 1.08, .34], .24, .04, CUIVRE, 'vapeur', .3, .7)
      for (const x of [-.2, .2]) a.tube([x, .82, .9], [x, .82, 1.0], .085, LAITON, .1, 10).tube([x, .82, .995], [x, .82, 1.012], .072, AMBRE, .06, 10).boule([x, .815, 1.008], .024, LAMPE, 7).bloc([x, .93, .985], .2, .035, .05, FER)
      a.bloc([0, .64, .94], .3, .08, .05, FER).tube([-.12, .655, .97], [.12, .655, .97], .01, LAITON, .01, 4)
      for (const x of [-.47, .47]) for (const z of [-.62, .34]) a.anneau([x, .23, z], 0, .19, .042, FONTE, 12).tube([x - .06, .23, z], [x + .06, .23, z], .06, LAITON, .06, 8).bloc([x, .23, z], .02, .34, .03, ACIER).bloc([x, .23, z], .02, .03, .34, ACIER)
      a.tube([-.3, .45, .7], [-.42, .2, 1.05], .035, FER).tube([.3, .45, .7], [.42, .2, 1.05], .035, FER)
      for (const [os, x] of [[BG, .42], [BD, -.42]] as const) { a.dans(os).tube([x, .09, 1.05], [x, .2, 1.05], .2, FER, .09, 12).anneau([x, .2, 1.05], 1, .1, .014, LAITON, 8); for (let k = 0; k < 18; k++) { const t = k / 18 * T2; a.tube([x + Math.cos(t) * .16, .1, 1.05 + Math.sin(t) * .16], [x + Math.cos(t + .25) * .36, .01, 1.05 + Math.sin(t + .25) * .36], .007, ACIER, .004, 3) } }
    },
    anime(M, c, p) {
      const tourne = c === 'repos' ? 0 : T2 * p
      M[BG].copy(autour([.42, 0, 1.05], 0, -tourne)); M[BD].copy(autour([-.42, 0, 1.05], 0, tourne))
      M[TRONC].makeTranslation(0, .006 * Math.sin(T2 * p * (c === 'repos' ? 1 : 3)), 0)
    },
  },
}

/** la silhouette de doublure d'une creature ou d'une bestiole, ou null si l'on n'en a pas */
export const EN_PLUS = ['ouvre_serie_iii', 'soutier', 'grosse_tete']
/** le cable sans fin des lanternes pendues : acier, tendu d'un treuil de district a l'autre */
export function cable(longueur: number): Piece {
  const a = new Atelier(), l = longueur / 2
  a.tube([-l, -.09, 0], [l, -.09, 0], .012, FER, .012, 5, .7)
  for (const x of [-l, l]) a.tube([x, -.09, -.06], [x, -.09, .06], .16, FONTE, .16, 12).tube([x, -.09, -.09], [x, -.09, .09], .04, BRONZE).tube([x, .9, 0], [x, -.09, 0], .035, FER)
  return piece('cable_allumeur', 'decor', a, [['repos', 1, 1, 0]], () => Array.from({ length: NB }, () => new THREE.Matrix4()))
}

export function doublure(nom: string): Piece | null {
  const a = new Atelier(), b = BESTIOLES[nom]
  if (b) {
    b.monter(a)
    return piece(nom, nom === 'balayeuse' ? 'vehicule' : 'menuaille', a, b.cycles, (c, p) => { const M = Array.from({ length: NB }, () => new THREE.Matrix4()); b.anime(M, c, p); return M })
  }
  const m = CREATURES[nom]
  if (!m) return null
  const s = { ...BASE, ...m.s }
  m.monter(a, s)
  // les noms et les places que les sequences cherchent pour mettre un objet en main
  const main = s.ey - s.bras - s.avant, reperes: Record<number, [string, V]> = { [TRONC]: ['tronc', [0, hanche(s), 0]], [TETE]: ['cou', s.cou], [AG]: ['main_1', [s.ex, main, s.ez]], [AD]: ['main_-1', [-s.ex, main, s.ez]] }
  // le corps avance d'un pas tant qu'un pied porte ; une roue fait un tour
  return piece(nom, 'creature', a, CYCLES.map(([c, n, d]) => [c, n, d || s.duree, c !== 'marche' ? 0 : s.roue ? Math.PI * 2 * s.roue : s.pas / appui(s)]), (c, p) => poser(s, c, p, m.travail), reperes)
}
