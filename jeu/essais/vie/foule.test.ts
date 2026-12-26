import test from 'node:test';
import assert from 'node:assert/strict';
import { ESPECES, Vie, quartierEssai } from '../../src/vie/index.ts';
import { avancerHeures, neuve, residents } from './outils.ts';

test('trois jours sur le graphe d’essai : personne ne reste coincé, personne ne se téléporte', () => {
  const v = neuve(2, 300);
  const n = v.habitants.length;
  const avance = new Float64Array(n), depuis = new Float64Array(n), px = new Float64Array(n), pz = new Float64Array(n);
  const dt = 0.25;
  let pire = 0, sautMax = 0, arrivees = 0;
  const etaitEnRoute = new Uint8Array(n);
  for (const h of v.habitants) { px[h.id] = h.x; pz[h.id] = h.z; }
  const pas = (72 * 120) / dt;
  for (let i = 0; i < pas; i++) {
    v.avancer(dt);
    for (const h of v.habitants) {
      const vmax = ESPECES[h.espece].vitesse;
      const saut = Math.hypot(h.x - px[h.id], h.z - pz[h.id]) / (Math.max(vmax, 0.3) * 1.8 * dt);
      if (saut > sautMax) sautMax = saut;
      px[h.id] = h.x; pz[h.id] = h.z;
      const enRoute = v.circulation.enTrajet(h);
      if (etaitEnRoute[h.id] && !enRoute) arrivees++;
      etaitEnRoute[h.id] = enRoute ? 1 : 0;
      const marque = h.iChemin * 1000 + h.s + h.chemin.length * 100000;
      if (!enRoute || h.immobile || marque !== avance[h.id]) { avance[h.id] = marque; depuis[h.id] = 0; }
      else if ((depuis[h.id] += dt) > pire) pire = depuis[h.id];
    }
  }
  assert.ok(sautMax <= 1.0001, `saut de ${sautMax} fois le pas permis`);
  assert.ok(pire < 8, `un corps mobile est resté ${pire} s sans avancer`);
  assert.ok(arrivees > 300 * 3 * 8, `${arrivees} trajets terminés`);
  const r = residents(v);
  assert.equal(r.filter(h => h.etat === 'gele').length, 0);
  assert.ok(r.filter(h => h.etat === 'arrete').length <= 5);
});

test('couloir étroit à contresens : cent cinquante corps passent', () => {
  const q = quartierEssai(150, 2, 1, 60);
  const v = new Vie(4, q);
  avancerHeures(v, 24);
  assert.ok(residents(v).filter(h => h.etat === 'arrete' || h.etat === 'gele').length <= 5);
  assert.ok(residents(v).filter(h => h.livret.nombres.journee > 0).length > 120);
});

test('400 habitants : un pas à 60 images par seconde tient sous 1 ms en moyenne', () => {
  const v = neuve(1, 400);
  for (let i = 0; i < 2000; i++) v.avancer(1 / 60);
  const N = 6000;
  const t0 = performance.now();
  for (let i = 0; i < N; i++) v.avancer(1 / 60);
  const ms = (performance.now() - t0) / N;
  console.log(`# pas moyen ${ms.toFixed(3)} ms`);
  assert.ok(ms < 1, `${ms} ms`);
});
