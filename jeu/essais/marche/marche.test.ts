// node --test essais/marche/marche.test.ts : dix jours de marché sans le joueur, puis les accidents.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { Marche, type Donnees } from '../../src/monde/marche.ts'

const lire = (p: string) => JSON.parse(readFileSync(new URL(p, import.meta.url), 'utf8'))
const D = lire('../../donnees/marche.json') as Donnees & Record<string, any>
const P = lire('../../../production/domaines/economie/marche.json')
const CALME = { population: 1, coupure: false }
const sans = (): Donnees => ({ ...D, evenements: { gel: { par_nuit: 0 }, vanne_fermee: { par_jour: 0 }, saisie: { par_jour: 0 } } })

test('les chiffres sont ceux du domaine économie', () => {
  for (const cle of ['facteur', 'ouvertures', 'hors_tableau', 'evenements', 'travaux', 'huissier']) assert.deepEqual(D[cle], P[cle], cle)
  assert.equal(D.marchandises.length, P.marchandises.length)
  P.marchandises.forEach((m: any, i: number) => { for (const k of Object.keys(m)) assert.deepEqual((D.marchandises[i] as any)[k], m[k], `${m.id}.${k}`) })
})

test('dix jours simulés, 300 tirages : aucun prix absurde', () => {
  const vus: Record<string, { min: number; max: number; somme: number; n: number; vide: number }> = {}
  for (let g = 1; g <= 300; g++) {
    const M = new Marche(D, 5, g); M.hasard = true
    const veille: Record<string, number> = {}
    for (const m of D.marchandises) vus[m.id] ??= { min: 1e9, max: 0, somme: 0, n: 0, vide: 0 }
    for (let k = 1; k <= 10 * 48; k++) {
      M.avancerA((5 + k * 0.5) % 24, CALME)
      for (const m of D.marchandises) {
        const p = M.prix(m.id), v = vus[m.id]
        assert.ok(Number.isFinite(p) && p > 0 && M.stock[m.id] >= 0 && M.stock[m.id] <= M.plein(m.id) + 1e-9, `${m.id} ${p} ${M.stock[m.id]}`)
        assert.ok(p >= m.repere * D.facteur.plancher - D.facteur.arrondi && p <= m.repere * D.facteur.plafond + 1e-9, `${m.id} hors bornes : ${p}`)
        v.min = Math.min(v.min, p); v.max = Math.max(v.max, p); v.somme += p; v.n++; if (!M.enVente(m.id)) v.vide++
      }
      // d'un jour sur l'autre, à la même heure, aucun tambour ne saute de plus de 80 % du repère
      if (k % 48 === 0) for (const m of D.marchandises) { if (veille[m.id] !== undefined) assert.ok(Math.abs(M.prix(m.id) - veille[m.id]) <= 0.8 * m.repere + 1e-9, `${m.id} saute de ${veille[m.id]} à ${M.prix(m.id)}`); veille[m.id] = M.prix(m.id) }
    }
    assert.equal(M.jour, 11)
  }
  for (const m of D.marchandises) {
    const v = vus[m.id], moyenne = v.somme / v.n
    console.log(`  ${m.id.padEnd(8)} repère ${String(m.repere).padStart(4)}  min ${v.min.toFixed(2)}  moy ${moyenne.toFixed(2)}  max ${v.max.toFixed(2)}  crochet nu ${(100 * v.vide / v.n).toFixed(1)} %`)
    assert.ok(moyenne > 0.8 * m.repere && moyenne < 1.5 * m.repere, `${m.id} moyenne ${moyenne}`)
    assert.ok(v.vide / v.n < 0.1, `${m.id} vide ${v.vide / v.n}`)
  }
  assert.ok(vus.houille.max > vus.houille.min && vus.huile.max > vus.huile.min)
})

