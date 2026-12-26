/** Ce que le rendu voit (places, pas, files) et les cas limites des commandes. */
import test from 'node:test';
import assert from 'node:assert/strict';
import { ESPECES, Vie, quartierEssai } from '../../src/vie/index.ts';
import { avancerHeures, neuve, residents } from './outils.ts';

test('au repos, deux corps d’un même lieu n’occupent jamais la même place ; aucun ne glisse à vitesse nulle', () => {
  const v = neuve(1, 300);
  let glissades = 0, doubles = 0;
  const px = new Float64Array(v.habitants.length), pz = new Float64Array(v.habitants.length);
  for (let i = 0; i < 30 * 240; i++) {
    for (const h of v.habitants) { px[h.id] = h.x; pz[h.id] = h.z; }
    v.avancer(0.5);
    for (const h of v.habitants) if (h.vitesse === 0 && Math.hypot(h.x - px[h.id], h.z - pz[h.id]) > 0.05) glissades++;
    if (i % 240) continue;
    const vus = new Set<string>();
    for (const h of v.habitants) {
      if (h.lieuPlace < 0 || h.etat === 'refondu') continue;
      const k = `${h.lieuPlace}:${h.place}`;
      if (vus.has(k)) doubles++;
      vus.add(k);
    }
  }
  assert.equal(glissades, 0);
  assert.equal(doubles, 0);
});

test('privé de tout poste, un Ouvré au travail ralentit puis s’arrête avant 3 h 20', () => {
  const v = neuve(1, 60);
  avancerHeures(v, 3); // 7 h 30 : l'Allume est à l'atelier
  const h = residents(v).find(x => x.activite === 'travail' && x.espece === 'commun')!;
  h.corps.vapeur = ESPECES.commun.gabarit.capaciteVapeur;
  v.reglerPression(0);
  for (const p of v.postes) p.tampon = -7;
  const t0 = v.horloge.t;
  let arret = 0, ralenti = 0;
  v.abonner(e => { if (e.type === 'habitant_arrete' && e.habitant === h.id && !arret) arret = e.t; });
  for (let i = 0; i < 5 * 240 && !arret; i++) { v.avancer(0.5); if (h.etat === 'ralenti' && !ralenti) ralenti = v.horloge.t; }
  const s = arret - t0;
  assert.ok(ralenti > 0 && ralenti < arret, 'il ralentit d’abord');
  assert.ok(s > 3600 && s <= 12100, `${s} s`);
});

test('chaque service complet a sa pause d’eau, vers la huitième heure', () => {
  const v = neuve(2, 100);
  avancerHeures(v, 19.5);
  const vus = new Set<number>();
  for (let i = 0; i < 24 * 240; i++) { v.avancer(0.5); for (const h of residents(v)) if (h.activite === 'pause_eau') vus.add(h.id); }
  const fixes = residents(v).filter(h => h.travail >= 0 && !ESPECES[h.espece].tournee);
  const part = fixes.filter(h => vus.has(h.id)).length / fixes.length;
  assert.ok(part > 0.85, `${(100 * part).toFixed(0)} %`);
});

test('la Fonderie paie la vapeur des veilleurs en ronde (BES-GAB-VEIL)', () => {
  const v = neuve(1, 300);
  avancerHeures(v, 13.75); // 18 h 15
  const veilleurs = residents(v).filter(h => h.espece === 'veilleur');
  const avant = veilleurs.map(h => h.livret.totaux.injection);
  let injections = 0;
  v.abonner(e => { if (e.type === 'injection' && veilleurs.some(h => h.id === e.habitant)) injections++; });
  avancerHeures(v, 10);
  assert.ok(injections > veilleurs.length, `${injections} injections`);
  veilleurs.forEach((h, i) => assert.equal(h.livret.totaux.injection, avant[i]));
});

test('coupure : le joueur touche le volant, le plan affiché se termine quand même', () => {
  const v = neuve(9, 100);
  v.fermerVanne(1); // fermée avant que le vannier arrive : il ne doit pas la rouvrir en arrivant
  v.couperVanne(1, 3);
  v.couperVanne(2, 1);
  let rouvertParLui = false;
  avancerHeures(v, 2);
  assert.equal(v.reseau.rues[1].vanneOuverte, false);
  v.ouvrirVanne(1); // le joueur rouvre pendant l'attente : pas de seconde fermeture
  let fermetures = 0;
  v.abonner(e => { if (e.type === 'vanne_fermee') fermetures++; if (e.type === 'vanne_ouverte' && e.rue === 2) rouvertParLui = true; });
  avancerHeures(v, 20);
  assert.equal(fermetures, 1, 'la seconde coupure, et elle seule');
  assert.ok(rouvertParLui);
  assert.ok(v.reseau.rues.every(r => r.vanneOuverte));
  assert.throws(() => v.couperVanne(12, 1));
});

test('quartier sans chambre de vannes : la coupure se fait quand même', () => {
  const q = quartierEssai(60);
  q.lieux = q.lieux.filter(l => l.type !== 'vannes');
  const v = new Vie(1, q);
  let fermee = false;
  v.abonner(e => { if (e.type === 'vanne_fermee') fermee = true; });
  v.couperVanne(2, 2);
  avancerHeures(v, 14);
  assert.ok(fermee);
  assert.equal(v.reseau.rues[2].vanneOuverte, true);
});

test('l’huissier saisit le matricule qu’on lui ajoute, même pourvu d’un travail, et ignore un identifiant faux', () => {
  const v = neuve(4, 80);
  avancerHeures(v, 2);
  const h = residents(v).find(x => x.travail >= 0 && x.espece === 'commun')!;
  v.listeSaisie.unshift(9999, v.huissier.id);
  v.listeSaisie.push(h.id);
  avancerHeures(v, 36);
  assert.ok(h.etat === 'saisi' || h.etat === 'refondu', h.etat);
  assert.ok(v.postes.every(p => p.client !== h.id));
  const r = v.habitants.map(x => x.matricule);
  assert.equal(new Set(r).size, r.length);
});

test('quartier mal formé : refusé à la construction', () => {
  const q = quartierEssai(40);
  q.noeuds.push({ x: 999, y: 0, z: 999 });
  q.lieux.push({ type: 'fontaine', noeud: q.noeuds.length - 1, rue: 0 });
  assert.throws(() => new Vie(1, q), /inaccessible/);
});

test('dt nul ou négatif : rien ne bouge', () => {
  const v = neuve(1, 20);
  const s = v.sauver();
  v.avancer(0); v.avancer(-1); v.avancer(NaN);
  assert.equal(v.sauver(), s);
});
