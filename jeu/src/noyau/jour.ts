// Lumière selon l'heure et l'état du réseau : couleur du jour à travers la fumée, lampes de la dynamo, foyers, brouillard.
import * as THREE from 'three'
import type { Moteur } from '../rendu/moteur'
type C = [number, number, number]
// heure : lumière du ciel (cd/m²), zénith, horizon, nuages
const CLES: [number, C, C, C, C][] = [
  [0, [.40, .47, .56], [.050, .064, .082], [.155, .150, .150], [.115, .118, .128]],
  [6.6, [.46, .52, .62], [.060, .078, .10], [.20, .18, .17], [.14, .14, .15]],
  [7.7, [6, 5.2, 5.0], [1.6, 1.7, 2.0], [5.6, 3.6, 2.2], [3.0, 2.1, 1.6]],
  [9.2, [30, 30, 31], [9, 10.5, 12.5], [22, 19.5, 16], [13, 12, 10.8]],
  [12.2, [54, 55, 56], [17, 20, 23.5], [38, 36, 31.5], [23, 22.4, 21]],
  [14.8, [40, 38, 36], [12, 13.2, 15], [32, 25.5, 18.5], [17, 14.6, 12]],
  [16.3, [12, 8.4, 6.0], [3, 2.9, 3.4], [15, 7.4, 3.2], [7, 3.8, 2.1]],
  [17.4, [1.5, 1.05, .85], [.34, .30, .33], [1.6, .85, .42], [.95, .55, .32]],
  [18.5, [.48, .53, .62], [.062, .076, .096], [.24, .19, .15], [.17, .15, .14]],
  [24, [.40, .47, .56], [.050, .064, .082], [.155, .150, .150], [.115, .118, .128]]]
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
    m.u.uBrume.value.set(this.densite * (1 + 1.25 * this.purge), .0011, 19 + 6 * this.purge, .75); void this.bas
  }
  lampes = 1; foyers = 1
}
