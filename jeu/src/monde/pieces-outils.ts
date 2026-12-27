// Trois services rendus aux modules qui montrent les vraies pièces : savoir si une pièce est là, n'en garder qu'une
// partie, et tenir un objet dans la main d'une autre.
import * as THREE from 'three'
import type { Monde } from './chargeur'
import type { Exemplaire } from '../rendu/lots'
import type { Piece } from '../rendu/piece'

/** la pièce, ou null si son .bin manque : l'appelant garde alors son volume de remplacement */
export async function vraie(monde: Monde, nom: string): Promise<Piece | null> { const p = await monde.piece(nom); return monde.absentes.includes(nom) ? null : p }

export const osNomme = (p: Piece, nom: string) => p.os.findIndex(o => o.nom === nom)

/** l'os et tous ceux qu'il porte */
export function branche(p: Piece, racine: number): Set<number> {
  const B = new Set<number>([racine])
  p.os.forEach((o, i) => { for (let j = i; j > 0; j = p.os[j].parent) if (j === racine) { B.add(i); break } })
  return B
}

/** la même pièce sans ses ancres : un décor que le joueur n'actionne pas */
export function deco(monde: Monde, p: Piece): string {
  const nom = p.nom + ':deco'; if (!monde.pieces.has(nom)) monde.pieces.set(nom, { ...p, nom, ancres: [] })
  return nom
}

/** la même pièce réduite aux triangles des os retenus ; les tampons de sommets sont partagés */
export function partie(p: Piece, nom: string, garder: Set<number>): Piece {
  const ix = p.indices.array, a = p.attributs.aPos.array, out: number[] = [], e = p.etendue / 65535
  const niveaux = p.niveaux.map(n => {
    const debut = out.length, compter = (de: number, nb: number) => { const d0 = out.length; for (let i = de; i < de + nb; i += 3) if (garder.has(a[ix[i] * 4 + 3])) out.push(ix[i], ix[i + 1], ix[i + 2]); return out.length - d0 }
    const opaque = compter(n.debut, n.opaque), verre = compter(n.debut + n.opaque, n.verre)
    return { debut, opaque, verre }
  })
  const boite = new THREE.Box3(), v = new THREE.Vector3()
  for (const i of out) boite.expandByPoint(v.set(a[i * 4] * e + p.min[0], a[i * 4 + 1] * e + p.min[1], a[i * 4 + 2] * e + p.min[2]))
  return { ...p, nom, niveaux, indices: new THREE.BufferAttribute(a.length / 4 > 65535 ? new Uint32Array(out) : new Uint16Array(out), 1), ancres: [], collision: null, centre: boite.getCenter(new THREE.Vector3()), rayon: boite.getSize(v).length() / 2 }
}

/** matrice de l'os à l'image courante de l'exemplaire (rendu/lots.ts, transformer) */
export function matriceOs(ex: Exemplaire, os: number, sortie: THREE.Matrix4): THREE.Matrix4 {
  const p = ex.lot.piece, F = p.matrices, a = ex.a
  if (os <= 0 || !F || !a) return sortie.identity()
  const k = (1 + a.debut + Math.min(a.images - 1, Math.floor(ex.ta * a.ips))) * p.os.length * 12 + os * 12
  return sortie.set(F[k], F[k + 1], F[k + 2], F[k + 3], F[k + 4], F[k + 5], F[k + 6], F[k + 7], F[k + 8], F[k + 9], F[k + 10], F[k + 11], 0, 0, 0, 1)
}

export type Cote = 'droite' | 'gauche'
export const main = (p: Piece, cote: Cote) => p.ancres.find(a => a.genre === 'main' && (a as { cote?: string }).cote === cote)

/** tient un objet : sa prise sur la main du porteur ; à deux mains, la seconde prise vise l'autre main.
 *  Rend faux si le porteur n'a pas d'ancre « main ». Sans allocation. */
export function creerPrise() {
  const M = new THREE.Matrix4(), O = new THREE.Matrix4(), T = new THREE.Matrix4(), q = new THREE.Quaternion(), monde = new THREE.Quaternion()
  const P = new THREE.Vector3(), Q = new THREE.Vector3(), de = new THREE.Vector3(), vers = new THREE.Vector3(), S = new THREE.Vector3(), tmp = new THREE.Vector3()
  return (objet: Exemplaire, porteur: Exemplaire, H: THREE.Matrix4, cote: Cote, deuxMains = false): boolean => {
    const h = main(porteur.lot.piece, cote); if (!h) return false
    M.multiplyMatrices(H, matriceOs(porteur, h.os, O)); M.decompose(tmp, monde, S)
    P.fromArray(h.pos).applyMatrix4(M)
    const prise = main(objet.lot.piece, 'droite'), seconde = deuxMains ? main(objet.lot.piece, 'gauche') : undefined
    const autre = seconde && main(porteur.lot.piece, cote === 'droite' ? 'gauche' : 'droite')
    if (prise && seconde && autre) {
      Q.fromArray(autre.pos).applyMatrix4(M.multiplyMatrices(H, matriceOs(porteur, autre.os, O)))
      de.fromArray(seconde.pos).sub(tmp.fromArray(prise.pos)).normalize(); vers.subVectors(Q, P).normalize()
      // le lacet d'abord, pour que le fer reste à plat ; puis l'axe du manche vers l'autre main
      q.setFromUnitVectors(tmp.copy(de).applyQuaternion(monde), vers).multiply(monde)
    } else q.copy(monde)
    M.compose(P, q, S)
    if (prise) M.multiply(T.makeTranslation(-prise.pos[0], -prise.pos[1], -prise.pos[2]))
    else { const [a, b] = [objet.lot.piece.min, objet.lot.piece.max]; M.multiply(T.makeTranslation(-(a[0] + b[0]) / 2, -(a[1] + b[1]) / 2, -(a[2] + b[2]) / 2)) }
    objet.matrice(M); return true
  }
}
