/** Le livret. Montants en millithermes (entiers) pour que les comptes tombent juste. Solde négatif : la dette monte. */

export const JOURNEE = 14000;      // K-A03
export const INJECTION = 1000;     // K-A04, par charge standard
export const ECHANGE = 2000;       // K-A05, par caisse standard
export const INTERETS = 3000;      // K-A06
export const DETTE_NAISSANCE = 4_200_000; // K-A08
export const ALCOVE = 2000;        // K-A09, par nuit ; partagée entre les deux quarts (VIE-LOGIS-01)
export const BURETTE = 400;        // K-A09
export const SAISIE = 6000;        // BES-ORD-HUIS-02
export const JOUR_DE_GRANDE_CHAUFFE = 400; // jours par an, K-G02
export const AN_PRESENT = 94;      // K-V01

export type Motif = 'journee' | 'injection' | 'echange' | 'interets' | 'alcove' | 'huile' | 'secours' | 'saisie';
/** Code du perçage sur la feuille de cuivre (ENE-POSTE-CAI). */
export function trou(motif: Motif): 'rond' | 'carre' | 'fente' | 'frappe' {
  return motif === 'injection' ? 'rond' : motif === 'echange' ? 'carre' : motif === 'interets' ? 'fente' : 'frappe';
}

export interface Ligne { jour: number; s: number; motif: Motif; montant: number } // montant > 0 : crédit
export interface Livret {
  dette: number;
  /** Dernières écritures (anneau de 48). */
  lignes: Ligne[];
  /** Jour en cours du livret et son solde. */
  jour: number;
  soldeJour: number;
  /** Soldes des 30 derniers jours clos, le plus récent en dernier. */
  soldes: number[];
  dernierInteret: number; // jour
  totaux: Record<Motif, number>;
  nombres: Record<Motif, number>;
}

const zeros = (): Record<Motif, number> => ({ journee: 0, injection: 0, echange: 0, interets: 0, alcove: 0, huile: 0, secours: 0, saisie: 0 });

/** Dette d'un corps coulé l'an donné : 4 200 th, puis 1,6 th par jour depuis (un VII de 81 doit 12 520 th en 94). */
export function detteSelonAge(anneeCoulee: number): number {
  return DETTE_NAISSANCE + 1600 * JOUR_DE_GRANDE_CHAUFFE * (AN_PRESENT - anneeCoulee);
}

export function creerLivret(dette: number, jour = 0): Livret {
  return { dette, lignes: [], jour, soldeJour: 0, soldes: [], dernierInteret: jour - 1, totaux: zeros(), nombres: zeros() };
}

/** Inscrit une écriture. montant est toujours positif ; seule la journée est un crédit. */
export function inscrire(l: Livret, jour: number, s: number, motif: Motif, montant: number): void {
  const signe = motif === 'journee' ? montant : -montant;
  l.dette -= signe;
  l.soldeJour += signe;
  l.totaux[motif] += montant;
  l.nombres[motif]++;
  if (l.lignes.length < 48) l.lignes.push({ jour, s: Math.floor(s), motif, montant: signe });
  else {
    const x = l.lignes.shift() as Ligne;
    x.jour = jour; x.s = Math.floor(s); x.motif = motif; x.montant = signe;
    l.lignes.push(x);
  }
}

/** Les intérêts sont percés au premier arrêt du jour, une seule fois. */
export function percerInterets(l: Livret, jour: number, s: number): void {
  if (l.dernierInteret >= jour) return;
  l.dernierInteret = jour;
  inscrire(l, jour, s, 'interets', INTERETS);
}

/** Change de jour : les intérêts manquants sont percés, le solde est archivé. Rend le solde clos. */
export function cloreJour(l: Livret, nouveauJour: number): number {
  percerInterets(l, l.jour, 86399);
  const solde = l.soldeJour;
  l.soldes.push(solde);
  if (l.soldes.length > 30) l.soldes.shift();
  l.soldeJour = 0;
  l.jour = nouveauJour;
  return solde;
}

export const enThermes = (m: number): number => m / 1000;
