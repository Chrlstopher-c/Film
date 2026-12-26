/** Peuple un quartier de façon cohérente : espèces, logements près du travail, deux équipes, noms conformes à R-A07 à R-A09. */
import table from '../../donnees/noms.json' with { type: 'json' };
import { creerCorps } from './energie.ts';
import { creerLivret, detteSelonAge } from './dette.ts';
import { ESPECES, Habitant } from './habitants.ts';
import type { EspeceId } from './habitants.ts';
import type { Hasard } from './hasard.ts';
import type { Arete, Noeud } from './navigation.ts';

export type TypeLieu = 'alcove' | 'atelier' | 'poste' | 'estaminet' | 'fontaine' | 'criee' | 'bureau' | 'vannes';
export interface Lieu {
  type: TypeLieu;
  noeud: number;
  rue: number;
  places?: number;       // alcôve : niches, chacune partagée entre les deux quarts
  nom?: string;
  especes?: EspeceId[];  // atelier : qui il emploie
}
export interface Quartier {
  nom: string;
  rues: string[];
  noeuds: Noeud[];
  aretes: Arete[];
  lieux: Lieu[];
  population: {
    nombre: number;
    parts?: Partial<Record<EspeceId, number>>;
    chomage?: number;    // part sans numéro de métier
    noms?: { nom: string; raison: string }[];
  };
}

export const PARTS_PRESSES: Partial<Record<EspeceId, number>> = {
  commun: 0.42, chauffeur: 0.11, soutier: 0.07, porteur: 0.09, ajusteur: 0.09, coursier: 0.07, veilleur: 0.04, grand_corps: 0.06, grosse_tete: 0.05,
};

/** Répartition exacte par plus grands restes. */
function repartir(n: number, parts: Partial<Record<EspeceId, number>>): EspeceId[] {
  const ids = Object.keys(parts) as EspeceId[];
  const total = ids.reduce((a, k) => a + (parts[k] ?? 0), 0);
  const quota = ids.map(k => (n * (parts[k] ?? 0)) / total);
  const entier = quota.map(Math.floor);
  const ordre = ids.map((_, i) => i).sort((a, b) => (quota[b] - entier[b]) - (quota[a] - entier[a]) || a - b);
  let reste = n - entier.reduce((a, b) => a + b, 0);
  for (let i = 0; reste > 0; i++, reste--) entier[ordre[i % ordre.length]]++;
  const l: EspeceId[] = [];
  ids.forEach((k, i) => { for (let j = 0; j < entier[i]; j++) l.push(k); });
  return l;
}

