// Volumes de secours : une pièce absente est remplacée par un volume à sa cote, pour que le quartier tienne debout pendant sa fabrication.
import { Fabrique } from '../rendu/fabrique.ts'
import type { Piece } from '../rendu/piece.ts'
import type { Gabarit } from './plan.ts'
const PAVE = 20, BRIQUE = 17, FONTE = 5, TOLE = 8, VITRE = 27, LAITON = 0, SOL = 29, NOIR = 4
export function secours(nom: string, g: Gabarit): Piece {
  const F = new Fabrique(), [l, p, h] = [g.dims[0] || .6, g.dims[1] || .6, g.dims[2] || 1.8]
  if (nom.startsWith('sol_') || nom === 'bascule_publique') F.boite(0, -.3, 0, l, .3, p, nom === 'sol_rue' ? SOL : PAVE, { suie: .3 })
  else if (nom === 'plancher_presses') { F.boite(0, -.3, 0, l, .3, p, 43, { suie: .4 }); for (let k = -2; k <= 2; k++) F.boite(k * 2.6, -1.1, 0, .3, .8, p, NOIR, { suie: .5 }) }
  else if (nom === 'belvedere') F.boite(0, -.4, -p / 2, l, .4, p, 43, { suie: .3 })
  else if (nom === 'nef_coque') { for (const s of [-1, 1]) { F.boite(s * (l / 2 - .5), 0, -p / 2, 1, h * .7, p, BRIQUE, { suie: .6 }); F.boite(s * 11, 0, -.5, 10, h * .7, 1, BRIQUE, { suie: .5 }) } F.boite(0, 16, -.5, 12, h * .7 - 16, 1, BRIQUE, { suie: .5 }); F.boite(0, h * .7, -p / 2, l, .5, p, 10); F.boite(0, -.3, -p / 2, l, .3, p, PAVE, { suie: .7 }); F.boite(0, 0, -p + .5, l, h * .7, 1, BRIQUE, { suie: .7 }) }
  else if (nom === 'montee') { for (let k = 0; k < 14; k++) { const y0 = k * 1.8, s = k % 2 ? 1 : -1; for (let m = 0; m < 10; m++) F.boite(-6 + s * (m - 4.5) * .3 - 0, y0 + m * .18, -4 - (k % 2) * 3, .3, .18, 2.4, 43); F.boite(-6 + s * 2.6, y0 + 1.7, -5.5, 2, .1, 6, 43) } }
  else if (g.genre === 'batiment') { F.boite(0, 0, -p / 2, l, h, p, BRIQUE, { suie: .35 }); const n = Math.max(2, Math.round(l / 2.7)), e = Math.round(h / 3.6); for (let k = 0; k < e; k++) for (let i = 0; i < n; i++) { const x = (i + .5) * l / n - l / 2, y = k * 3.6 + 1, a = 1.3, b = k ? 1.9 : 2.1; for (const [z, s] of [[.03, 1], [-p - .03, -1]]) F.quad([x - s * a / 2, y, z], [x + s * a / 2, y, z], [x + s * a / 2, y + b, z], [x - s * a / 2, y + b, z], VITRE); F.boite(x, y - .12, .06, a + .2, .12, .16, 19) } F.boite(0, h - .5, .12, l, .5, .3, 19) }
  else if (g.genre === 'creature' || g.genre === 'menuaille') { const H = Math.min(h, 2.4), r = Math.min(.5, H * .28); F.boite(0, H * .42, 0, r, H * .36, r * .7, LAITON); F.boite(0, H * .8, 0, r * .55, H * .18, r * .55, FONTE); for (const s of [-1, 1]) { F.boite(s * r * .3, 0, 0, r * .28, H * .42, r * .3, NOIR); F.boite(s * r * .68, H * .36, .02, r * .22, H * .4, r * .22, NOIR) } }
  else if (g.genre === 'vehicule') F.boite(0, .35, 0, Math.min(l, 3), h || 2.6, p || 9, 13)
  else if (nom.startsWith('silhouette')) { let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 16; i++) { const a = 10 + 18 * r(), H = 18 + 50 * r(), x = (r() - .5) * l, z = (r() - .5) * p; F.boite(x, 0, z, a, H, a * .8, BRIQUE, { suie: .7 }); F.boite(x, H, z, 1.5, 12, 1.5, BRIQUE) } }
  else if (nom === 'cheminee_mere') { for (let k = 0; k < 8; k++) F.boite(0, k * 30, 0, 22 - k * 1.7, 30, 22 - k * 1.7, BRIQUE, { suie: .5 }) }
  else if (nom === 'verriere_lointaine') for (let k = 0; k < 6; k++) F.boite(0, k * 40, 0, 560 - k * 90, 40, 560 - k * 90, 37)
  else if (nom.startsWith('passerelle')) { F.boite(0, -.2, 0, l, .2, p, 43); for (const s of [-1, 1]) F.boite(0, 1, s * p / 2, l, .08, .08, LAITON) }
  else if (nom.startsWith('artere')) F.boite(0, 5.1, 0, l, .6, .6, 33)
  else if (nom === 'rail_aerien') { F.boite(0, 9, 0, l, .5, .3, NOIR); F.boite(0, 0, 1.3, .4, 10, .4, NOIR) }
  else if (nom.startsWith('lanterne_cable') || nom === 'linge_mailles' || nom === 'cables_rue') F.boite(0, -.02, 0, 9.6, .04, .04, NOIR)
  else if (nom === 'reverbere') { F.boite(0, 0, 0, .16, 4.8, .16, FONTE); F.boite(0, 4.6, .5, .4, .5, .4, TOLE) }
  else if (nom === 'viaduc_arche') { for (const s of [-1, 1]) F.boite(s * 6.2, 0, -p / 2, 2.8, 12, p, BRIQUE, { suie: .5 }); F.boite(0, 8, -p / 2, l, 5, p, BRIQUE, { suie: .5 }) }
  else if (nom === 'quai_mur') F.boite(0, -2.6, 3.5, l, 2.6, 7, 19)
  else F.boite(0, 0, 0, l, h, p, TOLE)
  const P = F.finir(nom, g.genre); if (g.genre === 'batiment' || g.genre === 'structure') P.collision = soupe(P); if (nom === 'reverbere') P.lampes.push({ pos: [0, 4.5, .5], dir: [0, -1, 0], os: 0, puissance: 140, couleur: [1, .62, .27], portee: 13, angle: 150, ombre: true, groupe: 'rue' }); if (nom === 'lanterne_cable') P.lampes.push({ pos: [0, -.4, 0], dir: [0, -1, 0], os: 0, puissance: 110, couleur: [1, .62, .27], portee: 12, angle: 360, ombre: false, groupe: 'rue' }); if (nom === 'lanterne_murale') P.lampes.push({ pos: [0, 0, .5], dir: [0, -1, 0], os: 0, puissance: 80, couleur: [1, .62, .27], portee: 9, angle: 360, ombre: false, groupe: 'logis' }); if (nom === 'plancher_presses') P.lampes.push({ pos: [2, -1.5, 2], dir: [0, -1, 0], os: 0, puissance: 70, couleur: [1, .6, .26], portee: 11, angle: 170, ombre: false, groupe: 'rue' }); if (nom === 'brasero') P.lampes.push({ pos: [0, 1.15, 0], dir: [0, 1, 0], os: 0, puissance: 90, couleur: [1, .36, .08], portee: 9, angle: 360, ombre: true, groupe: 'braise' }); if (nom === 'forge' || nom === 'chaudiere' || nom === 'coulerie') P.lampes.push({ pos: [0, 2, 1], dir: [0, 0, 1], os: 0, puissance: 260, couleur: [1, .38, .09], portee: 16, angle: 200, ombre: false, groupe: 'forge' })
  return P
}
const soupe = (P: Piece): Float32Array => { const a = P.attributs.aPos.array, ix = P.indices.array, o = new Float32Array(ix.length * 3), e = P.etendue / 65535; for (let i = 0; i < ix.length; i++) for (let c = 0; c < 3; c++) o[i * 3 + c] = a[ix[i] * 4 + c] * e + P.min[c]; return o }
