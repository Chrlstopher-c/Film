// Plaques et affiches du quartier : une composition d'atlas, des plaques epaisses, des decalques peints, eclaires comme le reste.
// Ce fichier ne lit aucune donnee et ne touche pas au DOM a l'import : la pose sur les murs se verifie sous Node.
import * as THREE from 'three'
import { composerPanneaux, NIVEAUX_PAR_MM, type DefPanneau } from './panneaux.ts'
import { COMMUN, ECLAIRAGE } from '../rendu/nuanceurs.ts'
import type { Piece } from '../rendu/piece'
import type { Exemplaire } from '../rendu/lots'
import type { Pancartes } from '../noyau/services'

// ------------------------------------------------------------------------------------------------ assise sur les murs
export type V3 = [number, number, number]
/** piece fixe et son repere 3x4 : ce sur quoi une plaque peut se visser */
export interface Solide { piece: Piece; m: ArrayLike<number> }
/** c : centre voulu sur le plan du mur, n : normale, d : droite du lecteur */
export interface Demande { c: V3; n: V3; d: V3; l: number; h: number; peint: boolean; cadre: boolean; /** ne jamais reduire */ fixe?: boolean }
/** du, dv : glissement dans le plan ; w : saillie du support ; cellules : rectangles peints [u0, v0, u1, v1] */
export interface Assise { du: number; dv: number; w: number; couverture: number; cellules?: number[]; /** reduction faute de place */ k?: number }
export interface Occupe { c: V3; n: V3; l: number; h: number }

const PAS_BAC = .25, FOND = -1.2, AVANT = .5, DEGAGE = 1.9, VITRE = 27
class Zone {
  q: Demande; U: number; V: number; t: number[] = []; g: boolean[] = []; nx = 0; ny = 0; bacs: number[][] = []; mn: V3; mx: V3
  constructor(q: Demande) {
    this.q = q; this.U = q.l / 2 + 4.1; this.V = q.h / 2 + 1.3
    const e: V3 = [Math.abs(q.d[0]) * this.U + Math.abs(q.n[0]) * DEGAGE, this.V, Math.abs(q.d[2]) * this.U + Math.abs(q.n[2]) * DEGAGE]
    this.mn = [q.c[0] - e[0], q.c[1] - e[1], q.c[2] - e[2]]; this.mx = [q.c[0] + e[0], q.c[1] + e[1], q.c[2] + e[2]]
  }
  ajouter(P: Float32Array, a: number, b: number, c: number, verre: boolean) {
    const q = this.q, o: number[] = []; let w0 = 1e9, w1 = -1e9, u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9
    for (const k of [a, b, c]) {
      const x = P[k] - q.c[0], y = P[k + 1] - q.c[1], z = P[k + 2] - q.c[2], u = x * q.d[0] + z * q.d[2], w = x * q.n[0] + z * q.n[2]
      o.push(u, y, w); w0 = Math.min(w0, w); w1 = Math.max(w1, w); u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, y); v1 = Math.max(v1, y)
    }
    if (w0 > DEGAGE || w1 < FOND || u0 > this.U || u1 < -this.U || v0 > this.V || v1 < -this.V) return
    if (Math.abs((o[3] - o[0]) * (o[7] - o[1]) - (o[6] - o[0]) * (o[4] - o[1])) < 1e-7) return
    this.t.push(...o); this.g.push(verre)
  }
  ranger() {
    this.nx = Math.ceil(2 * this.U / PAS_BAC); this.ny = Math.ceil(2 * this.V / PAS_BAC); this.bacs = Array.from({ length: this.nx * this.ny }, () => [])
    const I = (x: number, o: number, n: number) => Math.max(0, Math.min(n - 1, Math.floor((x + o) / PAS_BAC))), t = this.t
    for (let k = 0; k < t.length; k += 9) {
      const i0 = I(Math.min(t[k], t[k + 3], t[k + 6]), this.U, this.nx), i1 = I(Math.max(t[k], t[k + 3], t[k + 6]), this.U, this.nx)
      const j0 = I(Math.min(t[k + 1], t[k + 4], t[k + 7]), this.V, this.ny), j1 = I(Math.max(t[k + 1], t[k + 4], t[k + 7]), this.V, this.ny)
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) this.bacs[j * this.nx + i].push(k)
    }
  }
  /** saillie la plus avancee sous le point (u, v) ; NaN s'il n'y a rien, ou si c'est une vitre : on n'y visse ni n'y peint */
  saillie(u: number, v: number): number {
    const i = Math.floor((u + this.U) / PAS_BAC), j = Math.floor((v + this.V) / PAS_BAC); if (i < 0 || j < 0 || i >= this.nx || j >= this.ny) return NaN
    const t = this.t; let m = -1e9, vitre = false
    for (const k of this.bacs[j * this.nx + i]) {
      const ax = t[k], ay = t[k + 1], bx = t[k + 3] - ax, by = t[k + 4] - ay, cx = t[k + 6] - ax, cy = t[k + 7] - ay, D = bx * cy - cx * by
      const px = u - ax, py = v - ay, s = (px * cy - cx * py) / D, r = (bx * py - px * by) / D
      if (s < -1e-4 || r < -1e-4 || s + r > 1.0002) continue
      const w = t[k + 2] + s * (t[k + 5] - t[k + 2]) + r * (t[k + 8] - t[k + 2]); if (w <= AVANT && w > m) { m = w; vitre = this.g[k / 9] }
    }
    return m >= FOND && !vitre ? m : NaN
  }
  /** vrai si une conduite, une machine ou un plancher passe devant le point (u, v) : on ne le lirait pas de face */
  masque(u: number, v: number): boolean {
    const i = Math.floor((u + this.U) / PAS_BAC), j = Math.floor((v + this.V) / PAS_BAC); if (i < 0 || j < 0 || i >= this.nx || j >= this.ny) return false
    const t = this.t
    for (const k of this.bacs[j * this.nx + i]) {
      const ax = t[k], ay = t[k + 1], bx = t[k + 3] - ax, by = t[k + 4] - ay, cx = t[k + 6] - ax, cy = t[k + 7] - ay, D = bx * cy - cx * by
      const px = u - ax, py = v - ay, s = (px * cy - cx * py) / D, r = (bx * py - px * by) / D
      if (s < -1e-4 || r < -1e-4 || s + r > 1.0002) continue
      const w = t[k + 2] + s * (t[k + 5] - t[k + 2]) + r * (t[k + 8] - t[k + 2]); if (w > AVANT && w <= DEGAGE) return true
    }
    return false
  }
  /** nombre de points caches sur neuf, pour une plaque centree en (du, dv) */
  cachee(du: number, dv: number, a: number, b: number): number { let n = 0; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) if (this.masque(du + i * a, dv + j * b)) n++; return n }
}

