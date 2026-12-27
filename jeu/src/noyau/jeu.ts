// Le jeu : assemble moteur, monde, temps, joueur et modules, et fait tourner la boucle.
import * as THREE from 'three'
import { Moteur, chargerEnv } from '../rendu/moteur'
import { Magasin } from '../rendu/lots'
import { chargerTextures } from '../rendu/matieres'
import { Monde, plan } from '../monde/chargeur'
import { Joueur } from '../joueur/joueur'
import { Bus } from './bus'
import { Entrees } from './entrees'
import { Jour } from './jour'
import { chargerImage } from './image'
import type { Carte } from './carte'
import type { Resolution } from './resolution'
import type { Chrono } from './chrono'
import type { Services } from './services'
export interface Module { nom: string; /** appelé à chaque image, dt en secondes réelles, 0 en pause */ avancer?(dt: number): void; fermer?(): void }
export interface Reglages { qualite: string; base: string; taille: number; auto: boolean }
export class Jeu {
  bus = new Bus(); services: Services = {}; moteur: Moteur; magasin: Magasin; monde: Monde; jour = new Jour(); entrees: Entrees; joueur: Joueur = undefined as any; modules: Module[] = []; pause = false; temps = 0; ips = 60; /** une séquence tient la caméra */ cameraTenue = false; /** secondes de jeu par seconde réelle : une journée dure 48 minutes */ allure = 30; minuterie = true
  /** réglages d'image ; la carte, la résolution dynamique et le chrono GPU sont posés par l'entrée du jeu */ image = chargerImage(); carte: Carte | null = null; resolution: Resolution | null = null; chrono: Chrono | null = null
  constructor(public cv: HTMLCanvasElement, public r: Reglages) { this.moteur = new Moteur(cv, r.qualite); this.magasin = new Magasin(this.moteur); this.magasin.biais = r.qualite === 'haute' || r.qualite === 'ultra' ? 1 : r.qualite === 'moyenne' ? 1.5 : 2.4; this.monde = new Monde(this.moteur, this.magasin, r.base); this.entrees = new Entrees(cv); this.moteur.u.uMouille.value = .55 }
  async charger(suivi: (x: number, quoi: string) => void) {
    const m = this.moteur; await Promise.all([chargerEnv(this.r.base + 'textures/env.webp').then(t => { m.u.tEnv.value = t }).catch(() => console.warn('env absent')), chargerTextures(this.r.base + 'textures', this.r.taille, this.r.auto ? 2 : 8).then(t => { m.u.tCoul.value = t.coul; m.u.tNorm.value = t.norm; m.u.uTextures.value = 1 }).catch(e => console.warn(String(e))), this.monde.charger((x, q) => suivi(x * .95, q))])
    m.obstacle = (o, d, max) => this.monde.collisions.rayon(o, d, max)?.distance ?? null
    const p = await this.monde.piece('anselme'), ex = this.magasin.lot(p).ajouter(); ex.fixe = false; this.joueur = new Joueur(ex, this.monde.collisions); const j = plan.joueur; this.joueur.aller(j.x, j.y, j.z, j.cap); suivi(1, '')
  }
  brancher(m: Module) { this.modules.push(m) }
  tailler(l: number, h: number, dpr = 1) { this.moteur.dimension(Math.round(l * dpr), Math.round(h * dpr)) }
  /** avance le monde sans dessiner */
  avancer(dt: number) {
    const e = this.entrees, d = this.pause ? 0 : dt; e.lire(); this.temps += d; if (this.minuterie) this.jour.heure = (this.jour.heure + d * this.allure / 3600) % 24; this.jour.appliquer(this.moteur, d, this.temps); this.monde.courant = this.jour.lampes; this.monde.foyers = this.jour.foyers
    if (this.joueur && !this.pause) this.joueur.avancer(d, this.moteur.camera, e, !this.cameraTenue); this.monde.avancer(d, this.moteur.camera.position); for (const m of this.modules) try { m.avancer?.(d) } catch (x) { console.error(m.nom, x) } e.fin()
  }
  dessiner(dt: number) { this.moteur.rendre(this.pause ? 0 : dt) }
  private t0 = 0
  lancer() { this.t0 = performance.now(); let echeance = 0; const b = (t: number) => {
    // limite d'images par seconde : on laisse passer les rafraîchissements de l'écran en trop
    const limite = this.image.limite; if (limite) { if (t < echeance - 1) { requestAnimationFrame(b); return } echeance += 1000 / limite; if (echeance < t) echeance = t + 1000 / limite }
    const dt = Math.max(0, Math.min(.1, (t - this.t0) / 1000)); const reel = (t - this.t0) / 1000; this.t0 = t; if (reel > .001 && reel < 5) this.ips += (1 / reel - this.ips) * Math.min(1, Math.max(.05, reel)); this.avancer(Math.min(dt, .05)); this.dessiner(dt); requestAnimationFrame(b) }; requestAnimationFrame(b) }
  /** place la caméra à la main (séquences, captures) */
  viser(p: number[], c: number[], fov = 50) { const k = this.moteur.camera; k.position.set(p[0], p[1], p[2]); k.up.set(0, 1, 0); k.lookAt(new THREE.Vector3(c[0], c[1], c[2])); if (k.fov !== fov) { k.fov = fov; k.updateProjectionMatrix() } }
}
