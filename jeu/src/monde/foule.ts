// La foule : chaque habitant de la simulation devient une machine visible, et le recit peut en prendre la main.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Acteur, Foule } from '../noyau/services'
import type { Pose } from './chargeur'
import type { Exemplaire } from '../rendu/lots'
import type { Piece } from '../rendu/piece'
import type { Source } from '../rendu/moteur'
import { ESPECES, type Habitant, type Vie } from '../vie/index.ts'
import { secours } from './secours.ts'

export const REGLAGES = {
  /** au-dela, mise a jour une image sur quatre (m) */ loin: 60,
  /** en deca, mise a jour a chaque image meme hors champ (m) */ pres: 12,
  /** un corps arrete reprend ses decisions toutes les n mises a jour */ reflexion: 4,
  /** pas du corps gele que le reparateur tire hors de la voie (m/s) */ traine: .3,
  /** ecart lateral maximal de part et d'autre du trajet (m) */ ecart: .34,
  /** rayon que les corps laissent au joueur (m) */ joueur: 1.15,
  /** rayon que la foule laisse a l'Huissier (m) */ huissier: 2.3,
  /** distance minimale entre deux corps (m) */ voisin: .62,
  /** distance a laquelle un marcheur commence a contourner un corps (m) */ croisement: .85,
  /** distance a laquelle un corps arrete se tourne vers le joueur (m) */ regard: 2.6,
  /** portee des lampes portees, autour de la camera (m) */ lampes: 28,
  /** rayon des braseros et postes qui attirent pendant une coupure (m) */ refuge: 32,
  /** hate pendant une coupure */ hate: 1.4,
}

/** pieces possibles et taille relative, par espece */
const TENUES: Record<string, [string, number][]> = {
  chauffeur: [['chauffeur', 1]], soutier: [['soutier', 1]], porteur: [['porteur', 1]], ajusteur: [['ajusteur', 1]], coursier: [['coursier', 1]], veilleur: [['veilleur', 1]],
  grand_corps: [['porteur', .96], ['ouvre_serie_vii', 1.06], ['ouvre_serie_v', 1.08]], grosse_tete: [['grosse_tete', 1]], huissier: [['huissier', 1]], vannier: [['vannier', 1]],
}
const hasard = (n: number, k: number) => ((Math.imul(n + 1, 0x9e3779b1) ^ Math.imul(k + 7, 0x85ebca6b)) >>> 0) / 4294967296
/** un habitant garde la meme piece toute sa vie */
export function tenue(h: Habitant): [string, number] {
  const u = hasard(h.id, 1)
  if (h.metier === 'sans numéro' && u < .8) return u < .45 ? ['chimere', 1] : ['demi_corps', 1]
  if (h.espece === 'commun') return h.serie === 'VII' || h.serie === 'VI' ? ['ouvre_serie_vii', 1] : h.serie === 'V' ? ['ouvre_serie_v', 1] : ['ouvre_serie_iii', 1]
  const l = TENUES[h.espece] ?? [['ouvre_serie_vii', 1]]
  return l[Math.floor(hasard(h.id, 2) * l.length)]
}

/** taille des volumes de secours des personnages que le recit cree par leur nom (m) */
const HAUTEURS: Record<string, number> = { soixante_deux: 1.2, tisonne: 1.6, octavie: 1.65, eulalie: 1.9, demi_corps: 1.1, chimere: 1.7, porteur: 1.55, veilleur: 2.35, huissier: 2.05, coursier: 2.05 }

/** piece qui tient un poste fixe, d'apres le metier ecrit sur l'ancre ; '' : le poste reste libre */
const METIERS: [RegExp, string][] = [
  [/soutier|cendr/i, 'soutier'], [/chauff|pell|charbon|fourne|foyer/i, 'chauffeur'], [/porteur|portefaix|débard|décharg|manut|charge/i, 'porteur'], [/ajust|mécani|grav|horlog|répar|établi|greff/i, 'ajusteur'],
  [/coursier|messag/i, 'coursier'], [/veill|garde|guet/i, 'veilleur'], [/tenanc|serveur|burett|taverni/i, 'eulalie'], [/vannier|huissier|crieur|client|passager/i, ''],
]

/** nom lisible d'un travailleur, d'apres le metier ecrit sur l'ancre du poste */
function intitule(metier: string): string {
  const m = metier === 'comptoir' ? 'commis du comptoir' : metier.replace(/_/g, ' ').trim() || 'préposé'
  return m[0].toUpperCase() + m.slice(1)
}

type Mode = 'suit' | 'rejoint' | 'rassemble' | 'recit'
/** ecarts essayes pour contourner un obstacle (m) */
const DETOURS = [.55, -.55, 1.1, -1.1, 1.7, -1.7]
const angle = (a: number) => Math.atan2(Math.sin(a), Math.cos(a))
const borne = (v: number, a: number, b: number) => v < a ? a : v > b ? b : v

