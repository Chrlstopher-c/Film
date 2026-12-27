// Ecosysteme du quartier, sans rendu : une seule liste de fuites, et les populations qu'elle nourrit (phalenes, rats, pince-nez).
// Temps en secondes de jeu depuis le jour 0 a minuit, comme vie/horloge. Chaque changement porte sa cause dans le journal.
export const JOUR = 86400
const HEURE = 3600, PAS = 60

export type Tuyau = 'lierre' | 'veine' | 'artere'
export type Etat = 'sain' | 'ouvert' | 'eclate' | 'serre'
export type Agent = 'reparateur' | 'colmateuse'
export interface PointDonnee { id: string; tuyau: Tuyau; rue: number; lieu: string; x: number; y: number; z: number; cap: number; diametre: number; jours?: number; croute?: number; fatigue: number; usure: number; pilons?: boolean; facturee?: boolean }
export interface NidDonnee { id: string; rue: number; x: number; z: number; actifs: number; stock: number }
export interface Donnees { lieux: Record<string, { x?: number; z?: number }>; points: PointDonnee[]; nids: NidDonnee[]; phalenes: number; ramassees: number; scolopendre: { x: number; y: number; de: number; a: number }; depot_reparateur: number[]; guichet: number[] }

/** pression de service, bar (K-N06) */
export const BAR: Record<Tuyau, number> = { lierre: 4, veine: 10, artere: 16 }
/** debit d'un trou en vapeur seche, kg/h (formule de Napier) */
export const debitNapier = (diametre: number, bar: number) => 0.524 * Math.PI * diametre * diametre / 4 * bar
/** croissance de la croute au chaud, mm par jour (fiche des mousses) */
export const CROUTE_PAR_JOUR = 0.44
/** une croute seche tombe en trois jours */
export const CHUTE_JOURS = 3
export const TH_PAR_MM = 60, ABONNES = 5

export interface Fuite {
  id: string; tuyau: Tuyau; rue: number; lieu: string; x: number; y: number; z: number; cap: number
  /** trou, mm */ diametre: number; etat: Etat
  /** instant d'ouverture (-1 : jamais ouverte) */ heure: number
  croute: number; fatigue: number; usure: number; pilons: boolean; facturee: boolean
  /** instant ou la fuite est portee au guichet (-1 : personne ne l'a dite) */ signalee: number
  /** instant de fermeture (-1) */ fermee: number
}
export interface Nid { id: string; rue: number; x: number; z: number; /** rats qui courent */ actifs: number; /** rats au ressort vide, au sol */ arretes: number; /** lames sorties des carcasses */ stock: number; /** aucun rat neuf avant cet instant */ tiroir: number }
export interface Intervention { genre: Agent; fuite: number; depart: number; arrivee: number; fin: number }
export interface Contexte { /** une entree par rue : la Capillaire tient */ chaud: boolean[]; /** l'Artere est en pression */ artere: boolean }
export type TypeFait = 'ouverte' | 'fermee' | 'signalee' | 'depart' | 'croute_tombee' | 'grattee' | 'rat_ne' | 'rat_vide' | 'rat_repris' | 'rat_arret' | 'tiroir' | 'purges' | 'lacher' | 'coupure' | 'reouverture'
export interface Fait { t: number; type: TypeFait; id: string; cause: string }

export const ouverte = (f: Fuite) => f.etat === 'ouvert' || f.etat === 'eclate'
/** cibles d'une phalene qui n'est pas sur une fuite */
export const DERNIERE_CHALEUR = -1, AU_TAMBOUR = -2

