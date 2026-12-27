// Circulation du quartier : logique pure (voies, freinage, files, timbre de carrefour, joueur), sans rendu, testable sous Node.
// Valeurs en metres et secondes, avec leur source :
//   tramway  4 m/s en palier, mise en vitesse 0,5 (bestiaire/rouleurs/tramways.md) ; frein 1,0 (rues-et-regles, table) ; freins de voie 2,5 (local)
//   convoi   1,2 m/s « au pas » (rues-et-regles : a l'Etage de Cendre) ; 0,4 (meme table) ; vidage 40 s (convoi-minier.md, MINE-04) ; 30 m de rame
//   dalle annonciatrice 40 m avant le carrefour, trois coups (VIL-TRANS-RUE-05)
//   fiacre   3 m/s, 1,0 (fiacres-a-ressort.md) ; frein 1,5 (rues) ; arrets tous les 190 m (« tous les 200 m »)
//   porteur  1,2 m/s, 1,5 (rues, gabarit marchant)
//   fourgon  1,5 m/s (fourgon-de-refonte.md) ; 0,4 et 0,8 (local, 12 t) ; arret 30 s (local)
//   rame     4,8 m/s, 0,23 au depart, 0,32 au frein, un depart toutes les 120 s (lignes-de-rail-aerien.md)
//   peniche  1,2 m/s, 0,05 (nageurs/peniche-vivante.md) ; marche dans les deux sens (barbotin reversible)
//   aerostat 5 m/s au travail (volants/aerostat-vivant.md)
//   joueur   tout mobile au sol s'arrete a 4 m et sonne : trois coups rapproches, puis un toutes les 6 s (local)
//   (local) durees d'arret : tramway 10 s, convoi 70 s a la Nef et 120 s au quai, fiacre 9 s, porteur 14 s, rame 20 s, peniche 90 s ; un tramway revient 25 s apres sa sortie
export interface P2 { x: number; z: number }
export interface Chemin { /** longueur d'un tour, 0 pour une voie ouverte */ tour: number; y: number; de: number; a: number; point(s: number, o: P2): P2 }
export const droite = (axe: 'x' | 'z', fixe: number, y = 0): Chemin => ({ tour: 0, y, de: -110, a: 110, point(s, o) { if (axe === 'x') { o.x = s; o.z = fixe } else { o.x = fixe; o.z = s } return o } })
/** rectangle autour du carrefour ; sens 1 : vers l'est par la rue du nord (s = 0 au coin nord-ouest), -1 : l'inverse */
export function circuit(X: number, Z: number, sens: 1 | -1, y = 0): Chemin {
  const L = 4 * (X + Z); return { tour: L, y, de: 0, a: L, point(s, o) { let t = ((sens * s) % L + L) % L; if (t < 2 * X) { o.x = t - X; o.z = -Z } else if ((t -= 2 * X) < 2 * Z) { o.x = X; o.z = t - Z } else if ((t -= 2 * Z) < 2 * X) { o.x = X - t; o.z = Z } else { o.x = -X; o.z = Z - (t - 2 * X) } return o } }
}
export const cercle = (x: number, z: number, r: number, y: number): Chemin => { const L = 2 * Math.PI * r; return { tour: L, y, de: 0, a: L, point(s, o) { o.x = x + r * Math.cos(s / r); o.z = z + r * Math.sin(s / r); return o } } }

export interface Zone { nom: string; x0: number; x1: number; z0: number; z1: number; tenants: Map<Mobile, 'x' | 'z'>; annonce: Mobile | null; avant: Mobile | null }
/** les croisements ou deux flux peuvent se toucher */
export const croisements = (): Zone[] => ([['carrefour', -2.2, 2.2, -2.7, 2.7], ['rivets', -1.8, 1.8, -29.7, -25.1], ['cornues', -1.8, 1.8, 25.1, 29.7], ['puisard', -70, -66, -2.7, 2.7], ['gel', 66, 70, -2.7, 2.7]] as const).map(([nom, x0, x1, z0, z1]) => ({ nom, x0, x1, z0, z1, tenants: new Map(), annonce: null, avant: null }))

