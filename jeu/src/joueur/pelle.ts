// Le geste du quart : charger la pelle en tenant, lâcher quand la porte du foyer s'ouvre.
// secondes réelles (local) ; on peut tenir la pelle pleine le temps d'une porte fermée, pas plus
export const PERIODE = 2.6, FERMEE = 1.6, CHARGE_S = 0.8, TENUE_S = 2.4

export interface Jet { qualite: number; charge: number; ouverte: boolean; motif: string }

export class Pelle {
  /** la porte du foyer : un cycle et, à la fin du cycle, le temps où elle reste ouverte */
  periode: number; fermee: number
  t = 0; porte = false; tient = 0; compte = 0; bonnes = 0; somme = 0
  /** ce qu'il y a sur la pelle, de 0 à 1 */ charge = 0
  private enMain = false
  constructor(periode = PERIODE, ouvert = PERIODE - FERMEE) { this.periode = periode; this.fermee = periode - ouvert }
  get phase() { return this.t % this.periode }
  /** secondes avant la prochaine ouverture, 0 si ouverte */
  get attente() { return Math.max(0, this.fermee - this.phase) }
  /** cadence : 0.25 à 1, un corps froid charge plus lentement */
  avancer(dt: number, tenu: boolean, cadence = 1): Jet | null {
    this.t += dt; this.porte = this.phase >= this.fermee
    if (tenu) { this.enMain = true; this.charge = Math.min(1, this.charge + dt * cadence / CHARGE_S); this.tient += dt; return null }
    if (!this.enMain) return null
    // un simple appui ne ramasse rien : pas de pelletée
    const j = this.charge >= 0.25 ? this.lancer() : null; this.enMain = false; this.charge = 0; this.tient = 0; return j
  }
  private lancer(): Jet {
    const c = this.charge, trop = Math.max(0, this.tient - TENUE_S), plein = c * Math.max(0, 1 - trop), ouverte = this.porte
    const centre = (this.fermee + this.periode) / 2, temps = ouverte ? 1 - 0.4 * Math.abs(this.phase - centre) / (this.periode - centre) : 0
    const qualite = plein * temps, motif = !ouverte ? 'Sur la porte fermée.' : trop > 0.3 ? 'Trop tenue : le charbon retombe.' : qualite >= 0.75 ? 'En nappe.' : c < 0.6 ? 'Pelletée maigre.' : 'En tas, sur le bord.'
    this.compte++; this.somme += qualite; if (qualite >= 0.5) this.bonnes++
    return { qualite, charge: c, ouverte, motif }
  }
  get moyenne() { return this.compte ? this.somme / this.compte : 0 }
}
