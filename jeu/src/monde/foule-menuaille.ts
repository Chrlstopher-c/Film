// La menuaille et les petits services : rats, scarabees, pigeons, balayeuse, allumeur, phalenes. Le reparateur releve du module « ecosysteme ».
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Source } from '../rendu/moteur'
import type { Exemplaire } from '../rendu/lots'
import type { Piece } from '../rendu/piece'
import type { FouleVivante } from './foule.ts'
import { cable } from './foule-doublures.ts'

/** hauteur du cable sans fin : la coupelle, 1,35 m dessous, arrive a la lanterne */
const CABLE = 8.85
export const BETES = { /** reglable en jeu : reglerRats(n), message « reglage » ou ?rats=n */ rats: 14, ratsLegers: 8, ratsMax: 60, scarabees: 8, pigeons: 7, phalenes: 10, /** la menuaille en plus selon la qualité ; en légère rien ne change */ plus: { haute: { rats: 12, scarabees: 8, pigeons: 7, phalenes: 8 }, moyenne: { rats: 5, scarabees: 3, pigeons: 3, phalenes: 3 } } as Record<string, { rats: number; scarabees: number; pigeons: number; phalenes: number }>, /** au-dela, la bete est deplacee ou laissee immobile (m) */ portee: 32 }
/** taille du volume de secours quand la piece manque */
const SECOURS: Record<string, number> = { rat_de_laiton: .045, scarabee_riveur: .03, pigeon_telegraphe: .17, allumeur: .4, phalene: .02, balayeuse: 1 }

class Bete {
  x = 0; y = -50; z = 0; cap = 0; ux = 1; uz = 0; nx = 0; nz = 0; t = 0; tVoir = 0; etat = 0; s = 0; d = 1; vivante = false; cycle = ''
  de = new THREE.Vector3(); vers = new THREE.Vector3()
  constructor(public ex: Exemplaire, public p: Piece, public taille: number) { }
  jouer(nom: string) { if (nom === this.cycle) return; this.cycle = nom; this.ex.jouer(this.p.clips.some(c => c.nom === nom) ? nom : 'repos', .2) }
  /** avance l'animation, les pattes accordees a la vitesse v */
  animer(dt: number, v = 0) { const c = this.ex.a; this.ex.avancer(dt, this.cycle === 'marche' && c?.avance && v ? v * c.duree / (c.avance * this.taille) : 1) }
  placer() { this.ex.visible = this.vivante; if (this.vivante) this.ex.placer(this.x, this.y, this.z, this.cap, this.taille) }
}

export class Menuaille {
  private rats: Bete[] = []; private murs: Bete[] = []; private pigeons: Bete[] = []; private phalenes: Bete[] = []
  private balayeuse: Bete; private allumeur: Bete; private gabarit = { x: 0, y: 0, z: 0, r: 2.1 }
  private perchoirs: THREE.Vector3[] = []; private haltes: number[] = []; private rang = 0; private sens = 1; private lueurs: Source[] = []; private tLueurs = 0; private choix: THREE.Vector3[] = []
  private o = new THREE.Vector3(); private dir = new THREE.Vector3(); private germe = 417
  /** boucle de la balayeuse sur la rue des Rivets */
  private tour = [[-62, -28.5], [62, -28.5], [62, -26.7], [-62, -26.7]]

