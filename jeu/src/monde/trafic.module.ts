// Module trafic : pose les vehicules du quartier, les deplace selon trafic.ts, ecarte le joueur, sonne et souffle.
import * as THREE from 'three'
import type { Definition } from '../noyau/modules'
import type { Jeu, Module } from '../noyau/jeu'
import type { Trafic } from '../noyau/services'
import { Fabrique } from '../rendu/fabrique'
import type { Piece } from '../rendu/piece'
import type { Exemplaire } from '../rendu/lots'
import type { Jet, Pancarte, Pose, Repere } from './chargeur'
import { volume } from './trafic-volumes'
import { installerPont } from './trafic-pont'
import { GABARITS, Gels, ROULEURS, quartier, type Evenement, type Gabarits, type Mobile, type P2, type Reseau, type Zone } from './trafic'

/** vitesse a laquelle un corps glisse le long d'une caisse contre laquelle il marche */
const GLISSE = 1
// vitesse a laquelle les rotors d'une piece sont regles quand sa fiche ne le dit pas
const VNOM: Record<string, number> = { tramway: 4, convoi_locomotive: 1.2, convoi_wagon: 1.2, fiacre: 3, porteur: 1.2, fourgon_de_refonte: 1.5, rame_aerienne: 4.8, peniche: 1.2, aerostat: 5, porteuse_de_vapeur: 1.8, triporteur: 2.5, citerne: 1.5, chevre_a_vapeur: 1, colmateuse: 5, roue_de_pli: 4, dameur: 1, porte_corps: .6, draisine: 3, berline: 1.2 }
/** les rouleurs qui ont une chaudiere : eux seuls soufflent au depart */
const A_VAPEUR = new Set(['tramway', 'convoi', 'fiacre', 'fourgon', 'rame', 'peniche', 'aerostat', 'porteuse_de_vapeur', 'citerne', 'chevre_a_vapeur', 'colmateuse', 'dameur'])
/** ce qu'on lit sur la plaque du rouleur appele, a son arrivee (bestiaire/rouleurs) */
const PLAQUES: Record<string, string> = { porteuse_de_vapeur: '1 th le kilo. 0,4 le déplacement.', colmateuse: 'Fuite : place. Corps froid : veilleur.' }
const PIECES: Record<keyof Gabarits, string[]> = { tramway: ['tramway'], convoi: ['convoi_locomotive', 'convoi_wagon', 'convoi_wagon', 'convoi_wagon'], fiacre: ['fiacre'], porteur: ['porteur'], fourgon: ['fourgon_de_refonte'], rame: ['rame_aerienne'], peniche: ['peniche'], aerostat: ['aerostat'], ...(Object.fromEntries(ROULEURS.map(n => [n, [n]])) as Record<typeof ROULEURS[number], string[]>) }
const genreDe = (m: Mobile) => (m.ligne === 'tramway' ? 'tramway' : m.ligne) as keyof Gabarits

interface Element { nom: string; piece: Piece; dz: number; pose: Pose; pos: THREE.Vector3; cap: number; incl: number; fiche: { nom: string; pose: Pose; pos: THREE.Vector3; vitesse: number }; ancres: Repere[]; panneaux: Pancarte[]; jets: Jet[]; offert: boolean; passagers: Passager[] }
/** un Ouvre debout dans un tramway, tenu a une place de la piece */
interface Passager { ex: Exemplaire; pos: number[]; os: number; tourne: number; monte: boolean }

/** le noir derriere chaque viaduc, ou les tramways entrent et sortent du decor */
function tunnel(): Piece {
  const F = new Fabrique(), NOIR = 4, o = { ao: 0, suie: 1 }
  for (const z of [-5.2, 5.2]) F.boite(8.5, 0, z, 17, 8.4, .3, NOIR, o)
  F.boite(8.5, 8.4, 0, 17, .3, 10.7, NOIR, o); F.boite(8.5, -.35, 0, 17, .3, 10.7, NOIR, o); F.boite(17, 0, 0, .3, 8.4, 10.7, NOIR, o)
  return F.finir('tunnel_viaduc', 'structure')
}

