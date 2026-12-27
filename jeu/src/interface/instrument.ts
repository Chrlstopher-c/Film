// L'instrument du 0417 : sa plaque de poitrine (AUT-NRJ-CADR) et le compteur a tambours de sa dette.
// Trois toiles superposees : fond et verre dessines une fois, seules les pieces mobiles sont redessinees.
import type { Corps } from '../noyau/services'
import { alea, rivet, texture, vis, type Ctx } from './tole'

const PL = 330, PH = 204, CL = 184, CH = 104, TOUR = Math.PI * 2, DEG = Math.PI / 180
const MX = 96, MY = 100 // axe du manometre
const angleBar = (b: number) => (135 + Math.max(0, Math.min(20.4, b)) / 20 * 270) * DEG
const angleSecteur = (part: number) => (218 + Math.max(0, Math.min(1.03, part)) * 104) * DEG
const BAINS = [{ x: 267, nom: 'EAU', c: ['#6f9d97', '#b9dad3'] }, { x: 291, nom: 'HUILE', c: ['#4a2607', '#9a5a18'] }, { x: 315, nom: 'AIR', c: ['#7d150c', '#d2482e'] }]
const TY = 52, TH = 112 // tubes de niveau

/** thermometre d'air de -30 a 65 degres (K-V04 : -25 la nuit) */
const niveauDegres = (t: number) => Math.max(0, Math.min(1, (t + 30) / 95))
/** aiguille a ressort amorti */
class Aiguille { x = 0; v = 0; vue = -9; avance(cible: number, dt: number) { for (let t = dt; t > 0; t -= .02) { const h = Math.min(.02, t); this.v += ((cible - this.x) * 62 - this.v * 8.5) * h; this.x += this.v * h } } }

export class Instrument {
  el = document.createElement('div')
  private plaque = document.createElement('div'); private compteur = document.createElement('div')
  private fond = document.createElement('canvas'); private mobile = document.createElement('canvas'); private verre = document.createElement('canvas'); private cf = document.createElement('canvas'); private cm = document.createElement('canvas')
  private k = 1; private kc = 1; private motif: HTMLImageElement
  private vap = new Aiguille(); private bat = new Aiguille(); private res = new Aiguille(); private bains = [1, 1, .3]; private vuBains = -9
  /** valeur montree par les tambours, en dixiemes de therme */ private tambour = -1; private vuTambour = -9; private vuJetons = -9
  private ref = [-9, 0, 0, 0, 0, 0, 0]; private tenue = 6; private arret = 0; private vis_ = 0; private opacite = -1; private vPrec = -1; private baisse = 0; private t = 0
  private delta = 0; private tDelta = 0; private vuDelta = ''
  /** degrades des pieces mobiles, faits une seule fois */ private gr = new Map<string, CanvasGradient>(); private trace = 0
  constructor(private reduit: boolean) {
    this.el.className = 'ih-instrument'; this.plaque.className = 'ih-plaque'; this.compteur.className = 'ih-compteur'
    this.fond.className = 'ih-fond'; this.plaque.append(this.fond, this.mobile, this.verre); this.compteur.append(this.cf, this.cm); this.el.append(this.plaque, this.compteur)
    this.el.setAttribute('role', 'img'); this.el.setAttribute('aria-label', 'Instrument : pression de cuve, batterie, ressort, eau, huile, température, dette')
    this.motif = new Image(); this.motif.src = texture('laiton'); this.motif.onload = () => this.dessinerFonds()
  }
  /** au rechargement d'une partie : les aiguilles et les tambours partent des nouvelles valeurs, sans rouler */
  oublier() { this.ref[0] = -9; this.tDelta = 0; this.vPrec = -1; this.baisse = 0 }
  /** montre l'instrument pendant quelques secondes */
  montrer(s = 4) { this.tenue = Math.max(this.tenue, s) }
  dimensionner(largeur: number, dpr: number) {
    const d = Math.min(2, dpr), cl = Math.round(largeur * CL / PL * (largeur < 260 ? 1.34 : 1.02))
    for (const c of [this.fond, this.mobile, this.verre]) { c.width = Math.round(largeur * d); c.height = Math.round(largeur * PH / PL * d); c.style.width = largeur + 'px'; c.style.height = largeur * PH / PL + 'px' }
    for (const c of [this.cf, this.cm]) { c.width = Math.round(cl * d); c.height = Math.round(cl * CH / CL * d); c.style.width = cl + 'px'; c.style.height = cl * CH / CL + 'px' }
    this.k = largeur * d / PL; this.kc = cl * d / CL; this.dessinerFonds()
  }
  dessinerFonds() {
    if (!this.fond.width) return
    this.gr.clear()
    this.dessinerPlaque(); this.dessinerVerre(); this.dessinerCompteur(); this.vap.vue = this.vuTambour = this.vuBains = this.vuJetons = -9; this.trace = -9
  }