export interface Arret { s: number; duree: number; dir?: 1 | -1; nom: string }
export interface Options {
  nom: string; ligne: string; chemin: Chemin; s: number; dir?: 1 | -1; vmax: number; acc: number; frein: number; urgence?: number
  /** encombrement depuis le centre vers les s croissants, vers les s decroissants, demi-largeur */ avant: number; arriere: number; demi: number
  arrets?: Arret[]; /** voie ouverte : entre et sort a cette distance de l'origine */ bord?: number; intervalle?: number; alterne?: boolean; navette?: boolean; priorite?: boolean; cable?: boolean; actif?: boolean; delai?: number; jeu?: number
}
interface Passage { z: Zone; a: number; b: number; axe: 'x' | 'z' }
export type Cause = '' | 'arret' | 'file' | 'timbre' | 'joueur' | 'coupure'
export type Evenement = 'entree' | 'sortie' | 'arret' | 'depart' | 'sonne' | 'cloche' | 'gong'
export class Mobile {
  nom: string; ligne: string; chemin: Chemin; s: number; dir: 1 | -1; vmax: number; acc: number; frein: number; urgence: number; avant: number; arriere: number; demi: number; arrets: Arret[]; bord: number; intervalle: number; alterne: boolean; navette: boolean; priorite: boolean; cable: boolean; actif: boolean; delai: number; jeu: number
  v = 0; a = 0; attente = 0; servi: Arret | null = null; ici: Arret | null = null; cause: Cause = ''; passages: Passage[] = []; tenues = new Set<Passage>(); sonnerie = 0; coups = 0; cloche = 0; donnee: any = null
  constructor(o: Options) {
    this.nom = o.nom; this.ligne = o.ligne; this.chemin = o.chemin; this.s = o.s; this.dir = o.dir ?? 1; this.vmax = o.vmax; this.acc = o.acc; this.frein = o.frein; this.urgence = o.urgence ?? Math.max(o.frein, 2.5); this.avant = o.avant; this.arriere = o.arriere; this.demi = o.demi
    this.arrets = o.arrets ?? []; this.bord = o.bord ?? 0; this.intervalle = o.intervalle ?? 60; this.alterne = !!o.alterne; this.navette = !!o.navette; this.priorite = !!o.priorite; this.cable = !!o.cable; this.actif = o.actif ?? true; this.delai = o.delai ?? 0; this.jeu = o.jeu ?? 1.2
  }
  /** encombrement vers l'avant et vers l'arriere, dans le sens de marche */
  get av() { return this.dir > 0 ? this.avant : this.arriere }
  get ar() { return this.dir > 0 ? this.arriere : this.avant }
}
const mod = (x: number, L: number) => ((x % L) + L) % L
const GARDE_JOUEUR = 4, DALLE = 40

