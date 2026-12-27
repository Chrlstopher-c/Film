// Clavier, souris, manette, doigts : une seule lecture par image, des intentions plutôt que des touches.
export class Entrees {
  avance = 0; cote = 0; regardX = 0; regardY = 0; course = false; private touches = new Set<string>(); private presses = new Set<string>(); private dx = 0; private dy = 0; zoom = 0; tactile = false; actif = true; sensibilite = 1; verrou = false; private manche: { id: number; x: number; y: number; dx: number; dy: number } | null = null; private regard: { id: number; x: number; y: number } | null = null; private manettePrec: boolean[] = []
  /** tenues par un bouton à l'écran, et par la manette : à part du clavier, pour que l'un ne relâche pas l'autre */ private doigts = new Set<string>(); private manette = new Set<string>()
  inverseY = false; /** bascule « courir toujours » */ courseMaintenue = false
  constructor(private el: HTMLElement) {
    addEventListener('keydown', e => { if (!this.actif || (e.target as HTMLElement)?.tagName === 'INPUT') return; if (!e.repeat) this.presses.add(e.code); this.touches.add(e.code); if (['Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Tab'].includes(e.code)) e.preventDefault() }); addEventListener('keyup', e => this.touches.delete(e.code)); addEventListener('blur', () => { this.touches.clear(); this.doigts.clear() })
    document.addEventListener('pointerlockchange', () => { this.verrou = document.pointerLockElement === this.el }); document.addEventListener('mousemove', e => { if (this.verrou) { this.dx += e.movementX; this.dy += e.movementY } }); el.addEventListener('wheel', e => { this.zoom += Math.sign(e.deltaY); e.preventDefault() }, { passive: false }); el.addEventListener('contextmenu', e => e.preventDefault())
    el.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse') { if (this.verrou) this.presses.add(e.button === 0 ? 'Souris0' : 'Souris2'); return } this.tactile = true; el.setPointerCapture(e.pointerId); if (e.clientX < el.clientWidth * .42 && !this.manche) this.manche = { id: e.pointerId, x: e.clientX, y: e.clientY, dx: 0, dy: 0 }; else if (!this.regard) this.regard = { id: e.pointerId, x: e.clientX, y: e.clientY } })
    el.addEventListener('pointermove', e => { if (this.manche?.id === e.pointerId) { const r = 54, x = e.clientX - this.manche.x, y = e.clientY - this.manche.y, l = Math.max(1, Math.hypot(x, y) / r); this.manche.dx = x / r / l; this.manche.dy = y / r / l } else if (this.regard?.id === e.pointerId) { this.dx += (e.clientX - this.regard.x) * 2.2; this.dy += (e.clientY - this.regard.y) * 2.2; this.regard.x = e.clientX; this.regard.y = e.clientY } }); const fin = (e: PointerEvent) => { if (this.manche?.id === e.pointerId) this.manche = null; if (this.regard?.id === e.pointerId) this.regard = null }; el.addEventListener('pointerup', fin); el.addEventListener('pointercancel', fin)
  }
  /** capture la souris : à appeler dans un clic */
  capturer() { if (!this.tactile) (this.el.requestPointerLock?.() as any)?.catch?.(() => { }) }
  liberer() { if (this.verrou) document.exitPointerLock() }
  /** touche enfoncée pendant cette image (une seule fois par appui) */
  presse(...c: string[]) { return this.actif && c.some(x => this.presses.has(x)) }
  tenu(...c: string[]) { return this.actif && c.some(x => this.touches.has(x) || this.doigts.has(x) || this.manette.has(x)) }
  /** un bouton à l'écran qu'on enfonce puis qu'on relâche */
  maintenir(c: string, oui: boolean) { if (!oui) this.doigts.delete(c); else if (!this.doigts.has(c)) { this.doigts.add(c); this.presses.add(c) } }
  /** simule un appui, pour les boutons tactiles */
  appuyer(c: string) { this.presses.add(c) }
  lire() {
    const t = (...c: string[]) => this.tenu(...c) ? 1 : 0; this.avance = t('KeyW', 'KeyZ', 'ArrowUp') - t('KeyS', 'ArrowDown'); this.cote = t('KeyD', 'ArrowRight') - t('KeyA', 'KeyQ', 'ArrowLeft'); this.course = this.tenu('ShiftLeft', 'ShiftRight'); if (this.manche) { this.cote = this.manche.dx; this.avance = -this.manche.dy; this.course = Math.hypot(this.cote, this.avance) > .97 }
    this.regardX = this.dx * .0021 * this.sensibilite; this.regardY = this.dy * .0021 * this.sensibilite; this.dx = this.dy = 0
    const m = navigator.getGamepads?.()[0]; if (m) { const z = (v: number) => Math.abs(v) < .16 ? 0 : v; if (z(m.axes[0]) || z(m.axes[1])) { this.cote = z(m.axes[0]); this.avance = -z(m.axes[1]) } this.regardX += z(m.axes[2]) * .045; this.regardY += z(m.axes[3]) * .032; if (m.buttons[6]?.pressed || m.buttons[10]?.pressed) this.course = true; ['KeyE', 'KeyC', 'KeyF', 'KeyV', , , , , 'Tab', 'Escape'].forEach((c, i) => { const b = !!m.buttons[i]?.pressed; if (c) { if (b && !this.manettePrec[i]) this.presses.add(c); if (b) this.manette.add(c); else this.manette.delete(c) } this.manettePrec[i] = b }) } else { this.manette.clear(); this.manettePrec.length = 0 }
    if (this.courseMaintenue) this.course = true; if (this.inverseY) this.regardY = -this.regardY
    const l = Math.hypot(this.avance, this.cote); if (l > 1) { this.avance /= l; this.cote /= l } if (!this.actif) this.avance = this.cote = this.regardX = this.regardY = 0
  }
  fin() { this.presses.clear(); this.zoom = 0 }
}
