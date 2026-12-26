import test from 'node:test';
import assert from 'node:assert/strict';
import {
  ABSORBE_PAR_CAISSE, CAPACITE_VAPEUR, ESPECES, MARCHE, REPOS, TRAVAIL, cadence, causeArret, consommer, creerCorps, pertesCuve,
} from '../../src/vie/index.ts';
import type { Corps, Effort, Gabarit } from '../../src/vie/index.ts';
import { avancerHeures, bilanElectrique, bilanVapeur, neuve } from './outils.ts';

const g = ESPECES.commun.gabarit;
function dureeJusqua(c: Corps, gab: Gabarit, effort: Effort, temp: number, fin: (c: Corps) => boolean): number {
  let s = 0;
  while (!fin(c) && s < 200 * 3600) { consommer(c, gab, 1, effort, temp, false, 0, 0); s++; }
  return s;
}

test('un Ouvré privé de poste, immobile, s’arrête au bout du temps prévu (K-E09 : 3 h 20 à 2 % près)', () => {
  const c = creerCorps(g, 1, 1);
  const s = dureeJusqua(c, g, REPOS, -9, x => x.vapeur <= 0);
  assert.equal(s, Math.ceil(CAPACITE_VAPEUR / 140));
  assert.ok(Math.abs(s - 12000) / 12000 < 0.02, `${s} s`);
  assert.equal(cadence(c, g), 0);
  assert.equal(causeArret(c, g), 'froid');
});

test('la cadence ralentit avant d’arrêter', () => {
  const c = creerCorps(g, 1, 1);
  const k: number[] = [];
  for (const part of [1, 0.6, 0.42, 0.25, 0.1, 0.01, 0]) { c.vapeur = part * CAPACITE_VAPEUR; k.push(cadence(c, g)); }
  assert.equal(k[0], 1);
  assert.equal(k[2], 1);
  assert.ok(k[3] < 1 && k[4] < k[3] && k[5] < k[4]);
  assert.equal(k[6], 0);
});

test('batterie : 57 W en marche donnent 5 h 15 (K-E12) ; ressort : 30 h (K-E13)', () => {
  const c = creerCorps(g, 1, 1);
  const s = dureeJusqua(c, g, MARCHE, -9, x => x.batterie <= 0);
  assert.ok(Math.abs(s - 5.25 * 3600) < 120, `${s} s`);
  const d = creerCorps(g, 1, 1);
  assert.equal(dureeJusqua(d, g, REPOS, -9, x => x.ressort <= 0), 30 * 3600);
});

test('le froid coûte : 188 W à -25 °C, trois fois moins sous couverture', () => {
  assert.equal(pertesCuve(-9, false), 140);
  assert.equal(pertesCuve(-25, false), 188);
  assert.ok(Math.abs(pertesCuve(20, false) - 117) < 0.01);
  assert.ok(Math.abs(pertesCuve(20, true) - 39) < 0.01);
});

test('le travail s’ajoute aux pertes', () => {
  const c = creerCorps(g, 1, 1);
  consommer(c, g, 3600, TRAVAIL, -9, false);
  assert.ok(Math.abs(CAPACITE_VAPEUR - c.vapeur - 3600 * (140 + g.tirageTravail)) < 1);
});

test('bilan d’énergie fermé sur deux jours de quartier (vapeur et courant)', () => {
  const v = neuve(3, 150);
  const v0 = bilanVapeur(v), e0 = bilanElectrique(v, ABSORBE_PAR_CAISSE);
  avancerHeures(v, 48);
  assert.ok(Math.abs(bilanVapeur(v) - v0) < 1, `vapeur ${bilanVapeur(v) - v0} J`);
  assert.ok(Math.abs(bilanElectrique(v, ABSORBE_PAR_CAISSE) - e0) < 1e-3, `courant ${bilanElectrique(v, ABSORBE_PAR_CAISSE) - e0} Wh`);
  // Toute vapeur reçue a été vendue par un poste (le vannier se sert sur la conduite).
  const vendu = v.postes.reduce((a, p) => a + p.joulesVendus, 0);
  const recu = v.habitants.filter(h => h !== v.vannier).reduce((a, h) => a + h.corps.vapeurRecue, 0);
  assert.ok(Math.abs(vendu - recu) / recu < 1e-6, `${vendu} / ${recu}`);
});
