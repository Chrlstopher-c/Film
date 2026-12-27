// Essai d'accord des domaines. Usage : node production/domaines/verifier.mjs [--tout]
// Contrôle : noms, fiches, longueur des briefs, puis emprises orientées, voies, files, passages de 1,2 m, accès aux postes et aux portes.
// Bloquant : tout conflit où entre une pièce des domaines. Les conflits déjà présents dans quartier.json sont comptés à part (--tout les liste).
import fs from 'node:fs'
const D = new URL('./', import.meta.url).pathname, R = D + '../../', lire = f => JSON.parse(fs.readFileSync(f, 'utf8'))
const DOMAINES = ['vehicules', 'organisations', 'ecosysteme', 'economie'], TOUT = process.argv.includes('--tout')
const mal = [], dire = t => { if (!mal.includes(t)) mal.push(t) }

// ---------- pièces
const connues = new Map(), neuves = new Map()
for (const f of ['creatures', 'batiments', 'structures', 'objets']) for (const p of lire(`${R}production/pieces/${f}.json`)) connues.set(p.nom, p)
for (const d of DOMAINES) for (const p of lire(`${D}${d}/pieces.json`)) {
  if (connues.has(p.nom)) dire(`nom déjà pris par production/pieces : ${p.nom}`)
  if (neuves.has(p.nom)) dire(`nom en double : ${p.nom} (${neuves.get(p.nom).domaine}, ${d})`)
  neuves.set(p.nom, { ...p, domaine: d })
  const mots = p.brief.split(/\s+/).length; if (mots < 90 || mots > 160) dire(`brief de ${mots} mots : ${p.nom}`)
  for (const f of [...(p.fiches ?? []), ...(p.fiche ? [p.fiche] : [])]) if (!fs.existsSync(R + f)) dire(`fiche absente : ${p.nom} -> ${f}`)
  if (!['batiment', 'structure', 'creature', 'objet'].includes(p.lot)) dire(`lot inconnu : ${p.nom}`)
  if (p.lot === 'creature' && !p.famille) dire(`famille absente : ${p.nom}`)
  if (![1, 2, 3].includes(p.priorite)) dire(`priorité absente : ${p.nom}`)
  if (!/triangles/.test(p.brief)) dire(`budget absent : ${p.nom}`)
}

