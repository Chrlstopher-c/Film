/** Les individus : espèces, état, et la décision par besoins. */
import { CAPACITE_VAPEUR, PERTES_DEHORS, RAPPORT_CUVE_TRAVAIL, puissanceElectrique, MARCHE } from './energie.ts';
import type { Corps, Gabarit } from './energie.ts';
import { debutService, HEURE } from './horloge.ts';
import type { Livret } from './dette.ts';
import type { Marcheur } from './navigation.ts';

export type EspeceId = 'commun' | 'chauffeur' | 'soutier' | 'porteur' | 'ajusteur' | 'coursier' | 'veilleur'
  | 'grand_corps' | 'grosse_tete' | 'huissier' | 'vannier';

export interface Espece {
  id: EspeceId;
  nom: string;
  vitesse: number;    // m/s à plat, pleine pression (fiches BES-GAB)
  hauteur: number;    // m
  tournee: boolean;   // travaille en marchant de lieu en lieu
  metiers: string[];  // TRA-MET
  gabarit: Gabarit;
}

// Les tirages au travail (« local ») sont réglés pour que la semaine d'essai retombe sur K-A04, K-A05 et K-A07 :
// environ 8 injections et 2,3 caisses par jour, avec un poste à quelques pas de l'atelier.
const marche = (masse: number, coef: number): number => masse * 9.81 * coef * RAPPORT_CUVE_TRAVAIL;
const gab = (tirageTravail: number, coutMetre: number, moteursTravail: number, p: Partial<Gabarit> = {}): Gabarit => ({
  capaciteVapeur: CAPACITE_VAPEUR, capaciteBatterie: 300, pertes: PERTES_DEHORS, tirageTravail, coutMetre, coutMetreElec: 0, moteursTravail, ...p,
});

export const ESPECES: Record<EspeceId, Espece> = {
  commun: { id: 'commun', nom: 'gabarit commun', vitesse: 0.9, hauteur: 1.8, tournee: false,
    metiers: ['émailleur', 'trieur', 'soudeur-riveur', 'mouleur au sable', 'ébarbeur', 'emboutisseur', 'tourneur de vis', 'releveur de compteurs'],
    gabarit: gab(62, marche(145, 0.012), 0.62) },
  chauffeur: { id: 'chauffeur', nom: 'chauffeur', vitesse: 0.65, hauteur: 1.85, tournee: false, metiers: ['chauffeur'], gabarit: gab(100, marche(165, 0.012), 0.6) },
  soutier: { id: 'soutier', nom: 'soutier', vitesse: 0.4, hauteur: 1.35, tournee: false, metiers: ['soutier'], gabarit: gab(145, marche(190, 0.012), 0.75) },
  porteur: { id: 'porteur', nom: 'porteur', vitesse: 0.7, hauteur: 1.45, tournee: true, metiers: ['porteur'],
    gabarit: gab(110, marche(365, 0.015), 0.75, { capaciteVapeur: 2 * CAPACITE_VAPEUR, pertes: 2 * PERTES_DEHORS }) },
  ajusteur: { id: 'ajusteur', nom: 'ajusteur', vitesse: 0.5, hauteur: 1.75, tournee: false, metiers: ['ajusteur', 'mécanicien de dispensaire', 'graveur de cames'], gabarit: gab(55, marche(175, 0.012), 0.85) },
  coursier: { id: 'coursier', nom: 'coursier', vitesse: 4, hauteur: 2.05, tournee: true, metiers: ['coursier'],
    gabarit: gab(400, 408, 0.6, { capaciteVapeur: 762_000, capaciteBatterie: 150, pertes: 139 }) },
  veilleur: { id: 'veilleur', nom: 'veilleur de nuit', vitesse: 0.6, hauteur: 2.35, tournee: true, metiers: ['veilleur de nuit'],
    gabarit: gab(175, marche(290, 0.012), 0.85, { capaciteVapeur: 2 * CAPACITE_VAPEUR, pertes: 2 * PERTES_DEHORS }) },
  grand_corps: { id: 'grand_corps', nom: 'grand-corps', vitesse: 0.7, hauteur: 1.9, tournee: false, metiers: ['portefaix', 'apprenti'], gabarit: gab(75, marche(170, 0.012), 0.65) },
  grosse_tete: { id: 'grosse_tete', nom: 'grosse-tête', vitesse: 0.6, hauteur: 1.2, tournee: false, metiers: ['compteur de gaine', 'aide de guichet'], gabarit: gab(75, marche(70, 0.012), 0.7) },
  huissier: { id: 'huissier', nom: 'huissier de chaleur', vitesse: 1.1, hauteur: 2.05, tournee: false, metiers: ['huissier de chaleur'],
    gabarit: gab(0, 0, 0, { capaciteVapeur: 0, capaciteBatterie: 600, pertes: 0, coutMetreElec: 165 * 9.81 * 0.18 }) },
  vannier: { id: 'vannier', nom: 'vannier', vitesse: 0.7, hauteur: 1.9, tournee: false, metiers: ['vannier'],
    gabarit: gab(0, 6900, 0.5, { capaciteVapeur: 3_200_000, pertes: 180 }) },
};

export type EtatCorps = 'actif' | 'ralenti' | 'arrete' | 'saisi' | 'gele' | 'refondu';
export type Activite = 'aucune' | 'veille' | 'trajet' | 'travail' | 'file' | 'recharge' | 'social' | 'huile' | 'pause_eau' | 'flane' | 'secours';
export type But = 'aucun' | 'alcove' | 'travail' | 'recharge' | 'huile' | 'social' | 'flaner' | 'fuir' | 'secourir' | 'saisir' | 'vanne' | 'bureau';

