/** Les quatre réserves d'un corps : vapeur (accumulateur), courant (batterie), ressort (barillet), eau de tête. Tout vient de K-E, K-T, K-V04. */

export const CAPACITE_VAPEUR = 1_650_000; // J stockés par charge, K-E01 à K-E04
export const PERTES_DEHORS = 140;         // W à l'arrêt par -9 °C, K-E08
export const RAPPORT_CUVE_TRAVAIL = 17.2; // J pris à la cuve par J mécanique (convention BES-GAB)
export const BATTERIE_WH = 300;           // K-E10
export const ORGANES_W = 12;              // K-E11
export const MOTEURS_W = 45;              // K-E11
export const RESSORT_S = 30 * 3600;       // K-E13
export const TOUR_DE_CLE_S = RESSORT_S / 40; // K-E14 : 40 tours pour 30 h
export const EAU_G = 500;                 // K-T04
export const EAU_G_PAR_H = 60;            // K-T02
/** Au-delà de ce délai à froid, l'eau gèle et ouvre les coutures (AUT-NRJ-ACCU, 22 h à -9 °C après 3 h 20). */
export const DELAI_GEL_S = 22 * 3600;

export const VEILLE = 0;  // alcôve, moteurs coupés
export const REPOS = 1;   // debout sans rien forcer
export const MARCHE = 2;
export const TRAVAIL = 3;
export const BORNE = 4;   // adossé au poste ou dans la file
export type Effort = 0 | 1 | 2 | 3 | 4;

/** Ce qui distingue une espèce pour la physique. */
export interface Gabarit {
  capaciteVapeur: number;  // J, 0 si pas d'accumulateur
  capaciteBatterie: number;// Wh
  pertes: number;          // W dehors à -9 °C
  tirageTravail: number;   // W pris à la cuve en moyenne pendant le travail
  coutMetre: number;       // J pris à la cuve par mètre parcouru
  coutMetreElec: number;   // J électriques par mètre (machines sans vapeur)
  moteursTravail: number;  // fraction des 45 W de moteurs pendant le travail
}

export interface Corps {
  vapeur: number;   // J utiles restants
  batterie: number; // Wh
  ressort: number;  // s
  eau: number;      // g
  froidDepuis: number; // secondes passées cuve vide
  // Comptes cumulés, pour fermer les bilans
  vapeurRecue: number;
  chaleurPerdue: number;
  travailTire: number;
  elecRecue: number; // Wh (solde des échanges)
  elecTiree: number; // Wh
}

export function creerCorps(g: Gabarit, partVapeur: number, partBatterie: number, ressort = RESSORT_S): Corps {
  return {
    vapeur: g.capaciteVapeur * partVapeur, batterie: g.capaciteBatterie * partBatterie, ressort, eau: EAU_G, froidDepuis: 0,
    vapeurRecue: 0, chaleurPerdue: 0, travailTire: 0, elecRecue: 0, elecTiree: 0,
  };
}

/** Pertes d'une cuve standard (W) selon l'air autour : 188 W à -25, 140 à -9, 117 à 20 ; une couverture les divise par trois (VIE-LOGIS). */
export function pertesCuve(temperature: number, couvert: boolean): number {
  let w = temperature <= -9 ? PERTES_DEHORS + (-9 - temperature) * 3 : PERTES_DEHORS - (temperature + 9) * (23 / 29);
  if (w < 90) w = 90;
  return couvert ? w / 3 : w;
}

export function puissanceElectrique(g: Gabarit, effort: Effort): number {
  if (effort === MARCHE) return ORGANES_W + MOTEURS_W;
  if (effort === TRAVAIL) return ORGANES_W + MOTEURS_W * g.moteursTravail;
  if (effort === REPOS) return ORGANES_W + MOTEURS_W * 0.15;
  return ORGANES_W;
}

/**
 * Consomme pendant `dt` secondes d'horloge passées sur place, plus un trajet de `metres` qui a duré `dureeMarche` secondes
 * physiques (mètres / vitesse). L'horloge est accélérée, pas la physique : un trajet se paie à la distance. Sans allocation.
 */
