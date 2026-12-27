import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { Vie, type Quartier } from '../../src/vie/index.ts';
import { DELAI_RANGEMENT, Gels, quartier } from '../../src/monde/trafic.ts';

const Q = JSON.parse(fs.readFileSync(new URL('../../donnees/quartier.json', import.meta.url), 'utf8')).vie as Quartier;
const jouer = (v: Vie, heures: number) => v.avancer(heures * 3600 / v.horloge.echelle, 1.5);

test('sauvegarde courte : moins de 150 ko après dix jours, et la même vie au retour', () => {
  const v = new Vie(417, Q);
  jouer(v, 240);
  const s = JSON.stringify(v.compacter());
  assert.ok(s.length < 150 * 1024, `${(s.length / 1024).toFixed(0)} ko`);
  const b = new Vie(417, Q, { heureDepart: 12 });
  jouer(b, 1);
  b.charger(JSON.parse(s));
  assert.equal(JSON.stringify(b.compacter()), s);
  assert.equal(b.horloge.heure.toFixed(4), v.horloge.heure.toFixed(4));
  for (const h of v.habitants) {
    const k = b.habitants[h.id];
    assert.equal(k.etat, h.etat);
    assert.equal(k.livret.dette, h.livret.dette);
    assert.deepEqual(k.livret.totaux, h.livret.totaux);
    assert.ok(Math.abs(k.x - h.x) < .01 && Math.abs(k.corps.vapeur - h.corps.vapeur) < .01);
  }
  // l'ancienne sauvegarde exacte se reprend toujours
  assert.equal(b.charger(v.sauver()).sauver(), v.sauver());
});

test('rattraper huit heures par sous-pas de 1,5 s : personne ne gèle, les comptes tombent à 1 % près', () => {
  const a = new Vie(417, Q), b = new Vie(417, Q);
  a.avancer(8 * 3600 / a.horloge.echelle);
  jouer(b, 8);
  const x = a.statistiques(), y = b.statistiques();
  assert.equal(y.etats.gele ?? 0, 0);
  assert.equal(y.etats.arrete ?? 0, x.etats.arrete ?? 0);
  assert.ok(Math.abs(x.detteMoyenne - y.detteMoyenne) / x.detteMoyenne < .01);
  assert.ok(Math.abs(x.vapeurMoyenne - y.vapeurMoyenne) < .05);
});

test('corps gelé sur une voie : dégagé après dix minutes de monde, à une place qui ne gêne plus rien', () => {
  const R = quartier(), G = new Gels();
  for (const [x, z] of [[20, 1.3], [20, -1.3], [0, 10], [67.3, 5], [0, 1.3]]) {
    assert.ok(R.surVoie(x, z), `${x},${z} est sur une voie`);
    const p = R.degager(x, z)!;
    assert.ok(p && !R.surVoie(p.x, p.z), `place libre près de ${x},${z}`);
    assert.ok(Math.hypot(p.x - x, p.z - z) < 8);
  }
  assert.ok(!R.surVoie(20, 8));
  assert.equal(G.voir(1, true, 1000), false);
  assert.equal(G.voir(1, true, 1000 + DELAI_RANGEMENT - 1), false);
  assert.equal(G.voir(1, true, 1000 + DELAI_RANGEMENT), true);
  assert.equal(G.voir(1, true, 1000 + DELAI_RANGEMENT + 1), false);
  // reparti entre-temps : le compte repart de zéro
  G.voir(1, false, 2000);
  assert.equal(G.voir(1, true, 2001), false);
});

test('un tramway arrêté par un corps gelé repart dès que le corps est sur le trottoir', () => {
  const R = quartier(), tram = R.mobiles.find(m => m.nom === 'tramway_est')!;
  const x = tram.s + 20, corps = { x, y: 0, z: 1.3, r: .35 };
  R.corps[0] = corps; R.n = 1;
  for (let i = 0; i < 600; i++) R.avancer(.1);
  assert.ok(tram.s < x && tram.v === 0 && tram.cause === 'corps');
  const p = R.degager(corps.x, corps.z)!;
  corps.x = p.x; corps.z = p.z;
  for (let i = 0; i < 200; i++) R.avancer(.1);
  assert.ok(tram.v > 0 || tram.s > x, `${tram.cause} ${tram.s}`);
});
