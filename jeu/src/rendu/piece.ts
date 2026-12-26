// Chargement d'une pièce .bin fabriquée par l'atelier : géométrie commune à 4 niveaux, cycles en texture, lampes, émetteurs, ancres.
import * as THREE from 'three'
export interface Cycle { nom: string; debut: number; images: number; ips: number; boucle: boolean; avance: number; duree: number }
export interface Lampe { pos: number[]; dir: number[]; os: number; puissance: number; couleur: number[]; portee: number; angle: number; ombre: boolean; groupe: string }
export interface Emetteur { pos: number[]; dir: number[]; os: number; genre: string; debit: number; taille: number; vitesse: number; rythme: number }
export interface Ancre { genre: string; pos: number[]; dir: number[]; droite: number[]; os: number;[k: string]: unknown }
export interface Os { nom: string; parent: number; pos: number[]; axe: number[]; libre?: number[] }
export interface Piece {
  nom: string; genre: string; fiche: Record<string, any>; triangles: number; min: number[]; max: number[]; etendue: number; os: Os[]; clips: Cycle[]; lampes: Lampe[]; emetteurs: Emetteur[]; ancres: Ancre[]
  niveaux: { debut: number; opaque: number; verre: number }[]; attributs: Record<string, THREE.BufferAttribute>; indices: THREE.BufferAttribute; mouvement: THREE.DataTexture | null; matrices: Float32Array | null; collision: Float32Array | null; rayon: number; centre: THREE.Vector3
}
const zz = (z: number) => (z >>> 1) ^ -(z & 1)
export async function gonfler(rep: Response): Promise<ArrayBuffer> { return new Response(rep.body!.pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer() }
export async function chargerPiece(url: string): Promise<Piece> {
  const r = await fetch(url); if (!r.ok) throw new Error(`pièce introuvable : ${url}`); return decoder(await gonfler(r))
}
export function decoder(ab: ArrayBuffer): Piece {
  const nj = new DataView(ab).getUint32(0, true), J = JSON.parse(new TextDecoder().decode(new Uint8Array(ab, 4, nj))), base = 4 + nj, B = (n: string) => new Uint8Array(ab, base + J.blocs[n].debut, J.blocs[n].octets)
  const n = J.sommets, s = B('sommets'), pos = new Uint16Array(n * 4), uv = new Int16Array(n * 2), nm = new Uint8Array(n * 4), col = new Uint8Array(n * 4)
  for (let c = 0; c < 4; c++) { let p = 0; const lo = c * 2 * n, hi = lo + n; for (let i = 0; i < n; i++) { p = (p + zz(s[lo + i] | s[hi + i] << 8)) & 65535; pos[i * 4 + c] = p } }
  for (let c = 0; c < 2; c++) { let p = 0; const o = (8 + c) * n; for (let i = 0; i < n; i++) { p = (p + zz(s[o + i])) & 255; nm[i * 4 + c] = (p + 128) & 255 } }
  for (let c = 2; c < 4; c++) { let p = 0; const o = (8 + c) * n; for (let i = 0; i < n; i++) { p = (p + zz(s[o + i])) & 255; nm[i * 4 + c] = p } }
  for (let c = 0; c < 2; c++) { let p = 0; const lo = (12 + c * 2) * n, hi = lo + n; for (let i = 0; i < n; i++) { p = (p + zz(s[lo + i] | s[hi + i] << 8)) & 65535; uv[i * 2 + c] = p } }
  for (let c = 0; c < 4; c++) { let p = 0; const o = (16 + c) * n; for (let i = 0; i < n; i++) { p = (p + zz(s[o + i])) & 255; col[i * 4 + c] = p } }
  const b = B('indices'), m = J.blocs.indices.n, ix = n > 65535 ? new Uint32Array(m) : new Uint16Array(m); let p = 0; for (let i = 0; i < m; i++) { p = (p + zz((b[i] | b[m + i] << 8 | b[2 * m + i] << 16 | b[3 * m + i] << 24) >>> 0)) | 0; ix[i] = p }
  let mouvement: THREE.DataTexture | null = null, matrices: Float32Array | null = null
  if (J.os.length > 1) {
    const nb = J.os.length, im = J.blocs.mouvement ? J.blocs.mouvement.images : 1, w = nb * 3, F = new Float32Array(w * (im + 1) * 4)
    J.os.forEach((o: Os, i: number) => { if (!o.libre) return; const [g, v, a, f] = o.libre, k = i * 12; F.set([...o.pos, g, ...o.axe, v, a, f, 0, 0], k) })
    if (J.blocs.mouvement) { const q = B('mouvement'), N = q.length / 2, pas = nb * 12, tr = J.blocs.mouvement.translation; let k = 0; for (let c = 0; c < pas; c++) { let v = 0; for (let i = c; i < N; i += pas, k++) { v = (v + zz(q[k] | q[N + k] << 8)) << 16 >> 16; F[w * 4 + i] = v / 32767 * (c % 4 === 3 ? tr : 1) } } } else for (let i = 0; i < nb; i++) { const k = w * 4 + i * 12; F[k] = F[k + 5] = F[k + 10] = 1 }
    matrices = F; mouvement = new THREE.DataTexture(F, w, im + 1, THREE.RGBAFormat, THREE.FloatType); mouvement.needsUpdate = true
  }
  let collision: Float32Array | null = null
  if (J.blocs.collision) { const q = B('collision'), N = q.length / 2, e = J.blocs.collision.echelle / 32767; collision = new Float32Array(N); let k = 0; for (let c = 0; c < 3; c++) { let v = 0; for (let i = c; i < N; i += 3, k++) { v = (v + zz(q[k] | q[N + k] << 8)) << 16 >> 16; collision[i] = v * e } } }
  const mn = J.min, mx = J.max, centre = new THREE.Vector3((mn[0] + mx[0]) / 2, (mn[1] + mx[1]) / 2, (mn[2] + mx[2]) / 2), rayon = Math.hypot(mx[0] - mn[0], mx[1] - mn[1], mx[2] - mn[2]) / 2
  return { ...J, attributs: { aPos: new THREE.BufferAttribute(pos, 4, true), aUv: new THREE.BufferAttribute(uv, 2, false), aNm: new THREE.BufferAttribute(nm, 4, true), aCol: new THREE.BufferAttribute(col, 4, true) }, indices: new THREE.BufferAttribute(ix, 1), mouvement, matrices, collision, rayon, centre }
}
/** positions en mètres d'un niveau de détail (collision de secours, cuisson) */
export function trianglesNiveau(p: Piece, niv: number): Float32Array { const { debut, opaque } = p.niveaux[niv], a = p.attributs.aPos.array, ix = p.indices.array, o = new Float32Array(opaque * 3), e = p.etendue / 65535; for (let i = 0; i < opaque; i++) { const k = ix[debut + i] * 4; for (let c = 0; c < 3; c++) o[i * 3 + c] = a[k + c] * e + p.min[c] } return o }
