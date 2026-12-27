// Chaque pivot, cycle et ancre qu'un module cite doit exister dans le .bin. Une pièce absente est sautée : le module
// garde alors son volume de remplacement, et l'essai la contrôle tout seul le jour où elle arrive.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { existsSync, readFileSync } from 'node:fs'
import { inflateRawSync } from 'node:zlib'
import { CITEES, GOUPILLES, INSIGNES } from '../../src/monde/pieces-citees.ts'
import { decoder } from '../../src/rendu/piece.ts'
import { branche, partie } from '../../src/monde/pieces-outils.ts'

const JEU = new URL('../../', import.meta.url)
const chemin = (n: string) => new URL(`public/pieces/${n}.bin`, JEU)
const lus = new Map<string, ReturnType<typeof decoder> | null>()
const lire = (n: string) => {
  if (!lus.has(n)) { if (!existsSync(chemin(n))) lus.set(n, null); else { const b = inflateRawSync(readFileSync(chemin(n))); lus.set(n, decoder(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength) as ArrayBuffer)) } }
  return lus.get(n)!
}
const json = (n: string) => JSON.parse(readFileSync(new URL(`donnees/${n}.json`, JEU), 'utf8'))

test('pivots, cycles et ancres cités par les modules', t => {
  const manque: string[] = [], absentes: string[] = []
  for (const [nom, c] of Object.entries(CITEES)) {
    const p = lire(nom); if (!p) { absentes.push(nom); continue }
    for (const o of c.os ?? []) if (!p.os.some(x => x.nom === o)) manque.push(`${nom} : pivot ${o}`)
    for (const k of c.clips ?? []) if (!p.clips.some(x => x.nom === k)) manque.push(`${nom} : cycle ${k}`)
    for (const a of c.ancres ?? []) { const [g, cote] = a.split(':'); if (!p.ancres.some(x => x.genre === g && (!cote || (x as { cote?: string }).cote === cote))) manque.push(`${nom} : ancre ${a}`) }
  }
  if (absentes.length) t.diagnostic('absentes : ' + absentes.join(', '))
  assert.deepEqual(manque, [])
})

test('les acteurs des séquences : pièce ou repli, et les cycles demandés', () => {
  const manque: string[] = []
  for (const [id, s] of Object.entries<any>(json('sequences').sequences)) {
    const voulus = new Map<string, Set<string>>()
    for (const [n, d] of Object.entries<any>(s.acteurs ?? {})) if (d.piece) voulus.set(n, new Set(['repos', ...(d.cycle ? [d.cycle] : [])]))
    for (const pl of s.plans) for (const e of pl.evts ?? []) if (e[1] === 'cycle') voulus.get(e[2])?.add(e[3])
    for (const [n, cycles] of voulus) {
      const d = s.acteurs[n], p = lire(d.piece) ?? (d.repli ? lire(d.repli) : null)
      if (!p) { if (!d.boites && !d.si_absent) manque.push(`${id}.${n} : ni ${d.piece} ni repli`); continue }
      if (d.boites) continue                                   // un accessoire n'a pas de cycle
      if (p.clips.length) for (const c of cycles) if (!p.clips.some(x => x.nom === c)) manque.push(`${id}.${n} (${p.nom}) : cycle ${c}`)
    }
  }
  assert.deepEqual(manque, [])
})

test('les personnages nommés du récit ont leur pièce', () => {
  const R = json('recit'), manque: string[] = []
  const voir = (acteurs: Record<string, [string, string, number] | null> | undefined) => { for (const [k, a] of Object.entries(acteurs ?? {})) { if (!a) continue; const piece = a[0], p = lire(piece); if (!p) manque.push(`${k} : ${piece} absente`); else if (!p.clips.some(c => c.nom === 'repos')) manque.push(`${k} : ${piece} sans cycle repos`) } }
  const parcourir = (o: unknown): void => { if (!o || typeof o !== 'object') return; for (const [k, v] of Object.entries(o)) { if (k === 'acteurs') voir(v as never); else parcourir(v) } }
  parcourir(R)
  assert.deepEqual(manque, [])
})

test('chaque insigne se détache, la règle garde ses goupilles', () => {
  const p = lire('insignes_de_corps')
  if (p) {
    let somme = 0
    for (const nom of Object.values(INSIGNES)) {
      const m = partie(p, 'essai_' + nom, branche(p, p.os.findIndex(o => o.nom === nom)))
      assert.ok(m.niveaux[0].opaque > 0 && m.rayon < .15, `${nom} : ${m.niveaux[0].opaque} indices, rayon ${m.rayon}`); somme += m.niveaux[0].opaque
    }
    assert.equal(somme, p.niveaux[0].opaque, 'aucun triangle perdu ni compté deux fois')
  }
  const r = lire('regle_des_quarante')
  if (r) assert.ok(r.matrices && GOUPILLES.every(n => r.os.some(o => o.nom === n && o.parent === 0)))
})
