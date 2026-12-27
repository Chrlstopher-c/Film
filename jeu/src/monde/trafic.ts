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
//   joueur   tout mobile au sol s'arrete a 4 m et sonne : trois coups rapproches, puis un toutes les 6 s (local) ; la berline a 10 m, sans sonner
//   corps    un corps immobile ou la Haie ferment la file comme le joueur (production/domaines/vehicules/jeu.md, regle 1)
//   rouleurs vitesses, heures et files : production/domaines/vehicules/jeu.md et « mobiles » de donnees/quartier.json ; longueurs : bestiaire/rouleurs
//   (local) durees d'arret : tramway 10 s, convoi 70 s a la Nef et 120 s au quai, fiacre 9 s, porteur 14 s, rame 20 s, peniche 90 s ; un tramway revient 25 s apres sa sortie
export interface P2 { x: number; z: number }
export interface Chemin { /** longueur d'un tour, 0 pour une voie ouverte */ tour: number; y: number; de: number; a: number; point(s: number, o: P2): P2 }
export const droite = (axe: 'x' | 'z', fixe: number, y = 0): Chemin => ({ tour: 0, y, de: -110, a: 110, point(s, o) { if (axe === 'x') { o.x = s; o.z = fixe } else { o.x = fixe; o.z = s } return o } })
/** rectangle autour du carrefour ; sens 1 : vers l'est par la rue du nord (s = 0 au coin nord-ouest), -1 : l'inverse */
export function circuit(X: number, Z: number, sens: 1 | -1, y = 0): Chemin {
  const L = 4 * (X + Z); return { tour: L, y, de: 0, a: L, point(s, o) { let t = ((sens * s) % L + L) % L; if (t < 2 * X) { o.x = t - X; o.z = -Z } else if ((t -= 2 * X) < 2 * Z) { o.x = X; o.z = t - Z } else if ((t -= 2 * Z) < 2 * X) { o.x = X - t; o.z = Z } else { o.x = -X; o.z = Z - (t - 2 * X) } return o } }
}
export const cercle = (x: number, z: number, r: number, y: number): Chemin => { const L = 2 * Math.PI * r; return { tour: L, y, de: 0, a: L, point(s, o) { o.x = x + r * Math.cos(s / r); o.z = z + r * Math.sin(s / r); return o } } }

/** ligne brisee, arretee a ses bouts : le crochet qu'un rouleur fait hors de sa file */
export function polyligne(pts: P2[], y = 0): Chemin {
  const l = [0]; for (let i = 1; i < pts.length; i++) l.push(l[i - 1] + Math.hypot(pts[i].x - pts[i - 1].x, pts[i].z - pts[i - 1].z))
  const L = l[l.length - 1]; return { tour: 0, y, de: 0, a: L, point(s, o) { const t = s < 0 ? 0 : s > L ? L : s; let i = 1; while (i < pts.length - 1 && l[i] < t) i++; const a = pts[i - 1], b = pts[i], k = (t - l[i - 1]) / (l[i] - l[i - 1] || 1); o.x = a.x + (b.x - a.x) * k; o.z = a.z + (b.z - a.z) * k; return o } }
}
export interface Zone { nom: string; x0: number; x1: number; z0: number; z1: number; tenants: Map<Mobile, 'x' | 'z'>; annonce: Mobile | null; avant: Mobile | null }
/** les croisements ou deux flux peuvent se toucher */
export const croisements = (): Zone[] => ([['carrefour', -2.2, 2.2, -2.7, 2.7], ['rivets', -1.8, 1.8, -29.7, -25.1], ['cornues', -1.8, 1.8, 25.1, 29.7], ['gel', -70, -66, -2.7, 2.7], ['puisard', 66, 70, -2.7, 2.7]] as const).map(([nom, x0, x1, z0, z1]) => ({ nom, x0, x1, z0, z1, tenants: new Map(), annonce: null, avant: null }))

export interface Arret { s: number; duree: number; dir?: 1 | -1; nom: string; /** un seul passage (appel paye) */ unique?: boolean }
export interface Options {
  nom: string; ligne: string; chemin: Chemin; s: number; dir?: 1 | -1; vmax: number; acc: number; frein: number; urgence?: number
  /** encombrement depuis le centre vers les s croissants, vers les s decroissants, demi-largeur */ avant: number; arriere: number; demi: number
  arrets?: Arret[]; /** voie ouverte : entre et sort a cette distance de l'origine */ bord?: number; intervalle?: number; alterne?: boolean; navette?: boolean; priorite?: boolean; cable?: boolean; actif?: boolean; delai?: number; jeu?: number
  /** distance d'arret devant un corps */ garde?: number; muet?: boolean; sonnant?: boolean
  /** rouleur a horaire : heures de depart ; hors tournee il est range, hors de la file */ heures?: number[]; /** ne part pas sans courant */ aQuai?: boolean
}
interface Passage { z: Zone; a: number; b: number; axe: 'x' | 'z' }
export type Cause = '' | 'arret' | 'file' | 'timbre' | 'joueur' | 'corps' | 'coupure' | 'pont'
/** Pont levant de la Gueuse (VIL-TRANS-CANAL) : « nez » est la demi-largeur que la peniche ne franchit pas tablier baisse ; « seuil » la ligne
 *  des feux de route, au nord du tablier ; « levee » la duree du cycle « ouvre » ; « preavis » le timbre avant que le tablier bouge ;
 *  « annonce » la distance, et « avance » les secondes avant de quitter une grue, a partir desquelles le pont se manoeuvre */
