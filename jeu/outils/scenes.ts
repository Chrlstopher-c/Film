// Les scènes du quartier : chaque groupe d'objets dit un usage (qui, pourquoi, qui y perd). Appelé par plan.ts.
// Objets : posés pour toutes les qualités. Corps (« figurants ») : moyenne et haute seulement, joués par monde/scenes.module.ts ;
// la qualité légère ne change pas de charge. q : 1 moyenne et haute, 2 haute seulement. h : heures de présence [de, à].
export interface Figurant { p: string; x: number; y: number; z: number; cap: number; c: string; q: 1 | 2; h?: [number, number]; va?: [number, number] }
type Met = (p: string, x: number, y: number, z: number, l?: number, o?: { e?: number }) => void
type Objet = [p: string, dx: number, dz: number, lacet?: number, e?: number, dy?: number]
type Corps = [p: string, dx: number, dz: number, cap: number, cycle: string, q?: 1 | 2, h?: [number, number] | null, va?: [number, number]]
interface Scene { objets: Objet[]; corps: Corps[] }

const JOUR: [number, number] = [6, 20], NUIT: [number, number] = [20, 6]
const S: Record<string, Scene> = {
  // Des sans-poinçon sans alcôve : le seau de braise coûte 1,5 th (K-A09), ils le partagent. Perdant : celui du bord.
  campement: {
    objets: [['brasero', 0, 0], ['seau_charbon', .62, -.3, 20], ['caisse_fer', -2, -1.3, 14], ['caisse_fer', -2.02, -1.3, -9, .9, .56], ['chariot', 2.4, -1.2, 70], ['fut_huile', -2.1, 1.2]],
    corps: [['chimere', -1.15, -.1, 90, 'froid', 1], ['demi_corps', .1, 1.15, 180, 'froid', 1], ['ouvre_serie_iii', 1.1, .45, -112, 'parle', 1], ['ouvre_serie_iii', -.25, -1.2, 12, 'repos', 2], ['ouvre_serie_v', -1, .95, 133, 'froid', 2, NUIT], ['chimere', 1.2, -.9, -53, 'froid', 2, NUIT]],
  },
  // Membres repris aux refondus, revendus sans tampon sous le manteau. Perdant : le greffeur tamponné.
  brocante: {
    objets: [['etal_pieces', 0, 0], ['etal_double_fond', 2.25, 0], ['tas_membres', -2.45, -.1], ['caisse_fer', -1.4, -1.5, 30], ['fut_huile', 3.4, -.9]],
    corps: [['ouvre_serie_v', 0, -1.25, 0, 'travail', 1, JOUR], ['ouvre_serie_iii', -.35, 1.45, 172, 'parle', 1, JOUR], ['demi_corps', .9, 1.55, 205, 'repos', 1, JOUR], ['ajusteur', -2.5, 1.2, 180, 'travail', 2, JOUR], ['ouvre_serie_vii', 2.3, 1.4, 180, 'parle', 2, JOUR], ['veilleur', 4.6, 1.8, -90, 'repos', 2, NUIT], ['chimere', 2.2, 1.3, 195, 'repos', 2, [17, 23]]],
  },
  // Joint qui perle sur une Veine : on remplace le tronçon de nuit comme de jour. Perdant : la rue, sans chaleur jusqu'à la fin.
  chantier: {
    objets: [['tuyaux_empiles', 0, -1.7, 0], ['etabli', -3.1, .4, 90], ['wagonnet', 3.35, -.5, 12], ['coffre_cendre', 3.7, 1.35, -20], ['borne_garde', -3.2, 2.2], ['borne_garde', 3.6, 2.3], ['caisse_fer', 2.6, -1.7, 8]],
    corps: [['ajusteur', -2.3, .4, -90, 'travail', 1], ['reparateur', -.4, -.6, 180, 'travail', 1], ['ajusteur', 1.2, -.55, 180, 'travail', 2], ['soutier', 2.1, .75, 75, 'travail', 2], ['ouvre_serie_vii', 0, 1.6, 180, 'parle', 2, JOUR], ['porteur', -1.8, 2.1, 90, 'repos', 1, null, [2.2, 2.1]]],
  },
  // Un rouleur versé sur place : on le démonte là où il est tombé, les pièces se paient au poids. Perdant : son porteur, débiteur de l'épave.
  casse: {
    objets: [['carcasse_rouleur', 0, 0, 8], ['tas_charbon', 3.2, -.4, 190], ['fut_huile', -2.2, -.7], ['fut_huile', -2.85, -.55, 60], ['caisse_fer', -2.3, 1, 40], ['tas_membres', .3, -2.3, 30]],
    corps: [['ajusteur', -1, 1.45, 165, 'travail', 1], ['soutier', 3.3, 1.6, 185, 'travail', 1, JOUR], ['porteur', 1.2, 1.6, 180, 'travail', 2], ['chauffeur', -3.3, .6, 100, 'repos', 2], ['chimere', 2.4, -2.4, -30, 'travail', 2, NUIT]],
  },
  // Un établi poussé dehors : la forge paie le loyer au mètre de sol couvert, pas au pavé. Perdant : le passant.
  atelier: {
    objets: [['etabli', 0, 0, 0], ['enclume', 1.45, .25, 35], ['fut_huile', -1.32, -.2], ['caisse_fer', -1.42, -.95, 12], ['seau_charbon', 2.5, -.3, 10]],
    corps: [['ajusteur', 0, 1, 180, 'travail', 1], ['chauffeur', 2.3, 1.05, 228, 'travail', 1, JOUR], ['ouvre_serie_vii', -1.6, 1.25, 110, 'parle', 2, JOUR], ['ouvre_serie_iii', -.8, -1.1, 30, 'travail', 2, NUIT]],
  },
  // Déchargement : la caisse payée à la pièce, le porteur court. Perdant : celui qui arrive après le compte.
  dechargement: {
    objets: [['caisse_fer', 0, 0, 5], ['caisse_fer', .98, .03, -6], ['caisse_fer', .48, .02, 4, .94, .56], ['caisse_fer', .45, -.72, 12], ['fut_huile', 2.05, -.1], ['fut_huile', 2.72, -.05, 50], ['chariot', -1.3, -.1, 4]],
    corps: [['porteur', .5, 1.2, 180, 'travail', 1], ['ouvre_serie_v', 2.4, 1.15, 200, 'parle', 1, JOUR], ['porteur', -1.6, 2, 90, 'repos', 1, JOUR, [4.4, 2]], ['porteur', 4.2, 3, 270, 'repos', 2, null, [-2.4, 3]], ['coursier', -3.2, 1, 110, 'repos', 2], ['veilleur', 3.9, .7, -70, 'repos', 2, NUIT]],
  },
  // Toit technique : la citerne garde l'eau de tête du palier, le guetteur compte qui en tire sans payer.
  toit: {
    objets: [['citerne_toit', 0, 0], ['arbre_a_soupapes', 3.15, -.4], ['fut_huile', -2.9, -.5], ['seau_charbon', -2.6, 1.6]],
    corps: [['veilleur', 1.4, 2.8, 0, 'repos', 2], ['reparateur', 3.3, .8, 180, 'travail', 1]],
  },
  // Ceux qui attendent une embauche : debout, le livret prêt, depuis le premier coup de sifflet.
  attente: {
    objets: [['borne_garde', -2.3, 0], ['borne_garde', 2.3, 0]],
    corps: [['ouvre_serie_vii', -1.5, 0, 90, 'repos', 1, [5, 9]], ['ouvre_serie_v', -.7, .05, 90, 'parle', 1, [5, 9]], ['chimere', .1, -.05, 90, 'repos', 1, [5, 9]], ['ouvre_serie_iii', .9, 0, 90, 'froid', 2, [5, 9]], ['grosse_tete', 1.7, .05, 90, 'repos', 2, [5, 9]]],
  },
  // Deux Ouvrés qui règlent un compte, un troisième qui écoute. Aucun objet : ça tient sur un trottoir.
  causette: {
    objets: [],
    corps: [['ouvre_serie_iii', -.55, 0, 90, 'parle', 1], ['ouvre_serie_v', .55, 0, -90, 'repos', 1], ['coursier', .1, .75, 180, 'repos', 2, JOUR]],
  },
  // Réserve : ce que la Fonderie a saisi et n'a pas encore pesé. Perdant : l'ancien propriétaire.
  reserve: {
    objets: [['caisse_fer', 0, 0], ['caisse_fer', .97, 0, 7], ['caisse_fer', 1.94, .02, -5], ['caisse_fer', .5, 0, 3, .94, .56], ['caisse_fer', 1.45, .02, -8, .9, .56], ['fut_huile', 2.9, 0], ['fut_huile', -.85, 0, 90], ['seau_charbon', 3.55, .1]],
    corps: [['veilleur', 1, 1.6, 0, 'repos', 2, NUIT], ['ouvre_serie_vii', 2.8, 1.1, 190, 'travail', 1, JOUR]],
  },
  // Petit coin contre un mur : braise et deux silhouettes qui ne prennent pas un mètre de la voie des rouleurs.
  recoin: {
    objets: [['brasero', 0, 0], ['caisse_fer', .75, .05, 12], ['fut_huile', -.64, .05]],
    corps: [['chimere', .55, -.55, -45, 'froid', 1], ['ouvre_serie_iii', -.55, -.55, 45, 'parle', 2]],
  },
  depot: {
    objets: [['caisse_fer', 0, 0, 5], ['fut_huile', .92, 0], ['seau_charbon', -.7, 0, 30]],
    corps: [],
  },
}