  private laiton(x: Ctx, chemin: () => void, ombre = true) {
    x.save(); chemin()
    if (ombre) { x.shadowColor = 'rgba(0,0,0,.65)'; x.shadowBlur = 9 * this.k; x.shadowOffsetY = 3 * this.k }
    x.fillStyle = '#9b7836'; x.fill(); x.shadowColor = 'transparent'; x.clip()
    if (this.motif.complete && this.motif.width) { const p = x.createPattern(this.motif, 'repeat')!; x.fillStyle = p; x.fillRect(0, 0, PL, PH) }
    const g = x.createLinearGradient(0, 0, PL * .5, PH); g.addColorStop(0, 'rgba(255,238,190,.32)'); g.addColorStop(.45, 'rgba(255,238,190,0)'); g.addColorStop(1, 'rgba(30,16,0,.5)'); x.fillStyle = g; x.fillRect(0, 0, PL, PH)
    chemin(); x.lineWidth = 5; x.strokeStyle = 'rgba(40,24,6,.75)'; x.stroke(); x.lineWidth = 1.6; x.strokeStyle = 'rgba(255,232,170,.55)'; x.stroke(); x.restore()
  }
  private texte(x: Ctx, s: string, px: number, py: number, taille: number, couleur = '#2a1d0c', police = 'IhCondenseGras', espace = .08) {
    x.font = `${taille}px ${police}, 'Arial Narrow', sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; (x as any).letterSpacing = `${taille * espace}px`; x.fillStyle = couleur; x.fillText(s, px, py); (x as any).letterSpacing = '0px'
  }
  /** lettres frappees dans le metal : un creux sombre, une levre claire */
  private frappe(x: Ctx, s: string, px: number, py: number, taille: number) { this.texte(x, s, px, py + .9, taille, 'rgba(255,232,175,.65)'); this.texte(x, s, px, py, taille) }
  private email(x: Ctx, chemin: () => void, cx: number, cy: number, r: number) {
    x.save(); chemin(); x.lineWidth = 5; x.strokeStyle = '#4a3413'; x.stroke(); x.lineWidth = 2; x.strokeStyle = '#d9b568'; x.stroke()
    const g = x.createRadialGradient(cx - r * .3, cy - r * .4, r * .1, cx, cy, r * 1.25); g.addColorStop(0, '#f1e9d0'); g.addColorStop(1, '#b6a781'); x.fillStyle = g; x.fill(); x.restore()
  }
  private trait(x: Ctx, cx: number, cy: number, a: number, r0: number, r1: number, l: number, c: string) { x.strokeStyle = c; x.lineWidth = l; x.beginPath(); x.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); x.lineTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1); x.stroke() }

  private degrade(cle: string, faire: () => CanvasGradient, arrets: [number, string][]): CanvasGradient {
    let g = this.gr.get(cle); if (!g) { g = faire(); for (const [p, c] of arrets) g.addColorStop(p, c); this.gr.set(cle, g) } return g
  }

  private dessinerPlaque() {
    const x = this.fond.getContext('2d')!; x.setTransform(this.k, 0, 0, this.k, 0, 0); x.clearRect(0, 0, PL, PH)
    // la plaque : un volet de laiton et le boitier du grand cadran qui en deborde
    this.laiton(x, () => { x.beginPath(); x.moveTo(60, 26); x.lineTo(318, 26); x.lineTo(327, 36); x.lineTo(327, 188); x.lineTo(316, 198); x.lineTo(70, 198); x.lineTo(20, 176); x.lineTo(20, 60); x.closePath() })
    this.laiton(x, () => { x.beginPath(); x.arc(MX, MY, 93, 0, TOUR) })
    for (const [px, py, a] of [[317, 37, .5], [317, 188, 2.2], [30, 168, 1.3], [162, 34, 2.7], [164, 188, .2], [30, 32, 2]] as const) vis(x, px, py, 4.6, a)
    for (let i = 0; i < 4; i++) rivet(x, 92 + i * 20, 193, 2)
    // bague du manometre, puis son email
    x.fillStyle = '#3b2a10'; x.beginPath(); x.arc(MX, MY, 82, 0, TOUR); x.fill()
    const bague = x.createLinearGradient(MX - 60, MY - 60, MX + 60, MY + 60); bague.addColorStop(0, '#f3dc9c'); bague.addColorStop(.5, '#8f6d2f'); bague.addColorStop(1, '#d4b166'); x.strokeStyle = bague; x.lineWidth = 6; x.beginPath(); x.arc(MX, MY, 79.5, 0, TOUR); x.stroke()
    this.email(x, () => { x.beginPath(); x.arc(MX, MY, 74, 0, TOUR) }, MX, MY, 74)
    x.strokeStyle = '#9c2a1a'; x.lineWidth = 7; x.beginPath(); x.arc(MX, MY, 67, angleBar(16), angleBar(20)); x.stroke()
    for (let b = 0; b <= 20; b++) this.trait(x, MX, MY, angleBar(b), b % 4 ? 65 : 60, 71, b % 4 ? 1.1 : 2.6, '#2b2014')
    for (let b = 0; b <= 20; b += 4) this.texte(x, String(b), MX + Math.cos(angleBar(b)) * 49, MY + Math.sin(angleBar(b)) * 49, 14.5, b >= 16 ? '#8c2113' : '#2b2014')
    // reperes ajoutes a l'email a 9 et 4 ; le trait rouge a 6 que le 0417 a peint lui-meme
    this.trait(x, MX, MY, angleBar(9), 58, 73, 3.2, '#3d6258'); this.trait(x, MX, MY, angleBar(4), 58, 73, 3.2, '#43586e'); this.trait(x, MX, MY, angleBar(6) + .012, 66, 73.5, 1.5, '#b0261a')
    this.texte(x, 'VAPEUR', MX, MY - 21, 13, '#2b2014', 'IhCondenseGras', .18); this.texte(x, 'bar absolus', MX, MY + 26, 9.5, '#4d3d24', 'IhCondense')
    x.fillStyle = '#2b2014'; x.fillRect(MX - 27, MY + 37, 54, 17) // fenetre du volet de mode
    this.frappe(x, '0417 · PROPRIÉTÉ DE LA FONDERIE', 238, 36, 8.5)
    // deux secteurs : courant et ressort
    for (const [cy, nom, unite, nombres] of [[95, 'COURANT', 'Ah', ['0', '6', '12']], [173, 'RESSORT', 'h', ['0', '15', '30']]] as const) {
      const cx = 212
      this.email(x, () => { x.beginPath(); x.arc(cx, cy, 52, 210 * DEG, 330 * DEG); x.arc(cx, cy, 13, 340 * DEG, 200 * DEG, false); x.closePath() }, cx, cy - 24, 44)
      if (nom === 'RESSORT') { x.strokeStyle = '#17110a'; x.lineWidth = 6; x.beginPath(); x.arc(cx, cy, 45, angleSecteur(0), angleSecteur(5 / 30)); x.stroke() }
      else { x.strokeStyle = '#9c2a1a'; x.lineWidth = 6; x.beginPath(); x.arc(cx, cy, 45, angleSecteur(0), angleSecteur(.2)); x.stroke() }
      for (let i = 0; i <= 10; i++) this.trait(x, cx, cy, angleSecteur(i / 10), i % 5 ? 43 : 39, 48, i % 5 ? .9 : 2, '#2b2014')
      nombres.forEach((n, i) => this.texte(x, n, cx + Math.cos(angleSecteur(i / 2)) * 31, cy + Math.sin(angleSecteur(i / 2)) * 31, 10.5))
      this.frappe(x, `${nom} · ${unite}`, cx, cy + 16.5, 10.5)
    }
    // trois verres de niveau
    for (const b of BAINS) {
      x.fillStyle = '#3b2a10'; x.fillRect(b.x - 8, TY - 3, 16, TH + 6)
      const g = x.createLinearGradient(b.x - 6, 0, b.x + 6, 0); g.addColorStop(0, '#9aa29a'); g.addColorStop(.4, '#e4e4d6'); g.addColorStop(1, '#8b8f86'); x.fillStyle = g; x.fillRect(b.x - 5.5, TY, 11, TH)
      for (const y of [TY - 7, TY + TH + 1]) { const l = x.createLinearGradient(b.x - 9, 0, b.x + 9, 0); l.addColorStop(0, '#6e5222'); l.addColorStop(.35, '#f0d693'); l.addColorStop(1, '#5a4019'); x.fillStyle = l; x.fillRect(b.x - 9, y, 18, 7) }
      this.texte(x, b.nom, b.x, TY + TH + 16, 10.5, '#22160a', 'IhCondenseGras', 0)
    }
  }
  private dessinerVerre() {
    const x = this.verre.getContext('2d')!; x.setTransform(this.k, 0, 0, this.k, 0, 0); x.clearRect(0, 0, PL, PH)
    x.lineCap = 'round'; x.strokeStyle = 'rgba(255,255,255,.28)'; x.lineWidth = 6; x.beginPath(); x.arc(MX, MY, 66, 198 * DEG, 262 * DEG); x.stroke(); x.lineWidth = 2.5; x.beginPath(); x.arc(MX, MY, 66, 272 * DEG, 284 * DEG); x.stroke(); x.strokeStyle = 'rgba(255,255,255,.1)'; x.beginPath(); x.arc(MX, MY, 66, 20 * DEG, 70 * DEG); x.stroke()
    // verre etoile (usure de la fiche)
    const r = alea(94); x.strokeStyle = 'rgba(255,255,255,.34)'; x.lineWidth = .6; for (let i = 0; i < 7; i++) { const a = r() * TOUR, l = 5 + r() * 13; x.beginPath(); x.moveTo(MX + 44, MY - 46); x.lineTo(MX + 44 + Math.cos(a) * l * .5 + r() * 3, MY - 46 + Math.sin(a) * l * .5); x.lineTo(MX + 44 + Math.cos(a) * l, MY - 46 + Math.sin(a) * l); x.stroke() }
    x.fillStyle = 'rgba(255,255,255,.45)'; for (const b of BAINS) x.fillRect(b.x - 3.6, TY + 2, 1.8, TH - 4)
    // graduations des verres ; au thermometre, le gel et les -9 de moyenne (K-V04)
    x.fillStyle = 'rgba(30,20,8,.75)'; for (const b of BAINS) for (let i = 1; i < 4; i++) x.fillRect(b.x + 1.5, TY + TH * i / 4, 4, 1)
    const th = BAINS[2], yT = (t: number) => TY + TH * (1 - niveauDegres(t)); x.fillStyle = '#2f5570'; x.fillRect(th.x - 8, yT(0), 16, 1.6); x.fillStyle = '#17100a'; x.fillRect(th.x - 6, yT(-9), 12, 1.6)
  }
  private dessinerCompteur() {
    const x = this.cf.getContext('2d')!; x.setTransform(this.kc, 0, 0, this.kc, 0, 0); x.clearRect(0, 0, CL, CH)
    this.laiton(x, () => { x.beginPath(); x.moveTo(9, 3); x.lineTo(175, 3); x.lineTo(181, 10); x.lineTo(181, 63); x.lineTo(175, 70); x.lineTo(9, 70); x.lineTo(3, 63); x.lineTo(3, 10); x.closePath() })
    vis(x, 11, 12, 3.6, .8); vis(x, 173, 12, 3.6, 2.4)
    this.frappe(x, 'DÛ À LA FONDERIE · th', CL / 2, 13.5, 11)
    x.fillStyle = '#241806'; x.fillRect(8, 23, 168, 41); this.texte(x, ',', 149.5, 50, 32, '#f4e9cc', 'IhCondenseGras', 0)
  }
  private chiffres(x: Ctx, pos: number, px: number, py: number, l: number, h: number, fond: string, encre: string) {
    x.save(); x.beginPath(); x.rect(px, py, l, h); x.clip(); x.fillStyle = fond; x.fillRect(px, py, l, h)
    const n = Math.floor(pos), f = pos - n
    x.fillStyle = encre; x.font = `${h * .82}px IhCondenseGras, 'Arial Narrow', sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'
    for (let i = 0; i < 2; i++) x.fillText(String((n + i) % 10), px + l / 2, py + h / 2 + (i - f) * h * .9 + h * .04)
    x.fillStyle = this.degrade('tambour' + py, () => x.createLinearGradient(0, py, 0, py + h), [[0, 'rgba(20,12,2,.85)'], [.28, 'rgba(20,12,2,0)'], [.72, 'rgba(20,12,2,0)'], [1, 'rgba(20,12,2,.8)']]); x.fillRect(px, py, l, h); x.restore()
  }
  private mobiles(x: Ctx) {
    x.setTransform(this.k, 0, 0, this.k, 0, 0); x.clearRect(0, 0, PL, PH)
    const bar = this.vap.x
    // volet de mode : ambre, laiton terni, bleu-gris (K-E02 et 9 bar)
    x.fillStyle = bar >= 9 ? '#d98a1f' : bar >= 4.05 ? '#8d7a4c' : '#5e7180'; x.fillRect(MX - 24, MY + 39.5, 48, 12)
    this.texte(x, bar >= 9 ? 'PLEIN' : bar >= 4.05 ? 'TIÈDE' : 'FROID', MX, MY + 46, 10, '#140d04', 'IhCondenseGras', .2)
    for (let i = 0; i < 2; i++) { const a = angleSecteur(i ? this.res.x : this.bat.x), cx = 212, cy = i ? 173 : 95; this.pointe(x, cx, cy, a, 45, 2.3, 8) }
    const niveaux = this.bains
    for (let i = 0; i < 3; i++) {
      const b = BAINS[i], h = TH * Math.max(0, Math.min(1, niveaux[i])), y = TY + TH - h; x.fillStyle = this.degrade(b.nom, () => x.createLinearGradient(b.x - 5.5, 0, b.x + 5.5, 0), [[0, b.c[0]], [.45, b.c[1]], [1, b.c[0]]]); x.fillRect(b.x - 5.5, y, 11, h)
      x.fillStyle = 'rgba(255,255,255,.55)'; if (h > 2) x.fillRect(b.x - 5.5, y, 11, 1.2)
    }
    this.pointe(x, MX, MY, angleBar(bar), 66, 3.6, 18)
  }
  private pointe(x: Ctx, cx: number, cy: number, a: number, long: number, large: number, queue: number) {
    const forme = (px: number, py: number) => { x.save(); x.translate(px, py); x.rotate(a); x.beginPath(); x.moveTo(long, 0); x.lineTo(0, -large); x.lineTo(-queue, -large * .7); x.lineTo(-queue, large * .7); x.lineTo(0, large); x.closePath(); x.moveTo(-queue + large * 1.15, 0); x.arc(-queue, 0, large * 1.15, 0, TOUR); x.fill(); x.restore() }
    // ombre portee par simple decalage : un flou couterait trop cher a chaque image
    x.fillStyle = 'rgba(20,10,0,.28)'; forme(cx + .6, cy + 3); x.fillStyle = '#1b2a44'; forme(cx, cy)
    x.save(); x.translate(cx, cy); x.rotate(a); x.fillStyle = this.degrade('moyeu' + large, () => x.createRadialGradient(-1.5, -1.5, 0, 0, 0, large * 2.1), [[0, '#f6e2a8'], [1, '#6a4c1c']]); x.beginPath(); x.arc(0, 0, large * 1.9, 0, TOUR); x.fill(); x.fillStyle = '#2a1b0a'; x.fillRect(-large * 1.2, -.6, large * 2.4, 1.2); x.restore()
  }
  private compter(x: Ctx, jetons: number, delta: string) {
    x.setTransform(this.kc, 0, 0, this.kc, 0, 0); x.clearRect(0, 20, CL, CH - 20)
    const v = Math.max(0, this.tambour)
    // tambours a report en cascade : un tambour n'avance que lorsque celui de droite passe de 9 a 0
    for (let i = 0; i < 6; i++) {
      const u = 10 ** i, bas = v % u, pos = i ? Math.floor(v / u) % 10 + Math.max(0, bas - (u - 1)) : v % 10, px = i ? 120 - (i - 1) * 27 : 154
      this.chiffres(x, pos, px, 27, i ? 24 : 20, 34, i ? '#e6dcc0' : '#a53a24', i ? '#1a1208' : '#f4e9cc')
    }
    if (jetons >= 0) {
      x.fillStyle = 'rgba(24,16,6,.92)'; x.fillRect(8, 73, 98, 24); this.texte(x, 'EN POCHE', 33, 85.5, 10, '#d9bd7c')
      const n = Math.round(jetons * 10)
      for (let i = 0; i < 4; i++) this.chiffres(x, Math.floor(n / 10 ** i) % 10, i ? 80 - (i - 1) * 11.5 : 94, 76, i ? 11 : 10, 18, i ? '#e6dcc0' : '#a53a24', i ? '#1a1208' : '#f4e9cc')
      this.texte(x, ',', 92, 92, 14, '#d9bd7c')
    }
    if (delta) { x.fillStyle = 'rgba(24,16,6,.92)'; x.fillRect(110, 73, 70, 24); this.texte(x, delta, 145, 86, 18, delta.startsWith('+') ? '#ef8066' : '#b9d89c') }
  }

