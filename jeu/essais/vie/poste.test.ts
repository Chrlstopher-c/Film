import test from 'node:test';
import assert from 'node:assert/strict';
import {
  ESPECES, Reseau, avancerArret, avancerPoste, commencerArret, creerCorps, creerLivret, creerPoste, etapesArret,
} from '../../src/vie/index.ts';
import type { Client, Evenement, Poste } from '../../src/vie/index.ts';

const g = ESPECES.commun.gabarit;
const rien = (): void => {};

/** File jamais vide : chaque client arrive cuve et caisse à sec. */
function saturer(p: Poste, heures: number, evenements?: Evenement[]): { echanges: number; arrets: number; occupe: number } {
  const reseau = new Reseau(['essai']);
  const rue = reseau.rues[0];
  let client: Client | null = null;
  const pub = evenements ? (e: Evenement) => { evenements.push(e); } : rien;
  let occupe = 0;
  const e0 = p.echanges, a0 = p.arrets;
  for (let t = 0; t < heures * 3600; t += 1) {
    avancerPoste(p, 1, rue, pub, t);
    if (!client) {
      const c: Client = { id: 1, corps: creerCorps(g, 0, 0), livret: creerLivret(0) };
      if (commencerArret(p, c, g, rue, 0, 0, pub, t)) client = c;
    }
    if (client) { occupe++; if (avancerArret(p, client, g, 1, 0, 0, pub, t)) client = null; }
  }
  return { echanges: p.echanges - e0, arrets: p.arrets - a0, occupe: occupe / (heures * 3600) };
}

test('un poste sert le débit K-P06 : 1,7 échange par heure une fois le stock écoulé', () => {
  const p = creerPoste(0, 0, 0);
  saturer(p, 14); // écoule le stock initial
  const r = saturer(p, 70);
  assert.ok(Math.abs(r.echanges / 70 - 12 / 7) < 0.1, `${(r.echanges / 70).toFixed(2)} échanges/h`);
  // entre deux caisses il vend de la vapeur seule : bien plus que les 6 arrêts par heure d'un poste chargé
  assert.ok(r.arrets / 70 >= 6, `${(r.arrets / 70).toFixed(1)} arrêts/h`);
});

test('l’arrêt dure 4 minutes, en étapes nommées, et se paie 1 th + 2 th', () => {
  const p = creerPoste(0, 0, 0);
  const rue = new Reseau(['essai']).rues[0];
  const c: Client = { id: 7, corps: creerCorps(g, 0.02, 0.05), livret: creerLivret(0) };
  const ev: Evenement[] = [];
  assert.ok(commencerArret(p, c, g, rue, 0, 0, e => ev.push(e), 0));
  let s = 0;
  while (!avancerArret(p, c, g, 1, 0, 0, e => ev.push(e), s)) s++;
  assert.equal(s + 1, 240);
  assert.deepEqual(ev.filter(e => e.type === 'arret_etape').map(e => e.nom), etapesArret({ ...p, avecEchange: true }).slice(1).map(x => x.nom));
  assert.equal(c.livret.totaux.injection, 1000);
  assert.equal(c.livret.totaux.echange, 2000);
  assert.equal(c.livret.totaux.interets, 3000);
  assert.equal(c.corps.batterie, 300);
  assert.ok(Math.abs(c.corps.vapeur - g.capaciteVapeur) < 1);
});

test('les caisses se chargent en 7 h et pas du tout sous 95 V ; la Veine coupée laisse 7 charges puis des demi-charges', () => {
  const reseau = new Reseau(['essai']);
  const rue = reseau.rues[0];
  const p = creerPoste(0, 0, 0, new Array(12).fill(0));
  for (let t = 0; t < 7 * 3600; t += 10) avancerPoste(p, 10, rue, rien, t);
  assert.ok(p.caisses.every(x => Math.abs(x - 300) < 0.5));
  assert.ok(Math.abs(p.whAbsorbes - 12 * 460) < 10);
  reseau.fermer(0, 0, rien);
  for (let t = 0; t < 7200; t += 10) reseau.avancer(10, -9);
  assert.equal(rue.lumiere, 0);
  p.caisses.fill(0);
  for (let t = 0; t < 3600; t += 10) avancerPoste(p, 10, rue, rien, t);
  assert.ok(p.caisses.every(x => x === 0));
  const gains: number[] = [];
  for (let i = 0; i < 16; i++) {
    const c: Client = { id: i, corps: creerCorps(g, 0, 1), livret: creerLivret(0) };
    if (!commencerArret(p, c, g, rue, 0, 0, rien, 0)) break;
    while (!avancerArret(p, c, g, 1, 0, 0, rien, 0));
    gains.push(c.corps.vapeur / g.capaciteVapeur);
  }
  assert.equal(gains.length, 14);
  assert.ok(Math.abs(gains[6] - 1) < 1e-6 && Math.abs(gains[7] - 0.48) < 1e-6);
});
