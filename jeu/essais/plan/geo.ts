// Le quartier en triangles, sous Node : chaque placement du plan avec sa vraie pièce (ou le volume de secours), et les
// questions qu'on lui pose : qu'est-ce qui porte, qu'est-ce qui traverse, qu'est-ce qui barre un passage ou une voie.
import { existsSync, readFileSync } from 'node:fs'
import { inflateRawSync } from 'node:zlib'
import * as THREE from 'three'
import { MeshBVH } from 'three-mesh-bvh'
import { decoder, trianglesNiveau, type Piece } from '../../src/rendu/piece.ts'
import { secours } from '../../src/monde/secours.ts'
import { repere, LOINTAINS, MOBILES, type Placement } from '../../src/monde/plan.ts'
import { Collisions } from '../../src/monde/collisions.ts'
import { quartier, GABARITS, ROULEURS } from '../../src/monde/trafic.ts'

export const JEU = new URL('../../', import.meta.url)
export const plan = JSON.parse(readFileSync(new URL('donnees/quartier.json', JEU), 'utf8'))
export const livree = (n: string) => existsSync(new URL(`public/pieces/${n}.bin`, JEU))
const pieces = new Map<string, Piece>()
export function piece(nom: string): Piece {
  let p = pieces.get(nom)
  if (!p) {
    if (livree(nom)) { const b = inflateRawSync(readFileSync(new URL(`public/pieces/${nom}.bin`, JEU))); p = decoder(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength) as ArrayBuffer) }
    else p = secours(nom, plan.gabarits[nom] ?? { genre: 'objet', dims: [.5, .5, .5] })
    pieces.set(nom, p)
  }
  return p
}
const arbres = new Map<string, MeshBVH>()
/** l'arbre des triangles de la pièce au repos : niveau 1 opaque, ce que l'on voit à quelques mètres */
export function arbre(nom: string): MeshBVH {
  let a = arbres.get(nom)
  if (!a) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(trianglesNiveau(piece(nom), 1), 3)); a = new MeshBVH(g); (g as any).boundsTree = a; arbres.set(nom, a) }
  return a
}
export interface Pose { i: number; p: Placement; nom: string; piece: Piece; m: THREE.Matrix4; inv: THREE.Matrix4; e: number; boite: THREE.Box3 }
export function poser(p: Placement, i: number): Pose {
  const P = piece(p.p), r = repere(p), m = new THREE.Matrix4().set(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], r[11], 0, 0, 0, 1)
  const boite = new THREE.Box3(new THREE.Vector3().fromArray(P.min), new THREE.Vector3().fromArray(P.max)).applyMatrix4(m)
  return { i, p, nom: p.p, piece: P, m, inv: m.clone().invert(), e: p.e ?? 1, boite }
}
export const poses: Pose[] = (plan.placements as Placement[]).map(poser).filter(o => !LOINTAINS.has(o.nom))
export const nommer = (o: Pose) => `${o.nom}(${+o.p.x.toFixed(2)};${+o.p.y.toFixed(2)};${+o.p.z.toFixed(2)})`

export const estSol = (n: string) => /^(sol_|plancher_|passerelle_|bascule_publique|quai_mur|pont_canal|belvedere|montee)/.test(n)
/** ce qui est tendu en l'air : porté par ses bouts, hors des contrôles d'appui */
export const estTendu = (n: string) => /^(lanterne_cable|linge_mailles|cables_rue|lierre_|artere_|rail_aerien)/.test(n)

