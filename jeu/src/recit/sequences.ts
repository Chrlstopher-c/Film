// Calculs purs des séquences : format des données, focales, courbes, trajectoires, tremblé, lettres frappées, contrôle des murs.
import * as THREE from 'three'

export type V3 = [number, number, number]
/** un lieu : coordonnées du plan, ou relatif à une pièce posée, à une ancre, à un acteur, à un véhicule */
export type Point = V3 | {
  /** pièce posée ; l : décalage dans son repère (+z = sa façade) */ p?: string; rang?: number; pres?: [number, number]
  /** genre d'ancre, et propriétés exigées */ a?: string; filtre?: Record<string, unknown>
  act?: string; veh?: string; l?: V3; sinon?: Point
}
/** boîte d'un accessoire : centre bas x, y, z, largeur, hauteur, profondeur, matière */
export type Boite = [number, number, number, number, number, number, number]
/** rotation d'un os autour d'un axe du corps, en degrés */
export type Pli = [string, number, ('x' | 'y' | 'z')?]
export interface ActeurDef {
  piece?: string; /** pièce de remplacement tant que la vraie n'existe pas */ repli?: string; echelle?: number; echelle_repli?: number
  boites?: Boite[]; /** texte frappé en relief */ texte?: string; corps?: number; mat?: number; relief?: number
  pos: Point; cap?: number; vers?: Point; cycle?: string; fige?: number; /** instant du cycle à l'entrée en scène, en secondes, pour caler un geste sur un son */ depart?: number; cadence?: number; cache?: boolean; pose?: Pli[]
  /** suit un os : [acteur, os] */ tenu?: [string, string]
  /** prend un habitant de cette pièce s'il en passe un */ emprunte?: boolean
  /** n'existe que si la pièce manque encore */ si_absent?: string; /** n'existe que si le service manque */ sans_service?: string
}
export interface LampeDef { pos: Point; couleur?: V3; candela: number; portee?: number; si_absent?: string }
export type Evt = [number, string, ...any[]]
export interface PlanFilm {
  nom: string; duree: number; focale: number | [number, number]; cam: Point[]; vise: Point[]
  mouvement?: 'fixe' | 'travelling' | 'grue' | 'panoramique' | 'dolly' | 'portee'; courbe?: 'doux' | 'glisse' | 'lineaire' | 'depart' | 'arrivee'; portee?: number
  heure?: number; courant?: number; purge?: number | [number, number]; brume?: number; nappe?: number; cle?: number; halo?: number; teinte?: V3
  /** distance au-delà de laquelle le décor n'est plus dessiné, pour les plans d'horizon */ loin?: number
  /** la foule et les rouleurs ne traversent pas le champ : sont retirés ceux qui passent à moins de r de la caméra (1,6 m par défaut), à moins de « couloir » de l'axe qui va au sujet, ou dont le nom est dans « sans » ; « seul » : [acteur, rayon] écarte aussi ce qui le serre et le rendrait illisible */
  degage?: { r?: number; couloir?: number; sans?: string[]; seul?: [string, number] }
  /** fondus depuis et vers le noir, en secondes */ fondu?: [number, number]; lampes?: LampeDef[]; evts?: Evt[]
}
export interface SequenceDef {
  titre: string; heure?: number; courant?: number; brume?: number; cle?: number; teinte?: V3
  acteurs?: Record<string, ActeurDef>; lampes?: LampeDef[]; plans: PlanFilm[]
}
export interface Donnees { version: number; sequences: Record<string, SequenceDef> }

/** champ vertical en degrés pour une focale sur capteur 36 x 24, recadré en hauteur quand l'image est plus large */
export const fovDe = (focale: number, aspect: number) => 2 * Math.atan(Math.min(24, 36 / aspect) / (2 * focale)) * 180 / Math.PI

const doux = (k: number) => k * k * (3 - 2 * k)
export function courbe(k: number, genre: PlanFilm['courbe'] = 'glisse'): number {
  k = Math.min(1, Math.max(0, k))
  switch (genre) {
    case 'lineaire': return k
    case 'doux': return doux(k)
    case 'depart': return k * k
    case 'arrivee': return 1 - (1 - k) * (1 - k)
    default: return k * .5 + doux(k) * .5
  }
}

