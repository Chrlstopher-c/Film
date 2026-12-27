// Module « organisations » : rend les règles visibles. Gestes aux locaux, marques sur le corps, témoins qui rentrent le dire,
// Haie de 8 h et 20 h, balle et collier, pince, volet, goupilles. Aucune jauge : tout est un objet, un son ou une phrase.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Acteur, Corps } from '../noyau/services'
import type { Cible } from '../noyau/bus'
import { branche, osNomme, partie, vraie } from './pieces-outils'
import { GOUPILLES, INSIGNES } from './pieces-citees'
import type { Exemplaire, Lot } from '../rendu/lots'
import { Fabrique } from '../rendu/fabrique'
import { idMatiere } from '../rendu/matieres'
import { plan } from './chargeur'
import type { Pose } from './chargeur'
import { TRAVAIL, RAPPORT_CUVE_TRAVAIL, CAPACITE_VAPEUR } from '../vie/energie.ts'
import donnees from '../../donnees/organisations.json'
import { Organisations, tirerAffilies, voit, GESTES, type Ctx, type Donnees, type Geste, type Marquee, type Signal, type Temoin, MARQUEES } from './organisations.ts'

export interface ServiceOrganisations {
  /** nombre de marques visibles d'une organisation sur le 0417 (0 à 3) */ marque(o: Marquee): number
  readonly encoches: number
  /** plaque de la Fonderie vissée à la poitrine */ readonly plastron: boolean
  /** une visite de l'Huissier par jour au plus, quel qu'en soit le motif : false si elle est déjà facturée */ visiteHuissier(): boolean
  /** un œil de rue, l'Huissier ou la Haie voit le 0417 (moins de 14 m, sans mur) */ temoin(): boolean
  sauver(): string; charger(s: string): void
}
declare module '../noyau/services' { interface Services { organisations?: ServiceOrganisations } }

const D = donnees as unknown as Donnees
const Z_RUE = -27.6, HAIE_DEPART = 70.5, HAIE_FIN = 9, ECART = 1.05

