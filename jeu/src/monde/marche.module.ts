// Module « marche » : l'économie du quartier dans la rue. Tableau des cours, étals, achats et ventes,
// portage, pelletage, tri, colis de Mahaut, files, cris du Crieur, visite de l'Huissier.
// La loi des prix est dans marche.ts ; les chiffres dans donnees/marche.json.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Acteur, Corps } from '../noyau/services'
import type { Pose } from './chargeur'
import { deco, vraie } from './pieces-outils.ts'
import type { OutilsMain } from '../joueur/outils-main.module.ts'
import { Fabrique } from '../rendu/fabrique.ts'
import { idMatiere } from '../rendu/matieres.ts'
import { Affichage, type Atlas, type Vignette } from './pancartes.ts'
import { chargerPolices } from './panneaux.ts'
import { Marche, chiffre, type Donnees, type Fait } from './marche.ts'
import donnees from '../../donnees/marche.json'

declare module '../noyau/services' {
  interface Services { marche?: ServiceMarche }
}
export interface ServiceMarche {
  prix(id: string): number
  cours(): { id: string; nom: string; prix: number; reste: number }[]
  /** ce que le 0417 garde dans l'alcôve ou sur lui */ sac: Record<string, number>
  acheter(id: string): boolean
  /** un seau au tiers de perte, ou le métal trié au cours ; rend les jetons reçus */ vendre(id: string): number
  etat(): string
  charger(s: string): void
  modele: Marche
}

type Genre = 'seau' | 'huile' | 'pieces' | 'mahaut' | 'presse'
interface Point { treteau?: Pose; genre: Genre; pos: THREE.Vector3; etal: THREE.Vector3; f: THREE.Vector3; t: THREE.Vector3; biens: string[]; articles: Pose[] }
interface Place { a: Acteur; point: Point; rang: number; t: number; arrive: boolean }
interface Charge { genre: 'portage' | 'colis'; kg: number; pose: Pose | null; dist: number; paye: number }
interface Tache { nom: string; reste: number; duree: number; depart: THREE.Vector3; fin(): void; son: string; tic: number; libre: boolean }

const D = donnees as unknown as Donnees & typeof donnees
const L = D.local, T = D.travaux
const MAX_FILE = 5, MAX_EMPRUNTS = 8, LEST = .75
const UNE_BURETTE = 100 / 1400 // du réservoir d'huile (K-H09)
const bas = (s: string) => s.charAt(0).toLowerCase() + s.slice(1)
const r2 = (x: number) => Math.round(x * 100) / 100
const r3 = (x: number) => Math.round(x * 1000) / 1000
const virgule = (x: number) => x.toLocaleString('fr-FR', { maximumFractionDigits: 2 })
const duree = (h: number) => { const m = Math.round(h * 60); return m >= 60 ? `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')}` : `${m} min` }
const TITRES: Record<Genre, string> = { seau: 'Étal au seau', huile: 'Étal à l’huile', pieces: 'Étal aux pièces', mahaut: 'Étal à double fond', presse: 'Presse à paquets' }

// ----- les objets posés par le module : des volumes simples, à la cote -----
function pieces() {
  const M = (n: string) => Math.max(0, idMatiere(n))
  const fer = M('fer_noir'), tole = M('tole'), laiton = M('laiton'), houille = M('charbon'), ambre = M('verre_ambre'), zinc = M('zinc'), blanc = M('fer_blanc'), rouille = M('tole_rouillee'), cuivre = M('cuivre'), laine = M('laine_laitier'), acier = M('acier'), fonte = M('fonte')
  const L: Record<string, (F: Fabrique) => void> = {
    marche_treteau: F => { F.boite(0, .74, 0, 1.5, .05, .62, tole, { usure: .6 }); for (const x of [-.68, .68]) for (const z of [-.24, .24]) F.boite(x, 0, z, .05, .74, .05, fer); F.boite(0, .25, -.24, 1.36, .03, .03, fer) },
    marche_houille: F => { F.boite(0, 0, 0, .22, .22, .22, tole, { suie: .7, usure: .5 }); F.boite(0, .22, 0, .18, .05, .18, houille); F.boite(.02, .27, -.02, .1, .04, .09, houille); F.boite(0, .31, 0, .24, .012, .02, fer) },
    marche_huile: F => { F.boite(0, 0, 0, .06, .11, .06, ambre); F.boite(0, .11, 0, .03, .03, .03, laiton) },
    marche_eau: F => { F.boite(0, 0, 0, .09, .14, .09, zinc); F.boite(0, .14, 0, .04, .025, .04, laiton) },
    marche_graisse: F => { F.boite(0, 0, 0, .11, .09, .11, blanc, { suie: .5 }); F.boite(0, .09, 0, .12, .015, .12, fer) },
    marche_boulons: F => { for (let k = 0; k < 4; k++) F.boite(k * .035 - .052, 0, (k % 2) * .02, .03, .035, .03, laiton, { usure: .4 }); F.boite(0, .035, .01, .17, .008, .008, fer) },
    marche_fer: F => { F.boite(0, 0, 0, .34, .05, .08, rouille, { usure: .8 }); F.boite(.04, .05, .01, .26, .04, .07, rouille) },
    marche_cuivre: F => { F.boite(0, 0, 0, .3, .03, .05, cuivre, { usure: .6 }); F.boite(-.03, .03, 0, .2, .03, .05, cuivre) },
    marche_laine: F => { F.boite(0, 0, 0, .2, .16, .16, laine); F.boite(0, .16, 0, .1, .04, .08, laine); F.boite(0, .155, 0, .13, .012, .1, fer) },
    marche_cle: F => { F.boite(0, 0, 0, .18, .015, .025, acier, { usure: .5 }); F.boite(.1, 0, 0, .04, .018, .045, acier) },
    marche_genou: F => { F.boite(0, 0, 0, .09, .09, .09, laiton, { usure: .7 }); F.boite(0, .09, 0, .05, .11, .05, acier); F.boite(0, .03, .05, .03, .03, .02, fer) },
    marche_caisse: F => { F.boite(0, 0, 0, .62, .42, .4, rouille, { usure: .7, suie: .4 }); for (const x of [-.2, .2]) F.boite(x, -.005, 0, .05, .44, .42, fer) },
    marche_poids: F => { F.boite(0, 0, 0, .15, .3, .14, laiton, { suie: .25, usure: .6 }); F.boite(0, .3, 0, .05, .06, .05, fonte) },
    marche_colis: F => { F.boite(0, 0, 0, .34, .24, .24, rouille, { usure: .6, suie: .5 }); for (const x of [-.11, .11]) F.boite(x, -.005, 0, .03, .25, .25, fer) },
    marche_tringle: F => { F.boite(0, .45, 0, .022, 4.8, .022, acier); F.boite(0, 5.25, 0, .09, .09, .06, fer) },
  }
  return Object.entries(L).map(([nom, f]) => { const F = new Fabrique(); f(F); return F.finir(nom, 'objet') })
}

