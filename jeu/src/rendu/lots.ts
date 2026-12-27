// Exemplaires d'une pièce : choix du niveau de détail, tri par visibilité, remplissage des tampons d'instances.
import * as THREE from 'three'
import * as G from './nuanceurs'
import * as D from './detail'
import type { Piece, Cycle } from './piece'
import type { Moteur, Source } from './moteur'
const PAS = 24
/** pièces de sol : leur matière varie en coordonnées du monde (nuanceur, variante SOL). Valeurs : la voie la plus passante, en repère de route (voir uVoie) */
const SOLS: Record<string, number[]> = { sol_rue: [0, .62, .31, 0], sol_tram: [0, 1, 0, 1.3], sol_chaussee: [.62, 0, 0, 0], sol_carrefour: [0, 0, 0, 9], plancher_presses: [0, 0, 0, 9], quai_mur: [0, 0, 0, 9], bascule_publique: [.62, 0, 0, 0], sol_fond: [0, 0, 0, 9] }
export class Exemplaire {
  m = new Float32Array(12); cx = 0; cy = 0; cz = 0; rayon = 1; temps = 0; cadence = 1; a: Cycle | null = null; ta = 0; b: Cycle | null = null; tb = 0; poids = 0; graine = Math.random(); suie = 0; charge = 1; teinte = 0; visible = true; fixe = true; echelle = 1; niveau = 0; /** dernière image où il a été envoyé à l'écran */ vu = 0
  constructor(public lot: Lot) { this.m[0] = this.m[5] = this.m[10] = 1; this.placer(0, 0, 0, 0) }
  placer(x: number, y: number, z: number, lacet: number, echelle = 1) { const m = this.m, c = Math.cos(lacet) * echelle, s = Math.sin(lacet) * echelle; m[0] = c; m[1] = 0; m[2] = s; m[3] = x; m[4] = 0; m[5] = echelle; m[6] = 0; m[7] = y; m[8] = -s; m[9] = 0; m[10] = c; m[11] = z; this.echelle = echelle; this.recentrer() }
  matrice(M: THREE.Matrix4) { const e = M.elements, m = this.m; for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) m[r * 4 + c] = e[c * 4 + r]; this.echelle = Math.hypot(e[0], e[1], e[2]); this.recentrer() }
  recentrer() { const m = this.m, c = this.lot.piece.centre; this.cx = m[0] * c.x + m[1] * c.y + m[2] * c.z + m[3]; this.cy = m[4] * c.x + m[5] * c.y + m[6] * c.z + m[7]; this.cz = m[8] * c.x + m[9] * c.y + m[10] * c.z + m[11]; this.rayon = this.lot.piece.rayon * this.echelle }
  /** lance un cycle avec fondu */
  jouer(nom: string, fondu = .25) { const c = this.lot.piece.clips.find(k => k.nom === nom); if (!c || c === this.a) return; if (this.a && fondu > 0) { this.b = this.a; this.tb = this.ta; this.poids = 1; this.duree = fondu } this.a = c; this.ta = c.boucle ? this.graine * c.duree : 0 }
  duree = .25
  avancer(dt: number, vitesseCycle = 1) { const d = dt * this.cadence; this.temps += d; if (this.a) { this.ta += d * vitesseCycle; if (this.a.boucle) this.ta %= this.a.duree; else this.ta = Math.min(this.ta, this.a.duree - 1e-3) } if (this.poids > 0) { this.tb += d; if (this.b!.boucle) this.tb %= this.b!.duree; this.poids = Math.max(0, this.poids - dt / this.duree) } }
  transformer(p: number[], os: number, sortie: THREE.Vector3): THREE.Vector3 { let [x, y, z] = p; const F = this.lot.piece.matrices; if (os && F && this.a) { const w = this.lot.piece.os.length * 12, k = (1 + this.a.debut + Math.min(this.a.images - 1, Math.floor(this.ta * this.a.ips))) * w + os * 12, X = F[k] * x + F[k + 1] * y + F[k + 2] * z + F[k + 3], Y = F[k + 4] * x + F[k + 5] * y + F[k + 6] * z + F[k + 7], Z = F[k + 8] * x + F[k + 9] * y + F[k + 10] * z + F[k + 11]; x = X; y = Y; z = Z } const m = this.m; return sortie.set(m[0] * x + m[1] * y + m[2] * z + m[3], m[4] * x + m[5] * y + m[6] * z + m[7], m[8] * x + m[9] * y + m[10] * z + m[11]) }
}
interface Tranche { tampon: THREE.InstancedInterleavedBuffer; opaque: THREE.Mesh | null; verre: THREE.Mesh | null; n: number }
/** une carte d'ombre à remplir : sa case dans l'atlas, sa lampe, les plans de sa vue et ses texels par radian */
export interface VueOmbre { case: number; source: Source; plans: Float32Array; k: number }
export class Lot {
  ex: Exemplaire[] = []; tranches: (Tranche | null)[] = [null, null, null, null]; /** par carte d'ombre puis par niveau */ ombres: (Tranche | null)[] = []; private cap = 0; private mo: THREE.RawShaderMaterial; private mv: THREE.RawShaderMaterial; private ms: THREE.RawShaderMaterial; min = 0
  /** triangles d'un exemplaire, par niveau */ tris: number[]; opaques: number[]; grand: boolean
  constructor(public piece: Piece, private moteur: Moteur) {
    const defines: Record<string, any> = { ...moteur.defs, ...(piece.mouvement ? { OS: 1 } : {}) }, u = { ...moteur.u, uMin: { value: new THREE.Vector3(...piece.min) }, uEtendue: { value: piece.etendue }, tOs: { value: piece.mouvement }, uGroupes: { value: [new THREE.Vector4(1, 1, 1, 1), new THREE.Vector4(1, 1, 1, 1)] } }
    const voie = SOLS[piece.nom]; if (voie) { defines.SOL = 1; Object.assign(u, { uVoie: { value: new THREE.Vector4(...voie) } }) }
    this.mo = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, defines, uniforms: u, vertexShader: G.PIECE_V, fragmentShader: G.PIECE_F, side: THREE.DoubleSide }); this.mv = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, defines, uniforms: u, vertexShader: G.PIECE_V, fragmentShader: G.VERRE_F, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide }); this.ms = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, defines, uniforms: { ...u, uGigue: { value: new THREE.Vector4() } }, vertexShader: G.OMBRE_V, fragmentShader: G.OMBRE_F, side: THREE.DoubleSide })
    this.grand = piece.genre === 'batiment' || piece.genre === 'structure' || piece.genre === 'colosse'; this.tris = piece.niveaux.map(n => (n.opaque + n.verre) / 3); this.opaques = piece.niveaux.map(n => n.opaque / 3)
  }
  ajouter(): Exemplaire { const e = new Exemplaire(this); this.ex.push(e); if (this.ex.length > this.cap) { this.liberer(); this.cap = Math.max(4, this.ex.length * 2) } return e }
  retirer(e: Exemplaire) { const i = this.ex.indexOf(e); if (i >= 0) this.ex.splice(i, 1) }
  /** les tampons ne sont créés qu'au premier usage d'un niveau. carte < 0 : à l'écran, sinon dans cette carte d'ombre */
  private tranche(niv: number, carte = -1): Tranche {
    const liste = carte < 0 ? this.tranches : this.ombres, i = carte < 0 ? niv : carte * 4 + niv; let t = liste[i]; if (t) return t
    const p = this.piece, N = p.niveaux[niv], tampon = new THREE.InstancedInterleavedBuffer(new Float32Array(this.cap * PAS), PAS, 1); tampon.setUsage(THREE.DynamicDrawUsage)
    const geo = (deb: number, nb: number) => { const g = new THREE.InstancedBufferGeometry(); for (const k in p.attributs) g.setAttribute(k, p.attributs[k]); g.setIndex(p.indices);['iA', 'iB', 'iC', 'iAn0', 'iAn1', 'iVar'].forEach((n, i) => g.setAttribute(n, new THREE.InterleavedBufferAttribute(tampon, 4, i * 4))); g.setDrawRange(deb, nb); g.instanceCount = 0; return g }
    const mesh = (g: THREE.InstancedBufferGeometry, m: THREE.Material) => { const x = new THREE.Mesh(g, m); x.frustumCulled = false; x.matrixAutoUpdate = false; x.matrixWorldAutoUpdate = false; x.visible = false; return x }
    const opaque = N.opaque ? mesh(geo(N.debut, N.opaque), carte < 0 ? this.mo : this.ms) : null, verre = N.verre && carte < 0 ? mesh(geo(N.debut + N.opaque, N.verre), this.mv) : null
    if (opaque) { if (carte < 0) this.moteur.opaques.add(opaque); else { opaque.layers.set(carte + 1); this.moteur.ombres.add(opaque) } } if (verre) this.moteur.transparents.add(verre); return liste[i] = t = { tampon, opaque, verre, n: 0 }
  }
  liberer() { for (const t of [...this.tranches, ...this.ombres]) if (t) for (const m of [t.opaque, t.verre]) if (m) { m.parent?.remove(m); m.geometry.dispose() } this.tranches = [null, null, null, null]; this.ombres = [] }
  private ecrire(t: Tranche, e: Exemplaire) {
    const d = t.tampon.array as Float32Array, o = t.n++ * PAS; d.set(e.m, o); const im = (c: Cycle | null, x: number, k: number, w: number) => { if (!c) { d[k] = 1; d[k + 1] = 1; d[k + 2] = 0; d[k + 3] = w; return } const f = x * c.ips, i = Math.min(c.images - 1, Math.floor(f)); d[k] = 1 + c.debut + i; d[k + 1] = 1 + c.debut + (c.boucle ? (i + 1) % c.images : Math.min(i + 1, c.images - 1)); d[k + 2] = f - Math.floor(f); d[k + 3] = w }; im(e.a, e.ta, o + 12, e.temps); im(e.b, e.tb, o + 16, e.b ? e.poids : 0); d[o + 20] = e.graine; d[o + 21] = e.suie; d[o + 22] = e.charge; d[o + 23] = e.teinte
  }
  private clore(t: Tranche) { const v = t.n > 0; for (const m of [t.opaque, t.verre]) if (m) { m.visible = v; (m.geometry as THREE.InstancedBufferGeometry).instanceCount = t.n } if (v) { t.tampon.clearUpdateRanges(); t.tampon.addUpdateRange(0, t.n * PAS); t.tampon.needsUpdate = true } }
  vider() { for (const t of this.tranches) if (t) t.n = 0 }
  poserEcran(e: Exemplaire, niv: number) { this.ecrire(this.tranche(niv), e) }
  clorEcran() { for (const t of this.tranches) if (t) this.clore(t) }
  viderOmbre(carte: number) { for (let n = 0; n < 4; n++) { const t = this.ombres[carte * 4 + n]; if (t) t.n = 0 } }
  poserOmbre(e: Exemplaire, carte: number, niv: number) { this.ecrire(this.tranche(niv, carte), e) }
  clorOmbre(carte: number) { for (let n = 0; n < 4; n++) { const t = this.ombres[carte * 4 + n]; if (t) this.clore(t) } }
}
/** liste réutilisée d'une image à l'autre : exemplaires retenus, leur taille et leur niveau */
class Retenus { n = 0; lot: Lot[] = []; ex: Exemplaire[] = []; t = new Float64Array(1024); /** carte d'ombre, ou à l'écran le niveau retenu */ carte = new Int8Array(1024); ecran = new Int8Array(1024)
  ajouter(l: Lot, e: Exemplaire, t: number, ecran = 0, carte = 0) { if (this.n === this.t.length) { const g = <T extends Float64Array | Int8Array>(a: T): T => { const b = new (a.constructor as any)(a.length * 2); b.set(a); return b }; this.t = g(this.t); this.carte = g(this.carte); this.ecran = g(this.ecran) } const i = this.n++; this.lot[i] = l; this.ex[i] = e; this.t[i] = t; this.ecran[i] = ecran; this.carte[i] = carte }
}
export class Magasin {
  lots = new Map<string, Lot>(); biais = 1; loin = 420
  /** plafonds de triangles par image : à l'écran, et pour l'ensemble des cartes d'ombre redessinées */ budget = 1.05e6; budgetOmbre = .42e6; tolOmbre = 1
  /** dernière image : cran des ombres et triangles envoyés */ cranOmbre = 0; triangles = 0; trianglesOmbre = 0
  private plans = new Float32Array(24); private fr = new THREE.Frustum(); private vp = new THREE.Matrix4(); private image = 0; private vus = new Retenus(); private repartiteur = new D.Repartiteur(); private ombres = new Retenus()
  constructor(public moteur: Moteur) {
    moteur.avantRendu.push(m => { const c = m.camera; this.fr.setFromProjectionMatrix(this.vp.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse)); for (let i = 0; i < 6; i++) { const p = this.fr.planes[i]; this.plans.set([p.normal.x, p.normal.y, p.normal.z, p.constant], i * 4) } this.budget = m.q.budget; this.budgetOmbre = m.q.budgetOmbre; this.tolOmbre = 1536 / m.q.tailleOmbre; this.trier(c.position, m.H * c.projectionMatrix.elements[5] * .5) })
    moteur.avantOmbre.push(V => this.trierOmbres(V))
  }
  lot(p: Piece): Lot { let l = this.lots.get(p.nom); if (!l) this.lots.set(p.nom, l = new Lot(p, this.moteur)); return l }
  /** répartit les exemplaires visibles dans les niveaux, puis grossit ce qui se voit le moins tant que la vue dépasse le budget. k : pixels par radian */
  private trier(cam: THREE.Vector3, k: number) {
    const R = this.vus, P = this.plans, pres = this.moteur.q.pres ?? 0, finesse = this.moteur.q.finesse ?? 1; R.n = 0; this.image++
    for (const l of this.lots.values()) {
      l.vider(); const p = l.piece, petit = (p.rayon < .3 ? 5 : 2.2) / Math.sqrt(finesse), fixe = !p.mouvement
      for (const e of l.ex) {
        if (!e.visible || D.horsPlans(P, e.cx, e.cy, e.cz, e.rayon) || (fixe && D.boiteHorsPlans(P, e.m, p.min, p.max))) continue
        const dc = Math.hypot(e.cx - cam.x, e.cy - cam.y, e.cz - cam.z), dr = Math.max(.1, dc - e.rayon * .7); if (dr > this.loin || e.rayon * k / dr < petit) continue
        const d = Math.max(.1, D.distanceBoite(e.m, e.echelle, p.min, p.max, cam.x, cam.y, cam.z)), t = e.rayon * k / d / D.voileDeBrume(d)
        const tout = d < pres ? 1 : 0; R.ajouter(l, e, t, tout); R.carte[R.n - 1] = tout ? l.min : Math.max(l.min, D.niveauPour(t * finesse, this.biais, l.grand))
      }
    }
    this.triangles = this.repartiteur.repartir(R.n, R.carte, i => R.lot[i].tris, (i, n) => R.ecran[i] ? 1e5 * n : D.ecartPixels(n, R.t[i], R.lot[i].grand), i => R.ex[i].vu === this.image - 1 ? R.ex[i].niveau : 0, this.budget)
    for (let i = 0; i < R.n; i++) { const n = R.carte[i]; if (n > 3) continue; const e = R.ex[i]; e.niveau = n; e.vu = this.image; R.lot[i].poserEcran(e, n) }
    for (const l of this.lots.values()) l.clorEcran()
  }
  /** une liste par carte à redessiner : seulement ce que la lampe éclaire et dont l'ombre peut tomber dans la vue */
  private trierOmbres(V: VueOmbre[]) {
    const R = this.ombres; R.n = 0
    for (const l of this.lots.values()) {
      const p = l.piece, plat = p.max[1] - p.min[1] < .3 || (p.max[1] < .5 && p.max[0] - p.min[0] > 3)
      for (const v of V) l.viderOmbre(v.case)
      if (plat) continue                                      // un sol ne porte d'ombre sur rien
      for (const e of l.ex) {
        if (!e.visible) continue
        for (const v of V) {
          const s = v.source, x = e.cx - s.pos.x, y = e.cy - s.pos.y, z = e.cz - s.pos.z, r = Math.min(s.portee, 13) + e.rayon, d2 = x * x + y * y + z * z
          if (d2 > r * r || D.horsPlans(v.plans, e.cx, e.cy, e.cz, e.rayon) || !D.ombreVisible(this.plans, s.pos.x, s.pos.y, s.pos.z, s.portee, e.cx, e.cy, e.cz, e.rayon)) continue
          const t = e.rayon * v.k / Math.max(.3, Math.sqrt(d2) - e.rayon * .7)
          R.ajouter(l, e, t, e.vu === this.image ? e.niveau : -1, v.case)
        }
      }
    }
    const niv = (i: number, c: number) => { const n = D.niveauOmbre(R.ecran[i], R.ex[i].rayon, R.t[i], c); return n < 0 ? -1 : Math.max(R.lot[i].min, Math.min(n, D.plusGrossierEnOmbre(R.lot[i].grand, R.lot[i].piece.etendue * R.ex[i].echelle, this.tolOmbre))) }
    const cout = (c: number) => { let s = 0; for (let i = 0; i < R.n; i++) { const n = niv(i, c); if (n >= 0) s += R.lot[i].opaques[n] } return s }
    this.cranOmbre = D.choisirCran(cout, D.CRANS_OMBRE, this.cranOmbre, this.budgetOmbre)
    let s = 0; for (let i = 0; i < R.n; i++) { const n = niv(i, this.cranOmbre); if (n >= 0) { s += R.lot[i].opaques[n]; R.lot[i].poserOmbre(R.ex[i], R.carte[i], n) } } this.trianglesOmbre = s
    for (const l of this.lots.values()) for (const v of V) l.clorOmbre(v.case)
  }
}
