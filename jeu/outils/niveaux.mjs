// Niveaux de détail d'une pièce, composante connexe par composante connexe (partagé par empaqueter.mjs et refaire_niveaux.mjs).
// Une pièce est un assemblage de petits volumes séparés (barreaux, rivets, tuyaux, dents) : simplifier l'ensemble les effondre.
// Ici chaque volume reçoit, pour chaque niveau, plusieurs représentations (lui-même, maillage allégé, boîte, prisme, ruban, rien),
// chacune avec son prix en triangles et son erreur en pixels à la distance d'emploi ; le budget du niveau prend les plus rentables.
import { MeshoptSimplifier } from 'meshoptimizer'
await MeshoptSimplifier.ready; MeshoptSimplifier.useExperimentalFeatures = true

const VERRE = new Set([25, 26])
/** matières dont les uv portent un sens (pièces derrière les vitres) : jamais de boîte à leur place */
const SANS_SUBSTITUT = new Set([27])
/** rayon à l'écran, en pixels, où chaque niveau commence à servir (mêmes seuils que src/rendu/detail.ts) */
export const SEUILS = [[330, 110, 34], [500, 130, 40]]
/** part des triangles du niveau 0 accordée à chaque niveau */
export const PARTS = [.48, .075, .016]
/** plancher de triangles de chaque niveau : une petite pièce ne coûte rien, autant la garder entière */
export const PLANCHERS = [3800, 600, 250]
export const estGrand = genre => genre === 'batiment' || genre === 'structure' || genre === 'colosse'

const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
const unit = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l] }

/** sommets confondus (position, os, matière) puis composantes connexes. Rend { rep, comps: [indices de sommets, 3 par triangle] } */
export function composantes(tris, pos, osi, mat) {
  const n = pos.length / 3, rep = new Int32Array(n).fill(-1), cle = new Map(), P = new Int32Array(n)
  for (const i of tris) if (rep[i] < 0) { const k = Math.round(pos[i * 3] * 2000) + ',' + Math.round(pos[i * 3 + 1] * 2000) + ',' + Math.round(pos[i * 3 + 2] * 2000) + ',' + osi[i] + ',' + mat[i]; let r = cle.get(k); if (r === undefined) cle.set(k, r = i); rep[i] = r; P[r] = r }
  const racine = i => { while (P[i] !== i) i = P[i] = P[P[i]]; return i }
  for (let t = 0; t < tris.length; t += 3) { const a = racine(rep[tris[t]]), b = racine(rep[tris[t + 1]]), c = racine(rep[tris[t + 2]]); P[b] = a; P[racine(c)] = a }
  const m = new Map(); for (let t = 0; t < tris.length; t += 3) { const r = racine(rep[tris[t]]); let l = m.get(r); if (!l) m.set(r, l = []); l.push(tris[t], tris[t + 1], tris[t + 2]) }
  return { rep, comps: [...m.values()] }
}

// ---------------- géométrie d'une composante ----------------
/** vecteurs propres d'une matrice symétrique 3x3 (Jacobi) */
function propres(M) {
  const a = [M[0].slice(), M[1].slice(), M[2].slice()], V = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
  for (let it = 0; it < 12; it++) for (const [p, q] of [[0, 1], [0, 2], [1, 2]]) {
    if (Math.abs(a[p][q]) < 1e-14) continue
    const th = .5 * Math.atan2(2 * a[p][q], a[q][q] - a[p][p]), c = Math.cos(th), s = Math.sin(th)
    for (let k = 0; k < 3; k++) { const x = a[k][p], y = a[k][q]; a[k][p] = c * x - s * y; a[k][q] = s * x + c * y }
    for (let k = 0; k < 3; k++) { const x = a[p][k], y = a[q][k]; a[p][k] = c * x - s * y; a[q][k] = s * x + c * y }
    for (let k = 0; k < 3; k++) { const x = V[k][p], y = V[k][q]; V[k][p] = c * x - s * y; V[k][q] = s * x + c * y }
  }
  return [0, 1, 2].map(j => unit([V[0][j], V[1][j], V[2][j]]))
}

