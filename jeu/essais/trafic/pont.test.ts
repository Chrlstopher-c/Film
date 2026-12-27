// La peniche et le pont levant : jamais sous un tablier baisse, jamais de levee sous un corps.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { PONT, quartier, surTablier } from '../../src/monde/trafic.ts'

const sous = (s: number) => s + 16 > -PONT.nez + .05 && s - 16 < PONT.nez - .05
function courir(R: ReturnType<typeof quartier>, secondes: number, voir: () => void) { for (let i = 0; i < secondes * 20; i++) { R.avancer(.05); voir() } }

test('le pont se leve avant la peniche et redescend apres elle, sans l\'arreter', () => {
  const R = quartier(), p = R.mobiles.find(m => m.nom === 'peniche')!, etats: string[] = []
  let passages = 0, etait = false, arrets = 0
  courir(R, 900, () => {
    if (etats[etats.length - 1] !== R.pont.etat) etats.push(R.pont.etat)
    if (sous(p.s)) assert.equal(R.pont.etat, 'haut')
    if (sous(p.s) && !etait) passages++
    etait = sous(p.s); if (p.cause === 'pont' && p.v < .01) arrets++
  })
  assert.ok(passages >= 4, `passages : ${passages}`)
  assert.ok(etats.join(' ').includes('bas annonce monte haut descend bas'))
  // seul le depart du jeu, a 5,5 m du pont, la fait attendre : 18 s au plus
  assert.ok(arrets * .05 < 20, `attente : ${arrets * .05} s`)
})

test('un joueur sur le tablier : la peniche attend, le tablier ne bouge pas', () => {
  const R = quartier(), p = R.mobiles.find(m => m.nom === 'peniche')!
  Object.assign(R.joueur, { x: 0, y: 0, z: 61, la: true })
  courir(R, 300, () => { assert.equal(R.pont.h, 0); assert.ok(!sous(p.s)) })
  assert.equal(R.pont.etat, 'annonce'); assert.ok(p.v < .01)
  R.joueur.z = 55
  courir(R, 120, () => { if (sous(p.s)) assert.equal(R.pont.etat, 'haut') })
  assert.ok(p.s > PONT.nez)
})

test('un corps gele sur le tablier compte comme le joueur, la pile du large aussi', () => {
  const R = quartier(); R.corps[0] = { x: 3, y: 0, z: 69.5, r: .35 }; R.n = 1
  courir(R, 200, () => assert.equal(R.pont.h, 0))
  assert.ok(surTablier(3, 0, 69.5)); assert.ok(!surTablier(3, 0, PONT.seuil)); assert.ok(!surTablier(3, -1.6, 66))
})

test('la manoeuvre survit a la sauvegarde', () => {
  const A = quartier(); courir(A, 10, () => { }); assert.notEqual(A.pont.etat, 'bas')
  const B = quartier(); B.reprendre(JSON.parse(JSON.stringify(A.etat())))
  assert.deepEqual([B.pont.etat, B.pont.h], [A.pont.etat, A.pont.h])
})
