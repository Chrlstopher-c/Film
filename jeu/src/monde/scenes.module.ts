// Les corps des scènes du quartier (outils/scenes.ts) : hors simulation, en moyenne et en haute seulement. Chacun a son
// poste et ses heures ; ceux qui ont un second point font la navette avec leur charge.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Acteur } from '../noyau/services'
import { plan } from './chargeur'

const NOMS: Record<string, string> = { porteur: 'Porteur', ajusteur: 'Ajusteur', reparateur: 'Réparateur', soutier: 'Soutier', chauffeur: 'Chauffeur', veilleur: 'Veilleur', coursier: 'Coursier' }
/** présent à l'heure h ; l'intervalle peut passer minuit */
export const present = (h: number[] | undefined, heure: number) => !h || (h[0] <= h[1] ? heure >= h[0] && heure < h[1] : heure >= h[0] || heure < h[1])

export default {
  nom: 'scenes', ordre: 30,
  async installer(jeu: Jeu) {
    const foule = jeu.services.foule, rang = jeu.r.qualite === 'legere' ? 0 : jeu.r.qualite === 'moyenne' ? 1 : 2
    if (!foule || !rang) return
    const corps = (plan.figurants ?? []).filter(f => f.q <= rang).map((f, i) => {
      const de = new THREE.Vector3(f.x, f.y, f.z), a = foule.creer(f.p, NOMS[f.p] ?? 'Sans numéro', de, f.cap * Math.PI / 180) as Acteur & { cache: boolean; ex: { visible: boolean }; h: unknown }
      a.jouer(f.c)
      // chacun part à un moment différent de son cycle : deux voisins ne battent pas ensemble
      ;(a.ex as any).avancer?.((i * .618 % 1) * 3)
      return { f, a, de, vers: f.va ? new THREE.Vector3(f.va[0], f.y, f.va[1]) : null, retour: false, enRoute: false, attente: (i * .37 % 1) * 4, la: true }
    })
    let tic = 0
    return {
      nom: 'scenes',
      avancer(dt: number) {
        tic -= dt
        const relever = tic <= 0; if (relever) tic = 1
        for (const c of corps) {
          if (relever) { const la = present(c.f.h, jeu.jour.heure); if (la !== c.la) { c.la = la; c.a.cache = !la; c.a.ex.visible = la } }
          if (!c.vers || !c.la || c.enRoute || (c.attente -= dt) > 0) continue
          c.enRoute = true
          void c.a.aller(c.retour ? c.de : c.vers, .8).then(() => { c.enRoute = false; c.retour = !c.retour; c.attente = 3; c.a.jouer('repos') })
        }
      },
    }
  },
} satisfies Definition
