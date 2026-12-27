// Les lois du corps du 0417, sans rendu ni DOM : ce sont celles des autres habitants (vie/), rien n'est réinventé.
import { CAPACITE_VAPEUR, RAPPORT_CUVE_TRAVAIL, RESSORT_S, BORNE, MARCHE, REPOS, TRAVAIL, VEILLE, cadence, causeArret, consommer, creerCorps, injecter, remonter, remplirEau, pressionCuve, pertesCuve } from '../vie/energie.ts'
import type { Corps as Reserves, Effort } from '../vie/energie.ts'
import { ALCOVE, BURETTE, ECHANGE, INJECTION, INTERETS, JOURNEE, SAISIE, creerLivret, detteSelonAge } from '../vie/dette.ts'
import type { Livret, Ligne as Ecriture, Motif } from '../vie/dette.ts'
import { ESPECES, seuilBatterie, seuilVapeur } from '../vie/habitants.ts'
import type { Habitant, Situation } from '../vie/habitants.ts'
import { temperatureDehors } from '../vie/reseau.ts'
import type { Corps as ServiceCorps } from '../noyau/services.ts'

// Le 0417 est le gabarit commun de série VII : toutes les constantes K-E le décrivent.
export const GABARIT = ESPECES.commun.gabarit
export const HEURE = 3600, JOUR = 86400
export const HUILE_ML = 1400            // K-H09
export const BURETTE_ML = 100           // K-A09, arbitrage 8
export const HUILE_ML_PAR_QUART = 10    // journée type, pour 12 h
export const LOUCHE = 100               // millithermes, barème 7
/** °C dans la niche, volet à mi-hauteur (ville/interieurs/alcove-du-0417) ; -2 quand le réseau est coupé */
export const NICHE_CHAUDE = 26, NICHE_FROIDE = -2
export const PART_SECOURS = 0.4         // part de charge apportée à un arrêté (vie/monde.ts)
export const TOURS_SECOURS = 10
/** arbitrage 24 : quart de nuit, la journée se frappe à la sirène de 6 h */
export const DEBUT_QUART = 18, FIN_QUART = 6, FRAPPE = 6
/** la niche 14 est à lui de 7 h à 17 h ; Lucienne la prend de 19 h à 5 h (ville/interieurs/alcove-du-0417) */
export const ALCOVE_DEBUT = 7, ALCOVE_FIN = 17
export const PRESENCE_PLEINE = 11 * HEURE
/** bar : sous ce trait, un 0417 prudent va au poste ; il ralentit déjà sous 9 */
export const BAR_AU_POSTE = 8

export const LIBELLES: Record<Motif, string> = { journee: 'journée', injection: 'injection', echange: 'caisse', interets: 'intérêts du corps', alcove: 'alcôve', huile: 'burette', secours: 'secours', saisie: 'visite de suspension' }
const MILLI: Record<string, number> = { journee: JOURNEE, injection: INJECTION, echange: ECHANGE, interets: INTERETS, alcove: ALCOVE / 2, huile: BURETTE, saisie: SAISIE }
export const PRIX = { injection: INJECTION / 1000, caisse: ECHANGE / 1000, interets: INTERETS / 1000, alcove: ALCOVE / 2000, burette: BURETTE / 1000, louche: LOUCHE / 1000, visite: SAISIE / 1000, journee: JOURNEE / 1000 }

// montant : ce que la dette ou la poche perdent en thermes, > 0 on paie, < 0 on est crédité (convention de l'interface)
export interface Ligne { jour: number; heure: number; motif: string; montant: number; /** mouvement de jetons : la dette n'a pas bougé */ poche?: boolean }
export interface Variation { montant: number; motif: string; solde: number }
export type Cause = '' | 'froid' | 'batterie' | 'ressort'

