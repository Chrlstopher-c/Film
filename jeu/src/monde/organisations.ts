// Règles des sept organisations : marques, encoches, témoins, services, horloge. Sans rendu ni DOM, testable sous Node.
// Les nombres viennent de donnees/organisations.json (R-F12). Les conséquences sortent en signaux : le module les rend visibles.
import { Hasard } from '../vie/hasard.ts'

export type Marquee = 'bras' | 'moule' | 'fonderie' | 'insolvables' | 'souffleurs' | 'commune'
export type Org = Marquee | 'ordre'
export const MARQUEES: Marquee[] = ['bras', 'moule', 'fonderie', 'insolvables', 'souffleurs', 'commune']
export type Geste = 'cle_prendre' | 'cle_rendre' | 'remonter' | 'mesurer' | 'pochoir' | 'ceder' | 'niche' | 'balle_prendre' | 'balle_rendre' | 'balle_monter' | 'montrer' | 'devisser' | 'revisser' | 'dent_prendre' | 'dent_sceller'
export const GESTES: Geste[] = ['cle_prendre', 'cle_rendre', 'remonter', 'mesurer', 'pochoir', 'ceder', 'niche', 'balle_prendre', 'balle_rendre', 'balle_monter', 'montrer', 'devisser', 'revisser', 'dent_prendre', 'dent_sceller']
/** ce qu'on tient dans les pinces */
export type Charge = '' | 'cle' | 'balle' | 'dent'
export type Oeil = 'oeil' | 'huissier' | 'haie'
export interface Temoin { genre: Oeil | 'affilie'; org?: Org; habitant?: number }

export interface Donnees {
  regles: Record<string, number>
  organisations: { id: string; lieu: string; signe: string; marque: string; heures: number[]; affilies: number | string; services: { action: string; gain: string; cout: number; encoches: number }[] }[]
  lieux: Record<string, number[]>
  gestes: Record<string, { lieu: string; nom: string }>
  refus: Record<string, string>
  qui: Record<string, { nom: string; voix: string }>
  repliques: Record<string, Record<string, string[]>>
  avis: Record<string, string>
}

export interface Goupille { h: number; trou: number }
/** une nouvelle portée par un témoin (habitant >= 0) ou par la poutre (-1) */
export interface Nouvelle { n: number; org: Marquee; habitant: number; reste: number; marche: boolean }
export interface Etat {
  v: 1
  jour: number; heure: number
  marques: Record<Marquee, number>
  plastron: boolean
  encoches: number
  volet: boolean
  porte: Charge
  /** organisation déjà prévenue pour le port en cours (une fois par trajet) */ vuPorte: boolean
  nouvelles: Nouvelle[]
  numero: number
  tube: { jour: number; n: number }[]
  fait: Partial<Record<Geste | 'saisiePoche', number>>
  visiteJour: number
  toursCle: number
  /** heure absolue (jour*24+heure) du dernier remontage de Tierce */ remonte: number
  brasArrete: boolean
  connaitCollier: boolean
  /** jour où la scie passe, puis jour où la balle remonte */ scie: number; scelleJusqua: number
  scieFaite: boolean
  perteJour: number
  cede: { habitant: number; jour: number } | null
  regle: Goupille[]
  traiteRetard: number
  planLu: number
}

export type Signal =
  | { t: 'avis'; cle: string; genre?: 'info' | 'dette' | 'gain' | 'danger' }
  | { t: 'dire'; qui: string; cle: string; habitant?: number }
  | { t: 'payer'; th: number; motif: string }
  | { t: 'gagner'; th: number; motif: string }
  | { t: 'recharger'; part: number }
  | { t: 'perte'; th: number }
  | { t: 'file'; heures: number }
  | { t: 'dormir'; heures: number }
  | { t: 'marque'; org: Marquee; delta: number }
  | { t: 'nouvelle'; n: number }
  | { t: 'volet'; tombe: boolean }
  | { t: 'rang'; habitant: number }
  | { t: 'rang_fin'; habitant: number }
  | { t: 'saisie'; habitant: number }
  | { t: 'scie' }
  | { t: 'coupure'; rue: number; heures: number }

/** ce que le corps et le monde disent au moment d'un geste */
export interface Ctx { cuve: number; /** kg que les pinces lèvent */ force: number; /** une autre charge est tenue ailleurs */ encombre?: boolean; /** pour céder son rang */ sansNumero?: number[] }

