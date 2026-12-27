// Règles des organisations, sous Node : node --test essais/organisations/
import { test } from 'node:test'
import assert from 'node:assert/strict'
import donnees from '../../donnees/organisations.json' with { type: 'json' }
import { Organisations, tirerAffilies, voit, GESTES, type Ctx, type Donnees, type Signal } from '../../src/monde/organisations.ts'

const D = donnees as unknown as Donnees
const bon: Ctx = { cuve: .9, force: 100, sansNumero: [3, 4] }
const nouveau = (heure = 9, jour = 1) => new Organisations(D, heure, jour)
const types = (s: Signal[]) => s.map(x => x.t)
/** avance heure par heure jusqu'à l'heure demandée, au plus un tour de cadran */
const jusqua = (o: Organisations, h: number) => { const S: Signal[] = []; for (let i = 0; i < 100 && Math.abs(o.etat.heure - h) > 1e-6; i++) { const d = (h - o.etat.heure + 24) % 24; o.avancer((o.etat.heure + Math.min(.5, d)) % 24); S.push(...o.signaux()) } return S }

test('les données couvrent sept organisations, chaque geste a un lieu, chaque réplique existe', () => {
  assert.equal(D.organisations.length, 7)
  for (const g of GESTES) assert.ok(D.gestes[g] && D.lieux[D.gestes[g].lieu], g)
  for (const q of Object.keys(D.repliques)) assert.ok(D.qui[q], q)
  for (const o of D.organisations) for (const s of o.services) assert.ok((GESTES as string[]).includes(s.action), s.action)
})

test('affiliés : douze fidèles, trois Souffleurs, tous les sans-numéro, tirage stable', () => {
  const H = Array.from({ length: 60 }, (_, id) => ({ id, travail: id < 10 ? -1 : 2 }))
  const a = tirerAffilies(H, 417, D), b = tirerAffilies(H, 417, D)
  assert.deepEqual(a, b)
  assert.equal(a.moule.length, 12); assert.equal(a.souffleurs.length, 3); assert.equal(a.insolvables.length, 10)
  assert.equal(new Set([...a.moule, ...a.souffleurs, ...a.insolvables]).size, 25)
})

test('témoin : moins de 14 m et aucun mur', () => {
  const o = { x: 0, y: 1.6, z: 0 }, libre = () => false
  assert.ok(voit(o, { x: 13.9, y: 1.6, z: 0 }, D.regles.vue, libre))
  assert.ok(!voit(o, { x: 14.1, y: 1.6, z: 0 }, D.regles.vue, libre))
  assert.ok(!voit(o, { x: 5, y: 1.6, z: 0 }, D.regles.vue, () => true))
})

test('Bras : clé, quarante tours, la nouvelle suit la poutre puis un écrou ; un par jour, trois au plus', () => {
  const o = nouveau(9)
  assert.equal(o.peut('remonter', bon), '-')
  assert.equal(o.faire('cle_prendre', bon), '')
  for (let i = 1; i < 40; i++) assert.equal(o.tour(), false)
  assert.equal(o.tour(), true)
  assert.equal(o.etat.porte, ''); assert.equal(o.etat.marques.bras, 0, 'pas avant l’arrivée de la nouvelle')
  o.avancer(9, 10); assert.equal(o.etat.marques.bras, 1)
  o.faire('cle_prendre', bon); for (let i = 0; i < 40; i++) o.tour()
  o.avancer(9, 10); assert.equal(o.etat.marques.bras, 1, 'un service par jour')
  for (let j = 0; j < 4; j++) { jusqua(o, 3); jusqua(o, 9); o.faire('cle_prendre', bon); for (let i = 0; i < 40; i++) o.tour(); o.avancer(9, 10) }
  assert.equal(o.etat.marques.bras, 3)
})

test('le bras de forge s’arrête à la trentième heure sans clé, et repart remonté', () => {
  const o = nouveau(9)
  o.faire('cle_prendre', bon); for (let i = 0; i < 40; i++) o.tour()
  jusqua(o, 8); jusqua(o, 14); assert.equal(o.etat.brasArrete, false)
  const s = jusqua(o, 16); assert.equal(o.etat.brasArrete, true)
  assert.ok(s.some(x => x.t === 'dire' && x.cle === 'arret'))
  o.faire('cle_prendre', bon); for (let i = 0; i < 40; i++) o.tour()
  assert.equal(o.etat.brasArrete, false)
  assert.ok(o.signaux().some(x => x.t === 'dire' && x.cle === 'repart'))
})

test('Moule : à froid seulement ; la poche saisie coûte 5 th', () => {
  const o = nouveau(9)
  assert.equal(o.peut('mesurer', { ...bon, cuve: .5 }), D.refus.chaud)
  assert.equal(o.faire('mesurer', { ...bon, cuve: .1 }), '')
  assert.equal(o.etat.marques.moule, 1)
  o.signaux(); assert.equal(o.saisirPoche(), true)
  assert.equal(o.etat.marques.moule, 0)
  assert.deepEqual(o.signaux().filter(x => x.t === 'payer'), [{ t: 'payer', th: 5, motif: 'poche rivée saisie' }])
  assert.equal(o.saisirPoche(), false)
})

