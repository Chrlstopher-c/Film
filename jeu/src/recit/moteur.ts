// Moteur du récit : des étapes, une file d'effets, des histoires de rue. Aucun accès direct au jeu : tout passe par l'hôte.
import type { ActeurVoulu, Chapitre, CibleRecit, Cond, Effet, Etape, Histoire, Hote, LigneDoc, Objectif, P3, Scenario, Textes, Val } from './types.ts'

export interface Etat { v: 1; chapitre: string; etape: string; drapeaux: Record<string, Val>; compte: { dette: number; avoir: number }; faites: string[]; chaleur: number; corps?: unknown; autres?: Record<string, unknown>; /** posés par la sauvegarde : entrée d’étape déjà jouée, compte en cours, heure, place [x, y, z, cap°] */ joue?: boolean; n?: number; heure?: number; pos?: number[] }
interface Attente { t?: number; limite?: number; promesse?: boolean; fini?: boolean; valeur?: number; suite?: (v?: number) => void; rappel?: () => void }
type Phase = 'entree' | 'jeu' | 'sortie'

export const milliers = (n: number) => { const [a, b] = (Math.round(n * 10) / 10).toString().split('.'); return a.replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + (b ? ',' + b : '') }
const duree = (t: string) => Math.min(7, Math.max(1.8, 1.1 + t.length * .055))

export class Recit {
  etat: Etat; objectif: Objectif | null = null; demarre = false
  /** indices imposés aux choix, pour les essais */
  forcer: Record<string, number> = {}
  private sc: Scenario; private tx: Textes; private hote: Hote
  private ici!: [Chapitre, Etape]; private file: Effet[] = []; private attente: Attente | null = null; private phase: Phase = 'entree'; private tour = 0
  private fond: string[][] = []; private fondT = 0
  /** secondes qui restent à la réplique en cours : une seule bouche à la fois, file et paliers confondus */ private voix = 0
  private m = { t: 0, n: 0, agi: false, charge: false, ouvert: false, cycle: -1, lance: -1, ratees: 0, dernier: -9, tenu: 0, haut: 0 }
  /** un effet de l’étape a déjà été exécuté ; dernière sauvegarde prise à un moment rejouable */ private entame = false; private repere = ''
  private coupe = false; private brume = 0; private enHistoire = false; private enScene = new Map<string, ActeurVoulu>(); private veille = 0; private paliersFroid = 1

  constructor(sc: Scenario, tx: Textes, hote: Hote) { this.sc = sc; this.tx = tx; this.hote = hote; this.etat = this.neuf() }
  private neuf(): Etat { const c = this.sc.chapitres[0]; return { v: 1, chapitre: c.id, etape: c.etapes[0].id, drapeaux: {}, compte: { dette: this.sc.depart.compte.dette, avoir: 0 }, faites: [], chaleur: 1 } }

  get etape() { return this.etat.etape }
  get drapeaux() { return this.etat.drapeaux }
  /** qui le corps abrite en ce moment, s'il est dans une étape qui le demande */
  get abri() { return this.demarre && this.phase === 'jeu' ? this.courant()[1].fin.immobile?.abriter ?? null : null }
  get chapitres() { return this.sc.chapitres.map(c => ({ id: c.id, titre: c.titre })) }
  /** 1 bien chaud, 0 figé ; ne bouge que pendant la coupure */
  get chaleur() { return this.etat.chaleur }

  demarrer() { if (!this.demarre) { this.demarre = true; this.entrer(this.etat.etape, false) } }

