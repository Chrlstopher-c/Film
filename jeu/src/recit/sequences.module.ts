// Lecteur de séquences : des plans filmés dans le quartier, avec leur heure, leur état du réseau, leurs acteurs et leurs sons.
// Tout ce qui est touché (caméra, temps, lumières, acteurs) est rendu à l'état exact à la fin ou quand le joueur passe.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Acteur, Sequences } from '../noyau/services'
import type { Piece } from '../rendu/piece'
import type { Exemplaire } from '../rendu/lots'
import type { Source } from '../rendu/moteur'
import { creerPrise, main, type Cote } from '../monde/pieces-outils'
import { PELLE_AU_BRAS } from '../monde/pieces-citees'
import { creerCharge } from '../monde/pieces-outils'
import { Fabrique } from '../rendu/fabrique'
import { FOYERS, point } from '../monde/plan'
import { plan as quartier } from '../monde/chargeur'
import brut from '../../donnees/sequences.json'
import { controler, courbe, dureeDe, fovDe, lettres, tremble, trajet, type ActeurDef, type Boite, type Donnees, type Evt, type LampeDef, type PlanFilm, type Pli, type Point, type SequenceDef, type V3 } from './sequences'

export interface LecteurSequences extends Sequences {
  liste(): { id: string; titre: string; duree: number }[]
  /** contrôle les trajectoires sans jouer ; rend les défauts trouvés */ verifier(id?: string): Promise<string[]>
  /** temps écoulé et plan en cours, pour les outils */ etat(): { id: string; t: number; total: number; plan: string; duree: number } | null
}

const HAUT = new THREE.Vector3(0, 1, 0), RAD = Math.PI / 180, AXE = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 1, 0), z: new THREE.Vector3(0, 0, 1) }
const DEF = brut as unknown as Donnees

interface Figurant {
  id: string; def: ActeurDef; piece: Piece; ex: Exemplaire; foule: Acteur | null; pos: THREE.Vector3; cap: number; echelle: THREE.Vector3; vise: THREE.Vector3 | null; vitesse: number; cycle: string; cadence: number; parle: number
  /** la pelletée sur le fer, quand l'acteur est une pelle */ houille?: Exemplaire
  /** déplacement d'objet à durée fixe */ de: THREE.Vector3; a: THREE.Vector3; tm: number; dm: number
  /** changement d'échelle */ e0: THREE.Vector3; e1: THREE.Vector3; te: number; de_: number
  plis: { os: string; deg: number; d0: number; d1: number; axe: 'x' | 'y' | 'z' }[]; tp: number; dp: number; tourne: number; axe: 'x' | 'y' | 'z'; angle: number
  /** temps dans le cycle, tenu ici pour que deux lectures soient identiques */ ta: number; emprunte: boolean
}
interface Etincelle { ex: Exemplaire; p: THREE.Vector3; v: THREE.Vector3; vie: number }
interface Jet { t: number; fin: number; pas: number; fais: () => void }
interface Sauvegarde { heure: number; courant: number; tension: number; purge: number; minuterie: boolean; tenue: boolean; bloque: boolean; visible: boolean; expo: number; auto: boolean; cle: number; halo: number; voile: number; bande: number; fov: number; loin: number; porteeBrume: number; pos: THREE.Vector3; quat: THREE.Quaternion; haut: THREE.Vector3 }

class Lecteur {
  enCours: string | null = null
  private heure = 12; private seq: SequenceDef | null = null; private plan: PlanFilm | null = null; private i = 0; private t = 0; private total = 0; private jeton = 0; private resoudre: (() => void) | null = null; private av: Sauvegarde | null = null
  private acteurs = new Map<string, Figurant>(); private lampesSeq: Source[] = []; private lampesPlan: Source[] = []; private evts: Evt[] = []; private k = 0; private jets: Jet[] = []
  private cam: THREE.Vector3[] = []; private vise: THREE.Vector3[] = []; private c = new THREE.Vector3(); private v = new THREE.Vector3(); private w = new THREE.Vector3(); private bruit = new THREE.Vector3(); private secousse = 0
  private zones: number[][] = []; private vol: { lampes: Uint8Array; fumee: Uint8Array } | null = null; private charges = new Map<Exemplaire, number>(); private veilles = new Map<any, any>()
  private braises: Etincelle[] = []; private ib = 0; private volets: { blancs: Exemplaire[]; noirs: Exemplaire[]; images: string[][]; lampe: Source } | null = null
  private bouton: HTMLButtonElement | null = null; private touche = (e: KeyboardEvent) => { if (['Escape', 'Enter', 'NumpadEnter'].includes(e.code) && !e.repeat && !this.jeu.pause) { e.preventDefault(); e.stopImmediatePropagation(); this.passer() } }
  private invitation = false
  constructor(private jeu: Jeu) { }

  liste() { return Object.entries(DEF.sequences).map(([id, s]) => ({ id, titre: s.titre, duree: dureeDe(s) })) }
  etat() { return this.enCours && this.plan ? { id: this.enCours, t: this.total + this.t, total: dureeDe(this.seq!), plan: this.plan.nom, duree: this.plan.duree } : null }

  async jouer(id: string): Promise<void> {
    const s = DEF.sequences[id]; if (!s) { console.warn(`séquence inconnue : ${id}`); return }
    if (this.enCours) this.passer()
    this.enCours = id; const jeton = ++this.jeton; const fin = new Promise<void>(r => { this.resoudre = r })
    try {
      const pieces = await this.preparer(id, s); if (jeton !== this.jeton) return fin
      this.demarrer(id, s, pieces)
    } catch (e) { console.error(`séquence ${id}`, e); this.passer() }
    return fin
  }

  passer() {
    if (!this.enCours) return
    const id = this.enCours; this.jeton++; this.enCours = null; if (this.av) this.rendre()
    const r = this.resoudre; this.resoudre = null; this.seq = this.plan = null; this.jeu.bus.dire('sequence', { id, debut: false }); r?.()
  }

  // distance jusqu'à laquelle la brume s'accumule ; le moteur n'a pas encore de réglage public
  private porteeBrume(v?: number): number { const u = (this.jeu.moteur as any).m?.brume?.uniforms?.uLoin; if (!u) return 260; if (v !== undefined) u.value = v; return u.value }