// ---------- emprises au repos, en mètres, repère local à l = 0 : façade vers +z, x à droite. [x0, x1, z0, z1, y0, y1]
const C = (l, p, h, y = 0) => [[-l / 2, l / 2, -p / 2, p / 2, y, y + h]]            // posé, centré
const M = (l, p, h, y = 0) => [[-l / 2, l / 2, 0, p, y, y + h]]                     // dos au mur
const B = (l, p, h, ...s) => [[-l / 2, l / 2, -p, 0, 0, h], ...s]                   // bâtiment et ses saillies
const FORMES = {
  // existant
  viaduc_arche: [[-7.5, -4.8, -7, 0, 0, 16], [4.8, 7.5, -7, 0, 0, 16]], pilier_quatre_pieux: C(2.6, 2.6, 25.2), artere_600: C(12, .8, .8, 5), artere_lyre: C(12, .8, 4, 5),
  reverbere: C(.36, .36, 5.2), poste_commun: M(1.8, .8, 2.7), poste_mathurine: M(1.6, .7, 2.6), abri_tram: C(3, 1.2, 2.7), kiosque_avis: C(1.3, 1.3, 3.2), brasero: C(.6, .6, 1.05), tas_membres: C(2, 1.6, 1.1), tas_charbon: C(2.6, 1.8, .9),
  etal_huile: C(2.6, 1.4, 2.4), etal_pieces: C(2.8, 1.6, 2.3), borne_remontage: C(.3, .3, 1.1), chariot: C(1.8, .9, .95), coffre_cendre: C(.7, .5, .6), tuyaux_empiles: C(4, 1.3, .9), wagonnet: C(2, 1.2, 1.3), echafaudage: M(7.2, 1.5, 10.8), etabli: C(2, .8, .95), enclume: C(.75, .35, .85),
  caisse_fer: C(.9, .6, .55), fut_huile: C(.58, .58, .88), seau_charbon: C(.32, .32, .3), borne_garde: C(.25, .25, .6), cadre_affiche: M(1.2, .12, 1.8), timbre_carrefour: C(1, 1, 5.2), horloge_publique: C(1.8, 1.8, 6), crieur: C(2.4, 2, 4), fontaine_a_huile: C(1.6, 1.6, 2.6), grue_quai: C(5, 4, 14), chaudiere: B(6.2, 9, 14), bras_de_forge: C(1.4, 1.4, 3),
  nef_coque: [[-16, -6, -1, 0, 0, 30], [6, 16, -1, 0, 0, 30], [-16, -15, -48, 0, 0, 30], [15, 16, -48, 0, 0, 30]], rail_aerien: [[-.4, .4, -1.5, 1.5, 0, 12]], citerne_toit: C(4.2, 4.2, 7), pont_canal: [[-8, -6.5, 0, 18, 0, 9], [6.5, 8, 0, 18, 0, 9]],
  // véhicules (au départ) et supports
  remise_rouleurs: B(19.4, 19.4, 21.6), col_de_recharge: C(1.1, 1.1, 5), carcasse_rouleur: C(3.6, 1.8, 1.7),
  // organisations : ce qui dépasse la façade est décrit à sa hauteur
  loge_des_bras: B(16.6, 19, 23.4, [-6.5, -5, 0, 2.2, 6, 7.5], [-8.3, 8.3, 0, .9, 4, 5]), modelerie_premier_moule: B(13, 17, 23, [-4, 4, 0, 1.1, 0, 9]), agence_matricules: B(16.6, 17, 23, [4.1, 8.3, 0, .9, 0, 18]), fosse_aux_numeros: B(26, 15.7, 17), tour_tiede: B(8.8, 12, 25.2, [-4.4, 4.4, 0, .8, 3, 25]),
  soufflerie_de_laitier: B(13.6, 16, 19, [-3.5, 3.5, 0, 1.2, 3, 8]), poste_de_la_haie: B(9, 15, 19.5, [-4.5, 4.5, 0, 1.1, 2.6, 6]), maison_de_la_grille: B(10.6, 15, 20, [-1.5, 1.5, 0, .7, 0, 2.4]),
  haie_membre: C(.9, .6, 1.95), ernestine_la_goutte: C(1, 1, 1.2, -1.2), guichetier_a_tiroirs: M(1.5, .25, 2.9), lucien_trente_neuf: C(.6, .5, 1.7), cyprien_surcote: C(.6, .5, 1.8), damase_contretemps: C(.6, .6, 1.7), pince_ouverte: M(1.9, .9, 1.5, -1.5), hampe_trois_points: C(.6, .6, 2.9), plaque_sans_visage: C(.5, .5, 1.3), lanterne_du_seuil: M(.5, .6, .76), regle_des_quarante: M(.64, .06, .22), tablier_manometre: M(.24, .6, .34, -.34), collier_a_vis: C(.78, .7, .8, -.5), sceau_des_trente_et_un: C(1.2, .75, 1.5),
  // écosystème
  arbre_a_soupapes: C(1.5, 1.5, 5.6), lierre_courant: M(3.6, .42, 1.1, -.55), lierre_montant: M(1.2, .45, 3.9), champignons_de_cendre: C(1.3, 1.8, 1.65), mousse_de_condensation: M(.7, .14, 1.3, -1.3), nichoir_de_laiton: M(.6, .42, .78, -.39), moule_nid: M(.5, .42, 5.4), pince_nez: C(.12, .12, .12), goutteuse: C(.19, .16, .19), filtreur: C(.55, .9, .75, -.15), phalene_a_chaleur: M(.2, .05, .2), scolopendre_de_conduite: C(.9, 6, .9, -.45),
  // économie
  halle_au_seau: [[-4.8, 5, -17.4, 0, 0, 21], [-14.4, -4.8, -17.4, -1.6, 0, 13], [5, 14.4, -17.4, -1.6, 0, 11], [12.2, 13.4, -1.6, 0, 0, 11]], tableau_des_cours: B(7.2, 1.6, 8.8), bascule_publique: [[-8, -6.2, -4.8, -3.6, 0, 4.2]], comptoir_des_gages: B(17.2, 19.4, 21), caissiere_aux_tubes: C(3, 3, 5.6), presse_a_paquets: B(5.2, 3.6, 6.4), etal_au_seau: C(2.6, 1.4, 2.4), etal_double_fond: C(1.4, .6, 2.1),
}
// longueur, largeur, hauteur des rouleurs : elles règlent les files, pas le décor
const ROULEURS = { porteuse_de_vapeur: [3.4, 1.5, 2.3], dameur: [4.2, 1.9, 3.1], citerne: [3.9, 1.5, 2.4], triporteur: [2.2, 1.1, 1.9], draisine: [2.4, 1.5, 1.9], colmateuse: [4.4, 1.5, 2.8], berline: [3.2, 1.5, 2.7], chevre_a_vapeur: [5.2, 1.7, 3.4], porte_corps: [3.6, 1.4, 2.5], roue_de_pli: [1.5, .8, 1.5] }
// ces pièces vivent dans une autre : elles doivent y tenir au lieu de l'éviter
const LOGEES = { haie_membre: 'poste_de_la_haie', ernestine_la_goutte: 'loge_des_bras', bras_de_forge: 'loge_des_bras', cyprien_surcote: 'modelerie_premier_moule', plaque_sans_visage: 'modelerie_premier_moule', damase_contretemps: 'soufflerie_de_laitier', sceau_des_trente_et_un: 'maison_de_la_grille', caissiere_aux_tubes: 'halle_au_seau', etal_au_seau: 'halle_au_seau', etal_huile: 'halle_au_seau', etal_pieces: 'halle_au_seau', etal_double_fond: 'halle_au_seau', tableau_des_cours: 'halle_au_seau' }
// ces pièces se fixent sur une autre : elles la touchent exprès
const POSEES = new Set(['artere_600>collier_a_vis', 'artere_600>scolopendre_de_conduite', 'artere_600>moule_nid', 'loge_des_bras>pince_ouverte', 'lierre_courant>mousse_de_condensation', 'lierre_montant>mousse_de_condensation', 'agence_matricules>guichetier_a_tiroirs', 'tour_tiede>tablier_manometre', 'artere_600>col_de_recharge', 'mousse_de_condensation>phalene_a_chaleur', 'lierre_courant>phalene_a_chaleur', 'lierre_courant>nichoir_de_laiton'])
const LIBRES = /^(sol_|quai_mur|plancher|passerelle|linge|cables|lanterne|silhou|chemin|verriere|bouche|plaque_rue|oeil|peniche|belvedere|presses|gare|montee$)/
const formeDe = p => { if (FORMES[p]) return FORMES[p]; if (LIBRES.test(p)) return p === 'montee' ? B(24, 19.8, 25.2) : null; const g = connues.get(p); if (g?.genre === 'batiment' && g.dims) return B(g.dims[0] / 100, g.dims[1] / 100, g.dims[2] / 100); return undefined }