export class Reseau {
  mobiles: Mobile[] = []; zones = croisements(); joueur = { x: 0, y: 0, z: 0, r: .35, la: false }; coupure = false; arretees = new Set<string>(); signal: (e: Evenement, m: Mobile, z?: Zone) => void = () => { }
  private q: P2 = { x: 0, z: 0 }; private r: P2 = { x: 0, z: 0 }; private ordre: Mobile[] = []
  ajouter(o: Options): Mobile {
    const m = new Mobile(o), C = m.chemin
    // intervalles de chaque croisement le long de la voie, mesures une fois
    if (C.y < 2) for (const z of this.zones) { let a: number | null = null, b = 0, ax = 0, az = 0; const clore = () => { if (a === null) return; const p = C.point(b, this.q); m.passages.push({ z, a, b, axe: Math.abs(p.x - ax) >= Math.abs(p.z - az) ? 'x' : 'z' }); a = null }; for (let i = 0, n = Math.round((C.a - C.de) / .1); i <= n; i++) { const s = C.de + i * .1, p = C.point(s, this.q); if (p.x >= z.x0 && p.x <= z.x1 && p.z >= z.z0 && p.z <= z.z1) { if (a === null) { a = s; ax = p.x; az = p.z } b = s } else clore() } clore() }
    this.mobiles.push(m); this.ordre = [...this.mobiles].sort((x, y) => +y.priorite - +x.priorite); return m
  }
  /** vrai si la ligne (ou son nom court : « tramway » pour les deux sens) est arretee */
  private fermee(m: Mobile) { return this.arretees.has(m.ligne) || this.arretees.has(m.nom) }
  private eteint(m: Mobile) { return this.fermee(m) || (m.cable && this.coupure) }
  /** distance le long de la voie, de l'avant du mobile au corps du joueur, ou -1 */
  distanceJoueur(m: Mobile, portee = 24): number {
    const J = this.joueur, C = m.chemin; if (!J.la || C.y > 2 || J.y > 3 || J.y < -1) return -1
    C.point(m.s, this.q); if (Math.abs(this.q.x - J.x) + Math.abs(this.q.z - J.z) > portee + m.av + 8) return -1
    const l = m.demi + J.r + .15, s0 = m.s + m.dir * m.av
    for (let k = 0; k <= portee; k += .25) {
      const p = C.point(s0 + m.dir * k, this.q), x = J.x - p.x, z = J.z - p.z; if (x * x + z * z >= l * l) continue
      // le joueur a hauteur de flanc, derriere le nez, n'est pas devant : la tole seule le repousse
      const t = C.point(s0 + m.dir * (k + .2), this.r), ecart = k + ((t.x - p.x) * x + (t.z - p.z) * z) / (Math.hypot(t.x - p.x, t.z - p.z) || 1); if (ecart < -.3) continue; return Math.max(0, ecart - J.r)
    }
    return -1
  }
  /** ecart signe jusqu'a une abscisse, dans le sens de marche */
  private ecart(m: Mobile, s: number) { const d = m.dir * (s - m.s), L = m.chemin.tour; if (!L) return d; const k = mod(d, L); return k > L - 1 ? k - L : k }
  /** place libre derriere le mobile de tete sur la meme voie */
  private file(m: Mobile): number {
    let d = 1e9; for (const o of this.mobiles) { if (o === m || !o.actif || o.chemin !== m.chemin) continue; let c = m.dir * (o.s - m.s); if (m.chemin.tour) c = mod(c, m.chemin.tour); else if (c <= 0) continue; const k = c - m.av - (m.dir > 0 ? o.arriere : o.avant) - m.jeu; if (k < d) d = k } return d
  }
  /** position d'un passage : de l'avant a son entree (negatif : deja dedans) ; null : depasse */
  private rel(m: Mobile, p: Passage): number | null {
    const L = m.chemin.tour, len = p.b - p.a, front = m.dir * m.s + m.av, za = m.dir > 0 ? p.a : -p.b
    if (!L) { const d = za - front; return d + len + m.av + m.ar <= 0 ? null : d }
    let d = mod(za - front, L); if (d > L - len - m.av - m.ar) d -= L; return d
  }
  private demander(m: Mobile, p: Passage, d: number, joueur: number): boolean {
    const z = p.z; if (z.annonce && z.annonce !== m && !m.priorite) return false
    for (const [t, axe] of z.tenants) if (t !== m && axe !== p.axe) return false
    if (!m.priorite) { // on ne s'engage que si l'on peut ressortir
      const sortie = d + (p.b - p.a) + m.av + m.ar; if (this.file(m) < sortie + .3) return false; if (joueur >= 0 && joueur - GARDE_JOUEUR < sortie) return false
    }
    z.tenants.set(m, p.axe); m.tenues.add(p); return true
  }
  private lacher(m: Mobile, p: Passage) { m.tenues.delete(p); if (![...m.tenues].some(q => q.z === p.z)) p.z.tenants.delete(m) }
  private annoncer() {
    for (const z of this.zones) { z.avant = z.annonce; z.annonce = null }
    for (const m of this.mobiles) {
      if (!m.priorite || !m.actif || this.eteint(m)) continue
      // a l'arret, le convoi sonne huit secondes avant de repartir dans l'autre sens
      let dir = m.dir; if (m.attente > 0) { if (m.attente > 8) continue; if (m.navette) dir = -m.dir as 1 | -1 }
      const garde = m.dir; m.dir = dir; for (const p of m.passages) { const d = this.rel(m, p); if (d !== null && d <= DALLE) p.z.annonce = m } m.dir = garde
    }
    for (const z of this.zones) if (z.annonce && z.annonce !== z.avant) this.signal('gong', z.annonce, z)
  }
  private entrer(m: Mobile) {
    const dir = (m.alterne ? -m.dir : m.dir) as 1 | -1, s = -dir * m.bord
    for (const o of this.mobiles) if (o !== m && o.actif && o.chemin === m.chemin && Math.abs(o.s - s) < o.avant + o.arriere + m.avant + m.arriere + m.vmax * m.vmax / (2 * m.frein) + 4) return
    m.dir = dir; m.s = s; m.v = m.vmax; m.a = 0; m.attente = 0; m.servi = null; m.actif = true; this.signal('entree', m)
  }
  private conduire(m: Mobile, dt: number) {
    const C = m.chemin, v0 = m.v, eteint = this.eteint(m)
    if (m.attente > 0) { m.a = 0; m.v = 0; m.cause = 'arret'; if (!eteint) m.attente -= dt; if (m.attente <= 0) { m.attente = 0; if (m.navette) m.dir = -m.dir as 1 | -1; m.ici = null; this.signal('depart', m) } return }
    let libre = 1e9, dur = 1e9, cause: Cause = '', cible: Arret | null = null, reste = 0
    for (const a of m.arrets) { if (a === m.servi || (a.dir && a.dir !== m.dir)) continue; const d = this.ecart(m, a.s); if (d > -.3 && d < libre) { libre = Math.max(0, d); dur = Math.min(dur, libre + .02); cause = 'arret'; cible = a; reste = d } }
    const f = this.file(m); if (f < libre) { libre = Math.max(0, f); cause = 'file' } if (f < dur) dur = Math.max(0, f)
    const j = this.distanceJoueur(m)
    let dedans = false
    for (const p of m.passages) {
      const d = this.rel(m, p)
      if (d === null || (C.tour > 0 && m.tenues.has(p) && d > C.tour / 2)) { if (m.tenues.has(p)) this.lacher(m, p); continue }
      if (d < 0) { dedans = true; if (!m.tenues.has(p)) { p.z.tenants.set(m, p.axe); m.tenues.add(p) } continue }
      const peutStopper = d - .6 > m.v * m.v / (2 * m.frein) + .15
      // le timbre reprend le droit de passage tant que l'on peut encore s'arreter devant
      if (m.tenues.has(p)) { if (((p.z.annonce && p.z.annonce !== m && !m.priorite) || eteint) && peutStopper) this.lacher(m, p); else continue }
      if (d - .6 <= m.v * m.v / (2 * m.frein) + 3) { if (!eteint && this.demander(m, p, d, j)) continue; const k = Math.max(0, d - .6); if (k < libre) { libre = k; cause = 'timbre' } dur = Math.min(dur, Math.max(0, d - .25)) }
    }
    if (j >= 0) { const k = Math.max(0, j - GARDE_JOUEUR); if (k < libre) { libre = k; cause = 'joueur' } dur = Math.min(dur, Math.max(0, j - .9)); if (j < m.v * m.v / (2 * m.frein) + GARDE_JOUEUR + 4 && (m.sonnerie -= dt) <= 0) { m.sonnerie = ++m.coups < 3 ? 1.6 : 6; this.signal('sonne', m) } } else m.sonnerie = m.coups = 0
    let vt = Math.min(m.vmax, Math.sqrt(2 * m.frein * libre)); if (libre > .03 && vt < .15) vt = .15; else if (libre <= .03) vt = 0
    // coupure : arret sur place, sauf a finir un croisement sur son elan (« lache ici », VIL-TRANS-CABLE-06) ; ligne fermee : arret sur place
    if (this.fermee(m) || (eteint && !dedans)) { vt = 0; cause = 'coupure' }
    if (m.v > vt) { let b = m.frein; if (cause === 'joueur') b = Math.min(m.urgence, Math.max(b, m.v * m.v / (2 * Math.max(.2, libre + 2.5)))); m.v = Math.max(vt, m.v - b * dt) } else m.v = Math.min(vt, m.v + m.acc * dt)
    let ds = m.v * dt; if (ds > dur) { ds = dur; m.v = ds / dt }
    m.s += m.dir * ds; if (C.tour) m.s = mod(m.s, C.tour); m.a = (m.v - v0) / dt; m.cause = cause
    if (cible && reste - ds < .12 && m.v < .25 && !eteint) { m.v = 0; m.attente = cible.duree; m.servi = m.ici = cible; this.signal('arret', m) }
    if (m.priorite && m.v > .1 && (m.cloche -= dt) <= 0) { m.cloche = 1.5; this.signal('cloche', m) }
    if (m.bord && m.dir * m.s >= m.bord) { for (const p of [...m.tenues]) this.lacher(m, p); m.actif = false; m.v = 0; m.delai = m.intervalle; this.signal('sortie', m) }
  }
  avancer(dt: number) {
    if (dt <= 0) return
    const n = Math.ceil(dt / .05), h = dt / n
    for (let i = 0; i < n; i++) {
      for (const m of this.mobiles) if (!m.actif && m.bord && !this.eteint(m) && (m.delai -= h) <= 0) this.entrer(m)
      this.annoncer()
      for (const m of this.ordre) if (m.actif) this.conduire(m, h)
    }
  }
}