export default {
  nom: 'organisations', ordre: 85,
  async installer(jeu: Jeu) {
    const S = jeu.services, org = new Organisations(D, jeu.jour.heure, 1), J = jeu.joueur, mondeJ = jeu.monde
    const vie = S.vie, corps = S.corps as (Corps & { capaciteMain?: number; presence?: number; agit?: any; inscrire?: (m: string, mth: number, l: string) => void }) | undefined
    // l'Huissier et le Vannier ont leur métier : ni sans-numéro, ni fidèles, ni goupille à la règle
    const civils = vie ? vie.habitants.filter(h => h !== vie.huissier && h !== vie.vannier) : []
    const aff = vie ? tirerAffilies(civils, vie.graine, D) : { moule: [] as number[], souffleurs: [] as number[], insolvables: [] as number[] }
    if (vie) org.garnirRegle(civils)
    const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z)
    const sol = (x: number, z: number) => mondeJ.collisions.sol(x, 3, z, 6) ?? 0
    const L: Record<string, THREE.Vector3> = {}
    for (const [k, p] of Object.entries(D.lieux)) L[k] = V(p[0], sol(p[0], p[2]), p[2])
    const son = (nom: string, p?: THREE.Vector3 | null, v?: number) => S.son?.jouer(nom, p ?? null, v)
    const avis = (cle: string, genre: any = 'info') => jeu.bus.dire('avis', { texte: D.avis[cle] ?? cle, genre })
    const dist = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z)

    // ----- pièces fabriquées : marques, outils, plaques mobiles -----
    const M = Object.fromEntries(['laiton', 'laiton_mat', 'fer_noir', 'acier', 'fer_blanc', 'email_bleu', 'peinture_creme', 'trou', 'mailles', 'laine_laitier', 'peinture_rouge', 'lampe', 'tole_rouillee'].map(n => [n, Math.max(0, idMatiere(n))]))
    const lots = new Map<string, Lot>()
    const lot = (nom: string, f: (F: Fabrique) => void): Lot => { let l = lots.get(nom); if (!l) { const F = new Fabrique(); f(F); lots.set(nom, l = jeu.magasin.lot(F.finir('org_' + nom, 'objet'))) } return l }
    const ex = (l: Lot, x = 0, y = 0, z = 0, lacet = 0): Exemplaire => { const e = l.ajouter(); e.fixe = false; e.visible = false; e.placer(x, y, z, lacet); return e }
    const pEcrou = lot('ecrou', F => { F.boite(0, -.028, 0, .085, .056, .085, M.laiton); F.boite(0, .028, 0, .04, .006, .04, M.trou) })
    const pPoche = lot('poche', F => { F.boite(0, -.04, 0, .05, .08, .1, M.fer_blanc, { usure: .5 }); for (const z of [-.035, .035]) F.boite(-.028, .025, z, .012, .012, .012, M.laiton) })
    const pPlastron = lot('plastron', F => { F.boite(0, -.028, 0, .1, .056, .014, M.email_bleu, { usure: .3 }); for (const x of [-.038, .038]) F.boite(x, -.006, .009, .013, .013, .008, M.laiton) })
    const pGoupille = lot('goupille', F => { F.boite(0, -.05, 0, .018, .11, .018, M.laiton); F.boite(0, .06, 0, .04, .022, .022, M.laiton) })
    const pCraie = lot('craie', F => { F.boite(0, -.016, 0, .032, .032, .008, M.peinture_creme) })
    const pDent = lot('dent', F => { F.boite(0, -.04, 0, .038, .062, .018, M.acier); F.boite(0, .02, 0, .016, .1, .008, M.mailles) })
    const pFiche = lot('fiche', F => { F.boite(0, -.09, 0, .085, .18, .008, M.laiton_mat, { usure: .6 }) })
    const pCran = lot('cran', F => { F.boite(0, -.007, 0, .022, .014, .012, M.trou) })
    const pCle = lot('cle', F => { F.boite(0, -.2, 0, .02, .24, .02, M.acier); F.boite(0, .04, 0, .1, .03, .03, M.acier); F.boite(0, -.235, 0, .034, .035, .034, M.fer_noir) })
    const pBalle = lot('balle', F => { F.boite(0, 0, 0, .72, .5, .46, M.laine_laitier); for (const x of [-.22, .22]) F.boite(x, -.008, 0, .035, .516, .476, M.fer_noir) })

    /** ce que chaque organisation accroche au corps : un exemplaire par marque, posé en surface dans le repère du 0417 au repos (x à sa gauche) */
    const POSTES: Record<Marquee, [Lot, number[][]]> = {
      bras: [pEcrou, [[.29, 1.52, .03], [.3, 1.52, -.07], [.28, 1.52, .12]]],
      moule: [pPoche, [[-.235, .95, 0], [-.235, .86, 0], [-.235, .77, 0]]],
      fonderie: [pPlastron, [[.12, 1.38, .212], [.12, 1.31, .209], [.12, 1.24, .2]]],
      insolvables: [pGoupille, [[-.29, 1.52, .02], [-.29, 1.52, -.05], [-.29, 1.52, .09]]],
      souffleurs: [pCraie, [[-.13, .99, .158], [-.06, .99, .172], [-.095, 1.05, .168]]],
      commune: [pDent, [[-.12, 1.4, .236], [-.07, 1.4, .222], [-.02, 1.4, .216]]],
    }
    /** os : l'os du sommet le plus proche, pour que la marque suive le corps ; -1 : tenu devant soi */
    interface Porte { e: Exemplaire; /** la vraie pièce : de sa fixation à la surface du corps */ loc?: THREE.Matrix4; o: number[]; org: Marquee | 'fiche' | 'cran' | 'cle' | 'balle' | 'dent'; k: number; os: number }
    const corpsP = J.ex.lot.piece, sommets = corpsP.attributs.aPos.array, pas = corpsP.etendue / 65535
    const osDe = (o: number[]) => { let os = 0, d = Infinity; for (let i = 0; i < sommets.length; i += 4) { const x = sommets[i] * pas + corpsP.min[0] - o[0], y = sommets[i + 1] * pas + corpsP.min[1] - o[1], z = sommets[i + 2] * pas + corpsP.min[2] - o[2], k = x * x + y * y + z * z; if (k < d) { d = k; os = sommets[i + 3] } } return os }
    const portes: Porte[] = []
    // les vraies insignes, un sous-objet par marque, l'origine ramenée à sa fixation ; sans le .bin, les volumes ci-dessus
    const insignes = await vraie(mondeJ, 'insignes_de_corps')
    const insigne = (m: keyof typeof INSIGNES): [Lot, THREE.Vector3] | null => {
      const os = insignes ? osNomme(insignes, INSIGNES[m]) : -1; if (os < 0) return null
      const nom = 'insigne_' + m; let l = lots.get(nom); if (!l) lots.set(nom, l = jeu.magasin.lot(partie(insignes!, 'org_' + nom, branche(insignes!, os))))
      return [l, new THREE.Vector3(...insignes!.os[os].pos)]
    }
    /** faces du corps : la marque regarde devant (0), à sa gauche, à sa droite ou derrière */
    const LACET = { devant: 0, gauche: Math.PI / 2, droite: -Math.PI / 2, dos: Math.PI }
    const FACES: Record<keyof typeof INSIGNES, number> = { bras: LACET.gauche, moule: LACET.droite, fonderie: LACET.devant, insolvables: LACET.droite, souffleurs: LACET.devant, commune: LACET.devant, fiche: LACET.dos }
    const poseur = (m: keyof typeof INSIGNES, pivot: THREE.Vector3) => new THREE.Matrix4().makeRotationY(FACES[m]).multiply(new THREE.Matrix4().makeTranslation(-pivot.x, -pivot.y, -pivot.z))
    /** la vraie marque est plate : sa fixation est posée sur la tôle, le long de la face où elle regarde. Des rayons
     *  sous son emprise, sur les triangles du corps : la tôle bombée a trop peu de sommets pour s'y fier */
    const surLaTole = (o: number[], lacet: number) => {
      const nx = Math.round(Math.sin(lacet)), nz = Math.round(Math.cos(lacet)), ix = corpsP.indices.array, n0 = corpsP.niveaux[0]
      const u0 = o[0] * nz - o[2] * nx, ici = o[0] * nx + o[2] * nz, u = [0, 0, 0], v = [0, 0, 0], d = [0, 0, 0]; let loin = -Infinity
      for (let t = n0.debut; t < n0.debut + n0.opaque; t += 3) {
        for (let c = 0; c < 3; c++) { const i = ix[t + c] * 4, x = sommets[i] * pas + corpsP.min[0], y = sommets[i + 1] * pas + corpsP.min[1], z = sommets[i + 2] * pas + corpsP.min[2]; u[c] = x * nz - z * nx; v[c] = y; d[c] = x * nx + z * nz }
        const det = (v[1] - v[2]) * (u[0] - u[2]) + (u[2] - u[1]) * (v[0] - v[2]); if (Math.abs(det) < 1e-9) continue
        for (const [du, dv] of [[0, -.015], [-.03, 0], [.03, 0], [-.03, -.035], [.03, -.035]]) {
          const pu = u0 + du - u[2], pv = o[1] + dv - v[2], a = ((v[1] - v[2]) * pu + (u[2] - u[1]) * pv) / det, b = ((v[2] - v[0]) * pu + (u[0] - u[2]) * pv) / det
          if (a < 0 || b < 0 || a + b > 1) continue
          const h = a * d[0] + b * d[1] + (1 - a - b) * d[2]; if (h > loin && h < ici + .12) loin = h
        }
      }
      const e = loin > -Infinity ? loin - ici : 0
      return [o[0] + nx * e, o[1], o[2] + nz * e]
    }
    const accrocher = (l: Lot, o: number[], org: Porte['org'], k: number, tenu = false) => {
      const vrai = org in INSIGNES ? insigne(org as keyof typeof INSIGNES) : null
      if (vrai && !tenu) o = surLaTole(o, FACES[org as keyof typeof INSIGNES])
      portes.push({ e: ex(vrai?.[0] ?? l), loc: vrai ? poseur(org as keyof typeof INSIGNES, vrai[1]) : undefined, o, org, k, os: tenu ? -1 : osDe(o) })
      if (vrai) portes[portes.length - 1].e.jouer('repos', 0)
    }
    for (const [o, [l, places]] of Object.entries(POSTES) as [Marquee, [Lot, number[][]]][]) places.forEach((p, k) => accrocher(l, p, o, k))
    // la vraie fiche est couchée (180 x 80 mm) : les encoches du jeu s'alignent sur sa carte
    const fiche = !!insigne('fiche')
    accrocher(pFiche, fiche ? [.1, 1.17, -.335] : [.1, 1.2, -.335], 'fiche', 0)
    // sur la carte, l'encoche est une fente étroite au bord bas, posée contre la face de la fiche
    const dosFiche = portes[portes.length - 1].o[2]
    const pFente = fiche ? lot('fente', F => { F.boite(0, -.007, 0, .005, .014, .004, M.trou) }) : pCran
    for (let k = 0; k < D.regles.encochesMax; k++) accrocher(pFente, fiche ? [.172 - k * .011, 1.176, dosFiche - .015] : [.145, 1.275 - k * .017, -.337], 'cran', k)
    accrocher(pCle, [.36, .95, .17], 'cle', 0, true); accrocher(pBalle, [0, .86, .5], 'balle', 0, true); accrocher(pDent, [.33, .9, .2], 'dent', 0, true)
    const corpsM = new THREE.Matrix4(), osM = new THREE.Matrix4(), decal = new THREE.Matrix4(), monte = new THREE.Matrix4()
    const habiller = () => {
      const e = org.etat, m = J.ex.m, vu = J.ex.visible, F = corpsP.matrices, a = J.ex.a
      // la même image d'animation que le corps (rendu/lots.ts, transformer)
      const image = F && a ? (1 + a.debut + Math.min(a.images - 1, Math.floor(J.ex.ta * a.ips))) * corpsP.os.length * 12 : -1
      corpsM.set(m[0], m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], m[9], m[10], m[11], 0, 0, 0, 1)
      for (let i = 0; i < portes.length; i++) {
        const p = portes[i]
        const la = p.org === 'fiche' ? e.encoches > 0 : p.org === 'cran' ? p.k < e.encoches : p.org === 'cle' || p.org === 'balle' || p.org === 'dent' ? e.porte === p.org : p.k < org.portees(p.org)
        p.e.visible = vu && la
        if (!p.e.visible) continue
        decal.makeTranslation(p.o[0], p.o[1], p.o[2]); if (p.loc) decal.multiply(p.loc)
        if (p.os > 0 && image >= 0) { const k = image + p.os * 12, f = F!; osM.set(f[k], f[k + 1], f[k + 2], f[k + 3], f[k + 4], f[k + 5], f[k + 6], f[k + 7], f[k + 8], f[k + 9], f[k + 10], f[k + 11], 0, 0, 0, 1); monte.multiplyMatrices(corpsM, osM).multiply(decal) }
        else monte.multiplyMatrices(corpsM, decal)
        p.e.matrice(monte)
      }
    }

    // ----- ce que le quartier montre -----
    const poses = (nom: string): Pose[] => mondeJ.poses.filter(p => p.p.p === nom)
    const tabliers = poses('tablier_manometre'), hampes = poses('hampe_trois_points'), colliers = poses('collier_a_vis'), yeux = poses('oeil_de_rue'), membres = poses('haie_membre').slice(0, 6)
    // le collier : ses cycles suivent la règle, sa vapeur ne sort que trappe ouverte (« quand=ouvert »)
    const jetsOuverts = mondeJ.jets.filter(j => colliers.includes(j.pose) && (j.e as { quand?: string }).quand === 'ouvert')
    let collierVu: boolean | null = null, jetsPoses = true
    const regler = () => {
      const ouvert = org.collierOuvert
      if (ouvert !== collierVu) {
        for (const p of colliers) { if (collierVu === null) { if (ouvert) { p.ex.jouer('ouvre', 0); p.ex.ta = p.ex.a?.duree ?? 0 } } else p.ex.jouer(ouvert ? 'ouvre' : 'ferme') }
        collierVu = ouvert
      }
      const jets = ouvert && !org.scelle
      if (jets !== jetsPoses) { jetsPoses = jets; if (jets) mondeJ.jets.push(...jetsOuverts); else mondeJ.jets = mondeJ.jets.filter(j => !jetsOuverts.includes(j)) }
    }
    // le sceau attend sa dent, immobile ; claveté, il descend une fois
    const sceaux = poses('sceau_des_trente_et_un').filter(p => p.piece.clips.some(c => c.nom === 'scelle'))
    for (const p of sceaux) { p.ex.jouer('scelle', 0); const fait = org.etat.planLu === org.etat.jour; p.ex.cadence = fait ? 1 : 0; p.ex.ta = fait ? p.ex.a!.duree - 1e-3 : 0 }
    // le volet rouge du poste, sous la tour-lanterne
    const voletEx = ex(lot('volet', F => { F.boite(0, -.55, 0, .1, 1.1, 1.5, M.peinture_rouge, { usure: .35 }); for (const y of [-.57, .55]) F.boite(0, y, 0, .14, .05, 1.6, M.fer_noir) }), 71.9, 6.6, -24.4)
    voletEx.visible = true
    let voletY = org.etat.volet ? 3.5 : 6.6
    // les six volets de la fosse aux numéros
    const pHublot = lot('volet_fosse', F => { F.boite(0, -.45, 0, .9, .9, .07, M.tole_rouillee, { usure: .7 }); F.boite(0, .44, .02, 1, .08, .1, M.fer_noir) })
    const volets = Array.from({ length: 6 }, (_, i) => { const e = ex(pHublot, -54.7 + i * 1.4, 2.7, 48.09); e.visible = true; return { e, y: 2.7 } })
    // les mâchoires de la pince ouverte : écartées, la demi-nuit ; serrées, on travaille
    const pMors = lot('mors', F => { F.boite(0, -1.1, 0, .14, 1.1, .2, M.fer_noir, { usure: .5 }); F.boite(.06, -1.2, 0, .24, .12, .2, M.laiton) })
    // la vraie pince ouvre et ferme ses mors ; les deux volumes ne servent que sans elle
    await vraie(mondeJ, 'pince_ouverte')
    const pince = mondeJ.poses.find(p => p.p.p === 'pince_ouverte' && !mondeJ.absentes.includes('pince_ouverte') && Math.abs(p.p.x - 35) < 1)
    const mors = pince ? [] : [0, 1].map(i => { const e = ex(pMors); e.visible = true; return { e, s: i ? -1 : 1 } })
    let ouverture = .06
    // trois regards allumés de la modelerie, les soirs de mesure
    const pRegard = lot('regard', F => { F.boite(0, -.19, 0, .06, .38, .38, M.lampe) })
    const regards = [-1.6, 0, 1.6].map(z => ex(pRegard, -71.93, 3.6, D.lieux.modelerie[2] + z))
    // la balle de la soufflerie (haute : le collier est ouvert) et celle du collier
    const balleLocal = ex(pBalle, -69.9, 3, 42.6, Math.PI / 2), balleCollier = ex(pBalle, L.collier.x, L.collier.y, L.collier.z)
    let yLocal = 0, hisse = 0
    // les goupilles de la règle
    const pTige = lot('tige', F => { F.boite(0, 0, 0, .008, .05, .008, M.laiton); F.boite(0, .05, 0, .013, .014, .013, M.laiton) })
    // sur la vraie règle, le jeu déplace les goupilles elles-mêmes (trou i : x = −27,3 + 1,4·i cm) ; les tiges sinon
    const regle = await vraie(mondeJ, 'regle_des_quarante')
    const pivots = regle ? GOUPILLES.map(n => osNomme(regle, n)).filter(i => i > 0) : []
    const rail = regle?.matrices && pivots.length ? regle.matrices : null, neuf = rail?.slice()
    const tiges: Exemplaire[] = []
    const goupiller = () => {
      const R = org.etat.regle
      if (rail) {
        rail.set(neuf!)
        const ligne = regle!.os.length * 12, lignes = rail.length / ligne, pris = new Map<number, number>()
        for (let i = 0; i < pivots.length; i++) {
          const os = pivots[i], g = R[i], rang = g ? pris.get(g.trou) ?? 0 : 0; if (g) pris.set(g.trou, rang + 1)
          // côte à côte dans un même trou, comme à l'atelier ; une goupille sans porteur est retirée
          const dx = g ? (-27.3 + 1.4 * g.trou + (rang % 3 - 1) * .2) / 100 - regle!.os[os].pos[0] : 0
          for (let l = 1; l < lignes; l++) { const k = l * ligne + os * 12; if (g) rail[k + 3] += dx; else rail.fill(0, k, k + 12) }
        }
        regle!.mouvement!.needsUpdate = true
        return
      }
      R.forEach((g, i) => { const e = tiges[i] ??= ex(pTige); e.visible = true; e.placer(73.91 + g.trou * .0148, 1.45 + (i % 3) * .03, -10.14, 0) }); for (let i = R.length; i < tiges.length; i++) tiges[i].visible = false
    }

    // ----- acteurs -----
    const foule = S.foule
    await Promise.all(['bras_de_forge', 'ouvre_serie_vii', 'demi_corps'].map(n => mondeJ.piece(n)))
    const tierce = foule?.creer('bras_de_forge', D.qui.tierce.nom, V(28.4, sol(28.4, -3.6), -3.6), -Math.PI / 2)
    const delegue = foule?.creer('ouvre_serie_vii', D.qui.targette.nom, L.delegue, Math.PI)
    // le délégué porte sa dent à la sangle tant qu'il ne l'a pas confiée
    const vraieDent = insigne('commune')
    const dentDelegue = delegue ? ex(vraieDent?.[0] ?? pDent) : null
    // le sous-objet garde sa place dans la planche : la retirer avant de poser la dent sur la sangle
    const calDent = vraieDent ? poseur('commune', vraieDent[1]) : null, dentM = new THREE.Matrix4()
    let couche: Acteur | null = null, clipTierce = ''
    const parId = (id: number): Acteur | undefined => foule?.acteurs.find(a => a.id === id)
    const disponible = (id: number) => { const h = vie?.habitants[id], a = parId(id); return a && h && h.etat !== 'saisi' && h.etat !== 'gele' && h.etat !== 'refondu' && a.libre ? a : undefined }

    /** nœud du graphe le plus proche */
    const noeud = (p: THREE.Vector3) => { let best = 0, d = Infinity; vie!.graphe.noeuds.forEach((n, i) => { const k = (n.x - p.x) ** 2 + (n.z - p.z) ** 2 + 4 * (n.y - p.y) ** 2; if (k < d) { d = k; best = i } }); return best }
    /** marche de nœud en nœud jusqu'au but ; false si un autre module a repris la main */
    const marcher = async (a: Acteur, but: THREE.Vector3): Promise<boolean> => {
      const aretes: number[] = []
      if (vie) vie.graphe.chemin(noeud(a.pos), noeud(but), aretes)
      for (const o of aretes) { const n = vie!.graphe.noeuds[vie!.graphe.arrivee(o)]; if (!await a.aller(V(n.x, n.y, n.z))) return false }
      return a.aller(but)
    }
    /** le Souffleur qui attend la balle au collier */
    let guetteur: Acteur | null = null
    const appelerGuetteur = () => {
      let best: Acteur | undefined, d = Infinity
      for (const id of aff.souffleurs) { const a = disponible(id); if (a) { const k = dist(a.pos, L.collier); if (k < d) { d = k; best = a } } }
      if (!best) return
      lacher(); guetteur = best; void marcher(best, V(L.collier.x - 2.4, L.collier.y, L.collier.z + 1.6))
    }
    const lacher = () => { guetteur?.relacher(); guetteur = null }
    /** le témoin rentre au local : la marque change à son arrivée */
    const porterNouvelles = () => {
      for (const n of org.etat.nouvelles) {
        if (n.marche || n.habitant < 0) continue
        const a = guetteur?.id === n.habitant ? guetteur : disponible(n.habitant)
        if (!a) continue
        n.marche = true; if (a === guetteur) guetteur = null
        // marche interrompue : un autre module tient ce corps, on ne le lui arrache pas
        void marcher(a, L.soufflerie).then(ok => { if (ok) { org.arrivee(n.n); son('cliquet', J.pos); a.relacher() } else { n.marche = false; n.reste = 20 } })
      }
    }

    // ----- paroles : une à la fois -----
    const file: { qui: string; texte: string; voix: string; pos: THREE.Vector3; acteur?: Acteur }[] = []
    let libre = 0
    const ou: Record<string, () => THREE.Vector3> = {
      ernestine: () => L.loge, tierce: () => tierce?.pos ?? L.forge, cyprien: () => L.modelerie, guichetier: () => L.agence, lucien: () => L.tour,
      damase: () => dist(J.pos, L.collier) < 14 ? L.collier : L.soufflerie, chef: () => haie.dehors ? haie.centre : L.poste, targette: () => delegue?.pos ?? L.delegue,
    }
    const dire = (qui: string, cle: string, habitant?: number) => {
      const t = D.repliques[qui]?.[cle]?.[0]; if (!t) return
      const nom = habitant === undefined ? '' : vie?.habitants[habitant]?.nom ?? 'Un voisin'
      if (file.length > 7) file.shift()
      file.push({ qui: D.qui[qui].nom, texte: t.replace('{nom}', nom), voix: D.qui[qui].voix, pos: ou[qui](), acteur: qui === 'tierce' ? tierce : qui === 'targette' ? delegue : undefined })
    }
    const parler = (dt: number) => {
      if ((libre -= dt) > 0 || !file.length) return
      const r = file.shift()!; libre = 1.6 + r.texte.length * .06
      if (r.acteur) r.acteur.dire(r.texte, r.voix)
      else jeu.bus.dire('parole', { qui: r.qui, texte: r.texte, voix: r.voix, pos: { x: r.pos.x, y: r.pos.y + 1.6, z: r.pos.z }, duree: libre })
    }

    // ----- témoins -----
    const oeilT = new THREE.Vector3(), butT = new THREE.Vector3(), rayonD = new THREE.Vector3()
    const mur = (a: { x: number; y: number; z: number }, b: { x: number; y: number; z: number }) => {
      rayonD.set(b.x - a.x, b.y - a.y, b.z - a.z); const l = rayonD.length(); if (l < .5) return false
      const h = mondeJ.collisions.rayon(oeilT.set(a.x, a.y, a.z), rayonD.divideScalar(l), l); return !!h && h.distance < l - .4
    }
    const oeil = new THREE.Vector3()
    const aPortee = (x: number, y: number, z: number) => voit(oeil.set(x, y, z), butT.set(J.pos.x, J.pos.y + 1.2, J.pos.z), D.regles.vue, mur)
    const huissierVoit = () => { const u = vie?.huissier; return !!u && aPortee(u.x, u.y + 1.8, u.z) }
    const temoins = (): Temoin[] => {
      const T: Temoin[] = []
      for (const p of yeux) if (aPortee(p.p.x, (p.p.y ?? 0) - .3, p.p.z + .4)) { T.push({ genre: 'oeil' }); break }
      if (huissierVoit()) T.push({ genre: 'huissier' })
      if (haie.dehors && aPortee(haie.centre.x, haie.centre.y + 1.7, haie.centre.z)) T.push({ genre: 'haie' })
      for (const id of aff.souffleurs) { const a = parId(id); if (a && a.pose.ex.visible && aPortee(a.pos.x, a.pos.y + 1.6, a.pos.z)) { T.push({ genre: 'affilie', org: 'souffleurs', habitant: id }); break } }
      return T
    }

    // ----- la Haie -----
    const haie = {
      etat: 'stalle' as 'stalle' | 'sortie' | 'aller' | 'retour' | 'rentre', centre: V(HAIE_DEPART, 0, Z_RUE), t: 0, peigne: 0, passe: false, libre: false, arret: HAIE_DEPART - D.regles.haiePas, halte: 0, passant: null as Acteur | null, bloquait: false,
      get dehors() { return this.etat !== 'stalle' },
      stalles: membres.map(p => V(p.p.x, p.p.y ?? 0, p.p.z)),
      lieux: membres.map(p => V(p.p.x, p.p.y ?? 0, p.p.z)),
      obstacles: membres.map(() => ({ x: 0, y: -999, z: 0, r: .6 })),
      sortir() { if (!membres.length || this.dehors) return; this.etat = 'sortie'; this.centre.x = HAIE_DEPART; son('verin_course', this.centre); son('choc_grille', this.centre) },
      placer(i: number, x: number, z: number, cap: number, marche: boolean) {
        const p = membres[i]; this.lieux[i].set(x, this.stalles[i].y, z); p.ex.placer(x, this.stalles[i].y, z, cap)
        if (p.piece.clips.length) p.ex.jouer(marche ? 'marche' : (this.peigne > 0 || this.halte > 0) && p.piece.clips.some(c => c.nom === 'controle') ? 'controle' : 'repos')
        const o = this.obstacles[i]; o.x = x; o.z = z; o.y = this.dehors ? this.stalles[i].y : -999
      },
      avancer(dt: number) {
        if (!this.dehors) return
        const v = D.regles.haieVitesse, n = membres.length, stop = this.peigne > 0 || this.halte > 0
        if (this.etat === 'sortie' || this.etat === 'rentre') {
          let reste = false
          for (let i = 0; i < n; i++) {
            const c = this.lieux[i], sortie = this.etat === 'sortie', bx = sortie ? HAIE_DEPART : this.stalles[i].x, bz = sortie ? Z_RUE + (i - (n - 1) / 2) * ECART : this.stalles[i].z
            const dx = bx - c.x, dz = bz - c.z, d = Math.hypot(dx, dz), k = d > 1e-3 ? Math.min(1, v * 1.6 * dt / d) : 1
            if (d > .03) reste = true
            this.placer(i, c.x + dx * k, c.z + dz * k, d > .03 ? Math.atan2(dx, dz) : -Math.PI / 2, d > .03)
          }
          if (reste) return
          if (this.etat === 'sortie') { this.etat = 'aller'; this.centre.x = HAIE_DEPART; this.passe = this.libre = false; this.arret = HAIE_DEPART - D.regles.haiePas }
          else { this.etat = 'stalle'; for (const o of this.obstacles) o.y = -999 }
          return
        }
        const sens = this.etat === 'aller' ? -1 : 1
        if (!stop) this.centre.x += sens * v * dt
        for (let i = 0; i < n; i++) this.placer(i, this.centre.x, Z_RUE + (i - (n - 1) / 2) * ECART, sens * Math.PI / 2, !stop)
        if (sens < 0 && this.centre.x <= HAIE_FIN) { this.etat = 'retour'; this.passe = false; this.arret = HAIE_FIN + D.regles.haiePas }
        else if (sens > 0 && this.centre.x >= HAIE_DEPART) { this.etat = 'rentre'; return }
        // un passant arrêté tous les quarante mètres
        if (this.halte > 0 && (this.halte -= dt) <= 0) { this.passant?.relacher(); this.passant = null; dire('chef', 'passez') }
        else if (this.halte <= 0 && sens * (this.centre.x - this.arret) >= 0) {
          this.arret += sens * D.regles.haiePas
          const a = foule?.proche(this.centre, 3.5).find(x => x.libre && x !== S.vie?.huissier as any)
          if (a) { this.passant = a; this.halte = D.regles.peigne; void a.aller(a.pos); a.regarder(this.centre); dire('chef', 'halte') }
        }
        // le 0417
        const dx = J.pos.x - this.centre.x, dansRue = J.pos.z > -29.8 && J.pos.z < -25.4 && J.pos.y < 1.5
        if (this.peigne > 0) { if ((this.peigne -= dt) <= 0) { J.bloque = this.bloquait; this.libre = true; son('verin_course', this.centre) } return }
        if (this.libre && Math.abs(dx) > 1.3) this.libre = false
        if (!dansRue || this.libre) return
        if (!this.passe && Math.abs(dx) < 1.15) { this.passe = true; this.peigne = D.regles.peigne; this.bloquait = J.bloque; J.bloque = true; org.controle(); son('choc_grille', J.pos); son('cliquet', J.pos) }
        else if (Math.abs(dx) < .75) J.pos.x = this.centre.x + (dx < 0 ? -.75 : .75)
      },
    }
    ;(foule as unknown as { obstacles?: object[] } | undefined)?.obstacles?.push(...haie.obstacles)

    // ----- les signaux des règles deviennent des faits du monde -----
    const atelier = vie ? vie.quartier.lieux.findIndex((l: any) => l.type === 'atelier') : -1
    const rangs = (habitant: number, cede: boolean) => {
      const h = vie?.habitants[habitant]; if (!h) return
      if (!cede) { h.travail = -1; return }
      h.travail = atelier; h.joursSansJournee = 0
      const k = vie!.listeSaisie.indexOf(habitant); if (k >= 0) vie!.listeSaisie.splice(k, 1)
    }
    const applique = (s: Signal) => {
      switch (s.t) {
        case 'avis': avis(s.cle, s.genre); break
        case 'dire': dire(s.qui, s.cle, s.habitant); break
        // visite et saisie : au livret (domaines : tableau des prix communs), jamais sur les jetons
        case 'payer': if (corps?.inscrire) corps.inscrire('saisie', Math.round(s.th * 1000), s.motif); else corps?.payer(s.th, s.motif); break
        case 'gagner': corps?.gagner(s.th, s.motif); son('tampon', J.pos); break
        case 'recharger': if (corps) corps.vapeur = Math.min(1, corps.vapeur + s.part); son('jet_vapeur_bref', L.collier); S.particules?.bouffee(V(L.collier.x, L.collier.y + 3.8, L.collier.z), 'vapeur', 2); break
        case 'perte': {
          corps?.inscrire?.('secours', Math.round(s.th * 1000), 'perte de ligne')
          for (const h of vie?.habitants ?? []) h.livret.dette += Math.round(s.th * 1000)
          break
        }
        case 'file':
          void S.ihm?.fondu(1, .4).then(() => S.ihm?.fondu(0, 1.2))
          jeu.jour.heure = (jeu.jour.heure + s.heures) % 24; corps?.depenser(.45 * CAPACITE_VAPEUR); break
        case 'dormir':
          void S.ihm?.fondu(1, .6).then(() => S.ihm?.fondu(0, 1.6))
          jeu.jour.heure = (jeu.jour.heure + s.heures) % 24; if (corps) corps.vapeur = Math.max(Math.min(.1, corps.vapeur), corps.vapeur - .12); break
        case 'marque': son('cliquet', J.pos); break
        case 'nouvelle': porterNouvelles(); break
        case 'volet': son(s.tombe ? 'choc_tole' : 'choc_grille', V(71.9, 3.5, -24.4)); break
        case 'rang': rangs(s.habitant, true); break
        case 'rang_fin': rangs(s.habitant, false); break
        case 'saisie': if (vie && !vie.listeSaisie.includes(s.habitant)) vie.listeSaisie.push(s.habitant); break
        case 'scie': S.particules?.bouffee(V(L.collier.x + 1, 5.6, L.collier.z), 'etincelles', 2); S.particules?.bouffee(V(L.collier.x + 1, 5.4, L.collier.z), 'vapeur', 4); son('choc_tuyau', L.collier); break
        case 'coupure':
          // jamais par-dessus une coupure déjà en cours, ni quand le récit tient la dynamo arrêtée
          if (vie && jeu.jour.courant > .5) try { vie.couperVanne(s.rue, s.heures) } catch (e) { console.warn('organisations : coupure', String(e)) }
          break
      }
    }
    const vider = () => { for (const s of org.signaux()) applique(s) }

    // ----- les gestes -----
    const interactions = S.interactions as (typeof S.interactions & { occupe?: string | null }) | undefined
    const sansNumero: number[] = [], C: Ctx = { cuve: 1, force: 100, sansNumero }
    const contexte = () => { C.cuve = corps?.vapeur ?? 1; C.force = corps?.capaciteMain ?? 100; C.encombre = interactions?.occupe === 'porter'; return C }
    const recenser = () => { sansNumero.length = 0; for (const h of civils) if (h.travail < 0 && h.equipe === 0 && h.etat !== 'saisi' && h.etat !== 'refondu' && h.etat !== 'gele') sansNumero.push(h.id) }
    recenser()
    /** décalages pour que deux gestes d'un même lieu ne se couvrent pas */
    const DECALES: Partial<Record<Geste | 'lire_regle', number[]>> = { devisser: [-1.6, 0, 0], revisser: [0, 0, 1.6], cle_rendre: [0, 0, 0], lire_regle: [2.4, 0, 2.6] }
    const retraits: (() => void)[] = []
    const cible = (g: Geste | 'lire_regle', actif: () => boolean) => {
      const d = D.gestes[g], o = DECALES[g] ?? [0, 0, 0], pos = V(L[d.lieu].x + o[0], L[d.lieu].y + 1, L[d.lieu].z + o[2])
      const r = interactions?.ajouter({ action: 'org_' + g, nom: d.nom, pos, rayon: g === 'balle_monter' ? 3.2 : 2.1, actif: () => dist(pos, J.pos) < 5 && actif() })
      if (r) retraits.push(r)
    }
    for (const g of GESTES) cible(g, () => org.peut(g, contexte()) !== '-')
    cible('lire_regle', () => org.etat.regle.length > 0)

    let tourne = 0, mesure = 0, repereX = 0, repereZ = 0
    const lireRegle = () => {
      const l = org.etat.regle.slice().sort((a, b) => b.trou - a.trou).slice(0, 12).map(g => ({ g: vie?.habitants[g.h]?.nom ?? 'sans nom', d: `trou ${g.trou + 1}` }))
      void S.ihm?.lire('Règle à goupilles', l, 'Quarante trous. Au dernier, debout.')
    }
    const lirePlan = () => {
      const rues: string[] = (plan.vie as any).rues ?? [], c = org.coupureDe(org.etat.jour + 1, rues.length || 6)
      void S.ihm?.lire('Plan de coupure, demain', c ? [{ g: rues[c.rue] ?? `rue ${c.rue}`, d: `${c.heure} h, ${c.heures} h sans vapeur`, ton: 'dette' }] : [{ g: 'Aucune vanne fermée.', ton: 'note' }], 'Il est constaté que le sceau tient.')
    }
    const geste = (g: Geste) => {
      const refus = org.peut(g, contexte())
      if (refus) { if (refus !== '-') jeu.bus.dire('avis', { texte: refus, genre: 'info' }); return }
      if (g === 'remonter') { tourne = D.regles.secondesParTour; return }
      if (g === 'mesurer') { mesure = D.regles.mesureSecondes; repereX = J.pos.x; repereZ = J.pos.z; dire('cyprien', org.etat.jour % D.regles.cinquaine === D.regles.jourDeDemiNuit && jeu.jour.heure >= 20 ? 'soir' : 'pose'); return }
      org.faire(g, contexte()); vider()
      if (g === 'cle_prendre' || g === 'cle_rendre') son('cliquet', J.pos)
      if (g === 'balle_prendre') { son('choc_tole', J.pos, .5); appelerGuetteur() }
      if (g === 'balle_rendre') lacher()
      if (g === 'balle_monter') { hisse = .01; son('verin_course', L.collier); guetteur?.regarder(J.pos); org.hisse(temoins()); vider(); porterNouvelles(); lacher() }
      if (g === 'devisser' || g === 'revisser') son('cliquet', J.pos)
      if (g === 'dent_sceller') { son('tampon', L.maison); lirePlan(); for (const p of sceaux) { p.ex.cadence = 1; p.ex.ta = 0 } }
    }
    const desabonner = [
      jeu.bus.sur('agir', (c: Cible) => {
        if (c.action === 'org_lire_regle') lireRegle()
        else if (c.action.startsWith('org_')) geste(c.action.slice(4) as Geste)
        else if (c.action === 'parler' && c.info.acteur) {
          if (c.info.acteur === tierce) dire('tierce', org.etat.brasArrete ? 'arret' : org.etat.porte === 'cle' ? 'recu' : 'fini')
          else if (c.info.acteur === delegue) dire('targette', org.etat.porte === 'dent' ? 'donne' : 'scelle')
        }
      }),
      jeu.bus.sur('dette', m => { if (m.montant < 0 && m.motif.startsWith('journée')) { org.journee(); vider() } }),
    ]

    // ----- fidèles du soir de mesure -----
    const fideles: Acteur[] = []
    const convoquer = () => {
      let i = 0
      for (const id of aff.moule) { const a = disponible(id); if (!a) continue; fideles.push(a); void marcher(a, V(L.modelerie.x + (i % 4) * .9, L.modelerie.y, L.modelerie.z - 3 + Math.floor(i / 4) * 2)); i++ }
    }
    const congedier = () => { for (const a of fideles) a.relacher(); fideles.length = 0 }

    // ----- sauvegarde : jeu.services.sauvables ; les marques sont aussi recopiées dans les drapeaux du récit -----
    /** après une reprise, l'horloge des règles se recale sur le monde sans rejouer les heures sautées */
    let recaler = false
    const ranger = () => {
      const d = S.recit?.drapeaux; if (!d) return
      for (const k of MARQUEES) { const v = org.portees(k), cle = 'org.' + k; if (d[cle] !== v) d[cle] = v }
      if (d['org.encoches'] !== org.etat.encoches) d['org.encoches'] = org.etat.encoches
    }
    const reprendre = (s: string) => {
      const ancien = org.etat.cede
      if (!org.charger(s)) return false
      if (ancien) rangs(ancien.habitant, false)
      if (org.etat.cede) rangs(org.etat.cede.habitant, true)
      lacher(); congedier(); tourne = mesure = 0; file.length = 0; recaler = true; porterNouvelles()
      return true
    }
    // une scène tient le monde : la Haie lâche le 0417 avant qu'elle ne retienne « bloqué »
    desabonner.push(jeu.bus.sur('sequence', s => { if (s.debut && haie.peigne > 0) { J.bloque = haie.bloquait; haie.peigne = 0; haie.libre = true } }))

    // ----- la boucle -----
    let tic = 0, hPrec = jeu.jour.heure, soir = false, coups = 0, tCoup = 0, salue = 0, alerte = 0, dHuissier = 0, porteLest = false, px = J.pos.x, pz = J.pos.z
    const frapper = (n: number) => { coups = n; tCoup = 0 }
    const lent = () => {
      const e = org.etat
      ranger(); recenser(); goupiller()
      if (e.porte === 'cle' || e.porte === 'balle') { org.regard(temoins()); vider() }
      if (e.marques.moule > 0 && huissierVoit() && org.saisirPoche()) vider()
      porterNouvelles()
      if (guetteur && e.porte !== 'balle') lacher()
      for (const p of tabliers) p.ex.visible = !org.tourPleine
      if (org.tourPleine && !couche && foule) { couche = foule.creer('demi_corps', 'Un corps sans niche', V(70.4, sol(70.4, -8.4), -8.4), -Math.PI / 2); couche.jouer('froid'); dire('lucien', 'plein') }
      else if (!org.tourPleine && couche) { foule?.retirer(couche); couche = null }
      for (const p of hampes) p.ex.visible = org.mesure
      for (const r of regards) r.visible = org.mesure
      if (org.mesure !== soir) { soir = org.mesure; if (soir) convoquer(); else congedier() }
      if (soir && jeu.jour.heure >= 22 && fideles.length) congedier()
      for (const c of colliers) c.ex.visible = !org.scelle
      regler()
      const clip = e.brasArrete ? 'froid' : org.demiNuit ? 'repos' : tourne > 0 ? 'parle' : 'travail'
      if (tierce && clip !== clipTierce) { clipTierce = clip; tierce.jouer(clip) }
      // la loge salue d'un coup mat ; une plaque à la poitrine la fait taire
      if (dist(J.pos, L.loge) < 5) { if (salue <= 0 && !e.plastron && e.porte === '') { frapper(1); dire('ernestine', org.demiNuit ? 'demi' : 'entree') } salue = 90 } else salue -= .5
      // à trois écrous, la poutre frappe avant l'Huissier
      const u = vie?.huissier
      if (u && e.marques.bras >= D.regles.marquesMax) {
        const d = dist(u, J.pos)
        if ((alerte -= .5) <= 0 && d < 150 && d < dHuissier - .05 && (dist(J.pos, L.loge) < 40 || dist(J.pos, L.forge) < 30)) { alerte = 300; frapper(2); dire('ernestine', 'alerte') }
        dHuissier = d
      }
      // l'Ordre ferme la Haie sur le 0417 quand le volet est tombé
      if (e.volet && e.visiteJour !== e.jour && J.pos.z > -30.6 && J.pos.z < -24.6 && J.pos.x > HAIE_FIN && J.pos.x < 66) haie.sortir()
    }

    const service: ServiceOrganisations = {
      marque: o => org.portees(o),
      get encoches() { return org.etat.encoches },
      get plastron() { return org.etat.plastron },
      visiteHuissier() { const r = org.visite(); vider(); return r },
      temoin: () => temoins().some(t => t.genre !== 'affilie'),
      sauver: () => org.sauver(),
      charger(s) { if (reprendre(s)) ranger() },
    }
    S.organisations = service
    const sauvable = { etat: () => JSON.parse(org.sauver()), reprendre: (o: unknown) => { if (o) service.charger(typeof o === 'string' ? o : JSON.stringify(o)) } }
    ;(S.sauvables ??= {}).organisations = sauvable
    ranger()

    const nbRues = ((plan.vie as any).rues ?? []).length || 6
    return {
      nom: 'organisations',
      avancer(dt: number) {
        const e = org.etat, h = jeu.jour.heure
        // pendant une scène, l'heure et la dynamo sont celles du film : rien n'est compté
        if (dt > 0 && !S.sequences?.enCours) {
          if (recaler) { recaler = false; org.etat.heure = hPrec = h }
          org.avancer(h, dt, nbRues); vider()
          // la Haie à 8 h et 20 h, la grille à 7 h
          if (h > hPrec && h - hPrec < 2) {
            if ((hPrec < 8 && h >= 8) || (hPrec < 20 && h >= 20)) haie.sortir()
            if (hPrec < 7 && h >= 7) for (let i = 0; i < 4; i++) son('choc_grille', L.maison, .7)
            if (hPrec < 6 && h >= 6) for (let i = 0; i < 6; i++) son('choc_tole', L.fosse, .6)
            if (hPrec < 22 && h >= 22) son('cliquet', L.tour)
          }
          hPrec = h
          haie.avancer(dt)
          parler(dt)
          if (coups > 0 && (tCoup -= dt) <= 0) { coups--; tCoup = .7; son('choc_tuyau', L.loge) }

          // le remontage : un tour à la fois, tant qu'on reste au carré
          if (tourne > 0) {
            if (dist(J.pos, L.forge) > 2.6 || e.porte !== 'cle') tourne = 0
            else if ((tourne -= dt) <= 0) { tourne = D.regles.secondesParTour; corps?.depenser(120); son('cliquet', L.forge); if (org.tour()) tourne = 0; vider() }
          }
          // la mesure : immobile, à froid
          if (mesure > 0) {
            if (Math.hypot(J.pos.x - repereX, J.pos.z - repereZ) > .15) { mesure = 0; dire('cyprien', 'bouge') }
            else if ((mesure -= dt) <= 0) { org.faire('mesurer', contexte()); vider(); son('cliquet', J.pos) }
          }

          // la balle pèse : on marche sous elle, et la pince lâche sous 80 kg
          if (e.porte === 'balle' && corps?.agit) {
            const m = Math.hypot(J.pos.x - px, J.pos.z - pz)
            porteLest = true; corps.agit.lest = .7; corps.agit.effort = m > .001 ? TRAVAIL : null
            if (m < 3) corps.depenser(m * D.regles.balleKg * 9.81 * .012 * RAPPORT_CUVE_TRAVAIL)
            if ((corps.capaciteMain ?? 100) < D.regles.balleKg) { e.porte = ''; lacher(); avis('balle_lachee', 'danger') }
          } else if (porteLest && corps?.agit) { porteLest = false; corps.agit.lest = 1; corps.agit.effort = null }
          px = J.pos.x; pz = J.pos.z
          // céder son rang : pas de journée aujourd'hui
          if (e.cede && corps && h < 18) corps.presence = 0

          if ((tic -= dt) <= 0) { tic = .5; lent() }

          // objets qui bougent
          const k = Math.min(1, dt * 3)
          voletY += ((e.volet ? 3.5 : 6.6) - voletY) * k; voletEx.placer(71.9, voletY, -24.4, 0)
          const basses = !(h >= 4.5 && h < 6)
          for (let i = 0; i < volets.length; i++) { const v = volets[i]; v.y += ((basses ? 1.45 : 2.7) - v.y) * Math.min(1, dt * (6 - i * .6)); v.e.placer(-54.7 + i * 1.4, v.y, 48.09, 0) }
          ouverture += ((org.demiNuit ? .55 : .06) - ouverture) * Math.min(1, dt * 1.5)
          for (const m of mors) { decal.makeRotationZ(m.s * ouverture); decal.setPosition(35 + m.s * .12, 6.45, -30.35); m.e.matrice(decal) }
          pince?.ex.jouer(org.demiNuit ? 'ouvre' : 'ferme')
          // à la soufflerie, la balle haute dit que le collier est ouvert
          yLocal += ((org.collierOuvert ? 3 : L.soufflerie.y) - yLocal) * Math.min(1, dt * .8)
          balleLocal.visible = e.porte !== 'balle'; balleLocal.placer(-69.9, yLocal, 42.6, Math.PI / 2)
          if (hisse > 0) hisse = Math.min(1, hisse + dt / 4)
          if (hisse > 0 && !org.collierOuvert && !org.scelle) hisse = 0
          balleCollier.visible = org.scelle || hisse > 0
          if (balleCollier.visible) balleCollier.placer(L.collier.x + .5, L.collier.y + (org.scelle ? 0 : hisse * 4.3), L.collier.z, 0)
        }
        for (const p of portes) if (p.loc && p.e.visible) p.e.avancer(dt)
        habiller()
        if (dentDelegue && delegue) { const a = delegue; dentDelegue.visible = e.porte !== 'dent'; const dx = a.pos.x + Math.sin(a.cap) * .22, dz = a.pos.z + Math.cos(a.cap) * .22; if (calDent) { dentM.makeRotationY(a.cap).setPosition(dx, a.pos.y + 1.2, dz).multiply(calDent); dentDelegue.matrice(dentM) } else dentDelegue.placer(dx, a.pos.y + 1.2, dz, a.cap) }
      },
      fermer() {
        // la règle et le collier retrouvent leur état de pièce
        if (rail) { rail.set(neuf!); regle!.mouvement!.needsUpdate = true }
        if (!jetsPoses) mondeJ.jets.push(...jetsOuverts)
        for (const p of sceaux) p.ex.cadence = 1
        for (const f of desabonner) f(); for (const f of retraits) f(); congedier(); lacher()
        const obstacles = (foule as unknown as { obstacles?: object[] } | undefined)?.obstacles
        if (obstacles) for (const o of haie.obstacles) { const i = obstacles.indexOf(o); if (i >= 0) obstacles.splice(i, 1) }
        for (const a of [tierce, delegue, couche, haie.passant]) if (a) foule?.retirer(a)
        for (const l of lots.values()) { l.liberer(); jeu.magasin.lots.delete(l.piece.nom) }
        if (S.organisations === service) delete S.organisations
        if (S.sauvables?.organisations === sauvable) delete S.sauvables.organisations
      },
    }
  },
} satisfies Definition
