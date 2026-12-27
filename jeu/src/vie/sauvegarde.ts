/**
 * Sauvegarde courte : les habitants en colonnes (le nom de chaque champ écrit une fois), ce qui n'a pas changé depuis la
 * naissance omis, les réels à deux décimales, et de chaque livret les seules dernières écritures. Vie.sauver() reste la
 * copie exacte ; celle-ci reprend la même vie à un cheveu près.
 */
import type { Habitant } from './habitants.ts';
import type { Motif } from './dette.ts';

/** écritures et soldes clos gardés par livret : personne ne lit les plus anciens d'un autre que soi */
export const LIGNES_GARDEES = 2;
export const SOLDES_GARDES = 7;
const MOTIFS: Motif[] = ['journee', 'injection', 'echange', 'interets', 'alcove', 'huile', 'secours', 'saisie'];

export const arrondir = (_: string, v: unknown): unknown => typeof v === 'number' && !Number.isInteger(v) ? Math.round(v * 100) / 100 : v;

type Objet = Record<string, any>;
/** un champ de « livret.totaux » ou « livret.nombres » s'écrit comme une liste dans l'ordre des motifs */
function lire(h: Objet, c: string): unknown {
  const [a, b] = c.split('.');
  if (!b) return h[a];
  const v = h[a][b];
  if (b === 'totaux' || b === 'nombres') return MOTIFS.map(m => v[m]);
  if (b === 'soldes') return v.slice(-SOLDES_GARDES);
  if (b === 'lignes') return v.slice(-LIGNES_GARDEES).map((l: Objet) => [l.jour, l.s, MOTIFS.indexOf(l.motif), l.montant]);
  return v;
}

function ecrire(h: Objet, c: string, v: any): void {
  const [a, b] = c.split('.');
  const o = b ? h[a] : h, k = b ?? a;
  if (b === 'totaux' || b === 'nombres') MOTIFS.forEach((m, i) => { o[k][m] = v[i]; });
  else if (b === 'lignes') o[k] = v.map((l: number[]) => ({ jour: l[0], s: l[1], motif: MOTIFS[l[2]], montant: l[3] }));
  else o[k] = Array.isArray(v) ? v.slice() : v;
}

function colonnes(h: Objet): string[] {
  const l: string[] = [];
  for (const k in h) if (k === 'corps' || k === 'livret') for (const s in h[k]) l.push(`${k}.${s}`); else l.push(k);
  return l;
}

const texte = (hs: Habitant[], c: string): string => JSON.stringify(hs.map(h => lire(h as unknown as Objet, c)), arrondir);

/** l'état des habitants à la naissance, pour ne pas réécrire ce qui n'a jamais bougé */
export function naissance(hs: Habitant[]): Record<string, string> {
  const o: Record<string, string> = {};
  for (const c of colonnes(hs[0] as unknown as Objet)) o[c] = texte(hs, c);
  return o;
}

/** colonnes changées depuis la naissance ; une colonne de valeurs toutes égales tient en {u} */
export function replier(hs: Habitant[], base: Record<string, string>): Record<string, unknown> {
  const o: Record<string, unknown> = {};
  for (const c in base) {
    const t = texte(hs, c);
    if (t === base[c]) continue;
    const v = JSON.parse(t) as unknown[], un = JSON.stringify(v[0]);
    o[c] = v.every(x => JSON.stringify(x) === un) ? { u: v[0] } : v;
  }
  return o;
}

export function deplier(hs: Habitant[], base: Record<string, string>, o: Record<string, any>): void {
  for (const c in base) {
    const v = c in o ? o[c] : JSON.parse(base[c]);
    for (let i = 0; i < hs.length; i++) ecrire(hs[i] as unknown as Objet, c, Array.isArray(v) ? v[i] : v.u);
  }
}