test('Fonderie : une ligne fausse par cinquaine, trois heures de file, 2 th', () => {
  assert.equal(nouveau(9, 2).peut('pochoir', bon), D.refus.propre)
  const o = nouveau(9, 1)
  assert.equal(o.peut('pochoir', { ...bon, cuve: .3 }), D.refus.file)
  assert.equal(o.faire('pochoir', bon), '')
  const s = o.signaux()
  assert.ok(s.some(x => x.t === 'file' && x.heures === 3)); assert.ok(s.some(x => x.t === 'gagner' && x.th === 2))
  assert.equal(o.peut('pochoir', bon), D.refus.propre)
  assert.equal(nouveau(20, 1).peut('pochoir', bon), D.refus.tard)
})

test('Insolvables : le plus avancé sur la règle prend le rang, rentre à 18 h ; niche seulement avec une goupille', () => {
  const o = nouveau(5, 1)
  o.garnirRegle([{ id: 3, travail: -1, joursSansJournee: 4 }, { id: 4, travail: -1, joursSansJournee: 20 }, { id: 5, travail: 1 }])
  assert.equal(o.etat.regle.length, 2)
  assert.equal(o.peut('niche', bon), '-')
  assert.equal(o.faire('ceder', bon), '')
  assert.deepEqual(o.etat.cede, { habitant: 4, jour: 1 }); assert.equal(o.etat.marques.insolvables, 1)
  assert.ok(o.signaux().some(x => x.t === 'rang' && x.habitant === 4))
  const s = jusqua(o, 18.5); assert.ok(s.some(x => x.t === 'rang_fin' && x.habitant === 4)); assert.equal(o.etat.cede, null)
  assert.equal(o.peut('niche', bon), '')
  o.faire('niche', bon); assert.ok(o.signaux().some(x => x.t === 'dormir'))
})

test('22 h : les goupilles avancent ; au dernier trou on se relève et la goupille repart', () => {
  const o = nouveau(21, 1)
  o.garnirRegle([{ id: 7, travail: -1, joursSansJournee: 38 }, { id: 8, travail: -1, joursSansJournee: 2 }])
  const s = jusqua(o, 22.5)
  assert.deepEqual(o.etat.regle.map(g => g.trou), [0, 3])
  assert.ok(s.some(x => x.t === 'dire' && x.cle === 'reveil' && x.habitant === 7))
})

test('Souffleurs : balle de nuit, 62 % sans ligne, craie au retour du témoin, perte sur mille livrets à l’aube', () => {
  assert.equal(nouveau(12).peut('balle_prendre', bon), '-')
  const o = nouveau(23)
  assert.equal(o.peut('balle_prendre', { ...bon, force: 60 }), D.refus.lourd)
  assert.equal(o.faire('balle_prendre', bon), '')
  assert.equal(o.faire('balle_monter', bon), '')
  o.hisse([{ genre: 'affilie', org: 'souffleurs', habitant: 12 }])
  let s = o.signaux()
  assert.ok(s.some(x => x.t === 'recharger' && x.part === .62))
  assert.ok(!s.some(x => x.t === 'payer' || x.t === 'gagner' || x.t === 'perte'))
  assert.equal(o.etat.marques.souffleurs, 0); assert.equal(o.etat.connaitCollier, true)
  o.arrivee(o.etat.nouvelles[0].n); assert.equal(o.etat.marques.souffleurs, 1)
  s = jusqua(o, 7)
  assert.ok(s.some(x => x.t === 'perte' && x.th === .24))
})

test('balle vue par l’Ordre : deux encoches, le lendemain à six heures', () => {
  const o = nouveau(23)
  o.faire('balle_prendre', bon); o.regard([{ genre: 'oeil' }]); o.regard([{ genre: 'oeil' }])
  assert.equal(o.etat.encoches, 0)
  jusqua(o, 5); assert.equal(o.etat.encoches, 0)
  jusqua(o, 6.5); assert.equal(o.etat.encoches, 2)
})

test('la clé n’est une faute que sous les yeux de la Haie', () => {
  const o = nouveau(9)
  o.faire('cle_prendre', bon); o.regard([{ genre: 'oeil' }]); assert.equal(o.etat.tube.length, 0)
  o.regard([{ genre: 'haie' }]); assert.deepEqual(o.etat.tube, [{ jour: 2, n: 1 }])
})

