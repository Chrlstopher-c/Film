// Module « ecosysteme » : une liste de fuites (ecosysteme.ts) nourrit le lierre, les mousses, les phalenes, les goutteuses, les
// moules-nids, les pince-nez, les filtreurs et la scolopendre. Ce fichier leur donne un corps, des jets et les gestes du 0417.
import * as THREE from 'three'
import type { Definition } from '../noyau/modules'
import type { Jeu } from '../noyau/jeu'
import type { Exemplaire } from '../rendu/lots'
import type { Piece } from '../rendu/piece'
import type { Jet, Pose } from './chargeur'
import { Eco, ouverte, AU_TAMBOUR, TH_PAR_MM, type Contexte, type Donnees, type Fait, type Fuite } from './ecosysteme.ts'
import { ATTENTE } from './ecosysteme-pieces'
import donnees from '../../donnees/ecosysteme.json'

export interface ServiceEcosysteme {
  eco: Eco
  /** ou va ce qui cherche la chaleur depuis p : la fuite la plus forte, sinon le brasero le plus proche */
  derniereChaleur(p: THREE.Vector3, sortie: THREE.Vector3): THREE.Vector3
  /** cout du module, ms : moyenne et pire image */
  mesure: { ms: number; max: number; images: number }
  sauver(): string; charger(s: string): void
}
declare module '../noyau/services' { interface Services { ecosysteme?: ServiceEcosysteme } }
declare module '../noyau/bus' { interface Messages { fuite_vapeur: { id: string; ouverte: boolean; pos: { x: number; y: number; z: number } } } }

const D = donnees as unknown as Donnees
const RAD = Math.PI / 180, EAU = -1.6, CROISIERE = 4.6
const frac = (x: number) => x - Math.floor(x)

interface Phalene { ex: Exemplaire; p: THREE.Vector3; cible: number; lieu: string; chemin: number[]; i: number; a: number; g: number; cap: number; cycle: string }
interface Sortie { ex: Exemplaire; fuite: number; chemin: number[]; longueur: number; retour: number; cycle: string }