  /** saute à un chapitre (« ch5 ») ou à une étape (« 5.tenir ») */
  allerA(id: string, drapeaux: Record<string, Val> = {}) {
    const c = this.sc.chapitres.find(x => x.id === id) ?? this.sc.chapitres.find(x => x.etapes.some(e => e.id === id)); if (!c) { console.warn('récit : étape inconnue', id); return }
    const k = this.sc.chapitres.indexOf(c), d: Record<string, Val> = {}; for (let i = 0; i <= k; i++) Object.assign(d, this.sc.chapitres[i].drapeaux); Object.assign(d, drapeaux)
    this.etat.drapeaux = d; if (k === 0) this.etat = { ...this.neuf(), drapeaux: d }; this.etat.chaleur = 1; this.demarre = true
    let e = c.etapes.find(x => x.id === id) ?? c.etapes[0]; this.etat.chapitre = c.id
    while (e.si && !this.vrai(e.si)) { const n = c.etapes[c.etapes.indexOf(e) + 1]; if (!n) break; e = n }
    this.entrer(e.id, true)
  }
  /** jamais au milieu d’une file d’effets : la rejouer ferait payer deux fois. On rend alors le dernier repère. '' avant le départ */
  sauver() {
    if (!this.demarre) return ''
    const joue = this.phase === 'jeu' && !this.attente && !this.file.length && !this.enHistoire
    if (!joue && !(this.phase === 'entree' && !this.entame)) return this.repere
    const p = this.hote.pos()
    return this.repere = JSON.stringify({ ...this.etat, ...(joue ? { joue, n: this.m.n, pos: [p[0], p[1], p[2], this.hote.cap()] } : {}), heure: this.hote.heure(), corps: this.hote.corpsEtat(), autres: this.hote.autresEtat() })
  }
  charger(s: string) {
    try {
      const e = JSON.parse(s) as Etat; if (e?.v !== 1 || !this.trouver(e.etape)) return
      const { corps, autres, joue, n, heure, pos, ...reste } = e; this.voix = 0; this.etat = { ...this.neuf(), ...reste }; if (corps) this.hote.corpsReprendre(corps)
      // avant d'entrer : l'entrée de l'étape sauve aussitôt
      this.hote.autresReprendre(autres ?? {})
      this.demarre = true; this.entrer(e.etape, true, { joue, n, heure, pos })
    } catch (x) { console.warn('récit : sauvegarde illisible', x) }
  }
  nouveau() { this.etat = this.neuf(); this.demarre = true; this.entrer(this.etat.etape, false) }

  private trouver(id: string): [Chapitre, Etape] | null { for (const c of this.sc.chapitres) for (const e of c.etapes) if (e.id === id) return [c, e]; return null }
  private suivante(id: string): string {
    const L = this.sc.chapitres.flatMap(c => c.etapes); return L[Math.min(L.length - 1, L.findIndex(e => e.id === id) + 1)].id
  }
  private courant(): [Chapitre, Etape] { return this.ici }
  private lieu(n: string): P3 { const l = this.sc.lieux[n]; if (!l) { console.warn('récit : lieu inconnu', n); return [0, 0, 0] } return l.pos as P3 }
  private distance(n: string) { const a = this.hote.pos(), b = this.lieu(n); return Math.abs(a[1] - b[1]) > 3 ? 1e9 : Math.hypot(a[0] - b[0], a[2] - b[2]) }

  private entrer(id: string, reprise: boolean, r: Pick<Etat, 'joue' | 'n' | 'heure' | 'pos'> = {}) {
    let t = this.trouver(id); if (!t) return
    for (let i = 0; i < 90 && t[1].si && !this.vrai(t[1].si); i++) t = this.trouver(this.suivante(t[1].id))!
    const [c, e] = t, avantIci = this.ici as [Chapitre, Etape] | undefined; this.ici = t; this.etat.chapitre = c.id; this.etat.etape = e.id; this.etat.drapeaux.jours = c.jours; this.tour++
    this.file = []; this.fond = []; this.fondT = 0; this.attente = null; this.enHistoire = false; this.enScene.clear(); this.phase = r.joue ? 'jeu' : 'entree'; this.entame = false
    this.m = { t: 0, n: r.joue ? r.n ?? 0 : 0, agi: false, charge: false, ouvert: false, cycle: -1, lance: -1, ratees: 0, dernier: -9, tenu: 0, haut: 0 }
    const h = this.hote; let heure = r.heure ?? e.decor?.heure
    if (reprise) {
      const k = c.etapes.indexOf(e); for (let i = k; i >= 0 && heure === undefined; i--) heure = c.etapes[i].decor?.heure
      heure ??= this.sc.depart.heure
      // on repose le joueur au lieu de l'étape d'avant, pour qu'un « atteindre » reste à faire
      const avant = c.etapes.slice(0, k).reverse().find(x => !x.si || this.vrai(x.si)), nom = e.fin.atteindre ? avant?.lieu ?? (c === this.sc.chapitres[0] ? 'depart' : 'carrefour') : e.lieu
      if (r.pos) h.teleporter([r.pos[0], r.pos[1], r.pos[2]], r.pos[3] ?? 0); else h.teleporter(this.lieu(nom), this.sc.lieux[nom]?.cap ?? 0)
    }
    // le temps sauté s'est passé quelque part : le corps est repassé au poste, et le livret le dit
    if (!reprise && !r.joue && avantIci && e.ellipse !== false && (avantIci[0].jours !== c.jours || heure !== undefined && dansHeures((heure - h.heure() + 24) % 24, [1.5, 20]))) h.ellipse()
    if (heure !== undefined) h.fixerHeure(heure)
    const coupure = e.decor?.coupure ?? c.decor.coupure ?? false, purge = e.decor?.purge ?? c.decor.purge ?? 0
    if (coupure !== this.coupe) { this.coupe = coupure; h.coupure(coupure) }
    if (purge !== this.brume) { this.brume = purge; h.purge(purge) }
    this.regler()
    if (!r.joue) this.file.push(...(e.entree ?? []))
    this.compterCaisses(); this.publier(); this.cibler(); this.peupler(); h.sauver(this.sauver()); h.etape(e.id)
  }
  private regler() { const e = this.courant()[1]; this.hote.allure((this.etat.drapeaux.boiteux ? .68 : 1) * (this.m.charge ? e.fin.porter?.allure ?? 1 : 1)) }

