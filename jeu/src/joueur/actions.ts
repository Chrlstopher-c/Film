// Les actions de base : poste, buvette, siège, brasero, pelle, vanne, alcôve. Chacune a une durée, un geste, un prix et un refus.
import * as THREE from 'three'
import type { Pose } from '../monde/chargeur'
import { BORNE, REPOS, TRAVAIL, VEILLE } from '../vie/energie.ts'
import { ALCOVE_DEBUT, ALCOVE_FIN, BURETTE_ML, HUILE_ML, NICHE_CHAUDE, NICHE_FROIDE, PRIX } from './lois.ts'
import { Arret, ETAPES, creerRue, offre, posteDuJoueur } from './recharge.ts'
import { Pelle } from './pelle.ts'
import type { Action, Gestes } from './gestes.ts'
import type { Rue } from '../vie/reseau.ts'

export interface Sujet { pos: THREE.Vector3; pose?: Pose; info: Record<string, any> }
const nf = (x: number) => x.toLocaleString('fr-FR', { maximumFractionDigits: 1 })
const pc = (x: number) => Math.round(x * 100)
const majuscule = (s: string) => s.charAt(0).toUpperCase() + s.slice(1)
const vers = (de: THREE.Vector3, a: { x: number; z: number }) => Math.atan2(a.x - de.x, a.z - de.z)

// ----- le poste de recharge -----
const cle = (s: Sujet) => `${Math.round(s.pos.x)},${Math.round(s.pos.y)},${Math.round(s.pos.z)}`
/** le poste de la simulation le plus proche : sa rue, et l'habitant qu'il sert déjà */
function posteVie(G: Gestes, p: THREE.Vector3) {
  const vie = G.jeu.services.vie; if (!vie) return null
  return vie.postes.find(q => { const n = vie.graphe.noeuds[q.noeud]; return Math.hypot(n.x - p.x, n.z - p.z) < 6 && Math.abs(n.y - p.y) < 3 }) ?? null
}
export function posteDe(G: Gestes, s: Sujet) { return posteDuJoueur(cle(s), G.corps.jour * 86400 + G.corps.heure * 3600, rueDe(G, s.pos)) }
export function rueDe(G: Gestes, p: THREE.Vector3): Rue {
  const vie = G.jeu.services.vie, q = posteVie(G, p)
  if (vie && q) return vie.reseau.rues[q.rue]
  const r = creerRue(); r.tension = 110 * G.jeu.jour.courant; r.veine = 10 * G.jeu.jour.courant; return r
}

export function seRecharger(G: Gestes, s: Sujet): Action | null {
  const q = posteVie(G, s.pos), c = G.corps
  if (q && q.client >= 0) { G.avis(`La lance sert le matricule ${G.jeu.services.vie!.habitants[q.client].matricule}. Attendez.`, 'danger'); return null }
  const rue = rueDe(G, s.pos), poste = posteDe(G, s), o = offre(c, poste, rue)
  if (o.refus) { G.avis(o.refus, 'danger'); return null }
  const a = new Arret(c, poste, rue); if (!a.commencer()) { G.avis('Le poste ne vend rien.', 'danger'); return null }
  // dos à la borne : la cuve est dorsale
  G.tenir(true)
  // de trois quarts, depuis la rue : on voit la lance descendre dans le dos
  if (s.pose) { const rue = vers(new THREE.Vector3(s.pose.p.x, 0, s.pose.p.z), s.pos); G.placer(s.pos, rue); G.montrer(rue + Math.PI - 0.75) }
  G.geste('recharge'); G.animer(s.pose, 'travail'); G.son('guichet', s.pos)
  let etape = ''
  const fin = () => { G.animer(s.pose, 'repos'); G.lacher() }
  return {
    nom: 'recharge',
    avancer(dt) {
      c.agit.effort = BORNE
      const fini = a.avancer(dt * G.jeu.allure), e = a.etape || (fini ? '' : etape)
      if (e !== etape && e) {
        etape = e
        if (e === 'lance') G.son('verin_course', s.pos)
        else if (e === 'temps_bas') { G.son('jet_vapeur_bref', s.pos); G.bouffee(G.jeu.joueur.pos.clone().setY(G.jeu.joueur.pos.y + 1.4), 'vapeur', 1) }
        else if (e === 'contact') G.son('cliquet', s.pos)
        else if (e === 'poincon') G.son('tampon', s.pos)
        else if (e === 'purge') { G.son('purge', s.pos, 0.6); G.bouffee(G.jeu.joueur.pos.clone().setY(G.jeu.joueur.pos.y + 1.7), 'vapeur', 2) }
      }
      if (fini) { fin(); G.avis(`Cuve ${pc(c.vapeur)} %, ${nf(c.pression)} bar. Caisse ${pc(c.batterie)} %.`); return true }
      G.invite(`${majuscule(ETAPES[etape] ?? 'poste')} · ${nf(c.pression)} bar · ${o.texte} · décrocher`)
      if (G.appui() || G.veutPartir()) { a.quitter(); fin(); G.avis('Lance relevée avant la fin.', 'danger'); return true }
      return false
    },
    annuler() { a.quitter(); fin() },
  }
}