export default {
  nom: 'ecosysteme', ordre: 45,
  async installer(jeu: Jeu) {
    const monde = jeu.monde, magasin = jeu.magasin
    let sansVie = 0, hPrec = jeu.jour.heure
    const maintenant = () => { const v = jeu.services.vie; if (v) return v.horloge.t; const h = jeu.jour.heure; if (h < hPrec - 12) sansVie++; hPrec = h; return sansVie * 86400 + h * 3600 }
    const eco = new Eco(D, maintenant())
    const normale = (f: Fuite) => new THREE.Vector3(Math.sin(f.cap * RAD), 0, Math.cos(f.cap * RAD))
    const N = eco.fuites.map(normale)

    // ---------------- les pieces : celles de l'atelier si elles existent, sinon les pieces d'attente
    /** pose les exemplaires d'une piece absente a neuf ; les placements restent ceux du plan */
    async function piece(nom: string, reposer = true): Promise<Piece> {
      let p = await monde.piece(nom)
      if (!monde.absentes.includes(nom)) return p
      const poses = monde.poses.filter(o => o.p.p === nom), lot = magasin.lots.get(nom)
      for (const o of poses) monde.retirer(o)
      if (!lot || !lot.ex.length) { lot?.liberer(); magasin.lots.delete(nom); p = ATTENTE[nom](); monde.pieces.set(nom, p) }
      if (reposer) for (const o of poses) monde.poser(o.p)
      return p
    }
    /** une bete que seul ce module fait venir : la piece de l'atelier, sinon la sienne */
    async function pieceVenue(nom: string): Promise<Piece> {
      const p = await monde.piece(nom)
      if (!monde.absentes.includes(nom)) return p
      const q = ATTENTE['eco_' + nom](); monde.pieces.set(q.nom, q); return q
    }
    for (const nom of ['lierre_courant', 'lierre_montant', 'moule_nid', 'goutteuse', 'pince_nez', 'filtreur', 'scolopendre_de_conduite']) await piece(nom)
    await piece('mousse_de_condensation', false); await piece('phalene_a_chaleur', false)
    const pieceMousse = monde.pieces.get('mousse_de_condensation')!, piecePhalene = monde.pieces.get('phalene_a_chaleur')!, pieceRep = await pieceVenue('reparateur'), pieceColm = await pieceVenue('colmateuse'), pieceTube = ATTENTE.eco_tube_neuf()
    monde.pieces.set(pieceTube.nom, pieceTube)
    // les pieces de l'atelier gardent leurs ancres, mais aucune ne fume pour son compte : la liste des fuites decide
    for (const o of monde.poses.filter(o => o.p.p === 'mousse_de_condensation' || o.p.p === 'phalene_a_chaleur')) monde.retirer(o)
    monde.jets = monde.jets.filter(j => !/^(lierre_|mousse_)/.test(j.pose.p.p))

    const mousses: Pose[] = eco.fuites.map(f => monde.poser({ p: 'mousse_de_condensation', x: f.x, y: f.y, z: f.z, l: f.cap, e: 1 }))
    monde.jets = monde.jets.filter(j => j.pose.p.p !== 'mousse_de_condensation')
    const bete = (p: Piece, graine: number) => { const ex = magasin.lot(p).ajouter(); ex.fixe = false; ex.graine = graine; ex.suie = .15 + .35 * frac(graine * 7.3); ex.visible = false; return ex }

    // ---------------- jets : un par fuite qui crache, et sa goutte ; rendus par le module des particules
    const poseJet = { ex: { visible: true }, fixe: true } as unknown as Pose
    const jet = (pos: THREE.Vector3, dir: THREE.Vector3, genre: string, debit: number, taille: number, vitesse: number, rythme: number): Jet => ({ pos, dir, e: { pos: [0, 0, 0], dir: [0, 1, 0], os: 0, genre, debit, taille, vitesse, rythme }, pose: poseJet, echelle: 1 })
    const jets = eco.fuites.map((f, i) => {
      const n = N[i], pos = new THREE.Vector3(f.x, f.y, f.z).addScaledVector(n, .12)
      const dir = f.tuyau === 'artere' ? n.clone().add(new THREE.Vector3(0, .5, 0)) : f.tuyau === 'veine' ? n.clone().add(new THREE.Vector3(0, .9, 0)) : n.clone().add(new THREE.Vector3(0, -.35, 0))
      const [debit, taille, vitesse] = f.tuyau === 'artere' ? [1.6, .15, 4] : f.tuyau === 'veine' ? [.9, .07, 2.8] : [.4, .018, 1.8]
      return { vapeur: jet(pos, dir.normalize(), 'vapeur', debit, taille, vitesse, 0), goutte: jet(new THREE.Vector3(f.x, Math.max(.1, f.y - 1.05), f.z).addScaledVector(n, .05), new THREE.Vector3(0, -1, 0), 'goutte', .2, .012, .2, .3), etat: '' }
    })
    const miens = new Set<Jet>(jets.flatMap(j => [j.vapeur, j.goutte]))
    function souffler() {
      let change = false
      for (let i = 0; i < jets.length; i++) {
        const f = eco.fuites[i], k = !eco.crache(f) || !jeu.services.particules ? '' : f.etat
        if (k === jets[i].etat) continue
        jets[i].etat = k; change = true
        const e = jets[i].vapeur.e; if (f.tuyau === 'lierre') { e.debit = k === 'eclate' ? .9 : .4; e.taille = k === 'eclate' ? .04 : .018; e.vitesse = k === 'eclate' ? 3 : 1.8 }
        jeu.bus.dire('fuite_vapeur', { id: f.id, ouverte: !!k, pos: { x: f.x, y: f.y, z: f.z } })
      }
      if (!change) return
      monde.jets = monde.jets.filter(j => !miens.has(j))
      for (const j of jets) if (j.etat) monde.jets.push(j.vapeur, j.goutte)
    }
    /** la croute grossit avec les millimetres ; une fuite jamais ouverte n'a rien sur son collier */
    const tailles = new Float32Array(eco.fuites.length).fill(-1)
    function croutes() {
      for (let i = 0; i < mousses.length; i++) {
        const f = eco.fuites[i], vue = ouverte(f) || f.croute > 0
        let e = vue ? Math.min(1.6, Math.max(.4, .5 + .5 * Math.sqrt(f.croute / 4.4))) : 0
        if (f.tuyau !== 'lierre') e = Math.min(e, .6)
        if (Math.abs(e - tailles[i]) < .02) continue
        tailles[i] = e; const o = mousses[i]; o.ex.visible = vue; if (vue) o.ex.placer(f.x, f.y, f.z, f.cap * RAD, e)
      }
    }

    // ---------------- ce qui reste d'une reparation : un tube clair, ou le reparateur devenu collier
    const repare = new Map<number, Exemplaire>()
    function marquer(i: number, collier: boolean) {
      let ex = repare.get(i); const f = eco.fuites[i]
      if (!ex) { ex = bete(collier ? pieceRep : pieceTube, .3 + i * .05); ex.suie = 0; repare.set(i, ex) }
      ex.visible = true; const n = N[i]
      if (collier) ex.placer(f.x + n.x * .1, f.y - .16, f.z + n.z * .1, f.cap * RAD); else ex.placer(f.x, f.y, f.z, f.cap * RAD)
    }

    // ---------------- phalenes
    const braseros = monde.poses.filter(o => o.p.p === 'brasero').map(o => new THREE.Vector3(o.p.x, o.p.y + 1.9, o.p.z))
    const sortieLieu = (lieu: string, x: number, z: number, L: number[]) => {
      const l = D.lieux[lieu]; if (!l) return
      if (l.z !== undefined) { if (l.x !== undefined) L.push(l.x, z, l.x, l.z); else L.push(x, l.z); L.push(0, l.z) } else L.push(l.x!, z)
    }
    /** points a survoler (x, z) pour aller d'un lieu a un autre par les rues */
    function route(de: string, px: number, pz: number, vers: string, x: number, z: number): number[] {
      const L: number[] = []; if (de === vers) return L
      sortieLieu(de, px, pz, L); const r: number[] = []; sortieLieu(vers, x, z, r)
      for (let i = r.length - 2; i >= 0; i -= 2) L.push(r[i], r[i + 1])
      return L
    }
    const phalenes: Phalene[] = [], v = new THREE.Vector3(), M = new THREE.Matrix4(), R = new THREE.Matrix4(), debout = !!piecePhalene.fiche.doublure
    for (let k = 0; k < D.phalenes; k++) phalenes.push({ ex: bete(piecePhalene, frac(k * .618)), p: new THREE.Vector3(0, -50, 0), cible: -9, lieu: '', chemin: [], i: 0, a: k * 2.4, g: frac(k * .618), cap: 0, cycle: '' })
    /** place au mur, au-dessus du collier */
    const perchoir = (k: number, i: number, s: THREE.Vector3) => { const f = eco.fuites[i], n = N[i], a = k * 2.39996, r = .16 + .13 * Math.sqrt(k % 9), u = Math.cos(a) * r * 1.5, h = .75 + Math.sin(a) * r * 1.3; return s.set(f.x + n.z * u + n.x * .025, f.y + h, f.z - n.x * u + n.z * .025) }
    const colonne = (i: number) => { const f = eco.fuites[i]; return f.tuyau !== 'lierre' }
    const braseroProche = (p: THREE.Vector3) => { let m = braseros[0], d = 1e18; for (const b of braseros) { const e = b.distanceToSquared(p); if (e < d) { d = e; m = b } } return m }
    const ouvert = new Uint8Array(eco.fuites.length)
    let silence = 0, cuveChaude = 0

    function voler(dt: number, cam: THREE.Vector3) {
      const j = jeu.joueur.pos, t = jeu.temps
      // l'amas s'ouvre quand on s'approche, et se referme quand on s'eloigne
      for (let i = 0; i < eco.fuites.length; i++) { const f = eco.fuites[i], d = Math.hypot(f.x + N[i].x * .2 - j.x, f.z + N[i].z * .2 - j.z); if (Math.abs(f.y - j.y) > 6.5 || d > 4.2) ouvert[i] = 0; else if (d < 2.3) ouvert[i] = 1 }
      for (let k = 0; k < phalenes.length; k++) {
        const b = phalenes[k], c = eco.phalenes[k]
        if (c === AU_TAMBOUR) { b.cible = c; b.ex.visible = false; continue }
        if (c !== b.cible) {
          const f = c >= 0 ? eco.fuites[c] : null
          // le lacher part du bas de la chaussee ; au premier passage, chacune est deja chez elle
          if (b.cible === AU_TAMBOUR) { b.p.set((b.g - .5) * 3, CROISIERE, 44 - b.g * 3); b.lieu = 'ecole' }
          if (b.cible === -9) { if (f) perchoir(k, c, b.p); else if (braseros.length) b.p.copy(braseroProche(v.set(0, 0, 0))); b.lieu = f ? f.lieu : '' }
          b.chemin = f && b.lieu ? route(b.lieu, b.p.x, b.p.z, f.lieu, f.x + N[c].x, f.z + N[c].z) : []; b.i = 0; b.cible = c
          // vers la braise aussi on sort de la venelle par la rue, pas a travers le mur
          if (!f && b.lieu) sortieLieu(b.lieu, b.p.x, b.p.z, b.chemin)
          b.lieu = f ? f.lieu : ''
        }
        let vit = 1.5, pose = false, cap = b.cap, loin = false
        if (b.i < b.chemin.length) {
          v.set(b.chemin[b.i], CROISIERE + (b.g - .5) * 1.2, b.chemin[b.i + 1]); vit = 3.6 + b.g
          if (b.p.distanceToSquared(v) < .5) b.i += 2
        } else if (c >= 0) {
          const f = eco.fuites[c], n = N[c]
          if (ouvert[c] || silence > 0) { b.a += dt * (1.8 + b.g); const r = .7 + b.g * .9; v.set(f.x + n.x * (.7 + .35 * Math.sin(b.a * 1.7)) + Math.abs(n.z) * Math.cos(b.a) * r, f.y + .9 + Math.sin(b.a * 1.3 + k) * .75, f.z + n.z * (.7 + .35 * Math.sin(b.a * 1.7)) + Math.abs(n.x) * Math.sin(b.a) * r); vit = 3.2 }
          else if (colonne(c) || k % 5 === 0) { b.a += dt * (1.1 + b.g); const r = .3 + b.g * .45; v.set(f.x + n.x * .65 + Math.cos(b.a) * r, f.y + .5 + frac(b.a * .11 + b.g) * 1.6, f.z + n.z * .65 + Math.sin(b.a) * r) }
          else { perchoir(k, c, v); pose = b.p.distanceToSquared(v) < .003; vit = 1.2 }
        } else {
          // sans fuite : la cuve pleine la plus proche a huit metres, sinon la braise
          const corps = jeu.services.corps
          if (cuveChaude > 0 && corps && corps.vapeur > .5 && (b.p.x - j.x) ** 2 + (b.p.z - j.z) ** 2 < 64) v.set(j.x, j.y + 1.75, j.z); else if (braseros.length) v.copy(braseroProche(b.p)); else v.copy(b.p)
          loin = b.p.distanceToSquared(v) > 9; b.a += dt * (.9 + b.g); if (!loin) { v.x += Math.cos(b.a) * (.4 + b.g * .5); v.z += Math.sin(b.a) * (.4 + b.g * .5); v.y += .3 * Math.sin(b.a * 1.4 + k) } else vit = 3.4
        }
        const pres = (b.p.x - cam.x) ** 2 + (b.p.z - cam.z) ** 2 < 2025
        if (!pres) { // hors de vue : elle arrive sans voler
          if (b.i < b.chemin.length) b.i = b.chemin.length; else b.p.copy(v)
          b.ex.visible = false; continue
        }
        if (!pose) {
          const dx = v.x - b.p.x, dy = v.y - b.p.y, dz = v.z - b.p.z, d = Math.hypot(dx, dy, dz)
          if (d > 1e-4) { const s = Math.min(1, vit * dt / d); b.p.x += dx * s; b.p.y += dy * s; b.p.z += dz * s; if (Math.abs(dx) + Math.abs(dz) > .02) cap = Math.atan2(dx, dz) }
        } else b.p.copy(v)
        const cycle = pose ? 'repos' : b.i < b.chemin.length || frac(t * .4 + b.g * 3) > .45 ? 'marche' : 'travail'
        if (cycle !== b.cycle) { b.cycle = cycle; b.ex.jouer(cycle, .12) }
        b.cap += Math.atan2(Math.sin(cap - b.cap), Math.cos(cap - b.cap)) * Math.min(1, dt * 8)
        if (pose) M.makeRotationY(eco.fuites[c].cap * RAD)
        else { M.makeRotationY(b.cap); if (debout) M.multiply(R.makeRotationX(-Math.PI / 2)) }
        const tremble = pose ? 0 : .06
        M.setPosition(b.p.x + tremble * Math.sin(t * 7 + k), b.p.y + tremble * Math.sin(t * 9.3 + k * 2), b.p.z + tremble * Math.cos(t * 6.1 + k))
        b.ex.visible = true; b.ex.matrice(M); b.ex.avancer(dt)
      }
    }

    // ---------------- goutteuses, pince-nez, nids
    const jouer = (o: Pose, nom: string) => { if (o.piece.clips.some(c => c.nom === nom)) o.ex.jouer(nom, .2) }
    const prochaine = (x: number, z: number) => { let m = 0, d = 1e9; eco.fuites.forEach((f, i) => { const e = Math.hypot(f.x - x, f.z - z); if (f.tuyau === 'lierre' && e < d) { d = e; m = i } }); return m }
    const goutteuses = monde.poses.filter(o => o.p.p === 'goutteuse').map(o => ({ o, maison: prochaine(o.p.x, o.p.z), x: o.p.x, z: o.p.z, vers: o.p.z, cycle: '' }))
    function rouler(dt: number) {
      const j = jeu.joueur.pos
      for (const g of goutteuses) {
        // elle reste sous sa goutte ; si elle tarit, elle roule a la plus proche de la meme venelle
        let but = g.maison
        if (!eco.crache(eco.fuites[but])) { let d = 9; const lieu = eco.fuites[g.maison].lieu; for (let i = 0; i < eco.fuites.length; i++) { const f = eco.fuites[i]; if (f.lieu === lieu && f.tuyau === 'lierre' && eco.crache(f) && Math.abs(f.z - g.z) + Math.abs(f.x - g.x) < d) { d = Math.abs(f.z - g.z) + Math.abs(f.x - g.x); but = i } } }
        const f = eco.fuites[but], vz = f.lieu === 'cornues' ? g.o.p.z : f.z, vx = f.lieu === 'cornues' ? f.x : g.o.p.x, d = Math.hypot(vx - g.x, vz - g.z)
        const peur = (j.x - g.x) ** 2 + (j.z - g.z) ** 2 < 1
        let cycle = eco.crache(f) ? 'travail' : 'froid', cap = (g.o.p.l ?? 0) * RAD
        if (d > .05) { if (peur) cycle = 'repos'; else { const s = Math.min(d, .12 * dt); cap = Math.atan2(vx - g.x, vz - g.z); g.x += (vx - g.x) / d * s; g.z += (vz - g.z) / d * s; cycle = 'marche' } } else if (peur) cycle = 'repos'
        g.o.ex.placer(g.x, g.o.p.y, g.z, cap)
        if (cycle !== g.cycle) { g.cycle = cycle; jouer(g.o, cycle) }
      }
    }
    const pinces = monde.poses.filter(o => o.p.p === 'pince_nez').map(o => { let nid = 0, d = 1e9; eco.nids.forEach((q, i) => { const e = Math.hypot(q.x - o.p.x, q.z - o.p.z); if (e < d) { d = e; nid = i } }); return { o, nid, t: 0, recul: 0, cycle: '' } })
    const nids = eco.nids.map(q => monde.poses.filter(o => o.p.p === 'moule_nid').sort((a, b) => Math.hypot(a.p.x - q.x, a.p.z - q.z) - Math.hypot(b.p.x - q.x, b.p.z - q.z))[0])
    const tNid = eco.nids.map(() => 0)
    function guetter(dt: number) {
      const j = jeu.joueur.pos
      for (const q of pinces) {
        const p = q.o.p, cap = (p.l ?? 0) * RAD
        q.t = Math.max(0, q.t - dt)
        const gene = (j.x - p.x) ** 2 + (j.z - p.z) ** 2 < 6.25
        q.recul += ((gene ? -.6 : 0) - q.recul) * Math.min(1, dt * 3)
        // un bond de 40 cm, huit secondes de succion, retour a l'affut
        const bond = q.t > 9 ? (10 - q.t) * .4 : q.t > 1 ? .4 : q.t * .4, av = bond + q.recul
        const cycle = !eco.artere ? 'froid' : q.t > 9 || (q.t > 0 && q.t < 1) || Math.abs(q.recul + (gene ? .6 : 0)) > .05 ? 'marche' : q.t > 0 ? 'travail' : 'repos'
        q.o.ex.placer(p.x + Math.sin(cap) * av, p.y, p.z + Math.cos(cap) * av, cap)
        if (cycle !== q.cycle) { q.cycle = cycle; jouer(q.o, cycle) }
      }
      for (let i = 0; i < nids.length; i++) if (tNid[i] > 0 && (tNid[i] -= dt) <= 0 && nids[i]) jouer(nids[i], 'repos')
    }

    // ---------------- filtreurs : ils roulent en rateau, plongent, se rangent au quai la nuit
    const bancs = monde.poses.filter(o => o.p.p === 'filtreur').map((o, k) => ({ o, k, x: o.p.x, z: o.p.z, chemin: k * 1.3, sous: 0, plonge: false, penche: 0, nord: o.p.z < 66 }))
    const haut = new THREE.Vector3()
    function nager(dt: number, cam: THREE.Vector3) {
      const t = jeu.temps, h = eco.heure, nuit = h >= 22 || h < 5, j = jeu.joueur.pos
      let peniche: THREE.Vector3 | null = null
      for (const w of jeu.services.trafic?.vehicules ?? []) if (w.pose.piece.nom === 'peniche') peniche = w.pos
      for (const f of bancs) {
        if (Math.abs(f.z - cam.z) + Math.abs(f.x - cam.x) > 120) continue
        const p = f.o.p, vx0 = nuit ? (f.nord ? 19 : -20) + (f.nord ? f.k : f.k - 3) * 1.15 : p.x + 2.6 * Math.sin(t * .075 + f.k * .7), vz = nuit ? (f.nord ? 60.4 : 74.3) : p.z
        const dx = Math.max(-.2 * dt, Math.min(.2 * dt, vx0 - f.x)), vit = dx / dt
        f.x += dx; f.z += Math.max(-.2 * dt, Math.min(.2 * dt, vz - f.z)); f.chemin += dx
        // ils plongent quand la peniche passe, quand on les approche, et un a un pour prendre l'huile epaisse
        const peur = (!!peniche && Math.abs(peniche.x - f.x) < 19 && Math.abs(peniche.z - f.z) < 9) || Math.hypot(j.x - f.x, j.z - f.z) < 5.5
        const tour = frac(t / 43 + f.k * .143), plonge = peur || (!nuit && tour < .09)
        if (f.plonge && !plonge && (f.x - cam.x) ** 2 + (f.z - cam.z) ** 2 < 900) jeu.services.particules?.bouffee(haut.set(f.x, EAU + .5, f.z), 'vapeur', .3)
        f.plonge = plonge
        f.sous += ((plonge ? (peur ? .42 : .3) : 0) - f.sous) * Math.min(1, dt * 1.6)
        f.penche += ((plonge ? 0 : .42 * Math.max(-1, Math.min(1, vit / .18))) - f.penche) * Math.min(1, dt * .8)
        const cap = (p.l ?? 0) * RAD, y = EAU - f.sous + .014 * Math.sin(t * 1.7 + f.k * 2)
        // le tambour penche autour de son essieu, a 30 cm de l'eau
        const cote = Math.sign(Math.sin(cap) || 1), a = f.penche * cote, s = Math.sin(a)
        M.makeRotationY(cap).multiply(R.makeRotationX(a)).setPosition(f.x - Math.sin(cap) * .3 * s, y + .3 * (1 - Math.cos(a)), f.z - Math.cos(cap) * .3 * s)
        f.o.ex.matrice(M)
        const cycle = f.o.piece.clips.find(x => x.nom === 'marche')
        if (cycle) { if (f.o.ex.a !== cycle) f.o.ex.jouer('marche', 0); f.o.ex.ta = frac(f.chemin * cote / 2.83) * cycle.duree }
      }
    }

    // ---------------- scolopendre : va-et-vient sur l'Artere
    const scolo = monde.poses.find(o => o.p.p === 'scolopendre_de_conduite'), posScolo = new THREE.Vector3(5.5, 1.4, scolo?.p.z ?? 42)
    let zs = scolo?.p.z ?? 42, sens = 1, arret = 0, marche = 34, parcours = 0
    function ramper(dt: number) {
      if (!scolo) return
      const S = D.scolopendre
      let but = sens > 0 ? S.a : S.de, travail = false, immobile = false
      // en coupure, elle gagne le bout de l'Artere le plus proche de la derniere chaleur
      const coupure = !eco.artere || eco.chaud.indexOf(false) >= 0
      if (coupure) { let z = zs, m = 0; for (const f of eco.fuites) if (eco.crache(f) && eco.debit(f) > m) { m = eco.debit(f); z = f.z } if (!m && braseros.length) z = braseroProche(v.set(S.x, 1.9, zs)).z; but = Math.max(S.de, Math.min(S.a, z)) }
      else if (arret > 0) { arret -= dt; travail = true }
      else if ((marche -= dt) <= 0) { marche = 34; arret = 14 }
      const d = but - zs
      if (travail || Math.abs(d) < .03) { immobile = true; if (!travail && !coupure) sens = -sens }
      else { const s = Math.sign(d) * Math.min(Math.abs(d), .2 * dt); zs += s; parcours += s }
      scolo.ex.placer(S.x, S.y, zs, 0); posScolo.z = zs
      const nom = travail ? 'travail' : immobile ? 'repos' : 'marche'
      const c = scolo.piece.clips.find(x => x.nom === nom)
      if (c && scolo.ex.a !== c) scolo.ex.jouer(nom, .4)
      if (nom === 'marche' && c) scolo.ex.ta = frac(parcours / (c.avance || .55)) * c.duree
    }

    // ---------------- reparateur et colmateuse, tels que l'ecosysteme les envoie
    const sorties = new Map<string, Sortie>()
    function chemin(i: number, genre: string): number[] {
      const f = eco.fuites[i], n = N[i]
      if (genre === 'colmateuse') return [4.4, f.z < 0 ? -48 : 48, 4.4, f.z - .45]
      const L = [D.depot_reparateur[0], D.depot_reparateur[1], D.depot_reparateur[0], 0], l = D.lieux[f.lieu], x = f.x + n.x * .3, z = f.z + n.z * .3
      if (l?.z === 0) L.push(l.x!, 0, l.x!, z); else if (l?.z !== undefined) L.push(0, 0, 0, l.z, x, l.z); else if (l) L.push(0, 0, l.x!, z)
      L.push(x, z); return L
    }
    const longueur = (L: number[]) => { let d = 0; for (let i = 2; i < L.length; i += 2) d += Math.hypot(L[i] - L[i - 2], L[i + 1] - L[i - 1]); return d }
    function avancerSur(s: Sortie, k: number, retour: boolean) {
      let reste = Math.max(0, Math.min(1, k)) * s.longueur, i = 2
      const L = s.chemin
      while (i < L.length - 2) { const d = Math.hypot(L[i] - L[i - 2], L[i + 1] - L[i - 1]); if (reste <= d) break; reste -= d; i += 2 }
      const dx = L[i] - L[i - 2], dz = L[i + 1] - L[i - 1], d = Math.hypot(dx, dz) || 1, u = Math.min(1, reste / d), x = L[i - 2] + dx * u, z = L[i - 1] + dz * u
      // la colmateuse garde son bras du cote de l'Artere : elle recule au lieu de tourner
      s.ex.placer(x, 0, z, s.ex.lot.piece.genre === 'vehicule' ? 0 : Math.atan2(retour ? -dx : dx, retour ? -dz : dz)); s.ex.visible = true
    }
    function cycleDe(s: Sortie, nom: string) { if (s.cycle !== nom) { s.cycle = nom; s.ex.jouer(nom, .2) } }
    function depecher(dt: number, t: number) {
      for (const [genre, s] of sorties) {
        const inter = eco.interventions.find(x => x.genre === genre)
        if (!inter && s.retour < 0) s.retour = t
        const f = eco.fuites[s.fuite], n = N[s.fuite], colm = genre === 'colmateuse'
        if (inter) {
          const k = (t - inter.depart) / Math.max(1, inter.arrivee - inter.depart)
          if (colm) { avancerSur(s, k, false); cycleDe(s, k < 1 ? 'marche' : 'travail') }
          else if (k < .82) { avancerSur(s, k / .82, false); cycleDe(s, 'marche') }
          else { const m = Math.min(1, (k - .82) / .18); s.ex.placer(f.x + n.x * (.3 - .18 * m), (f.y - .16) * m, f.z + n.z * (.3 - .18 * m), f.cap * RAD + Math.PI); cycleDe(s, k < 1 ? 'marche' : 'travail') }
          if (k >= 1 && !colm && jeu.services.particules && frac(t / 90) < dt * .4) jeu.services.particules.bouffee(v.set(f.x, f.y, f.z), 'etincelles', .4, n)
        } else {
          const k = 1 - (t - s.retour) / 3600
          if (k <= 0 || (!colm && repare.get(s.fuite)?.lot.piece === pieceRep)) { s.ex.visible = false; s.ex.lot.retirer(s.ex); sorties.delete(genre); continue }
          avancerSur(s, k, true); cycleDe(s, 'marche')
        }
        s.ex.avancer(dt)
      }
      for (const inter of eco.interventions) {
        if (sorties.has(inter.genre)) continue
        const L = chemin(inter.fuite, inter.genre), ex = bete(inter.genre === 'colmateuse' ? pieceColm : pieceRep, .42)
        sorties.set(inter.genre, { ex, fuite: inter.fuite, chemin: L, longueur: longueur(L), retour: -1, cycle: '' })
      }
    }

    // ---------------- les gestes du 0417
    const corps = () => jeu.services.corps
    /** jetons de la main a la main : par le corps s'il sait le faire, sinon directement dans la poche */
    const encaisser = (jetons: number, motif: string) => { const C = corps(); if (!C) return; if (C.crediter) C.crediter(jetons, motif); else C.jetons += jetons }
    const avis = (texte: string, genre: 'info' | 'dette' | 'gain' | 'danger' = 'info') => jeu.bus.dire('avis', { texte, genre })
    const son = (nom: string, p: THREE.Vector3, volume = 1) => jeu.services.son?.jouer(nom, p, volume)
    const dist = (x: number, z: number) => Math.hypot(x - jeu.joueur.pos.x, z - jeu.joueur.pos.z)
    const oeil = new THREE.Vector3(), rayon = new THREE.Vector3()
    /** pas de temoin, pas de suite : un Huissier a moins de 14 m, sans mur entre les deux */
    function vuParLHuissier(): boolean {
      // la règle des témoins est tenue par les organisations (œil de rue, Huissier, Haie) ; sans elles, l'Huissier seul
      const O = jeu.services.organisations; if (O) return O.temoin()
      const j = jeu.joueur.pos
      for (const a of jeu.services.foule?.proche(j, 14) ?? []) {
        if (a.espece !== 'huissier' && a.piece !== 'huissier') continue
        oeil.set(a.pos.x, a.pos.y + 1.7, a.pos.z); rayon.set(j.x, j.y + 1.4, j.z).sub(oeil); const L = rayon.length()
        const h = monde.collisions.rayon(oeil, rayon.divideScalar(L || 1), L)
        if (!h || h.distance > L - .4) return true
      }
      return false
    }
    /** amende : au livret, jamais sur les jetons */
    const amende = (th: number, motif: string) => {
      const C = corps() as (import('../noyau/services').Corps & { inscrire?: (m: 'saisie', mth: number, l: string) => void }) | undefined
      if (C?.inscrire) C.inscrire('saisie', th * 1000, motif); else C?.payer(th, motif)
    }
    let geste: { genre: 'serrer' | 'gratter'; i: number; reste: number; x: number; z: number; tic: number } | null = null
    const vues = new Set<number>()
    const aSignaler = () => { let m = -1; for (const i of vues) { const f = eco.fuites[i]; if (ouverte(f) && f.signalee < 0 && f.tuyau !== 'artere' && (m < 0 || eco.debit(f) > eco.debit(eco.fuites[m]))) m = i } return m }
    const prises = eco.fuites.map((f, i) => ({ pos: new THREE.Vector3(f.x, f.tuyau === 'veine' ? f.y : 1.4, f.z).addScaledVector(N[i], .5), nom: '', oter: null as null | (() => void) }))
    /** une seule prise par collier : serrer tant qu'il fuit, gratter la croute ensuite */
    function proposer() {
      const I = jeu.services.interactions; if (!I) return
      for (let i = 0; i < prises.length; i++) {
        const f = eco.fuites[i], p = prises[i], nom = f.tuyau !== 'lierre' ? '' : eco.crache(f) ? 'Serrer le collier · 20 s' : f.croute >= .5 ? 'Gratter la croûte · +0,2 th, vu : −600 th' : ''
        if (dist(f.x, f.z) < 8) vues.add(i)
        if (nom === p.nom) continue
        p.oter?.(); p.oter = null; p.nom = nom
        if (nom) p.oter = I.ajouter({ action: eco.crache(f) ? 'eco_serrer' : 'eco_gratter', nom, pos: p.pos, rayon: 1.8, info: { eco: i }, actif: () => !geste })
      }
    }
    const I = jeu.services.interactions
    const jourCaisse = { j: -1 }, fixes: (() => void)[] = []
    const fixe = (c: Parameters<NonNullable<typeof I>['ajouter']>[0]) => { if (I) fixes.push(I.ajouter(c)) }
    fixe({ action: 'eco_signaler', nom: 'Signaler une fuite · +0,2 th au livret', pos: new THREE.Vector3(D.guichet[0], 1.3, D.guichet[1]), rayon: 1.9, actif: () => aSignaler() >= 0 })
    eco.nids.forEach((q, i) => fixe({ action: 'eco_tiroir', nom: 'Ouvrir le tiroir du moule-nid · +2 th, vu : −3 th', pos: new THREE.Vector3(q.x - .65, 1, q.z), rayon: 1.7, info: { eco: i }, actif: () => eco.t >= eco.nids[i].tiroir }))
    if (scolo) fixe({ action: 'eco_caisse', nom: 'Donner une caisse à la scolopendre · 2 th', pos: posScolo, rayon: 2.2, actif: () => jourCaisse.j !== eco.jour })
    const sourdine = [
      jeu.bus.sur('agir', c => {
        const i = Number(c.info?.eco)
        if (c.action === 'recharge') cuveChaude = 150
        else if (c.action === 'eco_serrer' || c.action === 'eco_gratter') { geste = { genre: c.action === 'eco_serrer' ? 'serrer' : 'gratter', i, reste: c.action === 'eco_serrer' ? 20 : 3, x: jeu.joueur.pos.x, z: jeu.joueur.pos.z, tic: 0 } }
        else if (c.action === 'eco_signaler') { const k = aSignaler(); if (k >= 0 && eco.signaler(eco.fuites[k], 'joueur')) { corps()?.gagner(.2, 'fuite signalée'); son('tube_pneumatique', jeu.joueur.pos); avis('Fuite inscrite au guichet : 0,2 th au livret. File d’une à trois heures.', 'gain') } }
        else if (c.action === 'eco_tiroir') {
          if (!eco.ouvrirTiroir(i)) return
          son('choc_tole', jeu.joueur.pos, .6)
          encaisser(2, 'laiton d’un moule-nid')
          if (vuParLHuissier()) { amende(3, 'tiroir de nid forcé'); avis('Tiroir ouvert vu : 3 th d’amende au livret.', 'dette') } else avis('Un kilo de laiton trié : 2 th. Aucun rat neuf avant demain.', 'gain')
        } else if (c.action === 'eco_caisse') { if (corps()?.peutPayer?.(2) === false) { avis('Une caisse coûte 2 th. Ni jeton ni crédit.', 'danger'); return } jourCaisse.j = eco.jour; corps()?.payer(2, 'caisse à la scolopendre'); eco.troncons++; arret = 20; son('verin_course', posScolo); avis('La scolopendre prend la caisse. Un tronçon de l’Artère rhabillé de laine.', 'dette') }
      }),
    ]
    function tenirLeGeste(dt: number) {
      const g = geste; if (!g) return
      const f = eco.fuites[g.i], ihm = jeu.services.ihm
      const lache = dist(g.x, g.z) > .7 || (g.genre === 'serrer' && !eco.crache(f))
      if (lache) { geste = null; ihm?.invite(null); avis(g.genre === 'serrer' ? 'Collier lâché avant le dernier tour. La fuite continue.' : 'La raclette quitte la croûte.'); return }
      g.reste -= dt
      if ((g.tic -= dt) <= 0) { g.tic = g.genre === 'serrer' ? 1.1 : .45; son(g.genre === 'serrer' ? 'cliquet' : 'choc_tuyau', v.set(f.x, f.y, f.z), .6) }
      if (g.reste > 0) { ihm?.invite(`${g.genre === 'serrer' ? 'Serrer le collier' : 'Gratter la croûte'} · ${Math.ceil(g.reste)} s`, 'E'); return }
      geste = null; ihm?.invite(null)
      if (g.genre === 'serrer') { corps()?.depenser(900); if (eco.fermer(f, 'joueur')) { jeu.services.particules?.bouffee(v.set(f.x, f.y, f.z), 'vapeur', 1.4, N[g.i]); son('jet_vapeur_bref', v, .5); avis('Collier serré. Le dormeur d’en dessous perd son mur tiède.') } }
      else {
        const mm = eco.gratter(f); if (!mm) return
        jeu.services.particules?.bouffee(v.set(f.x, f.y - .3, f.z), 'suie', 1, N[g.i])
        encaisser(.2, 'sel gratté')
        if (vuParLHuissier()) { amende(600, 'croûte grattée'); avis('Raclette vue : 600 th au livret.', 'dette') } else avis('Un seau de sel : 0,2 th. La paroi est amincie.', 'gain')
      }
    }

    // ---------------- ce que les faits montrent et font entendre
    function dire(x: Fait) {
      const i = eco.fuites.findIndex(f => f.id === x.id), f = eco.fuites[i]
      // un film ne se couvre pas de messages du quartier
      if (jeu.services.sequences?.enCours && x.type !== 'fermee') return
      if (x.type === 'purges') silence = 3
      else if (x.type === 'rat_ne' || x.type === 'rat_vide') {
        const k = eco.nids.findIndex(q => q.id === x.id); if (k < 0) return
        if (x.type === 'rat_vide') { for (const q of pinces) if (q.nid === k) q.t = 10; return }
        tNid[k] = 3; if (nids[k]) jouer(nids[k], 'travail'); if (dist(eco.nids[k].x, eco.nids[k].z) < 22) son('coup_piston', v.set(eco.nids[k].x, 5.4, eco.nids[k].z), .5)
      } else if (x.type === 'ouverte') {
        const r = repare.get(i); if (r && r.lot.piece === pieceRep) r.visible = false
        v.set(f.x, f.y, f.z); jeu.services.particules?.bouffee(v, 'vapeur', x.cause.startsWith('coup') ? 4 : 2, N[i])
        if (dist(f.x, f.z) < 30) { son('jet_vapeur_bref', v); avis(x.cause.startsWith('coup') ? 'Coup de bélier : un joint éclate. Le secteur paie la vapeur perdue.' : 'Un joint usé lâche. Le secteur paie la vapeur perdue.', 'danger') }
      } else if (x.type === 'fermee') {
        if (x.cause.startsWith('tube')) marquer(i, f.tuyau === 'veine')
        if (!x.cause.startsWith('collier') && dist(f.x, f.z) < 30 && f.croute >= 1) avis(`Jauge : ${Math.ceil(f.croute)} mm de croûte, ${Math.ceil(f.croute) * TH_PAR_MM} th aux cinq abonnés.`, 'dette')
      }
    }

    const ctx: Contexte = { chaud: [true, true, true, true, true, true], artere: true }
    const mesure = { ms: 0, max: 0, images: 0 }
    let tic = 0
    const service: ServiceEcosysteme = {
      eco, mesure,
      derniereChaleur(p, sortie) { let m = 0, k = -1; eco.fuites.forEach((f, i) => { if (eco.crache(f) && eco.debit(f) > m) { m = eco.debit(f); k = i } }); if (k >= 0) return sortie.set(eco.fuites[k].x, eco.fuites[k].y, eco.fuites[k].z); return sortie.copy(braseros.length ? braseroProche(p) : p) },
      sauver: () => eco.sauver(), charger: s => eco.charger(s),
    }
    jeu.services.ecosysteme = service
    ;(jeu.services.sauvables ??= {}).ecosysteme = {
      etat: () => ({ eco: eco.sauver(), caisse: jourCaisse.j, vues: [...vues], repare: [...repare].filter(([, ex]) => ex.visible).map(([i, ex]) => [i, ex.lot.piece === pieceRep ? 1 : 0]) }),
      reprendre(e: any) {
        if (!e?.eco) return
        eco.charger(e.eco); jourCaisse.j = e.caisse ?? -1; vues.clear(); for (const i of e.vues ?? []) vues.add(i)
        // ce que l'etat ne garde pas est refait : traces de reparation, sorties en cours, jets, croutes, places des phalenes
        for (const ex of repare.values()) ex.lot.retirer(ex)
        repare.clear(); for (const [i, c] of e.repare ?? []) marquer(i, !!c)
        for (const s of sorties.values()) { s.ex.visible = false; s.ex.lot.retirer(s.ex) }
        sorties.clear(); if (geste) { geste = null; jeu.services.ihm?.invite(null) }
        for (const b of phalenes) { b.cible = -9; b.chemin.length = 0; b.i = 0 }
        tailles.fill(-1); tic = 0; souffler(); croutes(); proposer()
      },
    }
    souffler(); croutes(); proposer()

    return {
      nom: 'ecosysteme',
      avancer(dt: number) {
        if (!(dt > 0)) return
        const debut = performance.now(), V = jeu.services.vie, cam = jeu.moteur.camera.position, courant = jeu.jour.courant > .5
        // une scène coupe la dynamo pour l'image : le réseau, lui, garde son état (sinon coups de bélier après chaque film)
        if (!jeu.services.sequences?.enCours) {
          for (let i = 0; i < ctx.chaud.length; i++) { const r = V?.reseau.rues[i]; ctx.chaud[i] = courant && (!r || r.capillaire >= 3) }
          ctx.artere = courant && (!V || V.reseau.artere >= 8)
        }
        const t = maintenant()
        eco.aller(t, ctx)
        if (eco.journal.length) { for (const x of eco.journal) dire(x); eco.journal.length = 0; tic = 0 }
        if ((tic -= dt) <= 0) { tic = .25; souffler(); croutes(); proposer() }
        silence = Math.max(0, silence - dt); cuveChaude = Math.max(0, cuveChaude - dt)
        // les rats qui courent sont ceux des nids : la foule en anime jusqu'à quatorze, on cache le surplus
        const lot = magasin.lots.get('rat_de_laiton')
        if (lot) { const n = eco.rats; let k = 0; for (let i = 0; i < lot.ex.length; i++) { const r = lot.ex[i]; if (r.visible && ++k > n) r.visible = false } }
        voler(dt, cam); rouler(dt); guetter(dt); nager(dt, cam); ramper(dt); depecher(dt, t); tenirLeGeste(dt)
        const ms = performance.now() - debut; mesure.images++; mesure.ms += (ms - mesure.ms) / Math.min(mesure.images, 300); if (mesure.images > 10) mesure.max = Math.max(mesure.max, ms)
      },
      fermer() {
        for (const f of sourdine) f(); for (const p of prises) p.oter?.(); for (const f of fixes) f(); monde.jets = monde.jets.filter(j => !miens.has(j))
        for (const o of mousses) monde.retirer(o)
        for (const b of phalenes) b.ex.lot.retirer(b.ex)
        for (const ex of repare.values()) ex.lot.retirer(ex)
        for (const s of sorties.values()) s.ex.lot.retirer(s.ex)
        if (jeu.services.ecosysteme === service) delete jeu.services.ecosysteme
        delete jeu.services.sauvables?.ecosysteme
      },
    }
  },
} satisfies Definition
