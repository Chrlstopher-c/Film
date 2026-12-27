// node --test essais/rendu/detail.test.ts : choix du détail, budget de triangles, tri des ombres et tour des cartes.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { distanceBoite, niveauPour, ecartPixels, Repartiteur, choisirCran, horsPlans, boiteHorsPlans, ombreVisible, niveauOmbre, plusGrossierEnOmbre, Cartes } from '../../src/rendu/detail.ts'

const repere = (x: number, y: number, z: number, lacet = 0, e = 1) => { const c = Math.cos(lacet) * e, s = Math.sin(lacet) * e; return [c, 0, s, x, 0, e, 0, y, -s, 0, c, z] }
// six plans d'un cube de 20 m centré sur l'origine, intérieur positif
const CUBE = [1, 0, 0, 10, -1, 0, 0, 10, 0, 1, 0, 10, 0, -1, 0, 10, 0, 0, 1, 10, 0, 0, -1, 10]

test('la distance se mesure à la boîte posée, lacet et échelle compris', () => {
  const min = [-10, 0, -1], max = [10, 8, 1]
  assert.equal(distanceBoite(repere(0, 0, 0), 1, min, max, 0, 2, 0), 0)
  assert.ok(Math.abs(distanceBoite(repere(0, 0, 0), 1, min, max, 0, 2, 5) - 4) < 1e-9)
  assert.ok(Math.abs(distanceBoite(repere(0, 0, 0, Math.PI / 2), 1, min, max, 0, 2, 15) - 5) < 1e-9)
  assert.ok(Math.abs(distanceBoite(repere(0, 0, 0, 0, 2), 2, min, max, 0, 2, 6) - 4) < 1e-9)
})

test('plus petit à l\'écran, plus grossier', () => {
  assert.deepEqual([1000, 200, 60, 10].map(t => niveauPour(t, 1)), [0, 1, 2, 3])
  assert.equal(niveauPour(400, 1), 0); assert.equal(niveauPour(400, 1, true), 1); assert.equal(niveauPour(400, 2.4), 1); assert.equal(niveauPour(900, 2.4, true), 0)
})

test('budget : le niveau 1 des grands ouvrages part avant le niveau 2 des petites choses, et rien ne bouge sous le budget', () => {
  const R = new Repartiteur(), pieces = [{ t: 900, grand: true, tris: [129000, 71000, 10000, 2000] }, { t: 400, grand: false, tris: [9000, 4200, 700, 150] }]
  const jouer = (budget: number) => { const niv = Int8Array.from([0, 1]); const total = R.repartir(2, niv, i => pieces[i].tris, (i, n) => ecartPixels(n, pieces[i].t, pieces[i].grand), () => 0, budget); return { total, niv: [...niv] } }
  assert.deepEqual(jouer(2e5), { total: 133200, niv: [0, 1] })
  assert.deepEqual(jouer(1e5), { total: 75200, niv: [1, 1] })
  // un effondrement visible n'est admis qu'au-delà du double du budget
  assert.deepEqual(jouer(4e4).niv, [1, 1]); assert.ok(jouer(3000).total <= 6000)
})

test('budget : mille machines tiennent toujours', () => {
  const R = new Repartiteur(), n = 1000, niv = new Int8Array(n).fill(0), tris = [60000, 34000, 4500, 700]
  const total = R.repartir(n, niv, () => tris, (i, l) => ecartPixels(l, 20 + i, false), () => 0, 1.2e6)
  assert.ok(total <= 2.4e6); assert.equal(total, [...niv].reduce((s, l) => s + (tris[l] ?? 0), 0))
  assert.ok(niv[999] <= niv[0], 'la plus grosse à l\'écran garde au moins autant de détail que la plus petite')
})

test('cran des ombres : monte tout de suite, redescend avec une marge', () => {
  const cout = (c: number) => [100, 80, 50, 20, 10][c]
  assert.equal(choisirCran(cout, 5, 0, 60), 2); assert.equal(choisirCran(cout, 5, 2, 82), 2); assert.equal(choisirCran(cout, 5, 2, 90), 1); assert.equal(choisirCran(cout, 5, 0, 1), 4)
})

test('hors champ : sphères et boîtes', () => {
  assert.equal(horsPlans(CUBE, 0, 0, 0, 1), false); assert.equal(horsPlans(CUBE, 20, 0, 0, 1), true); assert.equal(horsPlans(CUBE, 10.5, 0, 0, 1), false)
  // un long mur mince hors du cube : sa sphère y entre, sa boîte non
  assert.equal(horsPlans(CUBE, 0, 0, 14, 20), false); assert.equal(boiteHorsPlans(CUBE, repere(0, 0, 14), [-20, -1, -.2], [20, 1, .2]), true)
})

test('une ombre hors champ n\'est dessinée que si elle peut retomber dans la vue', () => {
  assert.equal(ombreVisible(CUBE, 0, 8, 0, 12, 0, 12, 0, 1), false, 'objet au-dessus de la lampe : ombre vers le haut, hors champ')
  assert.equal(ombreVisible(CUBE, 0, 14, 0, 12, 0, 12, 0, 1), true, 'entre la lampe et la vue : ombre vers le bas, dans le champ')
})

test('ombres : plus grossières que l\'écran, jamais au point de déformer un grand ouvrage', () => {
  assert.equal(niveauOmbre(0, 1, 100, 0), 1); assert.equal(niveauOmbre(-1, 1, 100, 0), 2); assert.equal(niveauOmbre(0, 1, 2, 0), -1); assert.equal(niveauOmbre(0, 1, 100, 4), 3)
  assert.equal(plusGrossierEnOmbre(true, 40), 1); assert.equal(plusGrossierEnOmbre(false, 2.2), 2); assert.equal(plusGrossierEnOmbre(true, 40, 3), 2)
})

test('cartes d\'ombre : une lampe garde sa case, une seule lampe fixe redessinée par image', () => {
  const C = new Cartes<string>(3), signe = () => 1, mobile = (s: string) => s === 'tram'
  assert.deepEqual(C.attribuer(['a', 'b', 'tram'], signe, mobile, false), [0, 1, 2])
  const suite = [0, 1, 2, 3].map(() => C.attribuer(['b', 'tram', 'a'], signe, mobile, false))
  assert.deepEqual(C.lampes, ['a', 'b', 'tram'])
  for (const d of suite) assert.ok(d.includes(2) && d.length <= 2)
  assert.deepEqual(new Set(suite.flat()), new Set([0, 1, 2]))
  assert.deepEqual(C.attribuer(['a', 'c'], signe, mobile, false), [1], 'la nouvelle lampe prend la case libre et se dessine tout de suite')
  assert.deepEqual(C.attribuer(['a', 'c'], signe, mobile, true), [0, 1])
})