/** rassemble, en une passe par piece, les triangles (vitres comprises) proches de chaque demande */
function relever(solides: Solide[], Z: Zone[]) {
  for (const s of solides) {
    const p = s.piece, m = s.m, mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9]
    for (let i = 0; i < 8; i++) { const x = i & 1 ? p.max[0] : p.min[0], y = i & 2 ? p.max[1] : p.min[1], z = i & 4 ? p.max[2] : p.min[2]; for (let c = 0; c < 3; c++) { const v = m[c * 4] * x + m[c * 4 + 1] * y + m[c * 4 + 2] * z + m[c * 4 + 3]; mn[c] = Math.min(mn[c], v); mx[c] = Math.max(mx[c], v) } }
    const C = Z.filter(z => z.mn[0] <= mx[0] && z.mx[0] >= mn[0] && z.mn[1] <= mx[1] && z.mx[1] >= mn[1] && z.mn[2] <= mx[2] && z.mx[2] >= mn[2]); if (!C.length) continue
    const A = p.attributs.aPos.array, nv = A.length / 4, e = p.etendue / 65535, P = new Float32Array(nv * 3), ix = p.indices.array, { debut, opaque, verre } = p.niveaux[0], mat = p.attributs.aNm.array
    for (let i = 0; i < nv; i++) { const x = A[i * 4] * e + p.min[0], y = A[i * 4 + 1] * e + p.min[1], z = A[i * 4 + 2] * e + p.min[2]; for (let c = 0; c < 3; c++) P[i * 3 + c] = m[c * 4] * x + m[c * 4 + 1] * y + m[c * 4 + 2] * z + m[c * 4 + 3] }
    for (let i = debut; i < debut + opaque + verre; i += 3) {
      const a = ix[i] * 3, b = ix[i + 1] * 3, c = ix[i + 2] * 3, vitre = i >= debut + opaque || mat[ix[i] * 4 + 2] === VITRE
      for (const z of C) {
        let dehors = false
        for (let k = 0; k < 3; k++) if ((P[a + k] < z.mn[k] && P[b + k] < z.mn[k] && P[c + k] < z.mn[k]) || (P[a + k] > z.mx[k] && P[b + k] > z.mx[k] && P[c + k] > z.mx[k])) { dehors = true; break }
        if (!dehors) z.ajouter(P, a, b, c, vitre)
      }
    }
  }
}

function chevauche(q: Demande, du: number, dv: number, l: Occupe[]): boolean {
  for (const o of l) {
    if (o.n[0] * q.n[0] + o.n[2] * q.n[2] < .9) continue
    const x = o.c[0] - q.c[0], y = o.c[1] - q.c[1], z = o.c[2] - q.c[2]
    if (Math.abs(x * q.n[0] + z * q.n[2]) < .5 && Math.abs(x * q.d[0] + z * q.d[2] - du) < (o.l + q.l) / 2 + .02 && Math.abs(y - dv) < (o.h + q.h) / 2 + .02) return true
  }
  return false
}
const glissements = (du: number[], dv: number[], poids: number) => du.flatMap(u => dv.map(v => [u, v] as [number, number])).sort((a, b) => Math.abs(a[0]) + poids * Math.abs(a[1]) - Math.abs(b[0]) - poids * Math.abs(b[1]))
const deux = (pas: number, n: number) => Array.from({ length: 2 * n + 1 }, (_, i) => (i - n) * pas)
// les facades reelles ont des baies : on glisse jusqu'au trumeau le plus proche, jusqu'a quatre metres
const RIGIDE = glissements(deux(.25, 16), [0, .2, -.2, .4, -.4, .6, -.6, .9, -.9, 1.2], 1.5)
const PEINT = glissements(deux(.5, 8), [0, .4, -.4, .8, -.8, 1.2, -1.2], 2)
/** une plaque a lire ne descend pas au ras du trottoir et ne monte pas hors de vue */
const hors = (q: Demande, dv: number) => dv !== 0 && q.c[1] < 8 && (q.c[1] + dv - q.h / 2 < .5 || (!q.peint && q.c[1] + dv > Math.max(q.c[1], 4.6)))