// ----- boire -----
/** attend la réponse de l'interface, puis passe à la suite */
function question(G: Gestes, titre: string, options: string[], suite: (i: number) => Action | null): Action {
  let choix: number | null = null, apres: Action | null = null
  G.tenir(true); G.invite(null)
  const ihm = G.jeu.services.ihm; if (ihm) ihm.choix(titre, options).then(i => { choix = i }, () => { choix = -1 }); else choix = 0
  return {
    nom: 'question',
    avancer(dt) {
      if (apres) return apres.avancer(dt)
      if (choix === null) return false
      apres = choix >= 0 && choix < options.length ? suite(choix) : null
      if (!apres) { G.lacher(); return true }
      this.nom = apres.nom; return false
    },
    annuler() { if (apres) apres.annuler?.(); else G.lacher() },
  }
}
/** un geste d'une durée donnée, sans rien d'autre à décider */
function durer(G: Gestes, nom: string, secondes: number, texte: string, fin: () => void): Action {
  let t = 0
  G.tenir(true)
  return {
    nom,
    avancer(dt) {
      // partir avant la fin ne coûte rien : rien n'a encore été versé
      if (G.veutPartir()) { G.lacher(); return true }
      t += dt * G.allure; G.invite(`${texte} · ${Math.min(100, Math.round(t / secondes * 100))} %`)
      if (t < secondes) return false
      G.lacher(); fin(); return true
    },
    annuler() { G.lacher() },
  }
}

export function boire(G: Gestes, s: Sujet): Action | null {
  const c = G.corps, lieu = s.info.lieu ?? 'fontaine', part = BURETTE_ML / HUILE_ML
  // bec haut : 5 s à chaud, 2 minutes cuve froide (BES-FIX-FONT)
  const coule = (G.jeu.jour.courant > 0.5 ? 5 : 120) / G.jeu.allure
  const boit = (n: number, prix: number, motif: string) => {
    if (prix && !c.peutPayer(prix)) { G.avis(`${nf(prix)} th. Ni jeton ni crédit.`, 'danger'); return null }
    // l'huile se boit à la burette ; la louche d'eau va à la couronne, la burette reste à la ceinture
    G.geste(n === 0 ? 'louche' : 'boire'); G.son('goutte', s.pos)
    return durer(G, 'boire', coule + 2.2, n === 0 ? 'La couronne se remplit' : 'La burette coule', () => {
      if (prix) c.payer(prix, motif)
      if (n === 0) c.remplirEau(); else c.boire(n)
      G.avis(n === 0 ? 'Couronne pleine : 0,5 L.' : `Huile ${nf(c.huile * HUILE_ML / 1000)} L sur 1,4.`)
    })
  }
  const taverne = lieu === 'taverne'
  if (taverne && !c.peutPayer(PRIX.burette)) { G.avis('Eulalie ne sert pas à crédit. Elle pousse la burette des fonds.', 'danger'); return boit(part / 2, 0, '') }
  const huilePleine = c.huile > 1 - part / 2
  const options = [huilePleine ? 'Huile au plein' : `Burette d’huile · ${nf(PRIX.burette)} th`, `Louche d’eau de tête · ${nf(PRIX.louche)} th`]
  return question(G, taverne ? 'Aux Sept Cheminées' : 'La Jarre', options, i => {
    if (i === 0 && huilePleine) { G.avis('Réservoir plein : 1,4 L.', 'danger'); return null }
    return i === 0 ? boit(part, PRIX.burette, 'burette') : boit(0, PRIX.louche, 'louche d’eau')
  })
}

export function bassin(G: Gestes, s: Sujet): Action | null {
  const c = G.corps
  if (c.eau > 0.97) { G.avis('Couronne pleine : 0,5 L.', 'danger'); return null }
  G.geste('louche'); G.son('goutte', s.pos)
  return durer(G, 'boire', 2.5, 'Couronne sous le bassin', () => { c.remplirEau(); G.avis('Couronne pleine : 0,5 L.') })
}

