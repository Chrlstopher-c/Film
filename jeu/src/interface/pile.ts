// Les ecrans qui prennent la main : pile, navigation au clavier, a la souris, a la manette et au doigt, entrees du jeu coupees puis rendues.
import type { Jeu } from '../noyau/jeu'

export interface Prise { el: HTMLElement; activer?: () => void; /** reglage : -1 ou +1 */ ajuster?: (sens: number) => void }
export interface Ecran { el: HTMLElement; prises: Prise[]; /** prise choisie */ i: number; retour: () => void; /** defilement au lieu de navigation */ defile?: HTMLElement; /** menu de pause : la touche P referme */ pause?: boolean; /** les touches 1 a 9 repondent */ numeros?: boolean; /** codes de touches qui referment aussi */ ferme?: string[] }

export class Pile {
  ecrans: Ecran[] = []; private ne = 0; private rendre = false; private reprendreSouris = false; private lachee = false; private prec: boolean[] = []; private axe = 0; private attente = 0; private hote: HTMLElement
  /** appele quand la souris capturee est perdue sans que l'interface l'ait voulu (touche Echap) */
  perdue: () => void = () => { }
  private surTouche = (e: KeyboardEvent) => this.touche(e)
  private surVerrou = () => { if (document.pointerLockElement === this.jeu.cv) { this.tenait = true; return } if (this.tenait && !this.lachee && !this.ecrans.length) this.perdue(); this.tenait = false; this.lachee = false }
  private tenait = false
  constructor(private jeu: Jeu, hote: HTMLElement) { this.hote = hote; addEventListener('keydown', this.surTouche, true); document.addEventListener('pointerlockchange', this.surVerrou) }
  fermer() { removeEventListener('keydown', this.surTouche, true); document.removeEventListener('pointerlockchange', this.surVerrou) }
  get haut(): Ecran | undefined { return this.ecrans[this.ecrans.length - 1] }

