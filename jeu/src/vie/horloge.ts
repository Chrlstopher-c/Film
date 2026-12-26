/** Jour de 24 h. Par défaut un jour de jeu dure 48 min réelles. Deux équipes de 12 h, six sifflets à chaque relève. */
import type { Publier, TypeEvenement } from './evenements.ts';

export const JOUR = 86400;
export const HEURE = 3600;
export const DUREE_JOUR_REELLE = 48 * 60;
export const ALLUME = 0;
export const COUVE = 1;

/** Heure (en h) où commence le service d'une vague (1..6) d'une équipe. Six sifflets, un tous les quarts d'heure. */
export function debutService(equipe: number, vague: number): number {
  return (5.25 + 0.25 * (vague - 1) + (equipe === COUVE ? 12 : 0)) % 24;
}

interface Rendezvous { s: number; type: TypeEvenement; valeur: number; nom: string }

const PROGRAMME: Rendezvous[] = (() => {
  const p: Rendezvous[] = [];
  const poser = (h: number, type: TypeEvenement, valeur = 0, nom = ''): void => { p.push({ s: Math.round(h * HEURE), type, valeur, nom }); };
  for (let h = 0; h < 24; h++) poser(h, 'heure', h);
  poser(0, 'jour');
  poser(5, 'purges');
  poser(5, 'criee');
  for (let v = 1; v <= 6; v++) {
    poser(debutService(ALLUME, v), 'sirene', v, 'allume');
    poser(debutService(COUVE, v), 'sirene', v, 'couve');
  }
  poser(14, 'pause_eau', 0, 'allume');
  poser(2, 'pause_eau', 0, 'couve');
  poser(17.75, 'tour_mort', 0, 'allume');
  poser(5.75, 'tour_mort', 0, 'couve');
  poser(22, 'porte');
  return p.sort((a, b) => a.s - b.s);
})();

export class Horloge {
  /** Secondes de jeu écoulées depuis le jour 0 à minuit. */
  t: number;
  /** Durée réelle d'un jour de jeu, en secondes. */
  dureeJour: number;
  constructor(heureDepart = 5, dureeJour = DUREE_JOUR_REELLE) { this.t = heureDepart * HEURE; this.dureeJour = dureeJour; }
  /** Secondes de jeu par seconde réelle (30 par défaut). */
  get echelle(): number { return JOUR / this.dureeJour; }
  get jour(): number { return Math.floor(this.t / JOUR); }
  /** Heure du jour, réelle, 0..24. */
  get heure(): number { return (this.t % JOUR) / HEURE; }
  texte(): string {
    const m = Math.floor((this.t % JOUR) / 60);
    return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
  }
  /** Avance de dtJeu secondes et publie les rendez-vous franchis. */
  avancer(dtJeu: number, publier: Publier): void {
    const t0 = this.t;
    const t1 = t0 + dtJeu;
    this.t = t1;
    for (let base = Math.floor(t0 / JOUR) * JOUR; base <= t1; base += JOUR) {
      for (let i = 0; i < PROGRAMME.length; i++) {
        const r = PROGRAMME[i];
        const quand = base + r.s;
        if (quand > t1) break;
        if (quand > t0) publier({ type: r.type, t: quand, valeur: r.valeur, nom: r.nom });
      }
    }
  }
}
