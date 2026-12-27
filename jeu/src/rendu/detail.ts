// Choix du détail, budget de triangles et cartes d'ombre : uniquement du calcul, sans three ni navigateur (essai : essais/rendu).
// m : repère 3x4 d'un exemplaire, rangé par lignes (lacet et échelle uniforme). plans : 6 plans (nx, ny, nz, d), intérieur positif.

/** distance d'un point à la boîte d'une pièce posée : un grand mur se juge à sa face la plus proche, pas à son centre */
export function distanceBoite(m: ArrayLike<number>, e: number, min: number[], max: number[], x: number, y: number, z: number): number {
  const i = 1 / (e * e || 1), a = x - m[3], b = y - m[7], c = z - m[11]
  const u = (m[0] * a + m[4] * b + m[8] * c) * i, v = (m[1] * a + m[5] * b + m[9] * c) * i, w = (m[2] * a + m[6] * b + m[10] * c) * i
  const du = Math.max(min[0] - u, 0, u - max[0]), dv = Math.max(min[1] - v, 0, v - max[1]), dw = Math.max(min[2] - w, 0, w - max[2])
  return Math.sqrt(du * du + dv * dv + dw * dw) * e
}

// Les niveaux de l'atelier (outils/empaqueter.mjs) ont une erreur proportionnelle à la taille de la pièce : on juge donc sur le rayon
// entier. Les ouvrages (batiment, structure, colosse) sont simplifiés au plus près : leurs niveaux servent plus tôt.
const SEUILS = [[330, 72, 30], [500, 95, 36]]
/** un écart plus grand que ceci, en pixels, ne passe, à partir du niveau 2, que si la vue dépasse le double du budget : la forme change sous les yeux */
export const ECART_MAX = 6
const VISIBLE = 1e15
/** niveau de détail voulu selon le rayon à l'écran t, en pixels. b (qualité) ne repousse que le niveau 0 : les suivants se grossissent
 *  quand le budget le demande */
export const niveauPour = (t: number, b: number, grand = false) => { const s = SEUILS[grand ? 1 : 0]; return t > s[0] * (grand ? Math.sqrt(b) : b) ? 0 : t > s[1] ? 1 : t > s[2] ? 2 : 3 }
/** la brume mange le détail : au-delà de 50 m, les seuils montent */
export const voileDeBrume = (d: number) => 1 + Math.max(0, d - 50) / 100

/** niveau le plus grossier admis dans une ombre : au-delà, la forme portée se déforme visiblement. tol : taille du texel de la carte
 *  par rapport à celle de la qualité haute (1, 1,5, 3) : une petite carte ne montre pas les mêmes écarts */
export const plusGrossierEnOmbre = (grand: boolean, etendue: number, tol = 1) => tol >= 3 ? (etendue < 2 * tol ? 3 : 2) : grand ? (etendue < 8 * tol ? 2 : 1) : etendue < 2 * tol ? 3 : etendue < 6 * tol ? 2 : 1

/** écart de forme de chaque niveau, en part de 1,7 rayon (petites pièces, puis grands ouvrages). Mesuré sur les niveaux d'outils/niveaux.mjs :
 *  17 pièces, ombres à la distance d'emploi sur 8 angles, distance que 0,5 à 2 % des pixels de la forme dépassent (plancher d'un pixel au
 *  niveau 1). Les pièces faites de fils (rat, passerelle, réverbère) s'écartent davantage aux niveaux 2 et 3. Niveau 4 : absent */
const ECARTS = [[0, .002, .011, .05], [0, .002, .006, .03]]
/** écart en pixels d'une pièce montrée au niveau n : t, rayon à l'écran en pixels */
export const ecartPixels = (n: number, t: number, grand: boolean) => n > 3 ? t * 2 : ECARTS[grand ? 1 : 0][n] * t * 1.7

/** Quand la vue dépasse le budget, grossit d'abord ce qui rend le plus de triangles pour le moins de pixels déformés
 *  (prix = écart² / triangles gagnés). À partir du niveau 2, un écart de plus de ECART_MAX pixels n'est admis qu'au-delà du double du budget. Les tableaux sont réutilisés. */
export class Repartiteur {
  private prix = new Float64Array(4096); private qui = new Int32Array(4096); private ordre: number[] = []
  /** niv : niveau voulu de chaque objet (0 à 4), modifié sur place. avant : niveau de l'image précédente. Rend le total de triangles. */
  repartir(n: number, niv: Int8Array, tris: (i: number) => number[], ecart: (i: number, l: number) => number, avant: (i: number) => number, budget: number): number {
    if (this.prix.length < n * 4) { this.prix = new Float64Array(n * 8); this.qui = new Int32Array(n * 8) }
    let total = 0; for (let i = 0; i < n; i++) total += tris(i)[niv[i]] ?? 0
    if (total <= budget) return total
    let m = 0; const O = this.ordre; O.length = 0
    for (let i = 0; i < n; i++) {
      const T = tris(i); let plancher = 0
      for (let l = niv[i] + 1; l <= 4; l++) {
        const gain = (T[l - 1] ?? 0) - (T[l] ?? 0), e = ecart(i, l)
        let p = e * e / Math.max(1, gain) * (avant(i) >= l ? .7 : 1) + (l >= 2 && e > ECART_MAX ? VISIBLE : 0)                  // déjà grossi : il le reste, pas de clignotement
        p = plancher = Math.max(plancher, p); this.prix[m] = p; this.qui[m] = i; O.push(m++)
      }
    }
    const P = this.prix; O.sort((a, b) => P[a] - P[b] || a - b)
    for (const k of O) { if (total <= (P[k] >= VISIBLE ? budget * 2 : budget)) break; const i = this.qui[k], T = tris(i), l = niv[i]; total -= (T[l] ?? 0) - (T[l + 1] ?? 0); niv[i] = l + 1 }
    return total
  }
}