export interface HabitantVu { id: number; travail: number; joursSansJournee?: number }
/** affiliés tirés une fois avec la graine de la Vie : douze fidèles, trois Souffleurs, tous les sans-numéro */
export function tirerAffilies(habitants: HabitantVu[], graine: number, D: Donnees): Record<'moule' | 'souffleurs' | 'insolvables', number[]> {
  const nombre = (id: string) => +(D.organisations.find(o => o.id === id)?.affilies ?? 0)
  const libres = new Hasard((graine ^ 0x0417) >>> 0).melanger(habitants.filter(h => h.travail >= 0).map(h => h.id))
  const nm = nombre('moule'), ns = nombre('souffleurs')
  return { moule: libres.slice(0, nm), souffleurs: libres.slice(nm, nm + ns), insolvables: habitants.filter(h => h.travail < 0).map(h => h.id) }
}

/** vu à moins de 14 m, sans mur entre les deux */
export function voit(oeil: { x: number; y: number; z: number }, but: { x: number; y: number; z: number }, portee: number, mur: (a: { x: number; y: number; z: number }, b: { x: number; y: number; z: number }) => boolean): boolean {
  const dx = but.x - oeil.x, dy = but.y - oeil.y, dz = but.z - oeil.z
  return dx * dx + dy * dy + dz * dz <= portee * portee && !mur(oeil, but)
}

export const dans = (heure: number, plage: number[]) => plage[0] <= plage[1] ? heure >= plage[0] && heure < plage[1] : heure >= plage[0] || heure < plage[1]

export class Organisations {
  etat: Etat
  D: Donnees
  private sortie: Signal[] = []
  constructor(D: Donnees, heure = 5.5, jour = 1) { this.D = D; this.etat = this.neuf(heure, jour) }
  private neuf(heure: number, jour: number): Etat {
    return { v: 1, jour, heure, marques: { bras: 0, moule: 0, fonderie: 0, insolvables: 0, souffleurs: 0, commune: 0 }, plastron: false, encoches: 0, volet: false, porte: '', vuPorte: false, nouvelles: [], numero: 0, tube: [], fait: {}, visiteJour: 0, toursCle: 0, remonte: jour * 24 + heure - 20, brasArrete: false, connaitCollier: false, scie: 0, scelleJusqua: 0, scieFaite: true, perteJour: 0, cede: null, regle: [], traiteRetard: 0, planLu: 0 }
  }
  /** les signaux produits depuis le dernier appel */
  signaux(): Signal[] { if (!this.sortie.length) return VIDE; const s = this.sortie; this.sortie = []; return s }
  private dire(s: Signal) { this.sortie.push(s) }
  private R(n: string) { return this.D.regles[n] }

  // ----- ce que le corps porte -----
  /** marques visibles : le plastron dévissé ne compte pas */
  portees(o: Marquee) { return o === 'fonderie' && !this.etat.plastron ? 0 : this.etat.marques[o] }
  private marquer(o: Marquee, delta: number) {
    const m = this.etat.marques, v = Math.max(0, Math.min(this.R('marquesMax'), m[o] + delta)), d = v - m[o]
    if (!d) return
    m[o] = v; this.dire({ t: 'marque', org: o, delta: d })
    if (d > 0) this.dire({ t: 'avis', cle: 'marque_' + o, genre: 'gain' })
    if (o === 'bras' && v === this.R('marquesMax') && d > 0) this.dire({ t: 'dire', qui: 'ernestine', cle: 'trois' })
  }

  // ----- calendrier -----
  get cinquaine() { return this.etat.jour % this.R('cinquaine') }
  /** la pince de la loge est ouverte : demi-nuit */
  get demiNuit() { return this.cinquaine === this.R('jourDeDemiNuit') && this.etat.heure >= 18 }
  /** soir de mesure : trois regards allumés, hampe dehors */
  get mesure() { return this.cinquaine === this.R('jourDeDemiNuit') && this.etat.heure >= 20 }
  /** la balle est haute : le collier est ouvert */
  get collierOuvert() { return dans(this.etat.heure, NUIT) && !this.scelle }
  /** selle sciée : la balle reste au sol */
  get scelle() { const e = this.etat; return e.scieFaite && e.jour < e.scelleJusqua && e.scie > 0 }
  get fauteDue() { return this.cinquaine === 1 }
  get nichesPrises() { return this.R('nichesPrises') + (this.etat.marques.insolvables > 0 ? 1 : 0) + (this.scelle ? 2 : 0) }
  get tourPleine() { return this.nichesPrises >= this.R('niches') }
  /** la coupure d'un jour donné : une par cinquaine, à 2 h, six heures */
  coupureDe(jour: number, rues: number): { rue: number; heure: number; heures: number } | null {
    return jour % this.R('cinquaine') === 0 ? { rue: (jour / this.R('cinquaine')) % rues, heure: 2, heures: 6 } : null
  }