/** enveloppe convexe 2D (chaîne monotone) */
function enveloppe(p) {
  p.sort((a, b) => a[0] - b[0] || a[1] - b[1]); if (p.length < 3) return p
  const tour = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), H = []
  for (const q of p) { while (H.length > 1 && tour(H[H.length - 2], H[H.length - 1], q) <= 0) H.pop(); H.push(q) }
  const bas = H.length + 1; for (let i = p.length - 2; i >= 0; i--) { const q = p[i]; while (H.length >= bas && tour(H[H.length - 2], H[H.length - 1], q) <= 0) H.pop(); H.push(q) }
  H.pop(); return H
}
const aire2 = H => { let s = 0; for (let i = 0; i < H.length; i++) { const a = H[i], b = H[(i + 1) % H.length]; s += a[0] * b[1] - a[1] * b[0] } return Math.abs(s) / 2 }

/** boîte orientée de petit volume : grand axe parmi les axes principaux et ceux du monde, section tournée au mieux */
function repere(pts, axesP) {
  const plancher = (() => { let m = 0; for (const p of pts) m = Math.max(m, Math.abs(p[0] - pts[0][0]), Math.abs(p[1] - pts[0][1]), Math.abs(p[2] - pts[0][2])); return m * .02 + 1e-5 })()
  let meilleur = null
  const vus = []
  for (const w of [[0, 1, 0], [1, 0, 0], [0, 0, 1], ...axesP]) {
    if (vus.some(v => Math.abs(dot(v, w)) > .996)) continue; vus.push(w)
    const u0 = unit(cross(w, Math.abs(w[0]) < .9 ? [1, 0, 0] : [0, 1, 0])), v0 = cross(w, u0)
    const q = pts.map(p => [dot(p, u0), dot(p, v0)]), H = enveloppe(q.slice())
    let lo = Infinity, hi = -Infinity; for (const p of pts) { const d = dot(p, w); if (d < lo) lo = d; if (d > hi) hi = d }
    const angles = [0]; for (let i = 0; i < H.length && H.length <= 40; i++) { const a = H[i], b = H[(i + 1) % H.length]; angles.push(Math.atan2(b[1] - a[1], b[0] - a[0])) } if (H.length > 40) for (let a = 5; a < 90; a += 5) angles.push(a * Math.PI / 180)
    for (const th of angles) {
      const c = Math.cos(th), s = Math.sin(th); let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity
      for (const p of H) { const x = p[0] * c + p[1] * s, y = p[1] * c - p[0] * s; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y }
      const vol = Math.max(x1 - x0, plancher) * Math.max(y1 - y0, plancher) * Math.max(hi - lo, plancher)
      if (!meilleur || vol < meilleur.vol * .999) meilleur = { vol, A: [[0, 1, 2].map(k => u0[k] * c + v0[k] * s), [0, 1, 2].map(k => v0[k] * c - u0[k] * s), w], min: [x0, y0, lo], max: [x1, y1, hi] }
    }
  }
  // axes rangés du plus long au plus court, repère direct
  const o = [0, 1, 2].sort((i, j) => (meilleur.max[j] - meilleur.min[j]) - (meilleur.max[i] - meilleur.min[i]))
  const A = o.map(i => meilleur.A[i]), mn = o.map(i => meilleur.min[i]), mx = o.map(i => meilleur.max[i])
  if (dot(cross(A[0], A[1]), A[2]) < 0) { A[2] = A[2].map(x => -x);[mn[2], mx[2]] = [-mx[2], -mn[2]] }
  return { A, min: mn, max: mx, ext: [0, 1, 2].map(i => mx[i] - mn[i]) }
}