export const PONT = { z: 66, nez: 8.5, demi: 8.1, seuil: 59.45, bout: 71, levee: 14, preavis: 4, annonce: 30, avance: 20 }
/** un corps au-dela du seuil est engage : sur le tablier, ou sur la pile du large d'ou l'on ne revient que par lui */
export const surTablier = (x: number, y: number, z: number) => Math.abs(x) < PONT.demi && z > PONT.seuil + .05 && z < PONT.bout && y > -1.2 && y < 4
export type EtatPont = 'bas' | 'annonce' | 'monte' | 'haut' | 'descend'
export class Pont {
  etat: EtatPont = 'bas'; /** secondes de cycle jouees : 0 baisse, PONT.levee leve */ h = 0; preavis = 0; /** un corps que le reseau ne connait pas est engage */ autre = false
  signal: (e: EtatPont) => void = () => { }
  /** les feux sont rouges : personne ne s'engage */ get ferme() { return this.etat !== 'bas' }
  passer(e: EtatPont) { this.etat = e; if (e === 'annonce') this.preavis = PONT.preavis; this.signal(e) }
  /** veut : la peniche demande le passage ; occupe : un corps est engage */
  avancer(dt: number, veut: boolean, occupe: boolean) {
    if (this.etat === 'bas') { if (veut) this.passer('annonce') }
    else if (this.etat === 'annonce') { if (!veut) this.passer('bas'); else if ((this.preavis -= dt) <= 0 && !occupe) this.passer('monte') }
    else if (this.etat === 'monte') { if (occupe) this.passer('descend'); else if ((this.h = Math.min(PONT.levee, this.h + dt)) >= PONT.levee) this.passer('haut') }
    else if (this.etat === 'haut') { if (!veut) this.passer('descend') }
    else if (veut && !occupe) this.passer('monte')
    else if ((this.h = Math.max(0, this.h - dt)) <= 0) this.passer('bas')
  }
}
export type Evenement = 'entree' | 'sortie' | 'arret' | 'depart' | 'sonne' | 'cloche' | 'gong'
export class Mobile {
  nom: string; ligne: string; chemin: Chemin; s: number; dir: 1 | -1; vmax: number; acc: number; frein: number; urgence: number; avant: number; arriere: number; demi: number; arrets: Arret[]; bord: number; intervalle: number; alterne: boolean; navette: boolean; priorite: boolean; cable: boolean; actif: boolean; delai: number; jeu: number
  v = 0; a = 0; attente = 0; servi: Arret | null = null; ici: Arret | null = null; cause: Cause = ''; passages: Passage[] = []; tenues = new Set<Passage>(); sonnerie = 0; coups = 0; cloche = 0; donnee: any = null
  constructor(o: Options) {
    this.nom = o.nom; this.ligne = o.ligne; this.chemin = o.chemin; this.s = o.s; this.dir = o.dir ?? 1; this.vmax = o.vmax; this.acc = o.acc; this.frein = o.frein; this.urgence = o.urgence ?? Math.max(o.frein, 2.5); this.avant = o.avant; this.arriere = o.arriere; this.demi = o.demi
    this.arrets = o.arrets ?? []; this.bord = o.bord ?? 0; this.intervalle = o.intervalle ?? 60; this.alterne = !!o.alterne; this.navette = !!o.navette; this.priorite = !!o.priorite; this.cable = !!o.cable; this.actif = o.actif ?? true; this.delai = o.delai ?? 0; this.jeu = o.jeu ?? 1.2
    this.garde = o.garde ?? GARDE_JOUEUR; this.muet = !!o.muet; this.sonnant = !!o.sonnant; this.heures = o.heures ?? null; this.aQuai = !!o.aQuai; this.depart = o.s
  }
  /** appel hors de la file : le trajet a faire, puis la file a reprendre */ crochet: { pts: P2[]; duree: number; retour?: { chemin: Chemin; s: number; reste: number; passages: Passage[]; arrets: Arret[] } } | null = null; cale = 0
  /** metres encore a reculer pour laisser passer un corps qui pousse contre la caisse */ recul = 0
  /** recul d'un appel : la tournee a reprendre si quelqu'un arrive derriere et l'oblige a renoncer */ renonce = 0
  garde: number; muet: boolean; sonnant: boolean; heures: number[] | null; aQuai: boolean
  /** abscisse de rangement ; distance encore a rouler avant de se ranger ; depart en attente d'une place */ depart: number; reste = Infinity; du = 0
  /** encombrement vers l'avant et vers l'arriere, dans le sens de marche */
  get av() { return this.dir > 0 ? this.avant : this.arriere }
  get ar() { return this.dir > 0 ? this.arriere : this.avant }
}
const mod = (x: number, L: number) => ((x % L) + L) % L
const GARDE_JOUEUR = 4, DALLE = 40

