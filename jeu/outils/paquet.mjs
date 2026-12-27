// Format .bin des pièces (lu par src/rendu/piece.ts) : ordre des sommets, quantification, filtres et compression.
import fs from 'node:fs'; import zlib from 'node:zlib'
import { MeshoptEncoder } from 'meshoptimizer'
await MeshoptEncoder.ready

const oct = (x, y, z) => { const s = Math.abs(x) + Math.abs(y) + Math.abs(z) || 1; let a = x / s, b = y / s; if (z < 0) { const t = a; a = (1 - Math.abs(b)) * (a < 0 ? -1 : 1); b = (1 - Math.abs(t)) * (b < 0 ? -1 : 1) } return [Math.round(a * 127), Math.round(b * 127)] }
/** sommet sur 20 octets : pos u16 x3 + os u16 | normale oct i8 x2, matière u8, aléa u8 | uv i16 x2 | col u8 x4 */
export function quantifier(S, o, p, n, uv, col, mat, osi, alea, mn, etd) {
  const D = new DataView(S.buffer, S.byteOffset + o, 20)
  for (let c = 0; c < 3; c++) D.setUint16(c * 2, Math.max(0, Math.min(65535, Math.round((p[c] - mn[c]) / etd * 65535))), true)
  D.setUint16(6, osi, true); const [a, b] = oct(n[0], n[1], n[2]); D.setInt8(8, a); D.setInt8(9, b); D.setUint8(10, mat); D.setUint8(11, alea)
  D.setInt16(12, Math.round(uv[0] * 1024), true); D.setInt16(14, Math.round(uv[1] * 1024), true)
  for (let c = 0; c < 4; c++) D.setUint8(16 + c, Math.round(col[c] * 255))
}
const zz = z => (z >>> 1) ^ -(z & 1)
export const plans16 = (a, pas) => { const n = a.length, o = new Uint8Array(n * 2); for (let c = 0, w = 0; c < pas; c++) { let p = 0; for (let i = c; i < n; i += pas, w++) { const d = (a[i] - p) << 16 >> 16; p = a[i]; const z = (d << 1) ^ (d >> 31); o[w] = z & 255; o[n + w] = (z >> 8) & 255 } } return o }
const plans32 = a => { const n = a.length, o = new Uint8Array(n * 4); let p = 0; for (let i = 0; i < n; i++) { const d = a[i] - p | 0; p = a[i]; const z = (d << 1) ^ (d >> 31); o[i] = z & 255; o[n + i] = z >>> 8 & 255; o[2 * n + i] = z >>> 16 & 255; o[3 * n + i] = z >>> 24 } return o }
const deux = c => c < 8 || (c >= 12 && c < 16)
const plans8 = a => { const m = a.length / 20, o = new Uint8Array(m * 20); for (let c = 0; c < 20; c++) { if (deux(c) && c % 2) continue; let p = 0; for (let i = 0; i < m; i++) { if (deux(c)) { const v = a[i * 20 + c] | a[i * 20 + c + 1] << 8, d = (v - p) << 16 >> 16; p = v; const z = (d << 1) ^ (d >> 31); o[c * m + i] = z & 255; o[(c + 1) * m + i] = z >> 8 & 255 } else { const v = a[i * 20 + c], d = (v - p) << 24 >> 24; p = v; o[c * m + i] = ((d << 1) ^ (d >> 31)) & 255 } } } return o }

/** ordre de cache d'une liste de triangles ; renumérote ses sommets dans la suite de carte (ancien -> nouveau) */
export function ordonner(x, n, carte, suivant) {
  if (!x.length) return [new Uint32Array(0), suivant]
  const y = new Uint32Array(x), [remap] = MeshoptEncoder.reorderMesh(y, true, true), inv = new Uint32Array(n); for (let i = 0; i < n; i++) if (remap[i] !== undefined && remap[i] !== 0xffffffff) inv[remap[i]] = i
  const o = new Uint32Array(y.length); for (let i = 0; i < y.length; i++) { const g = inv[y[i]]; if (carte[g] < 0) carte[g] = suivant++; o[i] = carte[g] }
  return [o, suivant]
}

