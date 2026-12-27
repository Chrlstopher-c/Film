// Module « interactions » : trouve ce que le 0417 a devant lui, l'annonce, et sur E fait le geste.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Cible } from '../noyau/bus'
import type { Acteur, Interactions } from '../noyau/services'
import type { Pose, Pancarte } from '../monde/chargeur'
import { TRAVAIL, RAPPORT_CUVE_TRAVAIL } from '../vie/energie.ts'
import { CorpsJoueur, PRIX } from './lois.ts'
import { Grille, noter } from './visee.ts'
import { lieux } from './lieux.ts'
import { Gestes, type Action } from './gestes.ts'
import * as A from './actions.ts'
import { offre } from './recharge.ts'
import { repliques } from './paroles.ts'
import { consigne } from './scenario.ts'
import { GABARIT } from './lois.ts'
import communs from '../../donnees/panneaux.json'

interface But { x: number; y: number; z: number; rayon: number; poids: number; action: string; pos: THREE.Vector3; pose?: Pose; info: Record<string, any>; nom?: string; actif?: () => boolean; score: number }
const MASSE_CAISSE = 40 // kg (local)
const PAR_METRE = MASSE_CAISSE * 9.81 * 0.012 * RAPPORT_CUVE_TRAVAIL // la loi de la marche (vie/habitants.ts)
const ACTIONS_ANCRES: Record<string, [string, number, number]> = { recharge: ['recharge', 1.7, -0.5], parler: ['parler', 1.3, 0.3], regler_air: ['chauffer', 1.9, -0.2], tisonner: ['chauffer', 1.9, -0.2], verser: ['chauffer', 1.9, -0.2], ouvrir: ['ouvrir', 1.4, 0.1], ouvrir_trappe: ['ouvrir', 1.4, 0.3], boire: ['boire', 1.8, -0.3], dormir: ['dormir', 1.8, 0], vanne: ['vanne', 1.8, -0.2], pelleter: ['pelleter', 1.6, -0.4], porter: ['porter', 1.5, -0.2], lire: ['lire', 2.6, 0.5], porte: ['porte', 1.6, 0.2] }
export default {
  nom: 'interactions', ordre: 32,
  async installer(jeu: Jeu) {
    const commun = jeu.services.corps instanceof CorpsJoueur ? jeu.services.corps : null, corps = commun ?? new CorpsJoueur(undefined, jeu.jour.heure)
    const G = new Gestes(jeu, corps), grille = new Grille<But>(), ajoutees: But[] = [], acteurs = new WeakMap<Acteur, But>()
    const but = (action: string, pos: THREE.Vector3, rayon: number, poids: number, pose?: Pose, info: Record<string, any> = {}): But => ({ x: pos.x, y: pos.y, z: pos.z, pos, rayon, poids, action, pose, info, score: 0 })

    // ----- les caisses à porter, au quai (hors des collisions fixes : on les déplace) -----
    const caisses: But[] = [], miennes = new Set<Pose>(), depot = new THREE.Vector3(22.4, 0, 49.4)
    await jeu.monde.piece('caisse_fer')
    for (const [x, z, l] of [[25.6, 52.4, 8], [26.8, 52.6, -12], [28.1, 52.3, 27]]) {
      const y = jeu.monde.collisions.sol(x, 3, z, 6) ?? 0, pose = jeu.monde.poser({ p: 'caisse_fer', x, y, z, l }); miennes.add(pose); pose.ex.fixe = false; caisses.push(but('porter', new THREE.Vector3(x, y, z), 1.5, -0.2, pose))
    }
    depot.y = jeu.monde.collisions.sol(depot.x, 3, depot.z, 6) ?? 0
    const toutes = [...caisses]
    let porte: But | null = null, livrees = 0

    // le trafic ôte et remet des ancres : la liste peut changer sans changer de longueur
    let vuAncres: unknown = null, nAncres = -1, vuPancartes: unknown = null, nPancartes = -1
    // les lieux tirés du plan coûtent des rayons : refaits seulement quand des pièces arrivent ou partent
    let fixes: ReturnType<typeof lieux> = [], vuPoses: unknown = null, nPoses = -1
    const perime = () => jeu.monde.ancres !== vuAncres || jeu.monde.ancres.length !== nAncres || jeu.monde.pancartes !== vuPancartes || jeu.monde.pancartes.length !== nPancartes
    const indexer = () => {
      vuAncres = jeu.monde.ancres; nAncres = jeu.monde.ancres.length; vuPancartes = jeu.monde.pancartes; nPancartes = jeu.monde.pancartes.length; grille.vider()
      const chauffes = new Set<Pose>()
      for (const a of jeu.monde.ancres) {
        if (miennes.has(a.pose)) continue
        if (a.genre === 'assise') grille.ajouter(but('asseoir', a.pos, 1.3, 0.55, a.pose, { dir: a.dir }))
        else if (a.genre === 'porte') grille.ajouter(but('porte', a.pos, 1.6, 0.2, a.pose))
        else if (a.genre === 'interaction') {
          const m = ACTIONS_ANCRES[String((a.info as any).action)]; if (!m) continue
          if (m[0] === 'chauffer') { if (chauffes.has(a.pose)) continue; chauffes.add(a.pose) }
          const info: Record<string, any> = { ...a.info, pose: undefined }; if (m[0] === 'parler') info.postier = true; if (m[0] === 'boire') info.lieu ??= /taverne/.test(a.pose.p.p) ? 'taverne' : 'fontaine'
          delete info.pos; delete info.dir; delete info.droite
          grille.ajouter(but(m[0], a.pos, m[1], m[2], a.pose, info))
        }
      }
      if (jeu.monde.poses !== vuPoses || jeu.monde.poses.length !== nPoses) { vuPoses = jeu.monde.poses; nPoses = jeu.monde.poses.length; fixes = lieux(jeu) }
      for (const l of fixes) grille.ajouter(but(l.action, l.pos, l.rayon, l.poids, l.pose, l.info))
      for (const p of jeu.monde.pancartes) grille.ajouter(but('lire', p.pos, 2.6, 0.7, p.pose, { id: p.id, face: p as Pancarte }))
    }

    // ----- ce que disent les plaques et les passants -----
    const texte = (id: string): { g: string; d?: string }[] => (jeu.services.pancartes as any)?.texte?.(id) ?? (communs.panneaux.find(x => x.id === id)?.lignes ?? []).filter((l: any) => l.texte).map((l: any) => l.droite ? { g: l.texte, d: l.droite } : { g: l.texte })
    const titres = new Map<string, string>()
    const titre = (id: string) => { let t = titres.get(id); if (t === undefined) { t = texte(id)[0]?.g ?? ''; if (t.length > 34) t = t.slice(0, 32).trimEnd() + '…'; titres.set(id, t) } return t }
    const habitant = (a: Acteur) => { const h = jeu.services.vie?.habitants[a.id]; return h && h.nom === a.nom ? h : undefined }
    const parleur = (a: Acteur | undefined) => {
      if (!a) return repliques({ metier: 'postier', espece: 'postier', bar: 0, enFile: false })
      const h = habitant(a), cap = GABARIT.capaciteVapeur
      return repliques({ metier: h?.metier ?? '', espece: h?.espece ?? a.espece, bar: h && h.espece === 'commun' ? 4 + 12 * h.corps.vapeur / cap : 0, enFile: h?.activite === 'file' })
    }
    const rangs = new WeakMap<Acteur, number>(); let rangPostier = 0

    // ----- ce que l'invite annonce, avec le prix -----
    const nf = (x: number) => x.toLocaleString('fr-FR', { maximumFractionDigits: 1 })
    const libelle = (b: But): string => {
      switch (b.action) {
        case 'recharge': { const o = offre(corps, A.posteDe(G, b), A.rueDe(G, b.pos)); return !o.refus ? `Se recharger · ${o.texte}` : /^Cuve/.test(o.refus) ? `Poste · cuve ${Math.round(corps.vapeur * 100)} %, rien à acheter` : o.refus }
        case 'boire': return b.info.lieu === 'taverne' ? `Aux Sept Cheminées · burette ${nf(PRIX.burette)} th` : `Boire à la Jarre · ${nf(PRIX.burette)} th${jeu.jour.courant > 0.5 ? '' : ' · huile figée, 2 min'}`
        case 'bassin': return 'Remplir la couronne · gratuit'
        case 'asseoir': return 'S’asseoir'
        case 'chauffer': return 'Se réchauffer au brasero'
        case 'lire': { const t = b.info.id ? titre(String(b.info.id)) : ''; return t ? `Lire · ${t}` : 'Lire' }
        case 'porte': return 'Porte'
        case 'ouvrir': return 'Ouvrir'
        case 'parler': return b.info.acteur ? `Parler · ${(b.info.acteur as Acteur).nom}` : 'Parler au postier'
        case 'pelleter': return 'Prendre la pelle'
        case 'porter': return `Soulever la caisse · ${MASSE_CAISSE} kg`
        case 'vanne': { const du = A.plombDu(corps.jour); return jeu.jour.courant > 0.5 ? `Fermer la vanne du quartier${du ? ` · plomb ${du} th` : ''}` : 'Rouvrir la vanne du quartier' }
        case 'dormir': return `${b.info.niche === 14 ? 'Alcôve 14' : 'Louer une niche'} · ${nf(PRIX.alcove)} th`
        default: return b.nom ?? b.action
      }
    }
    const faireCible = (b: But): Cible => ({ action: b.action, nom: b.nom ?? libelle(b), pos: { x: b.pos.x, y: b.pos.y, z: b.pos.z }, info: { ...b.info, pose: b.pose }, distance: Math.hypot(b.pos.x - jeu.joueur.pos.x, b.pos.z - jeu.joueur.pos.z) })

    // ----- viser -----
    const meilleurs: But[] = [], oeil = new THREE.Vector3(), d = new THREE.Vector3(), cam = new THREE.Vector3()
    let fx = 0, fz = 1, gx = 0, gz = 1
    const peser = (b: But) => {
      if (b.actif && !b.actif()) return
      const p = jeu.joueur.pos, s = Math.min(noter(b, p.x, p.y, p.z, fx, fz), noter(b, p.x, p.y, p.z, gx, gz))
      if (s === Infinity) return
      if (b.info.face) { const f = b.info.face as Pancarte; if (f.dir.x * (p.x - f.pos.x) + f.dir.z * (p.z - f.pos.z) < 0.15) return }
      b.score = s
      // les six meilleurs, rangés par insertion
      let i = meilleurs.length; while (i > 0 && meilleurs[i - 1].score > s) i--
      if (i >= 6) return
      meilleurs.splice(i, 0, b); if (meilleurs.length > 6) meilleurs.pop()
    }
    const visible = (b: But) => {
      if (b.info.acteur || b.action === 'porter') return true
      const p = jeu.joueur.pos, f = b.info.face as Pancarte | undefined
      oeil.set(p.x, p.y + 1.45, p.z); d.set(b.pos.x, Math.min(p.y + 1.4, Math.max(p.y + 0.6, b.pos.y)), b.pos.z)
      if (f) d.copy(f.pos).addScaledVector(f.dir, 0.08)
      d.sub(oeil); const L = d.length(); if (L < 0.6) return true
      const h = jeu.monde.collisions.rayon(oeil, d.divideScalar(L), L); return !h || h.distance > L - (f ? 0.2 : 0.55)
    }
    const pancarteVue: But = but('lire', new THREE.Vector3(), 3.5, 1.4, undefined, {})
    const chercher = (): But | null => {
      const j = jeu.joueur, p = j.pos
      fx = Math.sin(j.lacet); fz = Math.cos(j.lacet); gx = Math.sin(j.cap); gz = Math.cos(j.cap); meilleurs.length = 0
      grille.autour(p.x, p.z, peser)
      for (const c of caisses) peser(c)
      for (const a of ajoutees) peser(a)
      for (const a of jeu.services.foule?.proche(p, 2.2) ?? []) {
        // un personnage du récit ne répond que par le récit
        let b = acteurs.get(a); if (b === undefined) { if (!parleur(a)) continue; acteurs.set(a, b = but('parler', a.pos, 2.2, 0.45, undefined, { acteur: a })) }
        b.pos = a.pos; b.x = a.pos.x; b.y = a.pos.y; b.z = a.pos.z; peser(b)
      }
      for (const b of meilleurs) if (visible(b)) return b
      // les plaques posées par l'habillage ne sont connues que du module des pancartes
      const P = jeu.services.pancartes
      if (P) { jeu.moteur.camera.getWorldDirection(cam); oeil.set(p.x, p.y + 1.5, p.z); const id = P.id(oeil, cam, 3.5); if (id) { pancarteVue.info.id = id; pancarteVue.pos.copy(oeil).addScaledVector(cam, 1.5); return pancarteVue } }
      return null
    }

    // ----- lire -----
    const lire = (id: string) => {
      const L = texte(id); if (!L.length) { G.avis('Plaque grattée. Illisible.'); return }
      const ihm = jeu.services.ihm
      if (ihm) ihm.lire(L[0].g, L.slice(1)); else G.avis(L.map(l => l.d ? `${l.g} ${l.d}` : l.g).join(' · '))
    }
    const signe = (x: number) => `${x > 0 ? '+' : '−'}${nf(Math.abs(x))}`
    const heure = (h: number) => { const m = Math.floor(h * 60); return `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')}` }
    const livret = () => {
      const L: { g: string; d?: string; ton?: 'dette' | 'gain' | 'note' }[] = [{ g: 'Dû à la Fonderie', d: `${nf(corps.dette)} th`, ton: 'dette' }, { g: 'En poche', d: `${nf(corps.jetons)} th` }]
      // du plus récent au plus ancien, un compte par jour : ce que la dette a pris depuis la veille
      let jour = -1, tete = 0, somme = 0
      const clore = () => { if (jour >= 0) L[tete] = { g: jour === corps.jour ? 'Aujourd’hui, jusqu’ici' : `Jour ${jour}, au total`, d: Math.abs(somme) < 0.05 ? 'dette inchangée' : `${nf(Math.abs(somme))} th de ${somme > 0 ? 'plus' : 'moins'}`, ton: somme > 0 ? 'dette' : 'gain' } }
      for (let i = corps.lignes.length - 1, n = 0; i >= 0 && n < 30; i--, n++) {
        const l = corps.lignes[i]
        if (l.jour !== jour) { clore(); jour = l.jour; somme = 0; tete = L.push({ g: '' }) - 1 }
        if (!l.poche) somme += l.montant
        L.push({ g: `${heure(l.heure)} · ${l.motif.charAt(0).toUpperCase()}${l.motif.slice(1)}${l.poche ? ' · en jetons' : ''}`, d: signe(l.montant), ton: l.montant > 0 ? 'dette' : 'gain' })
      }
      clore()
      if (!corps.lignes.length) L.push({ g: 'Corps série VII, coulé en l’an 81', d: '4 200 th à la coulée', ton: 'note' })
      const ihm = jeu.services.ihm
      if (ihm) ihm.lire('Livret du 0417', L, 'Journée 14. Vapeur 8, caisses 4,6, corps 3. Il manque 1,6.'); else G.avis(`Dû : ${nf(corps.dette)} th.`)
    }

    // ----- porter -----
    const soulever = (b: But) => {
      if (corps.capaciteMain < MASSE_CAISSE) { G.avis(`Cuve à ${nf(corps.pression)} bar : ${MASSE_CAISSE} kg dépassent ce que le bras lève.`, 'danger'); return }
      porte = b; const i = caisses.indexOf(b); if (i >= 0) caisses.splice(i, 1); G.son('verin_course'); G.son('choc_tole', b.pos, 0.6)
    }
    const poser = () => {
      if (!porte) return
      const b = porte, j = jeu.joueur
      // une scène a pu emporter le corps : la caisse reste où il était
      const emporte = Math.hypot(j.pos.x - px, j.pos.z - pz) > 1.5, ox = emporte ? px : j.pos.x, oy = emporte ? py : j.pos.y, oz = emporte ? pz : j.pos.z
      const sx = Math.sin(j.cap), cz = Math.cos(j.cap), mur = jeu.monde.collisions.rayon(oeil.set(ox, oy + 0.4, oz), d.set(sx, 0, cz), 1.2)
      const loin = Math.max(0, Math.min(0.75, (mur?.distance ?? 9) - 0.4)), x = ox + sx * loin, z = oz + cz * loin, y = jeu.monde.collisions.sol(x, oy + 1.2, z, 4) ?? oy
      b.pos.set(x, y, z); b.x = x; b.y = y; b.z = z; b.pose!.ex.placer(x, y, z, j.cap); b.info.cap = j.cap; caisses.push(b); porte = null
      corps.agit.lest = 1; corps.agit.effort = null; corps.agit.service = false; G.son('choc_tole', b.pos); G.invite(null)
      if (Math.hypot(x - depot.x, z - depot.z) < 2.4 && !b.info.livree) {
        b.info.livree = true; livrees++; G.avis(`Caisse à la porte de l’entrepôt. ${livrees} sur 3.`)
        jeu.bus.dire('agir', { action: 'livraison', nom: 'caisse livrée', pos: { x, y, z }, distance: loin, info: { compte: livrees, pose: b.pose } })
      }
    }
    let px = jeu.joueur.pos.x, py = jeu.joueur.pos.y, pz = jeu.joueur.pos.z
    const porter = () => {
      const j = jeu.joueur, b = porte!, sx = Math.sin(j.cap), cz = Math.cos(j.cap), m = Math.hypot(j.pos.x - px, j.pos.z - pz)
      b.pose!.ex.placer(j.pos.x + sx * 0.5, j.pos.y + 0.72, j.pos.z + cz * 0.5, j.cap)
      corps.agit.lest = 0.8; corps.agit.effort = m > 0.001 ? TRAVAIL : null; corps.agit.service = true; if (m < 3) corps.depenser(m * PAR_METRE)
      const loin = Math.hypot(j.pos.x - depot.x, j.pos.z - depot.z)
      G.invite(b.info.livree ? 'Poser la caisse' : `Poser la caisse · porte de l’entrepôt à ${Math.round(loin)} m`)
      if (G.appui()) poser()
      else if (corps.capaciteMain < MASSE_CAISSE) { G.avis('Le bras lâche : cuve trop basse.', 'danger'); poser() }
    }

    // ----- agir -----
    let reprises = corps.reprises, action: Action | null = null, cible: But | null = null, cle = '', annonce: Cible | null = null, tic = 0, texteInvite = ''
    const inviter = (t: string | null) => { const v = t ?? ''; if (v === texteInvite) return; texteInvite = v; jeu.services.ihm?.invite(t, 'E') }
    const oublier = () => { cible = null; cle = ''; if (annonce) { annonce = null; jeu.bus.dire('viser', null) } texteInvite = ''; jeu.services.ihm?.invite(null) }
    const regards: { a: Acteur; t: number }[] = []

    const executer = (b: But) => {
      const c = faireCible(b); oublier()
      jeu.bus.dire('agir', c)
      // le récit a pris la main
      if (c.info.traite || c.info.defaut === false || typeof c.info.recit === 'string') return
      switch (b.action) {
        case 'recharge': action = A.seRecharger(G, b); break
        case 'boire': action = A.boire(G, b); break
        case 'bassin': action = A.bassin(G, b); break
        case 'asseoir': { const p = b.pose && /brasero|bouche_purge/.test(b.pose.p.p) ? b.pose.p : null; const dir = b.info.dir as THREE.Vector3; action = A.sAsseoir(G, b, p ? Math.atan2(p.x - b.pos.x, p.z - b.pos.z) : Math.atan2(dir.x, dir.z)); break }
        case 'chauffer': action = A.seChauffer(G, b); break
        case 'pelleter': { const r = consigne(jeu.services.recit?.etape)?.rythme; action = A.pelleter(G, { pos: b.pos, pose: b.pose, info: { ...b.info, periode: c.info.periode ?? r?.periode, ouvert: c.info.ouvert ?? r?.ouvert } }); break }
        case 'vanne': action = A.tournerVanne(G, b, jeu.jour.courant < 0.5 && !!consigne(jeu.services.recit?.etape)?.coupure); break
        case 'dormir': action = A.dormir(G, b); break
        case 'lire': if (b.info.id) lire(String(b.info.id)); break
        case 'porter': if (b.pose) soulever(b); break
        case 'ouvrir': case 'porte': {
          if (b.pose && b.pose.piece.clips.some(k => k.nom === 'ouvre')) { b.pose.ex.a = null; b.pose.ex.jouer('ouvre', 0); G.son('porte_fonte', b.pos) } else { G.son('choc_tole', b.pos, 0.5); G.avis('Fermée au loquet.') }
          break
        }
        case 'parler': {
          const a = b.info.acteur as Acteur | undefined, dit = parleur(a)
          if (!dit) break
          const rang = a ? rangs.get(a) ?? 0 : rangPostier++; if (a) rangs.set(a, rang + 1)
          const t = dit(rang, jeu.jour.courant < 0.5, corps.heure)
          if (a) { a.regarder(jeu.joueur.pos); regards.push({ a, t: 4 }); a.dire(t) } else jeu.bus.dire('parole', { qui: 'Le postier', texte: t, pos: c.pos })
          break
        }
      }
    }

    const annuler = () => { if (action) { action.annuler?.(); action = null; G.lacher() } if (porte) poser() }
    const service: Interactions & { occupe: string | null; annuler(): void; agir(c: { action: string; pos: THREE.Vector3; info?: Record<string, any> }): void } = {
      get cible() { return annonce },
      get occupe() { return porte ? 'porter' : action?.nom ?? null },
      annuler,
      /** le récit déclenche un geste de base sans attendre la touche */
      agir(c) { if (!action) executer(but(c.action, c.pos, 2, 0, undefined, c.info ?? {})) },
      ajouter(c) {
        const b = but(c.action, c.pos, c.rayon ?? 1.8, -0.8, undefined, c.info ?? {}); const n = c.nom; if (typeof n === 'function') Object.defineProperty(b, 'nom', { get: n }); else b.nom = n; b.actif = c.actif
        // la position reste celle du récit, même s'il la déplace
        Object.defineProperties(b, { x: { get: () => c.pos.x }, y: { get: () => c.pos.y }, z: { get: () => c.pos.z } })
        ajoutees.push(b); return () => { const i = ajoutees.indexOf(b); if (i >= 0) ajoutees.splice(i, 1); if (cible === b) oublier() }
      },
    }
    jeu.services.interactions = service

    // ----- sauvegarde : les caisses, les livraisons, le volant -----
    ;(jeu.services.sauvables ??= {}).interactions = {
      etat: () => ({
        v: 1, livrees, volant: A.etatVolant(),
        // une caisse sur le dos est rangée là où se tient le porteur
        caisses: toutes.map(b => { const p = b === porte ? jeu.joueur.pos : b.pos; return [p.x, p.y, p.z, b === porte ? jeu.joueur.cap : b.info.cap ?? b.pose!.p.l! * Math.PI / 180, b.info.livree ? 1 : 0] }),
      }),
      reprendre(o: any) {
        if (!o || o.v !== 1) return
        // le geste en cours appartenait à l'ancienne partie
        annuler(); reprises = corps.reprises
        livrees = o.livrees ?? 0; A.reprendreVolant(o.volant); caisses.length = 0
        toutes.forEach((b, i) => {
          const c = o.caisses?.[i]; if (c && c.every(Number.isFinite)) { b.pos.set(c[0], c[1], c[2]); b.x = c[0]; b.y = c[1]; b.z = c[2]; b.info.cap = c[3]; b.info.livree = !!c[4]; b.pose!.ex.placer(c[0], c[1], c[2], c[3]) }
          caisses.push(b)
        })
      },
    }

    return {
      nom: 'interactions',
      avancer(dt: number) {
        const j = jeu.joueur
        // sans le module du corps, c'est ici qu'on suit l'horloge
        if (!commun) corps.horloge(jeu.jour.heure)
        if (!(dt > 0)) return
        // une partie reprise : le geste en cours appartenait à l'ancienne
        if (corps.reprises !== reprises) { reprises = corps.reprises; annuler() }
        for (let i = regards.length - 1; i >= 0; i--) if ((regards[i].t -= dt) <= 0) { regards[i].a.regarder(null); regards.splice(i, 1) }
        if (jeu.services.sequences?.enCours) { if (action || porte) annuler(); if (annonce) oublier(); return }
        G.avancer(dt)
        if (corps.arret) { if (action || porte) annuler(); if (annonce) oublier(); return }
        // une scène ou le récit a emporté le joueur : le geste n'a plus lieu d'être
        const saut = Math.hypot(j.pos.x - px, j.pos.z - pz) > 1.5
        if (saut && action) annuler()
        if (action) { if (action.avancer(dt)) { action = null; corps.agit.effort = null; corps.agit.service = false } }
        else if (porte) porter()
        else {
          // le livret de secours ne sert que sans interface : avec elle, Tab et L ouvrent le sien
          if (!jeu.services.ihm && jeu.entrees.presse('KeyL')) { G.geste(); livret() }
          if (perime()) { indexer(); tic = 0 }
          if ((tic -= dt) <= 0) {
            tic = 0.06; const b = chercher(), k = b ? `${b.action}:${b.info.acteur?.id ?? b.info.id ?? ''}:${Math.round(b.x * 4)},${Math.round(b.z * 4)}` : ''
            const nom = b ? b.nom ?? libelle(b) : ''
            cible = b
            if (k !== cle) { cle = k; annonce = b ? faireCible(b) : null; jeu.bus.dire('viser', annonce) }
            inviter(b ? nom : null)
          }
          if (cible && G.appui()) executer(cible)
        }
        px = j.pos.x; py = j.pos.y; pz = j.pos.z
      },
      fermer() { annuler(); delete jeu.services.sauvables?.interactions },
    }
  },
} satisfies Definition