/** une plaque rigide touche son support en neuf points ; faute de mur plat, elle repose sur les saillies, sinon rien */
function visser(z: Zone, occupes: Occupe[]): Assise | null {
  const q = z.q, a = q.l / 2 - .012, b = q.h / 2 - .012; let plat: Assise | null = null, mieux: Assise | null = null, ecart = 1e9
  // cadre ou platine en saillie a cet endroit : la plaque se met dessus, sans glisser
  if (q.cadre) { let hi = -1e9, n = 0; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const w = z.saillie(i * a, j * b); if (w === w) { hi = Math.max(hi, w); n++ } } if (n && hi > .02) return { du: 0, dv: 0, w: hi, couverture: n / 9 } }
  for (const [du, dv] of RIGIDE) {
    if (hors(q, dv) || chevauche(q, du, dv, occupes)) continue
    let lo = 1e9, hi = -1e9, n = 0
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const w = z.saillie(du + i * a, dv + j * b); if (w === w) { lo = Math.min(lo, w); hi = Math.max(hi, w); n++ } }
    if (n < 9) continue
    // derriere un tuyau ou une machine : on ne la garde que s'il n'y a pas mieux plus loin
    const libre = z.cachee(du, dv, a, b) <= 1
    if (hi - lo <= .035) { if (libre) return { du, dv, w: hi, couverture: 1 }; plat ??= { du, dv, w: hi, couverture: 1 } }
    else if (libre && hi - lo + Math.abs(du) * .02 < ecart) { ecart = hi - lo + Math.abs(du) * .02; mieux = { du, dv, w: hi, couverture: 1 } }
  }
  return ecart <= .16 ? mieux : plat
}

/** au-dessous de cette part peinte, des lettres manquent */
const PLEINE = .9
/** la peinture ne tient que sur le plan du mur : elle s'arrete aux baies et aux saillies */
function peindre(z: Zone, occupes: Occupe[], maille: number): Assise | null {
  const q = z.q, nx = Math.max(2, Math.round(q.l / maille)), ny = Math.max(2, Math.round(q.h / maille)), S = new Float32Array((nx + 1) * (ny + 1)), tri: number[] = []
  let mieux: { du: number; dv: number; couv: number; mur: number; note: number } | null = null
  const a = q.l * .44, b = q.h * .4
  const relire = (du: number, dv: number) => { tri.length = 0; for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) { const w = z.saillie(du + (i / nx - .5) * (q.l - .01), dv + (j / ny - .5) * (q.h - .01)); S[j * (nx + 1) + i] = w; if (w === w) tri.push(w) } tri.sort((a, b) => a - b); return tri.length ? tri[tri.length >> 1] : NaN }
  const tient = (i: number, j: number, mur: number) => { for (const k of [j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i, (j + 1) * (nx + 1) + i + 1]) if (!(Math.abs(S[k] - mur) <= .014)) return false; return true }
  for (const [du, dv] of PEINT) {
    if (hors(q, dv) || chevauche(q, du, dv, occupes)) continue
    const mur = relire(du, dv); if (mur !== mur) continue
    let ok = 0; for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) if (tient(i, j, mur)) ok++
    const couv = ok / (nx * ny), cache = z.cachee(du, dv, a, b), note = couv - .05 * cache - .006 * (Math.abs(du) + 2 * Math.abs(dv))
    if (couv >= PLEINE && (!mieux || note > mieux.note)) mieux = { du, dv, couv, mur, note }
    if (couv > .985 && !cache) break
  }
  if (!mieux) return null
  const { du, dv, mur } = mieux; relire(du, dv); const cellules: number[] = []; let haut = mur
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    if (!tient(i, j, mur)) continue
    let k = i; while (k + 1 < nx && tient(k + 1, j, mur)) k++
    for (let a = i; a <= k + 1; a++) haut = Math.max(haut, S[j * (nx + 1) + a], S[(j + 1) * (nx + 1) + a])
    cellules.push((i / nx - .5) * q.l, (j / ny - .5) * q.h, ((k + 1) / nx - .5) * q.l, ((j + 1) / ny - .5) * q.h); i = k
  }
  return { du, dv, w: haut, couverture: mieux.couv, cellules }
}