// ---------- placements : l'existant moins les remplacés, plus les domaines
const Q = lire(R + 'jeu/donnees/quartier.json'), vieux = Q.placements.map(o => ({ ...o, d: '' })), nouveaux = [], mobiles = [], partis = [], pris = new Map()
for (const d of DOMAINES) for (const o of lire(`${D}${d}/placements.json`)) {
  if (!neuves.has(o.p) && !connues.has(o.p)) dire(`placement d'une pièce inconnue : ${o.p}`)
  for (const k of ['x', 'y', 'z', 'l', 'e', 'raison']) if (o[k] === undefined) dire(`placement incomplet : ${o.p} (${k})`)
  if (o.remplace) { const c = o.remplace, i = vieux.findIndex(v => v.p === c.p && Math.hypot(v.x - c.x, v.z - c.z) < .3), cle = `${c.p} ${c.x} ${c.z}`; if (pris.has(cle)) dire(`remplacé deux fois : ${cle} (${pris.get(cle)}, ${o.p})`); else if (i < 0) dire(`rien à remplacer : ${cle}`); else partis.push(...vieux.splice(i, 1)); pris.set(cle, o.p) }
  ; (o.mobile ? mobiles : nouveaux).push({ ...o, d })
}
const ici = o => `${o.p} (${o.x} ; ${o.z})`
for (const p of neuves.values()) if (![...nouveaux, ...mobiles].some(o => o.p === p.nom) && p.nom !== 'insignes_de_corps') dire(`jamais posée : ${p.nom}`)

