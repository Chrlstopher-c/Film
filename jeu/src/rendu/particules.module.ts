// Branche les particules sur le jeu : service « particules ».
import type { Definition } from '../noyau/modules'
import { SystemeParticules } from './particules'
const module: Definition = {
  nom: 'particules', ordre: 40,
  installer(jeu) {
    const p = new SystemeParticules(jeu); jeu.services.particules = p
    return { nom: 'particules', avancer: dt => p.avancer(dt) }
  }
}
export default module
