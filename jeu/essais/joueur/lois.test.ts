import test from 'node:test'
import assert from 'node:assert/strict'
import { MARCHE, REPOS, TRAVAIL, VEILLE } from '../../src/vie/energie.ts'
import { CorpsJoueur, PRIX, ambiance } from '../../src/joueur/lois.ts'
import { Arret, creerPoste, creerRue, offre, posteDuJoueur } from '../../src/joueur/recharge.ts'
import { repliques } from '../../src/joueur/paroles.ts'
import { consigne } from '../../src/joueur/scenario.ts'
import { FERMEE, PERIODE, Pelle } from '../../src/joueur/pelle.ts'
import { noter } from '../../src/joueur/visee.ts'
import { moyenne } from './journee.ts'

const pres = (v: number, but: number, part = 0.1) => assert.ok(Math.abs(v - but) <= Math.abs(but) * part, `${v} au lieu de ${but} à ${part * 100} % près`)
const heures = (c: CorpsJoueur, fin: () => boolean, effort: 0 | 1 | 2 | 3 | 4) => { let s = 0; while (!fin() && s < 200 * 3600) { c.avancer(10, { effort, temperature: -9 }); s += 10 } return s / 3600 }

test('dette de départ : 12 520 th, cadence pleine, inscrite nulle part', () => {
  const c = new CorpsJoueur()
  assert.equal(c.dette, 12520); assert.equal(c.cadence, 1); assert.equal(c.lignes.length, 0)
})

test('immobile dehors, la cuve pleine tient 3 h 20 (K-E09), puis le corps s’arrête de froid', () => {
  const c = new CorpsJoueur(); c.vapeur = 1; c.batterie = 1; c.ressort = 1
  pres(heures(c, () => !!c.arret, REPOS), 3 + 20 / 60, 0.03)
  assert.equal(c.arret, 'froid'); assert.equal(c.cadence, 0.25); assert.equal(c.propre, 0)
})

test('la batterie tient 5 h 15 à 57 W (K-E12), le barillet 30 h sans marche (K-E13)', () => {
  const a = new CorpsJoueur(); a.batterie = 1
  let s = 0; while (a.batterie > 0) { a.vapeur = 1; a.avancer(10, { effort: REPOS, temperature: -9, marche: 10 }); s += 10 }
  assert.ok(s < 6 * 3600) // moteurs de marche en plus des organes au repos
  const b = new CorpsJoueur(); b.ressort = 1; let t = 0
  while (b.ressort > 0) { b.vapeur = 1; b.batterie = 1; b.avancer(60, { effort: VEILLE, temperature: -9 }); t += 60 }
  pres(t / 3600, 30, 0.01)
})

test('courir coûte plus que marcher, marcher plus que rester', () => {
  const cout = (effort: 1 | 2 | 3, vitesse: number) => { const c = new CorpsJoueur(); c.vapeur = 1; c.batterie = 1; for (let i = 0; i < 60; i++) c.avancer(30, { effort, temperature: -9, metres: vitesse, marche: effort === 1 ? 0 : 1 }); return { v: 1 - c.vapeur, b: 1 - c.batterie } }
  const repos = cout(REPOS as 1, 0), marche = cout(MARCHE as 2, 1.35), course = cout(TRAVAIL as 3, 2.9)
  assert.ok(course.v > marche.v && marche.v > repos.v); assert.ok(marche.b > repos.b)
})

test('journée type : injections, caisses et solde du canon à 10 % près (K-A04, K-A05, K-A07)', () => {
  // le résultat d'une seule journée dépend de l'instant où l'on va au poste : on moyenne les habitudes
  const L = [6, 6.5, 7, 7.5, 8].flatMap(bar => [15, 30, 45, 60].map(m => moyenne(20, bar, m)))
  const moy = (k: 'injections' | 'caisses' | 'solde') => L.reduce((a, b) => a + b[k], 0) / L.length
  pres(moy('injections'), 8); pres(moy('caisses'), 2.3); pres(moy('solde'), -1.6)
  assert.equal(L.reduce((a, b) => a + b.secours, 0), 0, 'un corps prudent ne tombe jamais')
})

test('le poste applique la loi de tous : 1 th l’injection, 2 th la caisse, intérêts au premier arrêt', () => {
  const c = new CorpsJoueur(); c.vapeur = 0.2; c.batterie = 0.1
  const p = creerPoste(0, 0, 0), rue = creerRue(), o = offre(c, p, rue)
  assert.equal(o.prix, 3); assert.ok(o.vapeur && o.caisse)
  const a = new Arret(c, p, rue); assert.ok(a.commencer()); let s = 0; while (!a.avancer(5)) s += 5
  pres(s + 5, 240, 0.05) // K-P02
  assert.ok(c.vapeur > 0.95 && c.batterie > 0.99)
  assert.deepEqual(c.lignes.map(l => [l.motif, l.montant]), [['intérêts du corps', 3], ['caisse', 2], ['injection', 1]])
  assert.equal(c.dette, 12526)
  assert.match(offre(c, p, rue).refus, /Rien à vendre/)
})