  private publier() {
    const e = this.courant()[1], f = e.fin; let lieu = e.lieu
    if (f.porter) lieu = this.m.charge || this.hote.vrais() ? f.porter.vers : f.porter.de
    if (f.rythme) lieu = f.rythme.lieux[this.hote.vrais() ? this.visee(f.rythme) : Math.max(0, this.m.cycle) % f.rythme.lieux.length]
    const p = this.lieu(lieu), compte = f.rythme ?? f.porter ?? f.repeter
    let suite = ''
    if (this.phase === 'jeu') {
      // ce qui se compte se voit : sinon on attend ou l’on gèle sans le savoir
      if (compte) suite = ` (${this.m.n} sur ${compte.n})`
      else if (f.immobile) suite = ` (${Math.floor(this.m.tenu)} s sur ${f.immobile.duree})`
      if (e.froid) suite += ` Joints : ${Math.ceil(this.etat.chaleur * 10) * 10} %.`
    }
    this.objectif = { titre: e.objectif[0], texte: e.objectif[1] + suite, pos: { x: p[0], y: p[1], z: p[2] } }
    this.hote.objectif(this.objectif)
  }

  /** vrai quand rien ne parle, ne s'affiche ni ne s'exécute */
  get libre() { return this.demarre && !this.attente && !this.file.length }
  private get miniJeu() { const f = this.courant()[1].fin; return this.phase === 'jeu' && !!(f.rythme || f.porter || f.repeter || f.immobile) }

  private cibler() {
    const e = this.courant()[1], f = e.fin, L: CibleRecit[] = [], tour = this.tour
    // la cible est posée un demi-pas devant le lieu : debout dessus, on l'a devant soi
    const ci = (id: string, nom: string, lieu: string, actif: () => boolean, action = 'recit', rayon?: number) => {
      const p = this.lieu(lieu), c = this.sc.lieux[lieu]?.cap, a = (c ?? 0) * Math.PI / 180, k = c === undefined ? 0 : .2
      L.push({ id, action, nom, pos: [p[0] + Math.sin(a) * k, p[1] + 1.1, p[2] + Math.cos(a) * k], rayon: rayon ?? this.sc.lieux[lieu]?.rayon ?? 2.2, actif: () => tour === this.tour && actif() })
    }
    const jeu = () => this.libre && this.phase === 'jeu'
    if (f.agir && !(f.agir.geste && this.hote.vrais())) ci('fin', f.agir.nom, f.agir.lieu, jeu)
    if (f.repeter) ci('rep', f.repeter.nom, f.repeter.lieu, () => jeu() && this.m.n < f.repeter!.n && this.m.t - this.m.dernier >= (f.repeter!.delai ?? .5))
    // avec le module des gestes, la pelle et les caisses sont les vraies : le récit ne fait que les compter
    const vrais = this.hote.vrais()
    if (f.rythme && !vrais) f.rythme.lieux.forEach((l, i) => {
      const ici = () => this.m.ouvert && this.m.cycle % f.rythme!.lieux.length === i && this.m.lance !== this.m.cycle
      ci('lancer:' + i, `${f.rythme!.nom} ouverte : lancer`, l, () => jeu() && ici(), 'recit', 2.6)
      ci('ferme:' + i, `${f.rythme!.nom} fermée : garder la pelle`, l, () => jeu() && !ici(), 'recit', 2.6)
    })
    if (f.porter && !vrais) { ci('prendre', f.porter.prendre, f.porter.de, () => jeu() && !this.m.charge, 'recit', 2.6); ci('poser', f.porter.poser, f.porter.vers, () => jeu() && this.m.charge, 'recit', 2.6) }
    if (this.attente?.rappel) ci('repondre', 'Revenir répondre', e.lieu, () => true, 'recit', 3)
    // l'ascenseur sert toujours : une étape à pelleter peut commencer deux étages plus haut
    for (const r of this.sc.raccourcis) ci('va:' + r.id, r.nom, r.lieu, () => this.libre)
    // regarder ne passe jamais devant ce que l'étape demande
    const actions = L.slice(), pres = (c: CibleRecit, m: number) => { const p = this.hote.pos(); return Math.abs(c.pos[0] - p[0]) < m && Math.abs(c.pos[2] - p[2]) < m }
    for (const x of this.sc.examens) {
      const t = this.tx.examens[x.id]; if (!t) continue
      const c: CibleRecit = { id: 'voir:' + x.id, action: 'examiner', nom: t.nom, pos: [x.pos[0], x.pos[1] + 1.1, x.pos[2]], rayon: x.rayon ?? 1.4, actif: () => tour === this.tour && this.libre && !this.miniJeu && pres(c, 3) && (!x.si || this.vrai(x.si)) && !actions.some(a => pres(a, 1.8) && a.actif()) }
      L.push(c)
    }
    this.hote.cibles(L)
  }