const rayon = new THREE.Ray(), bas = new THREE.Vector3()
/** distance du premier triangle d'une pose sous (ou le long d') un rayon du monde, ou Infinity */
export function viser(o: Pose, de: THREE.Vector3, dir: THREE.Vector3, max: number): number {
  rayon.origin.copy(de).applyMatrix4(o.inv); rayon.direction.copy(dir).transformDirection(o.inv)
  const h = arbre(o.nom).raycastFirst(rayon, THREE.DoubleSide, 0, max / o.e)
  return h ? h.distance * o.e : Infinity
}
/** la surface de sol la plus haute sous le point (y + 0,6), ou null */
export function solSous(x: number, y: number, z: number, sauf?: Pose): { y: number; o: Pose } | null {
  let m: { y: number; o: Pose } | null = null; const de = new THREE.Vector3(x, y + .6, z)
  for (const o of poses) {
    if (o === sauf || !estSol(o.nom) || x < o.boite.min.x || x > o.boite.max.x || z < o.boite.min.z || z > o.boite.max.z || o.boite.min.y > de.y) continue
    const d = viser(o, de, bas.set(0, -1, 0), 40); if (d < Infinity && (!m || de.y - d > m.y)) m = { y: de.y - d, o }
  }
  return m
}
/** quelques centaines de sommets de la pose, dans le monde */
export function sommets(o: Pose, max = 400): THREE.Vector3[] {
  const t = trianglesNiveau(o.piece, 1), n = t.length / 3, pas = Math.max(1, Math.floor(n / max)), S: THREE.Vector3[] = []
  for (let i = 0; i < n; i += pas) S.push(new THREE.Vector3(t[i * 3], t[i * 3 + 1], t[i * 3 + 2]).applyMatrix4(o.m))
  return S
}
/** la pose touche-t-elle une autre à moins de « d » ? rend l'autre */
export function touche(o: Pose, d: number, filtre: (b: Pose) => boolean = () => true): Pose | null {
  const S = sommets(o), B = o.boite.clone().expandByScalar(d), v = new THREE.Vector3(), c = { point: new THREE.Vector3(), distance: 0, faceIndex: 0 }
  for (const b of poses) {
    if (b === o || !filtre(b) || !b.boite.intersectsBox(B)) continue
    const A = arbre(b.nom), bb = b.boite.clone().expandByScalar(d)
    for (const s of S) if (bb.containsPoint(s) && A.closestPointToPoint(v.copy(s).applyMatrix4(b.inv), c, 0, d / b.e)) return b
    // et dans l'autre sens : un grand aplat de b peut toucher o entre deux sommets
    const mien = arbre(o.nom)
    for (const s of sommets(b, 600)) if (B.containsPoint(s) && mien.closestPointToPoint(v.copy(s).applyMatrix4(o.inv), c, 0, d / o.e)) return b
  }
  return null
}
/** les poses dont un triangle entre dans la boîte orientée (centre, demi-cotes, lacet en radians) */
export function dansBoite(centre: THREE.Vector3, demi: THREE.Vector3, lacet: number, filtre: (b: Pose) => boolean): Pose[] {
  const m = new THREE.Matrix4().makeRotationY(lacet).setPosition(centre), B = new THREE.Box3(demi.clone().negate(), demi.clone())
  const monde = B.clone().applyMatrix4(m), rend: Pose[] = [], rel = new THREE.Matrix4()
  for (const b of poses) {
    if (!b.boite.intersectsBox(monde) || !filtre(b)) continue
    rel.multiplyMatrices(b.inv, m)
    const k = 1 / b.e, boite = b.e === 1 ? B : new THREE.Box3(B.min.clone(), B.max.clone())
    // le repère d'un placement est une similitude : la boîte reste une boîte dans le repère de la pièce
    const R = b.e === 1 ? rel : rel.clone().multiply(new THREE.Matrix4().makeScale(k * b.e, k * b.e, k * b.e))
    if (arbre(b.nom).intersectsBox(boite, R)) rend.push(b)
  }
  return rend
}
export interface Choc { a: Pose; b: Pose; dim: [number, number, number] }
/** deux poses dont les surfaces se coupent, avec les cotes de la zone commune des boîtes */
export function chocs(A: Pose[], B: Pose[], seuil: number): Choc[] {
  const R: Choc[] = [], vu = new Set<string>(), rel = new THREE.Matrix4(), I = new THREE.Box3(), t = new THREE.Vector3()
  for (const a of A) for (const b of B) {
    if (a === b || vu.has(`${Math.min(a.i, b.i)},${Math.max(a.i, b.i)}`) || !a.boite.intersectsBox(b.boite)) continue
    I.copy(a.boite).intersect(b.boite).getSize(t); if (Math.min(t.x, t.y, t.z) < seuil) continue
    rel.multiplyMatrices(a.inv, b.m)
    if (!arbre(a.nom).intersectsGeometry(arbre(b.nom).geometry, rel)) continue
    vu.add(`${Math.min(a.i, b.i)},${Math.max(a.i, b.i)}`); R.push({ a, b, dim: [+t.x.toFixed(2), +t.y.toFixed(2), +t.z.toFixed(2)] })
  }
  return R
}

