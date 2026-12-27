// Doigts : le manche et le regard sont lus par les entrees du coeur ; ici on les montre et on ajoute les boutons.
import type { Jeu } from '../noyau/jeu'
import { creer } from './pile'

export class Tactile {
  el = creer('div', 'ih-tactile'); agir: HTMLButtonElement; court = false
  private manche = creer('div', 'ih-manche'); private boule = creer('div', 'ih-boule'); private id = -1; private x = 0; private y = 0
  private bas = (e: PointerEvent) => { if (e.pointerType === 'mouse' || this.id >= 0 || e.clientX >= this.jeu.cv.clientWidth * .42 || !this.jeu.entrees.actif) return; this.id = e.pointerId; this.x = e.clientX; this.y = e.clientY; this.manche.style.left = this.x + 'px'; this.manche.style.top = this.y + 'px'; this.boule.style.transform = ''; this.manche.classList.add('ih-tenu') }
  private bouge = (e: PointerEvent) => { if (e.pointerId !== this.id) return; const r = 54, dx = e.clientX - this.x, dy = e.clientY - this.y, l = Math.max(1, Math.hypot(dx, dy) / r); this.boule.style.transform = `translate(${dx / l}px,${dy / l}px)` }
  private haut = (e: PointerEvent) => { if (e.pointerId === this.id) { this.id = -1; this.manche.classList.remove('ih-tenu') } }
  constructor(private jeu: Jeu, arret: () => void) {
    this.manche.append(this.boule)
    const bouton = (texte: string, classe: string, f: () => void) => { const b = creer('button', 'ih-poussoir ' + classe, texte); b.type = 'button'; b.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); f() }); this.el.append(b); return b }
    // tenu tant que le doigt reste : la pelle et la vanne se manient comme au clavier
    this.agir = bouton('Agir', 'ih-agir', () => jeu.entrees.maintenir('KeyE', true))
    for (const fin of ['pointerup', 'pointercancel', 'lostpointercapture']) this.agir.addEventListener(fin, () => jeu.entrees.maintenir('KeyE', false))
    const courir = bouton('Courir', 'ih-courir', () => { this.court = !this.court; courir.setAttribute('aria-pressed', String(this.court)) })
    courir.setAttribute('aria-pressed', 'false')
    bouton('Vue', 'ih-vue', () => jeu.entrees.appuyer('KeyV'))
    bouton('Arrêt', 'ih-arret', arret)
    this.el.append(this.manche)
    jeu.cv.addEventListener('pointerdown', this.bas); jeu.cv.addEventListener('pointermove', this.bouge); jeu.cv.addEventListener('pointerup', this.haut); jeu.cv.addEventListener('pointercancel', this.haut)
  }
  fermer() { const c = this.jeu.cv; c.removeEventListener('pointerdown', this.bas); c.removeEventListener('pointermove', this.bouge); c.removeEventListener('pointerup', this.haut); c.removeEventListener('pointercancel', this.haut); this.el.remove() }
}
