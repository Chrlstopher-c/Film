// Liste de tous les sons : recette, niveau, distance de référence, réverbération, priorité.
import * as P from './percussions';
import * as S from './souffles';
import type { Recette } from './percussions';
import type { NomNappe } from './boucles';

export interface Fiche {
  /** Distance en mètres à laquelle le son est à son niveau nominal. */
  portee: number;
  /** Part envoyée dans la réverbération du lieu (0..1). */
  envoi: number;
  /** 0 (détail) à 10 (indispensable à la compréhension). */
  priorite: number;
  niveau: number;
}

export interface FicheCoup extends Fiche {
  /** Une recette, ou trois classes de poids (pas). */
  recettes: Recette[];
  variantes: number;
  /** Crête du tampon calculé. */
  crete: number;
  /** Répétitions par seconde quand on le joue en boucle. */
  cadence: number;
  /** Irrégularité de la cadence (0..1). */
  gigue: number;
  /** Écart de hauteur d'un coup à l'autre, si les micro-variations ne suffisent pas. */
  etendue?: number;
  /** Dispersion stéréo quand le son est répété : les coups ne viennent pas d'un seul point. */
  epars?: number;
}

const coup = (recettes: Recette | Recette[], variantes: number, niveau: number, portee: number, envoi: number, priorite: number, cadence = 1, gigue = 0.1, crete = 0.9): FicheCoup =>
  ({ recettes: Array.isArray(recettes) ? recettes : [recettes], variantes, niveau, portee, envoi, priorite, cadence, gigue, crete });

const lesPas = (s: 'pave' | 'tole' | 'grille' | 'escalier'): Recette[] => [P.pas(s, 0), P.pas(s, 1), P.pas(s, 2)];

export const COUPS = {
  marteau_leger: coup(P.marteauLeger, 5, 0.6, 5, 0.35, 5, 1.7, 0.12),
  marteau_lourd: coup(P.marteauLourd, 4, 0.75, 8, 0.4, 6, 0.8, 0.1),
  pilon: coup(P.pilon, 3, 1.0, 18, 0.45, 8, 0.38, 0.05),
  rivet: coup(P.rivet, 5, 0.55, 6, 0.35, 4, 6, 0.15),
  rivetage: coup(P.rivetage, 3, 0.65, 8, 0.35, 5, 0.3, 0.3),
  pas_pave: coup(lesPas('pave'), 4, 0.55, 2, 0.2, 3, 1.7, 0.08),
  pas_tole: coup(lesPas('tole'), 4, 0.45, 2.5, 0.3, 3, 1.7, 0.08),
  pas_grille: coup(lesPas('grille'), 4, 0.42, 2.5, 0.3, 3, 1.7, 0.08),
  pas_escalier: coup(lesPas('escalier'), 4, 0.48, 2.5, 0.35, 3, 1.5, 0.08),
  crampons: coup(P.crampons, 5, 0.4, 2, 0.15, 3, 1.5, 0.12),
  goutte: { ...coup(P.goutte, 6, 0.3, 1.5, 0.6, 1, 0.9, 0.75), etendue: 0.3, epars: 0.8 },
  tampon: coup(P.tamponLivret, 3, 0.65, 2, 0.2, 7, 0.4, 0.15),
  guichet: coup(P.guichet, 3, 0.55, 2.5, 0.25, 6, 0.3, 0.2),
  porte_fonte: coup(P.porteFonte, 3, 0.7, 5, 0.4, 6, 0.2, 0.2),
  porte_fonte_claque: coup(P.porteClaque, 3, 0.9, 8, 0.5, 7, 0.2, 0.2),
  cloche_tram: coup(P.clocheTram, 2, 0.55, 14, 0.35, 7, 0.25, 0.3),
  choc_tole: coup(P.chocTole, 4, 0.6, 5, 0.4, 4, 0.7, 0.4),
  choc_tuyau: coup(P.chocTuyau, 4, 0.55, 6, 0.45, 4, 1.4, 0.35),
  choc_grille: coup(P.chocGrille, 3, 0.55, 4, 0.35, 4, 0.7, 0.4),
  jet_vapeur_bref: coup(S.jetVapeur, 4, 0.55, 5, 0.3, 4, 0.5, 0.4),
  soupape: coup(S.soupape, 2, 0.7, 10, 0.4, 7, 0.2, 0.3),
  purge: coup(S.purge, 3, 0.8, 10, 0.4, 7, 0.15, 0.3),
  coup_piston: coup(S.coupPiston, 8, 0.75, 12, 0.3, 6, 2.5, 0.03),
  verin_course: coup(S.verin, 3, 0.55, 4, 0.25, 4, 0.4, 0.2),
  vanne_tour: coup(S.volantVanne, 3, 0.55, 3, 0.3, 6, 0.3, 0.15),
  tube_pneumatique: coup(S.tubePneumatique, 3, 0.55, 4, 0.3, 5, 0.2, 0.3),
  pelletage: coup(P.pelletage, 3, 0.65, 5, 0.3, 4, 0.42, 0.12),
  arc_bref: coup(S.arcElectrique, 4, 0.5, 6, 0.3, 5, 0.7, 0.8),
  sirene_equipe: coup(S.sireneEquipe, 1, 0.85, 60, 0.45, 9, 0.1, 0.05),
  cor_colosse: coup(S.corColosse, 1, 0.95, 90, 0.5, 9, 0.1, 0.1),
  dent: coup(P.dent, 8, 0.24, 2, 0.15, 2, 14, 0.06, 0.8),
  cliquet: coup(P.cliquet, 6, 0.4, 3, 0.2, 3, 7, 0.08),
  maillon: coup(P.maillon, 8, 0.25, 3, 0.2, 2, 12, 0.6, 0.8),
  tic: coup(P.battement(false), 4, 0.32, 1, 0.1, 3, 2.5, 0.004, 0.8),
  tac: coup(P.battement(true), 4, 0.3, 1, 0.1, 3, 2.5, 0.004, 0.8),
  coup_bielle: coup(P.coupBielle, 8, 0.5, 6, 0.3, 4, 3.2, 0.05),
  morceau_charbon: coup(P.bloc, 8, 0.25, 2, 0.15, 1, 6, 0.8, 0.8),
  contraction: { ...coup(P.contraction, 6, 0.36, 3, 0.4, 1, 1.1, 0.85, 0.7), etendue: 0.25, epars: 0.7 },
} satisfies Record<string, FicheCoup>;

