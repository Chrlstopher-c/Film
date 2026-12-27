// Résolution dynamique : une décision par seconde. Elle descend peu, remonte quand la marge revient,
// et ne juge ni les chargements ni les séquences (l'appelant les signale avec « ignorer »).
export const CRANS = [1, .92, .86, .8, .73, .66, .6]
/** jamais sous 80 % en haute et en ultra */
export const plancher = (qualite: string) => qualite === 'legere' ? .6 : qualite === 'moyenne' ? .66 : .8
export interface Mesure { ips: number; /** temps GPU d'une image en ms, null si la carte ne le dit pas */ gpu: number | null; /** images par seconde visées */ cible: number; ignorer: boolean }

export class Resolution {
  cran = 0
  private lent = 0; private aise = 0; private depuisMontee = 1e9
  /** secondes de marge avant de remonter : double quand une remontée a échoué */
  attente = 5
  qualite: string
  constructor(qualite: string) { this.qualite = qualite }
  get facteur() { return CRANS[this.cran] }
  /** revient à la pleine résolution ; vrai si elle a changé */
  raz(): boolean { const c = this.cran; this.cran = this.lent = this.aise = 0; this.attente = 5; this.depuisMontee = 1e9; return c !== 0 }
  /** vrai si la résolution doit changer */
  mesurer(m: Mesure): boolean {
    if (m.ignorer) { this.lent = this.aise = 0; return false }
    const budget = 1000 / m.cible, F = CRANS[this.cran]
    this.depuisMontee++
    // avec le temps GPU, une image lente à cause du processeur ne fait pas baisser la résolution
    const trop = m.gpu !== null ? m.gpu > budget * .95 : m.ips < m.cible * .75
    const large = this.cran > 0 && (m.gpu !== null ? m.gpu * (CRANS[this.cran - 1] / F) ** 2 < budget * .85 : m.ips >= m.cible * .95)
    if (trop) {
      this.aise = 0
      if (++this.lent < 3 || this.cran + 1 >= CRANS.length || CRANS[this.cran + 1] < plancher(this.qualite)) return false
      if (this.depuisMontee < 20) this.attente = Math.min(60, this.attente * 2)
      this.lent = 0; this.cran++; return true
    }
    this.lent = 0
    if (this.depuisMontee > 90) this.attente = 5
    if (!large) { this.aise = 0; return false }
    if (++this.aise < this.attente) return false
    this.aise = 0; this.depuisMontee = 0; this.cran--; return true
  }
}