  // --- préparation des pièces (asynchrone, avant de toucher à quoi que ce soit)
  private async piece(nom: string) { return this.jeu.monde.piece(nom) }
  private absente(nom: string) { return this.jeu.monde.absentes.includes(nom) }
  private utile(d: { si_absent?: string; sans_service?: string }) { return (!d.si_absent || this.absente(d.si_absent)) && (!d.sans_service || !(this.jeu.services as any)[d.sans_service]) }
  private fabriquer(nom: string, boites: Boite[]): Piece {
    let p = this.jeu.monde.pieces.get(nom); if (p) return p
    const F = new Fabrique(); for (const [x, y, z, l, h, pr, mat] of boites) F.boite(x, y, z, l, h, pr, mat)
    p = F.finir(nom, 'objet')
    // les matières qui brûlent ou éclairent lisent leur force dans le quatrième canal
    const col = p.attributs.aCol.array as Uint8Array; for (let i = 0; i < F.m.length; i++) if (F.m[i] >= 35 && F.m[i] <= 39) col[i * 4 + 3] = 255
    this.jeu.monde.pieces.set(nom, p); return p
  }
  private async preparer(id: string, s: SequenceDef) {
    if (Object.values(s.acteurs ?? {}).some(d => d.piece === 'pelle_charbon')) { const p = await this.piece('tas_charbon'); this.tas = this.absente('tas_charbon') ? null : p }
    const m = new Map<string, { piece: Piece; echelle: number }>()
    for (const [n, d] of Object.entries(s.acteurs ?? {})) {
      for (const x of [d.si_absent, (d.pos as any)?.p]) if (x) await this.piece(x)
      // un accessoire à la fois « piece » et « boites » : la pièce si son .bin est là, les boîtes sinon
      if (d.boites && d.piece) { const p = await this.piece(d.piece); if (!this.absente(d.piece)) { m.set(n, { piece: p, echelle: d.echelle ?? 1 }); continue } }
      if (d.boites || d.texte) { m.set(n, { piece: this.fabriquer(`seq:${id}:${n}`, d.boites ?? lettres(d.texte!, d.corps ?? .1, d.mat ?? 40, d.relief)), echelle: d.echelle ?? 1 }); continue }
      if ((d as any).volets || !d.piece) continue
      let p = await this.piece(d.piece), echelle = d.echelle ?? 1
      if (this.absente(d.piece) && d.repli) { p = await this.piece(d.repli); echelle = d.echelle_repli ?? echelle }
      if (d.pose || s.plans.some(pl => pl.evts?.some(e => e[1] === 'plie' && e[2] === n))) p = this.posable(p, `seq:${id}:${n}`)
      m.set(n, { piece: p, echelle })
    }
    for (const pl of s.plans) for (const q of [...pl.cam, ...pl.vise]) { const a = q as any; if (!Array.isArray(a) && a.p) await this.piece(a.p) }
    return m
  }

  /** copie d'une pièce avec une image de plus, écrite ici : bras levé, dos penché */
  private posable(p: Piece, nom: string): Piece {
    let q = this.jeu.monde.pieces.get(nom); if (q) return q
    if (!p.matrices) return p
    const w = p.os.length * 3, lignes = p.matrices.length / (w * 4), F = new Float32Array((lignes + 1) * w * 4); F.set(p.matrices); F.set(p.matrices.subarray(w * 4, w * 8), lignes * w * 4)
    const t = new THREE.DataTexture(F, w, lignes + 1, THREE.RGBAFormat, THREE.FloatType); t.needsUpdate = true
    q = { ...p, nom, matrices: F, mouvement: t, clips: [...p.clips, { nom: 'pose_seq', debut: lignes - 1, images: 1, ips: 1, boucle: true, avance: 0, duree: 1 }] }
    this.jeu.monde.pieces.set(nom, q); return q
  }
  private m4(F: Float32Array, k: number, out: THREE.Matrix4) { return out.set(F[k], F[k + 1], F[k + 2], F[k + 3], F[k + 4], F[k + 5], F[k + 6], F[k + 7], F[k + 8], F[k + 9], F[k + 10], F[k + 11], 0, 0, 0, 1) }
  private plier(f: Figurant, k: number) {
    const p = f.piece, c = p.clips.find(x => x.nom === 'pose_seq'); if (!c || !p.matrices) return
    const n = p.os.length, w = n * 12, F = p.matrices, base = p.clips.find(x => x.nom === (f.def.cycle ?? 'repos')) ?? p.clips[0], src = (1 + base.debut + Math.min(base.images - 1, Math.floor((f.def.fige ?? 0) * base.ips))) * w, dst = (1 + c.debut) * w
    F.copyWithin(dst, src, src + w)
    const R = new THREE.Matrix4(), T = new THREE.Matrix4(), M = new THREE.Matrix4(), piv = new THREE.Vector3()
    for (const pli of f.plis) {
      const b = p.os.findIndex(o => new RegExp(`^(${pli.os})$`).test(o.nom)); if (b < 0) continue
      const deg = pli.d0 + (pli.d1 - pli.d0) * k; if (!deg) continue
      piv.set(p.os[b].pos[0], p.os[b].pos[1], p.os[b].pos[2]).applyMatrix4(this.m4(F, dst + b * 12, M))
      R.makeTranslation(piv.x, piv.y, piv.z).multiply(T.makeRotationAxis(AXE[pli.axe], deg * RAD)).multiply(T.makeTranslation(-piv.x, -piv.y, -piv.z))
      for (let i = 0; i < n; i++) {
        let j = i, dedans = false; while (j > 0) { if (j === b) { dedans = true; break } j = p.os[j].parent }
        if (!dedans) continue
        this.m4(F, dst + i * 12, M).premultiply(R); const e = M.elements, o = dst + i * 12
        for (let r = 0; r < 3; r++) for (let col = 0; col < 4; col++) F[o + r * 4 + col] = e[col * 4 + r]
      }
    }
    p.mouvement!.needsUpdate = true
  }

