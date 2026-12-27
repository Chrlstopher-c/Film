// Dessine l'icône (roue dentée de laiton et manomètre) et l'écrit en .png, .ico et .icns : node bureau/icone.mjs
import fs from 'node:fs'
import zlib from 'node:zlib'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const ici = path.dirname(fileURLToPath(import.meta.url))
const mel = (a, b, t) => a.map((v, i) => v + (b[i] - v) * Math.max(0, Math.min(1, t)))
const LAITON = [[247, 228, 171], [178, 140, 69], [77, 55, 21]], EMAIL = [[239, 230, 204], [185, 171, 135]]
const laiton = (x, y) => { const t = (x + y) * .6 + .5; return t < .5 ? mel(LAITON[0], LAITON[1], t * 2) : mel(LAITON[1], LAITON[2], t * 2 - 1) }
const trait = (x, y, ax, ay, bx, by) => { const t = Math.max(0, Math.min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2))); return Math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay)) }
const angle = bar => (135 + bar / 20 * 270) * Math.PI / 180

/** couleur d'un point, x et y dans [-1, 1] ; null hors de l'icône */
function point(x, y) {
  const r = Math.hypot(x, y), a = Math.atan2(y, x), dent = Math.max(0, Math.min(1, Math.cos(a * 14) * 2.5 + .5)), bord = .86 + .11 * dent
  if (r > bord) return null
  if (r > bord - .025) return [42, 29, 11]
  if (r > .72) return Math.hypot(Math.abs(x) - .565, Math.abs(y) - .565) < .045 ? laiton(-x * 3, -y * 3) : laiton(x, y)
  if (r > .66) return [58, 42, 18]
  if (r > .60) return laiton(-x, -y)
  const fond = mel(EMAIL[0], EMAIL[1], Math.hypot(x + .2, y + .25) / .8)
  if (Math.hypot(x, y) < .085) return laiton(x * 6, y * 6)
  const p = angle(14), rouge = a < angle(0) - Math.PI * 2 + .001 ? a + Math.PI * 2 : a
  if (trait(x, y, -Math.cos(p) * .13, -Math.sin(p) * .13, Math.cos(p) * .46, Math.sin(p) * .46) < .032) return [28, 43, 69]
  for (let b = 0; b <= 20; b += 2) { const g = angle(b); if (trait(x, y, Math.cos(g) * (b % 4 ? .50 : .46), Math.sin(g) * (b % 4 ? .50 : .46), Math.cos(g) * .57, Math.sin(g) * .57) < (b % 4 ? .012 : .022)) return b >= 16 ? [156, 42, 26] : [43, 32, 20] }
  if (r > .52 && r < .58 && rouge >= angle(16) && rouge <= angle(20)) return [156, 42, 26]
  return fond
}

const TABLE = Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n >>> 0 })
const crc = b => { let c = 0xffffffff; for (const o of b) c = TABLE[(c ^ o) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0 }
const u32 = (n, le = false) => { const b = Buffer.alloc(4); le ? b.writeUInt32LE(n) : b.writeUInt32BE(n); return b }
function png(n) {
  const brut = Buffer.alloc((n * 4 + 1) * n)
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    let R = 0, V = 0, B = 0, A = 0
    for (let v = 0; v < 3; v++) for (let u = 0; u < 3; u++) { const c = point((i + (u + .5) / 3) / n * 2 - 1, (j + (v + .5) / 3) / n * 2 - 1); if (c) { R += c[0]; V += c[1]; B += c[2]; A++ } }
    if (A) brut.set([R / A, V / A, B / A, A / 9 * 255].map(Math.round), j * (n * 4 + 1) + 1 + i * 4)
  }
  const bloc = (nom, d) => { const c = Buffer.concat([Buffer.from(nom), d]); return Buffer.concat([u32(d.length), c, u32(crc(c))]) }
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), bloc('IHDR', Buffer.concat([u32(n), u32(n), Buffer.from([8, 6, 0, 0, 0])])), bloc('IDAT', zlib.deflateSync(brut, { level: 9 })), bloc('IEND', Buffer.alloc(0))])
}

const P = Object.fromEntries([16, 32, 48, 64, 128, 256, 512, 1024].map(n => [n, png(n)]))
fs.writeFileSync(path.join(ici, 'icone.png'), P[512])
// .ico et .icns ne sont qu'un sommaire devant des PNG
{ const T = [16, 32, 48, 64, 128, 256]; let debut = 6 + 16 * T.length; const tete = Buffer.from([0, 0, 1, 0, T.length, 0]), entrees = T.map(n => { const e = Buffer.alloc(16); e[0] = e[1] = n & 255; e.writeUInt16LE(1, 4); e.writeUInt16LE(32, 6); e.writeUInt32LE(P[n].length, 8); e.writeUInt32LE(debut, 12); debut += P[n].length; return e }); fs.writeFileSync(path.join(ici, 'icone.ico'), Buffer.concat([tete, ...entrees, ...T.map(n => P[n])])) }
{ const E = [['ic07', 128], ['ic08', 256], ['ic09', 512], ['ic10', 1024]].map(([nom, n]) => Buffer.concat([Buffer.from(nom), u32(P[n].length + 8), P[n]])); fs.writeFileSync(path.join(ici, 'icone.icns'), Buffer.concat([Buffer.from('icns'), u32(8 + E.reduce((a, b) => a + b.length, 0)), ...E])) }
