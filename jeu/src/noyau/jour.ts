// Lumière selon l'heure et l'état du réseau : couleur du jour à travers la fumée, lampes de la dynamo, foyers, brouillard.
import * as THREE from 'three'
import type { Moteur } from '../rendu/moteur'
type C = [number, number, number]
// heure : lumière du ciel (cd/m²), zénith, horizon, nuages
const CLES: [number, C, C, C, C][] = [
  [0, [.38, .52, .78], [.045, .068, .115], [.120, .145, .185], [.095, .112, .150]],
  [6.6, [.46, .60, .86], [.058, .086, .140], [.17, .18, .21], [.12, .14, .18]],
  [7.7, [5.4, 5.2, 5.8], [1.4, 1.8, 2.6], [5.0, 3.6, 2.6], [2.7, 2.2, 2.0]],
  [9.2, [28, 30, 34], [8, 11, 15], [20, 20, 19], [12, 12.4, 13]],
  [12.2, [50, 54, 60], [11, 16, 25], [30, 32, 34], [20, 21.5, 24]],
  [14.8, [40, 38, 38], [10, 13, 18], [29, 26, 22], [16, 15, 14]],
  [16.3, [9.4, 8.8, 9.6], [2.2, 2.8, 4.4], [13, 7.6, 4.0], [5.6, 3.9, 3.0]],
  [17.4, [1.05, 1.1, 1.45], [.20, .27, .46], [1.25, .80, .60], [.62, .50, .52]],
  [18.5, [.48, .58, .78], [.058, .080, .122], [.21, .19, .20], [.14, .15, .18]],
  [24, [.38, .52, .78], [.045, .068, .115], [.120, .145, .185], [.095, .112, .150]]]
export class Jour {
  heure = 6; courant = 1; tension = 1; purge = 0; densite = .027; private bas = new THREE.Vector3()
  /** courant : 1 dynamo en marche, 0 coupée ; purge : 0 à 1, épaissit le brouillard au sol */
  appliquer(m: Moteur, dt: number, temps: number) {
    const h = ((this.heure % 24) + 24) % 24; let i = 0; while (i < CLES.length - 2 && CLES[i + 1][0] <= h) i++; const a = CLES[i], b = CLES[i + 1], k = (h - a[0]) / (b[0] - a[0]), t = k * k * (3 - 2 * k), M = (v: THREE.Vector3, n: 1 | 2 | 3 | 4) => v.set(a[n][0] + (b[n][0] - a[n][0]) * t, a[n][1] + (b[n][1] - a[n][1]) * t, a[n][2] + (b[n][2] - a[n][2]) * t)
    M(m.ciel, 1); M(m.u.uZenith.value, 2); M(m.u.uHorizon.value, 3); M(m.u.uNuage.value, 4)
    // la dynamo ne s'arrête pas net : la tension s'effondre, remonte par à-coups
    this.tension += (this.courant - this.tension) * Math.min(1, dt * (this.courant < this.tension ? .9 : .45)); const pu = this.tension, vac = 1 - .035 * Math.max(0, Math.sin(temps * 1.7) * Math.sin(temps * .43 + 1)) - (pu < .97 && pu > .03 ? .35 * Math.max(0, Math.sin(temps * 31) * Math.sin(temps * 7.3)) : 0), n = Math.max(0, pu * pu * vac); m.ambre.set(1, .60 + .04 * pu, .25 + .04 * pu).multiplyScalar(n); this.lampes = n
    const v = 1 + .10 * Math.sin(temps * 2.1) * Math.sin(temps * 5.3 + 1.3) + .05 * Math.sin(temps * 11.7); m.feu.set(1, .37, .095).multiplyScalar(v); this.foyers = v
    const nuit = THREE.MathUtils.clamp(1 - m.ciel.y / 30, .12, 1); m.u.uVeille.value = (.16 + .34 * nuit) * (n > .25 ? 1 : 0); const az = (h - 12.2) / 24 * 2 * Math.PI, el = Math.max(-.2, .34 * Math.cos(az * 1.35)); m.u.uSoleil.value.set(Math.sin(-az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el), el > 0 ? Math.min(40, m.ciel.y * 1.1) : 0)
    // en plein jour la brume se leve a moitie et l'image reprend du contraste ; la nuit, l'oeil se regle sur les lampes et le ciel parait bleu
    const clair = THREE.MathUtils.smoothstep(m.ciel.y, 6, 45), sombre = 1 - THREE.MathUtils.smoothstep(m.ciel.y, .8, 12)
    m.u.uBalance.value.set(1 - .03 * sombre, 1 + .01 * sombre, 1 + .09 * sombre, 1.12 + .16 * clair)
    m.u.uBrume.value.set(this.densite * (1 - .42 * clair) * (1 + 1.25 * this.purge), .0011, 19 + 6 * this.purge, .75); void this.bas
  }
  lampes = 1; foyers = 1
}