  // --- début et fin
  private demarrer(id: string, s: SequenceDef, pieces: Map<string, { piece: Piece; echelle: number }>) {
    const jeu = this.jeu, m = jeu.moteur, j = jeu.jour, c = m.camera
    this.av = { heure: j.heure, courant: j.courant, tension: j.tension, purge: j.purge, minuterie: jeu.minuterie, tenue: jeu.cameraTenue, bloque: jeu.joueur.bloque, visible: jeu.joueur.ex.visible, expo: m.exposition, auto: m.expoAuto, cle: m.cle, halo: m.halo, voile: m.voile, bande: m.bande, fov: c.fov, loin: jeu.magasin.loin, porteeBrume: this.porteeBrume(), pos: c.position.clone(), quat: c.quaternion.clone(), haut: c.up.clone() }
    this.seq = s; jeu.cameraTenue = true; jeu.joueur.bloque = true; jeu.joueur.vitesse = 0; jeu.minuterie = false; m.expoAuto = true
    for (const [n, d] of Object.entries(s.acteurs ?? {})) if (this.utile(d)) this.creer(n, d, pieces.get(n))
    this.lampesSeq = this.allumer(s.lampes)
    const ihm = jeu.services.ihm; if (ihm) ihm.cinema(true)
    // l'interface porte l'invite « Passer » ; sans elle, un bouton à nous
    this.invitation = !!ihm
    if (ihm) this.inviter()
    else { this.bouton = document.createElement('button'); this.bouton.textContent = 'Passer (Échap)'; this.bouton.style.cssText = 'position:fixed;right:18px;bottom:16px;z-index:50;pointer-events:auto;background:#140f0bcc;color:#d9cba8;border:1px solid #8a6a34;padding:7px 14px;font:13px serif;cursor:pointer'; this.bouton.onclick = () => this.passer(); document.body.appendChild(this.bouton) }
    addEventListener('keydown', this.touche, true)
    jeu.bus.dire('sequence', { id, debut: true })
    this.i = 0; this.t = 0; this.total = 0; this.ouvrir(0); this.appliquer(0)
  }

  private rendre() {
    const jeu = this.jeu, m = jeu.moteur, j = jeu.jour, c = m.camera, a = this.av!; this.av = null
    removeEventListener('keydown', this.touche, true); this.bouton?.remove(); this.bouton = null
    this.remettre(); this.congedier()
    for (const e of this.braises) e.ex.lot.retirer(e.ex); this.braises = []; this.ib = 0
    if (this.volets) { for (const e of [...this.volets.blancs, ...this.volets.noirs]) e.lot.retirer(e); this.eteindreLampes([this.volets.lampe]); this.volets = null }
    this.eteindreLampes(this.lampesSeq); this.eteindreLampes(this.lampesPlan); this.lampesSeq = []; this.lampesPlan = []; this.jets = []; this.evts = []; this.secousse = 0
    this.rallumer()
    j.heure = a.heure; j.courant = a.courant; j.tension = a.tension; j.purge = a.purge; jeu.minuterie = a.minuterie; this.lumiere(a.heure)
    jeu.cameraTenue = a.tenue; jeu.joueur.bloque = a.bloque; jeu.joueur.ex.visible = a.visible
    jeu.magasin.loin = a.loin; this.porteeBrume(a.porteeBrume); m.exposition = a.expo; m.expoAuto = a.auto; m.cle = a.cle; m.halo = a.halo; m.voile = a.voile; m.bande = a.bande
    c.fov = a.fov; c.position.copy(a.pos); c.quaternion.copy(a.quat); c.up.copy(a.haut); c.updateProjectionMatrix(); m.couper()
    if (this.invitation) { jeu.services.ihm?.invite(null); this.invitation = false }
    jeu.services.ihm?.cinema(false)
  }

  /** redite à chaque image : un autre module peut avoir effacé l'invite */
  private inviter() {
    const ihm = this.jeu.services.ihm; if (!ihm) return
    ihm.invite('Passer', ihm.racine.dataset.mode === 'manette' ? 'Start' : 'Entrée')
  }

  /** éclaire comme à l'heure demandée, sans la changer pour le reste du monde : la simulation n'a pas à rejouer sa journée */
  private lumiere(heure: number) {
    const jeu = this.jeu, j = jeu.jour, vraie = j.heure
    j.heure = heure; j.appliquer(jeu.moteur, 0, jeu.temps); j.heure = vraie
    jeu.monde.courant = j.lampes; jeu.monde.foyers = j.foyers
    for (const s of jeu.moteur.sources) if (!s.dynamique) s.niveau = FOYERS.has(s.groupe) ? j.foyers : j.lampes
  }
  private congedier() {
    const F = this.jeu.services.foule
    for (const f of this.acteurs.values()) { if (f.emprunte) f.foule?.relacher(); else if (f.foule) F?.retirer(f.foule); else f.ex.lot.retirer(f.ex); f.houille?.lot.retirer(f.houille) }
    this.acteurs.clear()
  }

