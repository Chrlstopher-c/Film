// Ce que les gestes partagent : se placer, tenir le corps, jouer un cycle, parler à l'interface.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Pose } from '../monde/chargeur'
import type { CorpsJoueur } from './lois.ts'

/** une action en cours ; avancer rend vrai quand elle est finie */
export interface Action { nom: string; avancer(dt: number): boolean; annuler?(): void }

export class Gestes {
  jeu: Jeu; corps: CorpsJoueur
  private bloque: boolean | null = null
  private route: { de: THREE.Vector3; a: THREE.Vector3; cap0: number; dcap: number; t: number } | null = null
  private texte = ''
  private relache = true; private pousse = 0
  private vue: number | null = null
  constructor(jeu: Jeu, corps: CorpsJoueur) { this.jeu = jeu; this.corps = corps }

  /** 0,25 à 1 : un corps froid fait ses gestes plus lentement */
  get allure() { return Math.max(0.25, this.corps.cadence) }
  avis(texte: string, genre: 'info' | 'dette' | 'gain' | 'danger' = 'info') { this.jeu.bus.dire('avis', { texte, genre }) }
  invite(texte: string | null, touche = 'E') { const t = texte ?? ''; if (t === this.texte) return; this.texte = t; this.jeu.services.ihm?.invite(texte, touche) }
  son(nom: string, p?: THREE.Vector3 | null, volume = 1) { this.jeu.services.son?.jouer(nom, p ?? this.jeu.joueur.pos, volume) }
  bouffee(p: THREE.Vector3, genre: string, force = 1, d?: THREE.Vector3) { this.jeu.services.particules?.bouffee(p, genre, force, d) }
  private marche() { const e = this.jeu.entrees; return Math.abs(e.avance) + Math.abs(e.cote) > 0.3 }
  /** le joueur veut partir : un nouvel appui, ou une poussée d'une seconde ; on arrive souvent au geste en marchant */
  veutPartir() { return this.marche() && (this.relache || this.pousse > 1) }
  /** la touche d'action, clavier, manette ou doigt */
  appui() { return this.jeu.entrees.presse('KeyE') }
  tenu() { return this.jeu.entrees.tenu('KeyE') }

  tenir(oui: boolean) {
    const j = this.jeu.joueur
    if (oui) { if (this.bloque === null) { this.bloque = j.bloque; this.relache = false; this.pousse = 0 } j.bloque = true; j.vitesse = 0 }
    else if (this.bloque !== null) { j.bloque = this.bloque; this.bloque = null }
  }
  /** premier cycle que la pièce du joueur possède ; sans cycle, le corps reste debout */
  geste(...noms: string[]) { const j = this.jeu.joueur, c = j.ex.lot.piece.clips; j.geste = noms.find(n => c.some(k => k.nom === n)) ?? null }
  animer(pose: Pose | undefined, ...noms: string[]) { if (!pose) return; const n = noms.find(x => pose.piece.clips.some(k => k.nom === x)); if (n) pose.ex.jouer(n) }

  /** tourne la caméra vers le geste, tant que le joueur ne la prend pas en main */
  montrer(lacet: number) { this.vue = lacet }
  /** va se mettre à sa place en une demi-seconde */
  placer(pos: THREE.Vector3, cap: number) {
    const j = this.jeu.joueur, d = Math.atan2(Math.sin(cap - j.cap), Math.cos(cap - j.cap))
    this.route = { de: j.pos.clone(), a: pos.clone(), cap0: j.cap, dcap: d, t: 0 }
  }
  avancer(dt: number) {
    if (!this.marche()) { this.relache = true; this.pousse = 0 } else this.pousse += dt
    if (this.vue !== null) {
      const j = this.jeu.joueur, e = Math.atan2(Math.sin(this.vue - j.lacet), Math.cos(this.vue - j.lacet))
      if (this.jeu.entrees.regardX || Math.abs(e) < 0.01) this.vue = null; else j.lacet += e * Math.min(1, dt * 3)
    }
    const r = this.route; if (!r) return
    r.t = Math.min(1, r.t + dt / 0.5); const k = r.t * r.t * (3 - 2 * r.t), j = this.jeu.joueur
    j.pos.x = r.de.x + (r.a.x - r.de.x) * k; j.pos.z = r.de.z + (r.a.z - r.de.z) * k; j.cap = r.cap0 + r.dcap * k
    if (r.t >= 1) this.route = null
  }
  /** rend au corps sa liberté après n'importe quel geste */
  lacher() {
    const j = this.jeu.joueur, a = this.corps.agit
    this.route = null; this.vue = null; this.tenir(false); j.geste = null; j.oeil = 1.58; a.effort = null; a.service = false; this.invite(null)
  }
}
