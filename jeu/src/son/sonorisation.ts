// Sonorisation : branche la banque de sons sur le monde. Les yeux fermes, on sait ou l'on est.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Messages } from '../noyau/bus'
import type { Acteur, Sonorisation, Trafic } from '../noyau/services'
import type { Jet, Pose } from '../monde/chargeur'
import { plan } from '../monde/chargeur'
import { point } from '../monde/plan.ts'
import { formeDe } from '../interface/tole'
import { Son, VOIX, NOMS_SONS, decouper, activite, hauteurSireneStrate } from './index'
import type { Lieu, NomSon, NomVoix, OptionsSon, Poignee } from './index'

export const REGLAGES = {
  /** habitants sonores et portee de selection (m) */ habitants: 8, ecouteHabitants: 14,
  /** tics d'habitants en boucle (6 quand le courant est coupe) */ tics: 3,
  /** boucles de machines fixes les plus audibles */ machines: 12,
  /** vehicules sonores */ vehicules: 6,
  /** rayons par image : interieur et occlusion */ rayons: 6,
  /** souffles de jets rythmes par seconde, les plus proches d'abord */ jets: 3,
  /** part de l'occlusion gardee pour les machines : grilles, events et portes laissent passer */ murs: .65,
  /** K-C01 */ poidsJoueur: 145,
  /** secondes de descente de la dynamo */ descente: 3,
  /** secondes de silence serre avant que l'ambiance revienne a moitie */ silence: 15,
}

const CONNUS = new Set<string>(NOMS_SONS)
const borne = (x: number, a = 0, b = 1) => x < a ? a : x > b ? b : x
const hache = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0 }

/** une boucle qui monte et descend sans claquer */
class Boucle {
  h: Poignee | null = null; gain = 0; veut = false; vol = 1; occl = 0; montee = .8; descente = .6
  private envoye = -1; private occEnvoye = 0
  constructor(public nom: NomSon, public o: OptionsSon = {}, public pos: THREE.Vector3 | null = null) { }
  avancer(dt: number) {
    if (this.veut && !this.h) { this.h = Son.boucle(this.nom, { ...this.o, position: this.pos ?? undefined, volume: 0, occlusion: this.occl }); this.envoye = 0; this.occEnvoye = this.occl; this.gain = 0 }
    if (!this.h) return
    this.gain = borne(this.gain + (this.veut ? dt / this.montee : -dt / this.descente))
    const v = this.vol * this.gain
    if (Math.abs(v - this.envoye) > .015 || (v === 0) !== (this.envoye === 0)) { this.h.volume(v); this.envoye = v }
    if (Math.abs(this.occl - this.occEnvoye) > .05) { this.h.occlusion(this.occl); this.occEnvoye = this.occl }
    if (!this.veut && this.gain <= 0) this.couper()
  }
  regler(cadence?: number, intensite?: number, hauteur?: number) {
    const o = this.o; if (cadence !== undefined) o.cadence = cadence; if (intensite !== undefined) o.intensite = intensite; if (hauteur !== undefined) o.hauteur = hauteur
    this.h?.regler({ ...(cadence !== undefined && { cadence }), ...(intensite !== undefined && { intensite }), ...(hauteur !== undefined && { hauteur }) })
  }
  couper() { this.h?.arreter(.1); this.h = null; this.gain = 0 }
}

// ----- les machines fixes, choisies par nom de piece -----
/** l : position dans le repere de la piece (+z = sa facade, l'interieur est en -z). reseau : tombe avec le courant. quart : ralentit la nuit */
interface Def { son: NomSon; l: [number, number, number]; portee: number; vol?: number; cad?: number; int?: number; h?: number; reseau?: boolean; quart?: boolean }
const d = (son: NomSon, l: [number, number, number], portee: number, x: Partial<Def> = {}): Def => ({ son, l, portee, reseau: true, ...x })
const MACHINES: Record<string, Def[]> = {
  // les trois marteaux, le foyer au charbon
  forge: [d('marteau_lourd', [-6, 1.2, -5], 11, { cad: .8, quart: true, vol: 1.5 }), d('pilon', [0, 1, -9], 16, { cad: .34, vol: 1.1 }), d('marteau_leger', [6, 1.1, -4], 8, { cad: 1.7, quart: true, vol: 1.4 }), d('foyer', [8, 1, -13], 3, { reseau: false })],
  enclume: [d('marteau_leger', [0, 1, 0], 3, { cad: 1.4, vol: .7, quart: true })],
  etabli: [d('rivetage', [0, 1, 0], 3, { cad: .3, vol: .7, quart: true })],
  dynamo: [d('dynamo', [-4, 2, -7], 8, { cad: 1 }), d('dynamo', [4, 2, -7], 8, { cad: 1, h: .94 }), d('arc_electrique', [0, 3, -5], 3, { vol: .5 })],
  coulerie: [d('foyer', [0, 1, -9], 4, { reseau: false }), d('jet_vapeur', [6, 2, -6], 3, { int: .4, vol: .5 }), d('choc_tole', [-6, 1, -8], 4, { cad: .25, quart: true })],
  magasin_pieces: [d('tube_pneumatique', [2, 3, -4], 3, { cad: .12 }), d('tampon', [-2, 1.2, -3], 2, { cad: .1, quart: true })],
  guichet: [d('tampon', [0, 1.3, -3], 2.5, { cad: .2, quart: true, reseau: false }), d('guichet', [3, 1.2, -2], 2.5, { cad: .1, quart: true, reseau: false })],
  ecole_cames: [d('engrenage', [0, 2, -5], 3, { cad: 22, int: .5 })],
  greffeur: [d('cliquet', [0, 1.2, -3], 2, { cad: .7, quart: true, reseau: false }), d('dent', [2, 1.1, -3], 1.5, { cad: 5, vol: .5, quart: true })],
  depot_tram: [d('choc_tuyau', [0, 1, -6], 4, { cad: .35, quart: true, reseau: false }), d('treuil', [4, 3, -8], 4, { cad: 3, int: .4 })],
  depot_charbon: [d('pelletage', [0, 1, -3], 4, { cad: .42, quart: true, reseau: false })],
  taverne: [d('foule', [0, 1.5, -7], 3, { cad: 5, int: .35, vol: .6, reseau: false }), d('goutte', [2, 1.2, -5], 1.5, { cad: 1.5, reseau: false })],
  bains: [d('jet_vapeur', [0, 3, -4], 3, { int: .3, vol: .5 })],
  poste_vannes: [d('fuite', [0, 1.5, -1], 2.5, { vol: .7 })],
  presses_atelier: [d('piston', [0, 2, -8], 8, { cad: 1.7, int: .6 }), d('marteau_leger', [6, 1, -6], 4, { cad: 2.2, quart: true }), d('engrenage', [-6, 2, -6], 3, { cad: 40 })],
  entrepot_quai: [d('treuil', [0, 4, -1], 4, { cad: 4, int: .5, vol: .7 })],
  grue_quai: [d('treuil', [0, 7, 0], 6, { cad: 5, int: .7 })],
  fontaine_a_huile: [d('goutte', [0, 1, 0], 2, { cad: 5, reseau: false }), d('fuite', [0, .8, 0], 1.2, { vol: .35, h: .55, reseau: false })],
  // balancier a ressort : il bat meme sans courant
  horloge_publique: [d('echappement', [0, 4, 0], 3, { cad: 1, h: .42, reseau: false })],
  brasero: [d('foyer', [0, .8, 0], 1.6, { vol: .7, int: .45, reseau: false })],
  poste_commun: [d('engrenage', [0, 1.8, 0], 1.2, { cad: 9, int: .4, vol: .45 })],
  poste_mathurine: [d('engrenage', [0, 1.8, 0], 1.6, { cad: 12, int: .5, vol: .55 }), d('arc_electrique', [.5, .7, .3], 1, { vol: .2 })],
  pont_canal: [d('goutte', [0, -1, 4], 3, { cad: 3, reseau: false })],
  nef_coque: [d('conduites', [0, 9, -22], 10, { int: .8, vol: .8 })],
}
interface Machine { def: Def; b: Boucle; rayon: number; retard: number; note: number }