export class Figurant implements Acteur {
  libre = true; cap = 0; pos = new THREE.Vector3(); mode: Mode = 'suit'
  h: Habitant | null = null
  /** position avant le pas de cote */ bx = 0; by = 0; bz = 0
  /** cible du pas */ cx = 0; cy = 0; cz = 0; /** cap a prendre a l'arret, NaN : garder */ face = NaN
  ox = 0; oz = 0; px = 0; pz = 0; presse = false; dec = 0; poids = 0; v = 0; marche = false; cache = false; neuf = true; dtAcc = 0
  regard: THREE.Vector3 | null = null; tRegard = 0; reposRegard = 0; force: string | null = null; tForce = 0; cycle = ''
  but: THREE.Vector3 | null = null; vAller = .9; fini: ((ok: boolean) => void) | null = null; refuge = 0; gx = 0; gz = 0; gy = 0; tSol = 0
  lampes: Source[] = []; pose: Pose; /** decisions etalees */ tic = 0; act = ''; voulu = ''; /** tient un poste fixe, et cap deja pose */ fixePoste = false; capPose = NaN
  /** ecart pour contourner un obstacle (m), et delai avant de regarder devant soi */ detour = 0; tVue = 0
  constructor(private foule: FouleVivante, public id: number, public nom: string, public espece: string, public piece: string, public ex: Exemplaire, p: Piece, public taille: number) {
    this.pose = { id: 100000 + id, p: { p: piece, x: 0, y: 0, z: 0, l: 0, e: taille }, piece: p, ex, fixe: false, m: ex.m as unknown as number[], lampes: this.lampes }
  }
  dire(texte: string, voix?: string) { const s = 1.5 + texte.length * .065; if (!this.marche) { this.force = 'parle'; this.tForce = s } this.foule.jeu.bus.dire('parole', { qui: this.nom, texte, voix, pos: { x: this.pos.x, y: this.pos.y + 1.6 * this.taille, z: this.pos.z }, duree: s }) }
  regarder(p: THREE.Vector3 | null) { this.regard = p }
  jouer(cycle: string) { this.force = cycle || null; this.tForce = this.mode === 'recit' ? Infinity : 8 }
  aller(p: THREE.Vector3, vitesse?: number): Promise<boolean> {
    this.foule.prendre(this); this.rompre(false); this.force = null; this.but = p.clone(); this.vAller = vitesse ?? (ESPECES as any)[this.espece]?.vitesse ?? .9
    return new Promise(ok => { this.fini = ok })
  }
  rompre(ok: boolean) { const f = this.fini; this.fini = null; this.but = null; f?.(ok) }
  relacher() { this.foule.relacher(this) }
  placer(p: THREE.Vector3, cap: number, echelle?: number) { this.foule.poser(this, p, cap, echelle) }
}

interface Rangement { a: Figurant; r: Figurant; x: number; z: number; etape: 0 | 1 | 2; t: number }
interface Borne { client: THREE.Vector3; capClient: number; rangs: THREE.Vector3[]; capFile: number; pose: Pose; anime: boolean }

export class FouleVivante implements Foule {
  acteurs: Figurant[] = []
  /** corps venus d'ailleurs que les habitants s'ecartent aussi : la balayeuse, par exemple */
  obstacles: { x: number; z: number; y: number; r: number }[] = []
  /** recale l'heure de la simulation ; pose par le module */ caler: (heure: number) => void = () => { }
  private parId: Figurant[] = []
  private image = 0; private suivant = 10000
  private tete = new Int32Array(1024); private lien = new Int32Array(0); private proches: Figurant[] = []
  private bornes: (Borne | null)[] = []; private places = new Map<number, [number, number]>()
  private refuges: THREE.Vector3[] = []; private coupure = false; private vitesses: number[] = []; private pris: number[] = []; private tour = 0
  private huissier: Figurant | null = null
  private tenants: Figurant[] = []
  /** la simulation rattrape un saut d'heure : les corps qu'elle mene attendent sur place */ enRattrapage = false
  rangements: Rangement[] = []
  private avant = new THREE.Vector3(); private droite = new THREE.Vector3()
  private jx = 0; private jy = 0; private jz = 0; private jvx = 0; private jvz = 0
  private tmp = new THREE.Vector3(); private q = [0, 0, 0]; private dir = new THREE.Vector3(); private a = new THREE.Vector3()

  constructor(public jeu: Jeu, public vie: Vie) { this.postes(); this.peupler() }

  private piece(nom: string): Piece {
    let p = this.jeu.monde.pieces.get(nom)
    if (!p) { p = secours(nom, { genre: 'creature', dims: [] }); this.jeu.monde.pieces.set(nom, p); this.jeu.monde.absentes.push(nom) }
    return p
  }
  private figurant(id: number, nom: string, espece: string, piece: string, taille: number): Figurant {
    const p = this.piece(piece), ex = this.jeu.magasin.lot(p).ajouter()
    // doublures et volumes de secours mesurent environ 1,8 m : on les met a la taille de l'espece
    if (this.jeu.monde.absentes.includes(piece)) taille = ((ESPECES as any)[espece]?.hauteur ?? HAUTEURS[piece] ?? 1.8) / 1.8 * (.97 + .06 * hasard(id, 4))
    ex.fixe = false; ex.graine = hasard(id, 3); ex.suie = .04 + .42 * hasard(id, 5) + (espece === 'chauffeur' || espece === 'soutier' ? .2 : 0); ex.jouer('repos', 0)
    const a = new Figurant(this, id, nom, espece, piece, ex, p, taille)
    a.dec = (hasard(id, 6) - .5) * 2 * REGLAGES.ecart
    for (const l of p.lampes) { const s: Source = { pos: new THREE.Vector3(), dir: l.angle < 359 ? new THREE.Vector3(0, -1, 0) : null, cos: Math.cos(l.angle * Math.PI / 360), couleur: new THREE.Vector3(...l.couleur as [number, number, number]), candela: l.puissance, portee: l.portee * taille, rayon: .06, dynamique: true, ombre: false, groupe: l.groupe, niveau: 0 }; a.lampes.push(s); this.jeu.moteur.sources.push(s) }
    this.acteurs.push(a); this.lien = new Int32Array(this.acteurs.length + 64)
    return a
  }
  private peupler() {
    for (const h of this.vie.habitants) {
      const [piece, t] = tenue(h), a = this.figurant(h.id, h.nom, h.espece, piece, t * (.95 + .1 * hasard(h.id, 4)))
      a.h = h; this.parId[h.id] = a; if (h === this.vie.huissier) this.huissier = a
    }
  }
  /** ancres des postes de Mathurine et refuges des nuits sans courant */
  private postes() {
    const M = this.jeu.monde, G = this.vie.graphe
    for (const p of this.vie.postes) {
      const n = G.noeuds[p.noeud]; let pose: Pose | null = null, d = 6
      for (const o of M.poses) if (o.p.p === 'poste_mathurine') { const e = Math.hypot(o.p.x - n.x, o.p.y - n.y, o.p.z - n.z); if (e < d) { d = e; pose = o } }
      if (!pose) { this.bornes.push(null); continue }
      const A = M.ancres.filter(r => r.pose === pose), c = A.find(r => r.genre === 'interaction' && (r.info as any).action === 'recharge'), f = A.filter(r => r.genre === 'file').sort((x, y) => +(x.info as any).rang - +(y.info as any).rang)
      if (!c || !f.length) { this.bornes.push(null); continue }
      this.bornes.push({ client: c.pos.clone().setY(pose.p.y), capClient: Math.atan2(c.dir.x, c.dir.z), rangs: f.map(r => r.pos.clone()), capFile: Math.atan2(f[0].dir.x, f[0].dir.z), pose, anime: false })
      this.refuges.push(c.pos.clone().addScaledVector(c.dir, 1.6).setY(pose.p.y))
    }
    for (const o of M.poses) if (o.p.p === 'brasero') this.refuges.push(new THREE.Vector3(o.p.x, o.p.y, o.p.z))
  }