// ----- s'asseoir, se réchauffer -----
export function sAsseoir(G: Gestes, s: Sujet, cap: number): Action {
  const j = G.jeu.joueur, avant = j.pos.clone()
  G.tenir(true); G.placer(s.pos, cap); G.geste('assis', 'asseoir'); j.oeil = 1.2; G.son('verin_course', s.pos, 0.6)
  let t = 0
  const lever = () => { G.lacher(); G.placer(avant, j.cap) }
  return {
    nom: 'assis',
    avancer(dt) {
      // se reposer, c'est couper les moteurs : 12 W (K-E11)
      t += dt; G.corps.agit.effort = VEILLE
      G.invite(`Assis · ${Math.round(G.corps.temperature)} °C · moteurs coupés, 12 W · se relever`)
      if (t > 0.4 && (G.appui() || G.veutPartir())) { lever(); return true }
      return false
    },
    // coupé par un arrêt ou une scène : on se relève sur place, sans ramener un corps déjà emporté ailleurs
    annuler() { G.lacher(); if (j.pos.distanceTo(s.pos) < 1.2) j.pos.copy(avant) },
  }
}

export function seChauffer(G: Gestes, s: Sujet): Action {
  const j = G.jeu.joueur, c = s.pose ? new THREE.Vector3(s.pose.p.x, s.pose.p.y, s.pose.p.z) : s.pos.clone()
  const d = new THREE.Vector3(j.pos.x - c.x, 0, j.pos.z - c.z); if (d.lengthSq() < 0.01) d.set(0, 0, 1); d.setLength(0.95)
  const place = c.clone().add(d).setY(j.pos.y)
  G.tenir(true); G.placer(place, vers(place, c)); G.geste('chauffer', 'recharge'); G.animer(s.pose, 'travail')
  let t = 0
  return {
    nom: 'chauffer',
    avancer(dt) {
      t += dt; G.corps.agit.effort = REPOS
      G.invite(`Au brasero · ${Math.round(G.corps.temperature)} °C · cuve ${pc(G.corps.vapeur)} % · pertes divisées par trois · s’écarter`)
      if (t > 0.4 && (G.appui() || G.veutPartir())) { G.lacher(); G.animer(s.pose, 'repos'); return true }
      return false
    },
    annuler() { G.lacher() },
  }
}

// ----- pelleter -----
export function pelleter(G: Gestes, s: Sujet): Action | null {
  const c = G.corps
  if (c.capaciteMain <= 0 || c.propre <= 0) { G.avis('Cuve sous 4 bar : le bras ne lève plus.', 'danger'); return null }
  // le récit peut imposer le rythme de sa porte en écoutant « agir »
  const pelle = new Pelle(s.info.periode, s.info.ouvert), porte: THREE.Vector3 = s.info.porte ?? s.pos, cap: number = s.info.cap ?? vers(s.pos, porte)
  G.tenir(true); G.placer(s.pos, cap); G.geste('pelleter', 'travail')
  let ouverte = false, doigt = false, barre = '', geste = 0
  // le cycle « travail » suit la main du joueur : plonger et charger tant qu'on tient, pivoter et verser au lâcher
  const animer = (dt: number, lance: boolean) => {
    const e = G.jeu.joueur.ex; if (e.a?.nom !== 'travail') return
    if (lance) geste = Math.max(geste, .56)
    if (geste >= .56) { geste += dt * G.allure / e.a.duree * 1.25; if (geste >= 1) geste = 0 } else geste = pelle.charge * .5
    e.ta = geste * e.a.duree
  }
  const bouche = porte.clone().setY(s.pos.y + 0.9)
  const fin = () => { G.lacher(); G.animer(s.pose, 'repos'); if (pelle.compte) G.avis(`${pelle.compte} pelletées, ${pelle.bonnes} en nappe.`) }
  return {
    nom: 'pelle',
    avancer(dt) {
      c.agit.effort = TRAVAIL; c.agit.service = true
      // au clavier on tient ; au doigt et à la manette, un appui charge, le suivant lance
      const presse = G.appui(), tenu = G.tenu()
      if (presse && !tenu) doigt = !doigt; else if (tenu) doigt = false
      const jet = pelle.avancer(dt, tenu || doigt, G.allure)
      if (pelle.porte !== ouverte) { ouverte = pelle.porte; G.son(ouverte ? 'porte_fonte' : 'porte_fonte_claque', porte, ouverte ? 0.8 : 0.6); if (ouverte) { G.animer(s.pose, 'ouvre', 'travail'); G.bouffee(bouche, 'braises', 1) } }
      animer(dt, !!jet)
      if (jet) {
        G.son('pelletage', porte); if (jet.qualite > 0.3) G.bouffee(bouche, 'etincelles', jet.qualite * 2)
        G.avis(jet.motif, jet.qualite >= 0.5 ? 'info' : 'danger')
        G.jeu.bus.dire('agir', { action: 'pelletee', nom: jet.motif, pos: { x: porte.x, y: porte.y, z: porte.z }, distance: 0.7, info: { qualite: jet.qualite, charge: jet.charge, ouverte: jet.ouverte, compte: pelle.compte, bonnes: pelle.bonnes, moyenne: pelle.moyenne, pose: s.pose } })
      }
      const n = Math.min(8, Math.round(pelle.charge * 6))
      barre = '▮'.repeat(n) + '▯'.repeat(Math.max(0, 6 - n))
      G.invite(`Tenir : charger ${barre} · ${pelle.porte ? 'porte OUVERTE, lâcher' : `porte dans ${nf(Math.ceil(pelle.attente * 2) / 2)} s`} · marcher : poser la pelle`)
      if (G.veutPartir()) { fin(); return true }
      if (c.capaciteMain <= 0) { G.avis('Le bras retombe.', 'danger'); fin(); return true }
      return false
    },
    annuler() { fin() },
  }
}