const definition: Definition = {
  // avant les pancartes (20), pour que les plaques des vehicules entrent dans leur atlas
  nom: 'trafic', ordre: 15,
  async installer(jeu: Jeu) {
    const monde = jeu.monde
    // les pieces d'abord ; une absente recoit un volume a ses cotes au lieu du cube de secours
    const pieces = new Map<string, Piece>()
    for (const nom of new Set(Object.values(PIECES).flat())) {
      let p = await monde.piece(nom)
      const v = monde.absentes.includes(nom) ? volume(nom) : null
      if (v) { for (const o of monde.poses.filter(o => o.p.p === nom)) monde.retirer(o); jeu.magasin.lots.get(nom)?.liberer(); jeu.magasin.lots.delete(nom); p = v; monde.pieces.set(nom, p) }
      pieces.set(nom, p)
    }
    // les passagers des trams sortent d'un lot a part, sans jets de vapeur qui perceraient le toit
    const gabarit = await monde.piece('ouvre_serie_vii'), passager: Piece | null = monde.absentes.includes('ouvre_serie_vii') ? null : { ...gabarit, nom: 'trafic_passager', emetteurs: [], lampes: [] }
    // la peniche du plan devient celle qui circule
    for (const o of monde.poses.filter(o => o.p.p === 'peniche')) monde.retirer(o)
    monde.pieces.set('tunnel_viaduc', tunnel()); for (const s of [1, -1]) monde.poser({ p: 'tunnel_viaduc', x: s * 83, y: 0, z: 0, l: s > 0 ? 0 : 180 })
    // le rail se prolonge dans le noir, pour que la rame ne roule jamais dans le vide
    if (monde.pieces.has('rail_aerien')) for (const s of [-1, 1]) for (const x of [84, 96, 108]) monde.poser({ p: 'rail_aerien', x: s * x, y: 25.2, z: -17, l: 0 })

    // encombrements tires des pieces ; les bennes s'attellent par leurs ancres, sinon bout a bout
    const g: Gabarits = { ...GABARITS }, chaines = {} as Record<keyof Gabarits, { nom: string; dz: number }[]>
    for (const k of Object.keys(PIECES) as (keyof Gabarits)[]) {
      const L = PIECES[k].map(n => pieces.get(n)!), demi = Math.max(...L.map(p => Math.max(-p.min[0], p.max[0])))
      const attelage = (p: Piece, sens: number) => { const a = p.ancres.filter(x => x.genre === 'attelage').map(x => x.pos[2]); return a.length ? Math.max(...a.map(z => z * sens)) * sens : null }
      let z = 0; const dz = L.map((p, i) => { if (i) { const q = L[i - 1], a = attelage(q, -1), b = attelage(p, 1); z += a !== null && b !== null ? a - b : q.min[2] - .35 - p.max[2] } return z })
      const av = L[0].max[2], ar = -(dz[dz.length - 1] + L[L.length - 1].min[2]), c = (av - ar) / 2, h = (av + ar) / 2
      if (L.length > 1) { g[k] = [h, h, demi]; chaines[k] = PIECES[k].map((nom, i) => ({ nom, dz: dz[i] - c })) }
      else { const t = k === 'tramway' || k === 'rame' || k === 'fourgon' ? Math.max(av, ar) : 0; g[k] = [t || av, t || ar, demi]; chaines[k] = [{ nom: PIECES[k][0], dz: 0 }] }
    }
    const R: Reseau = quartier(g, monde.poses.filter(o => o.p.p === 'poste_mathurine' && o.p.y < 2).map(o => [o.p.x, o.p.z] as [number, number])), vehicules: Trafic['vehicules'] = []
    const corps = new Map<Mobile, Element[]>(R.mobiles.map(m => [m, chaines[genreDe(m)].map(c => ({ nom: c.nom, piece: pieces.get(c.nom)!, dz: c.dz, pos: new THREE.Vector3(), cap: 0, incl: 0 }) as unknown as Element)]))

    const P = { x: 0, z: 0 }, Q = { x: 0, z: 0 }, v3 = new THREE.Vector3(), v4 = new THREE.Vector3(), w3 = new THREE.Vector3(), tmp = [0, 0, 0]
    /** cap (radians, 0 = sud) et position d'un element le long de sa voie, les virages adoucis par la corde */
    function situer(m: Mobile, e: Element) {
      const sens = m.navette ? 1 : m.dir, s = m.s + e.dz * sens, k = Math.min(2, (e.piece.max[2] - e.piece.min[2]) * .35), a = m.chemin.point(s - k, P), b = m.chemin.point(s + k, Q)
      e.pos.set((a.x + b.x) / 2, m.chemin.y, (a.z + b.z) / 2); e.cap = Math.atan2((b.x - a.x) * sens, (b.z - a.z) * sens)
    }
    function placer(e: Element) {
      const ex = e.pose.ex, t = ex.m, c = Math.cos(e.cap), s = Math.sin(e.cap), ct = Math.cos(e.incl), st = Math.sin(e.incl)
      t[0] = c; t[1] = s * st; t[2] = s * ct; t[3] = e.pos.x; t[4] = 0; t[5] = ct; t[6] = -st; t[7] = e.pos.y; t[8] = -s; t[9] = c * st; t[10] = c * ct; t[11] = e.pos.z; ex.recentrer()
      const m = e.pose.m; for (let i = 0; i < 12; i++) m[i] = t[i]; const p = e.pose.p; p.x = e.pos.x; p.y = e.pos.y; p.z = e.pos.z; p.l = e.cap * 180 / Math.PI
    }
    /** chaque exemplaire est pose une fois ; « retirer » le cache sans liberer, pour que plaques et jets le suivent */
    function poser(m: Mobile, e: Element) {
      situer(m, e); const pose = monde.poser({ p: e.nom, x: e.pos.x, y: e.pos.y, z: e.pos.z, l: e.cap * 180 / Math.PI }); e.pose = pose; pose.ex.cadence = 0
      // peniche et aerostat sont des colosses : on les rend mobiles pour que leurs lampes suivent
      if (pose.fixe) { pose.fixe = pose.ex.fixe = false; monde.mobiles.push(pose); for (const s of pose.lampes) s.dynamique = true }
      // on ne monte pas a bord : ni siege ni porte ne sont proposes, seulement ce qui se lit ou se touche du dehors
      e.ancres = monde.ancres.filter(a => a.pose === pose && a.genre !== 'assise' && a.genre !== 'porte'); e.panneaux = monde.pancartes.filter(x => x.pose === pose); e.jets = monde.jets.filter(j => j.pose === pose); e.offert = true; offrir(e, false)
      e.passagers = []
      if (passager && m.ligne === 'tramway') {
        const places = e.piece.ancres.filter(a => a.genre === 'poste' && /debout/.test(String(a.metier)))
        for (let i = 0; i < places.length; i++) { const ex = jeu.magasin.lot(passager).ajouter(); ex.fixe = false; ex.visible = false; ex.graine = Math.random(); ex.suie = .1 + .5 * Math.random(); ex.jouer('repos', 0); e.passagers.push({ ex, pos: places[i].pos, os: places[i].os, tourne: (i % 2 ? 1 : -1) * Math.PI / 2 + (Math.random() - .5) * 1.1, monte: false }) }
        remplir(e)
      }
      e.fiche = { nom: m.nom, pose, pos: e.pos, vitesse: 0 }; pose.ex.visible = false; for (const s of pose.lampes) s.niveau = 0
    }
    /** portes, sieges et plaques ne sont proposes au joueur que vehicule a l'arret, a leur place du moment */
    function offrir(e: Element, oui: boolean) {
      if (oui === e.offert) return
      e.offert = oui
      if (!oui) { monde.ancres = monde.ancres.filter(a => a.pose !== e.pose); monde.pancartes = monde.pancartes.filter(x => x.pose !== e.pose); return }
      for (const a of e.ancres) direction(e, a.info.pos, a.info.dir, a.info.os, a.pos, a.dir)
      const L = e.piece.ancres.filter(a => a.genre === 'panneau') as any[]; e.panneaux.forEach((x, i) => { const a = L[i]; if (a) { direction(e, a.pos, a.dir, a.os, x.pos, x.dir); direction(e, a.pos, a.droite, a.os, x.pos, x.droite) } })
      monde.ancres.push(...e.ancres); monde.pancartes.push(...e.panneaux)
    }
    function montrer(e: Element, oui: boolean) {
      if (e.pose.ex.visible === oui) return
      e.pose.ex.visible = oui
      if (oui) vehicules.push(e.fiche); else { vehicules.splice(vehicules.indexOf(e.fiche), 1); offrir(e, false); for (const s of e.pose.lampes) s.niveau = 0; for (const p of e.passagers) p.ex.visible = false }
    }
    /** la releve remplit les trams, la nuit les vide */
    function remplir(e: Element) {
      const h = jeu.jour.heure, n = (h >= 5 && h < 7) || (h >= 17 && h < 19) ? 11 : h < 4 || h >= 23 ? 1 : 5, voulus = Math.max(0, n + Math.floor(Math.random() * 3) - 1)
      const ordre = e.passagers.map(p => [Math.random(), p] as const).sort((a, b) => a[0] - b[0]); ordre.forEach(([, p], i) => { p.monte = i < voulus; p.ex.visible = false })
    }
    /** les passagers suivent la caisse ; au-dela de 45 m on ne les distingue plus */
    function porter(e: Element, dt: number) {
      const k = jeu.moteur.camera.position, pres = e.pose.ex.visible && Math.abs(e.pos.x - k.x) + Math.abs(e.pos.z - k.z) < 45
      for (const p of e.passagers) {
        p.ex.visible = pres && p.monte
        if (!p.ex.visible) continue
        e.pose.ex.transformer(p.pos, p.os, v4); p.ex.placer(v4.x, v4.y, v4.z, e.cap + p.tourne, .94); p.ex.avancer(dt)
      }
    }
    /** les jets d'un vehicule suivent sa caisse, pour qu'on les entende d'ou ils sortent */
    function suivreJets(e: Element) {
      const k = jeu.moteur.camera.position
      if (!e.pose.ex.visible || Math.abs(e.pos.x - k.x) + Math.abs(e.pos.z - k.z) > 40) return
      for (const j of e.jets) direction(e, j.e.pos, j.e.dir, j.e.os, j.pos, j.dir)
    }
    /** la camera ne passe pas la tole : elle se rapproche du 0417 tant qu'un vehicule la couperait */
    let recul = 1
    function degager(dt: number) {
      const J = jeu.joueur; if (!J || jeu.cameraTenue || J.premiere) { recul = 1; return }
      const k = jeu.moteur.camera.position, hx = J.pos.x, hy = J.pos.y + J.oeil, hz = J.pos.z; let t = 1
      for (const [m, L] of corps) {
        if (!m.actif || m.chemin.y > 2 || m.ligne === 'porteur') continue
        for (const e of L) {
          if (Math.abs(e.pos.x - hx) + Math.abs(e.pos.z - hz) > 30) continue
          const c = Math.cos(e.cap), s = Math.sin(e.cap), p = e.piece, ax = hx - e.pos.x, az = hz - e.pos.z, bx = k.x - e.pos.x, bz = k.z - e.pos.z
          let de = 0, a = 1
          const o0 = ax * c - az * s, o1 = ax * s + az * c, o2 = hy - e.pos.y, d0 = bx * c - bz * s - o0, d1 = bx * s + bz * c - o1, d2 = k.y - e.pos.y - o2
          for (let i = 0; i < 3; i++) {
            const o = i === 0 ? o0 : i === 1 ? o1 : o2, d = i === 0 ? d0 : i === 1 ? d1 : d2, n = i === 0 ? 0 : i === 1 ? 2 : 1, lo = p.min[n] - .12, hi = p.max[n] + .12
            if (Math.abs(d) < 1e-6) { if (o < lo || o > hi) a = -1; continue }
            const u = (lo - o) / d, w = (hi - o) / d; de = Math.max(de, Math.min(u, w)); a = Math.min(a, Math.max(u, w))
          }
          if (de > 0 && de <= a) t = Math.min(t, de)
        }
      }
      recul = Math.min(t, recul + dt * 1.6)
      if (recul >= 1) return
      k.x = hx + (k.x - hx) * recul; k.y = hy + (k.y - hy) * recul; k.z = hz + (k.z - hz) * recul
      if (Math.hypot(k.x - hx, k.y - hy, k.z - hz) < .75) J.ex.visible = false
    }
    function direction(e: Element, pos: number[], dir: number[], os: number, p: THREE.Vector3, d: THREE.Vector3) { e.pose.ex.transformer(pos, os, p); for (let i = 0; i < 3; i++) tmp[i] = pos[i] + dir[i]; e.pose.ex.transformer(tmp, os, v3); d.subVectors(v3, p).normalize() }

    function animer(m: Mobile, e: Element, dt: number) {
      const ex = e.pose.ex, C = e.piece.clips, a = (n: string) => C.some(c => c.nom === n), roule = m.v > .03
      const geste = m.ici?.nom === 'nef' && m.attente > 15 && m.attente < 55 ? 'travail' : m.ici && (m.ligne === 'fourgon' || m.ligne === 'fiacre' || m.heures) ? 'travail' : m.ici && m.ligne === 'tramway' && m.attente < 9 ? 'ouvre' : null
      const veut = roule && a('marche') ? 'marche' : geste && a(geste) ? geste : 'repos'; if (ex.a?.nom !== veut) ex.jouer(veut, .4)
      // les roues (rotors) suivent la vitesse ; en poussant, elles tournent a l'envers
      const sens = m.navette ? m.dir : 1, vn = +e.piece.fiche.vitesse_nominale || VNOM[e.nom] || 1, c = ex.a
      const k = roule ? sens * m.v / vn : 0; ex.temps += dt * (roule ? k : m.ligne === 'porteur' ? 1 : 0)
      if (c) { const r = c.nom !== 'marche' ? 1 : c.avance && Math.abs(c.avance - 1) > .01 ? sens * m.v * c.duree / c.avance : k; ex.ta += dt * r; if (c.boucle) ex.ta = ((ex.ta % c.duree) + c.duree) % c.duree; else ex.ta = Math.max(0, Math.min(ex.ta, c.duree - 1e-3)) }
    }
    /** sous le viaduc les lampes s'eteignent une a une ; une coupure eteint ce qui tient au cable */
    function eclairer(m: Mobile, e: Element) {
      const eteint = m.cable && R.coupure, sol = m.chemin.y < 2
      for (const s of e.pose.lampes) s.niveau = eteint ? 0 : sol && m.bord ? Math.max(0, Math.min(1, (79 - Math.abs(s.pos.x)) / 6)) : 1
    }

    /** le joueur qui marche contre une caisse glisse le long d'elle, vers le bout le plus proche ; sans progres, de l'autre cote ;
     *  au bout de six secondes le vehicule arrete klaxonne et recule (trafic.ts, « ceder ») */
    const pousse = { e: null as Element | null, face: 0, sens: 1, temps: 0, depuis: 0, repere: 0, vu: -9, wx: 1, wz: 0 }
    function glisser(m: Mobile, e: Element, dt: number, lx: number, lz: number, px: number, pz: number) {
      const J = jeu.joueur, c = Math.cos(e.cap), s = Math.sin(e.cap), E = jeu.entrees
      if (Math.abs(E.avance) + Math.abs(E.cote) < .2 || J.bloque) return
      // ce que le joueur veut, dans le repere de la caisse : il faut que cela aille contre la face touchee
      const dx = Math.sin(J.lacet) * E.avance - Math.cos(J.lacet) * E.cote, dz = Math.cos(J.lacet) * E.avance + Math.sin(J.lacet) * E.cote
      const flanc = Math.abs(px) < Math.abs(pz), contre = flanc ? -(dx * c - dz * s) * Math.sign(px) : -(dx * s + dz * c) * Math.sign(pz)
      // qui marche le long de la caisse se debrouille seul
      if (contre < .25) return
      const face = flanc ? 1 : 2, u = flanc ? lz : lx, long = flanc ? dx * s + dz * c : dx * c - dz * s, tx = flanc ? s : c, tz = flanc ? c : -s
      if ((pousse.e !== e || pousse.face !== face) && jeu.temps - pousse.vu < .3 && Math.abs(tx * pousse.wx + tz * pousse.wz) > .7) {
        // d'une caisse a l'autre (entre deux voies, entre deux bennes) on garde le meme sens dans la rue
        pousse.e = e; pousse.face = face; pousse.sens = tx * pousse.wx + tz * pousse.wz >= 0 ? 1 : -1; pousse.repere = u
      } else if (pousse.e !== e || pousse.face !== face || jeu.temps - pousse.vu > 3) { pousse.e = e; pousse.face = face; pousse.sens = Math.abs(long) > .3 ? Math.sign(long) : u >= (flanc ? (e.piece.min[2] + e.piece.max[2]) / 2 : 0) ? 1 : -1; pousse.temps = pousse.depuis = 0; pousse.repere = u }
      pousse.temps += dt; pousse.vu = jeu.temps; pousse.wx = tx * pousse.sens; pousse.wz = tz * pousse.sens
      // le cote choisi est tenu jusqu'au bout : on n'en change que sans progres
      if ((pousse.depuis += dt) > 1.2) { if (Math.abs(u - pousse.repere) < .3) { pousse.sens = -pousse.sens; pousse.wx = -pousse.wx; pousse.wz = -pousse.wz } pousse.depuis = 0; pousse.repere = u }
      // son propre pas vers l'autre bout est annule, sinon il defait la glissade
      const g = (pousse.sens * GLISSE - pousse.sens * Math.min(0, pousse.sens * (flanc ? J.v.x * s + J.v.z * c : J.v.x * c - J.v.z * s))) * dt, ox = flanc ? 0 : g, oz = flanc ? g : 0
      J.pos.x += ox * c + oz * s; J.pos.z += -ox * s + oz * c
      if (pousse.temps > 6 && R.ceder(m)) pousse.temps = 0
    }
    /** la tole ne traverse pas : le joueur est repousse par le plus court cote */
    function ecarter(m: Mobile, e: Element, dt: number) {
      // le porteur est un Ouvré à pied, pas une caisse : son corps seul arrête, sa charge et ses bras se contournent (sinon sa file, devant les postes, coince le joueur contre la tôle)
      const J = jeu.joueur, p = m.ligne === 'porteur' ? { min: [-.35, e.piece.min[1], -.45], max: [.35, e.piece.max[1], .35] } : e.piece, dx = J.pos.x - e.pos.x, dz = J.pos.z - e.pos.z
      if (Math.abs(dx) + Math.abs(dz) > 36 || J.pos.y > e.pos.y + p.max[1] || J.pos.y + J.hauteur < e.pos.y + p.min[1]) return
      const c = Math.cos(e.cap), s = Math.sin(e.cap), lx = dx * c - dz * s, lz = dx * s + dz * c, r = J.rayon
      const g1 = lx - (p.min[0] - r), d1 = p.max[0] + r - lx, g2 = lz - (p.min[2] - r), d2 = p.max[2] + r - lz
      if (g1 <= 0 || d1 <= 0 || g2 <= 0 || d2 <= 0) return
      const px = g1 < d1 ? -g1 : d1, pz = g2 < d2 ? -g2 : d2, pas = (m.v + 1.8) * dt
      let ox = 0, oz = 0; if (Math.abs(px) < Math.abs(pz)) ox = Math.sign(px) * Math.min(Math.abs(px), pas); else oz = Math.sign(pz) * Math.min(Math.abs(pz), pas)
      J.pos.x += ox * c + oz * s; J.pos.z += -ox * s + oz * c; glisser(m, e, dt, lx, lz, px, pz); monde.collisions.pousser(J.pos, r, J.hauteur)
    }

    const son = (nom: string, p: THREE.Vector3, v = 1) => jeu.services.son?.jouer(nom, p, v)
    const devant = (m: Mobile, h: number) => { m.chemin.point(m.s + m.dir * m.av, P); return w3.set(P.x, m.chemin.y + h, P.z) }
    /** la vapeur de depart sort des purgeurs de la piece, a defaut du bas de caisse */
    function souffler(m: Mobile, force: number) {
      const e = corps.get(m)![0], vap = jeu.services.particules; if (!vap || !e.pose.ex.visible || !A_VAPEUR.has(m.ligne)) return
      let n = 0; for (const k of e.piece.emetteurs) if (k.genre === 'vapeur') { direction(e, k.pos, k.dir, k.os, v4, w3); vap.bouffee(v4, 'vapeur', force, w3); n++ }
      if (!n) for (const x of [-1, 1]) { const c = Math.cos(e.cap), s = Math.sin(e.cap), lx = x * e.piece.max[0] * .9, lz = e.piece.max[2] * .5; v4.set(e.pos.x + lx * c + lz * s, e.pos.y + .45, e.pos.z - lx * s + lz * c); vap.bouffee(v4, 'vapeur', force, w3.set(x * c, -.1, -x * s)) }
    }
    // trois coups au croisement annonce ; le carrefour sonne a son timbre
    const gongs: { dans: number; p: THREE.Vector3 }[] = []
    R.signal = (e: Evenement, m: Mobile, z?: Zone) => {
      if (e === 'entree') { if (m.ligne === 'tramway') for (const el of corps.get(m)!) remplir(el) }
      else if (e === 'sonne') son('cloche_tram', devant(m, 2), 1)
      else if (e === 'cloche') son('cloche_tram', devant(m, 2.4), .6)
      else if (e === 'gong' && z) { const p = z.nom === 'carrefour' ? new THREE.Vector3(11.6, 4, -4.6) : new THREE.Vector3((z.x0 + z.x1) / 2, 4, (z.z0 + z.z1) / 2); for (const dans of [0, .6, 1.2]) gongs.push({ dans, p }) }
      else if (e === 'depart' && A_VAPEUR.has(m.ligne)) { souffler(m, 1.6); son('jet_vapeur_bref', devant(m, .8), .8) }
      else if (e === 'arret' && m.ici?.nom === 'appel') { souffler(m, 2); son('soupape', devant(m, 1), .8); if (PLAQUES[m.ligne]) jeu.bus.dire('avis', { texte: PLAQUES[m.ligne], genre: 'info' }) }
      else if (e === 'arret' && (m.ligne === 'tramway' || m.ligne === 'convoi')) son('soupape', devant(m, 1), .6)
    }

    const pont = installerPont(jeu, R)
    let coupeRue = false, heure = jeu.jour.heure
    const fini = jeu.bus.sur('coupure', c => { if (c.rue === 0) coupeRue = !c.ouverte })
    const fourgon = R.mobiles.find(m => m.ligne === 'fourgon')!
    function synchroniser(dt: number) {
      const J = jeu.joueur
      // les retraits d'abord : les interactions ne refont leur index que si le nombre d'ancres change d'une image a l'autre
      let retire = false
      for (const [m, L] of corps) for (const e of L) if (e.offert && (!m.actif || m.attente <= 0)) { offrir(e, false); retire = true }
      for (const [m, L] of corps) for (const e of L) {
        if (!m.actif) { montrer(e, false); continue }
        situer(m, e); montrer(e, true)
        const sens = m.navette ? m.dir : 1, but = Math.max(-.01, Math.min(.01, -m.a * sens * .008)); e.incl += (but - e.incl) * Math.min(1, dt * 4)
        placer(e); animer(m, e, dt); eclairer(m, e); e.fiche!.vitesse = m.v
        if (!retire && m.attente > 0) offrir(e, true)
        porter(e, dt); suivreJets(e)
        if (J && m.chemin.y < 2 && dt) ecarter(m, e, dt)
      }
    }
    /** ce qui ferme une file sans etre le joueur : un corps arrete, les peignes de la Haie */
    function corpsSurLaVoie() {
      let n = 0
      const noter = (x: number, y: number, z: number, r: number) => { const c = R.corps[n] ??= { x: 0, y: 0, z: 0, r: 0 }; c.x = x; c.y = y; c.z = z; c.r = r; n++ }
      const F = jeu.services.foule as any
      if (F) {
        for (const a of F.acteurs) { const h = a.h; if (h && !a.cache && (h.cadence <= 0 || h.etat === 'gele' || h.etat === 'saisi')) noter(a.pos.x, a.pos.y, a.pos.z, .35) }
        // les obstacles etroits de la foule sont les membres de la Haie (y loin sous terre en stalle) ; la balayeuse, large, s'ecarte seule
        if (F.obstacles) for (const o of F.obstacles) if (o.r < 1 && o.y > -100) noter(o.x, o.y, o.z, o.r)
      }
      R.n = n
    }
    /** un corps gele ferme une file sans fin : au bout de dix minutes de monde, le reparateur le tire sur le trottoir */
    const gels = new Gels(), oeil = new THREE.Vector3(), rayon = new THREE.Vector3()
    let tGels = 0
    function rangerGeles(dt: number) {
      if ((tGels -= dt) > 0) return
      tGels = .5
      const F = jeu.services.foule as any, V = jeu.services.vie
      if (!F?.ranger || !V || F.enRattrapage) return
      for (const a of F.acteurs) {
        const h = a.h; if (!h) continue
        const gele = a.mode !== 'recit' && !a.cache && (h.cadence <= 0 || h.etat === 'gele' || h.etat === 'saisi') && R.surVoie(a.pos.x, a.pos.z)
        if (!gels.voir(a.id, gele, V.horloge.t)) continue
        // on le tire a portee de bras d'un trottoir : ni mur entre les deux, ni vide dessous
        const y = a.pos.y, p = R.degager(a.pos.x, a.pos.z, .35, (x, z) => {
          if (monde.collisions.sol(x, y + .9, z, 1.6) === null) return false
          oeil.set(a.pos.x, y + .5, a.pos.z); rayon.set(x - oeil.x, 0, z - oeil.z); const d = rayon.length()
          return !monde.collisions.rayon(oeil, rayon.divideScalar(d), d + .2)
        })
        if (p) F.ranger(a, p.x, p.z)
      }
    }
    // le porte-corps ne sort que le lendemain d'une refonte
    let refonte = false, ecoute: (() => void) | undefined
    const porteCorps = R.mobiles.find(m => m.ligne === 'porte_corps')!, citerne = R.mobiles.find(m => m.ligne === 'citerne')!
    let coupe = false
    function avancer(dt: number) {
      if (dt <= 0) return
      const J = jeu.joueur, h = jeu.jour.heure; if (Number.isNaN(heure)) heure = h; if (J) { R.joueur.x = J.pos.x; R.joueur.y = J.pos.y; R.joueur.z = J.pos.z; R.joueur.r = J.rayon; R.joueur.la = true }
      // la simulation arrive avec la foule, installee apres ce module
      ecoute ??= jeu.services.vie?.abonner(e => { if (e.type === 'refonte') refonte = true })
      R.coupure = coupeRue || jeu.jour.courant < .5
      // les bornes gelent : la citerne sort une fois de plus
      if (R.coupure && !coupe && !R.arretees.has('citerne')) R.partir(citerne)
      coupe = R.coupure
      R.heures(heure, h)
      if (refonte && (5 + 10 / 60 - heure + 24) % 24 <= (h - heure + 24) % 24 && h !== heure) { R.partir(porteCorps); refonte = false }
      corpsSurLaVoie()
      rangerGeles(dt)
      if (heure < 16.7 && h >= 16.7 && h < 19 && !fourgon.actif) fourgon.delai = 0
      heure = h
      R.avancer(dt); synchroniser(dt); pont(dt); degager(dt)
      for (let i = gongs.length - 1; i >= 0; i--) if ((gongs[i].dans -= dt) <= 0) son('cloche_tram', gongs.splice(i, 1)[0].p, 1)
    }
    for (const [m, L] of corps) for (const e of L) poser(m, e)
    // ouverture du jeu : les tournees commencees avant cette heure sont deja en route
    for (const m of R.mobiles) if (m.heures) for (const h of m.heures) { const fait = (heure - h + 24) % 24; if (fait < 6) R.enRoute(m, fait * 3600 / (jeu.allure || 30)) }
    synchroniser(0); pont(0)
    /** le crochet du rouleur appele : parcours en largeur depuis le devant de la borne jusqu'a sa file, a travers ce qu'un
     *  corps de sa largeur franchit, sans jamais toucher les rails des tramways ni ceux du convoi */
    function crochet(bx: number, bz: number): P2[] | undefined {
      const PAS = .5, R_ = .8, col = monde.collisions, q = new THREE.Vector3(), cle = (i: number, j: number) => i * 4096 + j
      const libre = (x: number, z: number) => {
        if (Math.abs(z) < 2.41 + R_ || (Math.abs(x) < 1.2 + R_ && z > -60 && z < 60) || col.sol(x, .7, z, 1.6) === null) return false
        q.set(x, .03, z); col.pousser(q, R_, 1.8); return Math.hypot(q.x - x, q.z - z) < .08 && Math.abs(q.y) < .4
      }
      // sa file : le circuit interieur, hors des carrefours
      const enFile = (x: number, z: number) => (Math.abs(Math.abs(z) - 27) < .3 && Math.abs(x) < 67.3) || (Math.abs(Math.abs(x) - 67.3) < .3 && Math.abs(z) < 27)
      const venu = new Map<number, number>(), cases: [number, number][] = [], i0 = Math.round(bx / PAS), j0 = Math.round(bz / PAS)
      // on part de toutes les places a moins de 4 m que rien ne separe de la borne, les plus proches d'abord
      const o = new THREE.Vector3(), d = new THREE.Vector3(), voit = (x: number, z: number) => { d.set(bx - x, 0, bz - z); const l = d.length(); return l < 1.2 || !col.rayon(o.set(x, 1, z), d.divideScalar(l), l - 1.1) }
      for (let r = 0; r <= 8; r++) for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) if (Math.max(Math.abs(i), Math.abs(j)) === r && libre((i0 + i) * PAS, (j0 + j) * PAS) && voit((i0 + i) * PAS, (j0 + j) * PAS)) { cases.push([i0 + i, j0 + j]); venu.set(cle(i0 + i, j0 + j), -1) }
      for (let n = 0; n < cases.length && n < 12000; n++) {
        const [i, j] = cases[n]
        if (enFile(i * PAS, j * PAS)) {
          const pts: P2[] = []; for (let k = n; k >= 0; k = venu.get(cle(cases[k][0], cases[k][1]))!) pts.push({ x: cases[k][0] * PAS, z: cases[k][1] * PAS })
          // on ne garde que les coins
          return pts.filter((p, k) => k === 0 || k === pts.length - 1 || Math.abs((p.x - pts[k - 1].x) * (pts[k + 1].z - p.z) - (p.z - pts[k - 1].z) * (pts[k + 1].x - p.x)) > 1e-6)
        }
        for (const [di, dj] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) { const k = cle(i + di, j + dj); if (venu.has(k) || Math.abs(i + di - i0) > 80 || Math.abs(j + dj - j0) > 80 || !libre((i + di) * PAS, (j + dj) * PAS)) continue; venu.set(k, n); cases.push([i + di, j + dj]) }
      }
    }
    /** vrai la ou le joueur ne voit pas un rouleur se poser : loin, ou derriere un mur, pour l'oeil comme pour la camera */
    function cache(x: number, z: number): boolean {
      const J = jeu.joueur, d = Math.hypot(x - J.pos.x, z - J.pos.z)
      if (d < 14) return false
      if (d > 75) return true
      const vers = new THREE.Vector3(), cam = jeu.moteur.camera.position
      return [new THREE.Vector3(J.pos.x, J.pos.y + J.oeil, J.pos.z), cam].every((o, k) => [.6, 2].every(h => { if (k && cam.lengthSq() < 1e-6) return true; vers.set(x - o.x, h - o.y, z - o.z); const l = vers.length(); return !!monde.collisions.rayon(o, vers.divideScalar(l), l - 1) }))
    }
    const service: Trafic = {
      vehicules, ligne(nom, marche) { const n = nom === 'trams' ? 'tramway' : nom; if (marche) R.arretees.delete(n); else R.arretees.add(n) },
      appeler(nom, p) { return R.appeler(nom, p.x, p.z, 40, { crochet: nom.startsWith('porteuse') ? crochet(p.x, p.z) : undefined, cache }) },
    }
    jeu.services.trafic = service
    ;(jeu.services.sauvables ??= {}).trafic = { etat: () => ({ ...R.etat(), refonte }), reprendre(e: any) { R.reprendre(e); refonte = !!e?.refonte; gels.vider(); heure = NaN; synchroniser(0); pont(0) } }
    const module: Module & { reseau: Reseau } = { nom: 'trafic', avancer, fermer() { fini(); ecoute?.(); if (jeu.services.trafic === service) delete jeu.services.trafic }, reseau: R }
    return module
  }
}
export default definition