// ---------- géométrie : rectangles orientés, axes séparateurs
const boites = o => { const F = formeDe(o.p); if (F === undefined) { dire(`emprise inconnue : ${o.p}`); return [] } if (!F) return []; const a = o.l * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), e = o.e ?? 1; return F.map(([x0, x1, z0, z1, y0, y1]) => { const mx = (x0 + x1) / 2 * e, mz = (z0 + z1) / 2 * e; return { x: o.x + mx * c + mz * s, z: o.z - mx * s + mz * c, u: [c, -s], v: [s, c], a: (x1 - x0) / 2 * e, b: (z1 - z0) / 2 * e, y0: o.y + y0 * e, y1: o.y + y1 * e, o } }) }
const rect = (x0, x1, z0, z1, y0 = .15, y1 = 2, nom = '') => ({ x: (x0 + x1) / 2, z: (z0 + z1) / 2, u: [1, 0], v: [0, 1], a: (x1 - x0) / 2, b: (z1 - z0) / 2, y0, y1, nom })
/** profondeur de pénétration, 0 si disjoints */
const touche = (A, K) => { if (A.y1 <= K.y0 + .02 || K.y1 <= A.y0 + .02) return 0; let m = 1e9; for (const [x, z] of [A.u, A.v, K.u, K.v]) { const r = q => q.a * Math.abs(q.u[0] * x + q.u[1] * z) + q.b * Math.abs(q.v[0] * x + q.v[1] * z), k = r(A) + r(K) - Math.abs((A.x - K.x) * x + (A.z - K.z) * z); if (k <= 0) return 0; m = Math.min(m, k) } return m }
const TOL = .03, V = vieux.flatMap(boites), N = nouveaux.flatMap(boites), PARTIS = partis.flatMap(boites), herites = []
// un objet déjà pris dans l'immeuble qui s'en va n'est pas un conflit neuf
const dejaPris = v => /caisse|fut|seau/.test(v.o.p) && PARTIS.some(q => touche(q, v) > .1)
const contient = (g, k) => { for (const i of [-1, 1]) for (const j of [-1, 1]) { const x = k.x + i * k.a * k.u[0] + j * k.b * k.v[0] - g.x, z = k.z + i * k.a * k.u[1] + j * k.b * k.v[1] - g.z; if (Math.abs(x * g.u[0] + z * g.u[1]) > g.a + .03 || Math.abs(x * g.v[0] + z * g.v[1]) > g.b + .03) return false } return true }
const loge = b => b.o.d ? LOGEES[b.o.p] : undefined, enceinte = o => boites({ ...o, p: o.p }).length > 1 && o.p === 'halle_au_seau' ? boxe(o) : boites(o)[0]
/** la halle a des bas-côtés en retrait : on y range les étals dans son emprise entière */
function boxe(o) { return { x: o.x, z: o.z - 8.7, u: [1, 0], v: [0, 1], a: 14.4, b: 8.7, y0: 0, y1: 21, o } }
for (const b of N) if (loge(b) && !nouveaux.some(g => g.p === LOGEES[b.o.p] && contient(enceinte(g), b))) dire(`déborde de ${LOGEES[b.o.p]} : ${ici(b.o)}`)
const paire = (A, K) => {
  if (A.o === K.o || POSEES.has(`${K.o.p}>${A.o.p}`) || POSEES.has(`${A.o.p}>${K.o.p}`)) return 0
  if ((loge(A) === K.o.p) || (loge(K) === A.o.p)) return 0
  if ([A, K].some(b => b.o.p === 'nef_coque') && [A, K].some(b => /chaudiere|champignons/.test(b.o.p))) return 0
  return touche(A, K)
}
for (let i = 0; i < N.length; i++) { for (let j = i + 1; j < N.length; j++) { const k = paire(N[i], N[j]); if (k > TOL) dire(`${ici(N[i].o)} et ${ici(N[j].o)} se chevauchent de ${k.toFixed(2)} m`) } for (const v of V) { const k = paire(N[i], v); if (k > TOL && dejaPris(v)) herites.push(`${ici(v.o)} dans ${ici(N[i].o)} : ${k.toFixed(2)} m`); else if (k > TOL) dire(`${ici(N[i].o)} chevauche l'existant ${ici(v.o)} de ${k.toFixed(2)} m`) } }
for (let i = 0; i < V.length; i++) for (let j = i + 1; j < V.length; j++) if (V[i].o.p !== 'caisse_fer' || V[j].o.p !== 'caisse_fer') { const k = paire(V[i], V[j]); if (k > .25 && !/cadre/.test(V[i].o.p + V[j].o.p) && !(/artere/.test(V[i].o.p) && /artere/.test(V[j].o.p))) herites.push(`${ici(V[i].o)} et ${ici(V[j].o)} : ${k.toFixed(2)} m`) }