// ---------------- substituts : faces planes (polygones convexes, vus de l'extérieur dans le sens direct) ----------------
const monde = (R, a, b, c) => [0, 1, 2].map(k => R.A[0][k] * a + R.A[1][k] * b + R.A[2][k] * c)
function boite(R) {
  const [a, b, c] = R.max, [d, e, f] = R.min, P = (i) => monde(R, i & 1 ? a : d, i & 2 ? b : e, i & 4 ? c : f)
  return [[0, 2, 3, 1], [4, 5, 7, 6], [0, 1, 5, 4], [2, 6, 7, 3], [0, 4, 6, 2], [1, 3, 7, 5]].map(q => q.map(P))
}
/** ruban : un quadrilatère au milieu de l'axe z, couvrant les axes x et y ; la matière est à double face à l'écran */
function ruban(R, x, y, z) {
  const m = (R.min[z] + R.max[z]) / 2, P = (a, b) => { const v = [0, 0, 0]; v[x] = a; v[y] = b; v[z] = m; return monde(R, ...v) }
  return [P(R.min[x], R.min[y]), P(R.max[x], R.min[y]), P(R.max[x], R.max[y]), P(R.min[x], R.max[y])]
}
/** prisme à n pans le long de l'axe w du repère : section de même aire que l'enveloppe des sommets */
function prisme(R, pts, w, n, bouts) {
  const u = (w + 1) % 3, v = (w + 2) % 3, H = enveloppe(pts.map(p => [dot(p, R.A[u]), dot(p, R.A[v])])); if (H.length < 3) return null
  const cu = (R.min[u] + R.max[u]) / 2, cv = (R.min[v] + R.max[v]) / 2, ru = R.ext[u] / 2 || 1e-5, rv = R.ext[v] / 2 || 1e-5
  let P = null, S = Infinity
  for (const dec of [0, .5, .25, .75]) {
    const q = []; for (let i = 0; i < n; i++) { const t = (i + dec) * 2 * Math.PI / n, dx = Math.cos(t) / ru, dy = Math.sin(t) / rv; let m = -Infinity; for (const p of H) m = Math.max(m, (p[0] - cu) * dx + (p[1] - cv) * dy); q.push([dx, dy, m]) }
    const s = q.map((a, i) => { const b = q[(i + 1) % n], d = a[0] * b[1] - a[1] * b[0]; return [(a[2] * b[1] - a[1] * b[2]) / d, (a[0] * b[2] - a[2] * b[0]) / d] })
    const aire = aire2(s); if (aire < S) { S = aire; P = s }
  }
  let gx = 0, gy = 0; for (const p of P) { gx += p[0] / n; gy += p[1] / n }
  const k = Math.min(1.08, Math.sqrt(aire2(H) / (S || 1)))
  const s = (p, z) => { const x = [0, 0, 0]; x[u] = cu + gx + (p[0] - gx) * k; x[v] = cv + gy + (p[1] - gy) * k; x[w] = z; return monde(R, ...x) }
  const F = []; for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; F.push([s(a, R.min[w]), s(b, R.min[w]), s(b, R.max[w]), s(a, R.max[w])]) }
  if (bouts) { F.push(P.map(p => s(p, R.max[w]))); F.push(P.map(p => s(p, R.min[w])).reverse()) }
  return F
}
const nbTris = F => F.reduce((s, f) => s + f.length - 2, 0)