/** la soupe de collision du joueur, comme monde/chargeur.ts la fait (pièces fixes du plan) */
export function collisions(): Collisions {
  const morceaux: number[] = []
  for (const o of poses) {
    if (MOBILES.has(o.piece.genre)) continue
    let t = o.piece.collision
    if (!t) { const d = o.piece; if (d.genre === 'batiment' || d.genre === 'structure') t = trianglesNiveau(d, 3); else { const [a, b] = [d.min, d.max]; if (b[1] - a[1] < .25 || b[1] < .2 || a[1] > 2.2) continue; t = pave(a, b) } }
    const v = new THREE.Vector3(); for (let i = 0; i < t.length; i += 3) { v.set(t[i], t[i + 1], t[i + 2]).applyMatrix4(o.m); morceaux.push(v.x, v.y, v.z) }
  }
  return new Collisions(new Float32Array(morceaux))
}
const pave = (a: number[], b: number[]) => { const o: number[] = [], P = (i: number) => [i & 1 ? b[0] : a[0], i & 2 ? b[1] : a[1], i & 4 ? b[2] : a[2]]; for (const f of [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]) o.push(...P(f[0]), ...P(f[1]), ...P(f[2]), ...P(f[0]), ...P(f[2]), ...P(f[3])); return new Float32Array(o) }
/** les tronçons du graphe où un corps de joueur (0,27 m de rayon) ne passe pas droit */
export function passagesBarres(col: Collisions): { de: number; a: number; en: [number, number, number]; type: string }[] {
  const N = plan.vie.noeuds, q = new THREE.Vector3(), R: { de: number; a: number; en: [number, number, number]; type: string }[] = []
  for (const e of plan.vie.aretes) {
    if (e.type === 'escalier') continue
    const A = N[e.de], B = N[e.a], L = Math.hypot(B.x - A.x, B.z - A.z), n = Math.ceil(L / .2)
    let y = A.y
    for (let i = 0; i <= n; i++) {
      const x = A.x + (B.x - A.x) * i / n, z = A.z + (B.z - A.z) * i / n, s = col.sol(x, y + .7, z, 1.6)
      if (s !== null) { q.set(x, s + .02, z); col.pousser(q, .27, 1.72) }
      if (s === null || Math.hypot(q.x - x, q.z - z) > .06 || Math.abs(q.y - s) > .45) { R.push({ de: e.de, a: e.a, en: [+x.toFixed(2), A.y, +z.toFixed(2)], type: e.type }); break }
      y = s
    }
  }
  return R
}

/** pièces accrochées : dos à z = 0, elles regardent +z */
export const MURALES = /^(plaque_rue|cadre_affiche|lanterne_murale|lanterne_du_seuil|nichoir_de_laiton|mousse_de_condensation|compteur_vapeur|enseigne_potence)$/
/** pour chaque point du dos (grille 3 × 3 sur l'emprise), la distance au premier support derrière : > 0 vide, < 0 enfoui sous la façade */
export function dos(o: Pose): number[] {
  const P = o.piece, R: number[] = [], n = new THREE.Vector3(0, 0, -1).transformDirection(o.m), de = new THREE.Vector3()
  const lx = Math.min(.12, (P.max[0] - P.min[0]) * .25), hy = P.max[1] - P.min[1]
  for (const x of [-lx, 0, lx]) for (const v of [.2, .5, .8]) {
    de.set(x, P.min[1] + v * hy, .8).applyMatrix4(o.m)
    let d = Infinity
    for (const b of poses) if (b !== o && !MURALES.test(b.nom) && b.boite.distanceToPoint(de) < 3) d = Math.min(d, viser(b, de, n, 3))
    R.push(+(d - .8 * o.e).toFixed(3))
  }
  return R
}
/** part des sommets de « o » pris derrière une face d'un bâtiment : un rayon vers l'extérieur du côté le plus proche (devant,
 *  dos ou pignon) la rencontre */
export function enfoui(o: Pose, b: Pose): number {
  const c = o.boite.getCenter(new THREE.Vector3()).applyMatrix4(b.inv), P = b.piece
  const faces: [number, number, number][] = [[Math.abs(c.z - P.max[2]), 0, 1], [Math.abs(c.z - P.min[2]), 0, -1], [Math.abs(c.x - P.max[0]), 1, 0], [Math.abs(c.x - P.min[0]), -1, 0]]
  const [, x, z] = faces.sort((u, v) => u[0] - v[0])[0], S = sommets(o, 250), n = new THREE.Vector3(x, 0, z).transformDirection(b.m)
  return S.length ? S.filter(s => viser(b, s, n, 3) < Infinity).length / S.length : 0
}