// ----- les chiffres : un calque de texture par ligne, repeint quand le cours saute -----
const LARG = 512, HAUT = 56
class Chiffres {
  private toile = document.createElement('canvas'); private x: CanvasRenderingContext2D
  private d: Uint8Array; private tex: THREE.DataArrayTexture; private peint: string[] = []
  atlas: Atlas; vignettes: Vignette[] = []
  constructor(n: number) {
    this.toile.width = LARG; this.toile.height = HAUT; this.x = this.toile.getContext('2d', { willReadFrequently: true })!
    const T = (d: Uint8Array, l: number, h: number, mip: boolean) => { const t = new THREE.DataArrayTexture(d as any, l, h, n); t.format = THREE.RGBAFormat; t.generateMipmaps = mip; t.minFilter = mip ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 4; t.needsUpdate = true; return t }
    this.d = new Uint8Array(LARG * HAUT * 4 * n); this.tex = T(this.d, LARG, HAUT, true)
    // émail : normale plate, rugosité 0,6, pas de métal
    const m = new Uint8Array(4 * 4 * 4 * n); for (let i = 0; i < m.length; i += 4) { m[i] = m[i + 1] = 128; m[i + 2] = 150 }
    for (let k = 0; k < n; k++) this.vignettes.push({ id: `marche_${k}`, page: k, u0: 0, v0: 0, u1: 1, v1: 1, largeur: LARG, hauteur: HAUT, peint: false, rond: 0, age: .22, def: { id: `marche_${k}`, style: 'email_blanc', largeur: 1, hauteur: HAUT / LARG, lignes: [], qui: 'la halle', pourquoi: 'le cours' } })
    this.atlas = { couleur: this.tex, matiere: T(m, 4, 4, false), vignettes: new Map(this.vignettes.map(v => [v.id, v])), pages: n, taille: LARG }
  }
  /** nom à gauche, chiffre à droite ; rien n'est refait si le texte n'a pas changé */
  ecrire(k: number, g: string, d: string, ton: 'noir' | 'rouge' | 'titre') {
    const cle = `${g}|${d}|${ton}`; if (this.peint[k] === cle) return
    this.peint[k] = cle
    const x = this.x, titre = ton === 'titre'
    x.fillStyle = titre ? '#1d1a16' : '#d9d2bf'; x.fillRect(0, 0, LARG, HAUT)
    x.strokeStyle = titre ? '#b89455' : '#26221c'; x.lineWidth = 3; x.strokeRect(4, 4, LARG - 8, HAUT - 8)
    x.textBaseline = 'middle'; x.fillStyle = titre ? '#e6d9b4' : ton === 'rouge' ? '#8c1f14' : '#17140f'
    const police = (px: number) => `${px}px PnCondenseGras, "Arial Narrow", sans-serif`
    x.font = police(38); x.textAlign = titre ? 'center' : 'left'; x.fillText(g.toUpperCase(), titre ? LARG / 2 : 18, HAUT / 2 + 2, d ? 300 : LARG - 36)
    if (d) { x.font = police(44); x.textAlign = 'right'; x.fillText(d.toUpperCase(), LARG - 16, HAUT / 2 + 2, 190) }
    const src = x.getImageData(0, 0, LARG, HAUT).data, base = k * LARG * HAUT * 4
    for (let y = 0; y < HAUT; y++) this.d.set(src.subarray(y * LARG * 4, (y + 1) * LARG * 4), base + (HAUT - 1 - y) * LARG * 4)
    this.tex.addLayerUpdate(k); this.tex.needsUpdate = true
  }
  jeter() { this.atlas.couleur.dispose(); this.atlas.matiere.dispose() }
}