/** J : entête (sans les blocs) ; S : sommets (20 octets chacun) ; idx : [opaque, verre] × 4 ; blocs : [nom, octets, info] déjà filtrés */
export function ecrire(J, S, idx, autres) {
  const blocs = [], ajoute = (nom, u8, info = {}) => { J.blocs[nom] = { debut: blocs.reduce((a, b) => a + b.length, 0), octets: u8.length, ...info }; const r = -u8.length & 3; blocs.push(u8); if (r) blocs.push(new Uint8Array(r)) }
  J.blocs = {}; J.sommets = S.length / 20; J.niveaux = []
  ajoute('sommets', plans8(S), { n: J.sommets })
  { let deb = 0; const g = new Uint32Array(idx.reduce((a, b) => a + b.length, 0)); for (let k = 0; k < 4; k++) { const o = idx[k * 2], v = idx[k * 2 + 1]; g.set(o, deb); g.set(v, deb + o.length); J.niveaux.push({ debut: deb, opaque: o.length, verre: v.length }); deb += o.length + v.length } ajoute('indices', plans32(g), { n: g.length }) }
  for (const [nom, u8, info] of autres) ajoute(nom, u8, info)
  const js = Buffer.from(JSON.stringify(J)), pad = Buffer.alloc(-js.length & 3, 32), tete = Buffer.alloc(4); tete.writeUInt32LE(js.length + pad.length)
  return zlib.deflateRawSync(Buffer.concat([tete, js, pad, ...blocs.map(b => Buffer.from(b.buffer, b.byteOffset, b.length))]), { level: 9 })
}

/** relit un .bin : { J, S (sommets 20 octets), indices, autres: blocs recopiés tels quels } */
export function lire(octets) {
  const ab = zlib.inflateRawSync(octets), nj = ab.readUInt32LE(0), J = JSON.parse(ab.subarray(4, 4 + nj).toString()), base = 4 + nj
  const B = n => ab.subarray(base + J.blocs[n].debut, base + J.blocs[n].debut + J.blocs[n].octets)
  const n = J.sommets, s = B('sommets'), S = new Uint8Array(n * 20)
  for (let c = 0; c < 20; c++) { if (deux(c) && c % 2) continue; let p = 0; for (let i = 0; i < n; i++) { if (deux(c)) { p = (p + zz(s[c * n + i] | s[(c + 1) * n + i] << 8)) & 65535; S[i * 20 + c] = p & 255; S[i * 20 + c + 1] = p >> 8 } else { p = (p + zz(s[c * n + i])) & 255; S[i * 20 + c] = p } } }
  const b = B('indices'), m = J.blocs.indices.n, indices = new Uint32Array(m); let p = 0; for (let i = 0; i < m; i++) { p = (p + zz((b[i] | b[m + i] << 8 | b[2 * m + i] << 16 | b[3 * m + i] << 24) >>> 0)) | 0; indices[i] = p }
  const autres = Object.keys(J.blocs).filter(k => k !== 'sommets' && k !== 'indices').map(k => { const { debut, octets, ...info } = J.blocs[k]; return [k, new Uint8Array(B(k)), info] })
  return { J, S, indices, autres }
}

/** attributs flottants d'un .bin relu, pour les sommets [0, n) */
export function attributs(J, S, n) {
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), col = new Float32Array(n * 4), mat = new Uint8Array(n), alea = new Uint8Array(n), osi = new Uint16Array(n), D = new DataView(S.buffer, S.byteOffset, S.length)
  for (let i = 0; i < n; i++) {
    const o = i * 20; for (let c = 0; c < 3; c++) pos[i * 3 + c] = D.getUint16(o + c * 2, true) / 65535 * J.etendue + J.min[c]
    osi[i] = D.getUint16(o + 6, true); let x = D.getInt8(o + 8) / 127, y = D.getInt8(o + 9) / 127; const z = 1 - Math.abs(x) - Math.abs(y); if (z < 0) { const t = x; x = (1 - Math.abs(y)) * (t < 0 ? -1 : 1); y = (1 - Math.abs(t)) * (y < 0 ? -1 : 1) }
    const l = Math.hypot(x, y, z) || 1; nor[i * 3] = x / l; nor[i * 3 + 1] = y / l; nor[i * 3 + 2] = z / l
    mat[i] = S[o + 10]; alea[i] = S[o + 11]; uv[i * 2] = D.getInt16(o + 12, true) / 1024; uv[i * 2 + 1] = D.getInt16(o + 14, true) / 1024
    for (let c = 0; c < 4; c++) col[i * 4 + c] = S[o + 16 + c] / 255
  }
  return { pos, nor, uv, col, mat, alea, osi }
}
/** écriture atomique : fichier temporaire à côté puis renommage */
export function poser(chemin, octets) { const t = `${chemin}.${process.pid}.tmp`; fs.writeFileSync(t, octets); fs.renameSync(t, chemin) }