  /** met a chaque poste fixe des pieces un corps du metier demande */
  tenirPostes() {
    const vus = new Set<string>(), p = new THREE.Vector3()
    let k = 0
    for (const r of this.jeu.monde.chercher('poste')) {
      // les postes des vehicules bougent avec eux : ils reviennent au trafic
      if (r.pose.piece.genre === 'vehicule') continue
      const metier = String((r.info as any).metier ?? ''), m = METIERS.find(x => x[0].test(metier))
      const nom = m ? m[1] : k++ % 2 ? 'ouvre_serie_v' : 'ouvre_serie_vii'
      // jamais de volume brut a un poste, et la tenanciere n'est qu'a un endroit
      if (!nom || (this.jeu.monde.absentes.includes(nom) && !this.jeu.monde.pieces.get(nom)?.fiche.doublure) || (nom === 'eulalie' && vus.has(nom))) continue
      vus.add(nom)
      r.pose.ex.transformer(r.info.pos, r.info.os, p)
      const t = this.creer(nom, intitule(metier), p, Math.atan2(r.dir.x, r.dir.z)); t.fixePoste = true
      this.tenants.push(t)
    }
    this.releve()
  }
  /** aux postes fixes on travaille, on souffle, on grelotte sans courant ; le dormeur de grille dort */
  private releve() {
    for (const a of this.tenants) {
      // il parle : on ne lui coupe pas la parole
      if (a.force && a.tForce !== Infinity) continue
      const u = (this.jeu.temps / 47 + hasard(a.id, 13)) % 1
      a.force = this.coupure || a.nom.startsWith('Dormeur') ? 'froid' : u < .72 ? 'travail' : 'repos'
      a.tForce = Infinity
    }
  }

  // ----- service -----
  proche(p: THREE.Vector3, rayon: number): Acteur[] {
    const l: [number, Figurant][] = []
    for (const a of this.acteurs) { if (a.cache || Math.abs(a.pos.y - p.y) > 3) continue; const d = Math.hypot(a.pos.x - p.x, a.pos.z - p.z); if (d <= rayon) l.push([d, a]) }
    return l.sort((x, y) => x[0] - y[0]).map(x => x[1])
  }
  creer(piece: string, nom: string, p: THREE.Vector3, cap: number): Figurant {
    const a = this.figurant(this.suivant++, nom, piece, piece, 1)
    a.mode = 'recit'; a.libre = false; a.neuf = false; a.bx = a.cx = p.x; a.by = a.cy = p.y; a.bz = a.cz = p.z; a.cap = cap; a.pos.copy(p); this.placer(a)
    return a
  }
  retirer(a: Acteur) {
    const f = a as Figurant
    if (f.h) { this.relacher(f); return }
    const i = this.acteurs.indexOf(f); if (i < 0) return
    f.rompre(false); this.acteurs.splice(i, 1); this.jeu.magasin.lot(f.pose.piece).retirer(f.ex)
    if (f.lampes.length) this.jeu.moteur.sources = this.jeu.moteur.sources.filter(s => !f.lampes.includes(s))
  }
  emprunter(piece: string, p: THREE.Vector3): Acteur | null {
    let choix: Figurant | null = null, mieux = Infinity
    for (const a of this.acteurs) {
      const h = a.h; if (!h || a.mode === 'recit' || a.piece !== piece || h.etat === 'refondu' || h.etat === 'saisi' || h.etat === 'gele') continue
      // un corps visible et vaillant d'abord
      const d = Math.hypot(a.pos.x - p.x, a.pos.y - p.y, a.pos.z - p.z) + (a.cache ? 1000 : 0) + (h.cadence <= 0 ? 500 : 0)
      if (d < mieux) { mieux = d; choix = a }
    }
    if (choix) this.prendre(choix)
    return choix
  }
  /** l'habitant quitte la simulation : il ne marche plus, ne decide plus, ne tient plus sa place en file */
  prendre(a: Figurant) {
    if (a.mode === 'recit') return
    const h = a.h!
    if (h.poste >= 0 && h.activite === 'file') { const f = this.vie.postes[h.poste].file, k = f.indexOf(h.id); if (k >= 0) f.splice(k, 1); h.activite = 'aucune'; h.but = 'aucun' }
    // on l'arrache a la lance : le poste passe au suivant
    for (const p of this.vie.postes) if (p.client === h.id) { p.client = -1; p.s = 0; p.etape = 0; h.activite = 'aucune'; h.but = 'aucun' }
    h.immobile = true; h.tMaj = 1e15
    if (a.cache) { a.cache = false; a.ex.visible = true }
    a.mode = 'recit'; a.libre = false; a.force = null; a.cx = a.bx = a.pos.x; a.cy = a.by = a.pos.y; a.cz = a.bz = a.pos.z; a.ox = a.oz = 0; a.neuf = false
  }
  /** pose sans marcher : l'habitant est pris a sa vie, tout pas en cours est abandonne */
  poser(a: Figurant, p: THREE.Vector3, cap: number, echelle?: number) {
    this.prendre(a); a.rompre(false)
    a.bx = a.cx = p.x; a.by = a.cy = p.y; a.bz = a.cz = p.z; a.pos.set(p.x, p.y, p.z); a.cap = cap
    a.ox = a.oz = a.v = 0; a.marche = false; a.neuf = false
    if (echelle) a.taille = a.pose.p.e = echelle
    this.placer(a)
  }
  relacher(a: Figurant) {
    const h = a.h
    a.rompre(false); a.regard = null; a.force = null
    if (!h || a.mode !== 'recit') return
    h.immobile = h.cadence <= 0; h.tMaj = this.vie.horloge.t
    a.mode = 'rejoint'; a.libre = true
  }
  /** apres un saut dans le temps : chacun est la ou la simulation le met */
  replacer() {
    for (const a of this.acteurs) if (a.h && a.mode !== 'recit') { a.neuf = true; a.mode = 'suit'; a.ox = a.oz = 0; a.v = 0; a.marche = false; a.tRegard = 0; a.tic = 0 }
  }