export type NomCoup = keyof typeof COUPS;

export interface FicheNappe extends Fiche {
  /** Durée par défaut quand la nappe est jouée une seule fois. */
  duree: number;
}

const nappe = (niveau: number, portee: number, envoi: number, priorite: number, duree = 3): FicheNappe => ({ niveau, portee, envoi, priorite, duree });

export const NAPPES: Record<NomNappe, FicheNappe> = {
  jet_vapeur: nappe(0.5, 5, 0.3, 4, 1.5),
  fuite: nappe(0.3, 2.5, 0.2, 3, 3),
  piston: nappe(0.8, 12, 0.3, 7, 4),
  bielle: nappe(0.65, 6, 0.25, 5, 4),
  engrenage: nappe(0.6, 2.5, 0.15, 3, 3),
  echappement: nappe(0.8, 1, 0.1, 4, 3),
  treuil: nappe(0.6, 5, 0.3, 5, 3),
  dynamo: nappe(0.4, 4, 0.2, 4, 3),
  foyer: nappe(0.6, 3, 0.2, 5, 4),
  arc_electrique: nappe(0.45, 6, 0.3, 5, 1.5),
  verin: nappe(1.0, 4, 0.25, 4, 1.75),
  volant_vanne: nappe(1.0, 3, 0.3, 6, 2.7),
  foule: nappe(1.0, 8, 0.45, 4, 6),
  vent: nappe(1.0, 10, 0.1, 3, 6),
  grondement: nappe(0.34, 30, 0.05, 3, 6),
  conduites: nappe(0.6, 8, 0.4, 2, 6),
  lointain: nappe(1.1, 20, 0.8, 2, 12),
};

export type NomSon = NomCoup | NomNappe;

export const estCoup = (nom: string): nom is NomCoup => Object.prototype.hasOwnProperty.call(COUPS, nom);
export const estNappe = (nom: string): nom is NomNappe => Object.prototype.hasOwnProperty.call(NAPPES, nom);

/** Tous les noms jouables, pour les outils. */
export const NOMS_SONS = [...Object.keys(COUPS), ...Object.keys(NAPPES)] as NomSon[];