// ----- la vanne de quartier -----
export const TOURS = 36, COUPLE = 56, TOUR_S = 2 // ENE-VAP-VAN : 36 tours en 72 s, 56 N·m
export const PLOMB = 12                          // plomb rompu, barème
const volant = { tours: 0, plombJour: -1 }
/** pour la sauvegarde : tours déjà donnés au volant et jour du dernier plomb rompu */
export const etatVolant = () => ({ tours: volant.tours, plombJour: volant.plombJour })
export function reprendreVolant(o: any) { volant.tours = Number.isFinite(o?.tours) ? o.tours : 0; volant.plombJour = Number.isFinite(o?.plombJour) ? o.plombJour : -1 }
/** le plomb se paie une fois par jour, à la première fermeture */
export const plombDu = (jour: number) => volant.plombJour !== jour ? PLOMB : 0
export function couper(G: Gestes, fermee: boolean) {
  const vie = G.jeu.services.vie
  G.jeu.jour.courant = fermee ? 0 : 1
  if (vie) for (let i = 0; i < vie.reseau.rues.length; i++) fermee ? vie.fermerVanne(i) : vie.ouvrirVanne(i)
  G.jeu.bus.dire('coupure', { rue: 0, ouverte: !fermee })
}
export function tournerVanne(G: Gestes, s: Sujet, scellee = false): Action | null {
  const c = G.corps
  if (scellee) { G.avis('Volant cadenassé par le Guichet. La Veine rouvre au matin.', 'danger'); return null }
  if (c.capaciteMain <= 0) { G.avis('Le volant ne bouge pas : cuve froide.', 'danger'); return null }
  const fermee = G.jeu.jour.courant > 0.5
  if (volant.tours >= TOURS) volant.tours = 0
  G.tenir(true); G.geste('vanne', 'travail')
  let cran = Math.floor(volant.tours), prise = false
  return {
    nom: 'vanne',
    avancer(dt) {
      const presse = G.appui(), tenu = G.tenu()
      if (presse && !tenu) prise = !prise
      const tourne = tenu || prise
      c.agit.effort = tourne ? TRAVAIL : REPOS
      if (tourne) {
        const d = Math.min(TOURS - volant.tours, dt * G.jeu.allure / TOUR_S * G.allure)
        volant.tours += d; c.depenser(c.effortVolant(COUPLE, d))
        if (Math.floor(volant.tours) !== cran) { cran = Math.floor(volant.tours); if (cran % 4 === 0) G.son('vanne_tour', s.pos) }
      }
      G.invite(`Tenir : ${fermee ? 'fermer' : 'rouvrir'} la vanne · ${Math.floor(volant.tours)} tours sur ${TOURS} · marcher : lâcher`)
      if (volant.tours >= TOURS - 1e-6) {
        volant.tours = 0; G.lacher(); G.son('soupape', s.pos); couper(G, fermee)
        G.avis(fermee ? 'Veine fermée. La dynamo s’arrête.' : 'Veine rouverte.', fermee ? 'danger' : 'info')
        if (fermee && plombDu(c.jour)) { volant.plombJour = c.jour; c.inscrire('saisie', PLOMB * 1000, 'plomb de vanne rompu') }
        return true
      }
      if (G.veutPartir()) { G.lacher(); return true }
      if (c.capaciteMain <= 0) { G.avis('Cuve à 4 bar : le volant reste là.', 'danger'); G.lacher(); return true }
      return false
    },
    annuler() { G.lacher() },
  }
}