  constructor(private jeu: Jeu, private foule: FouleVivante) {
    const plus = BETES.plus[jeu.r.qualite] ?? { rats: 0, scarabees: 0, pigeons: 0, phalenes: 0 }
    let n = jeu.r.qualite === 'legere' ? BETES.ratsLegers : BETES.rats + plus.rats
    const voulu = typeof location === 'undefined' ? null : new URLSearchParams(location.search).get('rats')
    if (voulu !== null && Number.isFinite(+voulu)) n = +voulu
    this.reglerRats(n)
    for (let i = 0; i < BETES.scarabees + plus.scarabees; i++) { const b = this.bete('scarabee_riveur'); b.etat = 10; this.murs.push(b) }
    for (const o of jeu.monde.poses) {
      if (o.p.p === 'reverbere') this.perchoirs.push(new THREE.Vector3(o.p.x, o.p.y + 5.05, o.p.z))
      if (o.p.p === 'lanterne_cable') { this.perchoirs.push(new THREE.Vector3(o.p.x, o.p.y + .06, o.p.z)); if (Math.abs(o.p.z + 27.6) < .5) this.haltes.push(o.p.x) }
    }
    const j = jeu.joueur.pos, pres = [...this.perchoirs].sort((a, b) => a.distanceTo(j) - b.distanceTo(j))
    for (let i = 0; i < BETES.pigeons + plus.pigeons && pres.length; i++) { const b = this.bete('pigeon_telegraphe'); const q = pres[(i * 2) % pres.length]; b.x = q.x; b.y = q.y; b.z = q.z; b.cap = this.alea() * 6.28; b.vivante = true; b.t = 1 + this.alea() * 12; b.jouer('repos'); this.pigeons.push(b) }
    for (let i = 0; i < BETES.phalenes + plus.phalenes; i++) { const b = this.bete('phalene'); b.jouer('marche'); b.s = this.alea() * 6.28; b.d = .25 + this.alea() * .5; this.phalenes.push(b) }
    this.balayeuse = this.bete('balayeuse'); const q = this.balayeuse; q.vivante = true; q.x = -26; q.y = 0; q.z = this.tour[0][1]; q.etat = 1; this.gabarit.x = q.x; this.gabarit.z = q.z; foule.obstacles.push(this.gabarit)
    this.allumeur = this.bete('allumeur'); const a = this.allumeur
    this.haltes.sort((u, v) => u - v)
    if (this.haltes.length > 1) {
      // il part de la lanterne la plus proche du joueur ; son cable court au-dessus de la rangee
      for (let i = 1; i < this.haltes.length; i++) if (Math.abs(this.haltes[i] - j.x) < Math.abs(this.haltes[this.rang] - j.x)) this.rang = i
      a.vivante = true; a.x = this.haltes[this.rang]; a.y = CABLE; a.z = -27.6; a.t = 6
      const premier = this.haltes[0] - 3, dernier = this.haltes[this.haltes.length - 1] + 3
      const fil = jeu.magasin.lot(cable(dernier - premier)).ajouter(); fil.fixe = true; fil.placer((premier + dernier) / 2, CABLE, -27.6, 0, 1)
    }
  }

  /** nombre de rats de laiton visibles autour du joueur ; ceux en trop sont ranges et ne coutent plus rien */
  reglerRats(n: number) {
    this.nombreRats = Math.max(0, Math.min(BETES.ratsMax, Math.round(n) || 0))
    while (this.rats.length < this.nombreRats) this.rats.push(this.bete('rat_de_laiton'))
    for (let i = this.nombreRats; i < this.rats.length; i++) { this.rats[i].vivante = false; this.rats[i].ex.visible = false }
  }
  nombreRats = 0

  private alea() { return (this.germe = (this.germe * 48271) % 2147483647) / 2147483647 }
  private bete(nom: string): Bete {
    let p = this.jeu.monde.pieces.get(nom)!
    const ex = this.jeu.magasin.lot(p).ajouter(), b = new Bete(ex, p, this.jeu.monde.absentes.includes(nom) && !p.fiche.doublure ? SECOURS[nom] : .94 + .12 * this.alea())
    ex.fixe = false; ex.graine = this.alea(); ex.suie = .1 + .4 * this.alea(); ex.visible = false
    return b
  }

  avancer(dt: number) {
    if (dt <= 0) return
    const j = this.jeu.joueur.pos, cam = this.jeu.moteur.camera.position
    for (let i = 0; i < this.nombreRats; i++) this.longer(this.rats[i], dt, j)
    for (let i = 0; i < this.murs.length; i++) this.longer(this.murs[i], dt, j)
    for (let i = 0; i < this.pigeons.length; i++) this.voler(this.pigeons[i], dt, j, cam)
    this.papillonner(dt, j)
    this.balayer(dt, j)
    this.allumer(dt, cam)
  }