  /** le joueur a utilisé une cible du récit */
  agir(id: string) {
    if (!this.demarre) return
    if (id === 'repondre') { const r = this.attente?.rappel; if (r) { this.attente = null; r(); this.cibler() } return }
    if (!this.libre) return
    if (id.startsWith('voir:')) { this.examiner(id.slice(5)); return }
    if (id.startsWith('va:')) { const r = this.sc.raccourcis.find(x => 'va:' + x.id === id); if (r) { this.hote.son('tube_pneumatique', this.lieu(r.lieu)); this.file.push({ fondu: 1, s: .5 }, { joueur: r.vers }, { fondu: 0, s: .8 }) } return }
    if (this.phase !== 'jeu') return
    const [, e] = this.courant(), f = e.fin, h = this.hote, m = this.m
    if (id === 'fin') { m.agi = true; h.geste('agir') }
    else if (id === 'rep' && f.repeter && m.t - m.dernier >= (f.repeter.delai ?? .5)) { m.dernier = m.t; m.n++; h.son('cliquet', this.lieu(f.repeter.lieu)); h.geste('agir'); this.palier(m.n); this.publier() }
    else if (id.startsWith('lancer:') && m.ouvert && m.lance !== m.cycle) { m.lance = m.cycle; m.n++; h.son('pelletage', this.lieu(f.rythme!.lieux[+id.slice(7)])); h.geste('lancer'); this.palier(m.n); this.publier() }
    else if (id.startsWith('ferme:') && f.rythme) { h.son('choc_tole', this.lieu(f.rythme.lieux[+id.slice(6)])); this.payer(.2, 'charbon au sol') }
    else if (id === 'prendre' && f.porter && !m.charge) { m.charge = true; h.son('choc_tole', this.lieu(f.porter.de)); this.regler(); this.publier() }
    else if (id === 'poser' && f.porter && m.charge) { m.charge = false; m.n++; h.son('choc_grille', this.lieu(f.porter.vers)); this.regler(); this.palier(m.n); this.publier() }
  }
  /** ce que les gestes de base annoncent : une pelletée lancée, une caisse livrée */
  evenement(action: string, pos: { x: number; y: number; z: number }, info: Record<string, any>) {
    // une caisse portée avant qu'on la demande compte aussi
    if (action === 'livraison') { this.etat.drapeaux.caisses = Math.max(+(this.etat.drapeaux.caisses ?? 0), +info.compte || 0); if (this.demarre) this.compterCaisses(); return }
    const g = this.demarre && this.phase === 'jeu' ? this.courant()[1].fin.agir : undefined
    if (g?.geste === action) { const l = this.lieu(g.lieu); if (Math.hypot(pos.x - l[0], pos.z - l[2]) < 4) this.m.agi = true; return }
    if (action !== 'pelletee' || !this.demarre || this.phase !== 'jeu') return
    const r = this.courant()[1].fin.rythme; if (!r) return
    const m = this.m, but = r.lieux[this.visee(r)], l = this.lieu(but), loin = (n: string) => { const p = this.lieu(n); return Math.hypot(pos.x - p[0], pos.z - p[2]) > 3 }
    // jetée à la mauvaise porte : sans un mot, on resterait là à charger pour rien
    if (loin(but)) { if (r.lieux.some(n => !loin(n))) this.hote.avis(`Pas cette porte. La tienne : la ${but === 'facade4' ? 'quatre' : 'trois'}.`, 'objectif'); return }
    if (!info.ouverte) { this.payer(.2, 'charbon au sol'); return }
    if (m.n >= r.n || +info.qualite < .25) return
    m.n++; this.palier(m.n); this.publier()
  }
  /** deux façades : une moitié des pelletées à chacune, dans l'ordre */
  private visee(r: NonNullable<Cond['rythme']>) { return Math.min(r.lieux.length - 1, Math.floor(this.m.n * r.lieux.length / r.n)) }
  private compterCaisses() {
    const p = this.courant()[1].fin.porter; if (!p || !this.hote.vrais()) return
    const n = Math.min(p.n, +(this.etat.drapeaux.caisses ?? 0)); if (n <= this.m.n) return
    for (let i = this.m.n + 1; i <= n; i++) this.palier(i)
    this.m.n = n; this.publier()
  }

