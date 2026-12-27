// Ceux qui tiennent un poste y restent, leur histoire finie.
import test from 'node:test'
import assert from 'node:assert/strict'
import { monter } from './banc.ts'

test('Eulalie tient son poste à la taverne après son histoire, à toute étape', async () => {
  const b = await monter(['recit'])
  try {
    const M = b.M as any
    let vus = new Map<string, unknown>()
    const vrai = M.hote.acteurs.bind(M.hote)
    M.hote.acteurs = (m: Map<string, unknown>) => { vus = m; vrai(m) }
    for (const e of ['1.nef', '3.libre', '6.libre', '9.libre_r']) {
      M.allerA(e, { 'fait.fonds': true })
      assert.ok(vus.has('eulalie'), `${e} : Eulalie absente`)
    }
  } finally { await b.fermer() }
})
