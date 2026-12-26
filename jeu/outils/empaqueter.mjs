// Empaquette une pièce brute de l'atelier pour le jeu : ordre des sommets, niveaux de détail, quantification, compression.
// Usage : node outils/empaqueter.mjs <fichier.brut> <sortie.bin>
import fs from 'node:fs'; import zlib from 'node:zlib'
import { MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer'
await MeshoptEncoder.ready; await MeshoptSimplifier.ready; MeshoptSimplifier.useExperimentalFeatures = true
const [, , entree, sortie] = process.argv, buf = fs.readFileSync(entree), nj = buf.readUInt32LE(0), J = JSON.parse(buf.subarray(4, 4 + nj).toString()), T = {}
for (const [n, t] of Object.entries(J.tableaux)) { const C = { f4: Float32Array, u4: Uint32Array }[t.type], len = t.forme.reduce((a, b) => a * b, 1); T[n] = new C(buf.buffer.slice(buf.byteOffset + 4 + nj + t.debut, buf.byteOffset + 4 + nj + t.debut + len * 4)) }
delete J.tableaux
let { pos, nor, uv, col, mat, osi, alea, tri, ani, cols } = T, n = pos.length / 3
// 1. niveaux de détail
const VERRE = new Set([25, 26]), opaque = [], verre = []
for (let i = 0; i < tri.length; i += 3) (VERRE.has(mat[tri[i]]) ? verre : opaque).push(tri[i], tri[i + 1], tri[i + 2])
const att = new Float32Array(n * 6); for (let i = 0; i < n; i++) { att[i * 6] = nor[i * 3]; att[i * 6 + 1] = nor[i * 3 + 1]; att[i * 6 + 2] = nor[i * 3 + 2]; att[i * 6 + 3] = col[i * 4]; att[i * 6 + 4] = col[i * 4 + 1] * .3; att[i * 6 + 5] = 0 }
// sommets fusionnés par position, os et matière pour les niveaux lointains
const cle = new Map(), rep = new Uint32Array(n); for (let i = 0; i < n; i++) { const k = Math.round(pos[i * 3] * 4000) + ',' + Math.round(pos[i * 3 + 1] * 4000) + ',' + Math.round(pos[i * 3 + 2] * 4000) + ',' + osi[i] + ',' + mat[i]; if (!cle.has(k)) cle.set(k, i); rep[i] = cle.get(k) }
const ops = new Uint32Array(opaque), vit = new Uint32Array(verre), base = ops.length / 3, grand = J.genre === 'batiment' || J.genre === 'structure' || J.genre === 'colosse'
const cibles = [1, .3, .085, .02], erreurs = grand ? [0, .0025, .009, .03] : [0, .006, .02, .06], niv = [], ech = MeshoptSimplifier.getScale(pos, 3)
for (let k = 0; k < 4; k++) {
  if (!k) { niv.push([ops, vit]); continue }
  let src = k === 1 ? ops : ops.map(i => rep[i]); const but = Math.max(180, Math.floor(base * cibles[k])) * 3
  let r = ops.length > but ? MeshoptSimplifier.simplifyWithAttributes(src, pos, 3, att, 6, [.35, .35, .35, .12, .05, 0], null, but, erreurs[k], ['Prune'])[0] : src
  if (k >= 2 && r.length > but * 1.7) { const s = MeshoptSimplifier.simplifySloppy(src, pos, 3, null, but, erreurs[k] * 2.5)[0]; if (s.length > 90) r = s }
  let v = vit; if (k >= 1 && vit.length > 60) v = MeshoptSimplifier.simplify(vit, pos, 3, Math.max(36, Math.floor(vit.length / 3 * cibles[k])) * 3, .05, ['Prune'])[0]; if (k === 3) v = new Uint32Array(0)
  niv.push([r, v])
}
// 2. ordre de cache, sommets renumérotés dans l'ordre d'emploi du niveau 0
const carte = new Int32Array(n).fill(-1), idx = []; let nv = 0
for (const x of niv.flat()) {
  if (!x.length) { idx.push(new Uint32Array(0)); continue }
  const y = new Uint32Array(x), [remap] = MeshoptEncoder.reorderMesh(y, true, true), inv = new Uint32Array(n); for (let i = 0; i < n; i++) if (remap[i] !== 0xffffffff) inv[remap[i]] = i
  const o = new Uint32Array(y.length); for (let i = 0; i < y.length; i++) { const g = inv[y[i]]; if (carte[g] < 0) carte[g] = nv++; o[i] = carte[g] } idx.push(o)
}
const org = new Uint32Array(nv); for (let i = 0; i < n; i++) if (carte[i] >= 0) org[carte[i]] = i
// 3. quantification : pos u16 x3 + os u16 | normale oct i8 x2, matière u8, aléa u8 | uv i16 x2 | col u8 x4
const mn = J.min, etd = Math.max(J.max[0] - mn[0], J.max[1] - mn[1], J.max[2] - mn[2], .001), S = new Uint8Array(nv * 20), D = new DataView(S.buffer), oct = (x, y, z) => { const s = Math.abs(x) + Math.abs(y) + Math.abs(z) || 1; let a = x / s, b = y / s; if (z < 0) { const t = a; a = (1 - Math.abs(b)) * (a < 0 ? -1 : 1); b = (1 - Math.abs(t)) * (b < 0 ? -1 : 1) } return [Math.round(a * 127), Math.round(b * 127)] }
for (let k = 0; k < nv; k++) { const i = org[k], o = k * 20; for (let c = 0; c < 3; c++) D.setUint16(o + c * 2, Math.max(0, Math.min(65535, Math.round((pos[i * 3 + c] - mn[c]) / etd * 65535))), true); D.setUint16(o + 6, osi[i], true); const [a, b] = oct(nor[i * 3], nor[i * 3 + 1], nor[i * 3 + 2]); D.setInt8(o + 8, a); D.setInt8(o + 9, b); S[o + 10] = mat[i]; S[o + 11] = alea[i]; D.setInt16(o + 12, Math.round(uv[i * 2] * 1024), true); D.setInt16(o + 14, Math.round(uv[i * 2 + 1] * 1024), true); for (let c = 0; c < 4; c++) S[o + 16 + c] = Math.round(col[i * 4 + c] * 255) }
// 4. filtres : différences puis plans d'octets
const plans16 = (a, pas) => { const n = a.length, o = new Uint8Array(n * 2); for (let c = 0, w = 0; c < pas; c++) { let p = 0; for (let i = c; i < n; i += pas, w++) { const d = (a[i] - p) << 16 >> 16; p = a[i]; const z = (d << 1) ^ (d >> 31); o[w] = z & 255; o[n + w] = (z >> 8) & 255 } } return o }
const plans32 = a => { const n = a.length, o = new Uint8Array(n * 4); let p = 0; for (let i = 0; i < n; i++) { const d = a[i] - p | 0; p = a[i]; const z = (d << 1) ^ (d >> 31); o[i] = z & 255; o[n + i] = z >>> 8 & 255; o[2 * n + i] = z >>> 16 & 255; o[3 * n + i] = z >>> 24 } return o }
const plans8 = a => { const m = a.length / 20, o = new Uint8Array(m * 20); for (let c = 0; c < 20; c++) { const deux = c < 8 || (c >= 12 && c < 16); if (deux && c % 2) continue; let p = 0; for (let i = 0; i < m; i++) { if (deux) { const v = a[i * 20 + c] | a[i * 20 + c + 1] << 8, d = (v - p) << 16 >> 16; p = v; const z = (d << 1) ^ (d >> 31); o[c * m + i] = z & 255; o[(c + 1) * m + i] = z >> 8 & 255 } else { const v = a[i * 20 + c], d = (v - p) << 24 >> 24; p = v; o[c * m + i] = ((d << 1) ^ (d >> 31)) & 255 } } } return o }
const blocs = [], ajoute = (nom, u8, info = {}) => { J.blocs[nom] = { debut: blocs.reduce((a, b) => a + b.length, 0), octets: u8.length, ...info }; const r = -u8.length & 3; blocs.push(u8); if (r) blocs.push(new Uint8Array(r)) }
J.blocs = {}; J.etendue = etd; J.sommets = nv; J.niveaux = []
ajoute('sommets', plans8(S), { n: nv })
{ let deb = 0; const g = new Uint32Array(idx.reduce((a, b) => a + b.length, 0)); for (let k = 0; k < 4; k++) { const o = idx[k * 2], v = idx[k * 2 + 1]; g.set(o, deb); g.set(v, deb + o.length); J.niveaux.push({ debut: deb, opaque: o.length, verre: v.length }); deb += o.length + v.length } ajoute('indices', plans32(g), { n: g.length }) }
if (ani.length) { const nb = J.os.length, im = ani.length / 12 / nb, q = new Int16Array(ani.length); let mx = .001; for (let i = 0; i < ani.length; i++) if (i % 4 === 3) mx = Math.max(mx, Math.abs(ani[i])); const p = 12 * nb; for (let i = 0; i < ani.length; i++) q[i] = Math.round(i % 4 === 3 ? ani[i] / mx * 32767 : Math.max(-1, Math.min(1, ani[i])) * 32767); ajoute('mouvement', plans16(q, p), { images: im, os: nb, translation: mx }) }
if (cols.length) { const q = new Int16Array(cols.length); const mc = cols.reduce((a, b) => Math.max(a, Math.abs(b)), .01); for (let i = 0; i < q.length; i++) q[i] = Math.round(cols[i] / mc * 32767); ajoute('collision', plans16(q, 3), { n: cols.length / 9, echelle: mc }) }
const js = Buffer.from(JSON.stringify(J)), pad = Buffer.alloc(-js.length & 3, 32), tete = Buffer.alloc(4); tete.writeUInt32LE(js.length + pad.length); const z = zlib.deflateRawSync(Buffer.concat([tete, js, pad, ...blocs.map(b => Buffer.from(b.buffer, b.byteOffset, b.length))]), { level: 9 }); fs.writeFileSync(sortie, z)
console.log(`   ${J.nom} : ${(z.length / 1024).toFixed(0)} Ko, niveaux ${J.niveaux.map(x => (x.opaque + x.verre) / 3 | 0).join(' / ')} triangles, ${nv} sommets`)
