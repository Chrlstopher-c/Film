// Les endroits d'usage que les pièces n'annoncent pas encore par une ancre : on les tire du plan et de la géométrie.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Pose } from '../monde/chargeur'
import { plan } from '../monde/chargeur'
import { point } from '../monde/plan.ts'
import type { Foyer } from './lois.ts'

export interface Lieu { action: string; pos: THREE.Vector3; rayon: number; poids: number; pose?: Pose; info: Record<string, any> }

const annonce = (jeu: Jeu, pose: Pose, action: string) => jeu.monde.ancres.some(a => a.pose === pose && (a.info as any).action === action)
const sol = (jeu: Jeu, x: number, y: number, z: number) => jeu.monde.collisions.sol(x, y + 1.6, z, 4) ?? y

/** la face d'un foyer de la Nef vue depuis l'allée centrale : là où l'on se tient pour jeter */
export function grilles(jeu: Jeu): { pose: Pose; pos: THREE.Vector3; cap: number; porte: THREE.Vector3 }[] {
  const L: { pose: Pose; pos: THREE.Vector3; cap: number; porte: THREE.Vector3 }[] = [], o = new THREE.Vector3(), d = new THREE.Vector3()
  for (const pose of jeu.monde.poses) {
    if (pose.p.p !== 'chaudiere') continue
    const s = Math.sign(pose.p.x) || 1, h = jeu.monde.collisions.rayon(o.set(0, pose.p.y + 1, pose.p.z), d.set(s, 0, 0), Math.abs(pose.p.x) + 2); if (!h) continue
    const x = h.point.x - s * 0.7
    L.push({ pose, pos: new THREE.Vector3(x, sol(jeu, x, pose.p.y, pose.p.z), pose.p.z), cap: s * Math.PI / 2, porte: h.point.clone() })
  }
  return L
}

export function foyers(jeu: Jeu): Foyer[] {
  const L: Foyer[] = jeu.monde.poses.filter(p => p.p.p === 'brasero').map(p => ({ x: p.p.x, y: p.p.y, z: p.p.z, genre: 'brasero' as const }))
  for (const g of grilles(jeu)) L.push({ x: g.porte.x, y: g.pos.y, z: g.porte.z, genre: 'grille' })
  return L
}

/** devant une façade : l'origine d'un bâtiment est au milieu de sa façade (plan du quartier).
 *  Si un mur venu d'ailleurs couvre l'endroit, on se place du côté de la rue, contre ce mur. */
function devant(jeu: Jeu, pose: Pose, recul: number) {
  const a = new THREE.Vector3(...point(pose.m, [0, 0, recul])), rue = new THREE.Vector3(...point(pose.m, [0, 0, recul + 3]))
  const d = a.clone().sub(rue), L = d.length(); d.divideScalar(L)
  const h = jeu.monde.collisions.rayon(rue.clone().setY(rue.y + 1), d, L)
  if (h) a.copy(h.point).addScaledVector(d, -0.35).setY(a.y)
  return a.setY(sol(jeu, a.x, a.y, a.z))
}

export function lieux(jeu: Jeu): Lieu[] {
  const L: Lieu[] = [], ajouter = (action: string, pos: THREE.Vector3, rayon: number, pose?: Pose, info: Record<string, any> = {}, poids = 0) => L.push({ action, pos, rayon, poids, pose, info })
  for (const pose of jeu.monde.poses) {
    const n = pose.p.p
    if (n === 'fontaine_a_huile' && !annonce(jeu, pose, 'boire')) ajouter('boire', devant(jeu, pose, Math.max(0.5, pose.piece.max[2] + 0.2)), 1.8, pose, { lieu: 'fontaine' }, -0.3)
    else if (n === 'taverne' && !annonce(jeu, pose, 'boire')) ajouter('boire', devant(jeu, pose, 0.5), 1.8, pose, { lieu: 'taverne' }, -0.3)
    else if (n === 'poste_vannes' && !annonce(jeu, pose, 'vanne')) ajouter('vanne', devant(jeu, pose, 0.5), 1.8, pose)
    else if (n === 'presses_alcoves' && !annonce(jeu, pose, 'dormir')) ajouter('dormir', devant(jeu, pose, 0.5), 1.8, pose, { niche: 14 })
    else if ((n === 'poste_mathurine' || n === 'poste_commun') && !annonce(jeu, pose, 'recharge')) ajouter('recharge', new THREE.Vector3(...point(pose.m, [0, 0, 0.55])), 1.6, pose, {}, -0.5) // une borne isolée : un étal devant ne déplace pas sa lance
  }
  for (const g of grilles(jeu)) if (!annonce(jeu, g.pose, 'pelleter')) ajouter('pelleter', g.pos, 1.6, g.pose, { cap: g.cap, porte: g.porte }, -0.4)
  // les chambrées publiques : la façade la plus proche du point que la simulation connaît
  const vie = plan.vie as { noeuds: { x: number; y: number; z: number }[]; lieux: { type: string; noeud: number; nom?: string }[] }, o = new THREE.Vector3(), d = new THREE.Vector3()
  for (const l of vie.lieux) {
    if (l.type !== 'alcove') continue
    const n = vie.noeuds[l.noeud]; if (n.y > 1) continue
    let mieux: THREE.Vector3 | null = null, dist = 8
    for (const s of [-1, 1]) { const h = jeu.monde.collisions.rayon(o.set(n.x, n.y + 1, n.z), d.set(0, 0, s), dist); if (h) { dist = h.distance; mieux = new THREE.Vector3(n.x, n.y, h.point.z - s * 0.45) } }
    if (mieux) ajouter('dormir', mieux, 1.5, undefined, { nom: l.nom ?? 'chambrée' })
  }
  // le bassin de la pause, à l'entrée de la Nef : l'eau de tête y est gratuite
  if (jeu.monde.poses.some(p => p.p.p === 'nef_coque')) ajouter('bassin', new THREE.Vector3(5.2, sol(jeu, 5.2, 0, -54.3), -54.3), 1.6)
  return L
}
