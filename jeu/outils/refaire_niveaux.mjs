// Refait les niveaux 1 à 3 de pièces .bin à partir de leur niveau 0, sans Blender. Le niveau 0, les os, cycles, ancres, lampes,
// collisions et émetteurs ne bougent pas.
// Usage : node outils/refaire_niveaux.mjs [--sortie dossier] [--recent minutes] <piece.bin> ...
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'
import { construireNiveaux } from './niveaux.mjs'
import { lire, attributs, quantifier, ordonner, ecrire, poser } from './paquet.mjs'

/** tout ce qui n'est pas un niveau 1 à 3 doit sortir intact ; rend la liste de ce qui a changé */
export function differences(avant, apres) {
  const a = lire(avant), b = lire(apres), d = []
  const sans = J => JSON.stringify(Object.keys(J).filter(k => !['blocs', 'niveaux', 'sommets'].includes(k)).sort().map(k => [k, J[k]]))
  if (sans(a.J) !== sans(b.J)) d.push('entête (os, cycles, ancres, lampes, émetteurs)')
  const N = x => x.J.niveaux[0], ia = a.indices.subarray(N(a).debut, N(a).debut + N(a).opaque + N(a).verre), ib = b.indices.subarray(N(b).debut, N(b).debut + N(b).opaque + N(b).verre)
  if (N(a).opaque !== N(b).opaque || N(a).verre !== N(b).verre || ia.some((x, i) => x !== ib[i])) d.push('indices du niveau 0')
  let n = 0; for (const i of ia) if (i >= n) n = i + 1
  if (!Buffer.from(a.S.buffer, 0, n * 20).equals(Buffer.from(b.S.buffer, 0, n * 20))) d.push('sommets du niveau 0')
  for (const nom of ['mouvement', 'collision']) { const x = a.autres.find(y => y[0] === nom), y = b.autres.find(z => z[0] === nom); if (!x !== !y || x && !Buffer.from(x[1]).equals(Buffer.from(y[1]))) d.push(nom) }
  return d
}

/** octets d'un .bin -> octets du .bin aux niveaux refaits */
export function refaire(octets) {
  const { J, S, indices, autres } = lire(octets), avant = J.niveaux.map(x => [x.opaque / 3, x.verre / 3])
  const { debut, opaque, verre } = J.niveaux[0], tri = indices.slice(debut, debut + opaque + verre)
  let n = 0; for (const i of tri) if (i >= n) n = i + 1
  const A = attributs(J, S, n), { niveaux, neufs } = construireNiveaux({ ...A, tri, genre: J.genre, min: J.min, max: J.max }, avant.slice(1))
  const carte = new Int32Array(n + neufs.length).fill(-1); for (let i = 0; i < n; i++) carte[i] = i
  const idx = [indices.slice(debut, debut + opaque), indices.slice(debut + opaque, debut + opaque + verre)]; let nv = n
  for (const x of niveaux.slice(1).flat()) { const [o, s] = ordonner(x, carte.length, carte, nv); idx.push(o); nv = s }
  const T = new Uint8Array(nv * 20); T.set(S.subarray(0, n * 20))
  neufs.forEach((v, k) => { const j = carte[n + k]; if (j >= 0) quantifier(T, j * 20, v.p, v.n, v.uv, v.col, v.mat, v.osi, v.alea, J.min, J.etendue) })
  return ecrire(J, T, idx, autres)
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const a = process.argv.slice(2); let sortie = null, recent = 15
  while (a[0]?.startsWith('--')) { const o = a.shift(); if (o === '--sortie') sortie = a.shift(); else if (o === '--recent') recent = +a.shift() }
  if (sortie) fs.mkdirSync(sortie, { recursive: true })
  for (const f of a) {
    const nom = path.basename(f, '.bin'), age = () => (Date.now() - fs.statSync(f).mtimeMs) / 6e4
    if (!sortie && age() < recent) { console.log(`   ${nom} : sautée (modifiée il y a ${age().toFixed(0)} min)`); continue }
    const t0 = Date.now(), m = fs.statSync(f).mtimeMs, avant = fs.readFileSync(f), apres = refaire(avant), tris = o => lire(o).J.niveaux.map(x => (x.opaque + x.verre) / 3 | 0).join(' / ')
    const d = differences(avant, apres); if (d.length) { console.log(`   ${nom} : REFUSÉE, changerait ${d.join(', ')}`); process.exitCode = 1; continue }
    if (!sortie && fs.statSync(f).mtimeMs !== m) { console.log(`   ${nom} : sautée (réécrite pendant le calcul)`); continue }
    poser(sortie ? path.join(sortie, nom + '.bin') : f, apres)
    console.log(`   ${nom} : ${tris(avant)}  ->  ${tris(apres)}  (${(avant.length / 1024).toFixed(0)} -> ${(apres.length / 1024).toFixed(0)} Ko, ${((Date.now() - t0) / 1000).toFixed(1)} s)`)
  }
}
