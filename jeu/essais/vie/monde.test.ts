import test from 'node:test';
import assert from 'node:assert/strict';
import { Vie, debutService, quartierEssai } from '../../src/vie/index.ts';
import table from '../../donnees/noms.json' with { type: 'json' };
import { avancerHeures, neuve, residents } from './outils.ts';

test('déterminisme : même graine, même vie ; autre graine, autre vie', () => {
  const a = neuve(11, 120), b = neuve(11, 120), c = neuve(12, 120);
  for (const v of [a, b, c]) avancerHeures(v, 10);
  assert.equal(a.sauver(), b.sauver());
  assert.notEqual(a.sauver(), c.sauver());
});

test('sauver puis charger reprend exactement, coupure en cours comprise', () => {
  const a = neuve(8, 150);
  a.couperVanne(1, 3);
  avancerHeures(a, 9.3);
  const json = a.sauver();
  const b = Vie.charger(json, quartierEssai(150));
  assert.equal(b.sauver(), json);
  avancerHeures(a, 8);
  avancerHeures(b, 8);
  assert.equal(b.sauver(), a.sauver());
});

test('une coupure : le vannier marche, ferme, les lampes meurent, puis il rouvre', () => {
  const v = neuve(9, 200);
  const vus: string[] = [];
  v.abonner(e => { if (e.type === 'vanne_fermee' || e.type === 'vanne_ouverte' || e.type === 'poste_en_panne') vus.push(e.type); });
  v.couperVanne(1, 6);
  let noir = 1;
  for (let i = 0; i < 14 * 240; i++) { v.avancer(0.5); noir = Math.min(noir, v.reseau.rues[1].lumiere); }
  assert.equal(noir, 0);
  assert.equal(v.reseau.rues[0].lumiere, 1);
  assert.equal(vus[0], 'vanne_fermee');
  assert.ok(vus.includes('poste_en_panne') && vus.includes('vanne_ouverte'), vus.join(','));
  assert.equal(v.reseau.rues[1].lumiere, 1);
});

test('plus de réseau du tout : les corps s’arrêtent dans la journée et finissent par geler', () => {
  const v = neuve(6, 80);
  v.reglerPression(0);
  for (const p of v.postes) p.tampon = -7;
  avancerHeures(v, 14);
  const r = residents(v);
  assert.ok(r.filter(h => h.etat === 'arrete' || h.etat === 'gele').length > 70);
  avancerHeures(v, 30);
  assert.ok(r.filter(h => h.etat === 'gele').length > 60);
});

test('événements : six sifflets à chaque relève, un par équipe', () => {
  const v = neuve(1, 40);
  const voix: string[] = [];
  v.abonner(e => { if (e.type === 'sirene') voix.push(`${e.nom}${e.valeur}`); });
  avancerHeures(v, 24);
  assert.equal(voix.length, 12);
  assert.equal(debutService(0, 1), 5.25);
  assert.equal(debutService(1, 6), 18.5);
});

test('population : noms de la table, uniques, matricules uniques, deux équipes, logés', () => {
  assert.ok(table.noms.length >= 200);
  assert.equal(new Set(table.noms.map(n => n.nom)).size, table.noms.length);
  assert.ok(table.noms.filter(n => n.nom.includes('-')).length <= table.noms.length / 5);
  assert.ok(table.noms.every(n => n.raison.endsWith('.') && n.raison.indexOf('.') === n.raison.length - 1));
  const v = neuve(1, 300);
  const r = residents(v);
  assert.equal(r.length, 300);
  assert.equal(new Set(r.map(h => h.nom)).size, 300);
  assert.equal(new Set(r.map(h => h.matricule)).size, 300);
  assert.ok(r.filter(h => h.equipe === 0).length > 130 && r.filter(h => h.equipe === 1).length > 130);
  assert.ok(new Set(r.map(h => h.espece)).size >= 9);
  assert.ok(r.every(h => v.quartier.lieux[h.logement].type === 'alcove'));
  // R-A09 : dans un même atelier et une même équipe, pas deux surnoms à la même initiale (sauf table épuisée)
  const scenes = new Map<string, string[]>();
  for (const h of r) {
    if (h.travail < 0 || v.quartier.lieux[h.travail].type !== 'atelier' || h.nom === `Le ${h.matricule}`) continue;
    const k = `${h.travail}:${h.equipe}`;
    (scenes.get(k) ?? scenes.set(k, []).get(k)!).push(h.nom[0]);
  }
  let doubles = 0, total = 0;
  for (const l of scenes.values()) { total += l.length; doubles += l.length - new Set(l).size; }
  assert.ok(doubles <= total * 0.05, `${doubles} initiales en double sur ${total}`);
});