export class Reseau {
  mobiles: Mobile[] = []; zones = croisements(); pont = new Pont(); joueur = { x: 0, y: 0, z: 0, r: .35, la: false }; /** corps immobiles et peignes de la Haie : seuls les n premiers comptent */ corps: { x: number; y: number; z: number; r: number }[] = []; n = 0; coupure = false; arretees = new Set<string>(); signal: (e: Evenement, m: Mobile, z?: Zone) => void = () => { }
  private q: P2 = { x: 0, z: 0 }; private r: P2 = { x: 0, z: 0 }; private ordre: Mobile[] = []
  ajouter(o: Options): Mobile {
    const m = new Mobile(o), C = m.chemin
    // intervalles de chaque croisement le long de la voie, mesures une fois
    if (C.y < 2) for (const z of this.zones) { let a: number | null = null, b = 0, ax = 0, az = 0; const clore = () => { if (a === null) return; const p = C.point(b, this.q); m.passages.push({ z, a, b, axe: Math.abs(p.x - ax) >= Math.abs(p.z - az) ? 'x' : 'z' }); a = null }; for (let i = 0, n = Math.round((C.a - C.de) / .1); i <= n; i++) { const s = C.de + i * .1, p = C.point(s, this.q); if (p.x >= z.x0 && p.x <= z.x1 && p.z >= z.z0 && p.z <= z.z1) { if (a === null) { a = s; ax = p.x; az = p.z } b = s } else clore() } clore() }
    this.mobiles.push(m); this.ordre = [...this.mobiles].sort((x, y) => +y.priorite - +x.priorite); return m
  }
  private voies: { x: number; z: number; l: number }[] | null = null
  /** les points de toutes les voies au sol, tous les 25 cm, avec la demi-largeur du plus large mobile qui y passe */
  private releverVoies() {
    const larges = new Map<Chemin, number>(); for (const m of this.mobiles) if (m.chemin.y >= 0 && m.chemin.y < 2) larges.set(m.chemin, Math.max(larges.get(m.chemin) ?? 0, m.demi))
    const V: { x: number; z: number; l: number }[] = []
    for (const [C, l] of larges) for (let s = C.de; s <= C.a; s += .25) { const p = C.point(s, { x: 0, z: 0 }); V.push({ x: p.x, z: p.z, l }) }
    return V
  }
  /** vrai si un corps de rayon r, pose en (x, z), arrete ce qui roule (avec « marge » metres en plus) */
  surVoie(x: number, z: number, r = .35, marge = 0): boolean {
    const V = this.voies ??= this.releverVoies()
    for (let i = 0; i < V.length; i++) { const p = V[i], l = p.l + r + .15 + marge, dx = x - p.x, dz = z - p.z; if (dx < l && dx > -l && dz < l && dz > -l && dx * dx + dz * dz < l * l) return true }
    return false
  }
  /** la place hors de toute voie la plus proche de (x, z) que « libre » accepte, ou null */
  degager(x: number, z: number, r = .35, libre: (x: number, z: number) => boolean = () => true): P2 | null {
    for (let d = .5; d <= 8; d += .25) for (let k = 0; k < 24; k++) { const t = k * Math.PI / 12, u = x + Math.cos(t) * d, w = z + Math.sin(t) * d; if (!this.surVoie(u, w, r, .25) && libre(u, w)) return { x: u, z: w } }
    return null
  }

