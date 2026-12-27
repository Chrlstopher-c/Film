// Interface : jauges, dette, dialogues, documents, menus, tactile. Installee avant les autres modules.
import type { Jeu } from '../noyau/jeu'
import { Interface } from './ihm'

export default {
  nom: 'ihm', ordre: 5,
  installer(jeu: Jeu) {
    const i = new Interface(jeu); jeu.services.ihm = i
    return { nom: 'ihm', avancer: (dt: number) => i.avancer(dt), fermer: () => i.fermer() }
  },
}