  /** cherche un mur autour d'un point et pose la bete a son pied */
  private naitre(b: Bete, j: THREE.Vector3, pres: boolean) {
    const col = this.jeu.monde.collisions, a = this.alea() * 6.28, r = (pres ? 3 : 11) + this.alea() * 14, x = j.x + Math.cos(a) * r, z = j.z + Math.sin(a) * r
    const y = col.sol(x, j.y + 1.3, z, 3)
    if (y === null) return false
    let d = 6, nx = 0, nz = 0
    for (let k = 0; k < 4; k++) { const dx = [1, -1, 0, 0][k], dz = [0, 0, 1, -1][k], h = col.rayon(this.o.set(x, y + .06, z), this.dir.set(dx, 0, dz), d); if (h) { d = h.distance; nx = dx; nz = dz } }
    if (d >= 6 || d < .15) return false
    // nx, nz : vers le mur ; ux, uz : le long du mur
    b.nx = nx; b.nz = nz; b.x = x + nx * (d - .11); b.z = z + nz * (d - .11); b.y = y; const s = this.alea() < .5 ? 1 : -1; b.ux = nz * s; b.uz = -nx * s; b.vivante = true; b.t = this.alea() * 3; b.tVoir = 0; b.s = 0; b.cap = Math.atan2(b.ux, b.uz)
    return true
  }
  private longer(b: Bete, dt: number, j: THREE.Vector3) {
    const scarabee = b.etat >= 10
    if (!b.vivante || Math.abs(b.x - j.x) + Math.abs(b.z - j.z) > BETES.portee + 8 || Math.abs(b.y - j.y) > 6) {
      b.tVoir -= dt
      if (b.tVoir > 0) return
      b.tVoir = .4 + this.alea()
      const premiere = !b.vivante; b.vivante = false; this.naitre(b, j, premiere); b.placer()
      return
    }
    const dx = b.x - j.x, dz = b.z - j.z, peur = dx * dx + dz * dz < 4.8
    b.t -= dt
    if (peur && !scarabee) { if (b.ux * dx + b.uz * dz < 0 && b.s <= 0) { b.ux = -b.ux; b.uz = -b.uz; b.s = 1.2 } b.etat = 0; b.t = Math.max(b.t, .8) }
    b.s -= dt
    if (b.t <= 0) {
      const u = this.alea(), e = u < (scarabee ? .25 : .65) ? 0 : u < (scarabee ? .35 : .82) ? 1 : 2
      b.etat = e + (scarabee ? 10 : 0); b.t = e === 0 ? 1.5 + this.alea() * 4 : 1 + this.alea() * (scarabee ? 6 : 3)
    }
    const e = b.etat % 10
    if (e === 0) {
      const v = scarabee ? .14 : peur ? 1.5 : .66
      b.x += b.ux * v * dt; b.z += b.uz * v * dt
      b.tVoir -= dt
      if (b.tVoir <= 0) {
        b.tVoir = .3
        const col = this.jeu.monde.collisions, devant = col.rayon(this.o.set(b.x, b.y + .06, b.z), this.dir.set(b.ux, 0, b.uz), .45), mur = col.rayon(this.o.set(b.x + b.ux * .3, b.y + .06, b.z + b.uz * .3), this.dir.set(b.nx, 0, b.nz), .5)
        // obstacle devant ou mur qui finit : demi-tour
        if (devant || !mur) { b.ux = -b.ux; b.uz = -b.uz }
        b.y = col.sol(b.x, b.y + .4, b.z, 1) ?? b.y
      }
      b.cap = Math.atan2(b.ux, b.uz); b.jouer('marche'); b.placer(); b.animer(dt, v)
    } else { b.jouer(e === 2 ? 'travail' : 'repos'); b.placer(); b.animer(dt) }
  }

  private voler(b: Bete, dt: number, j: THREE.Vector3, cam: THREE.Vector3) {
    if (b.etat === 0) {
      b.t -= dt
      if (b.t <= 0) {
        // vers un autre perchoir, de preference autour du joueur
        const P = this.choix; P.length = 0
        for (const q of this.perchoirs) { const d = Math.hypot(q.x - b.x, q.z - b.z); if (d > 6 && d < 34 && Math.hypot(q.x - j.x, q.z - j.z) < 36) P.push(q) }
        const loin = Math.hypot(b.x - j.x, b.z - j.z) > 45
        const q = P.length ? P[Math.floor(this.alea() * P.length)] : loin ? this.perchoirs.reduce((m, q) => Math.abs(q.distanceTo(j) - 18) < Math.abs(m.distanceTo(j) - 18) ? q : m) : null
        if (!q) { b.t = 3; return }
        b.de.set(b.x, b.y, b.z); b.vers.copy(q); b.d = Math.max(.5, b.de.distanceTo(q) / 5.5); b.s = 0; b.etat = 1; b.jouer('marche'); b.cap = Math.atan2(q.x - b.x, q.z - b.z)
      }
    } else {
      b.s = Math.min(1, b.s + dt / b.d)
      const k = b.s, bosse = Math.sin(Math.PI * k) * (.8 + b.d * .45)
      b.x = b.de.x + (b.vers.x - b.de.x) * k; b.y = b.de.y + (b.vers.y - b.de.y) * k + bosse; b.z = b.de.z + (b.vers.z - b.de.z) * k
      if (k >= 1) { b.etat = 0; b.t = 4 + this.alea() * 14; b.jouer('repos') }
    }
    if (Math.abs(b.x - cam.x) + Math.abs(b.z - cam.z) < 90) { b.placer(); b.animer(dt) }
  }