  // ----- ou se tient un habitant -----
  private interieur(h: Habitant): boolean {
    if (h.etat === 'refondu') return true
    if (this.vie.circulation.enTrajet(h)) return false
    const L = this.vie.quartier.lieux
    if (h.activite === 'veille') return true
    if (h.activite === 'social') return L[h.cibleLieu]?.type === 'estaminet'
    if (h.activite === 'travail' && h.travail >= 0 && !ESPECES[h.espece].tournee) {
      const l = L[h.travail]
      if (h.lieuPlace !== h.travail || /Nef|quai|entrep|charbon/.test(l.nom ?? '')) return false
      // devant l'atelier, quelques-uns ; les autres sont dedans
      return h.place >= Math.min(8, Math.ceil((l.places ?? 8) / 3))
    }
    if ((h === this.vie.huissier || h === this.vie.vannier) && h.activite === 'aucune') return L[h.cibleLieu >= 0 ? h.cibleLieu : h.logement]?.type === 'bureau'
    return false
  }
  /** la place debout, ramenee devant le mur quand la spirale de la simulation le traverse */
  private place(h: Habitant): [number, number] {
    const n = this.vie.graphe.noeuds[h.noeud], cle = h.noeud * 100000 + Math.round((h.placeX + 8) * 10) * 200 + Math.round((h.placeZ + 8) * 10)
    let p = this.places.get(cle)
    if (!p) {
      const d = Math.hypot(h.placeX, h.placeZ)
      p = [h.placeX, h.placeZ]
      if (d > .3) { const c = this.jeu.monde.collisions.rayon(this.a.set(n.x, n.y + 1, n.z), this.dir.set(h.placeX / d, 0, h.placeZ / d), d + .35); if (c) { const k = Math.max(0, c.distance - .4) / d; p = [h.placeX * k, h.placeZ * k] } }
      this.places.set(cle, p)
    }
    return p
  }
  private cible(a: Figurant, h: Habitant) {
    a.face = NaN
    const fige = h.cadence <= 0 || h.etat === 'gele' || h.etat === 'saisi'
    // vide, il s'arrete et reste la
    if (fige && !a.neuf) { a.cx = a.bx; a.cy = a.by; a.cz = a.bz; a.poids = 0; return }
    // tire sur le trottoir : il y reste tant qu'il ne repart pas
    if (h.range) { if (fige) { a.cx = h.x; a.cy = h.y; a.cz = h.z; a.poids = 0; return } h.range = false }
    const b = h.poste >= 0 && (h.activite === 'file' || h.activite === 'recharge') ? this.bornes[h.poste] : null
    if (b) {
      a.poids = 0; a.cy = h.y
      if (h.activite === 'recharge') { a.cx = b.client.x; a.cz = b.client.z; a.face = b.capClient; return }
      const k = Math.max(0, this.vie.postes[h.poste].file.indexOf(h.id)), n = b.rangs.length, r = b.rangs[Math.min(k, n - 1)]
      a.cx = r.x; a.cz = r.z; a.face = b.capFile
      // la file deborde : elle continue dans le meme axe
      if (k >= n) { const d = (k - n + 1) * .78; a.cx -= Math.sin(b.capFile) * d; a.cz -= Math.cos(b.capFile) * d }
      return
    }
    if (this.vie.circulation.enTrajet(h)) {
      a.poids = 1; a.cx = h.x - Math.cos(h.cap) * a.dec; a.cy = h.y; a.cz = h.z + Math.sin(h.cap) * a.dec
      return
    }
    const n = this.vie.graphe.noeuds[h.noeud], p = this.place(h)
    a.poids = 0; a.cx = n.x + p[0]; a.cy = n.y; a.cz = n.z + p[1]
    if (h.activite === 'social' || h.activite === 'huile') a.face = Math.atan2(-p[0] || .1, -p[1])
    else a.face = hasard(h.id, 8) * 6.283
  }

  // ----- coupure -----
  private basculer(coupure: boolean) {
    this.coupure = coupure
    const E = Object.values(ESPECES)
    // on presse le pas, partout
    if (coupure) { this.vitesses = E.map(e => e.vitesse); for (const e of E) e.vitesse *= REGLAGES.hate; this.rallier(this.acteurs.length) }
    else { this.retablir(); for (const a of this.acteurs) if (a.mode === 'rassemble') a.mode = 'rejoint' }
  }
  /** rend aux especes leur pas ordinaire */
  retablir() { Object.values(ESPECES).forEach((e, i) => { e.vitesse = this.vitesses[i] ?? e.vitesse }); this.vitesses.length = 0 }
  /** envoie au brasero ou au poste le plus proche ceux qui sont dehors */
  private rallier(combien: number) {
    const pris = this.pris
    pris.length = this.refuges.length; pris.fill(0)
    for (const a of this.acteurs) if (a.mode === 'rassemble') pris[a.refuge]++
    for (let j = 0; j < combien; j++) {
      const a = this.acteurs[this.tour = (this.tour + 1) % this.acteurs.length], h = a.h
      if (!h || a.mode === 'recit' || a.mode === 'rassemble' || a.cache || h.cadence <= 0 || h.activite === 'file' || h.activite === 'recharge' || h === this.vie.huissier || h === this.vie.vannier) continue
      // le plus proche qu'on rejoint sans traverser un mur
      let k = -1, d = REGLAGES.refuge
      for (let i = 0; i < this.refuges.length; i++) {
        const r = this.refuges[i], e = Math.hypot(r.x - a.bx, r.z - a.bz) + pris[i] * .6
        if (Math.abs(r.y - a.by) > 2 || pris[i] >= 14 || e >= d) continue
        this.placeRefuge(pris[i], r)
        if (this.voieLibre(a.bx, a.by, a.bz, this.a.x, this.a.z)) { d = e; k = i }
      }
      if (k < 0) continue
      const r = this.refuges[k]
      this.placeRefuge(pris[k]++, r)
      a.mode = 'rassemble'; a.refuge = k; a.gx = this.a.x; a.gy = r.y; a.gz = this.a.z; a.tSol = Math.atan2(r.x - a.gx, r.z - a.gz)
    }
  }
  /** n-ieme place autour d'un refuge, rendue dans this.a */
  private placeRefuge(n: number, r: THREE.Vector3) { const t = n * 2.39996, q = 1 + .28 * Math.sqrt(n * 2); this.a.set(r.x + Math.cos(t) * q, r.y, r.z + Math.sin(t) * q) }
  private voieLibre(x: number, y: number, z: number, vx: number, vz: number) {
    const d = Math.hypot(vx - x, vz - z)
    return d < .2 || !this.jeu.monde.collisions.rayon(this.tmp.set(x, y + 1, z), this.dir.set((vx - x) / d, 0, (vz - z) / d), d)
  }

