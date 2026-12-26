// Table des matières du jeu et tableaux de textures. L'ordre est celui des contrats, il ne change jamais.
import * as THREE from 'three'
import table from '../../../production/atelier/matieres.json'
interface M { id: number; nom: string; metal: number; teinte: number[]; taille_m: number; texture: boolean }
export const MATIERES = table as M[]
export const idMatiere = (n: string) => MATIERES.findIndex(m => m.nom === n)
// usure : couleur mise à nu et rugosité ; suie : sensibilité ; melange : casse la répétition ; normale ; rugosité de secours
const USURE: Record<string, number[]> = { laiton: [.92, .70, .36, .20], laiton_mat: [.86, .62, .30, .24], cuivre: [.92, .52, .38, .22], bronze: [.78, .55, .32, .24], fer_noir: [.40, .38, .36, .30], fonte: [.36, .35, .34, .34], acier: [.62, .61, .60, .18], acier_poli: [.72, .71, .70, .12], tole: [.50, .49, .48, .28], tole_rouillee: [.42, .38, .34, .34], zinc: [.60, .62, .64, .30], fer_blanc: [.66, .66, .64, .22], email_blanc: [.10, .06, .045, .6], email_bleu: [.12, .08, .06, .6], porcelaine: [.7, .68, .6, .3], plaque_sol: [.50, .49, .47, .24], mailles: [.5, .5, .48, .3] }
const RUG: Record<string, number> = { laiton: .30, laiton_mat: .44, cuivre: .38, bronze: .42, fer_noir: .52, fonte: .60, acier: .30, acier_poli: .14, tole: .46, tole_rouillee: .8, zinc: .48, fer_blanc: .32, email_blanc: .16, email_bleu: .14, porcelaine: .12, brique: .85, brique_vernissee: .2, pierre: .85, pave: .55, beton: .88, charbon: .5, cendre: .95, bitume: .5, toile: .8, mailles: .4, laine_laitier: .95, refractaire: .9, plaque_sol: .42, carreau_ciment: .6 }
const EMI: Record<string, number> = { braise: 9, lampe: 60, lueur: 2.2, arc: 70, signal_rouge: 14 }, STRUCT = new Set(['brique', 'brique_vernissee', 'pierre', 'pave', 'plaque_sol', 'carreau_ciment', 'mailles', 'refractaire'])
export function textureMatieres(): THREE.DataTexture {
  const n = MATIERES.length, d = new Float32Array(n * 16); let couche = 0
  MATIERES.forEach((m, i) => {
    const p = m.nom.startsWith('peinture'), us = USURE[m.nom] ?? (p ? [.34, .32, .30, .32] : [Math.min(1, m.teinte[0] * 1.9 + .02), Math.min(1, m.teinte[1] * 1.9 + .02), Math.min(1, m.teinte[2] * 1.9 + .02), 0]), e = EMI[m.nom] ?? 0
    d.set([...m.teinte, m.metal, m.taille_m, m.texture ? couche++ : -1, m.metal ? .55 : .9, RUG[m.nom] ?? (p ? .42 : .7), ...us, e, m.nom === 'porcelaine' || m.nom === 'charbon' ? .45 : e ? 0 : 1, STRUCT.has(m.nom) ? 0 : 1, e ? 3 : 0], i * 16)
  })
  const t = new THREE.DataTexture(d, 4, n, THREE.RGBAFormat, THREE.FloatType); t.needsUpdate = true; return t
}
const vide = (r: number, v: number, b: number, a: number) => { const t = new THREE.DataArrayTexture(new Uint8Array([r, v, b, a]), 1, 1, 1); t.format = THREE.RGBAFormat; t.needsUpdate = true; return t }
export const COUL_VIDE = vide(128, 128, 128, 128), NORM_VIDE = vide(128, 128, 128, 80)
/** charge toutes les textures et les assemble en deux tableaux RGBA : couleur + rugosité, normale + hauteur + patine */
export async function chargerTextures(base: string, taille: number, anis: number, suivi: (x: number) => void = () => { }): Promise<{ coul: THREE.DataArrayTexture; norm: THREE.DataArrayTexture }> {
  const L = MATIERES.filter(m => m.texture), n = L.length, A = new Uint8Array(taille * taille * 4 * n), B = new Uint8Array(taille * taille * 4 * n), cv = document.createElement('canvas'); cv.width = cv.height = taille; const g = cv.getContext('2d', { willReadFrequently: true })!; let fait = 0
  const lire = async (u: string) => { const r = await fetch(u); if (!r.ok) throw new Error(u); return createImageBitmap(await r.blob(), { colorSpaceConversion: 'none', resizeWidth: taille, resizeHeight: taille, resizeQuality: 'high' }) }
  const pixels = (i: ImageBitmap) => { g.drawImage(i, 0, 0); i.close(); return g.getImageData(0, 0, taille, taille).data }
  const file = L.map((m, k) => ({ m, k })), ouvrier = async () => { for (let t = file.shift(); t; t = file.shift()) { const { m, k } = t; try { const [ic, inn, ir] = await Promise.all(['c', 'n', 'r'].map(s => lire(`${base}/${m.nom}_${s}.webp`))), c = pixels(ic), a = k * taille * taille * 4; for (let i = 0; i < c.length; i += 4) { A[a + i] = c[i]; A[a + i + 1] = c[i + 1]; A[a + i + 2] = c[i + 2] } const nn = pixels(inn); for (let i = 0; i < nn.length; i += 4) { B[a + i] = nn[i]; B[a + i + 1] = nn[i + 1]; B[a + i + 2] = nn[i + 2] } const r = pixels(ir); for (let i = 0; i < r.length; i += 4) { A[a + i + 3] = r[i]; B[a + i + 3] = r[i + 1] } } catch (e) { const a = k * taille * taille * 4, s = m.teinte.map(x => Math.round(255 * Math.pow(x, 1 / 2.2))); for (let i = 0; i < taille * taille * 4; i += 4) { A.set([s[0], s[1], s[2], (RUG[m.nom] ?? .5) * 255], a + i); B.set([128, 128, 128, 80], a + i) } console.warn('texture manquante', m.nom) } suivi(++fait / n) } }
  await Promise.all([ouvrier(), ouvrier(), ouvrier()])
  const faire = (d: Uint8Array, s: boolean) => { const t = new THREE.DataArrayTexture(d as any, taille, taille, n); t.format = THREE.RGBAFormat; t.colorSpace = s ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = anis; t.needsUpdate = true; return t }
  return { coul: faire(A, true), norm: faire(B, false) }
}
