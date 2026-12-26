/** Aides communes aux essais. */
import { Vie, ESPECES, quartierEssai } from '../../src/vie/index.ts';

export const HEURES_REELLES = 120; // secondes réelles pour une heure de jeu, jour de 48 min

export function neuve(graine = 1, n = 300): Vie { return new Vie(graine, quartierEssai(n)); }

export function avancerHeures(v: Vie, heures: number, dt = 0.5): void {
  const pas = Math.round((heures * HEURES_REELLES) / dt);
  for (let i = 0; i < pas; i++) v.avancer(dt);
}

export function residents(v: Vie) { return v.habitants.filter(h => h !== v.huissier && h !== v.vannier); }

/** Bilan électrique : caisses des postes + des corps + consommé + emporté - pris au réseau. Constant. */
export function bilanElectrique(v: Vie, absorbeParRendu: number): number {
  let wh = v.whSaisis;
  for (const p of v.postes) { for (const c of p.caisses) wh += c; wh -= p.whAbsorbes / absorbeParRendu; }
  for (const h of v.habitants) wh += h.corps.batterie + h.corps.elecTiree;
  return wh;
}

export function bilanVapeur(v: Vie): number {
  let j = 0;
  for (const h of v.habitants) j += h.corps.vapeur + h.corps.chaleurPerdue + h.corps.travailTire - h.corps.vapeurRecue;
  return j;
}

export function capacite(espece: keyof typeof ESPECES): number { return ESPECES[espece].gabarit.capaciteVapeur; }