// ---------------- erreur : ombres et profondeurs selon les trois axes de la composante ----------------
const GM = 96, tampons = () => ({ c: new Uint8Array(GM * GM), z: new Float32Array(GM * GM) })
const VUES = [0, 1, 2].map(() => ({ ref: tampons(), essai: tampons(), n: [0, 0] }))
/** tri : tableau de coordonnées dans le repère (9 par triangle) */
function dessiner(T, R, vue, V, t) {
  const u = (vue + 1) % 3, v = (vue + 2) % 3, [nu, nv] = V.n, su = nu / (R.ext[u] * 1.16 || 1e-4), sv = nv / (R.ext[v] * 1.16 || 1e-4), ou = R.min[u] - R.ext[u] * .08, ov = R.min[v] - R.ext[v] * .08
  t.c.fill(0, 0, nu * nv)
  for (let i = 0; i < T.length; i += 9) {
    let ax = (T[i + u] - ou) * su, ay = (T[i + v] - ov) * sv, bx = (T[i + 3 + u] - ou) * su, by = (T[i + 3 + v] - ov) * sv, cx = (T[i + 6 + u] - ou) * su, cy = (T[i + 6 + v] - ov) * sv, az = T[i + vue], bz = T[i + 3 + vue], cz = T[i + 6 + vue]
    let d = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax); if (Math.abs(d) < 1e-9) continue
    if (d < 0) { let x = bx; bx = cx; cx = x; x = by; by = cy; cy = x; x = bz; bz = cz; cz = x; d = -d }
    const x0 = Math.max(0, Math.ceil(Math.min(ax, bx, cx) - .5)), x1 = Math.min(nu - 1, Math.floor(Math.max(ax, bx, cx) - .5)), y0 = Math.max(0, Math.ceil(Math.min(ay, by, cy) - .5)), y1 = Math.min(nv - 1, Math.floor(Math.max(ay, by, cy) - .5))
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const px = x + .5, py = y + .5, w0 = (cx - bx) * (py - by) - (cy - by) * (px - bx), w1 = (ax - cx) * (py - cy) - (ay - cy) * (px - cx), w2 = d - w0 - w1
      if (w0 < 0 || w1 < 0 || w2 < 0) continue
      const k = y * nu + x, z = (w0 * az + w1 * bz + w2 * cz) / d
      if (!t.c[k] || z > t.z[k]) { t.c[k] = 1; t.z[k] = z }
    }
  }
}
/** prépare les trois vues de référence ; rend l'erreur (en pixels de côté h) de l'absence */
function reference(T, R, h) {
  let vide = 0
  for (let w = 0; w < 3; w++) {
    const V = VUES[w], u = (w + 1) % 3, v = (w + 2) % 3
    V.n = [u, v].map(a => Math.max(20, Math.min(GM, Math.ceil(2 * R.ext[a] / h))))
    dessiner(T, R, w, V, V.ref)
    let c = 0; for (let i = 0, m = V.n[0] * V.n[1]; i < m; i++) c += V.ref.c[i]
    vide += c * (R.ext[u] * 1.16 / V.n[0]) * (R.ext[v] * 1.16 / V.n[1])
  }
  return vide / 3 / (h * h)
}
function ecart(T, R, h) {
  let e = 0
  for (let w = 0; w < 3; w++) {
    const V = VUES[w], u = (w + 1) % 3, v = (w + 2) % 3; dessiner(T, R, w, V, V.essai)
    const a = V.ref, b = V.essai, tol = 1.5 * h; let c = 0
    for (let i = 0, m = V.n[0] * V.n[1]; i < m; i++) { if (a.c[i] !== b.c[i]) c++; else if (a.c[i] && Math.abs(a.z[i] - b.z[i]) > tol) c += .35 }
    e += c * (R.ext[u] * 1.16 / V.n[0]) * (R.ext[v] * 1.16 / V.n[1])
  }
  return e / 3 / (h * h)
}

// ---------------- ce qui se voit ----------------
/** part visible de chaque composante, vue de douze côtés : une pièce enfouie ne vaut presque rien ; une pièce qui a du vide
 *  derrière elle (elle fait la silhouette) vaut plus qu'une pièce posée sur une autre. Rend un poids de 0,06 à 1,3 */
