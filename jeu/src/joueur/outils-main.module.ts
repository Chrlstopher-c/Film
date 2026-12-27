// Ce que le 0417 tient quand il travaille : la pelle à la porte du foyer, la burette quand il boit.
// La pelle et la burette sont les vraies pièces ; sans leur .bin, la main reste vide.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import type { Exemplaire } from '../rendu/lots'
import { creerCharge, creerPrise, vraie } from '../monde/pieces-outils'

export type Outil = '' | 'pelle_charbon' | 'burette'
export interface OutilsMain { /** un autre module met un outil dans la main, '' pour le reprendre */ tenir(o: Outil): void; readonly tenu: Outil }
/** ce que les actions du joueur (services.interactions.occupe) mettent en main */
const PAR_ACTION: Record<string, Outil> = { pelle: 'pelle_charbon', boire: 'burette' }

export default {
  nom: 'outils-main',
  // après les gestes et le corps : la main est à sa place de l'image
  ordre: 85,
  async installer(jeu: Jeu) {
    const S = jeu.services as typeof jeu.services & { outilsMain?: OutilsMain }
    const J = jeu.joueur, ex = new Map<Outil, Exemplaire>()
    for (const o of ['pelle_charbon', 'burette'] as const) {
      const p = await vraie(jeu.monde, o); if (!p) continue
      const e = jeu.magasin.lot(p).ajouter(); e.fixe = false; e.visible = false; ex.set(o, e)
    }
    const tas = await vraie(jeu.monde, 'tas_charbon'), houille = tas ? jeu.magasin.lot(tas).ajouter() : null, charger = creerCharge()
    if (houille) { houille.fixe = false; houille.visible = false }
    let demande: Outil = '', tenu: Outil = ''
    const service: OutilsMain = { tenir(o) { demande = o }, get tenu() { return tenu } }
    S.outilsMain = service
    const prendre = creerPrise(), H = new THREE.Matrix4()
    return {
      nom: 'outils-main',
      avancer() {
        const occupe = (S.interactions as { occupe?: string | null } | undefined)?.occupe
        tenu = demande || (occupe ? PAR_ACTION[occupe] ?? '' : '')
        const m = J.ex.m; H.set(m[0], m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], m[9], m[10], m[11], 0, 0, 0, 1)
        // un corps qui a sa burette à la ceinture et le geste pour la boire n'en reçoit pas une seconde
        const sienne = J.ex.lot.piece.os.some(o => o.nom === 'burette') && J.ex.lot.piece.clips.some(c => c.nom === 'boire')
        for (const [o, e] of ex) e.visible = o === tenu && !(o === 'burette' && sienne) && J.ex.visible && prendre(e, J.ex, H, 'droite', o === 'pelle_charbon')
        const pelle = ex.get('pelle_charbon'); if (houille && pelle) charger(houille, pelle, J.ex)
      },
      fermer() { for (const e of ex.values()) e.lot.retirer(e); houille?.lot.retirer(houille); if (S.outilsMain === service) delete S.outilsMain },
    }
  },
} satisfies Definition