  // ----- boucle -----
  avancer(dt: number) {
    const J = this.jeu, cam = J.moteur.camera.position, j = J.joueur?.pos ?? cam
    if (dt > 0) { this.jvx = (j.x - this.jx) / dt; this.jvz = (j.z - this.jz) / dt }
    this.jx = j.x; this.jy = j.y; this.jz = j.z; this.image++
    const coupe = J.jour.courant < .5
    if (coupe !== this.coupure) this.basculer(coupe)
    // ceux qui sortent apres la coupure : quelques-uns par image, les rayons coutent
    else if (coupe) this.rallier(4)
    this.voisinage()
    if ((this.image & 31) === 0) this.releve()
    if (dt > 0 && this.rangements.length) this.ranger_(dt)
    const L = REGLAGES.loin * REGLAGES.loin, P = REGLAGES.pres * REGLAGES.pres
    // le champ de la camera, a plat et avec de la marge : hors champ, un corps se met a jour quatre fois moins
    const k = J.moteur.camera, f = this.avant.set(0, 0, -1).applyQuaternion(k.quaternion), c = this.droite.set(1, 0, 0).applyQuaternion(k.quaternion), ouverture = Math.tan(k.fov * Math.PI / 360) * k.aspect * 1.15
    for (let i = 0; i < this.acteurs.length; i++) {
      const a = this.acteurs[i], x = a.pos.x - cam.x, y = a.pos.y - cam.y, z = a.pos.z - cam.z, d2 = x * x + z * z + y * y
      a.dtAcc += dt
      let periode = 8
      if (!a.cache) {
        if (d2 < P) periode = 1
        else {
          const devant = x * f.x + y * f.y + z * f.z, vu = devant > -2 && Math.abs(x * c.x + y * c.y + z * c.z) < Math.max(0, devant) * ouverture + 3
          periode = d2 <= L ? (vu ? 1 : 4) : vu ? 4 : 8
        }
      }
      if (!a.neuf && periode > 1 && (i + this.image) % periode) continue
      // en pause, le retard des corps lointains attend la reprise
      const pas = dt > 0 ? a.dtAcc : 0; if (dt > 0) a.dtAcc = 0
      if (this.enRattrapage && a.h && a.mode !== 'recit') { if (pas > 0 && !a.cache) a.ex.avancer(pas); continue }
      this.mettre(a, pas)
      if (a.lampes.length) this.eclairer(a, d2)
    }
    this.animerBornes()
  }

  // ----- corps gele sur une voie -----
  /** le reparateur vient, serre le corps gele et le tire jusqu'a (x, z), hors de la voie ; false s'il ne vient pas */
  ranger(a: Figurant, x: number, z: number): boolean {
    const M = this.jeu.monde, nom = M.pieces.has('reparateur') && !M.absentes.includes('reparateur') ? 'reparateur' : M.pieces.has('eco_reparateur') ? 'eco_reparateur' : null
    if (!nom || !a.h || a.mode === 'recit' || this.rangements.some(g => g.a === a)) return false
    const dx = x - a.pos.x, dz = z - a.pos.z, d = Math.hypot(dx, dz) || 1
    const r = this.creer(nom, 'Réparateur de fuites', new THREE.Vector3(x + dx / d * 1.5, a.pos.y, z + dz / d * 1.5), Math.atan2(-dx, -dz))
    void r.aller(new THREE.Vector3(a.pos.x + dx / d * .6, a.pos.y, a.pos.z + dz / d * .6), 1.2)
    this.rangements.push({ a, r, x, z, etape: 0, t: 0 })
    return true
  }
  /** abandonne les rangements en cours (sauvegarde reprise) */
  oublierRangements() { for (const g of this.rangements) this.retirer(g.r); this.rangements.length = 0 }
  private ranger_(dt: number) {
    for (let i = this.rangements.length - 1; i >= 0; i--) {
      const g = this.rangements[i], a = g.a, r = g.r, h = a.h!
      const fige = h.cadence <= 0 || h.etat === 'gele' || h.etat === 'saisi'
      g.t += dt
      if (g.etape < 2 && (!fige || a.mode === 'recit' || a.cache)) { g.etape = 2; g.t = 0; r.force = null }
      if (g.etape === 0) { if (!r.but || g.t > 12) { r.rompre(false); g.etape = 1; r.force = 'travail'; r.tForce = Infinity } }
      else if (g.etape === 1) {
        const dx = g.x - a.bx, dz = g.z - a.bz, d = Math.hypot(dx, dz), s = Math.min(d, REGLAGES.traine * dt), ux = d > 1e-6 ? dx / d : 0, uz = d > 1e-6 ? dz / d : 0
        a.bx += ux * s; a.bz += uz * s; h.x = a.bx; h.z = a.bz; h.range = true
        if (d > .01) { r.bx = r.cx = a.bx + ux * .6; r.bz = r.cz = a.bz + uz * .6; r.cap = Math.atan2(-ux, -uz) }
        if (d <= s + 1e-6) { g.etape = 2; g.t = 0; r.force = null; const rx = r.bx - a.bx, rz = r.bz - a.bz, l = Math.hypot(rx, rz) || 1; void r.aller(new THREE.Vector3(r.bx + rx / l * 2, a.by, r.bz + rz / l * 2), 1) }
      } else if (!r.but || g.t > 8) { this.retirer(r); this.rangements.splice(i, 1) }
    }
  }

