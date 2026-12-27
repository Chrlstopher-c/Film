// Erreur de silhouette et de matière des niveaux 1 à 3, à la distance d'emploi, sur 8 angles (ombre chinoise calculée, sans navigateur).
// Usage : node outils/mesurer_niveaux.mjs <avant.bin> <apres.bin> [...paires]
// silhouette : pixels qui diffèrent de l'ombre du niveau 0, en % de sa surface ; matière : pixels communs dont la face visible
// change de matière ou de teinte, en %.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'
import { lire, attributs } from './paquet.mjs'
import { SEUILS, estGrand } from './niveaux.mjs'

export const ANGLES = [[0, 5], [45, 25], [90, 5], [135, 25], [180, 5], [225, 25], [270, 5], [315, 25]]
export function charger(f) { const { J, S, indices } = lire(fs.readFileSync(f)); return { J, A: attributs(J, S, J.sommets), indices } }
function image(P, k, az, el, R, W) {
  const { J, A, indices } = P, { debut, opaque, verre } = J.niveaux[k], a = az * Math.PI / 180, e = el * Math.PI / 180
  const d = [Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)], u = [Math.cos(a), 0, -Math.sin(a)], v = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]]
  const c = [0, 1, 2].map(i => (J.min[i] + J.max[i]) / 2), s = R.px / R.rayon, Z = new Float32Array(W * W).fill(-Infinity), T = new Float32Array(W * W * 4)
  const P2 = i => { const x = A.pos[i * 3] - c[0], y = A.pos[i * 3 + 1] - c[1], z = A.pos[i * 3 + 2] - c[2]; return [W / 2 + s * (x * u[0] + y * u[1] + z * u[2]), W / 2 - s * (x * v[0] + y * v[1] + z * v[2]), x * d[0] + y * d[1] + z * d[2]] }
  for (let t = debut; t < debut + opaque + verre; t += 3) {
    const i = indices[t]; let [ax, ay, az_] = P2(i), [bx, by, bz] = P2(indices[t + 1]), [cx, cy, cz] = P2(indices[t + 2])
    let q = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax); if (Math.abs(q) < 1e-9) continue
    if (q < 0) { let x = bx; bx = cx; cx = x; x = by; by = cy; cy = x; x = bz; bz = cz; cz = x; q = -q }
    const x0 = Math.max(0, Math.ceil(Math.min(ax, bx, cx) - .5)), x1 = Math.min(W - 1, Math.floor(Math.max(ax, bx, cx) - .5)), y0 = Math.max(0, Math.ceil(Math.min(ay, by, cy) - .5)), y1 = Math.min(W - 1, Math.floor(Math.max(ay, by, cy) - .5))
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const px = x + .5, py = y + .5, w0 = (cx - bx) * (py - by) - (cy - by) * (px - bx), w1 = (ax - cx) * (py - cy) - (ay - cy) * (px - cx), w2 = q - w0 - w1
      if (w0 < 0 || w1 < 0 || w2 < 0) continue
      const o = y * W + x, z = (w0 * az_ + w1 * bz + w2 * cz) / q
      if (z > Z[o]) { Z[o] = z; T[o * 4] = A.mat[i] + 1; T[o * 4 + 1] = A.col[i * 4 + 1]; T[o * 4 + 2] = A.col[i * 4 + 2]; T[o * 4 + 3] = A.col[i * 4 + 3] }
    }
  }
  return T
}
/** rend [[silhouette %, matière %] × niveaux 1 à 3] ; ref : pièce dont le niveau 0 sert de vérité */
export function mesurer(ref, P) {
  const J = ref.J, rayon = Math.hypot(...J.max.map((x, i) => x - J.min[i])) / 2, seuils = SEUILS[estGrand(J.genre) ? 1 : 0], out = []
  for (let k = 1; k <= 3; k++) {
    const px = seuils[k - 1], W = Math.ceil(px * 2) + 4; let x = 0, aire = 0, m = 0, commun = 0
    for (const [az, el] of ANGLES) {
      const a = image(ref, 0, az, el, { px, rayon }, W), b = image(P, k, az, el, { px, rayon }, W)
      for (let o = 0; o < W * W * 4; o += 4) {
        const i = a[o] > 0, j = b[o] > 0; if (i) aire++; if (i !== j) x++
        else if (i) { commun++; if (a[o] !== b[o] || Math.abs(a[o + 1] - b[o + 1]) + Math.abs(a[o + 2] - b[o + 2]) + Math.abs(a[o + 3] - b[o + 3]) > .5) m++ }
      }
    }
    out.push([100 * x / Math.max(1, aire), 100 * m / Math.max(1, commun)])
  }
  return out
}
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const a = process.argv.slice(2)
  console.log('pièce | niveau | triangles avant -> après | silhouette % avant -> après | matière % avant -> après')
  for (let i = 0; i < a.length; i += 2) {
    const A = charger(a[i]), B = charger(a[i + 1]), x = mesurer(A, A), y = mesurer(A, B), t = (P, k) => (P.J.niveaux[k].opaque + P.J.niveaux[k].verre) / 3
    for (let k = 1; k <= 3; k++) console.log(`${path.basename(a[i], '.bin')} | ${k} | ${t(A, k)} -> ${t(B, k)} | ${x[k - 1][0].toFixed(1)} -> ${y[k - 1][0].toFixed(1)} | ${x[k - 1][1].toFixed(1)} -> ${y[k - 1][1].toFixed(1)}`)
  }
}