test('la coupure fait monter l’huile, tout de suite et au marché suivant ; l’eau ne bouge pas', () => {
  const A = new Marche(sans(), 5, 3), B = new Marche(sans(), 5, 3)
  A.avancerA(12, CALME); B.avancerA(12, CALME)
  const avant = B.prix('huile')
  const faits = B.avancerA(12.25, { population: 1, coupure: true }); A.avancerA(12.25, CALME)
  assert.ok(faits.some(f => f.genre === 'coupure' && f.fermee))
  assert.ok(B.prix('huile') > avant && B.prix('huile') > A.prix('huile'), `${avant} -> ${B.prix('huile')}`)
  A.avancerA(19.5, CALME); B.avancerA(19.5, { population: 1, coupure: true })
  assert.ok(B.stock.huile < A.stock.huile - 50)
  assert.equal(B.prix('eau'), 0.1)
  console.log(`  huile : ${avant} th, vanne fermée ${B.prix('huile')} th après le marché du soir (sans coupure ${A.prix('huile')} th)`)
})

test('le gel retarde la péniche de deux jours, elle arrive ensuite', () => {
  const gel = { ...sans(), evenements: { gel: { par_nuit: 1 }, vanne_fermee: { par_jour: 0 }, saisie: { par_jour: 0 } } }
  const M = new Marche(gel, 5, 1)
  const jusqua = (h: number) => [...M.avancerA((M.heure + 12) % 24, CALME), ...M.avancerA(h, CALME)]
  const peniche = (f: { genre: string; par?: string }[]) => f.some(x => x.genre === 'arrivage' && x.par === 'péniche')
  // jour 2 à 4 h : livraison due, mais gel
  const f = jusqua(4.5); assert.equal(M.jour, 2); assert.ok(f.some(x => x.genre === 'gel') && !peniche(f))
  M.d = sans()
  // jour 3 : elle attend encore ; jour 4 : elle accoste
  assert.ok(!peniche(jusqua(4.5))); assert.equal(M.jour, 3)
  const h = M.stock.houille
  assert.ok(peniche(jusqua(4.5)), 'la péniche reportée arrive'); assert.equal(M.jour, 4)
  assert.ok(M.stock.houille > h - D.marchandises[0].conso)
})

test('acheter tout vide le plateau, le prix plafonne au double, un petit recul d’horloge ne rejoue rien', () => {
  const M = new Marche(sans(), 5, 2)
  while (M.retirer('houille')) { /* accapareur */ }
  assert.equal(M.enVente('houille'), false); assert.equal(M.prix('houille'), 3)
  assert.ok(M.relever().some(f => f.genre === 'vide' && f.id === 'houille'))
  const t = M.t; M.avancerA(4, CALME); assert.equal(M.t, t)
})

test('sauvegarde : la reprise rend la même suite', () => {
  const A = new Marche(D, 5, 9); A.hasard = true; A.avancerA(22, CALME)
  const B = new Marche(D, 5, 1); B.hasard = true; B.reprendre(JSON.parse(JSON.stringify(A.etat())))
  for (const h of [3, 8, 21, 2]) { A.avancerA(h, CALME); B.avancerA(h, CALME) }
  assert.deepEqual(B.etat(), A.etat())
})

test('moins d’habitants debout, moins d’achats', () => {
  const A = new Marche(sans(), 5, 4), B = new Marche(sans(), 5, 4)
  A.avancerA(7, CALME); B.avancerA(7, { population: 0.5, coupure: false })
  assert.ok(B.stock.houille > A.stock.houille && B.stock.huile > A.stock.huile)
})

test('au départ, le quai a de quoi porter ; les portefaix le vident de jour', () => {
  const M = new Marche(sans(), 5, 1)
  assert.ok(M.quai >= 4 * D.travaux.portage.charge_kg * 0.5, `quai ${M.quai}`)
  M.avancerA(18, CALME); assert.equal(M.quai, 0)
})

test('aucun cri ne colle « de » devant un nom : les noms commencent par toute lettre', () => {
  for (const l of Object.values(D.cris).flat()) if (typeof l === 'string') assert.ok(!/\b(de|le|la) \{nom\}/i.test(l), l)
})
