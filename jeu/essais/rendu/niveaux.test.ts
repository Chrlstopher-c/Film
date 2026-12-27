// node --test essais/rendu/niveaux.test.ts : niveaux de détail par composante, et reconversion d'un .bin sans toucher au niveau 0.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import zlib from 'node:zlib'
import { construireNiveaux } from '../../outils/niveaux.mjs'
import { quantifier, ordonner, ecrire, lire } from '../../outils/paquet.mjs'
import { refaire, differences } from '../../outils/refaire_niveaux.mjs'
import { decoder, trianglesNiveau } from '../../src/rendu/piece.ts'

/** garde-corps de 60 barreaux et 2 lisses sur 6 m, 300 rivets */
function gardeCorps() {
  const pos: number[] = [], nor: number[] = [], tri: number[] = []
  const boite = (x: number, y: number, z: number, a: number, b: number, c: number) => {
    for (let f = 0; f < 6; f++) {
      const ax = f >> 1, s = f & 1 ? 1 : -1, u = (ax + 1) % 3, v = (ax + 2) % 3, i = pos.length / 3, d = [a, b, c]
      for (const [p, q] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const m = [0, 0, 0]; m[ax] = s; m[u] = p; m[v] = q; pos.push(x + m[0] * d[0] / 2, y + m[1] * d[1] / 2, z + m[2] * d[2] / 2); const n = [0, 0, 0]; n[ax] = s; nor.push(...n) }
      if (s > 0) tri.push(i, i + 1, i + 2, i, i + 2, i + 3); else tri.push(i, i + 2, i + 1, i, i + 3, i + 2)
    }
  }
  for (let i = 0; i < 60; i++) boite(-3 + i * 6 / 59, .5, 0, .025, 1, .025)
  boite(0, 1.02, 0, 6.1, .06, .06); boite(0, .02, 0, 6.1, .06, .06)
  for (let i = 0; i < 300; i++) boite(-3 + i * .02, 1.06, 0, .008, .008, .008)
  const n = pos.length / 3, col = new Float32Array(n * 4); for (let i = 0; i < n; i++) col[i * 4] = 1
  return { pos: new Float32Array(pos), nor: new Float32Array(nor), uv: new Float32Array(n * 2), col, mat: new Uint32Array(n).fill(6), osi: new Uint32Array(n), alea: new Uint32Array(n), tri: new Uint32Array(tri), genre: 'objet', min: [-3.05, -.01, -.03], max: [3.05, 1.07, .03] }
}
const S = gardeCorps()
const R = construireNiveaux({ ...S }, [[900, 0], [300, 0], [120, 0]])
const point = (i: number) => i < S.pos.length / 3 ? [S.pos[i * 3], S.pos[i * 3 + 1], S.pos[i * 3 + 2]] : R.neufs[i - S.pos.length / 3].p

test('les plafonds tiennent, les rivets partent, le garde-corps ne se troue pas d\'un côté', () => {
  for (const [k, plafond] of [[1, 900], [2, 300], [3, 120]]) {
    const ix = R.niveaux[k][0]; assert.ok(ix.length / 3 <= plafond && ix.length > 0, `niveau ${k} : ${ix.length / 3}`)
    // chaque mètre du garde-corps garde au moins un barreau (un sommet à mi-hauteur ne suffit pas : on regarde les triangles hauts)
    const metres = new Set<number>()
    for (let t = 0; t < ix.length; t += 3) { const p = [0, 1, 2].map(j => point(ix[t + j])), y = p.map(q => q[1]), x = p.map(q => q[0]); if (Math.max(...y) - Math.min(...y) > .8 && Math.max(...x) - Math.min(...x) < .1) metres.add(Math.max(0, Math.min(5, Math.floor(x[0] + 3)))) }
    assert.equal(metres.size, 6, `niveau ${k}`)
  }
  for (let t = 0; t < R.niveaux[2][0].length; t++) assert.ok(point(R.niveaux[2][0][t])[1] < 1.055, 'un rivet reste au niveau 2')
})

test('reconversion : niveau 0 intact, relu par piece.ts, triangles jamais en hausse', () => {
  const n = S.pos.length / 3, carte = new Int32Array(n).fill(-1), grossier = S.tri.slice(0, 360)
  let nv = 0; const idx: Uint32Array[] = []
  for (const x of [S.tri, [], grossier, [], grossier, [], grossier, []]) { const [o, s] = ordonner(x, n, carte, nv); idx.push(o); nv = s }
  const T = new Uint8Array(nv * 20), etd = 6.1
  for (let i = 0; i < n; i++) quantifier(T, carte[i] * 20, S.pos.subarray(i * 3, i * 3 + 3), S.nor.subarray(i * 3, i * 3 + 3), [0, 0], [1, 0, 0, 0], 6, 0, 0, S.min, etd)
  const avant = ecrire({ nom: 'essai', genre: 'objet', min: S.min, max: S.max, etendue: etd, os: [{}], clips: [], lampes: [], ancres: [], emetteurs: [] }, T, idx, [])
  const apres = refaire(avant)
  assert.deepEqual(differences(avant, apres), [])
  const t = (o: Buffer) => lire(o).J.niveaux.map((x: { opaque: number }) => x.opaque)
  t(apres).forEach((v: number, k: number) => assert.ok(v <= t(avant)[k]))
  const ab = zlib.inflateRawSync(apres), p = decoder(ab.buffer.slice(ab.byteOffset, ab.byteOffset + ab.length) as ArrayBuffer)
  for (let k = 0; k < 4; k++) for (const v of trianglesNiveau(p, k)) assert.ok(Number.isFinite(v) && Math.abs(v) < 3.2)
})