/** pose les demandes dans l'ordre : les plaques d'abord, la peinture ensuite, sans recouvrement */
export function asseoir(solides: Solide[], demandes: Demande[], occupes: Occupe[] = [], maille = .1): (Assise | null)[] {
  const Z = demandes.map(q => new Zone(q)); relever(solides, Z); for (const z of Z) z.ranger()
  const R: (Assise | null)[] = demandes.map(() => null), pris = [...occupes]
  for (const k of demandes.map((_, i) => i).sort((a, b) => +demandes[a].peint - +demandes[b].peint)) {
    const z = Z[k], q = z.q, poser = () => q.peint ? peindre(z, pris, maille) : visser(z, pris)
    let r = poser(), f = 1
    // aucun pan assez large : une plaque plus petite vaut mieux qu'un texte perdu, tant qu'elle reste lisible
    if (!r && !q.fixe && q.l >= .55) for (const essai of [.75, .55]) { z.q = { ...q, l: q.l * essai, h: q.h * essai }; if (z.q.l < .4) break; r = poser(); if (r) { f = essai; r.k = essai; break } }
    z.q = q; R[k] = r
    if (r) pris.push({ c: [q.c[0] + q.d[0] * r.du + q.n[0] * r.w, q.c[1] + r.dv, q.c[2] + q.d[2] * r.du + q.n[2] * r.w], n: q.n, l: q.l * f, h: q.h * f })
  }
  return R
}

// ------------------------------------------------------------------------------------------------ atlas
export interface Vignette { id: string; page: number; u0: number; v0: number; u1: number; v1: number; largeur: number; hauteur: number; peint: boolean; rond: number; age: number; def: DefPanneau }
export interface Atlas { couleur: THREE.DataArrayTexture; matiere: THREE.DataArrayTexture; vignettes: Map<string, Vignette>; pages: number; taille: number }
export interface OptionsAtlas { leger: boolean; densite: number; anisotropie: number; polices: string }

const reduire = (d: DefPanneau, f: number): DefPanneau => ({ ...d, largeur: d.largeur * f, hauteur: d.hauteur * f, lignes: d.lignes.map(l => ({ ...l, taille: l.taille * f })) })

/** une seule composition : les textes poses en pleine densite, les autres reduits, disponibles pour montrer() */
export async function composerAtlas(defs: DefPanneau[], utiles: Set<string>, o: OptionsAtlas): Promise<Atlas> {
  const liste = defs.map(d => utiles.has(d.id) ? d : reduire(d, .4))
  const a = await composerPanneaux({ version: 1, quartier: '', panneaux: liste }, { modeLeger: o.leger, densite: o.densite, brique: false, polices: o.polices })
  const S = a.pages[0].taille, n = a.pages.length, C = new Uint8Array(S * S * 4 * n), M = new Uint8Array(S * S * 4 * n), souffle = () => new Promise<void>(r => setTimeout(r, 0))
  new Uint32Array(M.buffer).fill(0x00cc8080)
  for (let p = 0; p < n; p++) {
    const page = a.pages[p], base = p * S * S * 4, src = page.couleur.getContext('2d')!.getImageData(0, 0, S, S).data
    // rangees retournees (v vers le haut) et couleur premultipliee pour des mipmaps sans lisere
    for (let y = 0; y < S; y++) for (let x = 0, i = y * S * 4, o2 = base + (S - 1 - y) * S * 4; x < S; x++, i += 4, o2 += 4) {
      const al = src[i + 3]; if (!al) continue
      if (al === 255) { C[o2] = src[i]; C[o2 + 1] = src[i + 1]; C[o2 + 2] = src[i + 2] } else { C[o2] = src[i] * al / 255; C[o2 + 1] = src[i + 1] * al / 255; C[o2 + 2] = src[i + 2] * al / 255 }
      C[o2 + 3] = al
    }
    await souffle()
    const H = page.hauteur.getContext('2d')!, R = page.rugositeMetal.getContext('2d')!.getImageData(0, 0, S, S).data
    for (const v of a.panneaux.values()) {
      if (v.page !== p) continue
      const x0 = Math.max(0, v.px.x - 5), y0 = Math.max(0, v.px.y - 5), l = Math.min(S, v.px.x + v.px.largeur + 5) - x0, t = Math.min(S, v.px.y + v.px.hauteur + 5) - y0
      const h = H.getImageData(x0, y0, l, t).data, k = v.pxParMetre / 1000 / NIVEAUX_PAR_MM / 2
      for (let j = 0; j < t; j++) {
        const hj = Math.max(0, j - 1) * l, bj = Math.min(t - 1, j + 1) * l, rang = j * l, sortie = base + (S - 1 - y0 - j) * S * 4 + x0 * 4
        for (let i = 0; i < l; i++) {
          const dx = (h[(rang + Math.min(l - 1, i + 1)) * 4] - h[(rang + Math.max(0, i - 1)) * 4]) * k, dy = (h[(bj + i) * 4] - h[(hj + i) * 4]) * k, q = 127.5 / Math.sqrt(dx * dx + dy * dy + 1), z = sortie + i * 4
          M[z] = 127.5 - dx * q; M[z + 1] = 127.5 + dy * q; const r = ((y0 + j) * S + x0 + i) * 4; M[z + 2] = R[r + 1]; M[z + 3] = R[r + 2]
        }
      }
    }
    for (const c of [page.couleur, page.hauteur, page.rugositeMetal]) c.width = c.height = 0
    await souffle()
  }
  const tex = (d: Uint8Array) => {
    const t = new THREE.DataArrayTexture(d as any, S, S, n); t.format = THREE.RGBAFormat; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = o.anisotropie; t.needsUpdate = true
    // la copie en memoire centrale ne sert plus une fois envoyee
    ;(t as any).onUpdate = () => { (t.image as any).data = null; (t as any).onUpdate = null }
    return t
  }
  const vignettes = new Map<string, Vignette>()
  for (const d of defs) { const v = a.panneaux.get(d.id)!; vignettes.set(d.id, { id: d.id, page: v.page, ...v.uv, largeur: d.largeur, hauteur: d.hauteur, peint: v.decalque, rond: d.forme === 'rond' ? 2 : d.forme === 'arrondi' ? 1 : 0, age: d.age ?? .45, def: d }) }
  return { couleur: tex(C), matiere: tex(M), vignettes, pages: n, taille: S }
}