function visibilite(cs, mn, mx, rayon) {
  const W = 644, px = 320, Z = new Float32Array(W * W), F = new Int32Array(W * W), B = new Float32Array(W * W), D = new Int32Array(W * W), vu = new Float64Array(cs.length), c = [0, 1, 2].map(i => (mn[i] + mx[i]) / 2), s = px / rayon, VUES_P = 12
  for (let q = 0; q < VUES_P; q++) {
    const a = (q * 30 + 11) * Math.PI / 180, e = [4, 28, -12][q % 3] * Math.PI / 180
    const d = [Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)], u = [Math.cos(a), 0, -Math.sin(a)], v = cross(d, u)
    F.fill(0); D.fill(0)
    cs.forEach((C, id) => {
      const P = C.pts.map(p => { const r = sub(p, c); return [W / 2 + s * dot(r, u), W / 2 - s * dot(r, v), dot(r, d)] })
      for (const f of C.faces) {
        const A = P[C.vus.get(C.rep[C.tris[f.t]])]; let E = P[C.vus.get(C.rep[C.tris[f.t + 1]])], G = P[C.vus.get(C.rep[C.tris[f.t + 2]])]
        let ar = (E[0] - A[0]) * (G[1] - A[1]) - (E[1] - A[1]) * (G[0] - A[0]); if (Math.abs(ar) < 1e-9) continue
        if (ar < 0) { const t = E; E = G; G = t; ar = -ar }
        const x0 = Math.max(0, Math.ceil(Math.min(A[0], E[0], G[0]) - .5)), x1 = Math.min(W - 1, Math.floor(Math.max(A[0], E[0], G[0]) - .5)), y0 = Math.max(0, Math.ceil(Math.min(A[1], E[1], G[1]) - .5)), y1 = Math.min(W - 1, Math.floor(Math.max(A[1], E[1], G[1]) - .5))
        for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
          const X = x + .5, Y = y + .5, w0 = (G[0] - E[0]) * (Y - E[1]) - (G[1] - E[1]) * (X - E[0]), w1 = (A[0] - G[0]) * (Y - G[1]) - (A[1] - G[1]) * (X - G[0]), w2 = ar - w0 - w1
          if (w0 < 0 || w1 < 0 || w2 < 0) continue
          const o = y * W + x, z = (w0 * A[2] + w1 * E[2] + w2 * G[2]) / ar
          if (!F[o] || z > Z[o]) { F[o] = id + 1; Z[o] = z } if (!D[o] || z < B[o]) { D[o] = id + 1; B[o] = z }
        }
      }
    })
    for (let o = 0; o < W * W; o++) if (F[o]) vu[F[o] - 1] += F[o] === D[o] ? 1.3 : .7
  }
  return cs.map((C, i) => { const attendu = C.aire / 4 * s * s * VUES_P; return attendu < 24 ? .5 : Math.max(.06, Math.min(1.3, vu[i] / attendu)) })
}

// ---------------- niveaux ----------------
/** décrit une composante : points, repère, surfaces. S : attributs de la pièce */
function decrire(tris, S, rep) {
  const { pos, col } = S, vus = new Map(), pts = []
  for (const i of tris) { const r = rep[i]; if (!vus.has(r)) { vus.set(r, pts.length); pts.push([pos[r * 3], pos[r * 3 + 1], pos[r * 3 + 2]]) } }
  let A = 0, ao = 0; const G = [0, 0, 0], M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], faces = []
  for (let t = 0; t < tris.length; t += 3) {
    const a = pts[vus.get(rep[tris[t]])], b = pts[vus.get(rep[tris[t + 1]])], c = pts[vus.get(rep[tris[t + 2]])], n = cross(sub(b, a), sub(c, a)), s = Math.hypot(...n) / 2, g = [0, 1, 2].map(k => (a[k] + b[k] + c[k]) / 3)
    A += s; faces.push({ s, n: unit(n), t }); for (let k = 0; k < 3; k++) G[k] += g[k] * s
    for (let k = 0; k < 3; k++) for (let l = 0; l < 3; l++) M[k][l] += s / 12 * (9 * g[k] * g[l] + a[k] * a[l] + b[k] * b[l] + c[k] * c[l])
    ao += s * (col[tris[t] * 4] + col[tris[t + 1] * 4] + col[tris[t + 2] * 4]) / 3
  }
  if (A > 0) { for (let k = 0; k < 3; k++) G[k] /= A; for (let k = 0; k < 3; k++) for (let l = 0; l < 3; l++) M[k][l] = M[k][l] / A - G[k] * G[l] }
  const R = repere(pts, propres(M))
  return { tris, rep, pts, vus, faces, R, G, aire: A, poids: 1, ao: A > 0 ? ao / A : 1 }
}

