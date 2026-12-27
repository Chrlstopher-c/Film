// Dix jours d'ecosysteme sans rendu : aucune extinction ni explosion sans cause, sur plusieurs graines et avec deux coupures.
// node --test essais/ecosysteme/   (ECO_TABLE=1 pour le releve jour par jour)
import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { Eco, JOUR, AU_TAMBOUR, DERNIERE_CHALEUR, debitNapier, ouverte } from '../../src/monde/ecosysteme.ts'
import type { Contexte, Donnees, Fait } from '../../src/monde/ecosysteme.ts'

const D = JSON.parse(readFileSync(new URL('../../donnees/ecosysteme.json', import.meta.url), 'utf8')) as Donnees
const T0 = 5.5 * 3600
const tout = (): Contexte => ({ chaud: [true, true, true, true, true, true], artere: true })

/** jour 3 a 2 h : tout le quartier coupe six heures ; jour 6 : la rue des Chandeliers seule */
function contexte(t: number): Contexte {
  const c = tout()
  if (t >= 3 * JOUR + 7200 && t < 3 * JOUR + 8 * 3600) { c.chaud.fill(false); c.artere = false }
  if (t >= 6 * JOUR + 72000 && t < 6 * JOUR + 86000) c.chaud[0] = false
  return c
}

function jouer(graine: number, table = false) {
  const e = new Eco(D, T0, graine)
  const etats = e.fuites.map(ouverte)
  let vus = 0, minO = 99, maxO = 0, minR = 99, maxR = 0, seuils = 0
  const faits: Fait[] = []
  for (let t = T0; t <= T0 + 10 * JOUR; t += 120) {
    e.aller(t, contexte(t))
    // chaque fuite qui change d'etat a un fait qui le dit, avec sa cause
    const neufs = e.journal.slice(vus); vus = e.journal.length; faits.push(...neufs)
    e.fuites.forEach((f, i) => {
      if (ouverte(f) !== etats[i]) { assert.ok(neufs.some(x => x.id === f.id && x.type === (ouverte(f) ? 'ouverte' : 'fermee') && x.cause), `${f.id} change sans cause a ${t}`); etats[i] = ouverte(f) }
      assert.ok(f.croute >= 0 && f.croute < 30, `croute de ${f.id} : ${f.croute}`)
    })
    const o = e.fuites.filter(ouverte).length
    minO = Math.min(minO, o); maxO = Math.max(maxO, o); minR = Math.min(minR, e.rats); maxR = Math.max(maxR, e.rats)
    assert.equal(e.lames, 14, 'les lames ne se creent ni ne se perdent')
    assert.equal(e.phalenes.length, 24)
    for (const c of e.phalenes) assert.ok(c === AU_TAMBOUR || c === DERNIERE_CHALEUR || (c >= 0 && e.crache(e.fuites[c])), 'une phalene sur une fuite froide')
    for (const l of e.limaille) assert.ok(l >= 0 && l <= 1)
    assert.ok(e.interventions.length <= 2)
    const h = e.heure
    if (table && Math.abs(h - 1) < 0.017 && ++seuils) console.log(`jour ${e.jour} 01 h : ${o} fuites, croute ${e.fuites.reduce((s, f) => s + f.croute, 0).toFixed(1)} mm, ${e.rats} rats (stock ${e.nids.map(n => n.stock)}), phalenes sur ${new Set(Array.from(e.phalenes).filter(c => c >= 0)).size} fuites`)
  }
  return { e, faits, minO, maxO, minR, maxR }
}

test('dix jours : populations bornees, chaque changement a sa cause', () => {
  for (const graine of [417, 1, 6158, 99991, 7]) {
    const r = jouer(graine, !!process.env.ECO_TABLE && graine === 417)
    assert.ok(r.minR >= 4 && r.maxR <= 14, `rats ${r.minR}..${r.maxR}`)
    assert.ok(r.minO >= 1 && r.maxO <= 10, `fuites ${r.minO}..${r.maxO}`)
    const n = (t: string) => r.faits.filter(f => f.type === t).length
    assert.ok(n('ouverte') >= 3 && n('fermee') >= 5 && n('rat_ne') >= 5 && n('rat_vide') >= 5, `ouvertes ${n('ouverte')}, fermees ${n('fermee')}, nes ${n('rat_ne')}, vides ${n('rat_vide')}`)
    assert.ok(r.faits.some(f => f.type === 'depart' && f.cause.startsWith('colmateuse')), 'la colmateuse ne sort jamais')
    assert.ok(r.faits.some(f => f.type === 'depart' && f.cause.startsWith('reparateur')), 'le reparateur ne sort jamais')
    if (process.env.ECO_TABLE) console.log(`graine ${graine} : fuites ${r.minO}..${r.maxO}, rats ${r.minR}..${r.maxR}, ouvertes ${n('ouverte')}, fermees ${n('fermee')}, rats nes ${n('rat_ne')}, vides ${n('rat_vide')}, sorties ${n('depart')}`)
  }
})

test('coupure : les phalenes convergent vers la derniere chaleur', () => {
  const e = new Eco(D, T0), c = tout()
  c.chaud.fill(false); c.chaud[3] = true; c.artere = false
  e.aller(T0 + 600, c)
  for (const k of e.phalenes) assert.equal(e.fuites[k].rue, 3)
  c.chaud[3] = false; e.aller(T0 + 1200, c)
  for (const k of e.phalenes) assert.equal(k, DERNIERE_CHALEUR)
})

test('un remede par tuyau, et la sauvegarde reprend le meme cours', () => {
  const e = new Eco(D, T0), f = e.fuites[0]
  assert.ok(Math.abs(debitNapier(1, 4) - 1.6) < 0.1, 'trou de 1 mm sur la Capillaire : 1,6 kg/h')
  const v = e.fuites.find(x => x.tuyau === 'veine')!; e.ouvrir(v, 'essai'); assert.equal(e.fermer(v, 'joueur'), false); assert.equal(e.fermer(v, 'colmateuse'), false); assert.equal(e.fermer(v, 'reparateur'), true)
  assert.equal(e.fermer(f, 'joueur'), true); assert.ok(f.croute > 4, 'la croute reste apres le serrage')
  e.aller(T0 + 4 * JOUR, tout()); assert.equal(f.croute, 0, 'elle tombe en trois jours')
  const b = new Eco(D, T0); b.charger(e.sauver()); e.aller(T0 + 6 * JOUR, tout()); b.aller(T0 + 6 * JOUR, tout())
  assert.equal(b.sauver(), e.sauver())
})