/** cran le plus fin des ombres qui tient dans le budget. Monte tout de suite, ne redescend qu'avec une marge (pas de clignotement). */
export function choisirCran(cout: (c: number) => number, n: number, avant: number, budget: number, marge = .9): number {
  let c = Math.min(n - 1, Math.max(0, avant))
  if (cout(c) > budget) { do c++; while (c < n - 1 && cout(c) > budget); return Math.min(c, n - 1) }
  while (c > 0 && cout(c - 1) <= budget * marge) c--
  return c
}

/** vrai si l'enveloppe de deux sphères est entièrement du mauvais côté d'un plan */
export function horsPlans(p: ArrayLike<number>, x: number, y: number, z: number, r: number, X = x, Y = y, Z = z, R = r): boolean {
  for (let i = 0; i < 24; i += 4) if (p[i] * x + p[i + 1] * y + p[i + 2] * z + p[i + 3] < -r && p[i] * X + p[i + 1] * Y + p[i + 2] * Z + p[i + 3] < -R) return true
  return false
}

/** vrai si la boîte posée (grossie de g) est entièrement du mauvais côté d'un plan : serre bien mieux qu'une sphère les murs et les sols */
export function boiteHorsPlans(p: ArrayLike<number>, m: ArrayLike<number>, min: number[], max: number[], g = .25): boolean {
  const u = (min[0] + max[0]) / 2, v = (min[1] + max[1]) / 2, w = (min[2] + max[2]) / 2, a = (max[0] - min[0]) / 2 + g, b = (max[1] - min[1]) / 2 + g, c = (max[2] - min[2]) / 2 + g
  const x = m[0] * u + m[1] * v + m[2] * w + m[3], y = m[4] * u + m[5] * v + m[6] * w + m[7], z = m[8] * u + m[9] * v + m[10] * w + m[11]
  for (let i = 0; i < 24; i += 4) { const X = p[i], Y = p[i + 1], Z = p[i + 2]; if (X * x + Y * y + Z * z + p[i + 3] < -(Math.abs(X * m[0] + Y * m[4] + Z * m[8]) * a + Math.abs(X * m[1] + Y * m[5] + Z * m[9]) * b + Math.abs(X * m[2] + Y * m[6] + Z * m[10]) * c)) return true }
  return false
}

/** l'ombre qu'un objet (sphère) jette depuis la lampe jusqu'à sa portée peut-elle tomber dans la vue ? */
export function ombreVisible(plans: ArrayLike<number>, lx: number, ly: number, lz: number, portee: number, x: number, y: number, z: number, r: number): boolean {
  const d = Math.hypot(x - lx, y - ly, z - lz); if (d <= r) return true
  const f = Math.max(1, (portee + r) / d)
  return !horsPlans(plans, x, y, z, r, lx + (x - lx) * f, ly + (y - ly) * f, lz + (z - lz) * f, r * f)
}

/** niveau d'une pièce dans une carte d'ombre, -1 : rien. ecran : niveau à l'écran (-1 : hors champ) ; t : rayon dans la carte, en texels ; c : cran du budget */
export function niveauOmbre(ecran: number, r: number, t: number, c: number): number {
  if (t < (c >= 4 ? 24 : c >= 2 ? 12 : 3)) return -1
  if (c >= 4) return 3
  if (c >= 3) return t < 90 ? 3 : 2
  if (c === 0 && ecran === 0 && r < 3) return 1                 // machine vue de près : son ombre sur elle-même se voit
  return t < 24 ? 3 : 2
}
export const CRANS_OMBRE = 5

/** Cartes d'ombre : une lampe garde sa case ; une lampe fixe n'est redessinée qu'à son tour, une seule par image. */
export class Cartes<S> {
  lampes: (S | null)[]; private signes: number[]; private ages: number[]; private image = 0
  constructor(n: number) { this.lampes = new Array(n).fill(null); this.signes = new Array(n).fill(NaN); this.ages = new Array(n).fill(0) }
  /** voulues : au plus n lampes. Rend les cases à redessiner cette image. tout : après une coupe de caméra */
  attribuer(voulues: S[], signe: (s: S) => number, mobile: (s: S) => boolean, tout: boolean): number[] {
    const L = this.lampes, dessiner: number[] = []; this.image++
    for (let k = 0; k < L.length; k++) if (L[k] !== null && !voulues.includes(L[k]!)) L[k] = null
    for (const s of voulues) if (!L.includes(s)) { const k = L.indexOf(null); if (k >= 0) { L[k] = s; this.signes[k] = NaN } }
    let tour = -1
    for (let k = 0; k < L.length; k++) { const s = L[k]; if (s === null) continue; if (tout || mobile(s) || signe(s) !== this.signes[k]) dessiner.push(k); else if (tour < 0 || this.ages[k] < this.ages[tour]) tour = k }
    if (tour >= 0 && this.image - this.ages[tour] >= 2) dessiner.push(tour)
    for (const k of dessiner) { this.signes[k] = signe(L[k]!); this.ages[k] = this.image }
    return dessiner
  }
}