/** Ce que le corps fait et où il se tient pendant un pas. */
export interface Contexte {
  effort: Effort
  temperature: number
  /** °C dehors, pour le trajet */ dehors?: number
  /** pertes de cuve divisées par trois : couverture, brasero */ couvert?: boolean
  metres?: number
  /** secondes réelles de marche : un trajet se paie à la distance, l'horloge seule étant accélérée */ marche?: number
  /** près d'une grille ouverte : l'eau de tête part deux fois plus vite (local) */ foyer?: boolean
  /** ce temps compte pour la journée du quart */ service?: boolean
}

export class CorpsJoueur implements ServiceCorps {
  reserves: Reserves
  private doit: number
  jetons = 0
  /** faux : le Guichet ne prête plus, les achats de la rue se paient en jetons */ credit = true
  /** faux : le récit inscrit lui-même la journée */ journeeAuto = true
  lignes: Ligne[] = []
  jour = 1; heure = 5.5
  temperature = -9
  arret: Cause = ''
  /** ce que les gestes en cours imposent au corps ; rempli par les interactions */
  agit: { effort: Effort | null; service: boolean; lest: number; suspendu: boolean } = { effort: null, service: false, lest: 1, suspendu: false }
  arretsDuJour = 0
  /** une partie commence au milieu d'un quart de nuit : la veille est déjà faite */ presence = PRESENCE_PLEINE
  private interetsJour = -1
  private horsService = 1e9
  private journeeJour = -1
  private recaler = false
  /** nombre de parties reprises : les modules lâchent ce qui appartenait à l'ancienne */ reprises = 0
  private abonnes: ((v: Variation) => void)[] = []

  constructor(dette = detteSelonAge(81), heure = 5.5) {
    this.doit = dette; this.heure = heure
    this.reserves = creerCorps(GABARIT, 0.72, 0.8, 0.7 * RESSORT_S)
    this.huile = 0.75
  }

  // ----- les réserves, de 0 à 1 -----
  get vapeur() { return this.reserves.vapeur / GABARIT.capaciteVapeur }
  set vapeur(v: number) { this.reserves.vapeur = borne(v) * GABARIT.capaciteVapeur }
  get batterie() { return this.reserves.batterie / GABARIT.capaciteBatterie }
  set batterie(v: number) { this.reserves.batterie = borne(v) * GABARIT.capaciteBatterie }
  get ressort() { return this.reserves.ressort / RESSORT_S }
  set ressort(v: number) { this.reserves.ressort = borne(v) * RESSORT_S }
  get eau() { return this.reserves.eau / 500 }
  set eau(v: number) { this.reserves.eau = borne(v) * 500 }
  huile = 0.75
  get dette() { return this.doit / 1000 }
  /** 0 à 1 : la loi commune (vie/energie.ts), 0 = arrêté */
  get propre() { return cadence(this.reserves, GABARIT) }
  get cadence() { return Math.max(0.25, this.propre) }
  /** bar absolus, 4 à 16 (K-E01, K-E02) */
  get pression() { return pressionCuve(this.reserves, GABARIT) }
  /** kg qu'un bras lève à cette pression (AUT-NRJ-CADR, mode tiède) */
  get capaciteMain() { const p = this.pression; return p >= 9 ? 100 : p > 4 ? 37 + (p - 4) / 5 * 63 : 0 }

  surDette(f: (v: Variation) => void) { this.abonnes.push(f) }