// ------------------------------------------------------------------------------------------------ nuanceurs
const VS = COMMUN + /* glsl */`
in vec3 position,normal,tangente; in vec2 uv; in vec4 aLoc,aInfo; uniform mat4 projectionMatrix,viewMatrix; uniform vec4 uGigue;
out vec3 vP,vN,vT; out vec2 vUv; out vec4 vL; flat out vec4 vI;
void main(){ vP=position; vN=normal; vT=tangente; vUv=uv; vL=aLoc; vI=aInfo; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); gl_Position.xy+=uGigue.xy*gl_Position.w; }`
const FS = COMMUN + ECLAIRAGE + /* glsl */`
uniform highp sampler2DArray tPanneaux,tMatiere; uniform float uMouille;
in vec3 vP,vN,vT; in vec2 vUv; in vec4 vL; flat in vec4 vI; layout(location=0) out vec4 o0;
void main(){
  vec3 q=vec3(vUv,vI.x); vec4 c=texture(tPanneaux,q,-.4),m=texture(tMatiere,q,-.4);
#ifdef DECALQUE
  if(c.a<.004) discard;
#else
  if(c.a<.5) discard;
#endif
  vec3 Ng=normalize(vN),N=Ng,T=normalize(vT),V=normalize(uCam-vP); vec3 alb=pow(c.rgb/max(c.a,.004),vec3(2.2)); float r=m.b,met=m.a,a=1.;
  float g=vI.y*29.,b1=bruit(vP*2.1+g),b2=bruit(vP*vec3(19.,3.5,19.)+g),b3=bruit(vP*63.+g);
  float haut=clamp(vL.y/max(vL.w,1e-3)*.5+.5,0.,1.);
#ifdef DECALQUE
  // peinture maigre : la brique transparait, ecaillee par plaques, rongee sur les bords, delavee en coulures
  float ec=smoothstep(.55,.72,bruit(vP*5.5+g)*.55+b3*.2+b1*.25+vI.w*.08),bd=min(vL.z-abs(vL.x),vL.w-abs(vL.y));
  a=c.a*(.84-.22*smoothstep(.45,.75,b2))*(1.-ec*(.35+.5*vI.w))*smoothstep(.0,.03+.22*vI.w*bruit(vP*4.+7.),bd-.01);
#else
  if(vI.z<.5){ vec2 k=m.rg*2.-1.; N=normalize(Ng*sqrt(max(1.-dot(k,k),.05))+T*k.x+cross(Ng,T)*k.y); }
  // suie tombee d'en haut, propre a chaque exemplaire
  float suie=vI.w*smoothstep(.50,.88,b1*.62+b2*.34+haut*.14)*(.35+.5*vI.y); alb=mix(alb,vec3(.014,.012,.010),suie); r=mix(r,.85,suie); met*=1.-suie*.6;
#ifndef LEGER
  float bord=min(vL.z-abs(vL.x),vL.w-abs(vL.y)); float us=(1.-smoothstep(0.,.003+.024*vI.w*smoothstep(.40,.80,b1),bord))*smoothstep(.45,.62,b3*.65+b2*.45); alb=mix(alb,vec3(.085,.040,.018)*(.6+b3),us); r=mix(r,.75,us); met=mix(met,.35,us);
#endif
  if(vI.z>.5){ alb=mix(alb*.3,vec3(.060,.036,.022)*(.5+b3),.65); r=.62; met=.55; }
#endif
  float eau=uMouille*.35*smoothstep(.4,.8,b1); alb*=1.-eau*.45*(1.-met); r=mix(r,.08,eau*.5);
  Surf s; s.P=vP; s.N=N; s.V=V; s.r=clamp(r,.045,1.); vec3 dn=fwidth(N); s.r=min(1.,sqrt(s.r*s.r+min(dot(dn,dn)*.25,.12))); s.alb=alb*(1.-met); s.F0=mix(vec3(.04),alb,met); s.occ=1.; s.emi=0.;
  vec3 col=eclairer(s,grain(gl_FragCoord.xy),s.r<.2);
  o0=vec4(col*a,a);
}`

