// Charge le quartier : pièces, exemplaires, lampes, émetteurs, ancres, panneaux et collisions, dans le repère du monde.
import * as THREE from 'three'
import donnees from '../../donnees/quartier.json'
import type { Moteur, Source, Volumes } from '../rendu/moteur'
import type { Exemplaire, Magasin } from '../rendu/lots'
import { chargerPiece, gonfler, trianglesNiveau, type Ancre, type Emetteur, type Piece } from '../rendu/piece'
import { Collisions } from './collisions'
import { secours } from './secours'
import { FOYERS, LOINTAINS, MOBILES, point, repere, vecteur, type Placement, type Plan } from './plan'
export const plan = donnees as unknown as Plan
export interface Pose { id: number; p: Placement; piece: Piece; ex: Exemplaire; fixe: boolean; m: number[]; lampes: Source[] }
export interface Repere { genre: string; pos: THREE.Vector3; dir: THREE.Vector3; info: Ancre; pose: Pose }
export interface Jet { pos: THREE.Vector3; dir: THREE.Vector3; e: Emetteur; pose: Pose; echelle: number }
export interface Pancarte { id: string; largeur: number; pos: THREE.Vector3; dir: THREE.Vector3; droite: THREE.Vector3; pose: Pose }
export class Monde {
  pieces = new Map<string, Piece>(); poses: Pose[] = []; ancres: Repere[] = []; jets: Jet[] = []; pancartes: Pancarte[] = []; collisions: Collisions = undefined as any; absentes: string[] = []; mobiles: Pose[] = []; private v = new THREE.Vector3()
  constructor(public moteur: Moteur, public magasin: Magasin, public base = './') { }
  async piece(nom: string): Promise<Piece> { let p = this.pieces.get(nom); if (p) return p; try { p = await chargerPiece(`${this.base}pieces/${nom}.bin`) } catch { p = secours(nom, plan.gabarits[nom] ?? { genre: 'objet', dims: [.5, .5, .5] }); this.absentes.push(nom) } this.pieces.set(nom, p); return p }
  async charger(suivi: (x: number, quoi: string) => void) {
    const j = plan.joueur, dist = new Map<string, number>(); for (const p of plan.placements) dist.set(p.p, Math.min(dist.get(p.p) ?? 1e9, Math.hypot(p.x - j.x, p.z - j.z))); const file = [...dist.keys()].sort((a, b) => dist.get(a)! - dist.get(b)!), n = file.length; let fait = 0
    await Promise.all(Array.from({ length: 6 }, async () => { for (let k = file.shift(); k; k = file.shift()) { await this.piece(k); suivi(++fait / n * .8, k) } }))
    for (const p of plan.placements) this.poser(p); suivi(.84, 'collisions'); this.collisions = new Collisions(this.soupe()); suivi(.9, 'lumière')
    try { this.moteur.volumes(await lireVolumes(`${this.base}volumes/quartier.bin`)) } catch (e) { console.warn('volumes de lumière absents', String(e)) } suivi(1, '')
  }
  /** pose un exemplaire et range ses lampes, émetteurs, ancres et panneaux */
  poser(p: Placement): Pose {
    const piece = this.pieces.get(p.p)!, ex = this.magasin.lot(piece).ajouter(), m = repere(p), fixe = !MOBILES.has(piece.genre), pose: Pose = { id: this.poses.length, p, piece, ex, fixe, m, lampes: [] }; ex.placer(p.x, p.y, p.z, (p.l ?? 0) * Math.PI / 180, p.e ?? 1); ex.graine = ((pose.id * 0x9e3779b1 >>> 0) % 1000) / 1000; ex.suie = p.s ?? 0; ex.jouer('repos', 0); if (!ex.a && piece.clips[0]) ex.jouer(piece.clips[0].nom, 0); this.poses.push(pose); if (!fixe) this.mobiles.push(pose)
    const V = (a: number[]) => new THREE.Vector3(...point(m, a)), D = (a: number[]) => new THREE.Vector3(...vecteur(m, a)), e = p.e ?? 1
    if (!LOINTAINS.has(p.p)) for (const l of piece.lampes) { const s: Source = { pos: V(l.pos), dir: l.angle < 359 ? D(l.dir) : null, cos: Math.cos(l.angle * Math.PI / 360), couleur: new THREE.Vector3(...l.couleur), candela: l.puissance, portee: l.portee * e, rayon: .06, dynamique: !fixe, ombre: l.ombre, groupe: l.groupe, niveau: 1 }; pose.lampes.push(s); this.moteur.sources.push(s) }
    for (const k of piece.emetteurs) this.jets.push({ pos: V(k.pos), dir: D(k.dir), e: k, pose, echelle: e })
    for (const a of piece.ancres) if (a.genre === 'panneau') this.pancartes.push({ id: String((a as any).id), largeur: +(a as any).largeur * e, pos: V(a.pos), dir: D(a.dir), droite: D(a.droite), pose }); else this.ancres.push({ genre: a.genre, pos: V(a.pos), dir: D(a.dir), info: a, pose })
    return pose
  }
  retirer(pose: Pose) { this.magasin.lot(pose.piece).retirer(pose.ex); this.poses = this.poses.filter(x => x !== pose); this.mobiles = this.mobiles.filter(x => x !== pose); this.jets = this.jets.filter(x => x.pose !== pose); this.ancres = this.ancres.filter(x => x.pose !== pose); this.pancartes = this.pancartes.filter(x => x.pose !== pose); this.moteur.sources = this.moteur.sources.filter(x => !pose.lampes.includes(x)) }
  chercher(genre: string, filtre?: (r: Repere) => boolean): Repere[] { return this.ancres.filter(a => a.genre === genre && (!filtre || filtre(a))) }
  private soupe(): Float32Array {
    const morceaux: Float32Array[] = []; let n = 0; for (const o of this.poses) { if (!o.fixe || LOINTAINS.has(o.p.p)) continue; if (o.p.p === 'tas_charbon' && (o.p.e ?? 1) < .5) continue /* la houille au pied d'un chauffeur s'écrase sous le pas : pleine, elle coince entre le tas et le foyer */; let t = o.piece.collision; if (!t) { const d = o.piece; if (d.genre === 'batiment' || d.genre === 'structure') t = trianglesNiveau(d, 3); else { const [a, b] = [d.min, d.max]; if (b[1] - a[1] < .25 || b[1] < .2 || a[1] > 2.2) continue; t = pave(a, b) } } const w = new Float32Array(t.length); for (let i = 0; i < t.length; i += 3) { const q = point(o.m, [t[i], t[i + 1], t[i + 2]]); w[i] = q[0]; w[i + 1] = q[1]; w[i + 2] = q[2] } morceaux.push(w); n += w.length }
    const o = new Float32Array(n); let k = 0; for (const m of morceaux) { o.set(m, k); k += m.length } return o
  }
  /** niveau des lampes par groupe : la dynamo du quartier alimente tout sauf les foyers */
  courant = 1; foyers = 1
  avancer(dt: number, cam: THREE.Vector3) {
    for (const o of this.poses) { const d = Math.abs(o.ex.cx - cam.x) + Math.abs(o.ex.cz - cam.z); if (d < 150) o.ex.avancer(dt) }
    for (const o of this.mobiles) for (let i = 0; i < o.lampes.length; i++) { const l = o.piece.lampes[i], s = o.lampes[i]; o.ex.transformer(l.pos, l.os, s.pos); if (s.dir) { o.ex.transformer([l.pos[0] + l.dir[0], l.pos[1] + l.dir[1], l.pos[2] + l.dir[2]], l.os, this.v); s.dir.subVectors(this.v, s.pos).normalize() } }
    for (const s of this.moteur.sources) if (!s.dynamique) s.niveau = FOYERS.has(s.groupe) ? this.foyers : this.courant
  }
}
const pave = (a: number[], b: number[]) => { const o: number[] = [], P = (i: number) => [i & 1 ? b[0] : a[0], i & 2 ? b[1] : a[1], i & 4 ? b[2] : a[2]]; for (const f of [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]) o.push(...P(f[0]), ...P(f[1]), ...P(f[2]), ...P(f[0]), ...P(f[2]), ...P(f[3])); return new Float32Array(o) }
export async function lireVolumes(url: string): Promise<Volumes> {
  const r = await fetch(url); if (!r.ok) throw new Error(url); const ab = await gonfler(r), nj = new DataView(ab).getUint32(0, true), J = JSON.parse(new TextDecoder().decode(new Uint8Array(ab, 4, nj))), n = J.dims[0] * J.dims[1] * J.dims[2], src = new Uint8Array(ab, 4 + nj), R: Uint8Array[] = []
  for (let v = 0; v < 3; v++) { const o = new Uint8Array(n * 4); for (let c = 0; c < 4; c++) { const b = (v * 4 + c) * n; let p = 0; for (let i = 0; i < n; i++) { p = p + src[b + i] & 255; o[i * 4 + c] = c ? Math.min(255, p * 4) : p } } R.push(o) } return { ...J, ciel: R[0], lampes: R[1], feux: R[2] }
}