test('quitter le poste avant le poinçon n’inscrit pas l’injection', () => {
  const c = new CorpsJoueur(); c.vapeur = 0.2; const a = new Arret(c, creerPoste(0, 0, 0), creerRue()); a.commencer(); a.avancer(60); a.quitter()
  assert.deepEqual(c.lignes.map(l => l.motif), ['intérêts du corps']); assert.ok(c.vapeur > 0.2)
})

test('sans crédit ni jetons, l’achat est refusé ; les jetons passent d’abord', () => {
  const c = new CorpsJoueur(); c.credit = false
  assert.equal(c.payer(PRIX.burette, 'burette'), false); assert.equal(c.lignes.length, 0)
  c.jetons = 1; assert.equal(c.payer(PRIX.burette, 'burette'), true); assert.equal(c.jetons, 0.6); assert.equal(c.dette, 12520)
  c.credit = true; c.payer(2, 'amende'); assert.equal(c.dette, 12522)
  c.gagner(14, 'journée'); assert.equal(c.dette, 12508)
})

test('la sirène de 6 h inscrit la journée au prorata, une seule fois ; minuit perce les intérêts', () => {
  const c = new CorpsJoueur(undefined, 18); c.presence = 0; let h = 18
  const pas = (service: boolean) => { h = (h + 1 / 120) % 24; c.horloge(h); c.vapeur = 1; c.batterie = 1; c.avancer(30, { effort: service ? TRAVAIL : REPOS, temperature: 12, service }) }
  while (h > 12 || h < 0.01) pas(true)
  while (h < 0.5) pas(true)
  while (h < 5) pas(false)
  assert.equal(c.lignes.filter(l => l.motif.startsWith('journée')).length, 0)
  while (h < 9) pas(false)
  const j = c.lignes.filter(l => l.motif.startsWith('journée'))
  assert.equal(j.length, 1); pres(j[0].montant, -14 * 6.5 / 11, 0.03); assert.equal(c.jour, 2); assert.equal(c.lignes.filter(l => l.motif === 'intérêts du corps').length, 1)
})

test('une partie neuve a sa veille derrière elle : la sirène de 6 h inscrit 14 th', () => {
  const c = new CorpsJoueur(undefined, 5.67); c.horloge(6.01)
  assert.deepEqual(c.lignes.map(l => [l.motif, l.montant]), [['journée', -14]])
})

test('une journée pointée par le récit n’est pas inscrite deux fois', () => {
  const c = new CorpsJoueur(undefined, 2); c.gagner(14, 'journée pointée'); c.presence = 3600 * 5; c.horloge(8)
  assert.equal(c.lignes.length, 1); assert.equal(c.dette, 12506)
})

test('crediter : des jetons hors livret, et pas de découvert', () => {
  const c = new CorpsJoueur()
  assert.equal(c.crediter(3, 'seau revendu'), true); assert.equal(c.jetons, 3); assert.equal(c.dette, 12520); assert.equal(c.lignes[0].montant, -3); assert.equal(c.lignes[0].poche, true)
  assert.equal(c.crediter(-4, 'x'), false); assert.equal(c.crediter(NaN, 'x'), false); assert.equal(c.crediter(0, 'x'), false); assert.equal(c.jetons, 3); assert.equal(c.lignes.length, 1)
  assert.equal(c.crediter(-3, 'x'), true); assert.equal(c.jetons, 0)
})

test('la vapeur d’un collier entre dans la cuve sans rien inscrire', () => {
  const c = new CorpsJoueur(); c.vapeur = 0.2; pres(c.recharger(0.5, 'collier'), 0.5, 0.001); pres(c.vapeur, 0.7, 0.001); assert.equal(c.lignes.length, 0); assert.equal(c.recharger(NaN, 'collier'), 0)
})

test('un arrêté repart contre une dette ; l’Huissier ajoute sa visite de 6 th', () => {
  const c = new CorpsJoueur(); c.vapeur = 0; c.avancer(1, { effort: REPOS, temperature: -9 }); assert.equal(c.arret, 'froid')
  c.secourir('huissier'); assert.equal(c.arret, ''); pres(c.vapeur, 0.4, 0.01); pres(c.dette, 12520 + 3 + 0.4 + 6, 0.0001)
  const r = new CorpsJoueur(); r.ressort = 0; r.avancer(1, { effort: REPOS, temperature: -9 }); assert.equal(r.arret, 'ressort')
  r.secourir('passant'); assert.ok(r.propre > 0); assert.deepEqual(r.lignes.map(l => l.motif), ['intérêts du corps', 'secours : remontage'])
})

test('la sauvegarde rend le même corps', () => {
  const a = new CorpsJoueur(); a.payer(2, 'x'); a.avancer(600, { effort: TRAVAIL, temperature: 0 })
  const b = new CorpsJoueur(); b.reprendre(JSON.parse(JSON.stringify(a.etat())))
  assert.deepEqual(b.etat(), a.etat()); assert.equal(b.dette, a.dette)
})