// ----- les habitants -----
const POIDS: Record<string, number> = { chauffeur: 170, soutier: 130, porteur: 250, ajusteur: 100, coursier: 90, veilleur: 190, grand_corps: 260, huissier: 200, vannier: 220, grosse_tete: 70, soixante_deux: 60, commun: 145, demi_corps: 80, chimere: 180 }
const VOIX_ESPECE: Record<string, NomVoix> = { chauffeur: 'chauffeur', soutier: 'chauffeur', tisonne: 'chauffeur', porteur: 'jarre', grand_corps: 'colosse', coursier: 'coursier', veilleur: 'veilleur', huissier: 'huissier', soixante_deux: 'enfant', grosse_tete: 'enfant', vannier: 'porte', crieur: 'crieur', commun: 'jarre', ajusteur: 'porte', eulalie: 'jarre', octavie: 'porte' }
const AU_HASARD: NomVoix[] = ['jarre', 'chauffeur', 'porte', 'coursier', 'veilleur', 'postier']
/** voix simultanees admises pour un meme son (les pas de la foule et les cloches de tram se marchaient dessus) */
export const PLAFONDS: Record<string, number> = { cloche_tram: 2, choc_tole: 3, choc_grille: 3, choc_tuyau: 3, soupape: 2, pas_pave: 4, pas_tole: 4, pas_grille: 4, pas_escalier: 4, defaut: 6 }
/** la voix vient du recit, sinon de l'espece de celui qui parle, sinon de son nom (toujours la meme) */
export function voixDe(qui: string, voix?: string, espece?: string): NomVoix {
  if (voix && voix in VOIX) return voix as NomVoix
  if (/huissier/i.test(qui)) return 'huissier'
  if (/postier/i.test(qui)) return 'postier'
  if (/crieur/i.test(qui)) return 'crieur'
  if (/soixante|petite/i.test(qui)) return 'enfant'
  return (espece && VOIX_ESPECE[espece]) || AU_HASARD[hache(qui) % AU_HASARD.length]
}
interface Voisin { x: number; z: number; foulees: number; acc: number; v: number; souffle: number; outil: number; occl: number; vu: number; tic: Boucle | null; tete: THREE.Vector3; hauteur: number }

// ----- les vehicules -----
type Vehicule = Trafic['vehicules'][number]
interface Roulant { boucles: Boucle[]; acc: number; vu: number; cor: number; tete: THREE.Vector3; occl: number }
const MOTEURS: Record<string, { son: NomSon; portee: number; vol: number; h: number; y: number; cad: (v: number) => number; joint?: [NomSon, number, number] }> = {
  tramway: { son: 'engrenage', portee: 4, vol: .7, h: .7, y: .4, cad: v => 8 + v * 20, joint: ['choc_grille', 5, .35] },
  convoi_locomotive: { son: 'piston', portee: 9, vol: .9, h: .85, y: 1.6, cad: v => .5 + v * 2.6, joint: ['choc_tole', 6, .3] },
  convoi_wagon: { son: 'bielle', portee: 3, vol: .45, h: .7, y: .5, cad: v => .2 + v * 1.2, joint: ['choc_tole', 6, .35] },
  fiacre: { son: 'piston', portee: 3, vol: .45, h: 1.7, y: .8, cad: v => .8 + v * 2.4, joint: ['crampons', 1.2, .5] },
  porteur: { son: 'verin', portee: 3, vol: .4, h: .7, y: 1, cad: v => .2 + v * .6, joint: ['pas_pave', .8, .8] },
  fourgon_de_refonte: { son: 'piston', portee: 7, vol: .8, h: .65, y: 1.2, cad: v => .7 + v * 1.8, joint: ['choc_tole', 5, .4] },
  rame_aerienne: { son: 'bielle', portee: 9, vol: .8, h: .9, y: -1, cad: v => .3 + v * .55, joint: ['choc_tuyau', 6, .6] },
  peniche: { son: 'piston', portee: 9, vol: .7, h: .55, y: 1.5, cad: v => .6 + v * .8 },
  aerostat: { son: 'piston', portee: 9, vol: .4, h: 1.35, y: -9, cad: v => 3 + v },
  // les dix rouleurs de la voirie : petits et aigus, ou lourds et lents, on les reconnait sans les voir
  porteuse_de_vapeur: { son: 'piston', portee: 5, vol: .6, h: .75, y: 1, cad: v => .8 + v * 1.6, joint: ['choc_grille', 3, .25] },
  triporteur: { son: 'engrenage', portee: 2, vol: .35, h: 1.5, y: .5, cad: v => 6 + v * 14, joint: ['crampons', 1, .3] },
  citerne: { son: 'bielle', portee: 4, vol: .5, h: .6, y: 1, cad: v => .4 + v * 1.4, joint: ['choc_tuyau', 5, .3] },
  chevre_a_vapeur: { son: 'piston', portee: 5, vol: .55, h: 1.15, y: 1.5, cad: v => 1 + v * 2 },
  colmateuse: { son: 'verin', portee: 4, vol: .5, h: .55, y: .8, cad: v => .3 + v * .5, joint: ['tampon', 3, .35] },
  roue_de_pli: { son: 'engrenage', portee: 1.8, vol: .3, h: 1.9, y: .6, cad: v => 10 + v * 18 },
  dameur: { son: 'pilon', portee: 6, vol: .5, h: 1.2, y: .4, cad: v => .5 + v * .7 },
  porte_corps: { son: 'verin', portee: 3, vol: .35, h: .5, y: 1, cad: v => .25 + v * .5, joint: ['pas_pave', .9, .5] },
  draisine: { son: 'bielle', portee: 3, vol: .4, h: 1.4, y: .5, cad: v => 1 + v * 1.5, joint: ['choc_grille', 4, .3] },
  berline: { son: 'engrenage', portee: 3, vol: .4, h: .45, y: .5, cad: v => 4 + v * 8, joint: ['choc_tole', 3, .25] },
}
/** seuls les essieux sur rail claquent deux fois par joint */
const DEUX_COUPS = new Set(['tramway', 'convoi_locomotive', 'convoi_wagon', 'fourgon_de_refonte', 'rame_aerienne', 'draisine', 'berline'])
/** pour les essais : les pieces qui ont un moteur */
export const PIECES_SONORES = Object.keys(MOTEURS)