/** vue d'au moins un côté : part des sommets d'où un rayon s'échappe à plus de 1,5 m (bâtiments, structures et volumes pleins) */
export function visible(o: Pose): number {
  const S = sommets(o, 80), D = [[1, .15, 0], [-1, .15, 0], [0, .15, 1], [0, .15, -1], [.7, .7, .1], [-.7, .7, -.1]].map(d => new THREE.Vector3(...d as [number, number, number]).normalize())
  const autour = poses.filter(b => b !== o && b.boite.distanceToPoint(o.boite.getCenter(new THREE.Vector3())) < 9)
  return S.filter(s => D.some(d => autour.every(b => viser(b, s, d, 1.5) === Infinity))).length / S.length
}

/** les pièces de chaque ligne (monde/trafic.module.ts, PIECES) */
const LIGNES: Record<string, string[]> = { tramway: ['tramway'], convoi: ['convoi_locomotive', 'convoi_wagon'], fiacre: ['fiacre'], porteur: ['porteur'], fourgon: ['fourgon_de_refonte'], rame: ['rame_aerienne'], peniche: ['peniche'], ...Object.fromEntries(ROULEURS.map(n => [n, [n]])) }
/** balaie le gabarit de chaque véhicule (la boîte de sa pièce) le long de sa voie ; rend les poses fixes qu'il rencontre.
 *  Le tablier du pont est levé au passage de la péniche : le pont n'est pas compté, l'essai du pont le tient. */
export function voies(): { ligne: string; pose: string; en: string }[] {
  const g = { ...GABARITS }, demi = new Map<string, { x0: number; x1: number; y0: number; y1: number }>(), R: { ligne: string; pose: string; en: string }[] = []
  for (const [l, noms] of Object.entries(LIGNES)) {
    const P = noms.map(piece), b = { x0: Math.min(...P.map(p => p.min[0])), x1: Math.max(...P.map(p => p.max[0])), y0: Math.min(...P.map(p => p.min[1])), y1: Math.max(...P.map(p => p.max[1])) }
    if (!noms.every(livree)) { const G = (GABARITS as Record<string, [number, number, number]>)[l]; b.x0 = -G[2]; b.x1 = G[2]; b.y0 = 0; b.y1 = l === 'peniche' ? 4 : 2.4 }
    demi.set(l, b)
  }
  const reseau = quartier(g), vu = new Set<string>(), q = { x: 0, z: 0 }, r = { x: 0, z: 0 }
  for (const m of reseau.mobiles) {
    const B = demi.get(m.ligne); if (!B || !LIGNES[m.ligne].every(livree)) continue
    const C = m.chemin, de = C.tour ? 0 : -(m.bord || 70), a = C.tour || (m.bord || (m.ligne === 'convoi' ? 58 : m.ligne === 'peniche' ? 45 : 70))
    // à fleur de sol, on ignore les 12 premiers centimètres ; la rame pend sous son rail, à l'intérieur de sa largeur seulement
    const bas = m.ligne === 'peniche' ? .5 : m.ligne === 'rame' ? B.y0 : Math.max(.12, B.y0), haut = m.ligne === 'rame' ? -.45 : B.y1
    const dm = new THREE.Vector3((B.x1 - B.x0) / 2 - .05, (haut - bas) / 2, .2), cx = (B.x0 + B.x1) / 2
    for (let s = de; s <= a; s += .35) {
      C.point(s, q); C.point(s + .1, r); const lac = Math.atan2(r.x - q.x, r.z - q.z)
      const c = new THREE.Vector3(q.x + Math.cos(lac) * cx, C.y + (bas + haut) / 2, q.z - Math.sin(lac) * cx)
      for (const b of dansBoite(c, dm, lac, o => !/^(sol_|pont_canal|peniche)/.test(o.nom))) {
        const k = m.ligne + nommer(b); if (vu.has(k)) continue
        vu.add(k); R.push({ ligne: m.ligne, pose: nommer(b), en: `${q.x.toFixed(1)};${q.z.toFixed(1)}` })
      }
    }
  }
  return R
}
