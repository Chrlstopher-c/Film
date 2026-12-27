// L'économie du quartier, sans rendu ni DOM : réserves, cours, arrivages, marchés, sac du 0417.
// Loi des prix : production/domaines/economie/jeu.md. Données : donnees/marche.json (chargées par l'appelant).

export interface Marchandise {
  id: string; nom: string; court: string; unite: string; etal: 'seau' | 'huile' | 'pieces' | 'presse' | 'mahaut'
  repere: number; kg: number; conso: number; cible: number; rachat?: number; fixe?: boolean; achete?: boolean
  livraison: { jours: number; quantite: number; par: string }
}
export interface Donnees {
  facteur: { plafond: number; plancher: number; coude: number; arrondi: number; arrondi_des_dix: number; seuil_refus: number; part_refus: number }
  ouvertures: number[][]
  marchandises: Marchandise[]
  evenements: { gel: { par_nuit: number }; vanne_fermee: { par_jour: number }; saisie: { par_jour: number } }
  local: { quai_depart?: number; heure_arrivage: number; retard_gel_jours: number; plein: number; portefaix_kg_par_heure: number }
}

export type Fait =
  | { genre: 'saut'; id: string; avant: number; apres: number }
  | { genre: 'vide' | 'revient'; id: string }
  | { genre: 'arrivage'; par: 'péniche' | 'convoi'; kg: number }
  | { genre: 'gel' | 'saisie' | 'ouverture' }
  | { genre: 'coupure'; fermee: boolean }

/** ce que le monde dit au marché à chaque avance */
export interface Contexte {
  /** 0 à 1 : part des habitants debout, donc acheteurs */ population: number
  /** une vanne du quartier est fermée */ coupure: boolean
}

const PAS = 0.25 // h
const RIEN: Fait[] = []

export class Marche {
  /** heures de jeu depuis le jour 0 à minuit */ t: number
  stock: Record<string, number> = {}
  /** kg débarqués qui attendent encore au quai */ quai = 0
  private retard = 0
  private reporte: Record<string, boolean> = {}
  private coupee = false
  private jourRuee = -1
  private jourSaisie = -1
  private graine: number
  private faits: Fait[] = []
  private index = new Map<string, Marchandise>()
  private cours: Record<string, number> = {}
  private creux: Record<string, boolean> = {}
  /** vrai hors du jeu : coupures et saisies tirées au sort, faute de simulation pour les dire */ hasard = false
  private coupureTiree = -1

  d: Donnees
  constructor(d: Donnees, heure = 5, graine = 417) {
    this.d = d
    this.t = 24 + heure; this.graine = graine
    // la partie s'ouvre après l'arrivage du jour : ce qui a été débarqué attend encore
    this.quai = d.local.quai_depart ?? 0
    for (const m of d.marchandises) this.index.set(m.id, m)
    for (const m of d.marchandises) { this.stock[m.id] = m.cible; this.cours[m.id] = this.prix(m.id); this.creux[m.id] = false }
  }

  get jour() { return Math.floor(this.t / 24) }
  get heure() { return this.t % 24 }
  get fermee() { return this.coupee }
  m(id: string): Marchandise { const x = this.index.get(id); if (!x) throw new Error(`marchandise inconnue : ${id}`); return x }

  private alea() { let g = this.graine = this.graine + 0x6D2B79F5 | 0; let t = Math.imul(g ^ g >>> 15, 1 | g); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 }

  // ----- la came -----
  facteur(r: number) { const F = this.d.facteur; return r <= 1 ? F.plafond - Math.max(0, r) * (F.plafond - 1) : Math.max(F.plancher, 1 - F.coude * (r - 1)) }
  /** le chiffre des tambours, en thermes */
  prix(id: string): number {
    const m = this.m(id), F = this.d.facteur
    if (m.fixe) return m.repere
    const p = m.repere * this.facteur(this.stock[id] / m.cible), a = m.repere > 10 ? F.arrondi_des_dix : F.arrondi
    return Math.round(Math.round(p / a) * a * 100) / 100
  }
  /** unités entières sur le plateau */
  reste(id: string) { return Math.max(0, Math.floor(this.stock[id] + 1e-9)) }
  /** faux : crochet nu, aucune vente */
  enVente(id: string) { return this.stock[id] >= 1 }
  cher(id: string) { return this.prix(id) >= this.d.facteur.seuil_refus * this.m(id).repere - 1e-9 }
  ouvert(h = this.heure) { return this.d.ouvertures.some(([a, b]) => h >= a && h < b) }
  /** heures restantes avant la fermeture du marché en cours, 0 s'il est fermé */
  jusquaFermeture() { const h = this.heure; for (const [a, b] of this.d.ouvertures) if (h >= a && h < b) return b - h; return 0 }
  plein(id: string) { return this.d.local.plein * this.m(id).cible }

  // ----- les mouvements du joueur et de la rue -----
  /** prend des unités sur le plateau ; faux s'il n'y en a pas assez */
  retirer(id: string, q = 1): boolean { if (this.stock[id] + 1e-9 < q) return false; this.stock[id] = Math.max(0, this.stock[id] - q); this.noter(id); return true }
  /** verse des unités sur le plateau */
  verser(id: string, q = 1) { this.stock[id] = Math.min(this.stock[id] + q, this.plein(id)); this.noter(id) }
  /** ôte des kilos au tas du quai ; rend ce qui a été pris */
  decharger(kg: number): number { const k = Math.max(0, Math.min(kg, this.quai)); this.quai -= k; return k }