  // --- acteurs et objets
  private creer(id: string, d: ActeurDef, pr?: { piece: Piece; echelle: number }) {
    const vol = (d as any).volets
    if (vol) { this.monterVolets(d, vol); return }
    if (!pr) return
    const pos = this.lieu(d.pos, new THREE.Vector3()); this.auSol(pos, d)
    let cap = (d.cap ?? 0) * RAD; if (d.vers) { const q = this.lieu(d.vers, new THREE.Vector3()); cap = Math.atan2(q.x - pos.x, q.z - pos.z) }
    if ((d.pos as any).p && !d.vers) cap += (this.poseDe(d.pos as any)?.p.l ?? 0) * RAD
    let foule: Acteur | null = null, ex: Exemplaire | null = null
    const F = this.jeu.services.foule
    let emprunte = false
    if (F && !d.boites && !d.texte && !d.tenu) try {
      // un habitant de cette pièce tout près est pris à sa vie, sinon on en crée un hors simulation
      if (d.emprunte) { foule = F.emprunter(pr.piece.nom, pos); emprunte = !!foule }
      foule ??= F.creer(pr.piece.nom, id, pos.clone(), cap); ex = foule.pose.ex
    } catch (e) { console.warn(`acteur ${id} hors foule`, String(e)) }
    ex ??= this.jeu.magasin.lot(pr.piece).ajouter(); ex.fixe = false
    const f: Figurant = { id, def: d, piece: ex.lot.piece, ex, foule, pos, cap, echelle: new THREE.Vector3().setScalar(pr.echelle), vise: null, vitesse: 0, cycle: '', cadence: d.cadence ?? 1, parle: 0, de: new THREE.Vector3(), a: new THREE.Vector3(), tm: 0, dm: 0, e0: new THREE.Vector3(), e1: new THREE.Vector3(), te: 0, de_: 0, plis: (d.pose ?? []).map(([os, deg, axe]) => ({ os, deg, d0: deg, d1: deg, axe: axe ?? 'x' })), tp: 0, dp: 0, tourne: 0, axe: 'z', angle: 0, ta: 0, emprunte }
    ex.visible = !d.cache
    if (f.piece.clips.some(c => c.nom === 'pose_seq')) this.plier(f, 1)
    this.cycleDe(f, d.cycle ?? 'repos', true)
    this.acteurs.set(id, f); this.placer(f)
  }
  private auSol(p: THREE.Vector3, d: ActeurDef) { if (d.boites || d.texte || d.tenu) return; const s = this.jeu.monde.collisions.sol(p.x, p.y + .6, p.z, 1.2); if (s !== null) p.y = s }
  private cycleDe(f: Figurant, nom: string, net = false) {
    if (f.plis.length && (nom === (f.def.cycle ?? 'repos'))) nom = 'pose_seq'
    if (f.cycle === nom) return
    const c = f.piece.clips
    if (!c.some(x => x.nom === nom)) nom = c.some(x => x.nom === 'repos') ? 'repos' : c[0]?.nom ?? nom
    f.cycle = nom; f.ex.jouer(nom, net ? 0 : .3); f.foule?.jouer(nom)
    // départ décalé d'un acteur à l'autre, toujours le même
    const k = f.ex.lot.piece.clips.find(x => x.nom === nom), d = k?.duree ?? 1
    // un geste joué une fois part de son début
    f.ta = f.def.fige !== undefined && nom === (f.def.cycle ?? 'repos') ? f.def.fige : k && !k.boucle ? 0 : f.def.depart ?? (this.acteurs.size * .618 % 1) * d
    f.ex.ta = f.ta % d
  }
  private placer(f: Figurant) {
    const M = this.mat, T = this.mat2
    if (f.def.tenu) {
      const h = this.acteurs.get(f.def.tenu[0]); if (!h) return
      // une vraie pièce se tient par sa prise, à la main du porteur ; sa pelle au bras suffit à qui en a une
      if (f.def.piece && f.piece.nom === f.def.piece) {
        if (f.def.piece === 'pelle_charbon' && h.piece.os.some(o => PELLE_AU_BRAS.includes(o.nom))) { f.ex.visible = false; return }
        const cote: Cote | null = /main_-1|poignet_D/.test(f.def.tenu[1]) ? 'droite' : /main_1|poignet_G/.test(f.def.tenu[1]) ? 'gauche' : null
        if (cote && main(h.piece, cote)) { this.matriceDe(h, M); this.prendre(f.ex, h.ex, M, cote, f.def.piece === 'pelle_charbon'); if (f.def.piece === 'pelle_charbon') this.garnir(f, h); f.pos.set(f.ex.cx, f.ex.cy, f.ex.cz); return }
      }
      const p = h.piece, b = p.os.findIndex(o => new RegExp(`^(${f.def.tenu![1]})$`).test(o.nom)), c = h.ex.a
      this.matriceDe(h, M)
      if (b >= 0 && p.matrices && c) { this.m4(p.matrices, (1 + c.debut + Math.min(c.images - 1, Math.floor(h.ex.ta * c.ips))) * p.os.length * 12 + b * 12, T); M.multiply(T).multiply(T.makeTranslation(p.os[b].pos[0], p.os[b].pos[1], p.os[b].pos[2])) }
      f.pos.setFromMatrixPosition(M); M.multiply(T.makeRotationY(f.cap)); f.ex.matrice(M.scale(f.echelle)); return
    }
    this.matriceDe(f, M)
    if (f.angle) M.multiply(T.makeRotationAxis(AXE[f.axe], f.angle))
    f.ex.matrice(M)
  }
  private prendre = creerPrise()
  private tas: Piece | null = null; private charger = creerCharge()
  private garnir(f: Figurant, h: Figurant) {
    if (!f.houille && this.tas) { f.houille = this.jeu.magasin.lot(this.tas).ajouter(); f.houille.fixe = false }
    if (f.houille) this.charger(f.houille, f.ex, h.ex)
  }
  private mat = new THREE.Matrix4(); private mat2 = new THREE.Matrix4(); private q = new THREE.Quaternion()
  private matriceDe(f: Figurant, M: THREE.Matrix4) { return M.compose(f.pos, this.q.setFromAxisAngle(HAUT, f.cap), f.echelle) }

  private animer(f: Figurant, dt: number) {
    if (f.vise) {
      const dx = f.vise.x - f.pos.x, dz = f.vise.z - f.pos.z, l = Math.hypot(dx, dz), pas = f.vitesse * dt
      if (l <= pas || l < .02) { f.pos.copy(f.vise); f.vise = null; this.cycleDe(f, f.def.cycle ?? 'repos') }
      else { f.pos.x += dx / l * pas; f.pos.z += dz / l * pas; let d = Math.atan2(dx, dz) - f.cap; d = Math.atan2(Math.sin(d), Math.cos(d)); f.cap += d * Math.min(1, dt * 5); this.cycleDe(f, 'marche') }
    }
    if (f.dm) { f.tm += dt; const k = courbe(f.tm / f.dm, 'doux'); f.pos.lerpVectors(f.de, f.a, k); if (f.tm >= f.dm) f.dm = 0 }
    if (f.de_) { f.te += dt; const k = courbe(f.te / f.de_, 'doux'); f.echelle.lerpVectors(f.e0, f.e1, k); if (f.te >= f.de_) f.de_ = 0 }
    if (f.dp) { f.tp += dt; this.plier(f, courbe(f.tp / f.dp, 'doux')); if (f.tp >= f.dp) f.dp = 0 }
    if (f.tourne) f.angle += f.tourne * RAD * dt
    if (f.parle > 0 && (f.parle -= dt) <= 0) this.cycleDe(f, f.def.cycle ?? 'repos')
    const c = f.ex.a, fixe = f.def.fige !== undefined && f.cycle === (f.def.cycle ?? 'repos')
    const k = fixe ? 0 : f.cycle === 'marche' && c ? f.vitesse * c.duree / ((c.avance || 1.3) * f.echelle.y) : f.cadence
    // la foule fait avancer ses figurants ; les autres avancent ici
    if (!f.foule) f.ex.avancer(dt, k)
    if (c) { f.ta += dt * k; f.ta = c.boucle ? f.ta % c.duree : Math.min(f.ta, c.duree - 1e-3); f.ex.ta = f.ta }
    if (f.foule) {
      // le figurant de la foule est tenu à la même place, pour ses lampes comme pour son corps
      if (f.foule.placer) f.foule.placer(f.pos, f.cap, f.echelle.y)
      else { const a = f.foule as any; a.pos.copy(f.pos); a.cap = f.cap; a.bx = a.cx = f.pos.x; a.by = a.cy = f.pos.y; a.bz = a.cz = f.pos.z; a.taille = f.echelle.y }
    }
    this.placer(f)
  }