  /** vrai si la ligne (ou son nom court : « tramway » pour les deux sens) est arretee */
  private fermee(m: Mobile) { return this.arretees.has(m.ligne) || this.arretees.has(m.nom) }
  private eteint(m: Mobile) { return this.fermee(m) || (m.cable && this.coupure) }
  /** distance le long de la voie, de l'avant du mobile au corps du joueur, ou -1 */
  distanceJoueur(m: Mobile, portee = 24): number { const J = this.joueur; return J.la ? this.distance(m, J.x, J.y, J.z, J.r, portee) : -1 }
  private distance(m: Mobile, jx: number, jy: number, jz: number, r: number, portee: number): number {
    const C = m.chemin; if (C.y > 2 || jy > 3 || jy < -1) return -1
    C.point(m.s, this.q); if (Math.abs(this.q.x - jx) + Math.abs(this.q.z - jz) > portee + m.av + 8) return -1
    const l = m.demi + r + .15, s0 = m.s + m.dir * m.av
    for (let k = 0; k <= portee; k += .25) {
      const p = C.point(s0 + m.dir * k, this.q), x = jx - p.x, z = jz - p.z; if (x * x + z * z >= l * l) continue
      // le corps a hauteur de flanc, derriere le nez, n'est pas devant : la tole seule le repousse
      const t = C.point(s0 + m.dir * (k + .2), this.r), ecart = k + ((t.x - p.x) * x + (t.z - p.z) * z) / (Math.hypot(t.x - p.x, t.z - p.z) || 1); if (ecart < -.3) continue; return Math.max(0, ecart - r)
    }
    return -1
  }
  /** ecart signe jusqu'a une abscisse, dans le sens de marche */
  private ecart(m: Mobile, s: number) { const d = m.dir * (s - m.s), L = m.chemin.tour; if (!L) return d; const k = mod(d, L); return k > L - 1 ? k - L : k }
  /** place libre derriere le mobile de tete sur la meme voie */
  private file(m: Mobile): number {
    let d = 1e9; for (const o of this.mobiles) { if (o === m || !o.actif || o.chemin !== m.chemin) continue; let c = m.dir * (o.s - m.s); if (m.chemin.tour) c = mod(c, m.chemin.tour); else if (c <= 0) continue; const k = c - m.av - (m.dir > 0 ? o.arriere : o.avant) - m.jeu; if (k < d) d = k } return d
  }
  /** place libre derriere le mobile, sur la meme voie */
  private derriere(m: Mobile): number {
    let d = 1e9; for (const o of this.mobiles) { if (o === m || !o.actif || o.chemin !== m.chemin) continue; let c = m.dir * (m.s - o.s); if (m.chemin.tour) c = mod(c, m.chemin.tour); else if (c <= 0) continue; d = Math.min(d, c - m.ar - (m.dir > 0 ? o.avant : o.arriere) - .5) } return d
  }
  /** le joueur pousse contre un mobile arrete sans pouvoir le contourner : un coup de klaxon, puis il recule au pas */
  ceder(m: Mobile, metres = 8) { if (m.recul > 0 || m.v > .1 || this.derriere(m) < .5) return false; m.recul = metres; m.renonce = 0; this.signal('sonne', m); return true }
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
      const sortie = d + (p.b - p.a) + m.av + m.ar; if (this.file(m) < sortie + .3) return false; if (joueur >= 0 && joueur - m.garde < sortie) return false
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
    m.dir = dir; m.s = s; if (m.heures) m.du = 0; m.v = m.vmax; m.a = 0; m.attente = 0; m.servi = null; m.actif = true; this.signal('entree', m)
  }
  /** au point de sortie de sa file, le rouleur appele la quitte pour aller jusqu'a la borne, puis revient par le meme chemin */
  private quitter(m: Mobile) {
    const c = m.crochet!; for (const p of [...m.tenues]) this.lacher(m, p)
    c.retour = { chemin: m.chemin, s: m.s, reste: m.reste, passages: m.passages, arrets: m.arrets }
    m.chemin = polyligne(c.pts); m.passages = []; m.reste = Infinity; m.navette = true; m.s = 0; m.dir = 1; m.v = 0; m.attente = 0; m.servi = m.ici = null; m.cale = 0
    m.arrets = [{ s: m.chemin.a, duree: c.duree, dir: 1, nom: 'appel' }, { s: 0, duree: .05, dir: -1, nom: 'rentree' }]
  }
  private reprendreFile(m: Mobile) {
    const r = m.crochet!.retour!; m.chemin = r.chemin; m.s = r.s; m.reste = r.reste; m.passages = r.passages; m.arrets = r.arrets; m.navette = false; m.dir = 1; m.attente = 0; m.servi = m.ici = null; m.crochet = null
  }
  /** metres entre le nez de la peniche et la rive du pont qu'elle aborde, dans le sens « d » ; negatif : engagee ou passee */
  private avantPont(m: Mobile, d: 1 | -1) { return -PONT.nez - d * (d > 0 ? m.s + m.avant : m.s - m.arriere) }
  private veutPasser(m: Mobile): boolean {
    if (!m.actif) return false
    if (m.s + m.avant > -PONT.nez && m.s - m.arriere < PONT.nez) return true
    if (this.eteint(m) || m.attente > PONT.avance) return false
    const d = this.avantPont(m, m.attente > 0 && m.navette ? -m.dir as 1 | -1 : m.dir)
    return d > -.3 && d <= PONT.annonce
  }
  private manoeuvrer(dt: number) {
    const J = this.joueur; let occupe = this.pont.autre || (J.la && surTablier(J.x, J.y, J.z)), veut = false
    for (let i = 0; i < this.n && !occupe; i++) occupe = surTablier(this.corps[i].x, this.corps[i].y, this.corps[i].z)
    for (const m of this.mobiles) if (m.ligne === 'peniche' && this.veutPasser(m)) veut = true
    this.pont.avancer(dt, veut, occupe)
  }
  private conduire(m: Mobile, dt: number) {
    if (m.crochet?.retour) {
      // rentree au point de depart du crochet : elle y est deja, il suffit que personne de sa file ne l'occupe
      if (m.ici?.nom === 'rentree') { m.v = m.a = 0; m.cause = 'file'; const r = m.crochet.retour; if (!this.mobiles.some(o => { if (o === m || !o.actif || o.chemin !== r.chemin) return false; const L = r.chemin.tour, d = mod(o.s - r.s, L); return d < m.avant + o.arriere + .3 || L - d < m.arriere + o.avant + .3 })) this.reprendreFile(m); return }
      // un corps lui barre le passage a l'aller : elle sert la ou elle est ; au retour elle attend
      m.cale = m.v < .05 && m.attente <= 0 && (m.cause === 'joueur' || m.cause === 'corps') ? m.cale + dt : 0
      if (m.cale > 12 && m.dir > 0) { m.cale = 0; m.attente = m.crochet.duree; m.ici = m.servi = m.arrets[0]; this.signal('arret', m); return }
    }
    const C = m.chemin, v0 = m.v, eteint = this.eteint(m)
    if (m.recul > 0 && !eteint) {
      const pas = Math.min(m.recul, .7 * dt)
      if (this.derriere(m) <= pas) { m.recul = 0; if (m.renonce) { m.reste = m.renonce; m.renonce = 0 } }
      else { m.s -= m.dir * pas; if (C.tour) m.s = mod(m.s, C.tour); if (m.reste !== Infinity) m.reste += pas; m.recul -= pas; m.v = m.a = 0; m.cause = 'joueur'; return }
    }
    if (m.attente > 0) { m.a = 0; m.v = 0; m.cause = 'arret'; if (!eteint) m.attente -= dt; if (m.attente <= 0) { m.attente = 0; if (m.navette) m.dir = -m.dir as 1 | -1; m.ici = null; if (m.servi?.unique) m.servi = null; this.signal('depart', m) } return }
    let libre = 1e9, dur = 1e9, cause: Cause = '', cible: Arret | null = null, reste = 0
    for (const a of m.arrets) { if (a === m.servi || (a.dir && a.dir !== m.dir)) continue; const d = this.ecart(m, a.s); if (d > -.3 && d < libre) { libre = Math.max(0, d); dur = Math.min(dur, libre + .02); cause = 'arret'; cible = a; reste = d } }
    const f = this.file(m); if (f < libre) { libre = Math.max(0, f); cause = 'file' } if (f < dur) dur = Math.max(0, f)
    // fin de tournee : il se range a son point de depart
    if (m.reste < libre) { libre = Math.max(0, m.reste); dur = Math.min(dur, libre + .02); cause = 'arret'; cible = null }
    let j = this.distanceJoueur(m), corps = false
    for (let i = 0; i < this.n; i++) { const c = this.corps[i], d = this.distance(m, c.x, c.y, c.z, c.r, 24); if (d >= 0 && (j < 0 || d < j)) { j = d; corps = true } }
    // un rouleur sorti de sa file pour servir reste, pour les autres, un corps sur la voie
    for (const o of this.mobiles) { if (o === m || !o.actif || !o.crochet?.retour) continue; const q = o.chemin.point(o.s, this.r), d = this.distance(m, q.x, o.chemin.y, q.z, o.demi, 24); if (d >= 0 && (j < 0 || d < j)) { j = d; corps = true } }
    // tablier non leve : la peniche s'arrete a la rive du pont
    if (m.ligne === 'peniche' && this.pont.etat !== 'haut') { const d = this.avantPont(m, m.dir); if (d > -.3) { const k = Math.max(0, d); if (k < libre) { libre = k; cause = 'pont' } dur = Math.min(dur, k) } }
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
    if (j >= 0) { const k = Math.max(0, j - m.garde); if (k < libre) { libre = k; cause = corps ? 'corps' : 'joueur' } dur = Math.min(dur, Math.max(0, j - .9)); if (!m.muet && j < m.v * m.v / (2 * m.frein) + m.garde + 4 && (m.sonnerie -= dt) <= 0) { m.sonnerie = ++m.coups < 3 ? 1.6 : 6; this.signal('sonne', m) } } else m.sonnerie = m.coups = 0
    // appelee aupres d'un corps arrete : elle est rendue, le corps la separe des derniers metres
    if (corps && cause === 'corps' && m.v < .1 && !eteint) { const u = m.arrets.find(a => a.unique); if (u && u !== m.servi) { const d = this.ecart(m, u.s); if (d > -.3 && d < m.garde + 3) { m.v = m.a = 0; m.attente = u.duree; m.servi = m.ici = u; m.arrets = m.arrets.filter(a => a !== u); this.signal('arret', m); return } } }
    let vt = Math.min(m.vmax, Math.sqrt(2 * m.frein * libre)); if (libre > .03 && vt < .15) vt = .15; else if (libre <= .03) vt = 0
    // coupure : arret sur place, sauf a finir un croisement sur son elan (« lache ici », VIL-TRANS-CABLE-06) ; ligne fermee : arret sur place
    if (this.fermee(m) || (eteint && !dedans)) { vt = 0; cause = 'coupure' }
    if (m.v > vt) { let b = m.frein; if (cause === 'joueur' || cause === 'corps') b = Math.min(m.urgence, Math.max(b, m.v * m.v / (2 * Math.max(.2, libre + 2.5)))); m.v = Math.max(vt, m.v - b * dt) } else m.v = Math.min(vt, m.v + m.acc * dt)
    let ds = m.v * dt; if (ds > dur) { ds = dur; m.v = ds / dt }
    m.s += m.dir * ds; if (C.tour) m.s = mod(m.s, C.tour); m.a = (m.v - v0) / dt; m.cause = cause
    if (cible && reste - ds < .12 && m.v < .25 && !eteint) { m.v = 0; m.attente = cible.duree; m.servi = m.ici = cible; if (cible.unique) m.arrets = m.arrets.filter(a => a !== cible); if (cible.nom === 'crochet' && m.crochet) this.quitter(m); else this.signal('arret', m) }
    if ((m.priorite || m.sonnant) && m.v > .1 && (m.cloche -= dt) <= 0) { m.cloche = 1.5; this.signal('cloche', m) }
    if (m.reste !== Infinity && (m.reste -= ds) <= .12 && m.v < .25) { this.ranger(m); return }
    if (m.bord && m.dir * m.s >= m.bord) { for (const p of [...m.tenues]) this.lacher(m, p); m.actif = false; m.v = 0; m.delai = m.intervalle; this.signal('sortie', m) }
  }
  private ranger(m: Mobile) { for (const p of [...m.tenues]) this.lacher(m, p); m.actif = false; m.v = m.a = m.attente = 0; m.reste = Infinity; m.s = m.depart; m.servi = m.ici = null; this.signal('sortie', m) }
  /** une place libre dans la file, devant comme derriere, sans personne dessus */
  private place(m: Mobile, s: number): boolean {
    const C = m.chemin, L = C.tour
    for (const o of this.mobiles) {
      if (o === m || !o.actif || o.chemin !== C) continue
      const d = mod(o.s - s, L)
      if (d - m.avant - o.arriere < 1.5 || L - d - m.arriere - o.avant < o.vmax * o.vmax / (2 * o.frein) + 2) return false
    }
    const p = C.point(s, this.q), J = this.joueur, l = m.avant + m.arriere + 2
    if (J.la && J.y < 3 && Math.hypot(J.x - p.x, J.z - p.z) < l) return false
    for (let i = 0; i < this.n; i++) if (this.corps[i].y < 3 && Math.hypot(this.corps[i].x - p.x, this.corps[i].z - p.z) < l) return false
    return true
  }
  /** un depart de tournee : des que la place est libre */
  partir(m: Mobile) { if (m.actif) return; if (m.bord) m.delai = 0; else m.du = 1 }
  /** « fait » secondes apres l'heure d'un depart : le rouleur est deja en route (ouverture du jeu) */
  enRoute(m: Mobile, fait: number) {
    if (m.actif || fait <= 0) return
    const d = fait * m.vmax * .8, L = m.chemin.tour
    if (!L) { const s = -m.dir * m.bord + m.dir * d; if (d < 2 * m.bord && !this.mobiles.some(o => o.actif && o.chemin === m.chemin && Math.abs(o.s - s) < 16)) { m.s = s; m.v = m.vmax * .6; m.actif = true; m.delai = m.intervalle } return }
    if (d >= L) return
    const s = mod(m.depart + d, L)
    if (this.place(m, s)) { m.s = s; m.reste = L - d; m.v = m.vmax * .6; m.actif = true }
  }
  /** l'heure du quartier passe de « avant » a « apres » : les departs franchis sont dus (un recul ne fait rien) */
  heures(avant: number, apres: number) {
    const d = mod(apres - avant, 24); if (!d || d > 20) return
    for (const m of this.mobiles) if (m.heures && !this.fermee(m) && !(m.aQuai && this.coupure)) for (const h of m.heures) { const e = mod(h - avant, 24); if (e > 0 && e <= d) { this.partir(m); break } }
  }
  /** fait venir un rouleur de circuit au point de sa file le plus proche ; false s'il n'en a pas ou si le point est trop loin */
  /** « crochet » : de la file jusqu'a la borne, hors des rails. « cache » : vrai la ou le joueur ne voit pas ; le rouleur y
   *  est alors avance le long de sa file, a une trentaine de metres en amont, au lieu de faire tout le tour */
  appeler(nom: string, x: number, z: number, duree = 40, o: { crochet?: P2[]; cache?: (x: number, z: number) => boolean } = {}): boolean {
    const m = this.mobiles.find(m => (m.nom === nom || m.nom.startsWith(nom + '_')) && m.heures !== null && (m.crochet?.retour?.chemin ?? m.chemin).tour > 0); if (!m || this.fermee(m) || m.crochet?.retour) return false
    const C = m.chemin, L = C.tour, crochet = o.crochet && o.crochet.length > 1 ? o.crochet : null, vise = crochet ? crochet[0] : { x, z }; let s = 0, d = 1e9
    for (let u = 0; u < L; u += .25) { const p = C.point(u, this.q), e = Math.hypot(p.x - vise.x, p.z - vise.z); if (e < d) { d = e; s = u } }
    if (d > 40) return false
    m.crochet = crochet ? { pts: crochet, duree } : null
    m.arrets = [...m.arrets.filter(a => !a.unique), { s, duree: crochet ? .05 : duree, nom: crochet ? 'crochet' : 'appel', unique: true }]
    // elle va au point, puis rentre a son depart par la file
    let de = m.actif ? m.s : m.depart
    if (o.cache && mod(s - de, L) > 45 && (!m.actif || o.cache(C.point(m.s, this.q).x, this.q.z))) for (let k = 24; k <= 160; k += 4) {
      const u = mod(s - k, L), p = C.point(u, this.q)
      if (!o.cache(p.x, p.z) || !this.place(m, u)) continue
      for (const q of [...m.tenues]) this.lacher(m, q)
      m.s = de = u; m.v = m.a = m.attente = m.du = 0; m.servi = m.ici = null; if (!m.actif) { m.actif = true; this.signal('entree', m) } break
    }
    const aller = mod(s - de, L), passe = mod(de - s, L)
    m.reste = aller + mod(m.depart - s, L); if (m.reste < aller + .5) m.reste += L
    // sous les yeux du joueur et a peine depassee, elle revient sur ses pas plutot que de refaire le tour
    if (m.actif && passe > .5 && passe < 40 && this.derriere(m) > passe + 1) { m.renonce = m.reste; m.recul = passe + 1; m.attente = 0; m.ici = null; let au = 1 + mod(m.depart - s, L); if (au < 1.5) au += L; m.reste = au - m.recul }
    if (!m.actif) m.du = 1
    else if (m.attente > 0 && m.ici?.unique) m.attente = 0
    return true
  }
  /** pour la sauvegarde */
  etat() { return { v: 1, ferme: [...this.arretees], p: [this.pont.etat, this.pont.h, this.pont.preavis], m: this.mobiles.map(m => { const r = m.crochet?.retour; if (r) return [r.s, 1, 0, 0, 1, m.delai, r.reste, 0, null, null]; return [m.s, m.dir, m.v, m.attente, +m.actif, m.delai, m.reste === Infinity ? -1 : m.reste, m.du, m.servi ? m.servi.s : null, m.arrets.find(a => a.unique)?.s ?? null] }) } }
  reprendre(e: any) {
    if (e?.v !== 1 || e.m?.length !== this.mobiles.length) return
    this.arretees = new Set(e.ferme); [this.pont.etat, this.pont.h, this.pont.preavis] = (e.p ?? ['bas', 0, 0]) as [EtatPont, number, number]; for (const z of this.zones) { z.tenants.clear(); z.annonce = z.avant = null }
    this.mobiles.forEach((m, i) => {
      if (m.crochet?.retour) this.reprendreFile(m); m.crochet = null; m.recul = m.renonce = 0
      const [s, dir, v, attente, actif, delai, reste, du, servi, appel] = e.m[i]
      m.s = s; m.dir = dir; m.v = v; m.a = 0; m.attente = attente; m.actif = !!actif; m.delai = delai; m.reste = reste < 0 ? Infinity : reste; m.du = du; m.tenues.clear(); m.sonnerie = m.coups = 0
      m.arrets = m.arrets.filter(a => !a.unique); if (appel !== null) m.arrets = [...m.arrets, { s: appel, duree: 40, nom: 'appel', unique: true }]
      m.servi = m.ici = m.arrets.find(a => a.s === servi) ?? null; if (!m.attente) m.ici = null
    })
  }
  avancer(dt: number) {
    if (dt <= 0) return
    const n = Math.ceil(dt / .05), h = dt / n
    for (let i = 0; i < n; i++) {
      for (const m of this.mobiles) {
        if (m.actif) continue
        if (m.bord) { if (!this.eteint(m) && (m.delai -= h) <= 0) this.entrer(m) }
        else if (m.du && !this.fermee(m) && this.place(m, m.depart)) { m.du = 0; m.actif = true; m.s = m.depart; m.v = 0; if (m.reste === Infinity) m.reste = m.chemin.tour; m.servi = null; this.signal('entree', m) }
      }
      this.annoncer()
      this.manoeuvrer(h)
      for (const m of this.ordre) if (m.actif) this.conduire(m, h)
    }
  }
}