interface Vapeur { jet: Jet; k: number; par: number; force: number; occl: number; d: number }

export class Sonorisateur implements Sonorisation {
  private vol = .9; private t = 0; private rayons = 0; private tour = 0
  private cam = new THREE.Vector3(); private av = new THREE.Vector3(); private haut = new THREE.Vector3(); private camPrec = new THREE.Vector3(1e9, 0, 0); private avPrec = new THREE.Vector3()
  private moi = new THREE.Vector3(); private tmp = new THREE.Vector3(); private tmp2 = new THREE.Vector3(); private dir = new THREE.Vector3()
  // lieu
  private ciel = [0, 0, 0, 0, 0]; private iRayon = 0; interieur = 0; densite = .4; private lieu: Lieu | null = null; private tAmbiance = 0; private tDensite = 0; sol = 'pave'
  // courant
  coupe: boolean | null = null; private tc = 999; reseau = 1; private volAmb = 1; private volAmbEnvoye = -1; private bourdon = new Boucle('dynamo', { cadence: 1, priorite: 7 })
  private pause = false
  private tPerche = 6; private machines: Machine[] | null = null; private actives: Machine[] = []; private tMachines = 0; private batiments: { m: number[]; l: number; h: number; p: number }[] = []; private montees: Pose[] = []; private passerelles: Pose[] = []; private purges: Pose[] = []
  private cable = new Boucle('engrenage', { cadence: 90, intensite: .35, hauteur: .55, portee: 2.5 }, new THREE.Vector3())
  // le tic du joueur ne se fait jamais voler sa voix : pour le couvrir, il faut une cause
  private tic = new Boucle('echappement', { portee: .7, priorite: 8 }, new THREE.Vector3()); private tPompe = 0; private tCouronne = 2; private yPas = 0; private solPas = 'pave'
  private voisins = new Map<Acteur, Voisin>(); private choisis: Acteur[] = []; private tVoisins = 0
  private roulants = new Map<object, Roulant>(); private tVehicules = 0; private proches: Vehicule[] = []
  private jetons = 0; private vapeurs = new Map<Jet, Vapeur>(); private fuites = new Map<Jet, Boucle>(); private tVapeurs = 0
  private heure = -1; private cloches = 0; private tCloche = 0; private tSirene = -99; private tSiffle = -99; private horloge: THREE.Vector3 | null = null
  private drone: Boucle[] = []; private sequence = false; private tDrone = 0
  private paroles = new Map<string, number>(); private derniereDette = -9
  private attentes: { a: number; f: () => void }[] = []
  private suivi: Boucle[] = []
  private tenus = new Map<string, { h: Poignee; d: number }[]>()

  constructor(private jeu: Jeu) { }

  /** un son bref sous plafond : plein, le plus lointain (a egalite le plus ancien) cede sa place, sinon le nouveau se tait */
  private emettre(nom: NomSon, o: OptionsSon) {
    const p = o.position as { x?: number; y?: number; z?: number } | undefined, d = p && p.x !== undefined ? this.cam.distanceTo(p as THREE.Vector3) : 0
    let L = this.tenus.get(nom); if (!L) this.tenus.set(nom, L = [])
    for (let i = L.length - 1; i >= 0; i--) if (!L[i].h.actif) L.splice(i, 1)
    if (L.length >= (PLAFONDS[nom] ?? PLAFONDS.defaut)) {
      let k = 0; for (let i = 1; i < L.length; i++) if (L[i].d > L[k].d) k = i
      if (d > L[k].d) return
      L[k].h.arreter(.05); L.splice(k, 1)
    }
    const h = Son.jouer(nom, o); if (h.actif) L.push({ h, d })
  }
  /** pour les essais : voix brèves tenues par nom */
  comptes() { const o: Record<string, number> = {}; for (const [n, L] of this.tenus) { const k = L.filter(x => x.h.actif).length; if (k) o[n] = k } return o }

  // ----- service -----
  demarrer(contexte?: BaseAudioContext): Promise<void> {
    if (contexte) { Son.arreter(); this.oublier() }
    return Son.demarrer(contexte ? { contexte: contexte as AudioContext } : {}).then(() => Son.volume(this.vol * .9))
  }
  volume(v: number) { this.vol = borne(v); Son.volume(this.vol * .9) }
  jouer(nom: string, p?: THREE.Vector3 | null, volume = 1) {
    if (!Son.pret || !CONNUS.has(nom) || !Number.isFinite(volume) || (p && !Number.isFinite(p.x + p.y + p.z))) return
    // le recit et le monde sonnent la meme releve : son sifflet tient lieu de celui de l'Etage de Cendre
    if (nom === 'sirene_equipe') { if (this.t - this.tSirene < 12) return; this.tSiffle = this.t }
    this.emettre(nom as NomSon, { volume, ...(p && { position: p, occlusion: this.occlusion(p) }) })
  }
  /** tout ce qui tenait un son est a refaire (nouveau contexte) */
  private oublier() {
    this.machines = null; this.actives.length = 0; this.voisins.clear(); this.choisis.length = 0; this.roulants.clear(); this.proches.length = 0; this.vapeurs.clear(); this.fuites.clear(); this.drone.length = 0; this.attentes.length = 0; this.tenus.clear()
    for (const b of [this.bourdon, this.cable, this.tic]) b.couper()
    this.coupe = null; this.lieu = null; this.volAmbEnvoye = -1; this.camPrec.set(1e9, 0, 0); this.tMachines = this.tVoisins = this.tVehicules = this.tVapeurs = this.tAmbiance = 0; this.heure = -1
  }