  // --- lieux
  private poseDe(q: { p?: string; rang?: number; pres?: [number, number] }) {
    let mieux: (typeof this.jeu.monde.poses)[number] | undefined, d = 1e9
    for (const o of this.jeu.monde.poses) { if (o.p.p !== q.p || (q.rang !== undefined && o.p.o?.rang !== q.rang)) continue; const k = q.pres ? Math.hypot(o.p.x - q.pres[0], o.p.z - q.pres[1]) : 0; if (k < d) { d = k; mieux = o } }
    return mieux
  }
  private lieu(q: Point, out: THREE.Vector3): THREE.Vector3 {
    if (Array.isArray(q)) return out.set(q[0], q[1], q[2])
    const l = q.l ?? [0, 0, 0], tourner = (x: number, y: number, z: number, cap: number) => out.set(x + l[0] * Math.cos(cap) + l[2] * Math.sin(cap), y + l[1], z - l[0] * Math.sin(cap) + l[2] * Math.cos(cap))
    if (q.act) { const f = this.acteurs.get(q.act); if (f) return tourner(f.pos.x, f.pos.y, f.pos.z, f.cap) }
    if (q.veh) { const c = this.jeu.services.trafic?.vehicules.find(v => v.nom.includes(q.veh!)); if (c) return out.set(c.pos.x + l[0], c.pos.y + l[1], c.pos.z + l[2]) }
    if (q.a) {
      const r = this.jeu.monde.chercher(q.a, r => (!q.p || r.pose.p.p === q.p) && (q.rang === undefined || r.pose.p.o?.rang === q.rang) && Object.entries(q.filtre ?? {}).every(([k, v]) => r.info[k] === v))
      if (q.pres) r.sort((a, b) => Math.hypot(a.pos.x - q.pres![0], a.pos.z - q.pres![1]) - Math.hypot(b.pos.x - q.pres![0], b.pos.z - q.pres![1]))
      if (r[0]) return tourner(r[0].pos.x, r[0].pos.y, r[0].pos.z, (r[0].pose.p.l ?? 0) * RAD)
    } else if (q.p) {
      const o = this.poseDe(q)
      if (o) {
        // un volume de secours qui n'est pas un bâtiment est centré : sa façade est à une demi-profondeur devant l'origine
        const g = quartier.gabarits[q.p], dz = this.absente(q.p) && g && g.genre !== 'batiment' ? g.dims[1] / 2 : 0
        const [x, y, z] = point(o.m, [l[0], l[1], l[2] + dz]); return out.set(x, y, z)
      }
    }
    return q.sinon ? this.lieu(q.sinon, out) : out.set(0, 2, 0)
  }

  // --- lampes d'appoint
  private allumer(L?: LampeDef[]): Source[] {
    return (L ?? []).filter(d => this.utile(d)).map(d => { const s: Source = { pos: this.lieu(d.pos, new THREE.Vector3()), dir: null, cos: -1, couleur: new THREE.Vector3(...(d.couleur ?? [1, .6, .26])), candela: d.candela, portee: d.portee ?? 8, rayon: .08, dynamique: true, ombre: false, groupe: 'sequence', niveau: 1 }; this.jeu.moteur.sources.push(s); return s })
  }
  private eteindreLampes(L: Source[]) { if (L.length) this.jeu.moteur.sources = this.jeu.moteur.sources.filter(s => !L.includes(s)) }

  // --- coupure rue par rue : sources, lumière cuite, fenêtres, verres des lampes
  private dans(x: number, z: number) { return this.zones.some(a => x >= a[0] && x < a[2] && z >= a[1] && z < a[3]) }
  private eteindre(zone: number[]) {
    this.zones.push(zone)
    const m = this.jeu.moteur, L = m.u.tLampes.value, F = m.u.tFumee.value
    if (L.image.depth > 1) {
      this.vol ??= { lampes: (L.image.data as Uint8Array).slice(), fumee: (F.image.data as Uint8Array).slice() }
      for (const [tex, canal, fois] of [[L, 0, 1], [F, 1, 2]] as const) {
        const { width: X, height: Y, depth: Z, data } = tex.image, c = m.u.uCellule.value * fois, o = m.u.uVolOrg.value
        const i0 = Math.max(0, Math.floor((zone[0] - o.x) / c)), i1 = Math.min(X, Math.ceil((zone[2] - o.x) / c)), k0 = Math.max(0, Math.floor((zone[1] - o.z) / c)), k1 = Math.min(Z, Math.ceil((zone[3] - o.z) / c))
        for (let k = k0; k < k1; k++) for (let j = 0; j < Y; j++) for (let i = i0; i < i1; i++) (data as Uint8Array)[(i + X * (j + Y * k)) * 4 + canal] = 0
        tex.needsUpdate = true
      }
    }
    const foyer = (p: Piece) => /brasero|forge|chaudiere|coulerie/.test(p.nom) || p.lampes.some(l => FOYERS.has(l.groupe))
    for (const lot of this.jeu.magasin.lots.values()) {
      if (!lot.ex.length || foyer(lot.piece)) continue
      let tous = true
      for (const e of lot.ex) if (this.dans(e.m[3], e.m[11])) { if (!this.charges.has(e)) { this.charges.set(e, e.charge); e.charge = .0011 } } else tous = false
      if (tous) for (const mat of [(lot as any).mo, (lot as any).mv]) if (mat?.uniforms?.uVeille && !this.veilles.has(mat)) { this.veilles.set(mat, mat.uniforms.uVeille); mat.uniforms.uVeille = { value: 0 } }
    }
  }
  private rallumer() {
    if (this.vol) { const u = this.jeu.moteur.u; (u.tLampes.value.image.data as Uint8Array).set(this.vol.lampes); (u.tFumee.value.image.data as Uint8Array).set(this.vol.fumee); u.tLampes.value.needsUpdate = u.tFumee.value.needsUpdate = true; this.vol = null }
    for (const [e, c] of this.charges) e.charge = c; this.charges.clear()
    for (const [mat, u] of this.veilles) mat.uniforms.uVeille = u; this.veilles.clear(); this.zones = []
  }

