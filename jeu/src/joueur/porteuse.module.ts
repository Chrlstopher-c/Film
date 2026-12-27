// Appeler la porteuse : au timbre d'un poste, elle vient vendre un kilo sur la chaussée. 0,4 th le déplacement, 1 th le kilo.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import { point } from '../monde/plan.ts'
import { PRIX, type CorpsJoueur } from './lois.ts'

const NOM = 'porteuse_de_vapeur', DEPLACEMENT = 0.4
/** elle n'attend pas : passé ce délai (secondes réelles), l'appel est perdu */
const PATIENCE = 300

export default {
  nom: 'porteuse', ordre: 33,
  installer(jeu: Jeu) {
    const I = jeu.services.interactions, corps = jeu.services.corps as CorpsJoueur | undefined
    if (!I || !corps) return { nom: 'porteuse' }
    const avis = (texte: string) => jeu.bus.dire('avis', { texte, genre: 'info' })
    let vus: unknown = null, n = -1, retraits: (() => void)[] = []
    /** la borne d'où l'on a sonné, tant que la porteuse n'est pas repartie */
    let appel: { x: number; z: number; t: number; dit?: boolean } | null = null
    const ici = new THREE.Vector3(), elle = () => jeu.services.trafic?.vehicules.find(v => v.nom.startsWith(NOM))
    // elle s'arrête au plus près de sa file, jamais à plus de 40 m de la borne : arrêtée là, elle sert
    const arrivee = () => { const v = appel && elle(); return !!v && v.vitesse < 0.3 && Math.hypot(v.pos.x - appel!.x, v.pos.z - appel!.z) < 42 }
    const poser = () => {
      vus = jeu.monde.poses; n = jeu.monde.poses.length
      for (const r of retraits) r()
      retraits = []
      for (const o of jeu.monde.poses) {
        if (!/^poste_(commun|mathurine)$/.test(o.p.p) || Math.abs(o.p.y) > 1) continue
        // le timbre est sur le flanc, à l'écart de la lance : on vise l'un ou l'autre
        const pos = new THREE.Vector3(...point(o.m, [0.85, 0, 0.55]))
        retraits.push(I.ajouter({ action: 'porteuse', nom: `Frapper le timbre : la porteuse · ${String(DEPLACEMENT).replace('.', ',')} th`, pos, rayon: 1.3, info: { x: o.p.x, z: o.p.z }, actif: () => !appel && corps.vapeur < 0.6 && !!jeu.services.trafic?.appeler }))
      }
      retraits.push(I.ajouter({ action: 'kilo', nom: `Acheter un kilo à la porteuse · ${PRIX.injection} th`, pos: ici, rayon: 3, actif: () => arrivee() && corps.vapeur < 0.8 }))
    }
    jeu.bus.sur('agir', c => {
      if (c.action === 'porteuse' && !appel) {
        const x = c.info.x as number, z = c.info.z as number
        if (!jeu.services.trafic?.appeler?.(NOM, new THREE.Vector3(x, 0, z))) return avis('Timbre muet. La porteuse ne passe pas ici.')
        corps.payer(DEPLACEMENT, 'déplacement de la porteuse'); appel = { x, z, t: 0 }; avis('Timbre frappé. La porteuse vient sur la chaussée.')
      } else if (c.action === 'kilo' && arrivee()) {
        if (!corps.payer(PRIX.injection, 'kilo à la porteuse')) return avis('Elle ne sert pas un livret plein.')
        // déjà payé : la lance ne l'inscrit pas deux fois
        corps.recharger(1, 'collier'); jeu.services.son?.jouer('jet_vapeur_bref', jeu.joueur.pos, 0.6); avis('Un kilo servi. 1 th.'); appel = null
      }
    })
    return {
      nom: 'porteuse',
      avancer(dt: number) {
        if (jeu.monde.poses !== vus || jeu.monde.poses.length !== n) poser()
        if (!appel) return
        const v = elle(); if (v) ici.set(v.pos.x, jeu.joueur.pos.y, v.pos.z)
        if (!appel.dit && arrivee()) {
          appel.dit = true
          const dx = ici.x - jeu.joueur.pos.x, dz = ici.z - jeu.joueur.pos.z
          avis(`La porteuse attend à ${Math.round(Math.hypot(dx, dz))} m, ${Math.abs(dx) > Math.abs(dz) ? dx > 0 ? 'est' : 'ouest' : dz > 0 ? 'sud' : 'nord'}.`)
        }
        if ((appel.t += dt) > PATIENCE) appel = null
      },
    }
  },
} satisfies Definition