// ----- dormir -----
export function dormir(G: Gestes, s: Sujet): Action | null {
  const c = G.corps, h = c.heure, prix = PRIX.alcove, niche = s.info.niche === 14
  if (niche && (h < ALCOVE_DEBUT || h >= ALCOVE_FIN)) { G.avis(h >= 19 || h < 5 ? 'La 14 est à Lucienne de 19 h à 5 h.' : 'La 14 : la tienne de 7 h à 17 h, pas avant.', 'danger'); return null }
  if (!c.peutPayer(prix)) { G.avis(`Demi-loyer : ${nf(prix)} th. Ni jeton ni crédit.`, 'danger'); return null }
  const jusque = (v: number) => (v - h + 24) % 24
  const L: [string, number][] = []
  const ajouter = (texte: string, heures: number) => { if (heures > 0.5 && (!niche || heures <= jusque(ALCOVE_FIN) + 1e-6)) L.push([texte, heures]) }
  ajouter('17 h, avant le quart', jusque(ALCOVE_FIN)); ajouter('Quatre heures', 4); ajouter('Huit heures', 8)
  if (!L.length) { G.avis('La place se libère à 17 h. Trop court.', 'danger'); return null }
  // la règle se lit avant de payer : ce qu'il restera dans la cuve au réveil, et ce qu'il advient à 4 bar
  const t = G.jeu.jour.courant > 0.5 ? NICHE_CHAUDE : NICHE_FROIDE
  return question(G, `${niche ? 'Alcôve 14' : 'Chambrée'} · ${nf(prix)} th · à 4 bar, arrêt`, L.map(l => `${l[0]} · réveil à ${nf(Math.floor(c.barApresVeille(l[1], t)))} bar`), i => sommeil(G, L[i][1], prix))
}
function sommeil(G: Gestes, heures: number, prix: number): Action | null {
  const c = G.corps, jeu = G.jeu, ihm = jeu.services.ihm
  if (!c.payer(prix, 'alcôve')) return null
  const minuterie = jeu.minuterie, partie = c.reprises
  let noir = !ihm, reste = heures * 3600, fini = false
  jeu.minuterie = false; c.agit.suspendu = true; G.tenir(true); G.geste('veille', 'froid', 'repos'); G.son('porte_fonte', null, 0.5)
  ihm?.fondu(1, 1).then(() => { noir = true })
  const reveil = () => {
    if (fini) return; fini = true
    jeu.minuterie = minuterie; c.agit.suspendu = false; G.lacher(); ihm?.fondu(0, 1.5)
    // une partie reprise pendant la veille : ce réveil n'est pas le sien
    if (c.reprises !== partie) return
    // le voisin donne ses tours de clé avant le lever, l'eau vient du bassin de palier (vie/monde.ts)
    const tours = Math.min(20, Math.floor((1 - c.ressort) * 40)); if (tours > 0) c.remonter(tours)
    c.remplirEau(); G.son('cliquet', null, 0.7)
    const t = Math.round(c.heure * 60) % 1440; G.avis(`${Math.floor(t / 60)} h ${String(t % 60).padStart(2, '0')}. Cuve ${pc(c.vapeur)} %, caisse ${pc(c.batterie)} %.`)
  }
  return {
    nom: 'sommeil',
    avancer() {
      if (!noir) return false
      // un quart d'heure de monde par image : la page ne se fige pas
      let tranche = Math.min(reste, 900)
      // la foule voit l'heure avancer et met la simulation d'accord : on ne la joue pas deux fois
      const chaud = jeu.jour.courant > 0.5
      while (tranche > 0 && !c.arret) {
        const d = Math.min(60, tranche); tranche -= d; reste -= d
        const h = (c.heure + d / 3600) % 24; c.horloge(h); jeu.jour.heure = h
        c.avancer(d, { effort: VEILLE, temperature: chaud ? NICHE_CHAUDE : NICHE_FROIDE, couvert: true })
      }
      G.invite(`Veille · ${Math.floor(c.heure)} h`)
      if (reste > 0.5 && !c.arret) return false
      reveil(); return true
    },
    annuler() { reveil() },
  }
}