  // ----- les gestes -----
  /** '' : le geste est possible ; sinon la raison, ou '-' quand il n'y a rien à proposer */
  peut(g: Geste, c: Ctx): string {
    const e = this.etat, F = this.D.refus, fait = e.fait[g] === e.jour, occupe = e.porte !== '' || !!c.encombre
    const org = this.D.organisations.find(o => o.services.some(s => s.action === g))
    const ferme = () => (org && !dans(e.heure, org.heures) ? F.tard : '')
    switch (g) {
      case 'cle_prendre': return occupe ? (e.porte === 'cle' ? '-' : F.mains) : ''
      case 'cle_rendre': return e.porte === 'cle' ? '' : '-'
      case 'remonter': return e.porte === 'cle' ? '' : '-'
      case 'mesurer': return fait ? F.fait : c.cuve >= this.R('mesureCuve') ? F.chaud : ''
      case 'pochoir': return ferme() || (!this.fauteDue || fait ? F.propre : c.cuve < 0.5 ? F.file : '')
      case 'ceder': return ferme() || (fait ? F.fait : !c.sansNumero?.length ? '-' : '')
      case 'niche': return e.marques.insolvables < 1 || this.nichesPrises > this.R('niches') || dans(e.heure, GEL_FINI) ? '-' : ''
      case 'balle_prendre': return this.scelle ? F.scelle : !dans(e.heure, NUIT) ? '-' : occupe ? (e.porte === 'balle' ? '-' : F.mains) : c.force < this.R('balleKg') ? F.lourd : fait ? F.fait : ''
      case 'balle_rendre': return e.porte === 'balle' ? '' : '-'
      case 'balle_monter': return e.porte !== 'balle' ? '-' : this.scelle ? F.scelle : ''
      case 'montrer': return !e.connaitCollier || this.scelle || e.scie > e.jour ? '-' : ''
      case 'devisser': return e.plastron ? '' : '-'
      case 'revisser': return !e.plastron && e.marques.fonderie > 0 ? '' : '-'
      case 'dent_prendre': return occupe ? (e.porte === 'dent' ? '-' : F.mains) : ferme() || (fait ? F.fait : '')
      case 'dent_sceller': return e.porte === 'dent' ? '' : '-'
    }
  }

