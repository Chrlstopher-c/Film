// Branche les particules sur le jeu : service « particules ».
import type { Definition } from '../noyau/modules'
import { SystemeParticules } from './particules'
const module: Definition = {
  nom: 'particules', ordre: 40,
  installer(jeu) {
    const p = new SystemeParticules(jeu); jeu.services.particules = p
    // le temps qu'il fait (cendre, neige, rien) survit a la sauvegarde
    ;(jeu.services.sauvables ??= {}).particules = {
      etat: () => ({ chute: p.chute, densite: p.densite }),
      reprendre: (e: any) => { if (e?.chute === 'cendre' || e?.chute === 'neige' || e?.chute === 'rien') p.chute = e.chute; if (Number.isFinite(e?.densite)) p.densite = e.densite }
    }
    return { nom: 'particules', avancer: dt => p.avancer(dt) }
  }
}
export default module
