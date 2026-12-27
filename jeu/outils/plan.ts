// Plan du quartier des Trois-Marteaux, écrit par règles : node outils/plan.ts -> donnees/quartier.json. Référence : docs/ville/quartier-des-trois-marteaux.md
import fs from 'node:fs'
import zlib from 'node:zlib'
import { dresser } from './scenes.ts'
const R = new URL('../../', import.meta.url).pathname, lire = (f: string) => JSON.parse(fs.readFileSync(R + f, 'utf8'))
const gab: Record<string, any> = {}; for (const f of ['batiments', 'structures', 'creatures', 'objets']) for (const x of lire(`production/pieces/${f}.json`)) gab[x.nom] = { genre: x.genre ?? 'objet', dims: (x.dims ?? []).map((v: number) => v / 100) }
const DOMAINES = ['economie', 'organisations', 'vehicules', 'ecosysteme'], liste = (f: string): any[] => { const d = lire(f); return Array.isArray(d) ? d : Object.values(d)[0] as any[] }
for (const d of DOMAINES) for (const x of liste(`production/domaines/${d}/pieces.json`)) gab[x.nom] ??= { genre: x.genre ?? x.lot ?? 'objet', dims: (x.dims ?? []).map((v: number) => v / 100) }
interface P { p: string; x: number; y: number; z: number; l?: number; e?: number; s?: number; o?: any }
const L: P[] = [], met = (p: string, x: number, y: number, z: number, l = 0, o: Partial<P> = {}) => { L.push({ p, x: +x.toFixed(3), y: +y.toFixed(3), z: +z.toFixed(3), l, ...o }) }
let gr = 417; const al = () => (gr = (gr * 16807) % 2147483647) / 2147483647, S = [-1, 1], N = 0, SUD = 0, NORD = 180, EST = 90, OUEST = -90, H = 25.2
// un poste pour 18 inscrits (K-P06) : treize en tout, celui de Mathurine compris
const POSTES: [number, number, number, number, number, string][] = [[30.4, 0, -30.55, SUD, 2, 'poste de la coulerie'], [-65.45, 0, -8, OUEST, 0, 'poste du Gel'], [12, 0, 47.9, SUD, 4, 'poste du quai'], [12, H, -29.9, SUD, 5, 'poste du belvédère'], [-50, 0, 4.75, NORD, 0, 'poste du dépôt'], [63.5, 0, -4.75, SUD, 0, 'poste des bains'], [-8.05, 0, -44, EST, 1, 'poste de la Gueuse'], [-8.05, 0, 19.5, EST, 1, 'poste des Cornues'], [-13.2, 0, -30.55, SUD, 2, 'poste des Cames'], [-26, 0, 30.55, NORD, 3, 'poste des entrepôts'], [52, 0, 30.55, NORD, 3, 'poste du Puisard'], [-40.2, H, 27.9, NORD, 5, 'poste du Midi']]
// --- sols
met('sol_carrefour', 0, 0, 0); for (const s of S) for (let k = 0; k < 6; k++) met('sol_tram', s * (14 + 12 * k), 0, 0, k % 2 ? 180 : 0)
for (const s of S) for (let k = 0; k < 4; k++) met('sol_chaussee', 0, 0, s * (10.8 + 12 * k), k % 2 ? 180 : 0)
for (const s of S) for (let k = 0; k < 6; k++) { met('sol_rue', s * (14 + 12 * k), .004, -27.6, 0); met('sol_rue', s * (14 + 12 * k), .004, 27.6, 180); met('sol_rue', s * (14 + 12 * k), .004, 49.8, 180) }
for (const s of S) for (const t of S) for (let k = 0; k < 4; k++) met('sol_rue', s * 69, .012, t * (10.8 + 12 * k), s > 0 ? EST : OUEST)
for (const s of S) for (const t of S) for (let k = 0; k < 2; k++) met('sol_rue', s * 33.2, -.022, t * (10.8 + 12 * k), EST)
for (let k = -3; k <= 3; k++) if (k) met('quai_mur', k * 24 - Math.sign(k) * 4, 0, 52.8, SUD); met('pont_canal', 0, 0, 52.8, SUD)
// sous tout le quartier, une dalle nue 6 cm sous les rues : les interstices entre façades, les fonds de cour et les bouts de rue
// ne donnent plus sur le vide. Sans pièce d'atelier : le volume de secours d'un « sol_ » est une dalle plane à ces cotes
gab.sol_fond = { genre: 'structure', dims: [360, 180, .3] }; met('sol_fond', 0, -.06, 52.8 - 90)
// le quai se poursuit au-delà des viaducs, son parapet avec lui
for (const s of S) for (const k of [4, 5, 6]) met('quai_mur', s * (k * 24 - 4), 0, 52.8, SUD)
// --- bâtiments
// cinquième valeur : échelle. Les rangées sont bloquées (files des rues de bout à un bout, venelle de l'autre) : le voisin du bout
// de rangée est réduit de 1,5 à 4 % plutôt que laissé à travers le mur d'à côté
const B: [string, number, number, number, number?][] = [['magasin_pieces', -20, -4.8, SUD], ['taverne', -41.6, -4.8, SUD], ['depot_tram', -57.4, -4.8, SUD, .965], ['forge', 20, -4.8, SUD], ['dynamo', 43.79, -4.8, SUD, .979], ['bains', 59.8, -4.8, SUD], ['guichet', -20, 4.8, NORD], ['greffeur', -41.6, 4.8, NORD], ['immeuble_a', -57.4, 4.8, NORD, .96], ['montee', 20, 4.8, NORD], ['poste_vannes', 41.05, 4.8, NORD], ['immeuble_b', 57.4, 4.8, NORD], ['ecole_cames', -17.6, -30.6, SUD], ['immeuble_c', -36.95, -30.7, SUD, .985], ['depot_charbon', -56.3, -30.6, SUD], ['coulerie', 19.85, -30.6, SUD], ['immeuble_a', 40.6, -30.6, SUD], ['immeuble_b', 57.8, -30.6, SUD], ['entrepot_quai', -22.4, 48, SUD], ['entrepot_quai', -51.2, 48, SUD], ['entrepot_quai', 22.4, 48, SUD], ['entrepot_quai', 51.2, 48, SUD], ['nef_coque', 0, -52.8, SUD]]
// les files des rues de bout passent à |x| = 67,3 (monde/trafic.ts) : aucun bâtiment ne dépasse 66,4, mesuré sur la pièce fabriquée
const emprise = (p: string): [number, number] => { const f = R + `jeu/public/pieces/${p}.bin`; if (!fs.existsSync(f)) return [-gab[p].dims[0] / 2, gab[p].dims[0] / 2]; const b = zlib.inflateRawSync(fs.readFileSync(f)), j = JSON.parse(b.subarray(4, 4 + b.readUInt32LE(0)).toString()); return [j.min[0], j.max[0]] }
for (const [p, x, z, l, e = 1] of B) { const [a, b] = emprise(p).map(v => v * e), [g, d] = l === NORD ? [-b, -a] : [a, b]; met(p, Math.max(-66.4 - g, Math.min(66.4 - d, x)), 0, z, l, e === 1 ? {} : { e }) }
for (const s of S) for (let k = 0; k < 5; k++) met('chaudiere', s * 7, 0, -52.8 - 5.2 - 8.1 * k, s > 0 ? OUEST : EST, { o: { rang: (s > 0 ? 6 : 1) + k } })
for (const s of S) { met('viaduc_arche', s * 76, 0, 0, s > 0 ? OUEST : EST); for (const z of [-15, -29, -43, 15, 29, 43]) met(z % 2 && Math.abs(z) < 40 ? 'immeuble_c' : 'immeuble_b', s * 72, 0, z * (Math.abs(z) === 29 ? 1.36 : Math.abs(z) === 43 ? 1.345 : 1.32), s > 0 ? OUEST : EST) }
// --- Presses
for (const s of S) for (const t of S) for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { if (s > 0 && t < 0 && j < 2) continue; if (s > 0 && t > 0 && i < 2 && j < 2) continue; met('plancher_presses', s * (14 + 12 * i), H, t * (10.8 + 12 * j), 90 * ((i + j) % 4)) }
met('belvedere', 37, H, -4.8, SUD); met('presses_alcoves', 26, H, -30.2, SUD); met('presses_atelier', 54, H, -30.2, SUD); met('presses_atelier', -54, H, 28, NORD); met('presses_logis', -52, H, -30.5, SUD); met('presses_logis', -24, H, -34, SUD); met('presses_logis', 50, H, 30, NORD); met('presses_logis', -22, H, 30, NORD); met('gare_aerienne', -30, H, -8.4, SUD)
for (const z of [-21.05, -40, 20, 40]) met('passerelle_large', 0, H, z, 0); for (const x of [-33.2, -56, 38, 60]) met('passerelle_rue', x, H, 0, EST); for (const x of [33.2, -49]) met('passerelle_rue', x, 7.2, 0, EST)
for (const [x, z] of [[-6.4, -19.6], [6.4, -40], [6.4, 20], [-6.4, 40]]) met('pilier_quatre_pieux', x, 0, z, 0)
for (let k = -6; k <= 6; k++) met('rail_aerien', k * 12, H, -17, 0)
// --- vapeur
// les jambes des portiques restent hors des files des rues transversales (z = ±27 et ±28,7) : les tronçons qui les
// enjambent sont décalés, et deux se recouvrent pour que le tube reste continu
for (const z of [-10.8, -22.7, -34.8, -46.8]) met('artere_600', 6.6, 0, z, EST); met('artere_lyre', 6.6, 0, 1.2, EST); for (const z of [13.2, 21.5, 33.2, 37.2, 49.2]) met('artere_600', 6.6, 0, z, EST)
// --- lumière de rue
for (const s of S) { for (let k = 0; k < 5; k++) { met('reverbere', s * (13 + 13 * k + (s > 0 ? 0 : 5)), 0, -3.05, SUD); met('reverbere', s * (19 + 13 * k - (s > 0 ? 3 : 0)), 0, 3.05, NORD) } for (const z of [-15, -31, 13, 31]) met('reverbere', s * 7.35, 0, z + s * 4, s > 0 ? OUEST : EST) }
for (const x of [-62, -44, -24, 22, 40, 60]) { met('lanterne_cable', x, 7.4, -27.6, EST, { e: .7 }); met('lanterne_cable', x + 6, 7.4, 27.6, EST, { e: .7 }) } for (const z of [-18, -40, 16, 38]) for (const s of S) met('lanterne_cable', s * 69, 7.2, z, 0, { e: .7 }); for (const z of [-14, 14]) for (const s of S) met('lanterne_murale', s * 32.05, 3, z, s > 0 ? EST : OUEST)
for (const x of [-62, -46, -30, -14, 14, 30, 46, 62]) met('reverbere', x, 0, 57.2, SUD)
for (const [x, z, l] of [[12, -8, 0], [30, -8, 0], [48, -8, 0], [62, -8, 0], [-14, -7, 0], [-48, -7, 0], [-14, 7, 180], [-40, 7, 180], [40, 7, 180], [60, 7, 180], [12, -24, 0], [40, -25, 0]]) met('reverbere', x, H, z, l)
// --- carrefour et mobilier
met('timbre_carrefour', 8.9, 0, -5.6, SUD); met('horloge_publique', 9.4, 0, 6.6, NORD); met('crieur', -9.6, 0, -6.4, SUD); met('fontaine_a_huile', -10.4, 0, 4.2, NORD); met('oeil_de_rue', -8.2, 7.5, -4.6, 45); met('poste_mathurine', -30.6, 0, 4.75, NORD); for (const [x, y, z, l] of POSTES) met('poste_commun', x, y, z, l)
met('abri_tram', -26, 0, -3.9, SUD); met('abri_tram', 26, 0, 3.9, NORD); met('kiosque_avis', 13.5, 0, 3.7, 0); met('kiosque_avis', -16, H, -8, 0)
const mob: [string, number, number, number, number, number][] = [['brasero', -36, 0, -25.2, 0, 1], ['brasero', 34, 0, 18, 0, 1], ['brasero', -58, 0, 50.4, 0, 1], ['brasero', 48, 0, 51, 0, 1], ['tas_membres', -10.4, 0, -25.3, 0, 1], ['tas_charbon', -63, 0, 49.3, 180, 1], ['tas_charbon', -6.2, 0, -47.6, 90, 1.2], ['tas_charbon', 26, 0, 51, 180, 1.2], ['etal_huile', -14.5, 0, 25.3, 0, 1], ['etal_pieces', -19.5, 0, 25.3, 0, 1], ['etal_huile', 44, 0, 25.3, 0, 1], ['etal_pieces', -25, 0, 25.3, 0, 1], ['borne_remontage', -12.6, 0, 4.4, 180, 1], ['borne_remontage', 35.6, 0, -4.4, 0, 1], ['chariot', -38, 0, -4, 80, 1], ['chariot', 15, 0, -25.15, 4, 1], ['coffre_cendre', 24.2, 0, -4.2, 0, 1], ['coffre_cendre', -52, 0, 4.2, 180, 1], ['tuyaux_empiles', -40, 0, 31.4, 0, 1], ['wagonnet', 4, 0, -48, 90, 1], ['bouche_purge', -22, .005, 3.2, 0, 1], ['bouche_purge', 47, .005, -3.3, 0, 1], ['bouche_purge', 3.4, .005, 26, 90, 1], ['bouche_purge', -38, .005, 27, 0, 1], ['echafaudage', 48, 0, 24.7, 180, 1], ['etabli', 28, 0, -9, 90, 1], ['enclume', 16, 0, -10, 30, 1]]
for (const [p, x, y, z, l, e] of mob) met(p, x, y, z, l, { e })
for (let i = 0; i < 34; i++) { const [x, z, l] = [[-12 - 54 * al(), -25.05 - .1 * al(), 0], [12 + 52 * al(), 30.2, 180], [-60 + 120 * al(), 48.5 + .4 * al(), 0], [7.3, 9 + 14 * al() + (i % 8 > 3 ? 25 : 0), 90]][i % 4]; if ((Math.abs(x) < 9 && Math.abs(z) > 46) || POSTES.some(q => Math.hypot(q[0] - x, q[2] - z) < 2.4) || Math.abs(Math.abs(x) - 33.2) < 1.8) continue; const t = al(); met(t < .5 ? 'caisse_fer' : t < .8 ? 'fut_huile' : 'seau_charbon', x, 0, z, l + (al() - .5) * 50); if (t < .22) met('caisse_fer', x + .1, .55, z, l + (al() - .5) * 60, { e: .92 }) }
for (const s of S) for (const x of [10.2, 11.8, 31, 35.6, 53.4]) for (const t of S) if (al() > .3) met('borne_garde', s * x, 0, t * 4.55)
for (const x of [-60, -46, -12, 16, 38, 56]) met('linge_mailles', x, 9 + 5 * al(), 0, EST); for (const x of [-52, -28, -16, 13, 29, 45, 64]) { met('cables_rue', x, 6.6 + 8 * al(), 0, EST); met('cables_rue', x + 5, 15 + 7 * al(), 0, EST) } for (const x of [-58, -40, -20, 16, 34, 54]) { met('linge_mailles', x, 6 + 6 * al(), 27.6, EST, { e: .66 }); met('cables_rue', x + 4, 8 + 8 * al(), -27.6, EST, { e: .66 }) }
for (const [x, z, l] of [[-28, -4.75, 0], [28, 4.75, 180], [-8.05, -14, 90], [-8.05, 15, 90], [8.05, -44, -90], [-37, 4.75, 180], [62, -4.75, 0], [-14, -30.55, 0]]) met('cadre_affiche', x, 1.1, z, l); for (const [x, z, l] of [[-9.4, -4.75, 0], [-9.4, 4.75, 180], [9.4, -4.75, 0], [-8.05, -6, 90], [-34.6, -4.75, 0], [65, 4.75, 180], [-65.6, -4.75, 0]]) met('plaque_rue', x, 3.1, z, l)
met('peniche', -30, -1.6, 66, EST); met('grue_quai', 30, 0, 56, SUD); met('grue_quai', -44, 0, 56, SUD)
for (const [x, z] of [[-60, -20], [-14, -44], [40, 40], [62, 16]]) met('citerne_toit', x, H, z, 90 * Math.floor(al() * 4))
// --- économie, organisations, véhicules, écosystème : pièces et places décrites dans production/domaines/
const mobiles: any[] = []; for (const d of DOMAINES) for (const q of liste(`production/domaines/${d}/placements.json`)) { if (q.mobile) { mobiles.push(q); continue } if (q.remplace) { let m = -1, D = 4.5; L.forEach((w, i) => { const k = Math.hypot(w.x - q.remplace.x, w.z - q.remplace.z); if (w.p === q.remplace.p && k < D) { D = k; m = i } }); if (m >= 0) L.splice(m, 1); else console.log('remplacement introuvable :', q.p, JSON.stringify(q.remplace)) } met(q.p, q.x, q.y ?? 0, q.z, q.l ?? 0, { e: q.e ?? 1 }) }
for (let i = L.length - 1; i >= 0; i--) if (/caisse_fer|fut_huile|seau_charbon/.test(L[i].p) && L.some(w => /fosse_aux|halle_au|presse_a|carcasse|entrepot/.test(w.p) && Math.abs(w.x - L[i].x) < 11 && Math.abs(w.z - L[i].z) < (/fosse|halle/.test(w.p) ? 1.6 : 2.4))) L.splice(i, 1)
// --- retouches : mesurées sur les pièces livrées (essais/plan) ; les places écrites dans production/domaines/ visaient les gabarits.
// [pièce, x, z du placement d'origine, nouvelle place ou null pour le retirer]
const RETOUCHES: [string, number, number, Partial<P> | null][] = [
  // accrochés : le dos sur la façade réelle
  ['lanterne_murale', -32.05, -14, { y: 2.8 }], ['lanterne_murale', -32.05, 14, null], ['lanterne_murale', 32.05, 14, null],
  ['cadre_affiche', -28, -4.75, { x: -28.1, z: -4.8 }], ['cadre_affiche', 28, 4.75, { x: 37.2, y: .9, z: 4.76 }], ['cadre_affiche', -37, 4.75, { x: 48.2, z: -4.74, l: 0 }], ['cadre_affiche', -14, -30.55, { x: -17.2, z: -30.71 }],
  ['plaque_rue', -34.6, -4.75, { x: -37.7, z: -5.33 }], ['plaque_rue', -9.4, -4.75, { z: -4.77 }], ['plaque_rue', 9.4, -4.75, { x: 9.5, z: -4.67 }], ['plaque_rue', 65, 4.75, { x: 60.1, y: 3.3, z: 4.77 }], ['plaque_rue', -65.6, -4.75, { x: -62.1, z: -4.8 }],
  ['mousse_de_condensation', -34.38, 11.4, { x: -34.4, z: 8.4 }], ['mousse_de_condensation', 34.38, -12.6, { x: 34.4, y: 3.04, z: -12.1 }], ['mousse_de_condensation', -7.98, -36.6, { x: -8.49, z: -37.8 }],
  ['nichoir_de_laiton', -34.4, 13.2, { z: 8.5 }], ['nichoir_de_laiton', -34.4, -9.6, { x: -34.35, y: 4.5, z: -9.2 }], ['nichoir_de_laiton', 34.4, -14.4, { z: -14.1 }], ['nichoir_de_laiton', -8, -39, { x: -8.23, y: 4.1, z: -43 }],
  // hors des portes, des trottoirs et les uns des autres
  ['timbre_carrefour', 8.9, -5.6, { x: 11.6, z: -4.6 }], ['borne_garde', 11.8, 4.55, null], ['kiosque_avis', -16, -8, { x: -13, z: -8.35 }], ['brasero', -58, 50.4, { z: 51.7 }], 
  ['coffre_cendre', 24.2, -4.2, { z: -4.45 }], ['coffre_cendre', -52, 4.2, { z: 4.45 }], ['chariot', -38, -4, { x: -39.8, z: -4.55, l: 0 }], ['wagonnet', 4, -48, { x: 6.6 }], ['tas_charbon', -63, 49.3, { z: 51.3 }],
  ['reverbere', -7.35, -19, { x: -6.75, z: -17.4 }], ['reverbere', 7.35, -11, null], ['reverbere', 7.35, 17, { x: 8.35 }], ['reverbere', 7.35, 35, { x: 8.35, z: 30.3 }], ['reverbere', 7.35, -30.9, null], ['tuyaux_empiles', -40, 31.4, { z: 30.4 }], ['lanterne_du_seuil', 53.4, -30.55, { x: 53.2, z: -30.6 }],
  // hors du gabarit des véhicules (rouleurs sur la ceinture, péniche, rame)
  ['bascule_publique', 0, 34.8, { z: 35.6 }], ['borne_garde', 53.4, -4.55, { x: 52.4 }], ['filtreur', 16.8, 62.8, { x: 15.8, z: 62.45 }], ['citerne_toit', -60, -20, { z: -21.35 }],
  ['reverbere', -14, 7, { z: 8.1 }], ['reverbere', -40, 7, { z: 8.1 }], ['reverbere', 40, 7, { z: 8.1 }], ['reverbere', 60, 7, { z: 8.1 }], ['reverbere', -14, -7, { z: -8.1 }], ['reverbere', -48, -7, { z: -8.1 }],
  ['borne_remontage', 35.6, -4.4, { x: 38.4 }], ['borne_garde', 35.6, -4.55, { x: 39.8 }], ['poste_commun', 12, 47.9, { x: 10.4, z: 48.5 }], ['seau_charbon', -63.92, -25.1, null], ['caisse_fer', -35.92, -25.13, null], ['etal_huile', 44, 25.3, { x: 40.2 }],
  // derrière le viaduc : sortie du volume d'attente qui l'enfermait (le sceau, lui, est chez lui dans la salle de la Grille)
  ['plaque_sans_visage', -79, 32.4, { x: -71.4, y: 0 }],
  // la presse à paquets : devant le mur de l'entrepôt, plus dedans (marche.json place son guichet en conséquence)
  ['presse_a_paquets', 11, 53, { z: 54.5 }],
  // cuves hors des logis ; la modelerie serrée par ses deux voisines : elles s'écartent (organisations.json suit)
  ['citerne_toit', -14, -44, { x: -11.7 }], ['citerne_toit', 40, 40, { x: 37.6 }],
  ['maison_de_la_grille', -72, 15.6, { z: 15.48 }], ['sceau_des_trente_et_un', -75.2, 15.6, { z: 15.48 }], ['soufflerie_de_laitier', -72, 41, { z: 41.2 }], ['damase_contretemps', -75, 38.2, { z: 38.4 }],
  // loge et agence poussées à l'est avec la coulerie retirée d'autant ; l'agence reste en deçà de la file de bout
  ['loge_des_bras', 40.6, -30.6, { x: 40.65 }], ['ernestine_la_goutte', 40.6, -36.2, { x: 40.65 }], ['bras_de_forge', 37.3, -36.2, { x: 37.35 }], ['bras_de_forge', 43.9, -36.2, { x: 43.95 }],
  ['agence_matricules', 57.8, -30.6, { x: 57.56 }], ['guichetier_a_tiroirs', 60.7, -30.6, { x: 60.46 }], ['lanterne_du_seuil', 53.2, -30.6, { x: 52.96 }],
  ['lanterne_du_seuil', 9.4, -30.6, { x: 9.25 }], ['cadre_affiche', 8.05, -44, { x: 7.9 }],
  // fond de décor derrière les viaducs : les quatre immeubles d'angle ne se rentrent plus dedans
  ['immeuble_b', -72, -57.835, { z: -58.95 }], ['immeuble_b', 72, -57.835, { z: -58.95 }], ['immeuble_c', 72, 39.44, { z: 38.8 }],
  // ce qui était sur les façades déplacées ou réduites suit ; les portes réduites sont dégagées
  ['cadre_affiche', 37.2, 4.76, { x: 36.65 }], ['cadre_affiche', 48.2, -4.74, { x: 47.9 }], ['borne_garde', -53.4, -4.55, { x: -51.6 }], ['coffre_cendre', -52, 4.45, { x: -51.3 }],
  // les phalènes livrées sont plaquées, dos au mur : chacune sur la surface qui la porte, avec sa mousse
  ['phalene_a_chaleur', -34.36, 11.1, { x: -34.397, z: 8.2 }], ['phalene_a_chaleur', -34.36, 11.6, { x: -34.397, z: 8.65 }], ['phalene_a_chaleur', -7.96, -36.2, { x: -8.297 }], ['phalene_a_chaleur', -7.96, -36.7, { x: -8.062 }], ['phalene_a_chaleur', -7.96, -37.1, { x: -8.157 }], ['phalene_a_chaleur', 34.36, -12.4, { x: 34.389 }],
  // hors de la porte latérale de l'école ; le lierre rejoint son courant (z -40.2)
  ['lierre_montant', -8, -40.8, { z: -40.9 }],
]
for (const [p, x, z, n] of RETOUCHES) { const t = L.filter(w => w.p === p && Math.abs(w.x - x) < .3 && Math.abs(w.z - z) < .3); if (!t.length) console.log('retouche sans objet :', p, x, z); for (const w of t) { if (n) Object.assign(w, n); else L.splice(L.indexOf(w), 1) } }
// --- pièces livrées qu'aucun module ne pose : chacune à son métier
met('concierge', -37.7, 0, -32, SUD); met('banc_veine', -55, 0, 4.4, NORD); met('banc_veine', 38.2, 0, 4.3, NORD); met('banc_veine', 61, 0, 4.4, NORD)
met('compteur_vapeur', 24.1, 1.1, -4.59, SUD); met('compteur_vapeur', -42.5, 1.1, 4.8, NORD); met('compteur_vapeur', -39, 1.1, -30.48, SUD)
met('enseigne_potence', -44.8, 3.2, -4.66, SUD); met('enseigne_potence', -44, 3, 4.76, NORD)
met('escalier_u', -61.47, H, -31.8, OUEST); met('escalier_u', 59.47, H, 31.3, EST)
met('batterie', -4, 0, 47.6, SUD); met('batterie', -66, 0, -6.4, OUEST); met('batterie', 48, 0, -4.3, SUD)
met('ramoneur', -30, H, -32, EST); for (const x of [9.2, 14, 18.8]) met('main_courante', x, 0, 57.6, SUD)
// --- pièces posées sur l'ancre que leur voisin livré leur réserve : elles suivent la façade si elle est refaite
const tete = (p: string) => { const b = zlib.inflateRawSync(fs.readFileSync(R + `jeu/public/pieces/${p}.bin`)); return JSON.parse(b.subarray(4, 4 + b.readUInt32LE(0)).toString()) }
const ancres = (p: string, f: (a: any) => boolean) => { const w = L.find(w => w.p === p)!, a = (w.l ?? 0) * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), e = w.e ?? 1; return (tete(p).ancres as any[]).filter(f).map(k => ({ x: w.x + e * (c * k.pos[0] + s * k.pos[2]), y: w.y + e * k.pos[1], z: w.z + e * (c * k.pos[2] - s * k.pos[0]), l: w.l ?? 0, a: k })) }
// les deux cabines de la Montée : l'une attend en bas, l'autre en haut
for (const c of ancres('montee', a => a.genre === 'ascenseur' && a.depart)) met('ascenseur', c.x, c.y, c.z, c.l)
// la pince du syndicat, sous le bout de la poutre de la loge (celle des Presses, plus haut, reste en façade)
{ const [k] = ancres('loge_des_bras', a => a.genre === 'accroche' && a.sorte === 'pince'), i = L.findIndex(w => w.p === 'pince_ouverte' && w.y < 10); if (k) Object.assign(L[i], { x: +k.x.toFixed(3), y: +k.y.toFixed(3), z: +k.z.toFixed(3) }) }
// la Dame-pendule en visite : au garde-corps du belvédère, face au puits du carrefour
met('dame_pendule', 23.6, H, -5.7, SUD)
// le Bras de poutre de la Nef II : sa travée de rail sous la traverse de la coque (13,9 m à z = -70,4) ; il dépose côté
// est, le tronçon de conduite pend au-dessus du cheminement, hors de la voie du convoi (|x| < 1,3)
met('bras_de_poutre', .6, +(13.9 - .52).toFixed(2), -70.4, SUD)
// le Chœur des têtes : hors du chemin, au bout de la rue du Gel, contre le dernier immeuble derrière le viaduc
met('choeur_des_tetes', -69.4, 0, -52, EST)
// deux araignées tireuses de fil au pied des bocaux de la dynamo : là où les bobinages grillés se ramassent
met('araignee', 47.25, 0, -3.55, 70); met('araignee', 48.8, 0, -3.6, -40)
// un petit tas de charbon à la gauche de chaque chauffeur de la Nef II (deux par façade), là où la pelle plonge
for (const s of S) for (let k = 0; k < 5; k++) for (const d of [0, s > 0 ? 1.7 : -1.7]) met('tas_charbon', s * 6.22, 0, +(-58 - 8.1 * k + d - s * .92).toFixed(2), s > 0 ? 295 : 115, { e: .4 })
// le lierre et ce qui le suit se règlent sur les murs : venelles, et dos de l'immeuble du Gel (sa porte reste libre)
for (const w of L) {
  const venelle = /^(lierre_|mousse_|nichoir_|phalene_)/.test(w.p)
  if (venelle && w.x > 33.9 && w.x < 34.6 && w.z > 0) w.x = +(w.x - .55).toFixed(3)
  if (venelle && Math.abs(w.z - 24.6) < .1 && w.x < -55) Object.assign(w, { x: +(w.x + 1.35).toFixed(3), z: +(w.z - .79).toFixed(3) })
  if (w.p === 'banc_veine' && Math.abs(w.x - 38.2) < .1) w.x = 37.65
}
// --- scènes d'usage (outils/scenes.ts) : ce qui peuple les vides
const figurants = dresser(met)
// --- lointains
for (let i = 0; i < 7; i++) { const a = (-90 + (i - 3) * 27) * Math.PI / 180, d = 150; met('cheminee_mere', d * Math.cos(a) * 1.15, -2, -250 + d * Math.sin(a) * .9, i * 51) }
for (let i = 0; i < 26; i++) { const a = i / 26 * 2 * Math.PI + .1, d = 165 + 95 * al(); const x = d * Math.cos(a), z = d * Math.sin(a); if (z < -90 && Math.abs(x) < 120) continue; met('silhouette_quartier', x, -4 - 14 * al(), z, 90 * Math.floor(al() * 4) + 20 * al(), { e: .8 + .7 * al() }) }
met('verriere_lointaine', 330, 40, 640, 200)
// --- circulation des habitants : grille de noeuds reliée par voisinage
const V = 4.6, nd: { x: number; y: number; z: number }[] = [], ar: any[] = [], cle = new Map<string, number>(), noeud = (x: number, y: number, z: number) => { const k = [x, y, z].map(v => Math.round(v * 5)).join(); if (!cle.has(k)) { cle.set(k, nd.length); nd.push({ x: +x.toFixed(2), y: +y.toFixed(2), z: +z.toFixed(2) }) } return cle.get(k)! }
const lier = (a: number, b: number, type = 'trottoir', largeur = 1.6) => { if (a !== b && !ar.some(e => (e.de === a && e.a === b) || (e.de === b && e.a === a))) ar.push({ de: a, a: b, type, largeur }) }
const ligne = (pts: number[][], pas: number, type = 'trottoir', largeur = 1.6) => { let pr = -1; const o: number[] = []; for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], d = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]), n = Math.max(1, Math.round(d / pas)); for (let k = i ? 1 : 0; k <= n; k++) { const t = k / n, q = noeud(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t); if (pr >= 0) lier(pr, q, type, largeur); pr = q; o.push(q) } } return o }
const proche = (x: number, y: number, z: number, max = 99) => { let m = -1, d = max; nd.forEach((p, i) => { const k = Math.hypot(p.x - x, (p.y - y) * 3, p.z - z); if (k < d) { d = k; m = i } }); return m }
// les trottoirs s'écartent vers la chaussée devant les abris, le kiosque et la fontaine (hors gabarit du tram, 2,42 m) ; ceux de la
// chaussée passent en deçà des quatre pieux (|x| = 4,6)
const contour = (t: number, x0: number, x1: number, z: number) => [[x0, 0, t * 3.75], [x0 + .9, 0, t * z], [x1 - .9, 0, t * z], [x1, 0, t * 3.75]]
for (const t of S) { ligne([[-70, 0, t * 3.75], ...(t < 0 ? [...contour(t, -29, -23, 2.85), [-8.6, 0, t * 3.75], [8.6, 0, t * 3.75]] : [...contour(t, -12.2, -8.6, 2.9).slice(0, 3), [-8.6, 0, 3.75], [8.6, 0, 3.75], ...contour(t, 11.2, 15.3, 2.75), ...contour(t, 23, 28.2, 2.85)]), [70, 0, t * 3.75]], 5.2); ligne([[-69, 0, t * 27.6], [-7, 0, t * 27.6], [7, 0, t * 27.6], [69, 0, t * 27.6]], 5.2, 'chaussee', 3); for (const s of S) { ligne([[s * V, 0, t * V], [s * V, 0, t * 27.6], [s * V, 0, t * 50]], 5.2, 'trottoir', 2); ligne([[s * 69, 0, t * 3.75], [s * 69, 0, t * 27.6], [s * 69, 0, t * 47]], 6, 'chaussee', 3); ligne([[s * 33.2, 0, t * 3.75], [s * 33.2, 0, t * 27.6]], 5, 'trottoir', 1.2) } }
ligne([[-69, 0, 50], [-V, 0, 50], [V, 0, 50], [69, 0, 50]], 6, 'chaussee', 4); for (const x of [-60, -36, -14, 17.5, 36, 60]) ligne([[x, 0, -3.75], [x, 0, 3.75]], 7, 'chaussee', 2); for (const s of S) { ligne([[s * V, 0, -V], [s * V, 0, -3.75], [s * V, 0, 3.75], [s * V, 0, V]], 7, 'chaussee', 2) } for (const z of [-40, -15, 15, 40]) ligne([[-V, 0, z], [V, 0, z]], 11, 'chaussee', 2)
ligne([[-V, 0, -46], [-2.6, 0, -53], [-2.6, 0, -98]], 7, 'chaussee', 3); ligne([[V, 0, -46], [2.6, 0, -53], [2.6, 0, -98]], 7, 'chaussee', 3); for (const z of [-60, -75, -90]) ligne([[-2.6, 0, z], [2.6, 0, z]], 9, 'chaussee', 3)
{ // Presses
  const Q = 10.31
  ligne([[Q, H, -7], [64, H, -7]], 6); ligne([[Q, H, -26], [64, H, -26]], 6); for (const x of [Q, 38, 64]) ligne([[x, H, -7], [x, H, -26]], 6); ligne([[38, H, -26], [39.8, H, -30], [39.8, H, -46]], 6); ligne([[-Q, H, -26], [-64, H, -26]], 6); ligne([[-Q, H, -7.35], [-64, H, -7.35]], 6); for (const x of [-Q, -46, -64]) ligne([[x, H, -7.35], [x, H, -26]], 6); ligne([[-Q, H, 7.35], [-64, H, 7.35]], 6); ligne([[-Q, H, 26], [-64, H, 26]], 6); for (const x of [-Q, -36, -64]) ligne([[x, H, 7.35], [x, H, 26]], 6); ligne([[34.5, H, 7], [64, H, 7]], 6); ligne([[Q, H, 29.5], [34.5, H, 29.5], [40, H, 28.6], [64, H, 27]], 6); ligne([[34.5, H, 7], [34.5, H, 29.5]], 6)
  for (const z of [-21.05, 20]) ligne([[-Q, H, z], [z > 0 ? 9 : Q, H, z]], 10, 'passerelle', 2.6); for (const x of [-33.2, -56, 38, 60]) ligne([[x, H, x < 0 ? -7.35 : -7], [x, H, x < 0 ? 7.35 : 7]], 7, 'passerelle', 1.2)
  for (const y of [0]) void y; let a = proche(20, 0, 3.75); for (let k = 1; k <= 7; k++) { const b = noeud(k % 2 ? 14 : 26, 3.6 * k, k % 2 ? 9 : 9.5), c = noeud(k % 2 ? 26 : 14, 3.6 * k - 1.8, 14); lier(a, c, 'escalier', 2.2); lier(c, b, 'escalier', 2.2); a = b } lier(a, proche(34.5, H, 9), 'passerelle', 2)
  // raccords des lignes voisines
  nd.forEach((p, i) => nd.forEach((q, j) => { if (j > i && Math.abs(p.y - q.y) < .3 && ![p, q].some(n => n.y < 1 && Math.abs(n.z) > 2.5 && Math.abs(n.z) < 3.2) && Math.hypot(p.x - q.x, p.z - q.z) < 3.4) lier(i, j, 'trottoir', 1.6) })) }