  /** accomplit un geste ; les gestes longs (clé, mesure) sont tenus par le module, ceci les conclut */
  faire(g: Geste, c: Ctx): string {
    const refus = this.peut(g, c); if (refus) return refus
    const e = this.etat
    switch (g) {
      case 'cle_prendre': e.porte = 'cle'; e.vuPorte = false; this.dire({ t: 'dire', qui: 'ernestine', cle: 'cle' }); break
      case 'cle_rendre': e.porte = ''; this.dire({ t: 'dire', qui: 'ernestine', cle: 'rendre' }); break
      case 'remonter': this.finRemontage(); break
      case 'mesurer': e.fait[g] = e.jour; this.dire({ t: 'dire', qui: 'cyprien', cle: 'fini' }); this.marquer('moule', 1); break
      case 'pochoir':
        e.fait[g] = e.jour; this.dire({ t: 'dire', qui: 'guichetier', cle: 'pris' }); this.dire({ t: 'file', heures: this.R('fileHeures') })
        this.dire({ t: 'gagner', th: this.R('ligneFausse'), motif: 'ligne en double effacée' }); this.dire({ t: 'dire', qui: 'guichetier', cle: 'corrige' }); break
      case 'ceder': this.ceder(c.sansNumero!); break
      case 'niche': this.dire({ t: 'dire', qui: 'lucien', cle: 'niche' }); this.dire({ t: 'dormir', heures: (5 - e.heure + 24) % 24 }); break
      case 'balle_prendre': e.porte = 'balle'; e.vuPorte = false; this.dire({ t: 'dire', qui: 'damase', cle: 'balle' }); break
      case 'balle_rendre': e.porte = ''; break
      case 'balle_monter': {
        e.porte = ''; e.fait.balle_prendre = e.jour; e.connaitCollier = true; e.perteJour = (e.heure >= 6 ? e.jour + 1 : e.jour)
        this.dire({ t: 'recharger', part: this.R('collierCharge') }); this.dire({ t: 'dire', qui: 'damase', cle: 'monte' }); break
      }
      case 'montrer': {
        e.fait[g] = e.jour; e.plastron = true; e.scie = e.jour + 1; e.scelleJusqua = e.scie + this.R('scelleJours'); e.scieFaite = false; e.perteJour = 0; e.connaitCollier = false
        this.dire({ t: 'dire', qui: 'chef', cle: 'collier' }); this.dire({ t: 'gagner', th: this.R('collierDon'), motif: 'collier montré' })
        this.marquer('fonderie', 1)
        e.nouvelles = e.nouvelles.filter(n => n.org !== 'souffleurs' && n.org !== 'insolvables')
        const avant = e.marques.souffleurs + e.marques.insolvables
        this.marquer('souffleurs', -e.marques.souffleurs); this.marquer('insolvables', -e.marques.insolvables)
        if (avant) this.dire({ t: 'avis', cle: 'efface', genre: 'info' })
        break
      }
      case 'devisser': e.plastron = false; break
      case 'revisser': e.plastron = true; break
      case 'dent_prendre': e.porte = 'dent'; e.fait[g] = e.jour; this.dire({ t: 'dire', qui: 'targette', cle: 'donne' }); break
      case 'dent_sceller': e.porte = ''; e.planLu = e.jour; this.dire({ t: 'dire', qui: 'targette', cle: 'scelle' }); this.marquer('commune', 1); break
    }
    return ''
  }

  /** un tour de clé donné ; rend vrai au quarantième, et le remontage est conclu */
  tour(): boolean {
    if (this.etat.porte !== 'cle') return false
    const n = ++this.etat.toursCle
    if (n === 1) this.dire({ t: 'dire', qui: 'tierce', cle: 'recu' })
    else if (n === 10) this.dire({ t: 'dire', qui: 'tierce', cle: 'dix' })
    else if (n === 20) this.dire({ t: 'dire', qui: 'tierce', cle: 'vingt' })
    else if (n === 30) this.dire({ t: 'dire', qui: 'tierce', cle: 'trente' })
    if (n < this.R('toursDeCle')) return false
    this.finRemontage(); return true
  }
  private finRemontage() {
    const e = this.etat, repart = e.brasArrete
    e.porte = ''; e.toursCle = 0; e.brasArrete = false; e.remonte = e.jour * 24 + e.heure
    this.dire({ t: 'dire', qui: 'tierce', cle: repart ? 'repart' : 'fini' })
    // un écrou par service, un service par jour : la nouvelle suit la poutre, relais de 0,7 s tous les 6 m
    if (e.fait.remonter !== e.jour) { e.fait.remonter = e.jour; this.nouvelle('bras', -1, 45 / 6 * 0.7) }
  }

  private ceder(sansNumero: number[]) {
    const e = this.etat
    let choix = sansNumero[0], trou = -1
    for (const g of e.regle) if (g.trou > trou && sansNumero.includes(g.h)) { trou = g.trou; choix = g.h }
    e.fait.ceder = e.jour; e.cede = { habitant: choix, jour: e.jour }
    const g = e.regle.find(x => x.h === choix); if (g) g.trou = 0
    this.marquer('insolvables', 1)
    this.dire({ t: 'rang', habitant: choix }); this.dire({ t: 'dire', qui: 'lucien', cle: 'rang', habitant: choix })
  }
  /** la règle : une goupille par sans-numéro, au trou de ses jours sans journée */
  garnirRegle(habitants: HabitantVu[]) {
    if (this.etat.regle.length) return
    this.etat.regle = habitants.filter(h => h.travail < 0).map(h => ({ h: h.id, trou: Math.min(38, h.joursSansJournee ?? 0) }))
  }