  /** les phalenes tournent autour des lampes allumees les plus proches */
  private papillonner(dt: number, j: THREE.Vector3) {
    this.tLueurs -= dt
    if (this.tLueurs <= 0) {
      this.tLueurs = 2
      this.lueurs = this.jeu.moteur.sources.filter(s => !s.dynamique && s.groupe === 'rue' && Math.abs(s.pos.x - j.x) + Math.abs(s.pos.z - j.z) < 30 && Math.abs(s.pos.y - j.y) < 9).sort((a, b) => a.pos.distanceToSquared(j) - b.pos.distanceToSquared(j)).slice(0, 3)
    }
    for (let i = 0; i < this.phalenes.length; i++) {
      const b = this.phalenes[i], s = this.lueurs[i % 3]
      b.vivante = !!s && s.niveau > .2
      if (b.vivante) {
        b.s += dt * (1.6 + (i % 4) * .5)
        const r = b.d * (1 + .35 * Math.sin(b.s * 2.3 + i))
        b.x = s.pos.x + Math.cos(b.s) * r; b.z = s.pos.z + Math.sin(b.s) * r; b.y = s.pos.y - .2 + .25 * Math.sin(b.s * 1.7 + i * 2); b.cap = -b.s
        b.animer(dt)
      }
      b.placer()
    }
  }

  private balayer(dt: number, j: THREE.Vector3) {
    const b = this.balayeuse, q = this.tour[b.etat], dx = q[0] - b.x, dz = q[1] - b.z, d = Math.hypot(dx, dz), veut = Math.atan2(dx, dz)
    const ec = Math.atan2(Math.sin(veut - b.cap), Math.cos(veut - b.cap))
    b.cap += Math.max(-1.2 * dt, Math.min(1.2 * dt, ec))
    // elle attend que le passage soit libre
    const jx = j.x - b.x, jz = j.z - b.z, devant = jx * Math.sin(b.cap) + jz * Math.cos(b.cap), cote = jx * Math.cos(b.cap) - jz * Math.sin(b.cap), gene = devant > 0 && devant < 3.2 && Math.abs(cote) < 1.3 && Math.abs(j.y) < 2
    const v = gene || Math.abs(ec) > 1 ? 0 : .7
    if (d < .5) b.etat = (b.etat + 1) % this.tour.length
    else { b.x += Math.sin(b.cap) * v * dt; b.z += Math.cos(b.cap) * v * dt }
    b.jouer(gene ? 'repos' : b.p.clips.some(c => c.nom === 'travail') && !b.p.clips.some(c => c.nom === 'marche') ? 'travail' : 'marche')
    this.gabarit.x = b.x; this.gabarit.z = b.z
    b.placer(); b.animer(dt, v || .001)
  }

  /** l'allumeur suit son cable, serre sa poulie devant chaque lanterne et tourne le robinet */
  private allumer(dt: number, cam: THREE.Vector3) {
    const b = this.allumeur
    if (!b.vivante) return
    if (b.t > 0) { b.t -= dt; b.jouer('travail') }
    else {
      const dx = this.haltes[this.rang] - b.x, pas = Math.min(Math.abs(dx), .8 * dt)
      b.x += Math.sign(dx) * pas; b.cap = dx > 0 ? Math.PI / 2 : -Math.PI / 2; b.jouer('marche')
      if (Math.abs(dx) - pas < .01) {
        // au bout du cable, il repart dans l'autre sens
        if (!this.haltes[this.rang + this.sens]) this.sens = -this.sens
        if (Math.abs(dx) < .01) this.rang += this.sens; else b.t = 9
      }
    }
    if (Math.abs(b.x - cam.x) + Math.abs(b.z - cam.z) < 90) { b.placer(); b.animer(dt) }
  }
}