/** secondes de monde qu'un corps gele reste sur une voie avant que le reparateur vienne le ranger */
export const DELAI_RANGEMENT = 600
/** depuis quand chaque corps gele ferme une voie */
export class Gels {
  private depuis = new Map<number, number>()
  /** vrai une fois, quand le corps est sur une voie depuis DELAI_RANGEMENT ; faux des qu'il la quitte */
  voir(id: number, gele: boolean, t: number): boolean {
    if (!gele) { this.depuis.delete(id); return false }
    const d = this.depuis.get(id)
    if (d === undefined || d > t) { this.depuis.set(id, t); return false }
    if (t - d < DELAI_RANGEMENT) return false
    // s'il ne peut pas etre range cette fois, on recommence un delai plus tard
    this.depuis.set(id, t); return true
  }
  vider() { this.depuis.clear() }
}

/** les longueurs viennent des pieces posees ; chaque entree : [vers l'avant, vers l'arriere, demi-largeur] */
export const ROULEURS = ['porteuse_de_vapeur', 'triporteur', 'citerne', 'chevre_a_vapeur', 'colmateuse', 'roue_de_pli', 'dameur', 'porte_corps', 'draisine', 'berline'] as const
export type Gabarits = Record<'tramway' | 'convoi' | 'fiacre' | 'porteur' | 'fourgon' | 'rame' | 'peniche' | 'aerostat' | typeof ROULEURS[number], [number, number, number]>
export const GABARITS: Gabarits = { tramway: [7, 7, 1.11], convoi: [15, 15, 1.2], fiacre: [1.3, 1.3, .65], porteur: [.45, 1, .65], fourgon: [3.2, 3.2, 1.05], rame: [13, 13, 1.4], peniche: [16, 16, 2.5], aerostat: [30, 30, 7],
  porteuse_de_vapeur: [1.7, 1.7, .75], triporteur: [1.1, 1.1, .55], citerne: [1.95, 1.95, .75], chevre_a_vapeur: [2.6, 2.6, .85], colmateuse: [2.2, 2.2, .75], roue_de_pli: [.75, .75, .4], dameur: [2.1, 2.1, .95], porte_corps: [1.8, 1.8, .7], draisine: [1.2, 1.2, .75], berline: [1.6, 1.6, .75] }