// ------------------------------------------------------------------------------------------------ couches (un appel de dessin chacune)
// un sommet local : position, normale, tangente dans le repere de la plaque (droite, haut, normale), puis uv, aLoc, aInfo
const CHAMPS = [['position', 3], ['normal', 3], ['tangente', 3], ['uv', 2], ['aLoc', 4], ['aInfo', 4]] as const, LARGE = 19
class Couche {
  mesh: THREE.Mesh; n = 0; cap = 0; private d: Float32Array[] = []; private libres = new Map<number, number[]>()
  constructor(mat: THREE.Material, ordre: number) { this.mesh = new THREE.Mesh(new THREE.BufferGeometry(), mat); this.mesh.frustumCulled = false; this.mesh.matrixAutoUpdate = false; this.mesh.matrixWorldAutoUpdate = false; this.mesh.renderOrder = ordre; this.mesh.visible = false }
  reserver(nv: number): number { const rendu = this.libres.get(nv)?.pop(); if (rendu !== undefined) return rendu; if (this.n + nv > this.cap) this.agrandir(Math.max(1024, (this.n + nv) * 2)); const debut = this.n; this.n += nv; this.mesh.geometry.setDrawRange(0, this.n); this.mesh.visible = true; return debut }
  /** la place d'une plaque retiree sert a la suivante de meme taille */
  rendre(debut: number, nv: number) { let l = this.libres.get(nv); if (!l) this.libres.set(nv, l = []); l.push(debut) }
  /** place le gabarit local d'une plaque dans le monde, sans allocation */
  ecrire(p: Plaque, cache: boolean) {
    const s = p.local, nv = s.length / LARGE, [P, N, T, U, L, I] = this.d, { dos, droite: d, haut: h, n } = p, q = cache ? 0 : 1
    for (let i = 0; i < nv; i++) {
      const o = i * LARGE, k = (p.debut + i) * 3, u = (p.debut + i) * 2, v = (p.debut + i) * 4, x = s[o], y = s[o + 1], z = s[o + 2]
      P[k] = (dos.x + d.x * x + h.x * y + n.x * z) * q; P[k + 1] = (dos.y + d.y * x + h.y * y + n.y * z) * q; P[k + 2] = (dos.z + d.z * x + h.z * y + n.z * z) * q
      N[k] = d.x * s[o + 3] + h.x * s[o + 4] + n.x * s[o + 5]; N[k + 1] = d.y * s[o + 3] + h.y * s[o + 4] + n.y * s[o + 5]; N[k + 2] = d.z * s[o + 3] + h.z * s[o + 4] + n.z * s[o + 5]
      T[k] = d.x * s[o + 6] + h.x * s[o + 7] + n.x * s[o + 8]; T[k + 1] = d.y * s[o + 6] + h.y * s[o + 7] + n.y * s[o + 8]; T[k + 2] = d.z * s[o + 6] + h.z * s[o + 7] + n.z * s[o + 8]
      U[u] = s[o + 9]; U[u + 1] = s[o + 10]
      for (let c = 0; c < 4; c++) { L[v + c] = s[o + 11 + c]; I[v + c] = s[o + 15 + c] }
      I[v + 1] = p.graine
    }
    const g = this.mesh.geometry; for (const c of CHAMPS) (g.getAttribute(c[0]) as THREE.BufferAttribute).needsUpdate = true
  }
  private agrandir(cap: number) {
    const g = new THREE.BufferGeometry()
    this.d = CHAMPS.map(([nom, k], c) => { const t = new Float32Array(cap * k); if (this.d[c]) t.set(this.d[c].subarray(0, this.n * k)); g.setAttribute(nom, new THREE.BufferAttribute(t, k)); return t })
    g.setDrawRange(0, this.n); this.cap = cap; this.mesh.geometry.dispose(); this.mesh.geometry = g
  }
}

// ------------------------------------------------------------------------------------------------ le service
type Demandee = [string, number, number, number, number, number, number, number]
/** dos : centre de la face arriere ; suivi : exemplaire qui porte la plaque */
export interface Plaque {
  v: Vignette; dos: THREE.Vector3; n: THREE.Vector3; droite: THREE.Vector3; haut: THREE.Vector3; l: number; h: number; e: number; peint: boolean; graine: number; couche: Couche; debut: number; local: Float32Array
  /** ce que montrer() a recu */ demande?: Demandee
  suivi?: { ex: Exemplaire; mobile: boolean; pos: number[]; dir: number[]; droite: number[]; os: number; cle: Float32Array; visible: boolean }
}
const BORD = [0, .14]
/** contour vu de face, sens direct */
function contour(l: number, h: number, rond: number): number[][] {
  const a = l / 2, b = h / 2, o: number[][] = []
  if (rond === 2) { const r = Math.min(a, b); for (let i = 0; i < 28; i++) { const t = i / 28 * Math.PI * 2; o.push([Math.cos(t) * r, Math.sin(t) * r]) } return o }
  const r = BORD[rond] * Math.min(l, h); if (!r) return [[-a, -b], [a, -b], [a, b], [-a, b]]
  for (const [x, y, t0] of [[a - r, -b + r, -.5], [a - r, b - r, 0], [-a + r, b - r, .5], [-a + r, -b + r, 1]]) for (let i = 0; i <= 4; i++) { const t = (t0 + i / 8) * Math.PI; o.push([x + Math.cos(t) * r, y + Math.sin(t) * r]) }
  return o
}
const HAUT = new THREE.Vector3(0, 1, 0)