/** [scène, x, y, z, lacet] : le lacet tourne la scène entière ; 0 = les clients au sud */
const H = 25.2
const PLACES: [string, number, number, number, number][] = [
  // --- arrière-cours au nord : entre le dos des îlots (z = -50) et les façades de fond (z = -68)
  ['casse', -27, 0, -58, 0], ['campement', -40, 0, -62, 30], ['chantier', -50, 0, -56.5, 0], ['campement', -59, 0, -63, -40], ['dechargement', -59, 0, -57, 0], ['brocante', -34, 0, -55, 0], ['reserve', -56, 0, -52.6, 0], ['atelier', -21.5, 0, -64, 0], ['depot', -19.5, 0, -53, 90], ['causette', -45, 0, -52.8, 0],
  ['chantier', 28, 0, -56, 0], ['casse', 42, 0, -61, 160], ['campement', 52, 0, -55, 0], ['brocante', 60, 0, -63, 0], ['dechargement', 33, 0, -63.5, 0], ['atelier', 56, 0, -61, 0], ['reserve', 20, 0, -64, 0], ['depot', 19.5, 0, -53, 0], ['causette', 47, 0, -52.8, 0],
  // --- Presses, sud-ouest
  ['brocante', -52, H, 13.5, 0], ['campement', -23, H, 13, 0], ['chantier', -46, H, 20.5, 0], ['atelier', -20, H, 22, 180], ['toit', -59, H, 18, 0], ['reserve', -31, H, 9.6, 0], ['attente', -20, H, 9.4, 0],
  // --- Presses, sud-est
  ['brocante', 46, H, 12, 0], ['casse', 56, H, 21, 0], ['atelier', 40.5, H, 22.5, 0], ['dechargement', 50.5, H, 24, 180], ['campement', 62.5, H, 11.5, 90], ['causette', 40, H, 10, 0],
  // --- Presses, bande sud
  ['chantier', 16, H, 36, 0], ['campement', 27, H, 44, 0], ['toit', 13, H, 46, 0], ['casse', 25, H, 34.5, 180], ['dechargement', 30, H, 39, 90], ['toit', -38, H, 37, 90], ['campement', -37, H, 46, 0], ['depot', -10.8, H, 34, 90], ['reserve', 10, H, 30.6, 0], ['toit', 65, H, 39, 90], ['campement', -63, H, 47, 0], ['casse', -18, H, 48.2, 0],
  // --- Presses, nord-ouest et fentes entre les logis
  ['campement', -57, H, -13, 0], ['chantier', -53, H, -21.5, 0], ['reserve', -61, H, -9.3, 0], ['toit', -38.5, H, -40, 0], ['atelier', -38, H, -30.5, 0], ['campement', -12, H, -34, 90], ['reserve', 9.6, H, -40, 90], ['toit', 12, H, -45, 0], ['causette', -28, H, -5.8, 0],
  // --- quai de la Grise
  ['dechargement', -38, 0, 52.6, 0], ['dechargement', -18, 0, 55, 180], ['campement', -67.5, 0, 55, 0], ['casse', -53, 0, 54.8, 0], ['attente', 17, 0, 51.5, 0], ['campement', 63.2, 0, 54.2, 0], ['causette', -25, 0, 50, 0],
  // --- rues de service : contre les murs aveugles, hors des files des rouleurs
  ['recoin', -52, 0, -25.45, 0], ['depot', -44, 0, -25.45, 0], ['recoin', 19, 0, -25.45, 0], ['depot', 27, 0, -25.45, 0], ['recoin', 57, 0, -25.45, 0], ['depot', -60, 0, -25.45, 0], ['depot', 42, 0, -25.45, 0], ['recoin', -48, 0, 25.15, 180], ['depot', -35.3, 0, 25.05, 180], ['recoin', 16, 0, 25.15, 180], ['depot', 37.5, 0, 25.05, 0], ['recoin', 60, 0, 25.15, 180], ['depot', 55, 0, 25.05, 0],
  // --- rives des Presses et angles restés nus
  ['reserve', -58, H, -48.5, 0], ['toit', -39, H, -48, 90], ['depot', 35, H, -48.5, 0], ['toit', 62, H, -48, 0], ['atelier', 36, H, 48, 180], ['campement', -32.4, H, 21.5, 0], ['reserve', -66.5, H, -21, 90], ['campement', 63, H, 49, 0],
  // --- rues de bout et trottoirs : des corps seulement, rien qui barre
  ['causette', -71, 0, -20, 90], ['causette', -71, 0, 21, 90], ['causette', -70.8, 0, 46, 90], ['causette', 71, 0, -36, 270], ['causette', 71, 0, 12, 270], ['causette', 70.8, 0, 40, 270],
  ['causette', -54, 0, -4.1, 0], ['causette', -16, 0, 4.2, 180], ['causette', 33, 0, -4.4, 0], ['causette', 52, 0, 4.4, 180], ['causette', -42, 0, -30, 0], ['causette', 34, 0, -30, 0], ['causette', -56, 0, 30, 180], ['causette', 9.5, 0, 30, 180],
]