/** les longueurs viennent des pieces posees ; chaque entree : [vers l'avant, vers l'arriere, demi-largeur] */
export type Gabarits = Record<'tramway' | 'convoi' | 'fiacre' | 'porteur' | 'fourgon' | 'rame' | 'peniche' | 'aerostat', [number, number, number]>
export const GABARITS: Gabarits = { tramway: [7, 7, 1.11], convoi: [15, 15, 1.2], fiacre: [1.3, 1.3, .65], porteur: [.45, 1, .65], fourgon: [3.2, 3.2, 1.05], rame: [13, 13, 1.4], peniche: [16, 16, 2.5], aerostat: [30, 30, 7] }

/** le quartier : toutes les voies et tous les mobiles */
export function quartier(g: Gabarits = GABARITS): Reseau {
  const R = new Reseau(), G = (k: keyof Gabarits) => ({ avant: g[k][0], arriere: g[k][1], demi: g[k][2] })
  // tramways : on tient sa droite, arrets devant les abris apres le carrefour
  const ouest = droite('x', -1.3), est = droite('x', 1.3), tram = { ...G('tramway'), vmax: 4, acc: .5, frein: 1, cable: true, bord: 92, intervalle: 25, jeu: 3 }
  const aE: Arret[] = [{ s: 26, duree: 10, nom: 'abri est' }], aO: Arret[] = [{ s: -26, duree: 10, nom: 'abri ouest' }]
  R.ajouter({ ...tram, nom: 'tramway_est', ligne: 'tramway', chemin: est, dir: 1, s: -38, arrets: aE }); R.ajouter({ ...tram, nom: 'tramway_est', ligne: 'tramway', chemin: est, dir: 1, s: -92, arrets: aE, actif: false, delai: 30 })
  R.ajouter({ ...tram, nom: 'tramway_ouest', ligne: 'tramway', chemin: ouest, dir: -1, s: 48, arrets: aO }); R.ajouter({ ...tram, nom: 'tramway_ouest', ligne: 'tramway', chemin: ouest, dir: -1, s: 92, arrets: aO, actif: false, delai: 45 })
  // fourgon de refonte : sur la voie de l'ouest, a la tombee du jour seulement
  R.ajouter({ ...G('fourgon'), nom: 'fourgon', ligne: 'fourgon', chemin: ouest, dir: -1, s: 92, vmax: 1.5, acc: .4, frein: .8, bord: 92, intervalle: 1e9, actif: false, delai: 1e9, jeu: 2, arrets: [{ s: -44, duree: 30, nom: 'saisie' }] })
  // convoi : navette sur la chaussee, motrice au sud ; il pousse ses bennes dans la Nef, il les tire vers le quai
  const c = g.convoi, nord = -31.5 - c[0], sud = Math.max(58.3 - c[0], 30.6 + c[1]) // la queue ne reste jamais sur la rue des Cornues
  R.ajouter({ ...G('convoi'), nom: 'convoi', ligne: 'convoi', chemin: droite('z', 0), s: nord, dir: -1, vmax: 1.2, acc: .4, frein: .4, urgence: 1, navette: true, priorite: true, arrets: [{ s: nord, duree: 70, dir: -1, nom: 'nef' }, { s: sud, duree: 120, dir: 1, nom: 'quai' }] }).attente = 25
  R.mobiles[R.mobiles.length - 1].servi = R.mobiles[R.mobiles.length - 1].arrets[0]
  // fiacres sur les files interieures, porteurs sur les files exterieures : personne ne se croise de face
  // les files evitent les reverberes plantes dans les rues du Gel, du Puisard, des Rivets et des Cornues
  const ci = circuit(66.9, 25.9, 1), ce = circuit(68.9, 28.65, -1)
  const af: Arret[] = [{ s: 40, duree: 9, nom: 'porte des Rivets' }, { s: ci.tour / 2 + 40, duree: 9, nom: 'porte des Cornues' }]
  for (const s of [20, ci.tour / 2 + 10]) R.ajouter({ ...G('fiacre'), nom: 'fiacre', ligne: 'fiacre', chemin: ci, s, vmax: 3, acc: 1, frein: 1.5, arrets: af })
  const ap: Arret[] = [{ s: 90, duree: 14, nom: 'charge' }, { s: ce.tour / 2 + 90, duree: 14, nom: 'depose' }]
  for (const k of [.02, .35, .7]) R.ajouter({ ...G('porteur'), nom: 'porteur', ligne: 'porteur', chemin: ce, s: ce.tour * k, vmax: 1.2, acc: 1.5, frein: 1.5, arrets: ap })
  // rame aerienne : un passage d'un cote, le suivant de l'autre, arret sous la gare
  R.ajouter({ ...G('rame'), nom: 'rame', ligne: 'rame', chemin: droite('x', -17, 34.2), s: -75, dir: 1, vmax: 4.8, acc: .23, frein: .32, bord: 104, intervalle: 120, alterne: true, arrets: [{ s: -28, duree: 20, nom: 'gare' }] })
  R.ajouter({ ...G('peniche'), nom: 'peniche', ligne: 'peniche', chemin: droite('x', 66, -1.6), s: -30, dir: 1, vmax: 1.2, acc: .05, frein: .08, navette: true, arrets: [{ s: 30, duree: 90, dir: 1, nom: 'grue est' }, { s: -44, duree: 90, dir: -1, nom: 'grue ouest' }] })
  R.ajouter({ ...G('aerostat'), nom: 'aerostat', ligne: 'aerostat', chemin: cercle(8, -20, 62, 92), s: 120, vmax: 5, acc: .2, frein: .2 })
  for (const m of R.mobiles) if (m.actif && m.attente === 0) m.v = m.vmax * .6
  return R
}