const SERIES: [string, number, number, number][] = [['III', 48, 56, 0.15], ['IV', 57, 63, 0.1], ['V', 64, 72, 0.15], ['VI', 73, 80, 0.2], ['VII', 81, 93, 0.4]];
const initiale = (nom: string): string => nom.replace(/^(Le |La |L'|L’)/, '').charAt(0).toUpperCase();

export function genererHabitants(q: Quartier, hasard: Hasard, distances: (noeud: number) => Float32Array): Habitant[] {
  const lieux = q.lieux;
  const alcoves: number[] = [], ateliers: number[] = [];
  lieux.forEach((l, i) => { if (l.type === 'alcove') alcoves.push(i); else if (l.type === 'atelier') ateliers.push(i); });
  if (alcoves.length === 0) throw new Error('quartier sans alcôve : une foule a un endroit où dormir (R-F03)');
  const n = q.population.nombre;
  const especes = hasard.melanger(repartir(n, q.population.parts ?? PARTS_PRESSES));
  const noms = hasard.melanger((q.population.noms ?? table.noms).slice());
  const libres = [alcoves.map(i => lieux[i].places ?? 4), alcoves.map(i => lieux[i].places ?? 4)];
  const employes = ateliers.map(() => [0, 0]);
  const matricules = new Set<string>(['0417', '0009', '0908', '0046', '0010']); // 0417, les fiches, l'Huissier et le Vannier
  const scenes = new Set<string>(); // « atelier:équipe:initiale » déjà prises (R-A09)
  const habitants: Habitant[] = [];

  for (let id = 0; id < n; id++) {
    const h = new Habitant();
    h.id = id;
    h.espece = especes[id];
    const e = ESPECES[h.espece];
    h.equipe = h.espece === 'veilleur' ? 1 : id % 2;
    h.vague = 1 + hasard.entier(6);
    h.metier = e.metiers[hasard.entier(e.metiers.length)];
    const chomeur = h.espece !== 'veilleur' && h.espece !== 'coursier' && hasard.chance(q.population.chomage ?? 0.05);

    // Travail : l'atelier qui emploie l'espèce et où il reste le plus de place ; les métiers de tournée partent de chez eux.
    if (!chomeur && !e.tournee) {
      let choix = -1, mieux = Infinity;
      for (let k = 0; k < ateliers.length; k++) {
        const l = lieux[ateliers[k]];
        if (l.especes && !l.especes.includes(h.espece)) continue;
        const taux = (employes[k][h.equipe] + hasard.reel()) / (l.places ?? 8);
        if (taux < mieux) { mieux = taux; choix = k; }
      }
      if (choix >= 0) { employes[choix][h.equipe]++; h.travail = ateliers[choix]; }
    }

    // Logement : la niche libre la plus proche du travail, partagée avec l'autre quart.
    const d = h.travail >= 0 ? distances(lieux[h.travail].noeud) : null;
    let meilleur = -1, cout = Infinity;
    for (let k = 0; k < alcoves.length; k++) {
      if (libres[h.equipe][k] <= 0) continue;
      const c = d ? d[lieux[alcoves[k]].noeud] + hasard.reel() * 40 : hasard.reel();
      if (c < cout) { cout = c; meilleur = k; }
    }
    if (meilleur < 0) meilleur = hasard.entier(alcoves.length); // surpeuplement : on se serre
    else libres[h.equipe][meilleur]--;
    h.logement = alcoves[meilleur];
    if (e.tournee) h.travail = h.logement;

    // Coulée, matricule, livret.
    let r = hasard.reel(), k = 0;
    while (k < SERIES.length - 1 && r >= SERIES[k][3]) r -= SERIES[k++][3];
    h.serie = SERIES[k][0];
    h.anneeCoulee = SERIES[k][1] + hasard.entier(SERIES[k][2] - SERIES[k][1] + 1);
    let dette = detteSelonAge(h.anneeCoulee);
    if (h.espece === 'grand_corps' || h.espece === 'grosse_tete') {
      h.serie = 'VII'; h.anneeCoulee = 93;
      dette = detteSelonAge(93) - (h.espece === 'grosse_tete' ? 1_600_000 : 0);
    }
    h.livret = creerLivret(dette);
    do { h.matricule = String(1 + hasard.entier(9999)).padStart(4, '0'); } while (matricules.has(h.matricule));
    matricules.add(h.matricule);

    // Surnom : donné pour un fait ; au-delà de la table, on appelle au matricule.
    const scene = `${h.travail}:${h.equipe}:`;
    let pris = -1;
    for (let j = noms.length - 1; j >= 0 && j >= noms.length - 40; j--) {
      if (!scenes.has(scene + initiale(noms[j].nom))) { pris = j; break; }
    }
    if (pris < 0 && noms.length > 0) pris = noms.length - 1;
    if (pris >= 0) {
      const [x] = noms.splice(pris, 1);
      h.nom = x.nom; h.raisonNom = x.raison;
      scenes.add(scene + initiale(x.nom));
    } else {
      h.nom = `Le ${h.matricule}`;
      h.raisonNom = "Personne ne lui a encore trouvé de surnom : on l'appelle au matricule.";
    }

    if (chomeur) {
      h.travail = -1; h.metier = 'sans numéro';
      h.joursSansJournee = hasard.entier(30);
    }
    h.sociable = hasard.reel();
    h.couverture = hasard.chance(0.8);
    for (const [trait, p] of [['prudent', 0.15], ['econome', 0.15], ['bavard', 0.15], ['serviable', 0.1], ['tetu', 0.1]] as [string, number][]) {
      if (hasard.chance(p)) h.traits.push(trait);
    }
    h.corps = creerCorps(e.gabarit, hasard.entre(0.45, 1), hasard.entre(0.4, 1), hasard.entre(18, 30) * 3600);
    habitants.push(h);
  }
  return habitants;
}
