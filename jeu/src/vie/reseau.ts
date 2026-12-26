/** Pression par rue : Artère 16 bar, Veine 10, Capillaire 4 (K-N06). Une vanne fermée éteint les lampes, les postes puis les alcôves. */
import type { Publier } from './evenements.ts';

export const ARTERE = 16;
export const VEINE = 10;
export const CAPILLAIRE = 4;
export const TENSION = 110;        // K-N07
export const TENSION_COUPURE = 95; // le coupe-ligne du poste lâche sous ce seuil
const TAU_CHUTE = 600;    // s de jeu : la vapeur enfermée se condense
const TAU_MONTEE = 180;
const TAU_ALCOVE = 5400;  // les murs gardent la chaleur plus d'une heure

export interface Rue {
  id: number;
  nom: string;
  vanneOuverte: boolean;
  veine: number;       // bar
  capillaire: number;  // bar
  tension: number;     // V, dynamo de rue entraînée par la Veine
  lumiere: number;     // 0..1, intensité des lampes
  temperatureAlcove: number; // °C
}

export class Reseau {
  rues: Rue[];
  /** Pression de l'Artère au départ du quartier. La baisser fait tomber tout le quartier. */
  artere: number;
  constructor(noms: string[]) {
    this.artere = ARTERE;
    this.rues = noms.map((nom, id) => ({
      id, nom, vanneOuverte: true, veine: VEINE, capillaire: CAPILLAIRE, tension: TENSION, lumiere: 1, temperatureAlcove: 20,
    }));
  }
  fermer(rue: number, t: number, publier: Publier): void {
    const r = this.rues[rue];
    if (!r || !r.vanneOuverte) return;
    r.vanneOuverte = false;
    publier({ type: 'vanne_fermee', t, rue });
  }
  ouvrir(rue: number, t: number, publier: Publier): void {
    const r = this.rues[rue];
    if (!r || r.vanneOuverte) return;
    r.vanneOuverte = true;
    publier({ type: 'vanne_ouverte', t, rue });
  }
  avancer(dt: number, dehors: number): void {
    const source = Math.min(VEINE, (this.artere * VEINE) / ARTERE);
    for (let i = 0; i < this.rues.length; i++) {
      const r = this.rues[i];
      const cible = r.vanneOuverte ? source : 0;
      const tau = cible > r.veine ? TAU_MONTEE : TAU_CHUTE;
      r.veine += (cible - r.veine) * (1 - Math.exp(-dt / tau));
      r.capillaire = r.veine < CAPILLAIRE ? r.veine : CAPILLAIRE;
      const k = r.veine >= 8 ? 1 : r.veine <= CAPILLAIRE ? 0 : (r.veine - CAPILLAIRE) / 4;
      r.tension = TENSION * (k >= 1 ? 1 : 0.6 + 0.4 * k) * (r.veine > 1 ? 1 : 0);
      r.lumiere = k;
      const chaud = r.capillaire >= 3 ? 20 : dehors + ((20 - dehors) * r.capillaire) / 3;
      r.temperatureAlcove += (chaud - r.temperatureAlcove) * (1 - Math.exp(-dt / TAU_ALCOVE));
    }
  }
}

/** Température extérieure (K-V04) : creux vers 2 h, les nuits de grand froid descendent à -25 °C. */
export function temperatureDehors(t: number): number {
  const jour = Math.floor((t - 43200) / 86400); // change à midi : une nuit entière garde son froid
  const h = (t % 86400) / 3600;
  const x = Math.sin(jour * 12.9898) * 43758.5453;
  const rigueur = x - Math.floor(x); // 0..1, propre à chaque nuit
  const nuit = 0.5 + 0.5 * Math.cos(((h - 2) * Math.PI) / 12);
  return -4 - nuit * (10 + 11 * rigueur * rigueur);
}