  private examiner(id: string) {
    const t = this.tx.examens[id]; if (!t) return; let l = t.lignes
    for (const [k, v] of Object.entries(t.apres ?? {})) if (this.etat.drapeaux[k] && (k !== 'fin' || this.etat.drapeaux.fin === 'restitution')) l = v
    const p = this.hote.lire(t.nom, l.map(g => ({ g }))); if (p) p.catch(() => { }); else this.hote.avis(`${t.nom}. ${l.join(' ')}`, 'info')
  }
  private palier(n: number) { const id = this.courant()[1].paliers?.[String(n)]; if (id) this.fond.push(...(this.tx.dialogues[id] ?? [])) }

  /** passe la réplique en cours */
  passer() { this.voix = 0; if (this.attente?.t !== undefined && !this.attente.promesse) this.attente.t = 0; else this.fondT = 0 }

  private dire(l: string[]): number {
    const [q, brut] = l, texte = this.remplir(brut), d = duree(texte); this.voix = d
    if (!q) this.hote.legende(texte, d); else { const w = this.tx.qui[q]; this.hote.parole(q, w?.nom ?? q, w?.voix ?? 'postier', texte, d) }
    return d
  }
  private remplir(t: string) { return t.includes('{') ? t.replace(/\{(\w+)\}/g, (_, k) => k === 'dette' ? milliers(this.dette) : k === 'avoir' ? milliers(this.etat.compte.avoir) : String(this.etat.drapeaux[k] ?? '')) : t }
  get dette() { return this.hote.corps()?.dette ?? this.etat.compte.dette }

  private payer(th: number, motif: string) {
    const c = this.hote.corps(); if (c) { c.payer(th, motif); return }
    this.etat.compte.dette += th; this.hote.dette(th, motif, this.etat.compte.dette); this.hote.avis(`${milliers(th)} th au livret : ${motif}`, 'dette')
  }
  private gagner(th: number, motif: string) {
    const c = this.hote.corps(); if (c) { c.gagner(th, motif); return }
    this.etat.compte.dette -= th; this.hote.dette(-th, motif, this.etat.compte.dette); this.hote.avis(`${milliers(th)} th inscrits : ${motif}`, 'gain')
  }

  private vrai(c: Cond): boolean {
    if (c.non) return !this.vrai(c.non)
    if (c.drapeau !== undefined) return c.vaut !== undefined ? this.etat.drapeaux[c.drapeau] === c.vaut : !!this.etat.drapeaux[c.drapeau]
    if (c.entre) return dansHeures(this.hote.heure(), c.entre)
    return true
  }

  private promesse(p: Promise<unknown>, limite: number, suite?: (v?: number) => void) {
    const a: Attente = { promesse: true, limite, suite }; this.attente = a
    p.then(v => { a.fini = true; a.valeur = typeof v === 'number' ? v : undefined }, x => { console.warn('récit', x); a.fini = true })
  }

  private choisir(e: Effet) {
    const id = e.choix!, t = this.tx.choix[id], O = e.options ?? []
    const appliquer = (i: number) => { const o = O[i] ?? O[e.defaut ?? 0]; if (!o) return; if (o.drapeau) this.etat.drapeaux[String(o.drapeau[0])] = o.drapeau[1] as Val; this.etat.drapeaux['choix_' + id] = i; this.file.unshift(...(o.effets ?? [])) }
    if (!t) { console.warn('récit : choix inconnu', id); appliquer(e.defaut ?? 0); return }
    if (id in this.forcer) { appliquer(this.forcer[id]); return }
    const p = this.hote.choix(t.titre, t.options); if (!p) { appliquer(e.defaut ?? 0); return }
    this.promesse(p, 1e9, v => {
      if (v === undefined || v < 0) { this.attente = { rappel: () => this.choisir(e) }; this.hote.avis('La question reste posée.', 'objectif'); this.cibler() } else appliquer(v)
    })
  }

