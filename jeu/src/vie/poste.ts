/** Le poste de recharge : râtelier de 12 caisses (K-P03), file, arrêt de 4 minutes en étapes nommées (ENE-POSTE-RIT), tampon de vapeur. */
import { BATTERIE_WH, CAPACITE_VAPEUR, echangerBatterie, injecter, remplirEau } from './energie.ts';
import type { Corps, Gabarit } from './energie.ts';
import { ECHANGE, INJECTION, inscrire, percerInterets } from './dette.ts';
import type { Livret } from './dette.ts';
import { TENSION_COUPURE } from './reseau.ts';
import type { Rue } from './reseau.ts';
import type { Publier } from './evenements.ts';

export const NB_CAISSES = 12;
export const DUREE_CHARGE = 7 * 3600;           // K-P05
export const ABSORBE_PAR_CAISSE = 460 / 300;    // Wh pris au réseau par Wh rendu
export const DUREE_AVEC_ECHANGE = 240;          // K-P02
export const DUREE_INJECTION_SEULE = 175;
export const TAMPON_CHARGES = 7;                // charges complètes sans la Veine
const DEMI_CHARGES = 7;
const RECHARGE_TAMPON = 120;                    // s de jeu pour recomprimer une charge
const SEUIL_PLEINE = 0.99 * BATTERIE_WH;

export interface Etape { s: number; nom: string }
const ETAPES_ECHANGE: Etape[] = [
  { s: 0, nom: 'adossement' }, { s: 6, nom: 'livret' }, { s: 9, nom: 'lecture_cadrans' }, { s: 12, nom: 'saisie_caisse' },
  { s: 14, nom: 'deverrouillage' }, { s: 15, nom: 'extraction' }, { s: 22, nom: 'noria' }, { s: 26, nom: 'brossage' },
  { s: 39, nom: 'epreuve' }, { s: 47, nom: 'amenee' }, { s: 59, nom: 'engagement' }, { s: 72, nom: 'lance' },
  { s: 80, nom: 'temps_bas' }, { s: 84, nom: 'contact' }, { s: 105, nom: 'graissage_cornes' }, { s: 160, nom: 'temps_haut' },
  { s: 225, nom: 'fermeture' }, { s: 231, nom: 'poincon' }, { s: 233, nom: 'purge' }, { s: 235, nom: 'retrait' }, { s: 239, nom: 'depart' },
];
const ETAPES_INJECTION: Etape[] = [
  { s: 0, nom: 'adossement' }, { s: 6, nom: 'livret' }, { s: 9, nom: 'lecture_cadrans' }, { s: 10, nom: 'lance' },
  { s: 15, nom: 'temps_bas' }, { s: 95, nom: 'temps_haut' }, { s: 163, nom: 'fermeture' }, { s: 166, nom: 'poincon' },
  { s: 168, nom: 'purge' }, { s: 170, nom: 'retrait' }, { s: 174, nom: 'depart' },
];

export interface Client { id: number; corps: Corps; livret: Livret; espece?: string }

export interface Poste {
  id: number;
  noeud: number;
  rue: number;
  caisses: number[];       // Wh dans chaque case de la noria
  file: number[];          // identifiants, le premier est le prochain
  client: number;          // identifiant adossé, -1 si libre
  s: number;               // secondes dans l'arrêt en cours
  etape: number;
  avecEchange: boolean;
  avecInjection: boolean;
  caisseChoisie: number;
  tampon: number;          // charges en réserve (7), puis demi-charges (-7)
  rechargeTampon: number;
  enPanne: boolean;
  arrets: number;
  echanges: number;
  injections: number;
  kgFactures: number;
  joulesVendus: number;
  whAbsorbes: number;      // pris au réseau électrique
}

export function creerPoste(id: number, noeud: number, rue: number, caisses?: number[]): Poste {
  return {
    id, noeud, rue, caisses: caisses ?? new Array(NB_CAISSES).fill(BATTERIE_WH), file: [], client: -1, s: 0, etape: 0,
    avecEchange: false, avecInjection: false, caisseChoisie: -1, tampon: TAMPON_CHARGES, rechargeTampon: 0, enPanne: false,
    arrets: 0, echanges: 0, injections: 0, kgFactures: 0, joulesVendus: 0, whAbsorbes: 0,
  };
}

/** Charge les caisses tant que la ligne tient (7 h de vide à plein). */
export function chargerRatelier(p: Poste, dt: number, rue: Rue): void {
  if (rue.tension < TENSION_COUPURE) return;
  const gain = (BATTERIE_WH / DUREE_CHARGE) * dt;
  const c = p.caisses;
  for (let i = 0; i < NB_CAISSES; i++) {
    if (c[i] >= BATTERIE_WH) continue;
    const g = c[i] + gain > BATTERIE_WH ? BATTERIE_WH - c[i] : gain;
    c[i] += g; p.whAbsorbes += g * ABSORBE_PAR_CAISSE;
  }
}

export function meilleureCaisse(p: Poste): number {
  let m = 0;
  for (let i = 1; i < NB_CAISSES; i++) if (p.caisses[i] > p.caisses[m]) m = i;
  return m;
}

/** Caisse qu'on accepte de donner : pleine en service normal ; à plus de moitié si la ligne est coupée. */
export function caisseDisponible(p: Poste, rue: Rue): number {
  const m = meilleureCaisse(p);
  return p.caisses[m] >= (rue.tension < TENSION_COUPURE ? 0.5 * BATTERIE_WH : SEUIL_PLEINE) ? m : -1;
}