/** courbe de Catmull-Rom parcourue à vitesse à peu près constante */
export function trajet(P: THREE.Vector3[], k: number, out: THREE.Vector3): THREE.Vector3 {
  const n = P.length
  if (n === 1) return out.copy(P[0])
  let total = 0
  for (let i = 0; i < n - 1; i++) total += P[i].distanceTo(P[i + 1])
  if (total < 1e-6) return out.copy(P[0])
  let d = Math.min(1, Math.max(0, k)) * total, i = 0, l = P[0].distanceTo(P[1])
  while (i < n - 2 && d > l) { d -= l; i++; l = P[i].distanceTo(P[i + 1]) }
  const t = l > 1e-6 ? Math.min(1, d / l) : 0
  if (n === 2) return out.lerpVectors(P[0], P[1], t)
  const a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], e = P[Math.min(n - 1, i + 2)], t2 = t * t, t3 = t2 * t
  const f = (p0: number, p1: number, p2: number, p3: number) => .5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (3 * p1 - p0 - 3 * p2 + p3) * t3)
  return out.set(f(a.x, b.x, c.x, e.x), f(a.y, b.y, c.y, e.y), f(a.z, b.z, c.z, e.z))
}

/** tremblé d'une caméra à l'épaule : somme de sinus, identique à chaque lecture */
export function tremble(t: number, ampl: number, out: THREE.Vector3): THREE.Vector3 {
  return out.set(
    Math.sin(t * 4.1) * .5 + Math.sin(t * 9.7 + 1.3) * .3 + Math.sin(t * 1.7 + 4) * .7,
    Math.sin(t * 5.3 + 2) * .4 + Math.sin(t * 11.9) * .2 + Math.sin(t * 2.3 + 1) * .6,
    Math.sin(t * 3.3 + 5) * .3 + Math.sin(t * 7.1 + 2) * .2).multiplyScalar(ampl)
}

export const dureeDe = (s: SequenceDef) => s.plans.reduce((a, p) => a + p.duree, 0)

// lettres 5 x 7, une ligne par rangée
const POLICE: Record<string, string> = {
  '0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110', '2': '01110 10001 00001 00110 01000 10000 11111', '3': '11110 00001 00001 01110 00001 00001 11110',
  '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110', '6': '01110 10000 11110 10001 10001 10001 01110', '7': '11111 00001 00010 00100 01000 01000 01000',
  '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00001 01110', C: '01110 10001 10000 10000 10000 10001 01110', F: '11111 10000 10000 11110 10000 10000 10000',
  G: '01110 10001 10000 10111 10001 10001 01110', H: '10001 10001 10001 11111 10001 10001 10001', I: '111 010 010 010 010 010 111', K: '10001 10010 10100 11000 10100 10010 10001',
  T: '11111 00100 00100 00100 00100 00100 00100', V: '10001 10001 10001 10001 10001 01010 00100',
}
/** texte en relief sur un plan vertical, centré, lisible depuis +z */
export function lettres(texte: string, hauteur: number, mat: number, relief = .004): Boite[] {
  const u = hauteur / 7, L: Boite[] = []
  const G = [...texte].map(c => POLICE[c]?.split(' '))
  const large = G.reduce((a, g) => a + (g ? g[0].length + 1 : 3), -1)
  let x = -large * u / 2
  for (const g of G) {
    if (!g) { x += 3 * u; continue }
    g.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (r[i] === '1') { let n = 1; while (r[i + n] === '1') n++; L.push([x + (i + n / 2) * u, (6 - j) * u, relief / 2, n * u * 1.02, u * 1.02, relief, mat]); i += n - 1 } })
    x += (g[0].length + 1) * u
  }
  return L
}

export interface Murs { rayon(o: THREE.Vector3, d: THREE.Vector3, max: number): { distance: number; normale: THREE.Vector3 } | null }
const AXES = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]].map(a => new THREE.Vector3(...a))
/** contrôle une trajectoire échantillonnée : traversée entre deux points, caméra collée à une paroi ou enfermée dans un volume */
export function controler(P: THREE.Vector3[], murs: Murs, marge = .12): string[] {
  const d = new THREE.Vector3(), mal: string[] = [], vu = new Set<string>()
  const note = (genre: string, p: THREE.Vector3) => { if (!vu.has(genre)) { vu.add(genre); mal.push(`${genre} vers [${p.x.toFixed(1)}, ${p.y.toFixed(1)}, ${p.z.toFixed(1)}]`) } }
  for (let i = 0; i < P.length; i++) {
    if (i) { d.subVectors(P[i], P[i - 1]); const l = d.length(); if (l > 1e-5 && murs.rayon(P[i - 1], d.divideScalar(l), l)) note('traverse un mur', P[i]) }
    let dos = 0
    for (const a of AXES) { const h = murs.rayon(P[i], a, 40); if (!h) continue; if (h.distance < marge) note('à ras d\'une paroi', P[i]); if (h.normale.dot(a) > 0) dos++ }
    if (dos >= 5) note('dans un volume plein', P[i])
  }
  return mal
}
