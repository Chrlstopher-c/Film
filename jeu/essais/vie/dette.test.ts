import test from 'node:test';
import assert from 'node:assert/strict';
import { ECHANGE, INJECTION, JOURNEE, cloreJour, creerLivret, detteSelonAge, inscrire, percerInterets, trou } from '../../src/vie/index.ts';
import { avancerHeures, neuve, residents } from './outils.ts';

test('un série VII de 81 doit 12 520 th en 94', () => assert.equal(detteSelonAge(81), 12_520_000));

test('la dette monte de 1,6 th par jour travaillé (K-A07), au millitherme', () => {
  const l = creerLivret(4_200_000);
  for (let j = 0; j < 10; j++) {
    percerInterets(l, j, 0); percerInterets(l, j, 10); // une seule fente par jour
    for (let i = 0; i < 8; i++) inscrire(l, j, i, 'injection', INJECTION);
    for (let i = 0; i < (j < 3 ? 3 : 2); i++) inscrire(l, j, i, 'echange', ECHANGE); // 2,3 par jour en moyenne
    inscrire(l, j, 0, 'journee', JOURNEE);
    cloreJour(l, j + 1);
  }
  assert.equal(l.dette, 4_200_000 + 10 * 1600);
  assert.equal(l.soldes.reduce((a, b) => a + b, 0), -16_000);
  assert.equal(l.nombres.interets, 10);
  assert.equal(l.lignes.length, 48);
  assert.equal(trou('injection'), 'rond');
});

test('dans le quartier, la dette des gabarits communs monte d’environ 1,6 th par jour hors loyer et huile', () => {
  const v = neuve(5, 300);
  avancerHeures(v, 19.5 + 24);
  const groupe = residents(v).filter(h => h.espece === 'commun' && h.travail >= 0);
  const avant = groupe.map(h => ({ totaux: { ...h.livret.totaux }, nombres: { ...h.livret.nombres } }));
  avancerHeures(v, 96);
  let solde = 0, injections = 0, echanges = 0;
  groupe.forEach((h, i) => {
    const t = h.livret.totaux, a = avant[i].totaux;
    solde += (t.journee - a.journee) - (t.injection - a.injection) - (t.echange - a.echange) - (t.interets - a.interets) - (t.secours - a.secours);
    injections += h.livret.nombres.injection - avant[i].nombres.injection;
    echanges += h.livret.nombres.echange - avant[i].nombres.echange;
  });
  const n = groupe.length * 4;
  const parJour = solde / n / 1000;
  assert.ok(parJour < -1.2 && parJour > -2.1, `${parJour.toFixed(2)} th par jour`);
  assert.ok(Math.abs(injections / n - 8) < 0.7, `${(injections / n).toFixed(1)} injections par jour (K-A04)`);
  assert.ok(Math.abs(echanges / n - 2.3) < 0.35, `${(echanges / n).toFixed(1)} caisses par jour (K-A05)`);
});
