// Module « corps » : le 0417 dépense ses réserves selon ce qu'il fait, ralentit, tombe, et se relève contre une dette.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Acteur } from '../noyau/services'
import { MARCHE, REPOS, TRAVAIL } from '../vie/energie.ts'
import { BAR_AU_POSTE, CorpsJoueur, ambiance, dehorsA, type Ambiance, type Foyer } from './lois.ts'
import { detteSelonAge } from '../vie/dette.ts'
import { foyers as trouverFoyers } from './lieux.ts'

// secondes réelles d'une chute : on fige, on vient, on relève (local)
const ATTENTE = 3.5, ARRIVEE_MAX = 9, GESTE = 2.2

export default {
  nom: 'corps', ordre: 30,
  installer(jeu: Jeu) {
    const corps = new CorpsJoueur(detteSelonAge(81), jeu.jour.heure)
    jeu.services.corps = corps
    corps.surDette(v => jeu.bus.dire('dette', v))
    const amb: Ambiance = { temperature: -9, couvert: false, foyer: false, lieu: '' }
    let feux: Foyer[] = [], vuPoses: unknown = null, nPoses = -1, px = jeu.joueur.pos.x, pz = jeu.joueur.pos.z
    const alertes: Record<string, boolean> = {}
    const avis = (texte: string, genre: 'info' | 'danger' = 'danger') => jeu.bus.dire('avis', { texte, genre })
    /** « 20 m à l’ouest » : où se réchauffer d'ici, poste à la même hauteur, ou braise pendant la coupure */
    const ou = (): string => {
      const p = jeu.joueur.pos, braise = jeu.jour.courant < 0.5, sorte = braise ? /^brasero$/ : /^poste_(commun|mathurine)$/
      let mx = 0, mz = 0, d = Infinity
      for (const o of jeu.monde.poses) { if (!sorte.test(o.p.p) || Math.abs(o.p.y - p.y) > 3) continue; const k = Math.hypot(o.p.x - p.x, o.p.z - p.z); if (k < d) { d = k; mx = o.p.x - p.x; mz = o.p.z - p.z } }
      return d === Infinity ? '' : ` ${braise ? 'Braise' : 'Poste'} à ${Math.max(1, Math.round(d))} m, ${Math.abs(mx) > Math.abs(mz) ? mx > 0 ? 'est' : 'ouest' : mz > 0 ? 'sud' : 'nord'}.`
    }
    // le souffle : sous 8 bar la cuve se fait entendre, de plus en plus souvent
    let souffle = 0
    /** prévient une fois au passage d'un seuil, se réarme quand on remonte */
    const seuil = (cle: string, sous: boolean, rearme: boolean, texte: string) => { if (sous && !alertes[cle]) { alertes[cle] = true; avis(texte) } else if (rearme) alertes[cle] = false }

    // ----- l'arrêt : l'image se fige par saccades, puis quelqu'un passe -----
    let chute: { t: number; par: 'passant' | 'huissier'; acteur: Acteur | null; arrive: number; fait: number } | null = null, fige = false, reprises = corps.reprises
    /** rend le passant à sa vie et au joueur ses jambes */
    const relever = () => { if (!chute) return; chute.acteur?.regarder(null); chute.acteur?.relacher(); chute = null; fige = false; jeu.joueur.bloque = false }
    const dessiner = jeu.dessiner.bind(jeu)
    jeu.dessiner = (dt: number) => { if (!(fige && dt > 0)) dessiner(dt) }
    const but = new THREE.Vector3()
    const appeler = () => {
      const c = chute!, F = jeu.services.foule; if (!F) return
      // seul un corps à mains tourne une clé ; la suspension est l'affaire d'un huissier
      const bon = c.par === 'huissier' ? /huissier/ : /^(commun|chauffeur|soutier|porteur|ajusteur|veilleur|grand_corps|vannier|ouvre_serie)/
      const proches = F.proche(jeu.joueur.pos, 30).filter(a => a.libre && bon.test(a.espece))
      proches.sort((a, b) => a.pos.distanceToSquared(jeu.joueur.pos) - b.pos.distanceToSquared(jeu.joueur.pos))
      c.acteur = proches[0] ?? null
      if (c.acteur) { const j = jeu.joueur; but.set(j.pos.x - Math.sin(j.cap) * 0.8, j.pos.y, j.pos.z - Math.cos(j.cap) * 0.8); c.acteur.aller(but).then(ok => { if (ok && chute === c) c.arrive = c.t }) }
    }
    const tomber = () => {
      chute = { t: 0, par: corps.arretsDuJour >= 2 ? 'huissier' : 'passant', acteur: null, arrive: -1, fait: -1 }
      avis(corps.arret === 'froid' ? 'Cuve à 4 bar. Arrêt.' : corps.arret === 'batterie' ? 'Caisse vide. Arrêt.' : 'Ressort détendu. Arrêt.')
      jeu.services.interactions && (jeu.services.interactions as any).annuler?.()
      jeu.joueur.geste = null; appeler()
    }
    const parole = (texte: string, qui: string) => { const a = chute!.acteur; if (a) { a.regarder(jeu.joueur.pos); a.jouer('parle'); a.dire(texte) } else jeu.bus.dire('parole', { qui, texte }) }
    const tenirChute = (dt: number) => {
      const c = chute!; c.t += dt
      const j = jeu.joueur; j.bloque = true; j.geste = null; j.vitesse = 0
      // saccades : des images de plus en plus rares, puis de nouveau pendant qu'on remonte
      const periode = c.fait >= 0 ? Math.max(0.05, 0.5 - (c.t - c.fait) * 0.25) : Math.min(0.9, 0.12 + c.t * 0.22)
      fige = (c.t % periode) > 0.045
      if (c.fait < 0 && c.t > ATTENTE && (c.arrive >= 0 || !c.acteur || c.t > ATTENTE + ARRIVEE_MAX)) {
        c.fait = c.t
        const huissier = c.par === 'huissier'
        // une seule visite par jour : les organisations la comptent et l'inscrivent quand elles sont là
        const orgs = huissier ? (jeu.services as { organisations?: { visiteHuissier(): boolean } }).organisations : undefined, due = orgs ? orgs.visiteHuissier() : huissier
        parole(huissier ? due ? 'Visite de suspension. Six thermes.' : 'Visite déjà inscrite. Levez-vous.' : corps.arret === 'ressort' ? 'Levez la nuque. Je remonte. Une burette.' : 'Prenez. Ça part sur votre livret.', huissier ? 'L’Huissier' : 'Un passant')
        jeu.services.son?.jouer(huissier ? 'tampon' : 'cliquet', j.pos, 1)
      }
      if (c.fait >= 0 && c.t > c.fait + GESTE) {
        const avant = corps.dette; corps.secourir(c.par, !(jeu.services as { organisations?: unknown }).organisations)
        avis(`Reparti. ${(corps.dette - avant).toLocaleString('fr-FR', { maximumFractionDigits: 1 })} th au livret.`, 'info')
        relever()
      }
    }

    return {
      nom: 'corps',
      avancer(dt: number) {
        const j = jeu.joueur, p = j.pos
        const dx = p.x - px, dz = p.z - pz; px = p.x; pz = p.z
        corps.horloge(jeu.jour.heure)
        if (!(dt > 0)) { fige = false; return }
        // une séquence garde son image : on ne la fige pas par-dessus
        if (jeu.services.sequences?.enCours) { fige = false; return }
        // reprise d'une partie, ou quelqu'un d'autre a rendu au corps de quoi marcher : la chute n'a plus lieu
        if (corps.reprises !== reprises) { reprises = corps.reprises; relever() }
        if (chute && !corps.arret) relever()
        if (chute) { tenirChute(dt); return }
        if (corps.agit.suspendu) return
        // un brasero posé ou ôté en cours de partie change les foyers
        if (jeu.monde.poses !== vuPoses || jeu.monde.poses.length !== nPoses) { vuPoses = jeu.monde.poses; nPoses = jeu.monde.poses.length; feux = trouverFoyers(jeu) }
        // un saut de plus de 3 m est un déplacement de scène, pas un pas
        let metres = Math.hypot(dx, dz); if (metres > 3) metres = 0
        const marche = metres > dt * 0.15, court = marche && j.vitesse > (j.marche + j.course) * 0.52 * j.cadence
        const dehors = dehorsA(corps.jour, corps.heure)
        ambiance(amb, p.x, p.y, p.z, dehors, feux, !marche, jeu.jour.courant > 0.5)
        // tôle contre tôle, chacun couvre l'autre : la perte de cuve tombe comme sous une couverture
        const abrite = j.geste === 'abriter' || j.geste === 'abrite'
        const effort = corps.agit.effort ?? (court ? TRAVAIL : marche ? MARCHE : REPOS)
        corps.avancer(dt * jeu.allure, { effort, temperature: amb.temperature, dehors, couvert: amb.couvert || abrite, foyer: amb.foyer && effort === TRAVAIL, metres: marche ? metres : 0, marche: marche ? dt : 0, service: corps.agit.service || amb.lieu === 'nef' })
        const cible = corps.cadence * corps.agit.lest
        j.cadence += (cible - j.cadence) * Math.min(1, dt * 2)
        const bar = corps.pression
        // trois avertissements avant l'arrêt, chacun avec la distance : à 9 bar il reste trois minutes de marche
        if (bar < 9 && !alertes.tiede) { alertes.tiede = true; avis(`Neuf bar : tu ralentis.${ou()}`) } else if (bar > 11) alertes.tiede = false
        if (bar < 7 && !alertes.bar) { alertes.bar = true; avis(`Sept bar. Un therme le kilo.${ou()}`) } else if (bar > 10) alertes.bar = false
        if (bar < 5.5 && !alertes.fond) { alertes.fond = true; avis(`Cinq bar. À quatre, arrêt.${ou()}`) } else if (bar > 8) alertes.fond = false
        if (bar < BAR_AU_POSTE && (souffle -= dt) <= 0) { souffle = 2 + (bar - 4) * 1.5; jeu.services.son?.jouer('jet_vapeur_bref', p, 0.18); jeu.services.particules?.bouffee(but.set(p.x, p.y + 1.72, p.z), 'vapeur', 0.4) }
        if (corps.batterie >= 0.2) alertes.caisse = false
        else if (corps.batterie < 0.1 && !alertes.caisse) { alertes.caisse = true; avis(`Caisse à 10 %. Deux thermes.${ou()}`) }
        seuil('ressort', corps.ressort < 2 / 30, corps.ressort > 0.15, 'Ressort : deux heures. Marche ou clé.')
        seuil('eau', corps.eau <= 0.05, corps.eau > 0.3, 'Couronne sèche. Bassin, buvette ou alcôve.')
        if (corps.arret) tomber()
      },
      fermer() { relever(); jeu.dessiner = dessiner },
    }
  },
} satisfies Definition