  // ----- l'argent -----
  private noter(motif: string, mth: number, poche = false) {
    if (poche) this.jetons = Math.round(this.jetons * 1000 + mth) / 1000; else this.doit -= mth
    this.lignes.push({ jour: this.jour, heure: this.heure, motif, montant: -mth / 1000, ...(poche ? { poche } : {}) }); if (this.lignes.length > 200) this.lignes.shift()
    const v = { montant: -mth / 1000, motif, solde: this.dette }; for (const f of this.abonnes) f(v)
  }
  peutPayer(thermes: number) { return this.credit || this.jetons >= thermes - 1e-9 }
  /** les jetons en poche d'abord, puis le livret ; faux si ni l'un ni l'autre */
  payer(thermes: number, motif: string): boolean {
    if (!(thermes > 0) || !this.peutPayer(thermes)) return false
    const poche = this.jetons >= thermes - 1e-9; this.noter(motif, -Math.round(thermes * 1000), poche); this.pointee(motif); return true
  }
  gagner(thermes: number, motif: string) { if (thermes > 0) { this.noter(motif, Math.round(thermes * 1000)); this.pointee(motif) } }
  /** jetons de la main à la main, hors livret ; négatif : il paie comptant, false s'il n'a pas de quoi */
  crediter(jetons: number, motif: string): boolean {
    const m = Math.round(jetons * 1000); if (!m || !Number.isFinite(m) || Math.round(this.jetons * 1000) + m < 0) return false
    this.noter(motif, m, true); return true
  }
  /** le récit a lui-même pointé ou perdu la journée : la sirène ne l'inscrit pas une seconde fois */
  private pointee(motif: string) { if (/^journée (pointée|perdue)/.test(motif)) { this.journeeJour = this.jour; this.presence = 0 } }
  /** inscription d'office au livret (poste, amende, loyer) : la Fonderie prête toujours */
  inscrire(motif: Motif, mth = MILLI[motif], libelle = LIBELLES[motif]) { this.noter(libelle, motif === 'journee' ? mth : -mth) }
  /** la fente du jour, au premier arrêt */
  percerInterets() { if (this.interetsJour >= this.jour) return; this.interetsJour = this.jour; this.inscrire('interets') }
  /** un livret vide que le poste remplit comme pour tout habitant ; reporter() recopie ses trous */
  feuillet(): Livret { const l = creerLivret(0, this.jour); l.dernierInteret = this.jour; return l }
  reporter(l: Livret) { for (const x of l.lignes.splice(0) as Ecriture[]) this.inscrire(x.motif, Math.abs(x.montant)) }

  // ----- le corps -----
  /** 'collier' : vapeur prise sur une conduite, hors livret (le prix se paie si l'on se fait prendre) */
  recharger(part: number, source: 'poste' | 'taverne' | 'secours' | 'collier'): number {
    const j = injecter(this.reserves, GABARIT, part * GABARIT.capaciteVapeur), r = j / GABARIT.capaciteVapeur
    if (!(j > 0)) return 0
    if (source === 'poste') { this.percerInterets(); this.inscrire('injection') } else if (source !== 'collier') this.inscrire('secours', Math.round(INJECTION * j / CAPACITE_VAPEUR), source === 'taverne' ? 'vapeur à la buvette' : LIBELLES.secours)
    return r
  }
  /** des heures ont passé hors champ : le corps est repassé au poste et au bassin, au tarif de tous. Rend la ligne à afficher */
  ellipse(): string {
    const achats: string[] = []
    if (this.vapeur < 0.85 && this.recharger(1, 'poste') > 0) achats.push('un kilo')
    if (this.batterie < 0.6) { this.reserves.elecRecue += GABARIT.capaciteBatterie - this.reserves.batterie; this.reserves.batterie = GABARIT.capaciteBatterie; this.percerInterets(); this.inscrire('echange'); achats.push('une caisse') }
    this.remplirEau()
    return achats.length ? `Entre-temps, au poste : ${achats.join(' et ')}.` : ''
  }
  /** part de réservoir d'huile bue */
  boire(part: number) { this.huile = borne(this.huile + part) }
  remplirEau() { remplirEau(this.reserves) }
  remonter(tours: number) { remonter(this.reserves, tours) }
  /** garde : part de la cuve qu'une dépense racontée laisse toujours, pour qu'une scène ne couche pas le corps qu'elle fait parler */
  depenser(joules: number, garde = 0) { const j = Math.max(0, Math.min(joules, this.reserves.vapeur - garde * GABARIT.capaciteVapeur)); this.reserves.vapeur -= j; this.reserves.travailTire += j }
  /** un couple tourné à la main : joules pris à la cuve */
  effortVolant(coupleNm: number, tours: number) { return coupleNm * 2 * Math.PI * tours * RAPPORT_CUVE_TRAVAIL }