/** ajoute les sommets d'un substitut : attributs moyens des faces d'origine tournées du même côté. Rend ses indices */
function poser(F, C, S, neufs) {
  const out = [], i0 = C.tris[0]
  for (const f of F) {
    let n = [0, 0, 0]; for (let i = 0; i < f.length; i++) { const a = f[i], b = f[(i + 1) % f.length]; n[0] += (a[1] - b[1]) * (a[2] + b[2]); n[1] += (a[2] - b[2]) * (a[0] + b[0]); n[2] += (a[0] - b[0]) * (a[1] + b[1]) }
    n = unit(n)
    const m = [0, 0, 0, 0]; let W = 0; const uvm = [0, 0]
    for (const q of C.faces) { const d = F.length === 1 ? Math.abs(dot(q.n, n)) : Math.max(0, dot(q.n, n)), w = q.s * (d * d + .02); W += w; for (let k = 0; k < 3; k++) { const i = C.tris[q.t + k]; for (let c = 0; c < 4; c++) m[c] += S.col[i * 4 + c] * w / 3 } }
    const t = unit(Math.abs(n[1]) < .9 ? cross([0, 1, 0], n) : cross(n, [1, 0, 0])), b = cross(n, t)
    uvm[0] = S.uv[i0 * 2]; uvm[1] = S.uv[i0 * 2 + 1]
    const u = f.map(p => [dot(sub(p, f[0]), t), dot(sub(p, f[0]), b)]), k = Math.min(1, 24 / Math.max(1e-6, ...u.map(x => Math.max(Math.abs(x[0]), Math.abs(x[1])))))
    const dec = [0, 1].map(c => uvm[c] - 8 * Math.round(uvm[c] / 8))
    const id = f.map((p, j) => { const i = S.n + neufs.length; neufs.push({ p, n, uv: [u[j][0] * k + dec[0], u[j][1] * k + dec[1]], col: W ? m.map(x => Math.max(0, Math.min(1, x / W))) : [1, 0, 0, 0], mat: S.mat[i0], osi: S.osi[i0], alea: S.alea[i0] }); return i })
    for (let j = 1; j + 1 < id.length; j++) out.push(id[0], id[j], id[j + 1])
  }
  return out
}

/** représentations d'une composante au pas h (mètres par pixel) : { t: triangles, e: erreur en pixels, faire: () => indices } */
function choix(C, S, rep, h, niveau) {
  const { R, tris, pts, vus } = C, n = tris.length / 3, coords = idx => { const o = new Float64Array(idx.length * 3); idx.forEach((i, k) => { const p = pts[vus.get(rep[i])]; for (let a = 0; a < 3; a++) o[k * 3 + a] = dot(p, R.A[a]) }); return o }
  const locaux = r => { const o = new Float64Array(r.length * 3); r.forEach((i, k) => { const p = pts[i]; for (let a = 0; a < 3; a++) o[k * 3 + a] = dot(p, R.A[a]) }); return o }
  const ombreDe = F => { const o = []; for (const f of F) for (let j = 1; j + 1 < f.length; j++) for (const p of [f[0], f[j], f[j + 1]]) o.push(dot(p, R.A[0]), dot(p, R.A[1]), dot(p, R.A[2])); return o }
  const vis = C.poids, absent = reference(coords(tris), R, h) * vis, L = [{ t: 0, e: absent, faire: () => [] }, { t: n, e: 0, faire: () => tris }]
  if (absent < .2) return L
  // l'ombre ne dit rien des couleurs ni de la lumière : un substitut paie en plus une petite part de ce qu'il remplace
  const ajoute = (t, T, faire, prix) => { if (t < n && t > 0) L.push({ t, e: ecart(T, R, h) * vis + prix * absent, faire }) }
  if (n > 8) {
    const local = new Float32Array(pts.length * 3); pts.forEach((p, i) => local.set(p, i * 3))
    const ix = new Uint32Array(tris.length); tris.forEach((i, k) => ix[k] = vus.get(rep[i]))
    // normales : à chaque coin, le double (même position) tourné comme la face
    let doubles = null
    // coin sans double bien tourné (arête fondue) : un sommet neuf porte la normale de la face, sinon la lumière se casse
    const faits = new Map(), rendre = (r, neufs) => { if (!doubles) { doubles = pts.map(() => []); for (const i of new Set(tris)) doubles[vus.get(rep[i])].push(i) } const o = new Array(r.length); for (let t = 0; t < r.length; t += 3) { const a = pts[r[t]], f = unit(cross(sub(pts[r[t + 1]], a), sub(pts[r[t + 2]], a))); for (let j = 0; j < 3; j++) { const d = doubles[r[t + j]]; let m = d[0], s = -Infinity; for (const i of d) { const v = S.nor[i * 3] * f[0] + S.nor[i * 3 + 1] * f[1] + S.nor[i * 3 + 2] * f[2]; if (v > s) { s = v; m = i } } const k = r[t + j] + ':' + f.map(x => Math.round(x * 3)).join(); if (s < .6 && faits.has(k) && faits.get(k).dans === neufs) o[t + j] = faits.get(k).i; else if (s < .6) { o[t + j] = S.n + neufs.length; faits.set(k, { dans: neufs, i: o[t + j] }); neufs.push({ p: pts[r[t + j]], n: f, uv: [S.uv[m * 2], S.uv[m * 2 + 1]], col: [0, 1, 2, 3].map(c => S.col[m * 4 + c]), mat: S.mat[m], osi: S.osi[m], alea: S.alea[m] }) } else o[t + j] = m } } return o }
    let avant = n
    for (const err of [.35, 1, 2.5, 7]) {
      const r = MeshoptSimplifier.simplify(ix, local, 3, 0, err * h, ['ErrorAbsolute'])[0]; if (r.length / 3 >= avant || !r.length) continue; avant = r.length / 3
      ajoute(r.length / 3, locaux(r), neufs => rendre(r, neufs), .01 * err)
    }
    if (niveau > 1 && n > 60) for (const part of [.25, .08, .025]) {
      const r = MeshoptSimplifier.simplifySloppy(ix, local, 3, null, Math.max(12, Math.floor(n * part)) * 3, 1)[0]; if (r.length / 3 >= avant || r.length < 12) continue
      ajoute(r.length / 3, locaux(r), neufs => rendre(r, neufs), .12)
    }
  }
  if (SANS_SUBSTITUT.has(S.mat[tris[0]])) return L
  const sub_ = (F, prix) => { if (F) ajoute(nbTris(F), ombreDe(F), neufs => poser(F, C, S, neufs), prix) }
  sub_([ruban(R, 0, 1, 2)], .12)
  if (n > 4) {
    sub_([ruban(R, 0, 1, 2), ruban(R, 0, 2, 1)], .08)
    sub_(boite(R), .03)
    sub_(prisme(R, pts, 0, 3, false), .06)
    sub_(prisme(R, pts, 0, 4, false), .05)
    if (n > 20) { sub_(prisme(R, pts, 0, 6, true), .03); sub_(prisme(R, pts, 2, 6, true), .03) }
    if (n > 40) { sub_(prisme(R, pts, 0, 8, true), .02); sub_(prisme(R, pts, 2, 10, true), .02) }
  }
  return L
}