  // ----- témoins -----
  private nouvelle(org: Marquee, habitant: number, reste: number) { const n = ++this.etat.numero; this.etat.nouvelles.push({ n, org, habitant, reste, marche: false }); this.dire({ t: 'nouvelle', n }) }
  /** le témoin est à son local : la marque change */
  arrivee(n: number) {
    const i = this.etat.nouvelles.findIndex(x => x.n === n); if (i < 0) return
    const [x] = this.etat.nouvelles.splice(i, 1); this.marquer(x.org, 1)
  }
  private tube(encoches: number) { this.etat.tube.push({ jour: this.etat.heure < 6 ? this.etat.jour : this.etat.jour + 1, n: encoches }) }
  /** la charge tenue est regardée par ces témoins-là */
  regard(temoins: Temoin[]) {
    const e = this.etat
    if (e.vuPorte || (e.porte !== 'cle' && e.porte !== 'balle')) return
    const vu = e.porte === 'cle' ? temoins.some(t => t.genre === 'haie') : temoins.some(t => t.genre === 'haie' || t.genre === 'oeil' || t.genre === 'huissier')
    if (!vu) return
    e.vuPorte = true; this.tube(e.porte === 'cle' ? 1 : 2); this.dire({ t: 'avis', cle: e.porte === 'cle' ? 'vu_cle' : 'vu_balle', genre: 'danger' })
  }
  /** la balle vient d'être hissée devant ces témoins : un Souffleur rentre le dire, l'Ordre l'écrit */
  hisse(temoins: Temoin[]) {
    const s = temoins.find(t => t.genre === 'affilie' && t.org === 'souffleurs')
    if (s) this.nouvelle('souffleurs', s.habitant ?? -1, 120)
    if (!this.etat.vuPorte && temoins.some(t => t.genre === 'oeil' || t.genre === 'huissier' || t.genre === 'haie')) { this.etat.vuPorte = true; this.tube(2); this.dire({ t: 'avis', cle: 'vu_balle', genre: 'danger' }) }
  }

  // ----- l'Ordre -----
  /** le peigne de la Haie : ce qu'il trouve sur le corps part au tube */
  controle(): ('craie' | 'poche' | 'cle' | 'balle')[] {
    const e = this.etat, L: ('craie' | 'poche' | 'cle' | 'balle')[] = []
    if (e.marques.souffleurs > 0) L.push('craie')
    if (e.marques.moule > 0) L.push('poche')
    let n = L.length
    if (!e.vuPorte && e.porte === 'cle') { L.push('cle'); n += 1; e.vuPorte = true }
    if (!e.vuPorte && e.porte === 'balle') { L.push('balle'); n += 2; e.vuPorte = true }
    this.dire({ t: 'dire', qui: 'chef', cle: 'halte' })
    for (const x of L) this.dire({ t: 'dire', qui: 'chef', cle: x })
    if (n) this.tube(n); else this.dire({ t: 'dire', qui: 'chef', cle: 'passez' })
    if (e.volet && this.visite()) this.dire({ t: 'dire', qui: 'chef', cle: 'visite' })
    return L
  }
  /** une visite par jour au plus, quel que soit le motif (encoches, jetons) */
  visite(): boolean {
    const e = this.etat
    if (e.visiteJour === e.jour) return false
    e.visiteJour = e.jour; this.dire({ t: 'payer', th: this.R('visite'), motif: 'visite de l’Huissier' })
    if (e.volet) { e.volet = false; e.encoches = this.R('encochesApresVisite'); this.dire({ t: 'volet', tombe: false }) }
    return true
  }
  /** l'Huissier a la poche sous les yeux */
  saisirPoche(): boolean {
    const e = this.etat
    if (e.marques.moule < 1 || e.fait.saisiePoche === e.jour) return false
    e.fait.saisiePoche = e.jour; this.marquer('moule', -1); this.dire({ t: 'payer', th: this.R('poche'), motif: 'poche rivée saisie' }); this.dire({ t: 'avis', cle: 'poche_saisie', genre: 'dette' }); this.dire({ t: 'dire', qui: 'cyprien', cle: 'saisie' })
    return true
  }
  /** une journée inscrite au livret referme une encoche */
  journee() {
    const e = this.etat
    if (e.encoches < 1) return
    e.encoches--; this.dire({ t: 'avis', cle: 'encoche_fermee', genre: 'gain' })
    if (e.volet && e.encoches < this.R('encochesMax')) { e.volet = false; this.dire({ t: 'volet', tombe: false }) }
  }