test('dix encoches : volet, visite 6 th une fois par jour, fiche à cinq ; une journée en referme une', () => {
  const o = nouveau(7)
  o.etat.encoches = 9; o.etat.marques.souffleurs = 1
  assert.deepEqual(o.controle(), ['craie'])
  jusqua(o, 3); jusqua(o, 7)
  assert.equal(o.etat.encoches, 10); assert.equal(o.etat.volet, true)
  o.signaux(); o.controle()
  assert.equal(o.signaux().filter(x => x.t === 'payer' && x.th === 6).length, 1)
  assert.equal(o.etat.volet, false); assert.equal(o.etat.encoches, 5)
  assert.equal(o.visite(), false, 'une seule visite par jour')
  o.journee(); assert.equal(o.etat.encoches, 4)
})

test('peigne : craie et poche font chacune une encoche ; corps nu, on passe', () => {
  const o = nouveau(8)
  o.controle(); assert.equal(o.etat.tube.length, 0)
  assert.ok(o.signaux().some(x => x.t === 'dire' && x.cle === 'passez'))
  o.etat.marques.souffleurs = 2; o.etat.marques.moule = 1
  o.controle(); assert.equal(o.etat.tube[0].n, 2)
})

test('montrer le collier : 20 th, plastron, craie et goupille rendues, selle sciée cinq jours, le plus haut trou est pris', () => {
  const o = nouveau(23)
  o.garnirRegle([{ id: 1, travail: -1, joursSansJournee: 30 }, { id: 2, travail: -1, joursSansJournee: 3 }])
  assert.equal(o.peut('montrer', bon), '-')
  o.faire('balle_prendre', bon); o.faire('balle_monter', bon); o.etat.marques.souffleurs = 2; o.etat.marques.insolvables = 1
  assert.equal(o.faire('montrer', bon), '')
  const s = o.signaux()
  assert.ok(s.some(x => x.t === 'gagner' && x.th === 20))
  assert.equal(o.etat.plastron, true); assert.equal(o.portees('fonderie'), 1)
  assert.equal(o.etat.marques.souffleurs, 0); assert.equal(o.etat.marques.insolvables, 0)
  const t = jusqua(o, 7)
  assert.ok(t.some(x => x.t === 'scie')); assert.ok(t.some(x => x.t === 'saisie' && x.habitant === 1))
  assert.ok(!t.some(x => x.t === 'perte'), 'le collier dénoncé n’inscrit plus sa perte')
  assert.equal(o.scelle, true); assert.equal(o.peut('balle_prendre', bon), D.refus.scelle)
  for (let j = 0; j < 5; j++) { jusqua(o, 3); jusqua(o, 7) }
  assert.equal(o.scelle, false)
  o.faire('devisser', bon); assert.equal(o.portees('fonderie'), 0)
  o.faire('revisser', bon); assert.equal(o.portees('fonderie'), 1)
})

test('Commune : dent clavetée avant minuit, sinon le traité recule', () => {
  const o = nouveau(10)
  o.faire('dent_prendre', bon); assert.equal(o.faire('dent_sceller', bon), '')
  assert.equal(o.etat.marques.commune, 1)
  const p = nouveau(19)
  p.faire('dent_prendre', bon); jusqua(p, 1)
  assert.equal(p.etat.traiteRetard, 1); assert.equal(p.etat.porte, '')
  assert.deepEqual(o.coupureDe(5, 6), { rue: 1, heure: 2, heures: 6 }); assert.equal(o.coupureDe(6, 6), null)
  const q = nouveau(1, 5); assert.ok(types(jusqua(q, 3)).includes('coupure'))
})

test('une charge à la fois', () => {
  const o = nouveau(23)
  o.faire('cle_prendre', bon)
  assert.equal(o.peut('balle_prendre', bon), D.refus.mains)
  assert.equal(nouveau(23).peut('balle_prendre', { ...bon, encombre: true }), D.refus.mains)
})

test('sauvegarde : aller-retour exact, témoin remis en route, chaîne invalide refusée', () => {
  const o = nouveau(23)
  o.garnirRegle([{ id: 1, travail: -1, joursSansJournee: 3 }])
  o.faire('balle_prendre', bon); o.faire('balle_monter', bon); o.hisse([{ genre: 'affilie', org: 'souffleurs', habitant: 9 }])
  o.etat.nouvelles[0].marche = true
  const s = o.sauver(), p = nouveau(9)
  assert.equal(p.charger(s), true)
  assert.equal(p.etat.nouvelles[0].marche, false)
  o.etat.nouvelles[0].marche = false
  assert.equal(p.sauver(), o.sauver())
  assert.equal(p.charger('{"v":2}'), false); assert.equal(p.charger('nul'), false)
})

test('textes : slogans et répliques courts, sans tiret long', () => {
  for (const q of Object.values(D.repliques)) for (const l of Object.values(q)) for (const t of l) {
    assert.ok(!t.includes('\u2014'), t)
    for (const phrase of t.split(/[.?!]/)) assert.ok(phrase.trim().split(/\s+/).filter(Boolean).length <= 12, t)
  }
})