export class Habitant implements Marcheur {
  id = 0;
  nom = '';
  raisonNom = '';
  matricule = '';
  espece: EspeceId = 'commun';
  serie = 'VII';
  anneeCoulee = 81;
  metier = '';
  logement = 0;       // indice de lieu
  travail = -1;       // indice de lieu, -1 = sans numéro
  equipe = 0;         // 0 Allume, 1 Couve
  vague = 1;          // sifflet 1..6
  traits: string[] = [];
  couverture = true;
  sociable = 0.5;

  etat: EtatCorps = 'actif';
  activite: Activite = 'aucune';
  but: But = 'aucun';
  cibleLieu = -1;
  cibleHabitant = -1;
  poste = -1;         // poste visé
  evitePoste = -1;    // poste qui n'avait rien à vendre
  eviteJusqua = 0;
  cadence = 1;

  corps!: Corps;
  livret!: Livret;

  // déplacement
  x = 0; y = 0; z = 0; cap = 0; noeud = 0;
  chemin: number[] = [];
  iChemin = 0; s = 0; decalage = 0; attente = 0; placeX = 0; placeZ = 0; metres = 0; vitesse = 0;
  immobile = false;
  range = false;      // corps gelé tiré hors d'une voie : il reste en (x, z)
  allure = 0;         // m/s permis au pas en cours
  place = -1;         // place debout ou niche dans le lieu lieuPlace
  lieuPlace = -1;
  seuilCaisse = 0.3;  // part de batterie sous laquelle il prend une caisse au poste

  tMaj = 0;           // dernière mise à jour de son esprit (s de jeu)
  tActivite = 0;      // début de l'état en cours
  minuterie = 0;      // s de jeu restantes pour l'activité
  presence = 0;       // s de service accomplies
  huileJour = -1;
  pauseJour = -1;
  loyerJour = -1;
  cleJour = -1;
  joursSansJournee = 0;
  journeeFaite = false;
}

/** Ce qu'un habitant perçoit au moment de choisir. L'objet est réutilisé : pas d'allocation. */
export interface Situation {
  heure: number;            // 0..24
  jourService: number;      // numéro du service en cours ou passé
  metresVersPoste: number;
  sVersPoste: number;       // s de jeu pour y marcher
  sVersTravail: number;
  posteUtile: boolean;
  menace: boolean;          // l'huissier le cherche et approche
}

export function phaseService(h: Habitant, heure: number): number {
  return (heure - debutService(h.equipe, h.vague) + 24) % 24;
}

const borne = (v: number, a: number, b: number): number => (v < a ? a : v > b ? b : v);

/** Part de cuve sous laquelle il faut partir au poste : de quoi y marcher, attendre, avec marge. */
export function seuilVapeur(h: Habitant, g: Gabarit, s: Situation): number {
  if (g.capaciteVapeur === 0) return 0;
  const besoin = (g.coutMetre + g.pertes / ESPECES[h.espece].vitesse) * s.metresVersPoste * 1.3 + g.pertes * 2400;
  const prudence = h.traits.includes('prudent') ? 0.06 : h.traits.includes('econome') ? -0.03 : 0;
  return borne(besoin / g.capaciteVapeur + prudence, 0.12, 0.6);
}

export function seuilBatterie(h: Habitant, g: Gabarit, s: Situation): number {
  const marche = s.metresVersPoste / ESPECES[h.espece].vitesse;
  const wh = (puissanceElectrique(g, MARCHE) * (marche * 1.3 + 1800)) / 3600 + (g.coutMetreElec * s.metresVersPoste * 1.3) / 3600;
  return borne(wh / g.capaciteBatterie, 0.12, 0.5);
}

/** Décision par besoins, du plus pressant au moins pressant. */
export function decider(h: Habitant, s: Situation): But {
  const g = ESPECES[h.espece].gabarit;
  const c = h.corps;
  const vap = g.capaciteVapeur > 0 ? c.vapeur / g.capaciteVapeur : 1;
  const bat = c.batterie / g.capaciteBatterie;
  if (s.menace) return 'fuir';
  const phase = phaseService(h, s.heure);
  if (s.posteUtile) {
    if (vap < seuilVapeur(h, g, s) || bat < seuilBatterie(h, g, s)) return 'recharge';
    if (h.but === 'recharge' && (h.activite === 'trajet' || h.activite === 'file')) return 'recharge';
  }
  if (h.travail >= 0) {
    if (phase < 12) return 'travail';
    const avant = (24 - phase) * HEURE;
    // « Le matin, file au poste, injection et échange » (VIE-JOUR), puis le trajet.
    const plein = vap >= 0.8 || !s.posteUtile;
    if (avant <= s.sVersTravail + 600) return 'travail';
    if (phase >= 15 && avant <= s.sVersTravail + s.sVersPoste + 4200 && !plein) return 'recharge';
    if (phase < 15) { // trois heures à soi : se graisser une fois, puis la buvette ou l'alcôve
      if (h.huileJour !== s.jourService) return 'huile';
      return h.sociable > 0.4 ? 'social' : 'alcove';
    }
    // avant la veille : une nuit d'alcôve couverte mange près des deux tiers d'une charge
    if (phase < 16.5 && vap < 0.7 && s.posteUtile) return 'recharge';
    return 'alcove';
  }
  // Sans numéro : marcher remonte le ressort, puis veiller longtemps pour épargner.
  if (phase < 7) return 'flaner';
  if (phase < 12) return h.sociable > 0.5 ? 'social' : 'flaner';
  if (vap < 0.6 && phase < 14 && s.posteUtile) return 'recharge';
  return 'alcove';
}