  // ----- rayons -----
  /** 0 a decouvert, .8 derriere un mur ; -1 : plus de rayon cette image */
  private viser(p: { x: number; y: number; z: number }): number {
    const c = this.jeu.monde.collisions; if (!c) return 0
    this.dir.set(p.x - this.cam.x, p.y - this.cam.y, p.z - this.cam.z); const L = this.dir.length(); if (L < 1.5) return 0
    if (this.rayons <= 0) return -1
    this.rayons--; this.dir.divideScalar(L)
    const h = c.rayon(this.cam, this.dir, L - .7); return !h ? 0 : h.distance > L - 2 ? .35 : .8
  }
  private occlusion(p: { x: number; y: number; z: number }) { return Math.max(0, this.viser(p)) }

  // ----- messages -----
  parole(m: Messages['parole']) {
    const F = this.jeu.services.foule, a = F?.acteurs.find(x => x.nom === m.qui), voix = voixDe(m.qui, m.voix, a?.espece)
    const duree = decouper(m.texte, VOIX[voix]).duree
    // le sous-titre tient au moins aussi longtemps que la voix
    m.duree = Math.max(m.duree ?? 1.4 + m.texte.length * .06, duree + .4)
    const cle = m.qui + m.texte, avant = this.paroles.get(cle)
    if (avant !== undefined && this.t - avant < 1) return
    this.paroles.set(cle, this.t); if (this.paroles.size > 32) this.paroles.delete(this.paroles.keys().next().value!)
    if (!Son.pret) return
    const p = m.pos; if (p && this.cam.distanceTo(this.tmp.set(p.x, p.y, p.z)) > 36) return
    Son.parler(m.texte, voix, p, { occlusion: p ? this.occlusion(p) * .7 : 0, ...(a?.espece === 'porteur' && { hauteur: .85 }) })
  }
  /** chaque variation a son poincon : rond (vapeur), carre (courant), fente (le reste) ; une frappe si l'on gagne */
  dette(m: Messages['dette']) {
    if (!Son.pret || !m.montant) return
    const retard = Math.max(0, this.derniereDette + .22 - this.t); if (retard > 1) return
    this.derniereDette = this.t + retard
    const j = (nom: NomSon, hauteur: number, volume: number, dt = 0) => this.son(retard + dt, nom, { hauteur, volume })
    if (m.montant < 0) { j('rivet', 1.5, .7); j('tic', .7, 1.4, .08); return }
    const f = formeDe(m.motif)
    if (f === 'rond') { j('tampon', 1.3, .7); j('jet_vapeur_bref', 2.4, .18, .06) }
    else if (f === 'carre') { j('tampon', .78, .75); j('arc_bref', 1.3, .22, .05) }
    else { j('guichet', 1.1, .65); j('cliquet', .8, .6, .1) }
  }
  sequenceDite(m: Messages['sequence']) { this.sequence = m.debut }
  /** un son differe n'est cree qu'a son heure : le moteur ne compte que les voix commencees (48 au plus) */
  private son(dans: number, nom: NomSon, o: OptionsSon) { if (dans <= 0) this.emettre(nom, o); else this.attentes.push({ a: this.t + dans, f: () => this.emettre(nom, o) }) }

  // ----- le pas du joueur : son poids, et la matiere sous ses pieds -----
  matiere(x: number, y: number, z: number): 'pave' | 'tole' | 'grille' | 'escalier' {
    for (const p of this.purges) if (Math.abs(x - p.p.x) < .8 && Math.abs(z - p.p.z) < .8 && Math.abs(y - p.p.y) < .6) return 'grille'
    for (const p of this.montees) { const c = p.m, dx = x - p.p.x, dz = z - p.p.z, lz = c[2] * dx + c[0] * dz; if (y > .5 && y < 24.6 && Math.abs(c[0] * dx - c[2] * dz) < 12 && lz < 1 && lz > -26) return 'escalier' }
    if (y > 24) { for (const p of this.passerelles) { const g = plan.gabarits[p.p.p]?.dims ?? [13, 2, 3], c = p.m, dx = x - p.p.x, dz = z - p.p.z; if (Math.abs(c[0] * dx - c[2] * dz) < g[0] / 2 && Math.abs(c[2] * dx + c[0] * dz) < g[2] / 2) return 'grille' } return 'tole' }
    if (this.dansNef(x, y, z)) return Math.abs(x) > 2.2 ? 'grille' : 'tole'
    if (y > 1 || this.dedans(x, y, z)) return 'tole'
    return 'pave'
  }
  private dansNef(x: number, y: number, z: number) { return Math.abs(x) < 16 && z < -52.8 && z > -98 && y < 40 }
  private dedans(x: number, y: number, z: number) {
    for (const b of this.batiments) { const dx = x - b.m[3], dz = z - b.m[11], lx = b.m[0] * dx - b.m[2] * dz, lz = b.m[2] * dx + b.m[0] * dz, ly = y - b.m[7]; if (Math.abs(lx) < b.l / 2 && lz < -.2 && lz > -b.p && ly > -.5 && ly < b.h) return true }
    return false
  }
  pas(course: boolean) {
    if (!Son.pret) return
    const j = this.jeu.joueur, p = j.pos, monte = Math.abs(p.y - this.yPas); this.yPas = p.y
    const s = monte > .12 && monte < 1 ? 'escalier' : this.matiere(p.x, p.y, p.z); this.sol = this.solPas = s
    const droit = j.pas % 2 === 1, force = (course ? 1.2 : .9) * borne(.55 + j.vitesse / j.course, .6, 1.1)
    this.tmp.set(p.x + Math.cos(j.cap) * (droit ? -.14 : .14), p.y + .05, p.z - Math.sin(j.cap) * (droit ? -.14 : .14))
    // talon droit de laiton : CLAC clair ; sabot gauche de fer : CLONK grave (ART-SON-SIGN-03 et 04)
    Son.jouer(('pas_' + s) as NomSon, { position: this.tmp, poids: REGLAGES.poidsJoueur, hauteur: droit ? 1.1 : .82, volume: force, portee: 3.2, priorite: 7 })
    if (s === 'pave' || droit) Son.jouer('crampons', { position: this.tmp, hauteur: droit ? 1.1 : .75, volume: force * (droit ? .55 : .35), portee: 3 })
  }