export default {
  nom: 'marche', ordre: 34,
  async installer(jeu: Jeu) {
    const monde = jeu.monde, M = new Marche(D, jeu.jour.heure)
    const sac: Record<string, number> = {}; for (const m of D.marchandises) sac[m.id] = 0
    const corps = () => jeu.services.corps
    const dire = (texte: string, genre: 'info' | 'gain' | 'dette' | 'danger' = 'info') => jeu.bus.dire('avis', { texte, genre })
    const son = (nom: string, p?: THREE.Vector3, v = 1) => jeu.services.son?.jouer(nom, p ?? jeu.joueur.pos, v)
    const sol = (x: number, z: number) => monde.collisions.sol(x, 2.4, z, 5) ?? 0
    const V = (x: number, z: number) => new THREE.Vector3(x, sol(x, z), z)

    for (const p of pieces()) monde.pieces.set(p.nom, p)
    // les vraies pièces à la place des volumes, à l'échelle du volume remplacé ; sans leur .bin, le volume reste.
    // Posées sans leurs ancres : ces marchandises sont un décor, l'étal et le dépôt portent les gestes.
    const REELLES: Record<string, [string, number]> = { marche_houille: ['seau_charbon', 1], marche_huile: ['burette', .6], marche_caisse: ['caisse_fer', .68], marche_colis: ['caisse_fer', .4] }
    const vraies = new Map<string, [string, number]>()
    for (const [volume, [nom, e]] of Object.entries(REELLES)) { const p = await vraie(monde, nom); if (p) vraies.set(volume, [deco(monde, p), e]) }
    const miennes: Pose[] = []
    const poser = (p: string, x: number, y: number, z: number, l = 0, e = 1) => { const v = vraies.get(p); if (v) { p = v[0]; e *= v[1] } const o = monde.poser({ p, x, y, z, l, e }); o.ex.fixe = false; miennes.push(o); return o }

    // ----- où se tiennent les étals -----
    // un bâtiment encore en volume de secours est plein : un étal placé dedans ne se rejoint pas
    const volumes = (genre: string) => monde.poses.filter(o => o.piece.genre === genre && monde.absentes.includes(o.p.p)).map(o => {
      const b = new THREE.Box3(), m = new THREE.Matrix4().set(o.m[0], o.m[1], o.m[2], o.m[3], o.m[4], o.m[5], o.m[6], o.m[7], o.m[8], o.m[9], o.m[10], o.m[11], 0, 0, 0, 1)
      for (let i = 0; i < 8; i++) b.expandByPoint(new THREE.Vector3().fromArray(o.piece.min.map((v, k) => (i >> k) & 1 ? o.piece.max[k] : v)).applyMatrix4(m))
      return b
    })
    const dans = (B: THREE.Box3[], x: number, z: number) => B.some(b => x > b.min.x - .2 && x < b.max.x + .2 && z > b.min.z - .2 && z < b.max.z + .2)
    const pleins = volumes('batiment'), hauts = volumes('structure').filter(b => b.max.y - b.min.y > 1)
    const emmure = (x: number, z: number) => dans(pleins, x, z)
    /** une prise prise dans un volume de secours sort au plus près, sinon le joueur ne l'atteint pas */
    const degager = (x: number, z: number) => {
      const pris = (a: number, b: number) => emmure(a, b) || dans(hauts, a, b)
      if (pris(x, z)) for (let r = 1; r <= 9; r++) for (const [a, b] of [[x, z - r], [x, z + r], [x - r, z], [x + r, z]]) if (!pris(a, b)) return V(a, b)
      return V(x, z)
    }

    const points: Point[] = []
    const biens = (g: Genre) => D.marchandises.filter(m => m.etal === g).map(m => m.id)
    const ajouterPoint = (genre: Genre, x: number, z: number, lacet: number, aCote: number) => {
      const a = lacet * Math.PI / 180, f = new THREE.Vector3(Math.sin(a), 0, Math.cos(a)), t = new THREE.Vector3(Math.cos(a), 0, -Math.sin(a))
      const etal = V(x + t.x * aCote, z + t.z * aCote), pos = V(etal.x + f.x * .65, etal.z + f.z * .65)
      points.push({ genre, pos, etal, f, t, biens: biens(genre), articles: [] })
    }
    const secours = D.lieux.secours as Record<string, { x: number; z: number; lacet: number }[]>
    for (const [genre, piece] of [['seau', 'etal_au_seau'], ['huile', 'etal_huile'], ['pieces', 'etal_pieces'], ['mahaut', 'etal_double_fond']] as const) {
      const vrais = monde.poses.filter(o => o.p.p === piece && !emmure(o.p.x, o.p.z))
      // l'étal en place garde son comptoir libre : la marchandise se pose sur un tréteau à côté
      if (vrais.length) for (const o of vrais) ajouterPoint(genre, o.p.x, o.p.z, o.p.l ?? 0, 1.2)
      else for (const s of secours[genre]) ajouterPoint(genre, s.x, s.z, s.lacet, 0)
    }
    const presse = monde.poses.find(o => o.p.p === 'presse_a_paquets')
    const pp = D.lieux.presse
    ajouterPoint('presse', presse ? presse.p.x : pp.x, presse ? pp.z - .72 : pp.z, 180, 1.6)

    for (const p of points) {
      const cap = Math.atan2(p.f.x, p.f.z) * 180 / Math.PI
      p.treteau = poser('marche_treteau', p.etal.x, p.etal.y, p.etal.z, cap)
      // trois rangs de marchandise au plus, serrés sur le plateau
      const n = Math.min(4, p.biens.length)
      p.biens.forEach((id, k) => {
        const rang = k % 4, etage = Math.floor(k / 4), parBien = p.biens.length > 1 ? 4 : 8
        for (let i = 0; i < parBien; i++) {
          const u = p.biens.length > 1 ? -.56 + rang * (1.12 / Math.max(1, n - 1)) + (i % 2) * .1 - .05 : -.54 + (i % 4) * .36
          const w = (p.biens.length > 1 ? Math.floor(i / 2) * .2 - .1 : Math.floor(i / 4) * .26 - .13) - etage * .18
          const o = poser(`marche_${id}`, p.etal.x + p.t.x * u + p.f.x * w, p.etal.y + .79, p.etal.z + p.t.z * u + p.f.z * w, cap + ((i * 37 + k * 11) % 21) - 10, id === 'houille' && vraies.has('marche_houille') ? .6 : 1)
          p.articles.push(o)
        }
      })
    }

    // ----- le quai, le dépôt, les autres lieux -----
    const lq = D.lieux.quai, ld = D.lieux.depot, lc = D.lieux.colis
    const quai = V(lq.x, lq.z), pelle = V(lq.x + 2.6, lq.z), depot = V(ld.x, ld.z), livraison = V(lc.x, lc.z)
    const tas: Pose[] = [], colisQuai: Pose[] = []
    for (let i = 0; i < 30; i++) { const e = i < 18 ? 0 : i < 26 ? 1 : 2, k = i - [0, 18, 26][e], large = [6, 4, 2][e]; tas.push(poser('marche_houille', quai.x + 1.4 + (k % large) * .3 + e * .15, quai.y + e * .3, quai.z + .55 + Math.floor(k / large) * .3 + e * .1, (i * 47) % 90)) }
    const haut = vraies.has('marche_caisse') ? .55 * .68 : .43
    for (let i = 0; i < 10; i++) colisQuai.push(poser('marche_caisse', quai.x - 1.1 - (i % 3) * .68 - (i >= 6 ? .34 : 0), quai.y + (i < 6 ? Math.floor(i / 3) : 2) * haut, quai.z + .7, ((i * 29) % 13) - 6))

    // ----- le tableau des cours -----
    await chargerPolices(jeu.r.base + 'polices/').catch(() => console.warn('polices des cours absentes'))
    const N = D.marchandises.length, C = new Chiffres(N + 1)
    const avantChiffres = new Set(jeu.moteur.opaques.children)
    const aff = new Affichage(jeu.moteur.opaques, jeu.moteur.u, C.atlas, jeu.r.qualite === 'legere')
    const maillages = jeu.moteur.opaques.children.filter(o => !avantChiffres.has(o)) as THREE.Mesh[]
    const tableau = monde.poses.find(o => o.p.p === 'tableau_des_cours')
    const lt = D.lieux.tableau, cap = (tableau?.p.l ?? lt.lacet) * Math.PI / 180
    const n = new THREE.Vector3(Math.sin(cap), 0, Math.cos(cap)), droite = new THREE.Vector3(Math.cos(cap), 0, -Math.sin(cap))
    const face = tableau ? new THREE.Vector3(tableau.p.x, tableau.p.y, tableau.p.z).addScaledVector(n, tableau.piece.max[2] + .03) : new THREE.Vector3(lt.x, 0, lt.z)
    // la vraie pièce porte une ancre par ligne : les chiffres s'y vissent
    const ancres = monde.pancartes.filter(a => a.pose === tableau).sort((a, b) => b.pos.y - a.pos.y)
    const tringles: { x: number; z: number; y: number; poids: Pose; cible: number }[] = []
    const sur = (u: number, y: number, av = 0) => face.clone().addScaledVector(droite, u).addScaledVector(n, av).setY(y)
    if (ancres.length >= N) D.marchandises.forEach((_, i) => { const a = ancres[i]; aff.poser(C.vignettes[i], a.pos.clone().addScaledVector(a.dir, .02), a.dir, a.droite, a.largeur) })
    else {
      aff.poser(C.vignettes[N], sur(-1.2, 7.35), n, droite, 4.6)
      D.marchandises.forEach((_, i) => aff.poser(C.vignettes[i], sur(-1.2, 6.7 - i * .53), n, droite, 4.6))
      // dix contrepoids sur tringles : haut, la réserve est vide (jeu.md)
      const l = tableau ? cap * 180 / Math.PI : lt.lacet
      D.marchandises.forEach((_, i) => {
        const q = sur(1.55 + i * .2, face.y + .1, .12); poser('marche_tringle', q.x, q.y, q.z, l)
        tringles.push({ x: q.x, z: q.z, y: q.y + .6, cible: q.y + .6, poids: poser('marche_poids', q.x, q.y + .6, q.z, l) })
      })
    }
    C.ecrire(N, 'Cours au seau', '', 'titre')
    // les mêmes plaques, en petit, au-dessus de chaque étal ; celles de Mahaut ne sortent que la nuit
    const deMahaut: (typeof aff.plaques)[number][] = []
    let sorties = true
    for (const p of points) p.biens.forEach((id, k) => {
      const i = D.marchandises.findIndex(m => m.id === id), q = p.etal.clone().addScaledVector(p.f, -.3); q.y += 1.34 + (p.biens.length - 1 - k) * .14
      const plaque = aff.poser(C.vignettes[i], q, p.f, p.t, 1.15); if (p.genre === 'mahaut') deMahaut.push(plaque)
    })

    const texteCours = (id: string): [string, string, 'noir' | 'rouge'] => {
      const m = M.m(id)
      return [m.court, !M.enVente(id) && !m.achete ? 'crochet nu' : `${chiffre(M.prix(id))} th`, !M.enVente(id) && !m.achete || M.cher(id) ? 'rouge' : 'noir']
    }
    const chiffrer = () => {
      D.marchandises.forEach((m, i) => C.ecrire(i, ...texteCours(m.id)))
      for (let i = 0; i < invites.length; i++) invites[i] = invite(points[i])
      for (let i = 0; i < tringles.length; i++) { const m = D.marchandises[i]; tringles[i].cible = tringles[i].y + (1 - Math.min(1, M.stock[m.id] / m.cible)) * 4.3 }
    }
    const montrer = (o: Pose, oui: boolean) => { if (o.ex.visible !== oui) o.ex.visible = oui }
    const nuit = () => { const h = jeu.jour.heure; return h >= L.colis.de || h < L.colis.a }
    const garnir = () => {
      if (sorties !== nuit()) { sorties = nuit(); for (const q of deMahaut) q.couche.ecrire(q, !sorties) }
      for (const p of points) {
        const par = p.biens.length > 1 ? 4 : 8, ferme = p.genre === 'mahaut' && !nuit()
        montrer(p.treteau!, !ferme)
        for (let k = 0; k < p.biens.length; k++) {
          const id = p.biens[k], q = M.enVente(id) ? Math.max(1, Math.round(par * Math.min(1, M.stock[id] / M.m(id).cible))) : 0
          for (let i = 0; i < par; i++) montrer(p.articles[k * par + i], !ferme && i < q)
        }
      }
      const h = Math.min(30, Math.round(18 * M.stock.houille / M.m('houille').cible))
      for (let i = 0; i < tas.length; i++) montrer(tas[i], i < h)
      const c = Math.min(10, Math.ceil(M.quai / 40))
      for (let i = 0; i < colisQuai.length; i++) montrer(colisQuai[i], i < c)
    }

    // ----- l'argent -----
    /** les jetons d'abord, le reste au livret (production/domaines : « deux bourses ») */
    const payer = (p: number, motif: string): boolean => {
      const c = corps(); if (!c) return false
      if (c.peutPayer && !c.peutPayer(p)) return false
      const poche = r3(c.jetons)
      if (poche > 0 && poche < p) { c.payer(poche, motif); c.payer(r3(p - poche), motif) } else c.payer(p, motif)
      return true
    }
    /** la rue paie en jetons : corps.gagner, lui, réduirait la dette */
    const crediter = (th: number, motif: string) => {
      const c = corps(); if (!c || !(th > 0)) return
      // le corps du 0417 tient la poche et publie lui-même le mouvement
      if (c.crediter) c.crediter(th, motif)
      else { c.jetons = r3(c.jetons + th); jeu.bus.dire('dette', { montant: -th, motif, solde: c.dette }) }
      dire(`${motif.charAt(0).toUpperCase()}${motif.slice(1)} : ${virgule(th)} th en jetons.`, 'gain'); son('cliquet')
      if (c.jetons > D.huissier.poche_visible) dire(`Poche au-dessus de ${D.huissier.poche_visible} th. L’Huissier l’entend à ${D.huissier.distance_m} m.`, 'danger')
    }

    /** une visite ou une amende se paie au livret, jamais en jetons */
    const inscrire = (th: number, motif: string) => {
      const c = corps() as (Corps & { inscrire?: (m: 'saisie', mth: number, l: string) => void }) | undefined
      if (c?.inscrire) c.inscrire('saisie', Math.round(th * 1000), motif); else c?.payer(th, motif)
    }

    const seaux = () => L.seaux_alcove
    const acheter = (id: string): boolean => {
      const m = M.m(id), c = corps() as (Corps & { eau: number }) | undefined; if (!c) return false
      const p = M.prix(id)
      if (!M.enVente(id)) { dire(`${m.court} : crochet nu.`, 'danger'); return false }
      if (id === 'houille' && sac.houille >= seaux()) { dire(`Alcôve pleine : ${seaux()} seaux.`, 'danger'); return false }
      if (id === 'eau' && c.eau > .95) { dire('Couronne pleine. Rien à verser.'); return false }
      if (id === 'huile' && c.huile > 1 - UNE_BURETTE / 2) { dire('Réservoir d’huile plein.'); return false }
      if (!payer(p, `${bas(m.court)} au marché`)) { dire(`${virgule(p)} th. Ni jetons ni crédit.`, 'danger'); return false }
      M.retirer(id)
      if (id === 'huile') c.boire(UNE_BURETTE)
      else if (id === 'eau') c.eau = 1
      else { sac[id]++; dire(id === 'houille' ? `Alcôve : seau ${sac.houille} sur ${seaux()}.` : `Au sac : ${bas(m.court)}, ${sac[id]}.`) }
      son(id === 'houille' ? 'morceau_charbon' : 'cliquet'); rafraichir()
      return true
    }
    const vendre = (id: string): number => {
      const m = M.m(id), q = id === 'houille' ? Math.min(1, sac[id]) : sac[id]
      if (!(q > 0) || !(m.achete || m.rachat) || !corps()) return 0
      const g = r2(M.prix(id) * q * (m.rachat ?? 1)); sac[id] = r3(sac[id] - q); M.verser(id, q); crediter(g, id === 'houille' ? 'seau revendu' : `${bas(m.court)} à la presse`); rafraichir()
      return g
    }

    // ----- les travaux -----
    const faits = { jour: M.jour, portage: 0, pelletage: 0, tri: 0, colis: -1, piqure: -1, visite: -1 }
    const duJour = () => { if (faits.jour !== M.jour) { faits.jour = M.jour; faits.portage = faits.pelletage = faits.tri = 0 } return faits }
    /** la nuit commencée à 22 h compte pour une */
    const laNuit = () => Math.floor((M.t - 12) / 24)
    let charge: Charge | null = null, tache: Tache | null = null, occupe = false, pct = -1
    const agit = () => (corps() as any)?.agit as { lest: number } | undefined
    const mainsPrises = () => !!charge || !!tache || (jeu.services.interactions as any)?.occupe === 'porter'

    const lacher = (rendre: boolean) => {
      if (!charge) return
      if (rendre) M.quai += charge.kg
      if (charge.pose) montrer(charge.pose, false)
      charge = null; const a = agit(); if (a) a.lest = 1
    }
    let caissePortee: Pose | null = null, colisPorte: Pose | null = null
    const charger = () => {
      const c = corps() as (Corps & { capaciteMain?: number }) | undefined; if (!c || mainsPrises()) return
      if (duJour().portage >= T.portage.max_par_jour) { dire(`${T.portage.max_par_jour} portages payés par jour. Pas un de plus.`); return }
      const kg = Math.round(Math.min(T.portage.charge_kg, M.quai, c.capaciteMain ?? T.portage.charge_kg))
      if (kg < 20 || c.vapeur < L.portage_vapeur_min) { dire('Cuve trop basse pour la charge.', 'danger'); return }
      M.decharger(kg)
      caissePortee ??= poser('marche_caisse', quai.x, quai.y, quai.z)
      charge = { genre: 'portage', kg, pose: caissePortee, dist: Math.max(5, quai.distanceTo(depot)), paye: 0 }
      const a = agit(); if (a) a.lest = LEST
      montrer(caissePortee, true); son('verin_course'); son('choc_tole', quai, .6)
      dire(`${kg} kg sur le dos. La halle, porte sud. La marche brûle ${Math.round(T.portage.depense_injection * kg)} % de cuve.`)
    }
    const deposer = () => {
      if (charge?.genre !== 'portage') return
      const kg = charge.kg; duJour().portage++; son('choc_tole', depot); lacher(false)
      crediter(r2(T.portage.gain * kg / 100), `portage ${kg} kg`)
    }

    const tacher = (nom: string, s: number, bruit: string, fin: () => void) => {
      if (mainsPrises()) return
      const j = jeu.joueur, libre = j.bloque
      j.bloque = true; j.vitesse = 0
      const g = ['pelleter', 'travail'].find(k => j.ex.lot.piece.clips.some(c => c.nom === k)); j.geste = g ?? null
      if (nom === 'Pelleter') (jeu.services as { outilsMain?: OutilsMain }).outilsMain?.tenir('pelle_charbon')
      tache = { nom, reste: s, duree: s, depart: j.pos.clone(), fin, son: bruit, tic: 0, libre }; pct = -1
    }
    const finTache = (abandon: boolean) => {
      const t = tache; if (!t) return
      tache = null; (jeu.services as { outilsMain?: OutilsMain }).outilsMain?.tenir(''); const j = jeu.joueur; j.bloque = t.libre; j.geste = null; jeu.services.ihm?.invite(null)
      if (!abandon) t.fin()
    }
    const pelleter = () => {
      const P = L.pelletage
      if (duJour().pelletage >= P.max_par_jour) { dire(`${P.max_par_jour} tas payés par jour.`); return }
      const c = corps(); if (!c || c.vapeur < L.portage_vapeur_min) { dire('Cuve trop basse pour la pelle.', 'danger'); return }
      tacher('Pelleter', P.duree_s, 'pelletage', () => {
        const kg = M.decharger(P.charge_kg); if (kg < 1) return
        duJour().pelletage++; c.vapeur = Math.max(0, c.vapeur - P.depense_injection * kg / 100); crediter(r2(P.gain * kg / P.charge_kg), `pelletage ${Math.round(kg)} kg`); rafraichir()
      })
    }
    const trier = () => {
      const P = L.tri, max = T.rebut.kg_par_jour
      if (duJour().tri >= max) { dire(`Bac vide : ${max} kg triés aujourd’hui.`); return }
      tacher('Trier', P.duree_s, 'choc_tole', () => {
        duJour().tri += P.kg; sac.fer = r3(sac.fer + P.kg)
        const cu = Math.random() < P.chance_cuivre; if (cu) sac.cuivre = r3(sac.cuivre + P.cuivre_kg)
        dire(`Trié : ${virgule(P.kg)} kg de fer${cu ? `, ${virgule(P.cuivre_kg)} kg de cuivre` : ''}.`)
      })
    }

    // ----- l'Huissier et Mahaut -----
    const oeil = new THREE.Vector3(), vers = new THREE.Vector3()
    const huissierVoit = (): boolean => {
      const vie = jeu.services.vie, h = vie?.huissier; if (!h) return false
      const a = jeu.services.foule?.acteurs.find(q => q.id === h.id), p = jeu.joueur.pos
      vers.set(a?.pos.x ?? h.x, a?.pos.y ?? h.y, a?.pos.z ?? h.z)
      if (Math.abs(vers.y - p.y) > 3 || Math.hypot(vers.x - p.x, vers.z - p.z) > D.huissier.distance_m) return false
      oeil.set(p.x, p.y + 1.5, p.z); vers.y += 1.6; vers.sub(oeil); const d = vers.length()
      return d < .5 || !monde.collisions.rayon(oeil, vers.divideScalar(d), d - .3)
    }
    /** il prend la poche et inscrit la visite */
    const saisir = (motif: string) => {
      const c = corps(); if (!c) return
      const pris = c.jetons
      if (pris > 0 && !c.crediter?.(-pris, 'jetons saisis')) c.jetons = 0
      // « une visite par jour au plus, quel que soit le motif » : les organisations tiennent le compte quand elles sont là
      if (faits.visite < M.jour) { faits.visite = M.jour; const O = (jeu.services as { organisations?: { visiteHuissier(): boolean } }).organisations; if (O) O.visiteHuissier(); else inscrire(D.huissier.visite, 'visite de l’Huissier') }
      dire(motif, 'danger'); son('tampon')
    }
    const prendreColis = () => {
      if (mainsPrises()) return
      colisPorte ??= poser('marche_colis', jeu.joueur.pos.x, jeu.joueur.pos.y + 1, jeu.joueur.pos.z)
      montrer(colisPorte, true)
      charge = { genre: 'colis', kg: 0, pose: colisPorte, dist: 0, paye: 0 }; faits.colis = laNuit()
      jeu.bus.dire('parole', { qui: D.mahaut.nom, texte: D.mahaut.colis })
    }
    const livrerColis = () => {
      if (charge?.genre !== 'colis') return
      lacher(false)
      if (Math.random() < T.colis_de_mahaut.risque) { saisir(D.mahaut.pris); return }
      dire(D.mahaut.paye); crediter(T.colis_de_mahaut.gain, 'colis de Mahaut')
    }
    const piquer = () => {
      const c = corps() as (Corps & { jour?: number }) | undefined; if (!c) return
      const H = D.hors_tableau.injection_sans_poincon, p = jeu.jour.purge > .3 ? H.purges : H.calme
      if (faits.piqure >= laNuit()) { dire('Une piqûre par nuit. Le collier chauffe.'); return }
      if (c.vapeur > 1 - L.injection_part) { dire('Cuve pleine : rien à piquer.'); return }
      if (!payer(p, 'vapeur sans poinçon')) { dire('Ni jetons ni crédit.', 'danger'); return }
      faits.piqure = laNuit(); c.vapeur = Math.min(1, c.vapeur + L.injection_part); son('jet_vapeur_bref')
    }

    // ----- les guichets : une question, une réponse -----
    async function guichet(p: Point) {
      const ihm = jeu.services.ihm, c = corps(); if (!c || occupe) return
      if (mainsPrises()) { dire('Les mains sont prises.'); return }
      const choix: [string, () => void][] = []
      // le prix affiché est le prix payé (R-F12) : si le tambour saute pendant la question, on ne débite pas
      const achat = (id: string) => { const m = M.m(id), p0 = M.prix(id); choix.push([`Acheter : ${m.court}${bas(m.court).startsWith(m.unite) ? '' : `, ${m.unite}`} · ${M.enVente(id) ? `${chiffre(p0)} th · reste ${M.reste(id)}` : 'crochet nu'}`, () => { if (M.enVente(id) && M.prix(id) !== p0) dire(`${m.court} : le tambour a sauté à ${chiffre(M.prix(id))} th.`, 'danger'); else acheter(id) }]) }
      if (p.genre === 'presse') {
        choix.push([`Trier du rebut · ${virgule(L.tri.kg)} kg de fer`, trier])
        for (const id of p.biens) if (sac[id] > 0) choix.push([`Vendre ${virgule(sac[id])} kg de ${id} · +${chiffre(r2(sac[id] * M.prix(id)))} th`, () => vendre(id)])
      } else {
        for (const id of p.biens) achat(id)
        if (p.genre === 'seau' && sac.houille > 0) choix.push([`Revendre un seau (${sac.houille}) · +${chiffre(r2(M.prix('houille') * M.m('houille').rachat!))} th`, () => vendre('houille')])
        if (p.genre === 'mahaut') {
          const H = D.hors_tableau.injection_sans_poincon
          choix.push([`Injection sans poinçon · ${chiffre(jeu.jour.purge > .3 ? H.purges : H.calme)} th`, piquer])
          if (faits.colis < laNuit()) choix.push([`Porter un colis · +${virgule(T.colis_de_mahaut.gain)} th · un sur six est pris`, prendreColis])
        }
      }
      if (!ihm) { dire(choix.map(q => q[0]).join(' ; ')); return }
      occupe = true
      try {
        if (p.genre === 'mahaut') jeu.bus.dire('parole', { qui: D.mahaut.nom, texte: D.mahaut.accueil[M.jour % D.mahaut.accueil.length] })
        const k = await ihm.choix(`${TITRES[p.genre]} · en poche ${virgule(c.jetons)} th`, choix.map(q => q[0]))
        // entre la question et la réponse, la nuit a pu finir ou une scène commencer
        if (k >= 0 && !jeu.services.sequences?.enCours && !(corps() as any)?.arret && (p.genre !== 'mahaut' || nuit())) choix[k]?.[1]()
      } finally { occupe = false }
    }
    const lireCours = () => {
      const lignes = D.marchandises.map(m => { const [g, d, ton] = texteCours(m.id); return { g: bas(g).startsWith(m.unite) ? g : `${g}, ${m.unite}`, d, ton: ton === 'rouge' ? 'dette' as const : undefined } })
      const h = M.jusquaFermeture()
      jeu.services.ihm?.lire('Cours au seau', lignes, h > 0 ? `Marché ouvert, ferme dans ${duree(h)}. Jetons d’abord.` : 'Hors marché : pas de file. Elle revient à 5 h et à 17 h 45.')
    }

    // ----- les prises -----
    const actions = new Map<string, () => void>(), prises: { cle: string; pos: THREE.Vector3; rayon: number; actif?: () => boolean }[] = []
    const I = jeu.services.interactions, retraits: (() => void)[] = []
    const prise = (cle: string, nom: string | (() => string), pos: THREE.Vector3, fait: () => void, actif?: () => boolean, rayon = 1.8) => {
      actions.set(cle, fait); prises.push({ cle, pos, rayon, actif })
      if (I) retraits.push(I.ajouter({ action: cle, nom, pos, rayon, actif }))
    }
    // l'invite dit le prix du premier article ; le texte n'est refait qu'avec les tambours
    const invite = (p: Point) => p.genre === 'presse' ? 'Presse : trier, vendre' : p.genre === 'mahaut' ? `${TITRES[p.genre]} : voir les prix` : `${TITRES[p.genre]} · ${texteCours(p.biens[0])[0].toLowerCase()} ${texteCours(p.biens[0])[1]}`
    const invites = points.map(invite)
    points.forEach((p, i) => prise(`marche_etal_${i}`, () => invites[i], p.pos, () => { void guichet(p) }, () => !charge && !tache && (p.genre !== 'mahaut' || nuit())))
    prise('marche_cours', 'Lire les cours', degager(D.lieux.cours.x, D.lieux.cours.z), lireCours, undefined, 2.4)
    prise('marche_charger', `Charger ${T.portage.charge_kg} kg · ${virgule(T.portage.gain)} th`, quai, charger, () => M.quai >= 20 && !mainsPrises())
    // un quai vide se dit : sans cela la prise disparaît et rien ne l'explique
    prise('marche_quai_vide', 'Quai vide : voir l’heure', quai, () => dire(`Rien à porter. Les arrivages tombent à ${L.heure_arrivage} h.`), () => M.quai < 20 && !mainsPrises())
    prise('marche_pelleter', `Pelleter le tas · ${virgule(L.pelletage.gain)} th`, pelle, pelleter, () => M.quai >= 20 && !mainsPrises())
    prise('marche_deposer', 'Poser la charge à la halle', depot, deposer, () => charge?.genre === 'portage', 2.4)
    prise('marche_colis', 'Remettre le colis', livraison, livrerColis, () => charge?.genre === 'colis', 2.4)
    if (!I) console.warn('marche : service interactions absent, aucune prise')
    const desabonner = [jeu.bus.sur('agir', c => {
      const f = actions.get(c.action); if (f) { f(); return }
      // un autre geste prend le corps : la tâche s'arrête ; une charge sur le dos interdit d'en prendre une seconde
      if (tache) finTache(true)
      if (charge && (c.action === 'porter' || c.action === 'pelleter')) { c.info.traite = true; dire('Les mains sont prises.') }
    })]
    // une scène retient « bloqué » tel qu'elle le trouve : commencée en pleine tâche, elle le rendrait pour toujours
    let aRendre: boolean | null = null
    desabonner.push(jeu.bus.sur('sequence', s => {
      const j = jeu.joueur
      if (s.debut && tache) { aRendre = tache.libre; tache = null; j.geste = null; jeu.services.ihm?.invite(null) }
      else if (!s.debut && aRendre !== null) { j.bloque = aRendre; aRendre = null }
    }))
    let vanneBus = false
    desabonner.push(jeu.bus.sur('coupure', c => { if (c.rue === 0) vanneBus = !c.ouverte }))

    // ----- les files -----
    const places: Place[] = []
    const rangDe = (p: Point, k: number) => V(p.pos.x - p.t.x * (.95 + k * .72), p.pos.z - p.t.z * (.95 + k * .72))
    const regard = new THREE.Vector3()
    const liberer = (i: number) => { const q = places[i]; q.a.regarder(null); q.a.relacher(); places.splice(i, 1) }
    const vider = () => { for (let i = places.length - 1; i >= 0; i--) liberer(i) }
    const envoyer = (q: Place) => { q.arrive = false; q.a.aller(rangDe(q.point, q.rang)).then(ok => { if (ok) { q.arrive = true; q.a.regarder(regard.copy(q.point.etal).setY(q.point.etal.y + 1.3)) } }) }
    /** un habitant qui ne va ni au travail ni au poste, à portée et sans mur */
    const recruter = (vers_: THREE.Vector3): Acteur | null => {
      const F = jeu.services.foule, vie = jeu.services.vie; if (!F) return null
      for (const a of F.proche(vers_, 12)) {
        if (!a.libre) continue
        const h = vie?.habitants[a.id]
        if (h && (h === vie!.huissier || h === vie!.vannier || h.activite === 'travail' || h.activite === 'recharge' || h.activite === 'file' || h.activite === 'secours' || h.cadence <= 0)) continue
        oeil.set(a.pos.x, a.pos.y + 1, a.pos.z); vers.set(vers_.x, vers_.y + 1, vers_.z).sub(oeil); const d = vers.length()
        if (d > .6 && monde.collisions.rayon(oeil, vers.divideScalar(d), d)) continue
        return F.emprunter(a.piece, a.pos)
      }
      return null
    }
    let tServi = 0
    const tenirFiles = (dt: number) => {
      const h = jeu.jour.heure, p = jeu.joueur.pos
      if (!M.ouvert(h)) { if (places.length) vider(); return }
      for (let i = places.length - 1; i >= 0; i--) { const q = places[i]; q.t += dt; if (q.t > 45 || q.point.pos.distanceTo(p) > 55) liberer(i) }
      // le premier servi s'en va, les autres avancent d'un rang
      if ((tServi += dt) > 6) {
        tServi = 0
        for (const point of points) {
          const i = places.findIndex(q => q.point === point && q.rang === 0 && q.arrive); if (i < 0) continue
          const sec = !M.enVente(point.biens[0]) || M.cher(point.biens[0]), L_ = sec ? D.cris.anse_vide : D.cris.file[point.genre as 'seau' | 'huile' | 'pieces']
          if (Math.random() < .5 && point.pos.distanceTo(p) < 14) places[i].a.dire(L_[(Math.random() * L_.length) | 0].replace('{n}', String(M.reste(point.biens[0]))))
          liberer(i)
          for (const q of places) if (q.point === point) { q.rang--; envoyer(q) }
        }
      }
      if (places.length >= MAX_EMPRUNTS) return
      // une place par seconde, à l'étal le plus proche qui en manque
      let choix: Point | null = null, mieux = 40, rang = 0
      for (const point of points) {
        if (point.genre === 'mahaut' || point.genre === 'presse') continue
        const d = point.pos.distanceTo(p); if (d >= mieux) continue
        const id = point.biens[0], n = M.enVente(id) ? Math.min(MAX_FILE, Math.max(1, Math.round(1 + 3 * (M.prix(id) / M.m(id).repere - .8)))) : 0
        const k = places.reduce((s, q) => s + (q.point === point ? 1 : 0), 0)
        if (k < n) { choix = point; mieux = d; rang = k }
      }
      if (!choix) return
      const a = recruter(rangDe(choix, rang)); if (!a) return
      const q: Place = { a, point: choix, rang, t: 0, arrive: false }; places.push(q); envoyer(q)
    }

    // ----- les cris -----
    const crieur = monde.poses.find(o => o.p.p === 'crieur'), posCri = crieur ? new THREE.Vector3(crieur.p.x, crieur.p.y + 1.7, crieur.p.z) : sur(0, 2.4, .3), posHalle = sur(0, 3, .3)
    const attente: string[] = []; let tCri = 8, tour = 0
    // le Crieur est à la halle : il ne crie pas ce que Mahaut vend sans tampon
    const criees = D.marchandises.filter(m => m.etal !== 'mahaut')
    const remplir = (t: string, id?: string) => t.replace('{nom}', id ? M.m(id).court : '').replace('{prix}', id ? chiffre(M.prix(id)) : '').replace('{n}', id ? String(M.reste(id)) : '').replace('{duree}', duree(M.jusquaFermeture()))
    const annoncer = (cle: Exclude<keyof typeof D.cris, 'file'>, id?: string) => { const l = D.cris[cle], t = remplir(l[tour++ % l.length], id); if (!attente.includes(t)) attente.push(t); if (attente.length > 3) attente.shift() }
    const crier = (dt: number) => {
      tCri -= dt
      const p = jeu.joueur.pos, d1 = p.distanceTo(posCri), d2 = p.distanceTo(posHalle), pos = d1 < d2 ? posCri : posHalle
      if (Math.min(d1, d2) > 26) { attente.length = 0; return }
      if (tCri > 0) return
      if (!attente.length) {
        // hors marché, il ne crie que les nouvelles
        if (!M.ouvert()) { tCri = 5; return }
        const m = criees[tour % criees.length]; annoncer(M.enVente(m.id) ? 'cours' : 'vide', m.id)
      }
      const texte = attente.shift()!; tCri = 7 + texte.length * .06 + (attente.length ? 0 : 8)
      jeu.bus.dire('parole', { qui: 'Le Crieur', texte, pos: { x: pos.x, y: pos.y, z: pos.z } })
    }
    const entendre = (L_: Fait[]) => {
      for (const f of L_) {
        if ((f.genre === 'saut' || f.genre === 'vide' || f.genre === 'revient') && M.m(f.id).etal === 'mahaut') continue
        if (f.genre === 'saut') { if (jeu.joueur.pos.distanceTo(posHalle) < 22) son('cliquet', posHalle, .7); if (Math.abs(f.apres - f.avant) >= .15 * M.m(f.id).repere) annoncer(f.apres > f.avant ? 'monte' : 'baisse', f.id) }
        else if (f.genre === 'vide' || f.genre === 'revient') { if (!M.m(f.id).achete) annoncer(f.genre, f.id) }
        else if (f.genre === 'arrivage') annoncer(f.par === 'péniche' ? 'arrivage_péniche' : 'arrivage_convoi')
        else if (f.genre === 'coupure') annoncer(f.fermee ? 'coupure' : 'rouverte', 'huile')
        else annoncer(f.genre, f.genre === 'ouverture' ? undefined : 'fer')
      }
    }

    // ----- le temps -----
    const contexte = { population: 1, coupure: false }
    const rafraichir = () => { entendre(M.relever()); chiffrer(); garnir() }
    const recenser = () => {
      const vie = jeu.services.vie
      contexte.coupure = vanneBus || jeu.jour.courant < .5 || !!vie?.reseau.rues.some(r => !r.vanneOuverte)
      if (!vie) { contexte.population = 1; return }
      let n = 0, total = 0
      for (const h of vie.habitants) { if (h === vie.huissier || h === vie.vannier) continue; total++; if (h.cadence > 0 && h.etat !== 'gele' && h.etat !== 'saisi' && h.etat !== 'refondu') n++ }
      contexte.population = total ? n / total : 1
    }
    recenser(); chiffrer(); garnir()

    // la charge portée n'est pas sauvée : ses kilos retournent au tas
    const etat = () => { const e = M.etat(); if (charge?.genre === 'portage') e.quai += charge.kg; return { v: 1, marche: e, sac: { ...sac }, faits: { ...faits } } }
    /** après une reprise, le marché se recale sur l'heure retrouvée sans rejouer les heures sautées */
    let recaler = false
    const reprendre = (o: any) => {
      if (o?.v !== 1) return
      finTache(true); lacher(false); vider(); attente.length = 0
      M.reprendre(o.marche); Object.assign(sac, o.sac); Object.assign(faits, o.faits); M.relever(); recaler = true; chiffrer(); garnir()
    }
    jeu.services.marche = {
      sac, modele: M, acheter, vendre,
      prix: id => M.prix(id),
      cours: () => D.marchandises.map(m => ({ id: m.id, nom: m.nom, prix: M.prix(m.id), reste: M.reste(m.id) })),
      etat: () => JSON.stringify(etat()),
      charger(s) { let o: unknown; try { o = JSON.parse(s) } catch (x) { console.warn('marche : sauvegarde illisible', x); return } reprendre(o) },
    }
    const service = jeu.services.marche, sauvable = { etat, reprendre }
    ;(jeu.services.sauvables ??= {}).marche = sauvable
    // pour les essais : où sont les étals et les prises
    ;Object.assign(jeu.services.marche, { points, prises })

    let lent = 0, saisieVue = false, enScene = false
    // abonné : une saisie tombée pendant un sommeil n'est plus dans vie.evenements à l'image suivante
    const desabonnerSaisie = jeu.services.vie?.abonner(e => { if (e.type === 'saisie') saisieVue = true })
    return {
      nom: 'marche',
      avancer(dt: number) {
        if (!(dt > 0)) return
        const j = jeu.joueur, p = j.pos, c = corps()
        for (let i = 0; i < tringles.length; i++) { const t = tringles[i], o = t.poids.ex, y = t.poids.p.y; if (Math.abs(t.cible - y) > .004) { const v = y + (t.cible - y) * Math.min(1, dt * 1.5); t.poids.p.y = v; o.placer(t.x, v, t.z, cap) } }

        // une scène tient le monde et y met son heure à elle : le marché attend, rien ne crie, rien ne se perd
        if (jeu.services.sequences?.enCours) {
          if (!enScene) { enScene = true; finTache(true); vider(); attente.length = 0; if (charge) { montrer(charge.pose!, false); const a = agit(); if (a) a.lest = 1 } }
          return
        }
        if (enScene) { enScene = false; if (charge) montrer(charge.pose!, true) }
        if ((c as any)?.arret) {
          if (tache) finTache(true)
          if (charge?.genre === 'portage') { lacher(true); dire('La charge retombe au quai.', 'danger') }
        }
        // d'autres gestes rendent le poids au corps en finissant : la charge le reprend
        if (charge?.genre === 'portage') { const a = agit(); if (a && a.lest > LEST) a.lest = LEST }

        if (charge?.pose) {
          // la caisse tient sur le dos, et la porter se paie à la distance
          const sx = Math.sin(j.cap), cz = Math.cos(j.cap), m = Math.hypot(p.x - charge.pose.p.x - sx * .38, p.z - charge.pose.p.z - cz * .38)
          charge.pose.ex.placer(p.x - sx * .38, p.y + .95, p.z - cz * .38, j.cap, charge.pose.p.e)
          if (m > 0 && m < 1 && c) { const total = T.portage.depense_injection * charge.kg / 100, q = Math.min(total - charge.paye, total * m / charge.dist); if (q > 0) { charge.paye += q; c.vapeur = Math.max(0, c.vapeur - q) } }
          charge.pose.p.x = p.x - sx * .38; charge.pose.p.z = p.z - cz * .38
        }
        if (charge?.genre === 'colis' && huissierVoit()) { lacher(false); saisir('L’Huissier a vu le colis.') }
        if (tache) {
          const e = jeu.entrees
          tache.reste -= dt
          if ((tache.tic -= dt) <= 0) { tache.tic = 1.3; son(tache.son, p, .8); if (tache.son === 'pelletage') jeu.services.particules?.bouffee(pelle, 'suie', .25) }
          if (Math.abs(e.avance) + Math.abs(e.cote) > .3 || p.distanceTo(tache.depart) > 1) { finTache(true); dire('Laissé en route : rien de payé.') }
          else if (tache.reste <= 0) finTache(false)
          else {
            // en pour cent : l'interface masque alors la touche, il n'y a rien à presser
            const k = Math.floor(100 * (1 - tache.reste / tache.duree))
            if (k !== pct) { pct = k; jeu.services.ihm?.invite(`${tache.nom} · ${k} %`, 'E') }
          }
        }

        if ((lent -= dt) > 0) return
        lent = .5
        if (recaler) { recaler = false; M.t = Math.floor(M.t / 24) * 24 + jeu.jour.heure }
        recenser()
        if (saisieVue) { saisieVue = false; M.saisie() }
        const f = M.avancerA(jeu.jour.heure, contexte)
        if (f.length) entendre(f)
        chiffrer(); garnir()
        crier(.5)
        tenirFiles(.5)
        if (c && c.jetons > D.huissier.poche_visible && faits.visite < M.jour && !jeu.services.sequences?.enCours && huissierVoit()) saisir(`L’Huissier entend ${virgule(c.jetons)} th. Poche prise.`)
      },
      fermer() {
        finTache(true); lacher(true); vider(); for (const r of retraits) r(); for (const d of desabonner) d()
        desabonnerSaisie?.()
        if (jeu.services.sauvables?.marche === sauvable) delete jeu.services.sauvables.marche
        for (const o of miennes) monde.retirer(o)
        for (const m of maillages) { m.removeFromParent(); m.geometry.dispose() }
        C.jeter(); if (jeu.services.marche === service) delete jeu.services.marche
      },
    }
  },
} satisfies Definition