  private executer(e: Effet) {
    const h = this.hote
    if (e.ligne) { if (this.voix > 1e-6) { this.file.unshift(e); this.attente = { t: this.voix } } else this.attente = { t: this.dire(e.ligne) } }
    else if (e.dire !== undefined) { const L = this.tx.dialogues[e.dire]; if (!L) console.warn('récit : dialogue inconnu', e.dire); else this.file.unshift(...L.map(ligne => ({ ligne }))) }
    else if (e.choix !== undefined) this.choisir(e)
    else if (e.doc !== undefined) {
      const d = this.tx.documents[e.doc]; if (!d) { console.warn('récit : document inconnu', e.doc); return }
      const lignes: LigneDoc[] = d.lignes.map(l => ({ ...l, g: this.remplir(l.g), ...(l.d ? { d: this.remplir(l.d) } : {}) })), p = h.lire(d.titre, lignes, d.pied)
      if (p) this.promesse(p, 1e9); else h.avis(d.titre, 'info')
    }
    else if (e.sequence !== undefined) { const p = h.sequence(e.sequence); if (p) { this.etat.drapeaux['vu_' + e.sequence] = true; this.promesse(p, 150) } else this.file.unshift(...(e.sinon ?? [])) }
    else if (e.carton !== undefined) { const [a, b] = this.tx.cartons[e.carton] ?? ['', e.carton], sous = this.remplir(b), p = h.carton(a, sous); if (p) this.promesse(p, 10); else { h.avis(a ? `${a}. ${sous}` : sous, 'objectif'); this.attente = { t: 2 } } }
    else if (e.fondu !== undefined) { h.fondu(e.fondu, e.s ?? 1)?.catch(() => { }); this.attente = { t: e.s ?? 1 } }
    else if (e.si) this.file.unshift(...(this.vrai(e.si) ? e.alors ?? [] : e.sinon ?? []))
    else if (e.heure !== undefined) h.fixerHeure(e.heure)
    else if (e.plus !== undefined) h.fixerHeure((h.heure() + e.plus) % 24)
    else if (e.joueur !== undefined) h.teleporter(this.lieu(e.joueur), this.sc.lieux[e.joueur]?.cap ?? 0)
    else if (e.son !== undefined) h.son(e.son, e.lieu ? this.lieu(e.lieu) : null)
    else if (e.payer) this.payer(+e.payer[0], String(e.payer[1]))
    else if (e.gagner) this.gagner(+e.gagner[0], String(e.gagner[1]))
    else if (e.avoir !== undefined) { this.etat.compte.avoir = Math.round((this.etat.compte.avoir + e.avoir) * 10) / 10; h.avis(`Avoir au Magasin : ${milliers(this.etat.compte.avoir)} th`, e.avoir > 0 ? 'gain' : 'dette') }
    else if (e.drapeau) { this.etat.drapeaux[String(e.drapeau[0])] = e.drapeau[1] as Val; this.regler() }
    // au-dessus de 80 %, le poste n'injecte rien : la scène ne facture pas un fond de cuve
    else if (e.recharger) { const c = h.corps(); if (c) { if (!(c.vapeur! >= .8)) c.recharger(+e.recharger[0], e.recharger[1] as 'poste') } else if (+e.recharger[2] > 0) this.payer(+e.recharger[2], 'recharge') }
    else if (e.boire !== undefined) h.corps()?.boire(e.boire)
    else if (e.eau) h.corps()?.remplirEau?.()
    else if (e.depenser !== undefined) h.corps()?.depenser(e.depenser, .08)
    else if (e.avis !== undefined) h.avis(e.avis, 'info')
    else if (e.attendre !== undefined) this.attente = { t: e.attendre }
  }