  // ----- boucle -----
  avancer(dt: number) {
    if (!Son.pret) return
    const J = this.jeu
    if (J.pause !== this.pause) { this.pause = J.pause; Son.volumeEffets(J.pause ? .12 : 1); this.volAmbEnvoye = -1; if (J.pause) Son.volumeAmbiance(.3) }
    const cam = J.moteur.camera
    this.cam.copy(cam.position); cam.getWorldDirection(this.av); this.haut.set(0, 1, 0).applyQuaternion(cam.quaternion)
    if (this.cam.distanceToSquared(this.camPrec) > .001 || this.av.dot(this.avPrec) < .9998) { this.camPrec.copy(this.cam); this.avPrec.copy(this.av); Son.ecouteur(this.cam, this.av, this.haut) }
    if (!(dt > 0)) return
    this.t += dt; this.rayons = REGLAGES.rayons
    // ou se tient le corps : sous la camera pendant une sequence
    if (J.cameraTenue || !J.joueur) this.moi.set(this.cam.x, this.cam.y - 1.6, this.cam.z); else this.moi.copy(J.joueur.pos)
    if (!this.machines) this.installer()
    this.courant(dt); this.ou(dt); this.soi(dt); this.habitants(dt); this.perche(dt); this.fixes(dt); this.vehicules(dt); this.jets(dt); this.releves(dt); this.musique(dt)
    for (let i = this.attentes.length - 1; i >= 0; i--) if (this.t >= this.attentes[i].a) { const f = this.attentes[i].f; this.attentes.splice(i, 1); f() }
    this.boucles(dt)
  }
  private installer() {
    const M = this.jeu.monde; this.machines = []; this.batiments.length = 0
    this.montees = M.poses.filter(o => o.p.p === 'montee'); this.passerelles = M.poses.filter(o => o.p.p.startsWith('passerelle')); this.purges = M.poses.filter(o => o.p.p === 'bouche_purge')
    const ajoute = (def: Def, pos: THREE.Vector3) => { const b = new Boucle(def.son, { portee: def.portee, ...(def.cad !== undefined && { cadence: def.cad }), ...(def.int !== undefined && { intensite: def.int }), ...(def.h !== undefined && { hauteur: def.h }) }, pos); this.machines!.push({ def, b, rayon: Math.min(55, def.portee * 9), retard: .4 + (hache(def.son + pos.x + pos.z) % 100) / 22, note: 0 }) }
    let chaudiere = 0
    for (const o of M.poses) {
      const n = o.p.p
      if (plan.gabarits[n]?.genre === 'batiment') { const g = plan.gabarits[n].dims; this.batiments.push({ m: o.m, l: g[0], h: g[1], p: g[2] }) }
      if (n === 'horloge_publique') this.horloge = new THREE.Vector3(o.p.x, o.p.y + 4, o.p.z)
      if (n === 'chaudiere') {
        // la porte du foyer : la face vue depuis l'allee de la Nef
        const s = Math.sign(o.p.x) || 1, h = M.collisions.rayon(this.tmp.set(0, o.p.y + 1, o.p.z), this.dir.set(s, 0, 0), Math.abs(o.p.x) + 2), x = h ? h.point.x - s * .3 : o.p.x * .3
        ajoute(d('foyer', [0, 0, 0], 3.2, { reseau: false, int: .8 }), new THREE.Vector3(x, o.p.y + 1, o.p.z))
        if (chaudiere++ % 3 === 0) ajoute(d('fuite', [0, 0, 0], 2.5, { vol: .6, reseau: false }), new THREE.Vector3(x + s * .5, o.p.y + 4, o.p.z))
        continue
      }
      for (const def of MACHINES[n] ?? []) ajoute(def, new THREE.Vector3(...point(o.m, def.l)))
    }
  }

  /** le courant : la dynamo descend en trois secondes, puis il reste les ressorts et les braises */
  private courant(dt: number) {
    const coupe = this.jeu.jour.courant < .5, S = this.bourdon
    if (this.coupe === null) { this.coupe = coupe; this.tc = 999 }
    else if (coupe !== this.coupe) {
      this.coupe = coupe; this.tc = 0; this.tMachines = 0
      const D = this.machines!.filter(m => m.def.son === 'dynamo').map(m => m.b.pos!)
      if (coupe) { for (const p of D) this.emettre('porte_fonte_claque', { position: p, hauteur: .8, volume: .8, portee: 14 }); this.emettre('arc_bref', { volume: .35, hauteur: .7 }) }
      else {
        // la tension revient par a-coups
        for (const s of [0, .45, 1.15, 1.6]) this.son(s, 'arc_bref', { volume: .25 + s * .1, hauteur: .8 + s * .2 })
        const v = this.machines!.find(m => m.def.son === 'fuite' && m.def.l[2] === -1)?.b.pos
        if (v) { this.son(0, 'soupape', { position: v, portee: 14 }); this.son(2.2, 'purge', { position: v, portee: 14, volume: .8 }) }
      }
    }
    this.tc += dt
    this.reseau = coupe ? borne(1 - this.tc / REGLAGES.descente) : borne(this.tc / 4)
    const r = this.reseau
    // le bourdon des cables : on l'entend partout, donc on l'entend descendre
    // pendant la descente le bourdon passe devant tout le reste
    const devant = coupe ? .25 + .55 * borne(this.tc / .4) : .2
    S.veut = r > .02; S.vol = devant * Math.sqrt(r) * (1 - .6 * this.interieur); S.descente = .3
    if (S.h && this.tc < 6) S.regler(.1 + .9 * r, undefined, .5 + .5 * r)
    if (coupe && this.tc - dt < REGLAGES.descente && this.tc >= REGLAGES.descente) this.emettre('contraction', { volume: .9, hauteur: .8 })
    // l'ambiance se retire pour le silence, puis revient a moitie : vent, gouttes, tole qui refroidit
    const veut = !coupe ? 1 : this.tc < REGLAGES.descente ? 1 - .75 * (this.tc / REGLAGES.descente) : this.tc < REGLAGES.silence ? .25 : .25 + .35 * borne((this.tc - REGLAGES.silence) / 10)
    this.volAmb += (veut - this.volAmb) * Math.min(1, dt * 3)
    if (!this.pause && Math.abs(this.volAmb - this.volAmbEnvoye) > .02) { this.volAmbEnvoye = this.volAmb; Son.volumeAmbiance(this.volAmb) }
  }