  /** dt en secondes de jeu */
  avancer(dt: number, c: Contexte) {
    this.temperature = c.temperature
    if (!(dt > 0)) return
    const eau = this.reserves.eau
    // à l'horloge, un marcheur est au repos ; ses moteurs et ses pas se paient au temps réel, comme pour tout habitant (vie/energie.ts)
    consommer(this.reserves, GABARIT, dt, c.effort === MARCHE ? REPOS : c.effort, c.temperature, !!c.couvert, c.metres ?? 0, c.marche ?? 0, c.dehors ?? c.temperature)
    if (c.foyer) this.reserves.eau = Math.max(0, this.reserves.eau - (eau - this.reserves.eau))
    if (c.effort !== VEILLE) this.huile = borne(this.huile - dt * HUILE_ML_PAR_QUART / (12 * HEURE) * (c.effort === TRAVAIL ? 1 : 0.5) / HUILE_ML)
    // comme pour tout habitant, aller au poste et en revenir compte dans la présence (vie/monde.ts)
    this.horsService = c.service ? 0 : this.horsService + dt
    if (this.enQuart() && (c.service || (this.horsService <= HEURE && (c.effort === MARCHE || c.effort === BORNE)))) this.presence += dt
    if (this.arret && this.propre > 0) this.arret = ''
    if (this.propre <= 0 && !this.arret) { this.arret = causeArret(this.reserves, GABARIT) || 'froid'; this.arretsDuJour++ }
  }
  enQuart() { return this.heure >= DEBUT_QUART || this.heure < FIN_QUART }

  /** suit l'horloge du monde : frappe de métier à 18 h, fente d'intérêts au changement de jour */
  horloge(heure: number) {
    const avant = this.heure; this.heure = heure
    // après une reprise, l'heure qu'on retrouve n'est pas du temps écoulé
    if (this.recaler) { this.recaler = false; return }
    const nouveauJour = avant - heure > 12
    const passe = (h: number) => nouveauJour ? avant < h || heure >= h : avant < h && heure >= h
    if (nouveauJour) { this.percerInterets(); this.jour++; this.arretsDuJour = 0 }
    // après minuit : la sirène de 6 h appartient au jour qui commence
    if (passe(FRAPPE)) this.frapper()
  }
  /** la journée, au prorata de la Marque */
  private frapper() {
    if (!this.journeeAuto || this.journeeJour >= this.jour || this.presence <= 0) return
    const part = Math.min(1, this.presence / PRESENCE_PLEINE); this.journeeJour = this.jour; this.presence = 0
    if (part < 0.1) return // moins d'un dixième : pas de pointage
    this.inscrire('journee', Math.round(JOURNEE * part), part < 1 ? `journée ${Math.floor(part * 10)}/10` : LIBELLES.journee)
  }

  /** ce que coûte d'être tombé : mêmes quantités et mêmes prix que pour un habitant (vie/monde.ts) */
  secourir(par: 'passant' | 'huissier', facturer = true) {
    const c = this.reserves
    this.percerInterets()
    if (c.vapeur < 0.2 * GABARIT.capaciteVapeur) { const j = injecter(c, GABARIT, PART_SECOURS * GABARIT.capaciteVapeur); this.inscrire('secours', Math.round(INJECTION * j / CAPACITE_VAPEUR), 'secours : vapeur') }
    if (c.batterie < 0.2 * GABARIT.capaciteBatterie) { c.elecRecue += GABARIT.capaciteBatterie - c.batterie; c.batterie = GABARIT.capaciteBatterie; this.inscrire('secours', ECHANGE, 'secours : caisse') }
    // le remontage d'un inconnu se paie une burette (local)
    if (c.ressort < 0.2 * RESSORT_S) { remonter(c, TOURS_SECOURS); this.inscrire('secours', BURETTE, 'secours : remontage') }
    if (par === 'huissier' && facturer) this.inscrire('saisie')
    remplirEau(c); this.arret = ''
  }