  private condition(f: Cond, dt: number): boolean {
    const m = this.m; m.t += dt
    if (f.atteindre) return this.distance(f.atteindre) < (f.rayon ?? this.sc.lieux[f.atteindre]?.rayon ?? 2.2)
    if (f.agir) {
      if (!m.agi || f.agir.geste && this.hote.occupe()) return false
      // lance prise ou poste à sec : le geste n'a rien donné, l'étape attend qu'on se soit vraiment branché
      if (f.agir.geste === 'recharge' && this.hote.corps()?.vapeur! < .6) { m.agi = false; return false }
      return true
    }
    if (f.repeter) return m.n >= f.repeter.n
    if (f.rythme) { if (!this.hote.vrais()) this.battre(f.rythme); return m.n >= f.rythme.n }
    if (f.porter) return m.n >= f.porter.n
    if (f.immobile) {
      const i = f.immobile, tient = this.distance(i.lieu) < (i.rayon ?? 2.4) && this.hote.vitesse() < .15, avant = Math.floor(m.tenu)
      m.tenu = tient ? m.tenu + dt : Math.max(0, m.tenu - dt * 2); const n = Math.floor(m.tenu)
      // une réplique déjà dite ne se redit pas quand on a bougé puis repris
      if (n > m.haut) { m.haut = n; this.palier(n) }
      if (n !== avant) this.publier()
      return m.tenu >= i.duree
    }
    if (f.temps !== undefined) return m.t >= f.temps
    if (f.heure !== undefined) return dansHeures(this.hote.heure(), [f.heure, (f.heure + 6) % 24])
    if (f.fini) return true
    return this.vrai(f)
  }
  /** la porte du foyer : elle s'ouvre à intervalles fixes, une fenêtre manquée sur quatre coûte */
  private battre(r: NonNullable<Cond['rythme']>) {
    const m = this.m, k = Math.floor(m.t / r.periode), ouvert = m.t % r.periode >= r.periode - r.ouvert
    if (ouvert !== m.ouvert || k !== m.cycle) {
      const nouveau = k !== m.cycle, lieu = r.lieux[Math.max(0, m.cycle) % r.lieux.length]
      if (m.ouvert && m.lance !== m.cycle) { m.ratees++; if (m.ratees % 4 === 0) this.payer(1, 'façade ouverte quarante secondes') }
      if (m.ouvert) this.hote.porte(lieu, false, this.lieu(lieu))
      m.cycle = k; m.ouvert = ouvert
      if (ouvert) { const l = r.lieux[k % r.lieux.length]; this.hote.porte(l, true, this.lieu(l)) }
      if (nouveau && r.lieux.length > 1) this.publier()
    }
  }
  private geler(dt: number) {
    const f = this.sc.froid, pres = f.sources.some(s => this.distance(s) < f.rayon), avant = this.etat.chaleur
    let c = Math.min(1, Math.max(0, avant + (pres ? dt / 8 : -dt / f.duree)))
    for (const [seuil, texte] of f.paliers) if (avant > +seuil && c <= +seuil && this.paliersFroid > +seuil) { this.hote.avis(String(texte), 'danger'); this.paliersFroid = +seuil }
    if (pres && c > .8) this.paliersFroid = 1
    if (c <= 0) { this.payer(f.cout, f.motif); c = .5; this.paliersFroid = 1 }
    this.etat.chaleur = c
    if (Math.ceil(c * 10) !== Math.ceil(avant * 10)) this.publier()
  }

  private possible(h: Histoire) { return !this.etat.faites.includes(h.id) && (!h.si || this.vrai(h.si)) && (!h.heure || dansHeures(this.hote.heure(), h.heure)) }
  private histoires() {
    for (const h of this.sc.histoires) {
      if (this.distance(h.lieu) > (h.rayon ?? 3) || !this.possible(h)) continue
      this.etat.faites.push(h.id); this.enHistoire = true; this.file.push(...h.effets)
      for (const [id, a] of Object.entries(h.acteurs ?? {})) if (a) this.enScene.set(id, this.voulu(a))
      this.peupler(); return
    }
  }
  private voulu(a: (string | number)[]): ActeurVoulu { return { piece: String(a[0]), pos: this.lieu(String(a[1])), cap: +(a[2] ?? 0) } }
  private peupler() {
    const [c, e] = this.courant(), A: Record<string, (string | number)[] | null> = { ...this.sc.postes, ...c.decor.acteurs, ...e.decor?.acteurs }, M = new Map<string, ActeurVoulu>()
    for (const [id, a] of Object.entries(A)) if (a) M.set(id, this.voulu(a))
    if (e.libre) { for (const h of this.sc.histoires) if (h.acteurs && this.possible(h)) for (const [id, a] of Object.entries(h.acteurs)) if (a && !M.has(id)) M.set(id, this.voulu(a)); for (const [id, a] of this.enScene) M.set(id, a) }
    this.hote.acteurs(M)
  }