  // --- braises et étincelles : des grains incandescents qui retombent
  private lancerBraise(p: THREE.Vector3, d: V3, vif: number) {
    const N = 90
    if (this.braises.length < N) { const e = this.jeu.magasin.lot(this.fabriquer('seq:braise', [[0, 0, 0, .016, .016, .016, 35]])).ajouter(); e.fixe = false; this.braises.push({ ex: e, p: new THREE.Vector3(), v: new THREE.Vector3(), vie: 0 }) }
    const b = this.braises[this.ib++ % this.braises.length], h = (n: number) => { const x = Math.sin(this.ib * 12.9898 + n * 78.233) * 43758.5453; return x - Math.floor(x) - .5 }
    b.p.copy(p); b.v.set(d[0] + h(1) * vif, d[1] + h(2) * vif, d[2] + h(3) * vif); b.vie = .5 + (h(4) + .5) * .5
  }
  private braiser(dt: number) {
    for (const b of this.braises) {
      b.ex.visible = b.vie > 0; if (!b.ex.visible) continue
      b.vie -= dt; b.v.y -= 9.8 * dt; b.p.addScaledVector(b.v, dt); if (b.p.y < .02) { b.v.y *= -.3; b.p.y = .02 }
      const l = Math.max(1, b.v.length() * 1.6); this.mat.compose(b.p, this.q.setFromUnitVectors(AXE.z, this.w.copy(b.v).normalize()), this.v.set(1, 1, l))
      b.ex.matrice(this.mat); b.ex.rayon = 1; b.ex.charge = .4 + 2 * Math.max(0, b.vie)
    }
  }