  /** hauteur, part de ciel, foule, heure, pression : l'ambiance et la reverberation du lieu */
  private ou(dt: number) {
    const c = this.jeu.monde.collisions, p = this.cam
    // un rayon par image vers le haut : la verticale puis quatre presque droites
    if (c && this.rayons > 0) {
      const i = this.iRayon = (this.iRayon + 1) % 5, a = (i - 1) * Math.PI / 2
      if (i === 0) this.dir.set(0, 1, 0); else this.dir.set(Math.cos(a) * .2, .98, Math.sin(a) * .2).normalize()
      this.rayons--; const h = c.rayon(p, this.dir, 30); this.ciel[i] = !h ? 0 : h.distance < 8 ? 1 : 1 - .7 * (h.distance - 8) / 22
    }
    if ((this.tDensite -= dt) <= 0) { this.tDensite = .5; const F = this.jeu.services.foule; this.densite = F ? Math.min(1, F.proche(this.moi, 18).length / 24) : .4 }
    if ((this.tAmbiance -= dt) > 0) return
    this.tAmbiance = .2
    const nef = this.dansNef(p.x, p.y, p.z), dedans = nef || this.dedans(p.x, p.y, p.z), rayons = (this.ciel[0] * 2 + this.ciel[1] + this.ciel[2] + this.ciel[3] + this.ciel[4]) / 6
    this.interieur += ((dedans ? 1 : rayons * .85) - this.interieur) * .5
    const lieu: Lieu | null = p.y < -2 ? 'galerie' : nef ? 'halle' : dedans ? 'salle' : null
    if (lieu !== this.lieu) { this.lieu = lieu; Son.reverberation(lieu) }
    Son.ambiance({ hauteur: p.y, interieur: this.interieur, heure: this.jeu.jour.heure, densite: this.coupe ? 0 : this.densite, pression: this.coupe ? Math.min(this.jeu.jour.tension, this.reseau) : this.jeu.jour.tension * (.5 + .5 * this.reseau) })
  }

  /** ce que le 0417 entend de lui-meme : son tic, sa pompe, sa couronne */
  private soi(dt: number) {
    const j = this.jeu.joueur; if (!j) return
    const t = this.tic, p = j.pos
    t.veut = !this.jeu.cameraTenue; t.pos!.set(p.x, p.y + 1.7, p.z); t.vol = .9; t.h?.position(t.pos!)
    const allure = borne(j.vitesse / j.course)
    if (allure > .12 && (this.tPompe -= dt) <= 0) {
      const cad = .8 + 2.2 * allure; this.tPompe = 1 / cad * (this.tour++ % 2 ? .85 : 1.15)
      this.tmp.set(p.x, p.y + 1.1, p.z); this.emettre('coup_piston', { position: this.tmp, volume: .08 + .3 * allure * allure, hauteur: 1.15, portee: 2.2 })
    }
    if ((this.tCouronne -= dt) <= 0) {
      this.tCouronne = 6.5 - 4.5 * allure
      this.tmp.set(p.x, p.y + 1.85, p.z); this.emettre('jet_vapeur_bref', { position: this.tmp, volume: .08 + .2 * allure, hauteur: 2.1, portee: 1.6 })
    }
  }

  /** les huit plus proches : pas, souffles, tics, outils ; au silence, les ressorts */
  private habitants(dt: number) {
    const F = this.jeu.services.foule; if (!F) return
    const V = this.voisins
    if ((this.tVoisins -= dt) <= 0) {
      this.tVoisins = .25
      this.choisis = F.proche(this.moi, REGLAGES.ecouteHabitants).filter(a => a.pose?.ex?.visible !== false).slice(0, REGLAGES.habitants)
      this.choisis.forEach(a => {
        let v = V.get(a)
        if (!v) { const h = hache(a.nom + a.id); V.set(a, v = { x: a.pos.x, z: a.pos.z, foulees: 0, acc: (h % 60) / 100, v: 0, souffle: 1 + h % 50 / 10, outil: 2 + h % 70 / 10, occl: 0, vu: 0, tic: null, tete: new THREE.Vector3(), hauteur: .9 + (h % 21) / 100 }) }
        v.vu = this.t
      })
      const max = this.coupe ? 6 : REGLAGES.tics, rayon = this.coupe ? 7 : 3.5
      let n = 0
      for (const a of this.choisis) { const v = V.get(a)!; if (n < max && a.pos.distanceToSquared(this.moi) < rayon * rayon) { n++; v.tic ??= new Boucle('echappement', { portee: .55, hauteur: v.hauteur * ((POIDS[a.espece] ?? 145) > 180 ? .75 : 1.15), priorite: 2 }, v.tete); v.tic.veut = true } else if (v.tic) v.tic.veut = false }
      for (const [a, v] of V) if (this.t - v.vu > .3) { if (v.tic?.h) { v.tic.veut = false; if (this.t - v.vu > 2) { v.tic.couper(); V.delete(a) } } else V.delete(a) }
    }
    for (const a of this.choisis) {
      const v = V.get(a); if (!v) continue
      const dx = a.pos.x - v.x, dz = a.pos.z - v.z, m = Math.sqrt(dx * dx + dz * dz); v.x = a.pos.x; v.z = a.pos.z
      v.tete.set(a.pos.x, a.pos.y + 1.6, a.pos.z); v.tic?.h?.position(v.tete)
      v.v += ((m < 1 ? m / dt : 0) - v.v) * Math.min(1, dt * 8)
      if (m < 1) v.acc += m
      const poids = POIDS[a.espece] ?? 145, foulee = poids < 75 ? .45 : poids > 200 ? .85 : .66
      if (v.acc >= foulee) {
        v.acc %= foulee; v.foulees++
        // au loin, un pas sur deux suffit : les voix vont a ce qui est proche
        if (v.foulees % 2 === 0 || a.pos.distanceToSquared(this.moi) < 64) {
          const o = this.viser(a.pos); if (o >= 0) v.occl = o
          this.emettre(('pas_' + this.matiere(a.pos.x, a.pos.y, a.pos.z)) as NomSon, { position: a.pos, poids, hauteur: v.hauteur, volume: this.coupe ? .45 : .7, occlusion: v.occl })
        }
      }
      if ((v.souffle -= dt) <= 0) {
        v.souffle = (v.v > .3 ? 3 : 5) + Math.random() * 5
        if (!this.coupe) this.emettre('jet_vapeur_bref', { position: v.tete, volume: .14, hauteur: 1.9 * v.hauteur, portee: 1.3, occlusion: v.occl, priorite: 2 })
      }
      if ((v.outil -= dt) <= 0) {
        // on se remonte le ressort quand la rue n'a plus de courant
        v.outil = this.coupe ? 1.5 + Math.random() * 4 : 5 + Math.random() * 9
        if (v.v < .2) {
          const pelle = !this.coupe && (a.espece === 'chauffeur' || a.espece === 'soutier') && this.dansNef(a.pos.x, a.pos.y, a.pos.z)
          if (pelle) { v.outil = 2.2 + Math.random() * 2; this.emettre('pelletage', { position: a.pos, volume: .6, hauteur: v.hauteur, occlusion: v.occl }) }
          else { const nom: NomSon = this.coupe || Math.random() < .5 ? 'cliquet' : Math.random() < .5 ? 'dent' : 'verin_course', coups = nom === 'verin_course' ? 1 : 3 + Math.floor(Math.random() * 4); for (let i = 0; i < coups; i++) this.son(i * .16, nom, { position: v.tete, volume: this.coupe ? .45 : .22, hauteur: v.hauteur, portee: 1.4, occlusion: v.occl, priorite: 2 }) }
        }
      }
    }
  }