// ---------- voies : axes retenus dans README.md (« Accord des voies »)
export const FILES = { interieure: [67.3, 27, .85], exterieure: [69.3, 28.7, .95] }
const cadre = (X, Z, d, nom) => [[-X - d, X + d, -Z - d, -Z + d], [-X - d, X + d, Z - d, Z + d], [-X - d, -X + d, -Z, Z], [X - d, X + d, -Z, Z]].map(r => rect(...r, .15, 3.4, nom))
const VOIES = [rect(-79, 79, -2.6, 2.6, .15, 4.5, 'voies de tramway'), rect(-1.45, 1.45, -52, 61, .15, 3.6, 'voie du convoi'), rect(-46, 46, 63.5, 68.5, -1.6, 6, 'chenal de la péniche'), ...cadre(...FILES.interieure, 'file intérieure'), ...cadre(...FILES.exterieure, 'file extérieure')]
for (const w of VOIES) { for (const b of N) { const k = touche(b, w); if (k > .01) dire(`${ici(b.o)} gêne : ${w.nom} (${k.toFixed(2)} m)`) } for (const b of V) { const k = touche(b, w); if (k > .01 && !/pont_canal|sol/.test(b.o.p)) herites.push(`${ici(b.o)} gêne : ${w.nom} (${k.toFixed(2)} m)`) } }
for (const m of mobiles) {
  const g = ROULEURS[m.p]; if (!g) { dire(`gabarit de rouleur absent : ${m.p}`); continue }
  const lim = /int/.test(m.trajet.voie) ? FILES.interieure : /ext/.test(m.trajet.voie) ? FILES.exterieure : null
  if (lim) { if (g[1] / 2 > lim[2] + 1e-6) dire(`${m.p} plus large que sa file`); const surX = Math.abs(Math.abs(m.x) - lim[0]) < .02 && Math.abs(m.z) <= lim[1] + .02, surZ = Math.abs(Math.abs(m.z) - lim[1]) < .02 && Math.abs(m.x) <= lim[0] + .02; if (!surX && !surZ) dire(`${m.p} ne part pas sur l'axe de sa file`) } else if (Math.abs(Math.abs(m.z) - 1.3) > .02) dire(`${m.p} ne part pas sur une voie de tramway`)
}