  // --- mur de volets : 19 sur 19, noirs ou éclairés
  private monterVolets(d: ActeurDef, v: { pas: number; images: string[][] }) {
    const n = v.images[0].length, c = v.pas * .86, blanc = this.fabriquer('seq:volet_blanc', [[0, 0, 0, c, c, .012, 36]]), noir = this.fabriquer(`seq:volet_noir`, [[0, 0, 0, c, c, .012, 4]])
    const pos = this.lieu(d.pos, new THREE.Vector3()), cap = (d.cap ?? 0) * RAD, blancs: Exemplaire[] = [], noirs: Exemplaire[] = []
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) for (const [p, L] of [[blanc, blancs], [noir, noirs]] as const) { const e = this.jeu.magasin.lot(p).ajouter(), x = (i - (n - 1) / 2) * v.pas; e.fixe = false; e.placer(pos.x + x * Math.cos(cap), pos.y + (n - 1 - j) * v.pas, pos.z - x * Math.sin(cap), cap); e.rayon = 1; e.visible = false; e.charge = .16; L.push(e) }
    const lampe: Source = { pos: pos.clone().add(new THREE.Vector3(Math.sin(cap) * 1.2, n * v.pas / 2, Math.cos(cap) * 1.2)), dir: null, cos: -1, couleur: new THREE.Vector3(1, .78, .5), candela: 0, portee: 11, rayon: .5, dynamique: true, ombre: true, groupe: 'sequence', niveau: 1 }
    this.jeu.moteur.sources.push(lampe); this.volets = { blancs, noirs, images: v.images, lampe }; this.image(0)
  }
  private image(k: number) {
    const V = this.volets; if (!V) return
    const I = V.images[k % V.images.length], n = I.length; let q = 0
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const oui = I[j][i] === '#'; V.blancs[j * n + i].visible = oui; V.noirs[j * n + i].visible = !oui; if (oui) q++ }
    V.lampe.candela = 6 + q * .22
  }

  // --- personne ne passe dans l'objectif : retiré pour le plan, rendu à la coupe suivante
  private otes = new Set<{ visible: boolean }>()
  private remettre() { for (const e of this.otes) e.visible = true; this.otes.clear() }
  private degager() {
    const d = this.plan!.degage, r = d?.r ?? 1.6, c = this.c, axe = this.w.copy(this.v).sub(c), long = axe.length() || 1; axe.divideScalar(long)
    const miens = new Set<unknown>([...this.acteurs.values()].map(f => f.ex))
    const heros = d?.seul ? this.acteurs.get(d.seul[0])?.pos : undefined
    const voir = (ex: { visible: boolean }, x: number, y: number, z: number, gros: number, nom: string) => {
      if (!ex.visible || miens.has(ex)) return
      // hauteur du corps : un passant sous une caméra haute ne gêne pas
      let gene = !!d?.sans?.some(n => nom.includes(n))
      if (!gene && c.y - y > -.5 && c.y - y < 2.6 + gros) gene = Math.hypot(x - c.x, z - c.z) < r + gros
      if (!gene && d?.couloir) { const k = Math.min(long - .8, Math.max(0, (x - c.x) * axe.x + (y + 1 - c.y) * axe.y + (z - c.z) * axe.z)); gene = Math.hypot(c.x + axe.x * k - x, c.y + axe.y * k - y - 1, c.z + axe.z * k - z) < d.couloir + gros }
      if (!gene && !gros) gene = tenues.some(p => Math.abs(p.y - y) < 1.5 && Math.hypot(x - p.x, z - p.z) < 1)
      if (!gene && heros) gene = Math.hypot(x - heros.x, z - heros.z) < d!.seul![1] + gros
      if (gene) { ex.visible = false; this.otes.add(ex) }
    }
    for (const e of this.otes) e.visible = false
    // un habitant resté au poste qu'un acteur vient tenir ferait un double, l'un dans l'autre
    const tenues = [...this.acteurs.values()].filter(f => f.def.piece && !f.def.boites && !f.def.tenu && f.ex.visible).map(f => f.pos)
    for (const a of (this.jeu.services.foule?.acteurs ?? []) as any[]) { const ex = a.ex ?? a.pose?.ex; if (ex) voir(ex, a.pos.x, a.pos.y, a.pos.z, 0, String(ex.lot?.piece?.nom ?? '')) }
    for (const v of this.jeu.services.trafic?.vehicules ?? []) voir(v.pose.ex, v.pos.x, v.pos.y, v.pos.z, 1, v.nom)
  }

  // --- un plan
  private ouvrir(i: number) {
    const pl = this.seq!.plans[i], s = this.seq!, jeu = this.jeu, m = jeu.moteur, j = jeu.jour, a = this.av!
    this.remettre(); this.plan = pl; this.i = i
    this.heure = pl.heure ?? s.heure ?? a.heure; j.courant = j.tension = pl.courant ?? s.courant ?? 1; j.purge = Array.isArray(pl.purge) ? pl.purge[0] : pl.purge ?? 0
    jeu.magasin.loin = pl.loin ?? a.loin; this.porteeBrume(pl.loin ? Math.min(600, pl.loin) : a.porteeBrume); m.cle = pl.cle ?? s.cle ?? a.cle; m.halo = pl.halo ?? a.halo
    this.eteindreLampes(this.lampesPlan); this.lampesPlan = this.allumer(pl.lampes)
    this.jets = []; this.evts = [...(pl.evts ?? [])].sort((x, y) => x[0] - y[0]); this.k = 0
    this.evenements(0)
    for (const f of this.acteurs.values()) this.animer(f, 0)
    this.cam = pl.cam.map(p => this.lieu(p, new THREE.Vector3())); this.vise = pl.vise.map(p => this.lieu(p, new THREE.Vector3()))
    for (const e of this.controle(pl, this.cam, this.vise)) console.warn(`> séquence ${this.enCours}, plan « ${pl.nom} » : ${e}`)
    m.couper()
  }
  private controle(pl: PlanFilm, cam: THREE.Vector3[], vise: THREE.Vector3[]): string[] {
    const col = this.jeu.monde.collisions, P = Array.from({ length: 48 }, (_, i) => trajet(cam, courbe(i / 47, pl.courbe), new THREE.Vector3()))
    const mal = controler(P, col)
    for (const k of [0, .5, 1]) { const o = trajet(cam, k, new THREE.Vector3()), c = trajet(vise, k, new THREE.Vector3()), d = c.sub(o), l = d.length(); if (l > .3) { const h = col.rayon(o, d.divideScalar(l), l); if (h && h.distance < l - Math.max(.5, l * .12)) { mal.push(`cible masquée à ${h.distance.toFixed(1)} m sur ${l.toFixed(1)}`); break } } }
    return mal
  }
  async verifier(id?: string): Promise<string[]> {
    const mal: string[] = []; if (this.enCours) return mal
    for (const [n, s] of Object.entries(DEF.sequences)) {
      if (id && n !== id) continue
      const pieces = await this.preparer(n, s)
      for (const [a, d] of Object.entries(s.acteurs ?? {})) if (this.utile(d) && !(d as any).volets) this.creer(a, d, pieces.get(a))
      for (const pl of s.plans) for (const e of this.controle(pl, pl.cam.map(p => this.lieu(p, new THREE.Vector3())), pl.vise.map(p => this.lieu(p, new THREE.Vector3())))) mal.push(`${n} / ${pl.nom} : ${e}`)
      this.congedier()
    }
    return mal
  }

  private teinter() {
    const m = this.jeu.moteur, pl = this.plan!, b = m.u.uBrume.value, t = pl.teinte ?? this.seq!.teinte
    b.x *= pl.brume ?? this.seq!.brume ?? 1; b.z *= pl.nappe ?? 1
    if (t) for (const v of [m.ambre, m.feu, m.ciel]) { v.x *= t[0]; v.y *= t[1]; v.z *= t[2] }
  }

  private evenements(t: number) {
    const bus = this.jeu.bus, S = this.jeu.services
    while (this.k < this.evts.length && this.evts[this.k][0] <= t + 1e-6) {
      const [t0, genre, ...a] = this.evts[this.k++]
      const f = typeof a[0] === 'string' ? this.acteurs.get(a[0]) : undefined, ou = (q: Point) => this.lieu(q, new THREE.Vector3())
      switch (genre) {
        case 'dit': { const [qui, texte, voix, de] = a, h = de ? this.acteurs.get(de) : undefined, suivante = this.evts.slice(this.k).find(e => e[1] === 'dit'), duree = Math.min(Math.max(2, texte.length * .065), (suivante ? suivante[0] : this.plan!.duree + .8) - t0); bus.dire('parole', { qui, texte, voix, recit: true, pos: h ? { x: h.pos.x, y: h.pos.y + 1.6, z: h.pos.z } : undefined, duree }); if (h && !h.vise && !h.plis.length) { this.cycleDe(h, 'parle'); h.parle = duree } break }
        case 'son': S.son?.jouer(a[0], a[1] ? ou(a[1]) : null, a[2] ?? 1); break
        case 'carton': void S.ihm?.carton(a[0], a[1], a[2]); break
        case 'vapeur': { const p = ou(a[0]); this.jets.push({ t: t0, fin: a[4] ?? t0, pas: a[3] ?? .2, fais: () => S.particules?.bouffee(p, a[1], a[2] ?? 1, HAUT) }); break }
        case 'couronne': if (f) { const p = new THREE.Vector3(); this.jets.push({ t: t0, fin: a[1], pas: .28, fais: () => S.particules?.bouffee(p.set(f.pos.x, f.pos.y + (f.piece.max[1] + .06) * f.echelle.y, f.pos.z), 'vapeur', .12, HAUT) }) } break
        case 'etincelles': {
          // des grains à nous, plus la gerbe du service s'il est là
          const p = ou(a[0]), d = new THREE.Vector3(...a[1] as V3); let n = 0
          this.jets.push({ t: t0, fin: a[3], pas: 1 / a[2], fais: () => { this.lancerBraise(p, a[1], a[4] ?? 1.2); if (n++ % 6 === 0) S.particules?.bouffee(p, 'etincelles', .5, d) } }); break }
        case 'cycle': if (f) { f.def = { ...f.def, cycle: a[1], fige: undefined }; f.cadence = a[2] ?? 1; this.cycleDe(f, a[1]) } break
        case 'va': if (f) { f.vise = ou(a[1]); f.vitesse = a[2] ?? 1.1 } break
        case 'place': if (f) { this.lieu(a[1], f.pos); this.auSol(f.pos, f.def); if (a[2] !== undefined) f.cap = a[2] * RAD; f.vise = null; f.dm = 0 } break
        case 'bouge': if (f) { f.de.copy(f.pos); this.lieu(a[1], f.a); f.tm = 0; f.dm = a[2] || .001 } break
        case 'echelle': if (f) { f.e0.copy(f.echelle); f.e1.set(a[1][0], a[1][1], a[1][2]); f.te = 0; f.de_ = a[2] || .001 } break
        case 'tourne': if (f) { f.tourne = a[1]; f.axe = a[2] ?? 'z' } break
        case 'voir': case 'cacher': if (f) f.ex.visible = genre === 'voir'; break
        case 'plie': if (f) { for (const [os, deg, axe] of a[1] as Pli[]) { let p = f.plis.find(x => x.os === os && x.axe === (axe ?? 'x')); if (!p) f.plis.push(p = { os, deg: 0, d0: 0, d1: 0, axe: axe ?? 'x' }); p.d0 = p.d1; p.d1 = deg } this.cycleDe(f, f.def.cycle ?? 'repos'); f.tp = 0; f.dp = a[2] || .001 } break
        case 'courant': this.jeu.jour.courant = a[0]; break
        case 'eteint': this.eteindre(a[0]); break
        case 'image': this.image(a[0]); break
        case 'secousse': this.secousse = a[0]; break
        default: console.warn(`> évènement inconnu : ${genre}`)
      }
    }
    for (const j of this.jets) while (j.t <= t && j.t <= j.fin) { j.fais(); j.t += j.pas }
  }

  /** position et cadre à l'instant t du plan */
  private cadrer() {
    const pl = this.plan!, m = this.jeu.moteur, c = m.camera, k = this.t / pl.duree, e = courbe(k, pl.courbe)
    pl.cam.forEach((q, i) => { if (!Array.isArray(q) && ((q as any).veh)) this.lieu(q, this.cam[i]) })
    pl.vise.forEach((q, i) => { if (!Array.isArray(q) && ((q as any).act || (q as any).veh)) this.lieu(q, this.vise[i]) })
    trajet(this.cam, e, this.c); trajet(this.vise, e, this.v)
    if (pl.mouvement === 'panoramique' && this.vise.length === 2) {
      const [a, b] = this.vise, yaw = (p: THREE.Vector3) => Math.atan2(p.x - this.c.x, p.z - this.c.z), tan = (p: THREE.Vector3) => Math.atan2(p.y - this.c.y, Math.hypot(p.x - this.c.x, p.z - this.c.z))
      let d = yaw(b) - yaw(a); d = Math.atan2(Math.sin(d), Math.cos(d)); const y = yaw(a) + d * e, h = tan(a) + (tan(b) - tan(a)) * e, r = this.c.distanceTo(a) + (this.c.distanceTo(b) - this.c.distanceTo(a)) * e
      this.v.set(this.c.x + Math.sin(y) * Math.cos(h) * r, this.c.y + Math.sin(h) * r, this.c.z + Math.cos(y) * Math.cos(h) * r)
    }
    const ampl = (pl.portee ?? (pl.mouvement === 'portee' ? .004 : 0)) + this.secousse * .02, t = this.total + this.t
    if (ampl) { tremble(t, ampl, this.bruit); this.v.addScaledVector(this.bruit, this.c.distanceTo(this.v)); this.c.addScaledVector(tremble(t + 7, ampl * .5, this.bruit), 1) }
    c.position.copy(this.c); c.up.copy(HAUT); c.lookAt(this.v)
    const f = Array.isArray(pl.focale) ? pl.focale[0] + (pl.focale[1] - pl.focale[0]) * e : pl.focale, fov = fovDe(f, c.aspect)
    if (Math.abs(c.fov - fov) > 1e-3) { c.fov = fov; c.updateProjectionMatrix() }
    const [fe, fs] = pl.fondu ?? [0, 0]
    m.voile = Math.max(fe && this.t < fe ? 1 - this.t / fe : 0, fs && this.t > pl.duree - fs ? Math.min(1, 1 - (pl.duree - this.t) / fs) : 0)
    m.bande = this.jeu.services.ihm ? this.av!.bande : Math.max(0, (1 - c.aspect / 2.39) / 2)
  }

  /** place tout pour l'image : lumière, extinctions, joueur caché */
  private appliquer(dt: number) {
    const jeu = this.jeu, pl = this.plan!
    jeu.cameraTenue = true; jeu.joueur.ex.visible = false
    this.lumiere(this.heure); this.teinter()
    if (this.zones.length) for (const s of jeu.moteur.sources) if (!s.dynamique && !FOYERS.has(s.groupe) && this.dans(s.pos.x, s.pos.z)) s.niveau = 0
    if (Array.isArray(pl.purge)) jeu.jour.purge = pl.purge[0] + (pl.purge[1] - pl.purge[0]) * this.t / pl.duree
    this.braiser(dt); this.cadrer(); this.degager()
  }

  avancer(dt: number) {
    if (!this.enCours || !this.av || !this.plan) return
    const e = this.jeu.entrees
    // au doigt, toucher l'invite de l'interface vaut un appui sur E
    if (!this.jeu.pause && (e.presse('Escape', 'Enter', 'NumpadEnter') || this.invitation && this.jeu.services.ihm?.racine.dataset.mode === 'doigt' && e.presse('KeyE'))) { this.passer(); return }
    if (this.invitation) this.inviter()
    this.t += dt; this.secousse = Math.max(0, this.secousse - dt * 2.2)
    let change = false
    while (this.t >= this.plan.duree) {
      this.evenements(this.plan.duree)
      if (this.i + 1 >= this.seq!.plans.length) { this.passer(); return }
      this.t -= this.plan.duree; this.total += this.plan.duree; this.ouvrir(this.i + 1); change = true
    }
    if (!change) { this.evenements(this.t); for (const f of this.acteurs.values()) this.animer(f, dt) }
    this.appliquer(dt)
  }
}

const module_: Definition = {
  nom: 'sequences', ordre: 90,
  installer(jeu) {
    const L = new Lecteur(jeu)
    const service: LecteurSequences = { get enCours() { return L.enCours }, jouer: id => L.jouer(id), passer: () => L.passer(), liste: () => L.liste(), verifier: id => L.verifier(id), etat: () => L.etat() }
    jeu.services.sequences = service
    return { nom: 'sequences', avancer: dt => L.avancer(dt), fermer: () => L.passer() }
  },
}
export default module_