  private mettre(a: Figurant, dt: number) {
    const h = a.h
    if (h && a.mode !== 'recit') {
      // une sauvegarde reprise pendant un emprunt ne doit pas figer le corps pour toujours
      if (h.tMaj > this.vie.horloge.t + 1e7) { h.tMaj = this.vie.horloge.t; h.immobile = false }
      // decisions etalees : a chaque fois pour qui marche, de loin en loin pour qui reste, tout de suite s'il change d'activite
      const decide = a.neuf || a.act !== h.activite || --a.tic <= 0 || a.poids > 0 || a.mode !== 'suit' || h.range
      if (decide) { a.act = h.activite; if (a.tic <= 0 || a.neuf) a.tic = REGLAGES.reflexion }
      const cache = decide ? this.interieur(h) : a.cache
      if (cache) { if (!a.cache) { a.cache = true; a.ex.visible = false; a.v = 0; a.marche = false; if (a.mode === 'rassemble') a.mode = 'suit' } const n = this.vie.graphe.noeuds[h.noeud]; a.bx = n.x; a.by = n.y; a.bz = n.z; a.pos.set(n.x, n.y, n.z); a.poids = 0; return }
      // il reparait a la porte
      if (a.cache) { a.cache = false; a.ex.visible = true; a.ox = a.oz = 0; a.pos.set(a.bx, a.by, a.bz) }
      if (a.mode === 'rassemble') { a.cx = a.gx; a.cy = a.gy; a.cz = a.gz; a.face = a.tSol; a.poids = 0 } else if (decide) this.cible(a, h)
    }
    if (a.neuf) {
      a.neuf = false; a.bx = a.cx; a.by = a.cy; a.bz = a.cz; a.pos.set(a.bx, a.by, a.bz)
      a.cap = !Number.isNaN(a.face) ? a.face : h ? h.cap : a.cap
      this.animer(a, 0); this.placer(a); return
    }
    if (dt <= 0) { this.placer(a); return }
    // a son poste fixe, rien ne bouge que les cycles
    if (a.fixePoste && !a.but && !a.regard && !a.marche && a.cap === a.capPose) { this.animer(a, dt); return }
    const ax = a.bx, az = a.bz, px = a.pos.x, pz = a.pos.z
    let ecart = 0
    if (a.mode === 'recit') {
      if (a.but) {
        const dx = a.but.x - a.bx, dz = a.but.z - a.bz, d = Math.hypot(dx, dz), s = a.vAller * dt * (h ? Math.max(.35, h.cadence) : 1)
        if (d <= s + .02) { a.bx = a.but.x; a.by = a.but.y; a.bz = a.but.z; a.rompre(true) }
        else { a.bx += dx / d * s; a.bz += dz / d * s; const sol = this.jeu.monde.collisions.sol(a.bx, a.by + .9, a.bz, 2.2); a.by = sol ?? a.by + (a.but.y - a.by) * Math.min(1, s / d) }
      }
      ecart = 0
    } else {
      const dx = a.cx - a.bx, dy = a.cy - a.by, dz = a.cz - a.bz, d = Math.hypot(dx, dz)
      ecart = d
      if (d > (a.mode === 'suit' ? 8 : 40)) { a.bx = a.cx; a.by = a.cy; a.bz = a.cz; a.mode = a.mode === 'rassemble' ? 'rassemble' : 'suit' }
      else {
        const v = (ESPECES as any)[a.espece]?.vitesse ?? .9
        let s = d * Math.min(1, dt * 10)
        // jamais plus vite que son espece ne sait marcher
        s = Math.min(s, Math.max(v, .7) * (a.mode === 'suit' ? 1.6 : REGLAGES.hate * 1.15) * dt)
        if (a.mode !== 'suit') s = Math.min(d, Math.max(s, v * Math.max(.35, h!.cadence) * REGLAGES.hate * dt))
        const k = d > 1e-5 ? s / d : 1
        a.bx += dx * k; a.bz += dz * k; a.by += dy * (d > .05 ? k : Math.min(1, dt * 8))
        if (a.mode === 'rejoint' && d < .3) a.mode = 'suit'
      }
    }
    // pas de cote
    a.px = 0; a.pz = 0; a.presse = false
    if (h && a.mode !== 'recit' && h.cadence > 0 && h.etat !== 'saisi') { this.contourner(a, h, dt); this.ecarter(a, h) }
    const n = Math.hypot(a.px, a.pz), m = Math.hypot(a.ox, a.oz), k = Math.min(1, dt * (n > m ? 5 : 1.6))
    let ox = (a.px - a.ox) * k, oz = (a.pz - a.oz) * k
    // devant une machine qui arrive, on saute
    const o = Math.hypot(ox, oz), max = (a.presse ? 2.8 : 1.3) * dt
    if (o > max) { ox *= max / o; oz *= max / o }
    a.ox += ox; a.oz += oz
    a.pos.set(a.bx + a.ox, a.by, a.bz + a.oz)
    // vitesse vue : c'est elle qui regle les jambes
    const vx = (a.pos.x - px) / dt, vz = (a.pos.z - pz) / dt, inst = Math.min(Math.hypot(vx, vz), 6)
    a.v += (inst - a.v) * Math.min(1, dt * 9)
    a.marche = a.marche ? a.v > .06 : a.v > .12
    // cap
    let veut = NaN
    const bvx = (a.bx - ax) / dt, bvz = (a.bz - az) / dt, bv = Math.hypot(bvx, bvz)
    if (a.marche && bv > .12 && (ecart > .03 || a.mode !== 'suit' || a.poids)) veut = Math.atan2(bvx, bvz)
    else if (a.regard) veut = Math.atan2(a.regard.x - a.pos.x, a.regard.z - a.pos.z)
    else if (h && a.mode !== 'recit') {
      a.reposRegard -= dt
      const rx = this.jx - a.pos.x, rz = this.jz - a.pos.z, r = Math.hypot(rx, rz)
      if (!a.marche && h.cadence > 0 && h.etat !== 'saisi' && h.activite !== 'recharge' && r < REGLAGES.regard && Math.abs(this.jy - a.pos.y) < 1.5 && a.reposRegard <= 0 && this.jvx * rx + this.jvz * rz < -.05) { a.tRegard = 2.6 + hasard(h.id, 9) * 1.5; a.reposRegard = 14 }
      if (a.tRegard > 0) { a.tRegard -= dt; veut = Math.atan2(rx, rz) } else if (!a.marche && h.cadence > 0) veut = a.face
    }
    if (!Number.isNaN(veut)) { const c = (a.marche ? 6 : 2.6) * dt * (h ? Math.max(.4, h.cadence) : 1); a.cap += borne(angle(veut - a.cap), -c, c) }
    this.animer(a, dt); this.placer(a)
  }