const renverse = (i, bits) => { let r = 0; for (let b = 0; b < bits; b++) r |= (i >> b & 1) << (bits - 1 - b); return r }
const morton = (x, y, z) => { let m = 0; for (let b = 9; b >= 0; b--) m = m * 8 + ((x >> b & 1) << 2 | (y >> b & 1) << 1 | z >> b & 1); return m }

/** sac à dos à choix multiples : part de rien, monte la représentation qui gagne le plus de pixels par triangle tant que le budget tient */
function repartir(objets, budget) {
  const M = []
  for (const o of objets) {
    const L = o.choix.slice().sort((a, b) => a.t - b.t || a.e - b.e), H = []
    for (const c of L) { if (H.length && c.e >= H[H.length - 1].e - .15) continue; while (H.length > 1) { const a = H[H.length - 2], b = H[H.length - 1]; if ((b.e - c.e) * (b.t - a.t) >= (a.e - b.e) * (c.t - b.t)) H.pop(); else break } H.push(c) }
    o.H = H; o.pris = 0
    for (let k = 1; k < H.length; k++) M.push({ o, k, t: H[k].t - H[k - 1].t, v: (H[k - 1].e - H[k].e) / Math.max(1, H[k].t - H[k - 1].t) })
  }
  // à gain voisin, l'ordre alterne dans l'espace : un garde-corps s'éclaircit d'un barreau sur deux, il ne se troue pas d'un côté
  for (const m of M) m.c = Math.round(Math.log(Math.max(1e-9, m.v)) * 5)
  M.sort((a, b) => b.c - a.c || a.o.ordre - b.o.ordre || a.k - b.k)
  let total = 0
  for (const m of M) { if (m.o.pris !== m.k - 1 || total + m.t > budget) continue; m.o.pris = m.k; total += m.t }
  return total
}