const rues = ['rue des Chandeliers de Fer', 'chaussée de la Gueuse', 'rue des Rivets', 'rue des Cornues', 'quai de la Grise', 'impasse du Tirant'], lieux: any[] = [], lieu = (type: string, x: number, y: number, z: number, rue: number, places?: number, nom?: string, especes?: string[]) => lieux.push({ type, noeud: proche(x, y, z), rue, ...(places ? { places } : {}), ...(nom ? { nom } : {}), ...(especes ? { especes } : {}) })
lieu('alcove', 26, H, -30, 5, 90, 'impasse du Tirant'); lieu('alcove', -57, 0, 3, 0, 40, 'immeuble du Gel'); lieu('alcove', 57, 0, 3, 0, 40, 'immeuble du Puisard'); lieu('alcove', -37, 0, -27, 2, 40, 'anciens moulins'); lieu('alcove', -24, H, -26, 5, 20, 'logis des contremaîtres')
lieu('atelier', 0, 0, -75, 1, 60, 'Nef II', ['chauffeur', 'soutier']); lieu('atelier', 20, 0, -3, 0, 24, 'forge des Trois-Marteaux'); lieu('atelier', 44, 0, -3, 0, 12, 'dynamo'); lieu('atelier', -57, 0, -3, 0, 14, 'dépôt des tramways'); lieu('atelier', 20, 0, -27, 2, 20, 'coulerie'); lieu('atelier', -20, 0, -3, 0, 12, 'Magasin des Pièces'); lieu('atelier', -22, 0, 50, 4, 30, 'entrepôts de la Grise', ['porteur', 'commun']); lieu('atelier', 30, 0, 50, 4, 30, 'quai de déchargement', ['porteur', 'commun']); lieu('atelier', 54, H, -26, 5, 40, 'ateliers des Presses'); lieu('atelier', -54, H, 26, 5, 40, 'ateliers du Midi'); lieu('atelier', -56, 0, -27, 2, 16, 'dépôt de charbon', ['porteur', 'soutier'])
lieu('poste', -30.6, 0, 3, 0, 1, 'poste de Mathurine'); for (const [x, y, z, l, r, n] of POSTES) lieu('poste', x + 1.9 * Math.sin(l * Math.PI / 180), y, z + 1.9 * Math.cos(l * Math.PI / 180), r, 1, n)
lieu('estaminet', -41, 0, -3, 0, 14, 'Aux Sept Cheminées'); lieu('fontaine', -10, 0, 4, 0, 6, 'fontaine du carrefour'); lieu('criee', -9, 0, -4, 0, 30, 'le Crieur'); lieu('criee', -5.2, 0, 35, 1, 24, 'tableau des cours'); lieu('atelier', -22, 0, 50, 4, 14, 'halle au seau'); lieu('atelier', 69, 0, 47, 4, 6, 'comptoir des gages'); lieu('atelier', 57, 0, -27.6, 2, 12, 'agence des Matricules'); lieu('atelier', 40, 0, -27.6, 2, 12, 'loge des Bras'); lieu('atelier', 69, 0, 18, 0, 10, 'remise des rouleurs'); lieu('atelier', -69, 0, 40, 0, 12, 'soufflerie de laitier'); lieu('bureau', -20, 0, 3, 0, 12, 'le Guichet'); [[41, 0, 3, 0], [5, 0, -16, 1], [-44, 0, -27, 2], [44, 0, 27, 3], [5, 0, 48, 4], [38, H, -26, 5]].forEach(([x, y, z, r]) => lieu('vannes', x, y, z, r, 1))
const o = { nom: 'quartier des Trois-Marteaux', gabarits: gab, placements: L, mobiles, vie: { nom: 'Trois-Marteaux', rues, noeuds: nd, aretes: ar, lieux, population: { nombre: 230 } }, figurants, joueur: { x: -5, y: 0, z: -44, cap: 0 } }
fs.writeFileSync(R + 'jeu/donnees/quartier.json', JSON.stringify(o)); const c: Record<string, number> = {}; for (const p of L) c[p.p] = (c[p.p] ?? 0) + 1
// connexité du graphe
const vu = new Set([0]), pile = [0]; while (pile.length) { const i = pile.pop()!; for (const e of ar) { const j = e.de === i ? e.a : e.a === i ? e.de : -1; if (j >= 0 && !vu.has(j)) { vu.add(j); pile.push(j) } } }
console.log(`${L.length} placements, ${Object.keys(c).length} pièces, ${nd.length} noeuds dont ${vu.size} reliés, ${ar.length} arêtes, ${lieux.length} lieux, sans gabarit : ${Object.keys(c).filter(k => !gab[k]).join(', ') || 'aucune'}`)