/** façades de fond des arrière-cours : derrière elles, plus rien à voir. Leurs lampes attendent une cuisson. */
const FOND: [string, number, number, number?][] = [['immeuble_c', -27.1, 1], ['immeuble_c', -45.9, .94], ['immeuble_c', -64.6, 1.05], ['immeuble_c', -81, .96, -71], ['immeuble_c', 26.9, .96], ['immeuble_c', 46, 1.05], ['immeuble_c', 64.8, .94], ['immeuble_c', 81.5, 1, -71]]

export function dresser(met: Met): Figurant[] {
  const F: Figurant[] = []
  for (const [p, x, e, z = -68.5] of FOND) met(p, x, 0, z, 0, { e })
  for (const [n, x, y, z, l] of PLACES) {
    const a = l * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), P = (dx: number, dz: number): [number, number] => [+(x + c * dx + s * dz).toFixed(2), +(z - s * dx + c * dz).toFixed(2)]
    for (const [p, dx, dz, lacet = 0, e = 1, dy = 0] of S[n].objets) { const [u, v] = P(dx, dz); met(p, u, y + dy, v, (lacet + l) % 360, e === 1 ? {} : { e }) }
    for (const [p, dx, dz, cap, cy, q = 1, h, va] of S[n].corps) { const [u, v] = P(dx, dz); F.push({ p, x: u, y, z: v, cap: (cap + l) % 360, c: cy, q, ...(h ? { h } : {}), ...(va ? { va: P(va[0], va[1]) } : {}) }) }
  }
  // des portefaix qui traversent : le quai, les arrière-cours, les Presses. [x0, z0, x1, z1, y]
  // sur les lignes du graphe des passants, que l'essai tient praticables
  const ALLEES: [number, number, number, number, number][] = [[-62, 50, -28, 50, 0], [16, 50, 27, 50, 0], [-44, -51.1, -22, -51.1, 0], [22, -51.1, 46, -51.1, 0], [-62, 7.35, -43, 7.35, H], [-30, 26, -14, 26, H], [42, 7, 57, 7, H], [-46, -8, -46, -25, H], [12, 29.5, 33, 29.5, H], [-36, 9, -36, 25, H]]
  ALLEES.forEach(([x0, z0, x1, z1, y], i) => { for (let k = 0; k < 3; k++) { const t = .15 + .3 * k, d = (k - 1) * .5, u = x0 + (x1 - x0) * t, v = z0 + (z1 - z0) * t; F.push({ p: ['porteur', 'ouvre_serie_v', 'coursier', 'soutier', 'ouvre_serie_iii'][(i + k) % 5], x: +u.toFixed(2), y, z: +(v + (z0 === z1 ? d : 0)).toFixed(2), cap: 0, c: 'repos', q: k ? 2 : 1, va: k % 2 ? [x0, +(z0 + (z0 === z1 ? d : 0)).toFixed(2)] : [x1, +(z1 + (z0 === z1 ? d : 0)).toFixed(2)] }) } })
  return F
}