function niveau(cs, S, rep, budget, h, k, mn, etd, neufs) {
  if (!budget) return []
  // les miettes voisines (charbon, maillons, rivets serrés) comptent ensemble : un tas reste un tas
  const petits = new Map(), liste = []
  for (const C of cs) {
    if (Math.max(...C.R.ext) >= 2.5 * h) { liste.push(C); continue }
    const i = C.tris[0], q = C.G.map((x, a) => Math.floor((x - mn[a]) / (5 * h))), c = q.join() + ',' + S.osi[i] + ',' + S.mat[i]
    let l = petits.get(c); if (!l) petits.set(c, l = []); l.push(C)
  }
  for (const l of petits.values()) if (l.length < 3) liste.push(...l); else { const G = decrire(l.flatMap(C => C.tris), S, rep); G.poids = l.reduce((a, C) => a + C.poids * C.aire, 0) / (G.aire || 1); liste.push(G) }
  const objets = liste.map(C => ({ C, choix: choix(C, S, rep, h, k), m: morton(...C.G.map((x, a) => Math.max(0, Math.min(1023, Math.floor((x - mn[a]) / etd * 1023))))) }))
  const tri = objets.slice().sort((a, b) => a.m - b.m), bits = Math.ceil(Math.log2(tri.length + 1)); tri.forEach((o, i) => o.ordre = renverse(i, bits))
  repartir(objets, budget)
  const out = []; for (const o of objets) { const r = o.H[o.pris]; if (r.t) for (const i of r.faire(neufs)) out.push(i) }
  return out
}

/** S : { pos, nor (3 par sommet), uv (2), col (4, de 0 à 1), mat, osi, alea, tri, genre, min, max }.
 *  plafonds : [[opaque, verre] × niveaux 1 à 3] à ne pas dépasser (reconversion).
 *  Rend { niveaux: [[opaque, verre] × 4], neufs: [{ p, n, uv, col, mat, osi, alea }] } ; les indices ≥ n désignent les neufs. */
export function construireNiveaux(S, plafonds = null) {
  S.n = S.pos.length / 3
  const opaque = [], verre = []
  for (let i = 0; i < S.tri.length; i += 3) (VERRE.has(S.mat[S.tri[i]]) ? verre : opaque).push(S.tri[i], S.tri[i + 1], S.tri[i + 2])
  const mn = S.min, mx = S.max, rayon = Math.hypot(mx[0] - mn[0], mx[1] - mn[1], mx[2] - mn[2]) / 2 || .001, etd = Math.max(mx[0] - mn[0], mx[1] - mn[1], mx[2] - mn[2], .001)
  const seuils = SEUILS[estGrand(S.genre) ? 1 : 0], niveaux = [[Uint32Array.from(opaque), Uint32Array.from(verre)]], neufs = []
  const O = composantes(opaque, S.pos, S.osi, S.mat), V = composantes(verre, S.pos, S.osi, S.mat)
  const cO = O.comps.map(t => decrire(t, S, O.rep)), cV = V.comps.map(t => decrire(t, S, V.rep))
  for (const l of [cO, cV]) visibilite(l, mn, mx, rayon).forEach((p, i) => l[i].poids = p)
  for (let k = 1; k <= 3; k++) {
    const part = PARTS[k - 1], sol = PLANCHERS[k - 1], h = rayon / seuils[k - 1]
    let bO = Math.min(opaque.length / 3, Math.max(sol, Math.floor(opaque.length / 3 * part))), bV = k < 3 && verre.length ? Math.min(verre.length / 3, Math.max(36, Math.floor(verre.length / 3 * part))) : 0
    if (plafonds) { bO = Math.min(bO, plafonds[k - 1][0]); bV = Math.min(bV, plafonds[k - 1][1]) }
    niveaux.push([Uint32Array.from(niveau(cO, S, O.rep, bO, h, k, mn, etd, neufs)), Uint32Array.from(niveau(cV, S, V.rep, bV, h, k, mn, etd, neufs))])
  }
  return { niveaux, neufs }
}