  ouvrir(e: Ecran) {
    if (!this.ecrans.length) {
      this.reprendreSouris = this.reprendreSouris || this.jeu.entrees.verrou; this.rendre = false
      if (this.jeu.entrees.verrou) { this.lachee = true; this.jeu.entrees.liberer() }
      this.jeu.entrees.actif = false
    } else this.haut!.el.classList.add('ih-dessous')
    this.ecrans.push(e); this.hote.appendChild(e.el); this.ne = performance.now(); this.prec = this.boutons(); this.axe = 0
    e.prises.forEach((p, i) => { p.el.addEventListener('pointermove', () => { if (e.i !== i) this.viser(e, i, false) }); p.el.addEventListener('focus', () => this.viser(e, i, false)); if (p.activer) p.el.addEventListener('click', () => this.activer(p)) })
    this.viser(e, e.i, true); this.hote.classList.add('ih-avec-ecran')
  }
  retirer(e: Ecran) {
    const k = this.ecrans.indexOf(e); if (k < 0) return
    this.ecrans.splice(k, 1); e.el.classList.add('ih-parti'); e.el.inert = true; setTimeout(() => e.el.remove(), 260)
    const h = this.haut
    if (h) { h.el.classList.remove('ih-dessous'); this.viser(h, h.i, true); this.ne = performance.now(); this.prec = this.boutons() }
    else {
      this.rendre = true; this.hote.classList.remove('ih-avec-ecran')
      if (this.reprendreSouris) { this.reprendreSouris = false; this.jeu.entrees.capturer() }
    }
  }
  private viser(e: Ecran, i: number, focus: boolean) {
    if (!e.prises.length) return
    e.i = (i + e.prises.length) % e.prises.length
    e.prises.forEach((p, k) => p.el.classList.toggle('ih-vise', k === e.i))
    if (focus) { const el = e.prises[e.i].el; el.focus({ preventScroll: true }); el.scrollIntoView({ block: 'nearest' }) }
  }
  private activer(p: Prise) { if (performance.now() - this.ne > 220) p.activer?.() }
  private agir(quoi: 'haut' | 'bas' | 'gauche' | 'droite' | 'valider' | 'retour') {
    const e = this.haut; if (!e) return
    if (quoi === 'retour') { if (performance.now() - this.ne > 150) e.retour(); return }
    const p = e.prises[e.i]
    if (quoi === 'valider') { if (p) this.activer(p); return }
    const s = quoi === 'haut' || quoi === 'gauche' ? -1 : 1
    if (e.defile && (quoi === 'haut' || quoi === 'bas')) e.defile.scrollBy({ top: s * 90, behavior: 'auto' })
    else if ((quoi === 'gauche' || quoi === 'droite') && p?.ajuster) p.ajuster(s)
    else this.viser(e, e.i + s, true)
  }
  private touche(ev: KeyboardEvent) {
    const e = this.haut; if (!e || accueilOuvert()) return
    const c = ev.code
    if (e.ferme?.includes(c)) { ev.preventDefault(); ev.stopImmediatePropagation(); if (!ev.repeat) this.agir('retour'); return }
    const chiffre = /^(Digit|Numpad)([1-9])$/.exec(c)
    const quoi = c === 'ArrowUp' || c === 'KeyW' || c === 'KeyZ' ? 'haut' : c === 'ArrowDown' || c === 'KeyS' ? 'bas' : c === 'ArrowLeft' || c === 'KeyA' || c === 'KeyQ' ? 'gauche' : c === 'ArrowRight' || c === 'KeyD' ? 'droite' : c === 'Enter' || c === 'NumpadEnter' || c === 'Space' || c === 'KeyE' ? 'valider' : c === 'Escape' || c === 'Backspace' || e.pause && c === 'KeyP' ? 'retour' : null
    // tant qu'un ecran tient la main, ses touches ne vont pas plus loin : Echap ne doit pas aussi passer la sequence
    if (quoi || c === 'Tab') ev.stopImmediatePropagation()
    if (quoi) { ev.preventDefault(); if (!ev.repeat || quoi !== 'valider' && quoi !== 'retour') this.agir(quoi) }
    else if (c === 'Tab') { ev.preventDefault(); this.viser(e, e.i + (ev.shiftKey ? -1 : 1), true) }
    else if (chiffre && !ev.repeat && e.numeros) { const p = e.prises[+chiffre[2] - 1]; if (p) { ev.preventDefault(); this.viser(e, +chiffre[2] - 1, true); this.activer(p) } }
  }
  private boutons(): boolean[] { const m = navigator.getGamepads?.()[0]; return m ? m.buttons.map(b => b.pressed) : [] }
  /** la fermeture du prochain ecran reprendra la souris */
  retenirSouris() { this.reprendreSouris = true }
  /** rend les entrees a la prochaine image */
  liberer() { this.rendre = true }
  /** chaque image : rend les entrees une image apres la fermeture, puis lit la manette */
  avancer(temps: number) {
    // on jette les appuis de cette image : la touche qui ferme un ecran ne doit pas agir dans le monde
    if (this.rendre && !this.ecrans.length) { this.rendre = false; this.jeu.entrees.fin(); this.jeu.entrees.actif = true }
    if (!this.ecrans.length) return
    this.jeu.entrees.actif = false
    const m = navigator.getGamepads?.()[0]; if (!m) return
    const b = this.boutons(), neuf = (i: number) => b[i] && !this.prec[i]
    if (neuf(0)) this.agir('valider'); else if (neuf(1) || neuf(9) && this.haut?.pause) this.agir('retour'); else if (neuf(12)) this.agir('haut'); else if (neuf(13)) this.agir('bas'); else if (neuf(14)) this.agir('gauche'); else if (neuf(15)) this.agir('droite')
    this.prec = b
    const x = m.axes[0] ?? 0, y = m.axes[1] ?? 0, d = y < -.55 ? 1 : y > .55 ? 2 : x < -.55 ? 3 : x > .55 ? 4 : 0
    this.attente -= temps
    if (d && (d !== this.axe || this.attente <= 0)) { this.attente = d !== this.axe ? .42 : .16; this.agir((['haut', 'bas', 'gauche', 'droite'] as const)[d - 1]) }
    this.axe = d
  }
}
const accueilOuvert = () => !!(globalThis as any).__hfAccueil?.ouvert

export const creer = <K extends keyof HTMLElementTagNameMap>(balise: K, classe = '', texte = ''): HTMLElementTagNameMap[K] => { const e = document.createElement(balise); if (classe) e.className = classe; if (texte) e.textContent = texte; return e }
