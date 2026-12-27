// Le 0417 : un corps de 178 kg qui marche, court, monte, glisse contre les murs, et la caméra qui le suit.
import * as THREE from 'three'
import type { Exemplaire } from '../rendu/lots'
import type { Collisions } from '../monde/collisions'
import type { Entrees } from '../noyau/entrees'
const HAUT = new THREE.Vector3(0, 1, 0)
export class Joueur {
  pos = new THREE.Vector3(); v = new THREE.Vector3(); cap = 0; lacet = 0; tangage = -.06; au_sol = true; vitesse = 0; premiere = false; recul = 2.7; cadence = 1; marche = 1.35; course = 2.9; bloque = false; geste: string | null = null; pas = 0; surPas: ((course: boolean) => void)[] = []; rayon = .27; hauteur = 1.72; tremble = 0; epaule = .42; oeil = 1.58
  private dist = 2.7; private y = 0; private tmp = new THREE.Vector3(); private haut = new THREE.Vector3(); private cib = new THREE.Vector3(); private incl = 0; private cycle = ''
  constructor(public ex: Exemplaire, private col: Collisions) { }
  aller(x: number, y: number, z: number, cap = 0) { this.pos.set(x, y, z); const s = this.col.sol(x, y + 1.2, z, 6); if (s !== null) this.pos.y = s; this.v.set(0, 0, 0); this.cap = this.lacet = cap; this.y = this.pos.y; this.poserCorps(0) }
  private deplacer(dt: number, e: Entrees) {
    const c = Math.cos(this.lacet), s = Math.sin(this.lacet), a = this.bloque ? 0 : e.avance, b = this.bloque ? 0 : e.cote, X = s * a - c * b, Z = c * a + s * b, veut = Math.min(1, Math.hypot(X, Z)), but = (e.course && a > .1 ? this.course : this.marche) * this.cadence * veut
    if (veut > .05 && !this.geste) { const cible = Math.atan2(X, Z); let d = cible - this.cap; d = Math.atan2(Math.sin(d), Math.cos(d)); const k = Math.min(1, dt * (5.5 - 2 * (this.vitesse / this.course))); this.cap += d * k; this.incl += (d * .22 * this.vitesse / this.course - this.incl) * Math.min(1, dt * 6); if (Math.abs(d) > 1.9) this.vitesse *= 1 - Math.min(1, dt * 7) } else this.incl *= 1 - Math.min(1, dt * 6)
    // 178 kg : on ne part pas et on ne s'arrête pas d'un coup
    const acc = but > this.vitesse ? 3.4 : 6.5; this.vitesse += Math.max(-acc * dt, Math.min(acc * dt, (this.geste ? 0 : but) - this.vitesse)); this.v.x = Math.sin(this.cap) * this.vitesse; this.v.z = Math.cos(this.cap) * this.vitesse; this.v.y = this.au_sol ? -1.5 : Math.max(-22, this.v.y - 9.8 * dt)
    const n = Math.max(1, Math.ceil(Math.hypot(this.v.x, this.v.y, this.v.z) * dt / .14)), av = this.pos.clone(), au_sol = this.au_sol; let sol = false
    for (let i = 0; i < n; i++) { const pas = this.tmp.copy(this.v).multiplyScalar(dt / n); this.pos.add(pas); const p = { n: new THREE.Vector3(0, -1, 0) }, q = this.pos.clone(), d = this.col.pousser(this.pos, this.rayon, this.hauteur, p); if (p.n.y > .55) { sol = true; if (d.y > 0) { this.pos.x = q.x + (this.pos.x - q.x) * (p.n.y > .9 ? 1 : .15); this.pos.z = q.z + (this.pos.z - q.z) * (p.n.y > .9 ? 1 : .15) } } }
    // une bordure de quelques centimètres arrêtait net un corps lent (froid, ou boiteux) : bloqué au sol, on lève le pied
    const voulu = Math.hypot(this.v.x, this.v.z) * dt
    const fait0 = Math.hypot(this.pos.x - av.x, this.pos.z - av.z)
    if (au_sol && voulu > 1e-4 && fait0 < voulu * .6) {
      const h = this.haut.set(av.x + this.v.x * dt, av.y + .2, av.z + this.v.z * dt); this.col.pousser(h, this.rayon, this.hauteur)
      // on ne lève le pied que si cela fait vraiment avancer (un long d'un mur compris)
      if (Math.hypot(h.x - av.x, h.z - av.z) > fait0 + voulu * .3) { const g = this.col.sol(h.x, av.y + .4, h.z, .7); if (g !== null && g - av.y < .2) { this.pos.set(h.x, g, h.z); sol = true } }
    }
    if (!sol && this.au_sol && this.v.y <= 0) { const g = this.col.sol(this.pos.x, this.pos.y + .4, this.pos.z, .82); if (g !== null) { this.pos.y = g; sol = true } } this.au_sol = sol; if (sol) this.v.y = 0
    const fait = Math.hypot(this.pos.x - av.x, this.pos.z - av.z) / Math.max(dt, 1e-4); if (fait < this.vitesse * .55) this.vitesse = Math.max(fait, this.vitesse - 9 * dt); if (this.pos.y < -12) this.aller(av.x, 30, av.z, this.cap)
  }
  private poserCorps(dt: number) {
    const m = Math.sin(this.cap), n = Math.cos(this.cap), i = this.incl, M = new THREE.Matrix4().makeRotationY(this.cap).multiply(new THREE.Matrix4().makeRotationZ(-i * .6)); this.y += (this.pos.y - this.y) * Math.min(1, dt * 16 + (dt ? 0 : 1)); M.setPosition(this.pos.x, this.y, this.pos.z); this.ex.matrice(M); void m; void n
    const v = this.vitesse, C = this.ex.lot.piece.clips, a = (x: string) => C.some(c => c.nom === x), veut = this.geste && a(this.geste) ? this.geste : v > (this.marche + this.course) * .52 * this.cadence && a('course') ? 'course' : v > .12 ? 'marche' : this.cadence < .55 && a('froid') ? 'froid' : 'repos'; if (veut !== this.cycle) { this.ex.jouer(veut, .28); this.cycle = veut } const c = this.ex.a, av = c?.avance || (veut === 'course' ? 2.1 : 1.3), k = veut === 'marche' || veut === 'course' ? v * (c?.duree ?? 1) / av : this.cadence; const t0 = this.ex.ta; this.ex.avancer(dt, k); if (c && (veut === 'marche' || veut === 'course') && dt) { const d = c.duree, p = (x: number) => Math.floor(x / d * 2 + .25); if (p(t0) !== p(this.ex.ta)) { this.pas++; for (const f of this.surPas) f(veut === 'course') } }
  }
  private suivre(dt: number, cam: THREE.PerspectiveCamera, e: Entrees) {
    this.lacet -= e.regardX; this.tangage = THREE.MathUtils.clamp(this.tangage - e.regardY, -1.15, 1.05); if (e.zoom) this.recul = THREE.MathUtils.clamp(this.recul + e.zoom * .35, 1.3, 5.5); if (e.presse('KeyV')) this.premiere = !this.premiere; if (this.vitesse > .4 && !e.regardX && e.cote && !e.verrou) this.lacet -= e.cote * dt * .5
    const cp = Math.cos(this.tangage), av = new THREE.Vector3(Math.sin(this.lacet) * cp, Math.sin(this.tangage), Math.cos(this.lacet) * cp), dr = new THREE.Vector3().crossVectors(av, HAUT).normalize(), tete = this.cib.set(this.pos.x, this.y + this.oeil, this.pos.z), t = this.ex.temps, bal = this.vitesse / this.course
    if (this.premiere) { cam.position.copy(tete).addScaledVector(HAUT, .08 + Math.sin(t * 7.2) * .012 * bal).addScaledVector(av, .16); this.ex.visible = false } else {
      this.ex.visible = true; const ep = this.epaule * Math.min(1, this.dist / 1.6), o = tete.addScaledVector(HAUT, .12), ce = this.col.rayon(o, dr, ep + .2), lat = ce ? Math.max(0, ce.distance - .2) : ep; o.addScaledVector(dr, lat); const ar = av.clone().negate(); let max = this.recul; for (const [x, y] of [[0, 0], [.16, .1], [-.16, .1], [0, -.14]]) { const p = o.clone().addScaledVector(dr, x).addScaledVector(HAUT, y), h = this.col.rayon(p, ar, this.recul + .25); if (h) max = Math.min(max, Math.max(.35, h.distance - .22)) } this.dist += (max - this.dist) * Math.min(1, dt * (max < this.dist ? 22 : 3.2)); cam.position.copy(o).addScaledVector(ar, this.dist); if (this.dist < .75) this.ex.visible = false }
    const s = this.tremble; if (s > 0) { cam.position.x += Math.sin(t * 41) * s * .02; cam.position.y += Math.sin(t * 53 + 1) * s * .025; this.tremble = Math.max(0, s - dt * 1.4) } this.tmp.copy(cam.position).add(av); cam.up.copy(HAUT); cam.lookAt(this.tmp)
  }
  avancer(dt: number, cam: THREE.PerspectiveCamera, e: Entrees, camera = true) { this.deplacer(dt, e); this.poserCorps(dt); if (camera) this.suivre(dt, cam, e) }
}