export class Affichage implements Pancartes {
  plaques: Plaque[] = []; readonly atlas: Atlas; readonly leger: boolean; private solide: Couche; private portees: Couche; private peinture: Couche
  /** dit si un mur cache le segment : rend la distance du premier obstacle, ou null */
  obstacle: ((p: THREE.Vector3, d: THREE.Vector3, max: number) => number | null) | null = null
  private a = new THREE.Vector3(); private b = new THREE.Vector3(); private c = new THREE.Vector3()
  constructor(scene: THREE.Scene, uniforms: Record<string, { value: any }>, atlas: Atlas, leger: boolean) {
    this.atlas = atlas; this.leger = leger
    const u = { ...uniforms, tPanneaux: { value: atlas.couleur }, tMatiere: { value: atlas.matiere } }, commun = { glslVersion: THREE.GLSL3, uniforms: u, vertexShader: VS, fragmentShader: FS }, defines: Record<string, number> = leger ? { LEGER: 1 } : {}
    const mat = new THREE.RawShaderMaterial({ ...commun, defines })
    this.solide = new Couche(mat, 1); this.portees = new Couche(mat, 2)
    // melange premultiplie ; l'alpha de la cible (occultation) reste celui du mur
    this.peinture = new Couche(new THREE.RawShaderMaterial({ ...commun, defines: { ...defines, DECALQUE: 1 }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -4, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor }), 10)
    scene.add(this.solide.mesh, this.portees.mesh, this.peinture.mesh)
  }
  /** sommets dans le repere de la plaque */
  private gabarit(v: Vignette, l: number, h: number, e: number, cellules?: number[]): Float32Array {
    const s: number[] = []
    const S = (x: number, y: number, z: number, nx: number, ny: number, nz: number, tx: number, ty: number, tz: number, ux: number, uy: number, tranche: number) =>
      s.push(x, y, z, nx, ny, nz, tx, ty, tz, v.u0 + (ux / l + .5) * (v.u1 - v.u0), v.v0 + (uy / h + .5) * (v.v1 - v.v0), x, y, l / 2, h / 2, v.page, 0, tranche, v.age)
    const F = (x: number, y: number) => S(x, y, e, 0, 0, 1, 1, 0, 0, x, y, 0)
    if (v.peint) {
      const C = cellules ?? [-l / 2, -h / 2, l / 2, h / 2]
      for (let k = 0; k < C.length; k += 4) { const [x0, y0, x1, y1] = [C[k], C[k + 1], C[k + 2], C[k + 3]]; F(x0, y0); F(x1, y0); F(x1, y1); F(x0, y0); F(x1, y1); F(x0, y1) }
      return new Float32Array(s)
    }
    const P = contour(l, h, v.rond)
    for (let i = 0; i < P.length; i++) {
      const [x0, y0] = P[i], [x1, y1] = P[(i + 1) % P.length]; F(0, 0); F(x0, y0); F(x1, y1)
      if (this.leger) continue
      // tranche : la couleur est prise juste en dedans du chant
      const L = Math.hypot(x1 - x0, y1 - y0) || 1, nx = (y1 - y0) / L, ny = -(x1 - x0) / L, T = (x: number, y: number, z: number) => S(x, y, z, nx, ny, 0, 0, 0, 1, x * .97, y * .97, 1)
      T(x0, y0, 0); T(x1, y1, 0); T(x1, y1, e); T(x0, y0, 0); T(x1, y1, e); T(x0, y0, e)
    }
    return new Float32Array(s)
  }
  /** vignette, dos sur le support, normale, droite, largeur ; la hauteur suit les proportions du texte */
  poser(v: Vignette, dos: THREE.Vector3, n: THREE.Vector3, droite: THREE.Vector3, largeur: number, cellules?: number[], suivi?: Plaque['suivi']): Plaque {
    const l = largeur, h = largeur * v.hauteur / v.largeur, peint = v.peint, couche = peint ? this.peinture : suivi?.mobile ? this.portees : this.solide
    const k = Math.sin((dos.x * 12.9898 + dos.y * 4.1414 + dos.z * 78.233)) * 43758.5453, e = peint ? 0 : Math.min(.02, Math.max(.004, .06 * Math.min(l, h)))
    const p: Plaque = { v, dos: dos.clone(), n: n.clone().normalize(), droite: droite.clone().normalize(), haut: new THREE.Vector3(), l, h, e, peint, graine: k - Math.floor(k), couche, debut: 0, local: this.gabarit(v, l, h, e, cellules), suivi }
    p.haut.crossVectors(p.n, p.droite).normalize(); p.debut = couche.reserver(p.local.length / LARGE); couche.ecrire(p, false); this.plaques.push(p); return p
  }
  /** au meme endroit sur le meme mur, la nouvelle remplace l'ancienne : un chapitre rejoue n'empile rien */
  montrer(id: string, p: THREE.Vector3, d: THREE.Vector3, largeur: number) {
    const v = this.atlas.vignettes.get(id); if (!v) { console.warn('pancarte inconnue', id); return }
    if (!(largeur > 0 && d.lengthSq() > 1e-8 && Number.isFinite(p.x + p.y + p.z + d.x + d.y + d.z + largeur))) { console.warn('pancarte mal placee', id); return }
    const n = d.clone().normalize(), droite = new THREE.Vector3().crossVectors(HAUT, n); if (droite.lengthSq() < 1e-4) droite.set(1, 0, 0)
    const dos = p.clone().addScaledVector(n, v.peint ? .006 : .001), avant = this.ajoutees.find(q => q.dos.distanceTo(dos) < .05 && q.n.dot(n) > .99)
    if (avant) this.retirer(avant)
    const q = this.poser(v, dos, n, droite.normalize(), largeur); q.demande = [id, p.x, p.y, p.z, n.x, n.y, n.z, largeur]; this.ajoutees.push(q)
  }
  /** les plaques vissees en cours de partie, pour la sauvegarde */
  etat(): Demandee[] { return this.ajoutees.map(q => q.demande!) }
  reprendre(etat: unknown) {
    if (!Array.isArray(etat)) return
    for (let i = this.ajoutees.length - 1; i >= 0; i--) this.retirer(this.ajoutees[i])
    const p = new THREE.Vector3(), d = new THREE.Vector3()
    for (const e of etat) if (Array.isArray(e)) this.montrer(String(e[0]), p.set(e[1], e[2], e[3]), d.set(e[4], e[5], e[6]), e[7])
  }
  private ajoutees: Plaque[] = []
  retirer(p: Plaque) {
    const i = this.plaques.indexOf(p); if (i < 0) return
    this.plaques.splice(i, 1); const j = this.ajoutees.indexOf(p); if (j >= 0) this.ajoutees.splice(j, 1)
    p.couche.ecrire(p, true); p.couche.rendre(p.debut, p.local.length / LARGE)
  }
  /** la plaque lisible visee depuis p dans la direction d */
  viser(p: THREE.Vector3, d: THREE.Vector3, max = 4): Plaque | null {
    const u = this.a.copy(d).normalize(); let mieux: Plaque | null = null, t0 = max
    for (const q of this.plaques) {
      if (q.suivi && !q.suivi.visible) continue
      const f = u.dot(q.n); if (f > -.08) continue
      const t = this.b.copy(q.dos).addScaledVector(q.n, q.peint ? 0 : q.e).sub(p).dot(q.n) / f; if (t < 0 || t > t0) continue
      const h = this.c.copy(p).addScaledVector(u, t).sub(q.dos)
      if (Math.abs(h.dot(q.droite)) > q.l / 2 || Math.abs(h.dot(q.haut)) > q.h / 2) continue
      mieux = q; t0 = t
    }
    if (mieux && this.obstacle) { const o = this.obstacle(p, this.a, t0); if (o !== null && o < t0 - .2) return null }
    return mieux
  }
  id(p: THREE.Vector3, d: THREE.Vector3, max = 4): string | null { return this.viser(p, d, max)?.v.id ?? null }
  /** titre et lignes d'une pancarte, pour la lire en grand */
  texte(id: string): { g: string; d?: string }[] | null { const L = this.atlas.vignettes.get(id)?.def.lignes.filter(l => l.texte); return L?.length ? L.map(l => l.droite ? { g: l.texte, d: l.droite } : { g: l.texte }) : null }
  /** les plaques portees suivent leur piece, seulement quand elle a bouge ; une piece retiree emporte les siennes */
  suivre() {
    for (let j = this.plaques.length - 1; j >= 0; j--) {
      const q = this.plaques[j], s = q.suivi; if (!s) continue
      const x = s.ex, m = x.m, k = s.cle; if (x.lot.ex.indexOf(x) < 0) { this.retirer(q); continue }
      // un cycle a temps negatif (dt de la premiere image) lit hors des poses de la piece : on garde la place d'avant
      if (s.os && !(x.ta >= 0)) continue
      const vis = x.visible, ta = s.os ? Math.fround(x.ta) : 0
      let change = vis !== s.visible || k[12] !== ta; for (let i = 0; i < 12 && !change; i++) change = k[i] !== m[i]
      if (!change) continue
      k.set(m); k[12] = ta; s.visible = vis
      x.transformer(s.pos, s.os, this.a)
      x.transformer(this.bout(s.pos, s.dir), s.os, this.b); q.n.subVectors(this.b, this.a).normalize()
      x.transformer(this.bout(s.pos, s.droite), s.os, this.c); q.droite.subVectors(this.c, this.a).normalize()
      q.haut.crossVectors(q.n, q.droite).normalize(); q.dos.copy(this.a).addScaledVector(q.n, q.peint ? .004 : .001)
      q.couche.ecrire(q, !vis)
    }
  }
  private t3: number[] = [0, 0, 0]
  private bout(p: number[], d: number[]): number[] { const t = this.t3; t[0] = p[0] + d[0]; t[1] = p[1] + d[1]; t[2] = p[2] + d[2]; return t }
}