  /** dans la Nef, on se parle a coups de perche : un coup encore, deux stop (ENE-CHAU-EQUI-03) */
  private perche(dt: number) {
    if (this.coupe || this.lieu !== 'halle' || (this.tPerche -= dt) > 0) return
    this.tPerche = 9 + Math.random() * 14
    this.tmp.set(Math.random() < .5 ? -3 : 3, 4, -58 - Math.floor(Math.random() * 5) * 8.1)
    const coups = Math.random() < .7 ? 1 : 2
    const p = this.tmp.clone()
    for (let i = 0; i < coups; i++) this.son(i * .45, 'choc_tuyau', { position: p, volume: .8, hauteur: .75, portee: 10 })
  }

  /** les machines des pieces : seules les plus audibles tiennent une voix */
  private fixes(dt: number) {
    const M = this.machines!
    if ((this.tMachines -= dt) <= 0) {
      this.tMachines = .35
      for (const m of M) { const dist = m.b.pos!.distanceTo(this.cam), r = m.def.reseau ? this.reseau : 1; m.note = dist > m.rayon * (m.b.h ? 1.15 : 1) || r <= .01 ? 0 : (m.def.vol ?? 1) * m.def.portee / Math.max(m.def.portee, dist) * (m.b.h ? 1.2 : 1) }
      this.actives = M.filter(m => m.note > 0).sort((a, b) => b.note - a.note).slice(0, REGLAGES.machines)
      for (const m of M) m.b.veut = false
      for (const m of this.actives) m.b.veut = true
    }
    const acte = activite(this.jeu.jour.heure), retour = this.coupe === false && this.tc < 8
    for (const m of M) {
      if (!m.b.veut && !m.b.h) continue
      const def = m.def
      // au retour du courant, chaque machine repart a son tour
      const r = !def.reseau ? 1 : retour ? borne((this.tc - m.retard) / 2.5) : this.reseau
      if (def.reseau && retour && r <= 0) m.b.veut = false
      m.b.vol = (def.vol ?? 1) * Math.sqrt(r) * (def.quart ? borne(.35 + .65 * acte) : 1); m.b.descente = def.reseau && this.coupe ? .4 : .8
      if (def.reseau && m.b.h && (this.coupe ? this.tc < 4 : retour) && def.cad !== undefined) {
        // la dynamo et les volants perdent leur regime au lieu de se taire d'un coup
        m.b.regler(def.cad * (.12 + .88 * r), undefined, def.son === 'dynamo' ? (def.h ?? 1) * (.55 + .45 * r) : undefined)
      }
    }
    // le cable des tramways court dans sa fente, sous les pieds
    const c = this.cable
    c.pos!.set(borne(this.cam.x, -70, 70), .05, 0)
    c.veut = this.reseau > .05 && Math.abs(this.cam.z) < 30 && this.cam.y < 30; c.vol = .55 * this.reseau; c.h?.position(c.pos!)
  }

  private vehicules(dt: number) {
    const T = this.jeu.services.trafic, R = this.roulants; if (!T) return
    const regle = (this.tVehicules -= dt) <= 0; if (regle) this.tVehicules = .2
    if (regle) {
      const L: [number, Vehicule][] = []
      for (const v of T.vehicules) { const M = MOTEURS[v.pose.piece.nom], dist = v.pos.distanceTo(this.cam); if (M && dist < M.portee * 10) L.push([dist / M.portee, v]) }
      this.proches = L.sort((a, b) => a[0] - b[0]).slice(0, REGLAGES.vehicules).map(x => x[1])
    }
    for (const v of this.proches) {
      const M = MOTEURS[v.pose.piece.nom]; let r = R.get(v)
      if (!r) { const tete = new THREE.Vector3(); R.set(v, r = { boucles: [new Boucle(M.son, { portee: M.portee, hauteur: M.h, cadence: M.cad(v.vitesse), intensite: .6, priorite: 6 }, tete)], acc: 0, vu: 0, cor: 20 + Math.random() * 40, tete, occl: 0 }) }
      r.vu = this.t; r.tete.set(v.pos.x, v.pos.y + M.y, v.pos.z)
      const b = r.boucles[0], allure = Math.abs(v.vitesse), roule = allure > .05
      b.veut = true; b.vol = M.vol * (roule ? borne(.45 + allure / 4) : M.son === 'piston' ? .22 : 0); b.h?.position(r.tete)
      if (regle) { b.regler(M.cad(allure), borne(.3 + allure / 5)); const o = this.viser(r.tete); if (o >= 0) b.occl = r.occl = o }
      if (M.joint && roule) { r.acc += allure * dt; if (r.acc >= M.joint[1]) { r.acc %= M.joint[1]; this.emettre(M.joint[0], { position: r.tete, volume: M.joint[2], portee: M.portee, occlusion: r.occl, ...(M.joint[0] === 'pas_pave' && { poids: 320 }) }); if (DEUX_COUPS.has(v.pose.piece.nom)) this.son(.16, M.joint[0], { position: r.tete, volume: M.joint[2] * .7, portee: M.portee, occlusion: r.occl }) } }
      if (v.pose.piece.nom === 'peniche' && roule && (r.cor -= dt) <= 0) { r.cor = 90 + Math.random() * 60; this.emettre('cor_colosse', { position: r.tete, volume: .5, hauteur: 1.3 }) }
    }
    for (const [v, r] of R) if (this.t - r.vu > .05) { r.boucles[0].veut = false; if (!r.boucles[0].h) R.delete(v) }
  }