/** Part d'une charge que le poste peut livrer maintenant : 1, 0,48 (demi-charge) ou 0. */
export function livraisonVapeur(p: Poste): number { return p.tampon > 0 ? 1 : p.tampon > -DEMI_CHARGES ? 0.48 : 0; }

/** Puise une charge (secours d'un corps arrêté). Rend les joules obtenus. */
export function puiserVapeur(p: Poste, joules: number): number {
  const part = livraisonVapeur(p);
  if (part <= 0) return 0;
  p.tampon -= 1; p.joulesVendus += joules * part;
  return joules * part;
}

/** Commence l'arrêt du client, qui doit être en tête de file. Rend faux si le poste n'a rien à lui vendre. */
export function commencerArret(p: Poste, client: Client, g: Gabarit, rue: Rue, jour: number, s: number, publier: Publier, t: number): boolean {
  const c = client.corps;
  const veutCaisse = c.batterie < 0.3 * g.capaciteBatterie;
  const caisse = veutCaisse ? caisseDisponible(p, rue) : -1;
  const vapeur = g.capaciteVapeur > 0 && c.vapeur < 0.8 * g.capaciteVapeur && livraisonVapeur(p) > 0;
  if (caisse < 0 && !vapeur) return false;
  p.client = client.id; p.s = 0; p.etape = 0;
  p.avecEchange = caisse >= 0; p.avecInjection = vapeur; p.caisseChoisie = caisse;
  percerInterets(client.livret, jour, s);
  publier({ type: 'arret_debut', t, poste: p.id, habitant: client.id, valeur: dureeArret(p) });
  return true;
}

export function dureeArret(p: Poste): number { return p.avecEchange ? DUREE_AVEC_ECHANGE : DUREE_INJECTION_SEULE; }
export function etapesArret(p: Poste): readonly Etape[] { return p.avecEchange ? ETAPES_ECHANGE : ETAPES_INJECTION; }
export function nomEtape(p: Poste): string { return p.client < 0 ? '' : etapesArret(p)[p.etape].nom; }

/** Fait avancer l'arrêt en cours. Rend vrai quand le client peut partir. */
export function avancerArret(p: Poste, client: Client, g: Gabarit, dt: number, jour: number, sJour: number, publier: Publier, t: number): boolean {
  const etapes = etapesArret(p);
  const s0 = p.s;
  const s1 = s0 + dt;
  p.s = s1;
  if (p.avecInjection) {
    // 150 s d'injection (K-P02), en deux temps
    const debut = p.avecEchange ? 80 : 15;
    const recouvre = Math.min(s1, debut + 150) - Math.max(s0, debut);
    if (recouvre > 0) p.joulesVendus += injecter(client.corps, g, (g.capaciteVapeur * livraisonVapeur(p) * recouvre) / 150);
  }
  while (p.etape + 1 < etapes.length && etapes[p.etape + 1].s <= s1) {
    p.etape++;
    const nom = etapes[p.etape].nom;
    publier({ type: 'arret_etape', t, poste: p.id, habitant: client.id, nom });
    if (nom === 'contact' && p.caisseChoisie >= 0) {
      const i = p.caisseChoisie;
      p.caisses[i] = echangerBatterie(client.corps, p.caisses[i]);
      p.echanges++; p.caisseChoisie = -1;
      inscrire(client.livret, jour, sJour, 'echange', Math.round(ECHANGE * (g.capaciteBatterie / BATTERIE_WH)));
      publier({ type: 'echange', t, poste: p.id, habitant: client.id });
    }
    if (nom === 'poincon' && p.avecInjection) {
      const part = g.capaciteVapeur / CAPACITE_VAPEUR; // 1 th par charge standard
      // Le veilleur ne paie qu'une charge de ses deux cuves : la Fonderie prend l'autre et la répercute (BES-GAB-VEIL).
      const prix = client.espece === 'veilleur' ? INJECTION : INJECTION * part;
      inscrire(client.livret, jour, sJour, 'injection', Math.round(prix));
      p.kgFactures += part; p.injections++; p.tampon -= 1;
      publier({ type: 'injection', t, poste: p.id, habitant: client.id });
    }
  }
  if (s1 < dureeArret(p)) return false;
  remplirEau(client.corps);
  p.arrets++; p.client = -1; p.s = 0; p.etape = 0;
  publier({ type: 'arret_fin', t, poste: p.id, habitant: client.id });
  return true;
}

/** Râtelier, tampon et état de panne. L'arrêt du client est mené par avancerArret. */
export function avancerPoste(p: Poste, dt: number, rue: Rue, publier: Publier, t: number): void {
  chargerRatelier(p, dt, rue);
  if (rue.veine >= 8 && p.tampon < TAMPON_CHARGES) {
    p.rechargeTampon += dt;
    while (p.rechargeTampon >= RECHARGE_TAMPON && p.tampon < TAMPON_CHARGES) {
      p.rechargeTampon -= RECHARGE_TAMPON;
      p.tampon = p.tampon < 0 ? 1 : p.tampon + 1;
    }
  } else p.rechargeTampon = 0;
  const panne = livraisonVapeur(p) === 0 || rue.tension < TENSION_COUPURE;
  if (panne !== p.enPanne) {
    p.enPanne = panne;
    publier({ type: panne ? 'poste_en_panne' : 'poste_retabli', t, poste: p.id, rue: rue.id });
  }
}
