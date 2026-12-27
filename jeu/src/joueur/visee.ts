// Choisir ce que le corps a devant lui : distance, angle, hauteur. La ligne de vue est jugée par l'appelant.
export interface Visable { x: number; y: number; z: number; rayon: number; /** recul dans le classement, en mètres */ poids: number }

/** plus petit est meilleur ; Infinity : hors d'atteinte. (fx, fz) : direction regardée, unitaire */
export function noter(c: Visable, px: number, py: number, pz: number, fx: number, fz: number): number {
  const dy = c.y - py; if (dy > 2.6 || dy < -1.2) return Infinity
  const dx = c.x - px, dz = c.z - pz, d2 = dx * dx + dz * dz; if (d2 > c.rayon * c.rayon) return Infinity
  const d = Math.sqrt(d2), cos = d > 0.05 ? (dx * fx + dz * fz) / d : 1
  if (d > 0.7 && cos < 0.3) return Infinity
  return d + (1 - cos) * 1.6 + c.poids
}

/** cases de 4 m : on ne note que ce qui est autour du joueur */
export class Grille<T extends Visable> {
  private cases = new Map<number, T[]>()
  private cle(i: number, j: number) { return (i + 2048) * 4096 + (j + 2048) }
  ajouter(c: T) { const k = this.cle(Math.floor(c.x / 4), Math.floor(c.z / 4)); let l = this.cases.get(k); if (!l) this.cases.set(k, l = []); l.push(c) }
  vider() { this.cases.clear() }
  autour(x: number, z: number, f: (c: T) => void) {
    const i = Math.floor(x / 4), j = Math.floor(z / 4)
    for (let a = i - 1; a <= i + 1; a++) for (let b = j - 1; b <= j + 1; b++) { const l = this.cases.get(this.cle(a, b)); if (l) for (let k = 0; k < l.length; k++) f(l[k]) }
  }
}
