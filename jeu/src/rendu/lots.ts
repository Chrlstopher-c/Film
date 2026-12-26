// Exemplaires d'une pièce : choix du niveau de détail, tri par visibilité, remplissage des tampons d'instances.
import * as THREE from 'three'
import * as G from './nuanceurs'
import type { Piece, Cycle } from './piece'
import type { Moteur, Source } from './moteur'
const PAS = 24
export class Exemplaire {
  m = new Float32Array(12); cx = 0; cy = 0; cz = 0; rayon = 1; temps = 0; cadence = 1; a: Cycle | null = null; ta = 0; b: Cycle | null = null; tb = 0; poids = 0; graine = Math.random(); suie = 0; charge = 1; teinte = 0; visible = true; fixe = true; echelle = 1; niveau = 0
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
export class Lot {
  ex: Exemplaire[] = []; tranches: Tranche[] = []; ombre: Tranche; private cap = 0; private mo: THREE.RawShaderMaterial; private mv: THREE.RawShaderMaterial; private ms: THREE.RawShaderMaterial; min = 0
  constructor(public piece: Piece, private moteur: Moteur) {
    const defines: Record<string, any> = piece.mouvement ? { OS: 1 } : {}, u = { ...moteur.u, uMin: { value: new THREE.Vector3(...piece.min) }, uEtendue: { value: piece.etendue }, tOs: { value: piece.mouvement }, uGroupes: { value: [new THREE.Vector4(1, 1, 1, 1), new THREE.Vector4(1, 1, 1, 1)] } }
    this.mo = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, defines, uniforms: u, vertexShader: G.PIECE_V, fragmentShader: G.PIECE_F, side: THREE.DoubleSide }); this.mv = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, defines, uniforms: u, vertexShader: G.PIECE_V, fragmentShader: G.VERRE_F, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide }); this.ms = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, defines, uniforms: { ...u, uGigue: { value: new THREE.Vector4() } }, vertexShader: G.OMBRE_V, fragmentShader: G.OMBRE_F, side: THREE.DoubleSide }); this.ombre = null as any
  }
  ajouter(): Exemplaire { const e = new Exemplaire(this); this.ex.push(e); if (this.ex.length > this.cap) this.agrandir(Math.max(4, this.ex.length * 2)); return e }
  retirer(e: Exemplaire) { const i = this.ex.indexOf(e); if (i >= 0) this.ex.splice(i, 1) }
  private tranche(niv: number, cap: number, ombre = false): Tranche {
    const p = this.piece, N = p.niveaux[niv], tampon = new THREE.InstancedInterleavedBuffer(new Float32Array(cap * PAS), PAS, 1); tampon.setUsage(THREE.DynamicDrawUsage)
    const geo = (deb: number, nb: number) => { const g = new THREE.InstancedBufferGeometry(); for (const k in p.attributs) g.setAttribute(k, p.attributs[k]); g.setIndex(p.indices);['iA', 'iB', 'iC', 'iAn0', 'iAn1', 'iVar'].forEach((n, i) => g.setAttribute(n, new THREE.InterleavedBufferAttribute(tampon, 4, i * 4))); g.setDrawRange(deb, nb); g.instanceCount = 0; return g }
    const mesh = (g: THREE.InstancedBufferGeometry, m: THREE.Material) => { const x = new THREE.Mesh(g, m); x.frustumCulled = false; x.matrixAutoUpdate = false; x.matrixWorldAutoUpdate = false; x.visible = false; return x }
    const opaque = N.opaque ? mesh(geo(N.debut, N.opaque), ombre ? this.ms : this.mo) : null, verre = N.verre && !ombre ? mesh(geo(N.debut + N.opaque, N.verre), this.mv) : null; if (opaque) (ombre ? this.moteur.ombres : this.moteur.opaques).add(opaque); if (verre) this.moteur.transparents.add(verre); return { tampon, opaque, verre, n: 0 }
  }
  private agrandir(cap: number) { this.liberer(); this.cap = cap; this.tranches = [0, 1, 2, 3].map(i => this.tranche(i, cap)); this.ombre = this.tranche(Math.min(1, this.piece.niveaux.length - 1), cap, true) }
  liberer() { for (const t of [...this.tranches, this.ombre].filter(Boolean)) for (const m of [t.opaque, t.verre]) if (m) { m.parent?.remove(m); m.geometry.dispose() } }
  private ecrire(t: Tranche, e: Exemplaire) {
    const d = t.tampon.array as Float32Array, o = t.n++ * PAS; d.set(e.m, o); const im = (c: Cycle | null, x: number, k: number, w: number) => { if (!c) { d[k] = 1; d[k + 1] = 1; d[k + 2] = 0; d[k + 3] = w; return } const f = x * c.ips, i = Math.min(c.images - 1, Math.floor(f)); d[k] = 1 + c.debut + i; d[k + 1] = 1 + c.debut + (c.boucle ? (i + 1) % c.images : Math.min(i + 1, c.images - 1)); d[k + 2] = f - Math.floor(f); d[k + 3] = w }; im(e.a, e.ta, o + 12, e.temps); im(e.b, e.tb, o + 16, e.b ? e.poids : 0); d[o + 20] = e.graine; d[o + 21] = e.suie; d[o + 22] = e.charge; d[o + 23] = e.teinte
  }
  private clore(t: Tranche) { const v = t.n > 0; for (const m of [t.opaque, t.verre]) if (m) { m.visible = v; (m.geometry as THREE.InstancedBufferGeometry).instanceCount = t.n } if (v) { t.tampon.clearUpdateRanges(); t.tampon.addUpdateRange(0, t.n * PAS); t.tampon.needsUpdate = true } }
  /** répartit les exemplaires visibles dans les niveaux. k : pixels par radian */
  trier(plans: THREE.Plane[], cam: THREE.Vector3, k: number, loin: number, biais: number) {
    for (const t of this.tranches) t.n = 0; const petit = this.piece.rayon < .3 ? 5 : 2.2
    for (const e of this.ex) { if (!e.visible) continue; let dedans = true; for (let i = 0; i < 6; i++) { const p = plans[i], n = p.normal; if (n.x * e.cx + n.y * e.cy + n.z * e.cz + p.constant < -e.rayon) { dedans = false; break } } if (!dedans) continue; const d = Math.max(.1, Math.hypot(e.cx - cam.x, e.cy - cam.y, e.cz - cam.z) - e.rayon * .7), t = e.rayon * k / d; if (t < petit || d > loin) continue; let niv = t > 330 * biais ? 0 : t > 110 * biais ? 1 : t > 34 * biais ? 2 : 3; niv = Math.max(niv, this.min); e.niveau = niv; this.ecrire(this.tranches[niv], e) }
    for (const t of this.tranches) this.clore(t)
  }
  trierOmbre(L: Source[]) { const t = this.ombre; if (!t) return; t.n = 0; for (const e of this.ex) { if (!e.visible) continue; for (const s of L) { const r = Math.min(s.portee, 13) + e.rayon, x = e.cx - s.pos.x, y = e.cy - s.pos.y, z = e.cz - s.pos.z; if (x * x + y * y + z * z < r * r) { this.ecrire(t, e); break } } } this.clore(t) }
}
export class Magasin {
  lots = new Map<string, Lot>(); biais = 1; loin = 420; private plans = Array.from({ length: 6 }, () => new THREE.Plane()); private fr = new THREE.Frustum()
  constructor(public moteur: Moteur) { moteur.avantRendu.push(m => { const c = m.camera; this.fr.setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse)); this.plans = this.fr.planes; const k = m.H * c.projectionMatrix.elements[5] * .5; for (const l of this.lots.values()) l.trier(this.plans, c.position, k, this.loin, this.biais) }); moteur.avantOmbre.push(L => { for (const l of this.lots.values()) l.trierOmbre(L) }) }
  lot(p: Piece): Lot { let l = this.lots.get(p.nom); if (!l) this.lots.set(p.nom, l = new Lot(p, this.moteur)); return l }
}