  private noter(id: string) {
    const p = this.prix(id), avant = this.cours[id]
    if (p !== avant) { this.cours[id] = p; this.faits.push({ genre: 'saut', id, avant, apres: p }) }
    const nu = !this.enVente(id)
    if (nu !== this.creux[id]) { this.creux[id] = nu; this.faits.push({ genre: nu ? 'vide' : 'revient', id }) }
  }
  /** les faits depuis le dernier appel */
  relever(): Fait[] { if (!this.faits.length) return RIEN; const f = this.faits; this.faits = []; return f }

  /** une saisie passe sur la bascule : une fois par jour */
  saisie() {
    if (this.jourSaisie >= this.jour) return
    this.jourSaisie = this.jour; this.faits.push({ genre: 'saisie' })
    this.verser('fer', 60); this.verser('cuivre', 6); this.verser('genou', 1)
  }

  private couper(fermee: boolean) {
    if (fermee === this.coupee) return
    this.coupee = fermee; this.faits.push({ genre: 'coupure', fermee })
    // à la fermeture, chacun vient chercher la demie en plus avant que l'huile fige
    if (fermee && this.jourRuee < this.jour) { this.jourRuee = this.jour; const m = this.m('huile'); this.stock.huile = Math.max(0, this.stock.huile - m.conso * 0.5); this.noter('huile') }
  }

  private livrer() {
    const j = this.jour, L = this.d.local
    if (this.alea() < this.d.evenements.gel.par_nuit) { this.retard = L.retard_gel_jours; this.faits.push({ genre: 'gel' }) }
    const gele = this.retard > 0; if (gele) this.retard--
    const kg = { péniche: 0, convoi: 0 }
    for (const m of this.d.marchandises) {
      const l = m.livraison, du = j % l.jours === 0
      if (l.par === 'péniche' && gele) { this.reporte[m.id] ||= du; continue }
      if (!du && !this.reporte[m.id]) continue
      this.reporte[m.id] = false
      const q = Math.round(l.quantite * (0.85 + 0.3 * this.alea()))
      this.verser(m.id, q)
      if (l.par === 'péniche' || l.par === 'convoi') kg[l.par] += q * m.kg
    }
    for (const par of ['péniche', 'convoi'] as const) if (kg[par] > 0) { this.quai += kg[par]; this.faits.push({ genre: 'arrivage', par, kg: kg[par] }) }
  }

  private pas(dt: number, c: Contexte) {
    const avant = this.t, apres = avant + dt, hA = avant % 24, hB = hA + dt
    const passe = (h: number) => (hA < h && hB >= h) || hB >= h + 24
    this.t = apres
    if (this.hasard) {
      if (this.coupureTiree < this.jour) { this.coupureTiree = this.jour; c = { ...c, coupure: this.alea() < this.d.evenements.vanne_fermee.par_jour }; this.couper(c.coupure); if (this.alea() < this.d.evenements.saisie.par_jour) this.saisie() }
    } else this.couper(c.coupure)
    if (passe(this.d.local.heure_arrivage)) this.livrer()
    for (const [a] of this.d.ouvertures) if (passe(a)) this.faits.push({ genre: 'ouverture' })
    // les portefaix vident le quai de jour
    if (this.heure >= 5 && this.heure < 19) this.quai = Math.max(0, this.quai - this.d.local.portefaix_kg_par_heure * dt)
    let ouverture = 0, total = 0
    for (const [a, b] of this.d.ouvertures) { total += b - a; ouverture += Math.max(0, Math.min(hB, b) - Math.max(hA, a)) }
    if (ouverture <= 0) return
    const F = this.d.facteur
    for (const m of this.d.marchandises) {
      let q = m.conso * c.population * (ouverture / total) * (0.8 + 0.4 * this.alea())
      if (this.coupee && m.id === 'huile') q *= 1.5
      if (!m.achete && this.prix(m.id) > F.seuil_refus * m.repere) q *= 1 - F.part_refus
      this.stock[m.id] = Math.max(0, this.stock[m.id] - q); this.noter(m.id)
    }
  }

  /**
   * suit l'horloge du monde. Un petit recul (moins de deux heures) est attendu : le marché ne se
   * défait pas, il patiente. Rend les faits survenus.
   */
  avancerA(heure: number, c: Contexte): Fait[] {
    if (!this.hasard) this.couper(c.coupure)
    let d = ((heure - this.heure) % 24 + 24) % 24
    // en dessous d'une minute de jeu, rien ne bouge sur les tambours
    if (d > 22 || d < 1 / 60) return this.relever()
    while (d > 1e-4) { const p = Math.min(PAS, d); this.pas(p, c); d -= p }
    return this.relever()
  }

  // ----- sauvegarde -----
  etat() { return { v: 1, t: this.t, stock: { ...this.stock }, quai: this.quai, retard: this.retard, reporte: { ...this.reporte }, coupee: this.coupee, jourRuee: this.jourRuee, jourSaisie: this.jourSaisie, coupureTiree: this.coupureTiree, graine: this.graine } }
  reprendre(o: any) {
    if (!o || o.v !== 1) return
    this.t = o.t; Object.assign(this.stock, o.stock); this.quai = o.quai; this.retard = o.retard; this.reporte = { ...o.reporte }; this.coupee = o.coupee; this.jourRuee = o.jourRuee; this.jourSaisie = o.jourSaisie; this.coupureTiree = o.coupureTiree; this.graine = o.graine
    for (const m of this.d.marchandises) { this.cours[m.id] = this.prix(m.id); this.creux[m.id] = !this.enVente(m.id) }
    this.faits = []
  }
}

/** « 1,50 » : deux chiffres sur les tambours */
export const chiffre = (x: number) => x.toFixed(2).replace('.', ',')
