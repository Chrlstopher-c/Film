// Empaquette une pièce brute de l'atelier pour le jeu : ordre des sommets, niveaux de détail, quantification, compression.
// Usage : node outils/empaqueter.mjs <fichier.brut> <sortie.bin>
import fs from 'node:fs'
import { construireNiveaux } from './niveaux.mjs'
import { quantifier, plans16, ordonner, ecrire, poser } from './paquet.mjs'
const [, , entree, sortie] = process.argv, buf = fs.readFileSync(entree), nj = buf.readUInt32LE(0), J = JSON.parse(buf.subarray(4, 4 + nj).toString()), T = {}
for (const [n, t] of Object.entries(J.tableaux)) { const C = { f4: Float32Array, u4: Uint32Array }[t.type], len = t.forme.reduce((a, b) => a * b, 1); T[n] = new C(buf.buffer.slice(buf.byteOffset + 4 + nj + t.debut, buf.byteOffset + 4 + nj + t.debut + len * 4)) }
delete J.tableaux
let { pos, nor, uv, col, mat, osi, alea, tri, ani, cols } = T, n = pos.length / 3
// 1. niveaux de détail, composante par composante (voir niveaux.mjs)
const { niveaux, neufs } = construireNiveaux({ pos, nor, uv, col, mat, osi, alea, tri, genre: J.genre, min: J.min, max: J.max })
// 2. ordre de cache, sommets renumérotés dans l'ordre d'emploi du niveau 0
const carte = new Int32Array(n + neufs.length).fill(-1), idx = []; let nv = 0
for (const x of niveaux.flat()) { const [o, s] = ordonner(x, carte.length, carte, nv); idx.push(o); nv = s }
// 3. quantification
const mn = J.min, etd = Math.max(J.max[0] - mn[0], J.max[1] - mn[1], J.max[2] - mn[2], .001), S = new Uint8Array(nv * 20)
for (let i = 0; i < carte.length; i++) {
  if (carte[i] < 0) continue
  const v = i >= n ? neufs[i - n] : { p: pos.subarray(i * 3, i * 3 + 3), n: nor.subarray(i * 3, i * 3 + 3), uv: uv.subarray(i * 2, i * 2 + 2), col: col.subarray(i * 4, i * 4 + 4), mat: mat[i], osi: osi[i], alea: alea[i] }
  quantifier(S, carte[i] * 20, v.p, v.n, v.uv, v.col, v.mat, v.osi, v.alea, mn, etd)
}
// 4. mouvement et collision, puis écriture atomique
J.etendue = etd
const autres = [], ajoute = (nom, u8, info) => autres.push([nom, u8, info])
if (ani.length) { const nb = J.os.length, im = ani.length / 12 / nb, q = new Int16Array(ani.length); let mx = .001; for (let i = 0; i < ani.length; i++) if (i % 4 === 3) mx = Math.max(mx, Math.abs(ani[i])); const p = 12 * nb; for (let i = 0; i < ani.length; i++) q[i] = Math.round(i % 4 === 3 ? ani[i] / mx * 32767 : Math.max(-1, Math.min(1, ani[i])) * 32767); ajoute('mouvement', plans16(q, p), { images: im, os: nb, translation: mx }) }
if (cols.length) { const q = new Int16Array(cols.length); const mc = cols.reduce((a, b) => Math.max(a, Math.abs(b)), .01); for (let i = 0; i < q.length; i++) q[i] = Math.round(cols[i] / mc * 32767); ajoute('collision', plans16(q, 3), { n: cols.length / 9, echelle: mc }) }
const z = ecrire(J, S, idx, autres); poser(sortie, z)
console.log(`   ${J.nom} : ${(z.length / 1024).toFixed(0)} Ko, niveaux ${J.niveaux.map(x => (x.opaque + x.verre) / 3 | 0).join(' / ')} triangles, ${nv} sommets`)