  // ----- le temps -----
  /** suit l'heure du monde ; dt en secondes réelles pour les nouvelles que personne ne porte à l'image */
  avancer(heure: number, dt = 0, rues = 6) {
    const e = this.etat, avant = e.heure, nouveau = avant - heure > 12
    e.heure = heure
    if (nouveau) this.minuit()
    if (heure !== avant) {
      const passe = (h: number) => nouveau ? avant < h || heure >= h : avant < h && heure >= h
      if (passe(2)) { const c = this.coupureDe(e.jour, rues); if (c) this.dire({ t: 'coupure', rue: c.rue, heures: c.heures }) }
      if (passe(6)) this.sixHeures()
      if (passe(18)) this.finRang()
      if (passe(22)) this.goupilles()
      if (!e.brasArrete && e.jour * 24 + heure - e.remonte >= this.R('ressortBras')) { e.brasArrete = true; this.dire({ t: 'dire', qui: 'tierce', cle: 'arret' }) }
    }
    if (dt > 0) for (let i = e.nouvelles.length - 1; i >= 0; i--) { const n = e.nouvelles[i]; if (!n.marche && (n.reste -= dt) <= 0) this.arrivee(n.n) }
  }
  private minuit() {
    const e = this.etat
    this.finRang(); e.jour++
    if (e.porte === 'dent') { e.porte = ''; e.traiteRetard++; this.dire({ t: 'avis', cle: 'dent_perdue', genre: 'danger' }); this.dire({ t: 'dire', qui: 'targette', cle: 'perdue' }) }
  }
  private finRang() {
    const e = this.etat
    if (!e.cede || (e.cede.jour === e.jour && e.heure < 18)) return
    this.dire({ t: 'rang_fin', habitant: e.cede.habitant }); this.dire({ t: 'dire', qui: 'lucien', cle: 'rentre', habitant: e.cede.habitant }); e.cede = null
  }
  private sixHeures() {
    const e = this.etat
    let n = 0
    for (let i = e.tube.length - 1; i >= 0; i--) if (e.tube[i].jour <= e.jour) n += e.tube.splice(i, 1)[0].n
    if (n) {
      const max = this.R('encochesMax'); e.encoches = Math.min(max, e.encoches + n); this.dire({ t: 'avis', cle: 'tube', genre: 'danger' })
      if (e.encoches >= max && !e.volet) { e.volet = true; this.dire({ t: 'volet', tombe: true }); this.dire({ t: 'avis', cle: 'volet', genre: 'danger' }) }
    }
    if (e.perteJour && e.perteJour <= e.jour) { e.perteJour = 0; this.dire({ t: 'perte', th: this.R('collierPerte') }); this.dire({ t: 'avis', cle: 'perte', genre: 'dette' }) }
    if (!e.scieFaite && e.scie <= e.jour) {
      e.scieFaite = true; this.dire({ t: 'scie' }); this.dire({ t: 'avis', cle: 'scie', genre: 'info' }); this.dire({ t: 'dire', qui: 'damase', cle: 'scelle' })
      let haut: Goupille | undefined; for (const g of e.regle) if (!haut || g.trou > haut.trou) haut = g
      if (haut) { this.dire({ t: 'saisie', habitant: haut.h }); this.dire({ t: 'dire', qui: 'lucien', cle: 'saisi', habitant: haut.h }) }
    }
  }
  private goupilles() {
    const e = this.etat
    let reveil = -1
    for (const g of e.regle) if (g.h !== e.cede?.habitant && ++g.trou > 38) { g.trou = 0; reveil = g.h }
    if (e.regle.length) this.dire({ t: 'dire', qui: 'lucien', cle: 'avance' })
    if (reveil >= 0) this.dire({ t: 'dire', qui: 'lucien', cle: 'reveil', habitant: reveil })
  }

  // ----- sauvegarde -----
  sauver(): string { return JSON.stringify(this.etat) }
  charger(s: string): boolean {
    try {
      const o = JSON.parse(s) as Etat
      if (o?.v !== 1 || !o.marques) return false
      this.etat = { ...this.neuf(o.heure, o.jour), ...o, marques: { ...this.neuf(0, 0).marques, ...o.marques } }
      // le témoin reprend sa route : le module le remet en marche
      for (const n of this.etat.nouvelles) n.marche = false
      this.sortie.length = 0
      return true
    } catch { return false }
  }
}
const VIDE: Signal[] = []
const NUIT = [22, 4], GEL_FINI = [5, 18]