export function consommer(c: Corps, g: Gabarit, dt: number, effort: Effort, temperature: number, couvert: boolean,
  metres = 0, dureeMarche = 0, dehors = temperature): void {
  if (g.capaciteVapeur > 0) {
    let perte = (pertesCuve(temperature, couvert) * dt + pertesCuve(dehors, false) * dureeMarche) * (g.pertes / PERTES_DEHORS);
    if (perte > c.vapeur) perte = c.vapeur;
    c.vapeur -= perte; c.chaleurPerdue += perte;
    let tire = (effort === TRAVAIL ? g.tirageTravail * dt : 0) + g.coutMetre * metres;
    if (tire > c.vapeur) tire = c.vapeur;
    c.vapeur -= tire; c.travailTire += tire;
    c.froidDepuis = c.vapeur <= 0 ? c.froidDepuis + dt : 0;
  }
  let wh = (puissanceElectrique(g, effort) * dt + puissanceElectrique(g, MARCHE) * dureeMarche + g.coutMetreElec * metres) / 3600;
  if (wh > c.batterie) wh = c.batterie;
  c.batterie -= wh; c.elecTiree += wh;
  // Le barillet se remonte par la marche (K-E14) ; immobile, il se détend d'une seconde par seconde.
  c.ressort += metres * 120;
  if (effort !== TRAVAIL) c.ressort -= dt;
  if (c.ressort > RESSORT_S) c.ressort = RESSORT_S; else if (c.ressort < 0) c.ressort = 0;
  c.eau -= (EAU_G_PAR_H / 3600) * dt * (effort === VEILLE ? 0.4 : 1);
  if (c.eau < 0) c.eau = 0;
}

/** Pression absolue de l'accumulateur, de 4 bar (vide utile, K-E02) à 16 bar (plein, K-E01). */
export function pressionCuve(c: Corps, g: Gabarit): number {
  return g.capaciteVapeur > 0 ? 4 + 12 * (c.vapeur / g.capaciteVapeur) : 0;
}

/** Cadence du corps, de 0 (arrêté) à 1. Sous 9 bar il ralentit ; à 4 bar il s'arrête (AUT-NRJ-CADR). */
export function cadence(c: Corps, g: Gabarit): number {
  if (c.batterie <= 0 || c.ressort <= 0) return 0;
  let k = 1;
  if (g.capaciteVapeur > 0) {
    if (c.vapeur <= 0) return 0;
    const p = 4 + 12 * (c.vapeur / g.capaciteVapeur);
    if (p < 9) k = 0.35 + 0.65 * ((p - 4) / 5);
  }
  if (c.batterie < 0.05 * g.capaciteBatterie) k *= 0.7;
  if (c.ressort < 7200) k *= 0.8;
  if (c.eau <= 0) k *= 0.6;
  return k;
}

export function causeArret(c: Corps, g: Gabarit): 'froid' | 'batterie' | 'ressort' | '' {
  if (c.ressort <= 0) return 'ressort';
  if (c.batterie <= 0) return 'batterie';
  return g.capaciteVapeur > 0 && c.vapeur <= 0 ? 'froid' : '';
}

/** Ajoute de la vapeur achetée ; rend la quantité réellement entrée. */
export function injecter(c: Corps, g: Gabarit, joules: number): number {
  const j = Math.max(0, Math.min(joules, g.capaciteVapeur - c.vapeur));
  c.vapeur += j; c.vapeurRecue += j;
  if (c.vapeur > 0) c.froidDepuis = 0;
  return j;
}

/** Échange de caisse : rend les Wh de la caisse retirée. */
export function echangerBatterie(c: Corps, wh: number): number {
  const ancienne = c.batterie;
  c.batterie = wh; c.elecRecue += wh - ancienne;
  return ancienne;
}

export function remonter(c: Corps, tours: number): void { c.ressort = Math.min(RESSORT_S, c.ressort + tours * TOUR_DE_CLE_S); }
export function remplirEau(c: Corps): void { c.eau = EAU_G; }