test('à froid le bras lève moins, puis plus rien', () => {
  const c = new CorpsJoueur(); c.vapeur = 1; assert.equal(c.capaciteMain, 100); c.vapeur = 0.05; pres(c.capaciteMain, 37 + 0.6 / 5 * 63, 0.02); c.vapeur = 0; assert.equal(c.capaciteMain, 0)
})

test('au brasero, immobile, la cuve perd moins', () => {
  const a = { temperature: 0, couvert: false, foyer: false, lieu: '' as const }
  ambiance(a, 1, 0, 0, -9, [{ x: 0, y: 0, z: 0, genre: 'brasero' }], true); assert.ok(a.couvert && a.temperature > 0)
  ambiance(a, 9, 0, 0, -9, [{ x: 0, y: 0, z: 0, genre: 'brasero' }], true); assert.ok(!a.couvert); assert.equal(a.temperature, -9)
  ambiance(a, 0, 0, -70, -9, [], false); assert.equal(a.lieu, 'nef'); assert.equal(a.temperature, 12)
})

test('pelleter : en nappe par la porte ouverte, rien sur la porte fermée', () => {
  const jouer = (debut: number, tenue: number) => { const p = new Pelle(); let t = 0, j = null; while (t < debut) { p.avancer(0.02, false); t += 0.02 } while (t < debut + tenue) { p.avancer(0.02, true); t += 0.02 } j = p.avancer(0.02, false); return j! }
  const bon = jouer(FERMEE + (PERIODE - FERMEE) / 2 - 0.82, 0.8); assert.ok(bon.ouverte && bon.qualite > 0.85, JSON.stringify(bon))
  const ferme = jouer(0, 0.8); assert.equal(ferme.qualite, 0); assert.match(ferme.motif, /porte/)
  assert.equal(jouer(0, 0.1), null, 'un appui bref ne lance rien'); assert.ok(jouer(FERMEE + 0.5 - 1.5, 1.5).qualite > 0.7); assert.ok(jouer(PERIODE + FERMEE + 0.5 - 3.4, 3.4).qualite < 0.3)
})

test('viser : ce qui est devant passe avant ce qui est derrière ou loin', () => {
  const c = (x: number, z: number) => noter({ x, y: 0, z, rayon: 2, poids: 0 }, 0, 0, 0, 0, 1)
  assert.ok(c(0, 1) < c(0, 1.5)); assert.ok(c(0, 1.5) < c(1.2, 0.6)); assert.equal(c(0, -1.5), Infinity); assert.equal(c(0, 3), Infinity); assert.ok(c(0, -0.4) < Infinity)
})

test('le poste du joueur se réapprovisionne : après trente arrêts il vend encore', () => {
  const rue = creerRue()
  for (let k = 0; k < 30; k++) {
    const c = new CorpsJoueur(); c.vapeur = 0.2; c.batterie = 0.05
    const p = posteDuJoueur('essai', k * 20000, rue); assert.equal(offre(c, p, rue).prix, 3, `arrêt ${k + 1}`)
    const a = new Arret(c, p, rue); assert.ok(a.commencer()); while (!a.avancer(5));
  }
})

test('après une reprise, l’heure retrouvée ne perce ni intérêts ni journée', () => {
  const c = new CorpsJoueur(undefined, 17.5); c.presence = 8 * 3600; const e = c.etat()
  c.reprendre(e); c.horloge(23); c.horloge(23.1)
  assert.equal(c.lignes.length, 0); assert.equal(c.reprises, 1)
})

test('les passants ont tous de quoi répondre, les personnages du récit se taisent', () => {
  for (const [metier, espece] of [['émailleur', 'commun'], ['', 'ouvre_serie_v'], ['sans numéro', 'commun'], ['chauffeur', 'chauffeur'], ['portefaix', 'grand_corps'], ['huissier de chaleur', 'huissier'], ['vannier', 'vannier'], ['', 'grosse_tete'], ['', 'demi_corps']]) {
    const f = repliques({ metier, espece, bar: 12, enFile: false }); assert.ok(f, `${metier} ${espece}`); assert.ok(f!(0, false, 12).length > 10)
  }
  assert.match(repliques({ metier: '', espece: 'commun', bar: 6.4, enFile: false })!(0, false, 12), /Cuve à 6 bar/)
  assert.equal(repliques({ metier: '', espece: 'soixante_deux', bar: 0, enFile: false }), null)
})

test('chaque rythme de porte du récit laisse le temps de charger et de lancer', () => {
  for (const id of ['1.pelle', '4.deux', '4.plomb', '6.nef81', '8.quart', '10.m_quart']) {
    const r = consigne(id)?.rythme; assert.ok(r, id); assert.ok(r!.ouvert > 0.8 && r!.periode - r!.ouvert > 0.8, id)
  }
  assert.equal(consigne('5.noir')!.coupure, true); assert.equal(consigne('1.nef')!.coupure, false)
})