  private animer(a: Figurant, dt: number) {
    const h = a.h, ex = a.ex, clips = a.pose.piece.clips
    if (a.tForce > 0 && (a.tForce -= dt) <= 0) a.force = null
    const vide = !!h && a.mode !== 'recit' && (h.cadence <= 0 || h.etat === 'gele' || h.etat === 'saisi')
    let veut: string, cadence = 1
    if (a.marche && !vide) veut = 'marche'
    else if (a.force) veut = a.force
    else if (!h || a.mode === 'recit') veut = 'repos'
    else {
      cadence = h.cadence
      const froid = h.cadence < .7 || ((this.jeu.jour.heure < 6.5 || this.jeu.jour.heure > 21 || a.mode === 'rassemble') && hasard(h.id, 10) < .45)
      if (vide) { veut = 'froid'; cadence = 0 }
      else if (a.tRegard > 0) veut = 'repos'
      else if (a.mode === 'rassemble') veut = froid ? 'froid' : 'repos'
      else switch (h.activite) {
        case 'travail': case 'secours': veut = 'travail'; break
        case 'recharge': veut = 'recharge'; break
        // on parle par tours, pas tous ensemble
        case 'social': case 'huile': veut = (this.jeu.temps * .14 + hasard(h.id, 11)) % 1 < .35 ? 'parle' : 'repos'; break
        default: veut = froid ? 'froid' : 'repos'
      }
    }
    // le cycle n'est cherche dans la piece que lorsque l'envie change
    if (veut !== a.voulu) {
      a.voulu = veut
      const joue = clips.some(k => k.nom === veut) ? veut : clips.some(k => k.nom === 'repos') ? 'repos' : ''
      if (joue && joue !== a.cycle) { ex.jouer(joue, a.cycle ? .3 : 0); a.cycle = joue }
    }
    veut = a.cycle
    if (h) ex.charge = h.corps.vapeur > 0 ? borne(h.corps.vapeur / (ESPECES[h.espece].gabarit.capaciteVapeur || 1), 0, 1) : 0
    let k = 1
    // la jambe parcourt « avance » metres par cycle : le pied ne glisse pas
    if (veut === 'marche' && ex.a) { cadence = 1; k = ex.a.avance ? a.v * ex.a.duree / (ex.a.avance * a.taille) : 1 }
    ex.cadence = cadence
    ex.avancer(dt, k)
  }
  private placer(a: Figurant) {
    a.capPose = a.cap
    a.ex.placer(a.pos.x, a.pos.y, a.pos.z, a.cap, a.taille)
    const p = a.pose.p; p.x = a.pos.x; p.y = a.pos.y; p.z = a.pos.z; p.l = a.cap * 180 / Math.PI
  }
  private eclairer(a: Figurant, d2: number) {
    const h = a.h, allume = !a.cache && d2 < REGLAGES.lampes * REGLAGES.lampes && (!h || h.cadence > 0)
    for (let i = 0; i < a.lampes.length; i++) {
      const s = a.lampes[i], l = a.pose.piece.lampes[i]
      s.niveau = allume ? 1 : 0
      if (!allume) continue
      a.ex.transformer(l.pos, l.os, s.pos)
      if (s.dir) { const q = this.q; for (let k = 0; k < 3; k++) q[k] = l.pos[k] + l.dir[k]; a.ex.transformer(q, l.os, this.dir); s.dir.subVectors(this.dir, s.pos).normalize() }
    }
  }