  /** chaque jet visible souffle a l'instant ou il sort */
  private jets(dt: number) {
    const M = this.jeu.monde, V = this.vapeurs
    if ((this.tVapeurs -= dt) <= 0) {
      this.tVapeurs = .5
      const vus = new Set<Jet>(), continus: [number, Jet][] = []
      for (const j of M.jets) {
        const g = j.e.genre; if (g !== 'vapeur' && g !== 'goutte' || !j.pose.ex.visible) continue
        const dist = j.pos.distanceTo(this.cam); if (dist > 17) continue
        if (j.e.rythme > 0) { vus.add(j); let v = V.get(j); if (!v) V.set(j, v = { jet: j, k: NaN, par: 0, force: 0, occl: 0, d: 0 }); v.d = dist; v.force = borne(.18 + .3 * Math.sqrt(j.e.debit * j.e.taille * j.echelle * 3), .1, .8); const o = this.viser(j.pos); if (o >= 0) v.occl = o }
        else if (g === 'vapeur' && j.e.debit >= .3 && dist < 14) continus.push([dist, j])
      }
      for (const j of V.keys()) if (!vus.has(j)) V.delete(j)
      continus.sort((a, b) => a[0] - b[0])
      const garde = new Set(continus.slice(0, 3).map(c => c[1]))
      for (const j of garde) if (!this.fuites.has(j)) this.fuites.set(j, new Boucle('fuite', { portee: 1.5, intensite: borne(j.e.debit), priorite: 2 }, j.pos))
      for (const [j, b] of this.fuites) { b.veut = garde.has(j); if (!b.veut && !b.h) this.fuites.delete(j) }
    }
    for (const b of this.fuites.values()) b.vol = .5 * (.3 + .7 * this.reseau)
    // le module des particules dit ou en est chaque jet qu'il dessine (phase) : on souffle a l'instant ou il sort
    const P = this.jeu.services.particules as unknown as { phase?: (j: Jet) => number } | undefined
    this.jetons = Math.min(2, this.jetons + dt * REGLAGES.jets)
    for (const v of V.values()) {
      const j = v.jet, periode = 1 / j.e.rythme, vu = P?.phase?.(j) ?? NaN, suivi = !Number.isNaN(vu)
      const k = Math.floor(suivi ? vu : this.jeu.temps / periode - (hache(j.pos.x.toFixed(2) + j.pos.z.toFixed(2) + j.pos.y.toFixed(2)) % 997) / 997), par = suivi ? 1 : 2
      const nouveau = v.par === par && k === v.k + 1; v.k = k; v.par = par
      if (!nouveau) continue
      // au-dela du debit admis, seuls les jets tout proches passent
      const long = periode > 20
      if (!long && this.jetons < (v.d < 5 ? .5 : 1)) continue
      if (!long) this.jetons = Math.max(0, this.jetons - 1)
      const duree = Math.min(periode * .4, periode > 20 ? 3 : .6), force = v.force * (j.pose.p?.p === 'brasero' ? .4 : .4 + .6 * this.reseau)
      if (j.e.genre === 'goutte') this.emettre('goutte', { position: j.pos, volume: .8, occlusion: v.occl })
      else if (periode > 20) this.emettre('purge', { position: j.pos, volume: force, occlusion: v.occl, portee: 9 })
      else if (duree > 1.2) this.emettre('jet_vapeur', { position: j.pos, volume: force, duree, occlusion: v.occl, portee: 3, intensite: force })
      else this.emettre('jet_vapeur_bref', { position: j.pos, volume: force, hauteur: borne(1.3 - .3 * j.e.taille * j.echelle, .8, 1.6), occlusion: v.occl, portee: 2.5, priorite: 3 })
    }
  }

  /** sirenes de quart a 6 h et 18 h, chacune a la hauteur de sa strate ; l'horloge sonne ses heures */
  private releves(dt: number) {
    const h = this.jeu.jour.heure, avant = this.heure; this.heure = h
    if (avant >= 0 && h > avant && h - avant < .5) {
      if ((avant < 6 && h >= 6) || (avant < 18 && h >= 18)) this.sirenes()
      if (Math.floor(h) !== Math.floor(avant)) { this.cloches = Math.floor(h) % 12 || 12; this.tCloche = 0 }
    }
    if (this.cloches > 0 && (this.tCloche -= dt) <= 0) {
      this.cloches--; this.tCloche = 1.3
      if (this.horloge) Son.jouer('cloche_tram', { position: this.horloge, hauteur: .5, volume: .6, portee: 10, occlusion: this.occlusion(this.horloge) })
    }
  }
  private sirenes() {
    if (this.t - this.tSirene < 12) return
    this.tSirene = this.t
    const siffle = this.t - this.tSiffle < 3
    // Etage de Cendre, Presses, Arcades : graves en bas, aigues en haut
    const V: [number, number, number, number][] = [[0, 16, -55, 0], [-30, 46, -10, 1.6], [25, 92, 20, 3.4]]
    V.forEach(([x, y, z, retard], i) => {
      // la vanne du quartier fermee, le sifflet de la rue n'a plus de vapeur
      if (i === 0 && (this.coupe || siffle)) return
      const meme = Math.abs(y - this.cam.y) < 25
      this.son(retard, 'sirene_equipe', { position: this.tmp2.set(x, y, z).clone(), hauteur: hauteurSireneStrate(y), volume: meme ? .7 : .4, portee: 55 })
    })
  }

  /** pas de melodie sur le monde : pendant une sequence, des machines accordees tiennent un accord */
  private musique(dt: number) {
    const veut = this.sequence && !this.coupe
    if (veut && !this.drone.length) {
      this.drone = [new Boucle('dynamo', { cadence: 1, hauteur: .5, priorite: 7 }), new Boucle('dynamo', { cadence: 1, hauteur: .749, priorite: 7 }), new Boucle('conduites', { intensite: .5, priorite: 6 })]
      this.drone.forEach((b, i) => { b.montee = 4 + i * 2; b.descente = 3; b.vol = [.3, .16, .3][i] })
      this.tDrone = 6
    }
    for (const b of this.drone) b.veut = veut
    if (veut && (this.tDrone -= dt) <= 0) { this.tDrone = 11 + Math.random() * 6; this.emettre('cloche_tram', { hauteur: .25, volume: .22 }) }
    if (!veut && this.drone.length && this.drone.every(b => !b.h)) this.drone.length = 0
  }

  private boucles(dt: number) {
    const L = this.suivi; L.length = 0
    L.push(this.bourdon, this.cable, this.tic)
    for (const m of this.machines!) if (m.b.veut || m.b.h) L.push(m.b)
    for (const v of this.voisins.values()) if (v.tic) L.push(v.tic)
    for (const r of this.roulants.values()) L.push(...r.boucles)
    for (const b of this.fuites.values()) L.push(b)
    L.push(...this.drone)
    // l'occlusion fait le tour des boucles audibles avec les rayons qui restent
    const M = this.actives
    for (let i = 0; this.rayons > 0 && i < M.length; i++) { const m = M[this.tour++ % M.length], o = this.viser(m.b.pos!); if (o >= 0) m.b.occl = o * REGLAGES.murs }
    for (const b of L) b.avancer(dt)
  }

  /** pour les essais */
  get moteur() { return Son.moteur }
  etat() {
    return {
      stats: Son.stats(), coupe: this.coupe, reseau: +this.reseau.toFixed(2), interieur: +this.interieur.toFixed(2), densite: +this.densite.toFixed(2), lieu: this.lieu, sol: this.sol,
      machines: this.actives.filter(m => m.b.h).map(m => m.def.son), voisins: this.choisis.length, vehicules: this.roulants.size, jets: this.vapeurs.size, fuites: this.fuites.size,
    }
  }
}