/** le quartier : toutes les voies et tous les mobiles */
export function quartier(g: Gabarits = GABARITS, postes: [number, number][] = []): Reseau {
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
  // files arretees avec le plan (production/domaines/README.md, « Accord des voies ») : largeur admise 1,7 m dedans, 1,9 m dehors
  const ci = circuit(67.3, 27, 1), ce = circuit(69.3, 28.7, -1)
  const af: Arret[] = [{ s: 40, duree: 9, nom: 'porte des Rivets' }, { s: ci.tour / 2 + 40, duree: 9, nom: 'porte des Cornues' }]
  for (const s of [20, ci.tour / 2 + 10]) R.ajouter({ ...G('fiacre'), nom: 'fiacre', ligne: 'fiacre', chemin: ci, s, vmax: 3, acc: 1, frein: 1.5, arrets: af })
  const ap: Arret[] = [{ s: 90, duree: 14, nom: 'charge' }, { s: ce.tour / 2 + 90, duree: 14, nom: 'depose' }]
  for (const k of [.02, .35, .7]) R.ajouter({ ...G('porteur'), nom: 'porteur', ligne: 'porteur', chemin: ce, s: ce.tour * k, vmax: 1.2, acc: 1.5, frein: 1.5, arrets: ap })
  // rame aerienne : un passage d'un cote, le suivant de l'autre, arret sous la gare
  R.ajouter({ ...G('rame'), nom: 'rame', ligne: 'rame', chemin: droite('x', -17, 34.2), s: -75, dir: 1, vmax: 4.8, acc: .23, frein: .32, bord: 104, intervalle: 120, alterne: true, arrets: [{ s: -28, duree: 20, nom: 'gare' }] })
  R.ajouter({ ...G('peniche'), nom: 'peniche', ligne: 'peniche', chemin: droite('x', 66, -1.6), s: -34, dir: 1, vmax: 1.2, acc: .05, frein: .08, navette: true, arrets: [{ s: 30, duree: 90, dir: 1, nom: 'grue est' }, { s: -44, duree: 90, dir: -1, nom: 'grue ouest' }] })
  R.ajouter({ ...G('aerostat'), nom: 'aerostat', ligne: 'aerostat', chemin: cercle(8, -20, 62, 92), s: 120, vmax: 5, acc: .2, frein: .2 })
  for (const m of R.mobiles) if (m.actif && m.attente === 0) m.v = m.vmax * .6
  rouleurs(R, g, ci, ce, est, ouest, postes)
  return R
}
/** abscisse du point de la voie le plus proche */
export function abscisse(C: Chemin, x: number, z: number): number {
  const o = { x: 0, z: 0 }; let s = 0, d = 1e9
  for (let u = C.de; u < C.a; u += .25) { C.point(u, o); const e = Math.hypot(o.x - x, o.z - z); if (e < d) { d = e; s = u } }
  return s
}
/** les dix rouleurs de « mobiles » : ranges hors de leurs tournees */
function rouleurs(R: Reseau, g: Gabarits, ci: Chemin, ce: Chemin, est: Chemin, ouest: Chemin, postes: [number, number][]) {
  const G = (k: typeof ROULEURS[number]) => ({ avant: g[k][0], arriere: g[k][1], demi: g[k][2], nom: k, ligne: k, actif: false })
  const rond = (k: typeof ROULEURS[number], C: Chemin, x: number, z: number, vmax: number, heures: number[], o: Partial<Options> = {}) => R.ajouter({ ...G(k), chemin: C, s: abscisse(C, x, z), vmax, acc: .5, frein: 1, heures, ...o })
  const halte = (C: Chemin, x: number, z: number, duree: number, nom: string): Arret => ({ s: abscisse(C, x, z), duree, nom })
  // les postes au bord du circuit : la ou le triporteur echange ses caisses
  const P = postes.filter(([x, z]) => { const s = abscisse(ci, x, z), p = ci.point(s, { x: 0, z: 0 }); return Math.hypot(p.x - x, p.z - z) < 7 }).map(([x, z]) => halte(ci, x, z, 12, 'poste'))
  rond('porteuse_de_vapeur', ci, 6.6, -27, 1.8, [5.5, 17.5])
  rond('triporteur', ci, 44, -27, 2.5, [5, 9, 13, 17, 21], { arrets: P, aQuai: true })
  rond('citerne', ci, 58, -27, 1.5, [9, 15], { arrets: [halte(ci, 63.5, -27, 40, 'bains')] })
  rond('chevre_a_vapeur', ci, 58, 27, 1, [9], { arrets: [halte(ci, 52, 27, 120, 'levee')] })
  rond('colmateuse', ci, 67.3, 14, 5, [], { acc: 1.2, frein: 1.8, sonnant: true })
  rond('roue_de_pli', ci, -20, 27, 4, [6, 9, 12, 15, 18], { acc: 1, frein: 2, aQuai: true })
  rond('dameur', ce, -30, -28.7, 1, [22, 1.5])
  // le porte-corps : de la coulerie a l'ecole de cames, puis le grand tour ; part le lendemain d'une refonte (module)
  rond('porte_corps', ce, 20, -28.7, .6, [], { arrets: [halte(ce, -18, -28.7, 40, 'ecole')] })
  const ligne = (k: 'draisine' | 'berline', chemin: Chemin, dir: 1 | -1, vmax: number, heures: number[], o: Partial<Options>) => R.ajouter({ ...G(k), chemin, dir, s: -dir * 92, vmax, acc: .5, frein: 1, bord: 92, intervalle: 1e9, delai: 1e9, jeu: 2, heures, ...o })
  ligne('draisine', est, 1, 3, [2], { arrets: [-40, 16, 44].map(s => ({ s, duree: 6, nom: 'galet' })) })
  // la berline : 0,086 m/s2, sans cloche, arretee par toute presence a moins de 10 m ; aller par la voie est, retour par l'ouest
  const b = { acc: .086, frein: .086, urgence: .5, garde: 10, muet: true }
  ligne('berline', est, 1, 1.2, [10 + 40 / 60], { ...b, arrets: [{ s: -20, duree: 40, nom: 'guichet' }] })
  ligne('berline', ouest, -1, 1.2, [16.5], { ...b, arrets: [{ s: -20, duree: 40, nom: 'guichet' }] })
}