  // ----- voisins et dangers -----
  /** grille des corps proches du joueur, pour que deux corps ne s'enfoncent pas l'un dans l'autre */
  private voisinage() {
    this.tete.fill(-1)
    const P = this.proches; P.length = 0
    for (const a of this.acteurs) {
      if (a.cache || Math.abs(a.pos.x - this.jx) > 34 || Math.abs(a.pos.z - this.jz) > 34) continue
      const k = this.caseDe(Math.floor(a.pos.x), Math.floor(a.pos.z))
      this.lien[P.length] = this.tete[k]; this.tete[k] = P.length; P.push(a)
    }
  }
  private caseDe(x: number, z: number) { return (Math.imul(x, 73) ^ Math.imul(z, 179)) & 1023 }
  private ecarter(a: Figurant, h: Habitant) {
    const x = a.bx, z = a.bz, y = a.by, cote = a.dec >= 0 ? 1 : -1
    if (a.detour) { a.px += Math.cos(h.cap) * a.detour; a.pz -= Math.sin(h.cap) * a.detour }
    // le joueur
    let dx = x - this.jx, dz = z - this.jz, d = Math.hypot(dx, dz)
    if (d < REGLAGES.joueur && Math.abs(y - this.jy) < 1.5 && h.activite !== 'recharge') this.pousser(a, dx, dz, d, REGLAGES.joueur - d, cote)
    // l'Huissier
    const u = this.huissier
    if (u && u !== a && !u.cache) { dx = x - u.pos.x; dz = z - u.pos.z; d = Math.hypot(dx, dz); if (d < REGLAGES.huissier && Math.abs(y - u.pos.y) < 1.5 && h.activite !== 'recharge') this.pousser(a, dx, dz, d, (REGLAGES.huissier - d) * .7, cote) }
    // ce qui roule
    for (const o of this.obstacles) { dx = x - o.x; dz = z - o.z; d = Math.hypot(dx, dz); if (d < o.r && Math.abs(y - o.y) < 2) this.pousser(a, dx, dz, d, o.r - d, cote) }
    const V = this.jeu.services.trafic?.vehicules
    if (V) for (let i = 0; i < V.length; i++) {
      const v = V[i], q = v.pos
      if (Math.abs(y - q.y) > 2.5 || Math.abs(x - q.x) + Math.abs(z - q.z) > 30) continue
      const m = v.pose?.ex?.m, pc = v.pose?.piece
      let fx = m ? m[2] : 0, fz = m ? m[10] : 1
      const f = Math.hypot(fx, fz) || 1; fx /= f; fz /= f
      const long = pc ? (pc.max[2] - pc.min[2]) / 2 : 3, large = pc ? (pc.max[0] - pc.min[0]) / 2 : 1.2, av = (x - q.x) * fx + (z - q.z) * fz, lat = (x - q.x) * fz - (z - q.z) * fx, marge = long + .8 + Math.abs(v.vitesse) * 2.2, w = large + .8
      if (Math.abs(av) < marge && Math.abs(lat) < w) { const s = (lat || cote) > 0 ? 1 : -1, e = w - Math.abs(lat); a.px += fz * s * e; a.pz -= fx * s * e; a.presse = true }
    }
    // les voisins
    const cx = Math.floor(a.pos.x), cz = Math.floor(a.pos.z)
    for (let i = -1; i <= 1; i++) for (let k = -1; k <= 1; k++) for (let n = this.tete[this.caseDe(cx + i, cz + k)]; n >= 0; n = this.lien[n]) {
      const b = this.proches[n]
      if (b === a || Math.abs(y - b.by) > 1) continue
      dx = x - b.bx; dz = z - b.bz; d = Math.hypot(dx, dz)
      // celui qui marche s'ecarte plus tot, et de cote : reculer ne fait passer personne
      const large = a.marche ? REGLAGES.croisement : REGLAGES.voisin
      if (d >= large) continue
      const s = a.id > b.id ? 1 : -1
      if (a.marche) {
        // de front, chacun prend sa droite ; de compagnie, le matricule tranche
        const fx = Math.sin(a.cap), fz = Math.cos(a.cap), lat = dx * fz - dz * fx, e = (large - d) * .6
        const c = Math.abs(lat) > .06 ? Math.sign(lat) : fx * Math.sin(b.cap) + fz * Math.cos(b.cap) > 0 ? s : 1
        a.px += fz * c * e; a.pz -= fx * c * e
      } else { const e = (large - d) * .5; a.px += (d > .02 ? dx / d : s) * e; a.pz += (d > .02 ? dz / d : 0) * e }
    }
    const t = Math.hypot(a.px, a.pz)
    const m2 = a.presse ? 2.3 : 1.6
    if (t > m2) { a.px *= m2 / t; a.pz *= m2 / t }
  }
  /** le plan des rues traverse des abris, des tas, des kiosques : on regarde devant soi et on passe a cote */
  private contourner(a: Figurant, h: Habitant, dt: number) {
    if (!a.poids || a.mode !== 'suit') { a.detour = 0; return }
    if ((a.tVue -= dt) > 0 || Math.abs(a.bx - this.jx) + Math.abs(a.bz - this.jz) > 55) return
    a.tVue = .22 + .06 * hasard(a.id, 12)
    if (this.passe(a, h.cap, 0)) a.detour = 0
    else if (!a.detour || !this.passe(a, h.cap, a.detour)) for (const e of DETOURS) if (this.passe(a, h.cap, e * (a.dec >= 0 ? 1 : -1))) { a.detour = e * (a.dec >= 0 ? 1 : -1); break }
  }
  /** vrai si l'on peut rejoindre la file decalee de e metres et la suivre sur un pas et demi */
  private passe(a: Figurant, cap: number, e: number) {
    const C = this.jeu.monde.collisions, fx = Math.sin(cap), fz = Math.cos(cap), x = a.bx + fz * e, z = a.bz - fx * e, o = this.a, dx = x - a.pos.x, dz = z - a.pos.z, d = Math.hypot(dx, dz), y = a.by + .5
    if (d > .12 && C.rayon(o.set(a.pos.x, y, a.pos.z), this.dir.set(dx / d, 0, dz / d), d + .15)) return false
    return !C.rayon(o.set(x - fx * .15, y, z - fz * .15), this.dir.set(fx, 0, fz), 1.35)
  }

  /** pousse sur le cote du trajet plutot qu'en arriere */
  private pousser(a: Figurant, dx: number, dz: number, d: number, e: number, cote: number) {
    if (a.marche) { const fx = Math.sin(a.cap), fz = Math.cos(a.cap), lat = dx * fz - dz * fx, s = Math.abs(lat) > .05 ? Math.sign(lat) : cote; a.px += fz * s * e; a.pz -= fx * s * e }
    else if (d > .02) { a.px += dx / d * e; a.pz += dz / d * e } else a.px += cote * e
  }

  /** la borne travaille tant qu'un habitant est servi, sauf si le joueur s'en sert */
  private animerBornes() {
    for (let i = 0; i < this.bornes.length; i++) {
      const b = this.bornes[i]
      if (!b) continue
      const veut = this.vie.postes[i].client >= 0 && !this.coupure && Math.hypot(b.client.x - this.jx, b.client.z - this.jz) > 3
      if (veut === b.anime) continue
      const c = b.pose.ex.a?.nom
      if (veut && c === 'repos') { b.pose.ex.jouer('travail', .5); b.anime = true }
      else if (!veut) { if (c === 'travail') b.pose.ex.jouer('repos', .8); b.anime = false }
    }
  }
}