export class Eco {
  t: number
  fuites: Fuite[]
  nids: Nid[]
  /** reserve de limaille de chaque rue, 0 a 1 */
  limaille: number[] = [0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
  /** cible de chaque phalene : indice de fuite, DERNIERE_CHALEUR ou AU_TAMBOUR */
  phalenes: Int16Array
  interventions: Intervention[] = []
  /** troncons de l'Artere rhabilles par la scolopendre contre une caisse */
  troncons = 0
  journal: Fait[] = []
  chaud: boolean[] = [true, true, true, true, true, true]
  artere = true
  /** jour du dernier reparateur sorti du depot : un seul par jour, puisqu'il reste sur le tuyau (local) */
  private jourReparateur = -1
  private amas = new Map<number, number>()
  private germe: number
  private ramassees: number
  private poids: number[] = []
  private voulu: number[] = []

  constructor(d: Donnees, t0: number, graine = 417) {
    this.t = t0; this.germe = graine % 2147483647 || 417; this.ramassees = d.ramassees
    this.fuites = d.points.map(p => {
      const o = p.jours !== undefined
      return { id: p.id, tuyau: p.tuyau, rue: p.rue, lieu: p.lieu, x: p.x, y: p.y, z: p.z, cap: p.cap, diametre: p.diametre, etat: o ? 'ouvert' : 'sain', heure: o ? t0 - p.jours! * JOUR : -1, croute: p.croute ?? 0, fatigue: p.fatigue, usure: p.usure, pilons: !!p.pilons, facturee: !!p.facturee, signalee: -1, fermee: -1 } as Fuite
    })
    this.nids = d.nids.map(n => ({ id: n.id, rue: n.rue, x: n.x, z: n.z, actifs: n.actifs, arretes: 0, stock: n.stock, tiroir: 0 }))
    this.phalenes = new Int16Array(d.phalenes).fill(DERNIERE_CHALEUR)
    this.repartir()
  }

  private alea() { return (this.germe = (this.germe * 48271) % 2147483647) / 2147483647 }
  private noter(type: TypeFait, id: string, cause: string) { this.journal.push({ t: this.t, type, id, cause }); if (this.journal.length > 4000) this.journal.splice(0, 1000) }
  get heure() { return (this.t % JOUR) / HEURE }
  get jour() { return Math.floor(this.t / JOUR) }
  debit(f: Fuite) { return ouverte(f) ? debitNapier(f.diametre * (f.etat === 'eclate' ? 1.6 : 1), BAR[f.tuyau]) : 0 }
  alimentee(f: Fuite) { return f.tuyau === 'artere' ? this.artere : this.chaud[f.rue] !== false }
  /** la fuite crache en ce moment */
  crache(f: Fuite) { return ouverte(f) && this.alimentee(f) }
  /** rats qui courent dans le quartier */
  get rats() { let n = 0; for (const q of this.nids) n += q.actifs; return n }
  /** lames en circulation : rien ne les cree, rien ne les detruit */
  get lames() { let n = 0; for (const q of this.nids) n += q.actifs + q.arretes + q.stock; return n }

  /** avance jusqu'a l'instant t ; une horloge reculee est suivie sans rien rejouer */
  aller(t: number, c: Contexte) {
    this.voir(c)
    if (t < this.t - 1) { this.t = t; return }
    if (t - this.t > 2 * JOUR) this.t = t - 2 * JOUR
    while (this.t + PAS <= t) this.pas()
  }

  /** ouvertures et coupures : lues a chaque appel, sans attendre le pas suivant */
  private voir(c: Contexte) {
    let change = false
    for (let i = 0; i < this.chaud.length; i++) {
      const v = c.chaud[i] !== false
      if (v === this.chaud[i]) continue
      this.chaud[i] = v; change = true
      if (!v) this.noter('coupure', String(i), 'vanne de la rue fermee')
      else {
        this.noter('reouverture', String(i), 'vanne de la rue rouverte')
        // a la reouverture, un joint du lierre a une chance sur quatre d'eclater (local) : le plus use
        let pire: Fuite | null = null
        for (const f of this.fuites) if (f.rue === i && f.tuyau === 'lierre' && !ouverte(f) && (!pire || f.fatigue > pire.fatigue)) pire = f
        if (pire && this.alea() < 0.25) this.ouvrir(pire, 'coup de belier a la reouverture', true)
      }
    }
    if (c.artere !== this.artere) {
      this.artere = c.artere; change = true
      // coup de belier sur l'Artere : les brides deja fatiguees lachent
      if (c.artere) for (const f of this.fuites) if (f.tuyau === 'artere' && !ouverte(f)) { f.fatigue += 0.25; if (f.fatigue >= 1) this.ouvrir(f, 'coup de belier sur la bride') }
    }
    if (change) this.repartir()
  }

  private passe(h: number) { return Math.floor((this.t - h * HEURE) / JOUR) > Math.floor((this.t - PAS - h * HEURE) / JOUR) }

  private pas() {
    this.t += PAS
    const h = this.heure
    // ---- fuites : croute, secheresse, usure
    for (const f of this.fuites) {
      if (ouverte(f)) { if (this.alimentee(f)) f.croute += CROUTE_PAR_JOUR * PAS / JOUR }
      else if (f.croute > 0 && f.fermee >= 0 && this.t - f.fermee >= CHUTE_JOURS * JOUR) { f.croute = 0; this.noter('croute_tombee', f.id, 'trois jours a sec') }
    }
    if (this.passe(4)) for (const f of this.fuites) {
      if (ouverte(f) || !this.alimentee(f)) continue
      f.fatigue += f.usure
      if (f.fatigue >= 1) this.ouvrir(f, f.pilons ? 'secousse des pilons de la forge' : 'dilatation de la nuit sur un joint use')
    }
    // ---- la vanne du guichet et ceux qui reparent
    this.vannier(h)
    this.envoyer(h)
    for (let i = this.interventions.length - 1; i >= 0; i--) {
      const v = this.interventions[i]
      if (this.t < v.fin) continue
      this.interventions.splice(i, 1); this.fermer(this.fuites[v.fuite], v.genre)
    }
    // ---- rats
    if (this.passe(5)) this.noter('purges', 'quartier', 'purges de 5 h')
    if (this.passe(18)) this.noter('lacher', 'quartier', 'lacher de 18 h')
    const atelier = h >= 5.25 && h < 17.25
    for (let r = 0; r < this.limaille.length; r++) if (this.chaud[r]) this.limaille[r] = Math.min(1, this.limaille[r] + (atelier ? 0.04 : 0.015) * PAS / HEURE) // au-dela, les balayeurs prennent
    for (const q of this.nids) {
      this.limaille[q.rue] = Math.max(0, this.limaille[q.rue] - 0.006 * q.actifs * PAS / HEURE)
      // la pince-nez ne prend que dans une file : trois rats au moins sous l'arbre
      if (this.passe(23) && this.artere && q.actifs >= 3) { q.actifs--; q.arretes++; this.noter('rat_vide', q.id, 'pince-nez a l’affut sous l’arbre') }
      // le nicheur passe la nuit et recupere la lame des rats arretes
      if (this.passe(2) && q.arretes > 0) { q.stock += q.arretes; this.noter('rat_repris', q.id, `nicheur : ${q.arretes} lame(s) reprise(s)`); q.arretes = 0 }
      if (this.passe(0) || this.passe(6) || this.passe(12) || this.passe(18)) {
        if (this.limaille[q.rue] < 0.02 && q.actifs > 2) { q.actifs--; q.arretes++; this.noter('rat_arret', q.id, 'plus de limaille dans la rue') }
        else if (this.artere && q.stock > 0 && this.limaille[q.rue] > 0.15 && this.t >= q.tiroir) { q.stock--; q.actifs++; this.noter('rat_ne', q.id, 'limaille au sol et bride chaude') }
      }
    }
    this.repartir()
  }

  /** le Vannier voit un amas de quatre phalenes et le porte au guichet deux heures plus tard */
  private vannier(h: number) {
    if (h >= 6 && h < 18) { this.amas.clear(); return }
    for (let i = 0; i < this.fuites.length; i++) {
      const f = this.fuites[i]
      if (!this.crache(f) || f.signalee >= 0 || f.facturee) { this.amas.delete(i); continue }
      let n = 0
      for (let k = 0; k < this.phalenes.length; k++) if (this.phalenes[k] === i) n++
      if (n < 4) { this.amas.delete(i); continue }
      const depuis = this.amas.get(i)
      if (depuis === undefined) this.amas.set(i, this.t)
      else if (this.t - depuis >= 2 * HEURE) { this.signaler(f, 'vannier'); this.amas.delete(i); return }
    }
  }

  private envoyer(h: number) {
    // la perte de l'Artere se lit au poste de vannes : la colmateuse sort sans qu'on la demande
    for (let i = 0; i < this.fuites.length; i++) {
      const f = this.fuites[i]
      if (f.tuyau !== 'artere' || !this.crache(f) || this.interventions.some(v => v.genre === 'colmateuse') || this.t - f.heure < HEURE / 2) continue
      this.partir('colmateuse', i, 'pression perdue au poste de vannes')
    }
    if (h < 6 || h >= 20 || this.jourReparateur === this.jour || this.interventions.some(v => v.genre === 'reparateur')) return
    let choix = -1
    for (let i = 0; i < this.fuites.length; i++) {
      const f = this.fuites[i]
      if (f.tuyau === 'artere' || !this.crache(f) || f.signalee < 0 || this.t < f.signalee) continue
      if (choix < 0 || (f.tuyau === 'veine' && this.fuites[choix].tuyau !== 'veine') || (f.tuyau === this.fuites[choix].tuyau && f.signalee < this.fuites[choix].signalee)) choix = i
    }
    if (choix >= 0) { this.jourReparateur = this.jour; this.partir('reparateur', choix, 'fuite inscrite au guichet') }
  }
  private partir(genre: Agent, i: number, cause: string) {
    this.interventions.push({ genre, fuite: i, depart: this.t, arrivee: this.t + HEURE, fin: this.t + 2 * HEURE })
    this.noter('depart', this.fuites[i].id, `${genre} : ${cause}`)
  }

  ouvrir(f: Fuite, cause: string, eclate = false) {
    if (ouverte(f)) return
    f.etat = eclate ? 'eclate' : 'ouvert'; f.heure = this.t; f.fatigue = 0; f.signalee = -1; f.fermee = -1
    this.noter('ouverte', f.id, cause)
  }
  /** un remede par tuyau : le joueur serre le lierre, le reparateur prend la Veine (et le lierre signale), la colmateuse l'Artere */
  peutFermer(f: Fuite, par: 'joueur' | Agent) { return ouverte(f) && (par === 'joueur' ? f.tuyau === 'lierre' : par === 'reparateur' ? f.tuyau !== 'artere' : f.tuyau === 'artere') }
  fermer(f: Fuite, par: 'joueur' | Agent): boolean {
    if (!this.peutFermer(f, par)) return false
    f.etat = 'serre'; f.fermee = this.t; f.signalee = -1
    // un collier resserre tient moins qu'un tube neuf (local)
    f.fatigue = par === 'joueur' ? 0.5 : 0
    this.noter('fermee', f.id, par === 'joueur' ? 'collier serre par le 0417' : par === 'reparateur' ? 'tube pose par le reparateur' : 'colmateuse')
    this.repartir(); return true
  }
  /** porte au guichet : la file dure une a trois heures */
  signaler(f: Fuite, par: 'joueur' | 'vannier'): boolean {
    if (!ouverte(f) || f.signalee >= 0 || f.tuyau === 'artere') return false
    f.signalee = this.t + (1 + 2 * this.alea()) * HEURE
    this.noter('signalee', f.id, par); return true
  }
  /** rend les millimetres racles ; la paroi amincie fatigue */
  gratter(f: Fuite): number {
    const mm = f.croute
    if (mm < 0.5) return 0
    f.croute = 0; f.fatigue = Math.min(0.99, f.fatigue + 0.5)
    this.noter('grattee', f.id, `${mm.toFixed(1)} mm racles`); return mm
  }
  ouvrirTiroir(i: number): boolean {
    const q = this.nids[i]
    if (!q || this.t < q.tiroir) return false
    q.tiroir = this.t + JOUR; this.noter('tiroir', q.id, 'laiton sorti par le 0417'); return true
  }

  /** partage les phalenes entre les fuites qui crachent, au plus fort debit ; en coupure, toutes sur la derniere rue chaude */
  private repartir() {
    const P = this.phalenes, F = this.fuites, h = this.heure
    const tambour = h >= 6 && h < 8 ? Math.round(this.ramassees * (h - 6) / 2) : h >= 8 && h < 18 ? this.ramassees : 0
    let rue = -1
    const coupure = this.chaud.indexOf(false) >= 0 || !this.artere
    if (coupure) {
      let mieux = 0
      for (const f of F) if (this.crache(f) && this.debit(f) > mieux) { mieux = this.debit(f); rue = f.rue }
    }
    const poids = this.poids, voulu = this.voulu; let total = 0
    for (let i = 0; i < F.length; i++) { poids[i] = this.crache(F[i]) && (!coupure || F[i].rue === rue) ? Math.sqrt(this.debit(F[i])) : 0; total += poids[i]; voulu[i] = 0 }
    let reste = P.length - tambour
    if (total > 0) {
      const n = reste
      for (let i = 0; i < F.length; i++) { voulu[i] = Math.floor(n * poids[i] / total); reste -= voulu[i] }
      while (reste > 0) { let k = -1, m = -1; for (let i = 0; i < F.length; i++) { const r = n * poids[i] / total - voulu[i]; if (poids[i] > 0 && r > m) { m = r; k = i } } voulu[k]++; reste-- }
    }
    // chacune garde sa place tant qu'on l'y veut encore
    let libre = reste, dort = tambour
    for (let k = 0; k < P.length; k++) {
      const c = P[k]
      if (c >= 0 && voulu[c] > 0) voulu[c]--
      else if (c === AU_TAMBOUR && dort > 0) dort--
      else if (c === DERNIERE_CHALEUR && libre > 0) libre--
      else P[k] = -3
    }
    let i = 0
    for (let k = 0; k < P.length; k++) {
      if (P[k] !== -3) continue
      if (dort > 0) { P[k] = AU_TAMBOUR; dort-- }
      else { while (i < F.length && !(voulu[i] > 0)) i++; if (i < F.length) { P[k] = i; voulu[i]-- } else P[k] = DERNIERE_CHALEUR }
    }
  }

  sauver(): string {
    return JSON.stringify({ t: this.t, germe: this.germe, jr: this.jourReparateur, limaille: this.limaille, troncons: this.troncons, nids: this.nids, inter: this.interventions, chaud: this.chaud, artere: this.artere, phalenes: Array.from(this.phalenes), fuites: this.fuites.map(f => ({ id: f.id, etat: f.etat, heure: f.heure, croute: f.croute, fatigue: f.fatigue, signalee: f.signalee, fermee: f.fermee })) })
  }
  charger(s: string) {
    const d = JSON.parse(s)
    this.t = d.t; this.germe = d.germe; this.jourReparateur = d.jr; this.limaille = d.limaille; this.troncons = d.troncons; this.interventions = d.inter; this.chaud = d.chaud; this.artere = d.artere; this.phalenes.set(d.phalenes); this.amas.clear()
    d.nids.forEach((n: Nid, i: number) => Object.assign(this.nids[i], n))
    for (const e of d.fuites) { const f = this.fuites.find(x => x.id === e.id); if (f) Object.assign(f, e) }
  }
}