  avancer(dt: number) {
    if (!this.demarre || dt <= 0) return
    this.voix -= dt
    if (this.fond.length || this.fondT > 0) { this.fondT -= dt; if (this.fondT <= 0 && this.voix <= 1e-6 && this.fond.length) this.fondT = this.dire(this.fond.shift()!) }
    const a = this.attente
    if (a) {
      if (a.rappel) return
      if (a.promesse) { a.limite! -= dt; if (!a.fini && a.limite! > 0) return; this.attente = null; a.suite?.(a.valeur) }
      else { a.t! -= dt; if (a.t! > 0) return; this.attente = null }
      if (this.attente) return
    }
    for (let i = 0; i < 200 && this.file.length && !this.attente; i++) { this.entame = true; this.executer(this.file.shift()!) }
    if (this.attente || this.file.length) return
    const e = this.ici[1]
    if (this.enHistoire) { this.enHistoire = false; this.hote.sauver(this.sauver()); this.peupler() }
    if (this.phase === 'entree') { this.phase = 'jeu'; this.m.t = 0; this.publier() }
    if (this.phase === 'jeu') {
      if (e.froid) this.geler(dt)
      if (e.libre) { this.veille -= dt; if (this.veille <= 0) { this.veille = 1; this.peupler() } this.histoires(); if (this.file.length) return }
      if (this.condition(e.fin, dt)) {
        this.phase = 'sortie'; this.m.ouvert = false; if (e.fin.rythme && this.hote.vrais()) this.hote.poserPelle()
        this.file.push(...this.fond.map(ligne => ({ ligne })), ...(e.sortie ?? [])); this.fond = []
        if (this.m.charge) { this.m.charge = false; this.regler() }
      }
    } else if (this.phase === 'sortie') this.entrer(this.suivante(e.id), false)
  }
}

export function dansHeures(h: number, [a, b]: number[]) { return a <= b ? h >= a && h < b : h >= a || h < b }

/** contrôle des données : chaque renvoi vise quelque chose qui existe */
export function verifier(sc: Scenario, tx: Textes, sequences?: string[]): string[] {
  const err: string[] = [], lieu = (n: string | undefined, ou: string) => { if (n !== undefined && !sc.lieux[n]) err.push(`${ou} : lieu ${n}`) }
  const dial = (n: string, ou: string) => { if (!tx.dialogues[n]) err.push(`${ou} : dialogue ${n}`) }
  const effets = (L: Effet[] | undefined, ou: string) => {
    for (const e of L ?? []) {
      if (e.sequence && sequences && !sequences.includes(e.sequence)) err.push(`${ou} : séquence ${e.sequence}`)
      if (e.dire) dial(e.dire, ou); if (e.doc && !tx.documents[e.doc]) err.push(`${ou} : document ${e.doc}`); if (e.carton && !tx.cartons[e.carton]) err.push(`${ou} : carton ${e.carton}`)
      lieu(e.joueur, ou); lieu(e.lieu, ou)
      if (e.choix) { const t = tx.choix[e.choix]; if (!t) err.push(`${ou} : choix ${e.choix}`); else if (t.options.length !== e.options?.length) err.push(`${ou} : choix ${e.choix}, ${t.options.length} textes pour ${e.options?.length} options`); for (const o of e.options ?? []) effets(o.effets, ou) }
      effets(e.sinon, ou); effets(e.alors, ou)
    }
  }
  const acteurs = (a: Record<string, (string | number)[] | null> | undefined, ou: string) => { for (const v of Object.values(a ?? {})) if (v) lieu(String(v[1]), ou) }
  const ids = new Set<string>()
  for (const c of sc.chapitres) {
    acteurs(c.decor.acteurs, c.id)
    for (const e of c.etapes) {
      if (ids.has(e.id)) err.push(`étape en double : ${e.id}`); ids.add(e.id); lieu(e.lieu, e.id); acteurs(e.decor?.acteurs, e.id); effets(e.entree, e.id); effets(e.sortie, e.id)
      const f = e.fin; lieu(f.atteindre, e.id); lieu(f.agir?.lieu, e.id); lieu(f.repeter?.lieu, e.id); lieu(f.porter?.de, e.id); lieu(f.porter?.vers, e.id); lieu(f.immobile?.lieu, e.id); for (const l of f.rythme?.lieux ?? []) lieu(l, e.id)
      for (const p of Object.values(e.paliers ?? {})) dial(p, e.id)
    }
  }
  for (const h of sc.histoires) { lieu(h.lieu, h.id); acteurs(h.acteurs, h.id); effets(h.effets, h.id) }
  for (const r of sc.raccourcis) { lieu(r.lieu, r.id); lieu(r.vers, r.id) }
  acteurs(sc.postes, 'postes')
  for (const s of sc.froid.sources) lieu(s, 'froid')
  for (const x of sc.examens) if (!tx.examens[x.id]) err.push(`examen sans texte : ${x.id}`)
  for (const k of Object.keys(tx.examens)) if (!sc.examens.some(x => x.id === k)) err.push(`examen sans lieu : ${k}`)
  for (const [k, L] of Object.entries(tx.dialogues)) for (const [q] of L) if (q && !tx.qui[q]) err.push(`${k} : personne ${q}`)
  return err
}