  /** arrete : le joueur ne bouge pas ; masque : sequence ou ecran plein */
  avancer(dt: number, c: Corps | undefined, arrete: boolean, masque: boolean) {
    this.t += dt; this.arret = arrete ? this.arret + dt : 0; this.tenue = Math.max(0, this.tenue - dt)
    let alarme = false
    if (c) {
      const R = this.ref, neuf = R[0] === -9
      if (neuf || Math.abs(c.vapeur - R[0]) > .025 || Math.abs(c.batterie - R[1]) > .025 || Math.abs(c.ressort - R[2]) > .03 || Math.abs(c.eau - R[3]) > .03 || Math.abs(c.huile - R[4]) > .03) { if (!neuf) this.montrer(4); R[0] = c.vapeur; R[1] = c.batterie; R[2] = c.ressort; R[3] = c.eau; R[4] = c.huile }
      if (neuf) { R[5] = c.dette; R[6] = c.jetons; this.tambour = c.dette * 10; this.vap.x = 4 + 12 * c.vapeur; this.bat.x = c.batterie; this.res.x = c.ressort }
      if (Math.abs(c.dette - R[5]) > .049) { this.delta = (this.tDelta > 0 ? this.delta : 0) + c.dette - R[5]; this.tDelta = 3.5; R[5] = c.dette; this.montrer(5) }
      if (c.jetons !== R[6]) { R[6] = c.jetons; this.montrer(4) }
      alarme = c.vapeur < .42 || c.batterie < .2 || c.ressort < .17 || c.eau < .2 || c.huile < .35
      const d = dt * Math.max(.25, Math.min(1, c.cadence || 1))
      if (d > 0) {
        this.baisse += ((this.vPrec > c.vapeur ? Math.min(1, (this.vPrec - c.vapeur) / dt * 60) : 0) - this.baisse) * Math.min(1, dt * 1.5); this.vPrec = c.vapeur
        // tremblement a la cadence des pompes : quand la pression tombe, ou sous 9 bar
        const bar = 4 + 12 * c.vapeur, ampl = this.reduit ? 0 : Math.min(.45, this.baisse * .3 + Math.max(0, (9 - bar) / 5) * .22 + (alarme ? .04 : 0))
        this.vap.avance(bar + ampl * (Math.sin(this.t * 15.7) * .7 + Math.sin(this.t * 37.3) * .4), d); this.bat.avance(c.batterie, d); this.res.avance(c.ressort, d)
        if (this.reduit) { this.vap.x = bar; this.bat.x = c.batterie; this.res.x = c.ressort }
        this.bains[0] = c.eau; this.bains[1] = c.huile; this.bains[2] += (niveauDegres(c.temperature) - this.bains[2]) * Math.min(1, d * 3)
        const cible = c.dette * 10, e = cible - this.tambour
        if (e) { const pas = (Math.abs(e) * 2.6 + 4) * d; this.tambour = this.reduit || Math.abs(e) <= pas ? cible : this.tambour + Math.sign(e) * pas }
        if (this.tDelta > 0) this.tDelta -= dt
      }
    }
    const voulu = c && !masque && (this.tenue > 0 || this.arret > 2.2 || alarme) ? 1 : 0
    this.vis_ += Math.max(-dt * 1.6, Math.min(dt * 5, voulu - this.vis_)); if (masque || !c) this.vis_ = 0
    const o = Math.round(this.vis_ * 50) / 50
    if (o !== this.opacite) { this.opacite = o; this.el.style.opacity = String(o); this.el.style.visibility = o ? 'visible' : 'hidden'; this.el.style.transform = this.reduit || o === 1 ? '' : `translateY(${((1 - o) * 14).toFixed(1)}px)` }
    if (!o || !c || this.t - this.trace < .03) return
    this.trace = this.t
    const sb = this.bains[0] * 997 + this.bains[1] * 613 + this.bains[2] * 331
    if (Math.abs(this.vap.x - this.vap.vue) > .012 || Math.abs(this.bat.x - this.bat.vue) > .002 || Math.abs(this.res.x - this.res.vue) > .002 || Math.abs(sb - this.vuBains) > .8) { this.vap.vue = this.vap.x; this.bat.vue = this.bat.x; this.res.vue = this.res.x; this.vuBains = sb; this.mobiles(this.mobile.getContext('2d')!) }
    const delta = this.tDelta > 0 && Math.abs(this.delta) > .049 ? (this.delta > 0 ? '+' : '−') + Math.abs(this.delta).toFixed(1).replace('.0', '').replace('.', ',') : '', j = c.jetons > 0 ? c.jetons : -1
    if (this.tambour !== this.vuTambour || j !== this.vuJetons || delta !== this.vuDelta) { this.vuTambour = this.tambour; this.vuJetons = j; this.vuDelta = delta; this.compter(this.cm.getContext('2d')!, j, delta) }
  }
}