// ---------- passages : 1,2 m libres le long de chaque arête du graphe, devant chaque poste, devant chaque porte connue
const nd = Q.vie.noeuds
for (const a of Q.vie.aretes) { const p = nd[a.de], q = nd[a.a]; if (Math.abs(p.y - q.y) > .3) continue; const L = Math.hypot(q.x - p.x, q.z - p.z) || 1, u = [(q.x - p.x) / L, (q.z - p.z) / L], w = { x: (p.x + q.x) / 2, z: (p.z + q.z) / 2, u, v: [-u[1], u[0]], a: L / 2, b: .6, y0: p.y + .15, y1: p.y + 1.9 }; for (const b of N) if (touche(b, w) > .02 && b.o.p !== 'bascule_publique') dire(`${ici(b.o)} ferme un passage près de (${w.x.toFixed(1)} ; ${w.z.toFixed(1)})`); for (const b of V) if (touche(b, w) > .02) herites.push(`${ici(b.o)} ferme un passage près de (${w.x.toFixed(1)} ; ${w.z.toFixed(1)})`) }
const devant = (o, x0, x1, p, nom) => { const a = o.l * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), mx = (x0 + x1) / 2, mz = p / 2; return { x: o.x + mx * c + mz * s, z: o.z - mx * s + mz * c, u: [c, -s], v: [s, c], a: (x1 - x0) / 2, b: p / 2, y0: o.y + .15, y1: o.y + 1.9, o, nom } }
for (const o of vieux.filter(o => /^poste_(commun|mathurine)$/.test(o.p))) for (const b of N) if (touche(b, devant(o, -.6, .6, 2, '')) > .02) dire(`${ici(b.o)} ferme l'accès au poste ${ici(o)}`)
const PORTES = { loge_des_bras: [-4.5, 4.5], modelerie_premier_moule: [-.8, .8], agence_matricules: [-3, 0], fosse_aux_numeros: [-1, 12.8], soufflerie_de_laitier: [-3, 3], maison_de_la_grille: [-1.5, 1.5], halle_au_seau: [-2.4, 2.4], comptoir_des_gages: [-8, -1.5], remise_rouleurs: [-3.5, 3.5], tableau_des_cours: [-3.6, 3.6] }
for (const o of nouveaux) if (PORTES[o.p]) { const w = devant(o, ...PORTES[o.p], 1.2); for (const b of [...N, ...V]) if (b.o !== o && !loge(b) && b.o.p !== LOGEES[o.p] && touche(b, w) > .02) dire(`${ici(b.o)} ferme la façade de ${o.p}`) }
// la Haie sort de ses stalles, le porte-corps et la remise de leur porte : devant eux, rien
for (const o of nouveaux.filter(o => o.p === 'poste_de_la_haie')) for (const b of [...N, ...V]) if (b.o !== o && touche(b, devant(o, -1.8, 3.5, 2.4)) > .02 && b.o.p !== 'haie_membre') dire(`${ici(b.o)} gêne la sortie de la Haie`)

console.log(`${neuves.size} pièces, ${nouveaux.length} placements fixes, ${mobiles.length} départs mobiles, ${pris.size} remplacements`)
if (TOUT) { console.log(`\nConflits déjà présents dans quartier.json (${new Set(herites).size}) :`); for (const h of new Set(herites)) console.log('   ' + h) } else console.log(`${new Set(herites).size} conflits hérités de quartier.json (--tout pour la liste)`)
console.log(mal.length ? `\n${mal.length} à corriger :` : '\naucun conflit entre domaines'); for (const m of mal) console.log('   ' + m)
process.exit(mal.length ? 1 : 0)
