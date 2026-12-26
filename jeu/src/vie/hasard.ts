/** Hasard déterministe : l'état est un seul entier, donc sauvegardable. */
export class Hasard {
  etat: number;
  constructor(graine: number) { this.etat = graine >>> 0; }
  /** Réel dans [0, 1[ (mulberry32). */
  reel(): number {
    this.etat = (this.etat + 0x6d2b79f5) >>> 0;
    let t = this.etat;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  entre(a: number, b: number): number { return a + (b - a) * this.reel(); }
  entier(n: number): number { return Math.floor(this.reel() * n); }
  chance(p: number): boolean { return this.reel() < p; }
  /** Mélange en place. */
  melanger<T>(l: T[]): T[] {
    for (let i = l.length - 1; i > 0; i--) { const j = this.entier(i + 1); const x = l[i]; l[i] = l[j]; l[j] = x; }
    return l;
  }
}