  // ----- ce qu'un habitant prudent regarde -----
  seuils(metresVersPoste = 40) {
    const h = { espece: 'commun', traits: [] } as unknown as Habitant, s = { metresVersPoste, sVersTravail: 0, sVersPoste: 0, heure: this.heure } as unknown as Situation
    return { vapeur: seuilVapeur(h, GABARIT, s), batterie: seuilBatterie(h, GABARIT, s) }
  }

  /** bar qui resteront après une veille couverte de tant d'heures, à cette température (K-E08) */
  barApresVeille(heures: number, temperature: number) { return 4 + 12 * Math.max(0, this.reserves.vapeur - pertesCuve(temperature, true) * heures * HEURE) / GABARIT.capaciteVapeur }

  // ----- sauvegarde -----
  etat() { return { v: 1, reserves: { ...this.reserves }, huile: this.huile, doit: this.doit, jetons: this.jetons, credit: this.credit, journeeAuto: this.journeeAuto, lignes: this.lignes.map(l => ({ ...l })), jour: this.jour, heure: this.heure, arret: this.arret, arretsDuJour: this.arretsDuJour, presence: this.presence, interetsJour: this.interetsJour, journeeJour: this.journeeJour } }
  reprendre(o: any) {
    if (!o || o.v !== 1) return
    this.recaler = true; this.reprises++
    Object.assign(this.reserves, o.reserves); this.huile = o.huile; this.doit = o.doit; this.jetons = o.jetons; this.credit = o.credit; this.journeeAuto = o.journeeAuto; this.lignes = o.lignes.map((l: Ligne) => ({ ...l })); this.jour = o.jour; this.heure = o.heure; this.arret = o.arret; this.arretsDuJour = o.arretsDuJour; this.presence = o.presence; this.interetsJour = o.interetsJour; this.journeeJour = o.journeeJour
  }
}
const borne = (v: number) => v < 0 ? 0 : v > 1 ? 1 : v

// ----- température autour du corps -----
export interface Foyer { x: number; y: number; z: number; genre: 'brasero' | 'grille' }
export interface Ambiance { temperature: number; couvert: boolean; foyer: boolean; lieu: '' | 'nef' | 'taverne' }
/** remplit a sans allouer ; chaud : le capillaire du quartier est sous pression */
export function ambiance(a: Ambiance, x: number, y: number, z: number, dehors: number, foyers: Foyer[], immobile: boolean, chaud = true): Ambiance {
  let t = dehors; a.lieu = ''
  if (y < 12 && x > -16 && x < 16 && z < -52.8 && z > -101) { a.lieu = 'nef'; t = chaud ? 12 : dehors + 4 }
  else if (y < 3 && x > -48.8 && x < -34.4 && z < -4.8 && z > -24.6) { a.lieu = 'taverne'; t = chaud ? 18 : dehors + 6 }
  let gain = 0; a.couvert = false; a.foyer = false
  for (let i = 0; i < foyers.length; i++) {
    const f = foyers[i], dx = f.x - x, dz = f.z - z, portee = f.genre === 'brasero' ? 2.5 : 5
    if (dx > portee || dx < -portee || dz > portee || dz < -portee || Math.abs(f.y - y) > 2.5) continue
    const d = Math.sqrt(dx * dx + dz * dz); if (d >= portee) continue
    gain = Math.max(gain, (f.genre === 'brasero' ? 30 : 25) * (1 - d / portee)) // (local)
    if (f.genre === 'grille' && d < 3.5) a.foyer = true
    if (immobile && f.genre === 'brasero' && d < 1.8) a.couvert = true
  }
  a.temperature = t + gain; return a
}
export const dehorsA = (jour: number, heure: number) => temperatureDehors(jour * JOUR + heure * HEURE)
