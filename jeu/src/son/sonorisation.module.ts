// Module « sonorisation » : service « son ». Rien ne sonne avant le premier geste du joueur.
import type { Definition } from '../noyau/modules'
import { Son } from './index'
import { Sonorisateur } from './sonorisation'

export default {
  // avant l'interface : la duree du sous-titre est fixee par la voix avant d'etre affichee
  nom: 'sonorisation', ordre: 4,
  installer(jeu) {
    const s = new Sonorisateur(jeu); jeu.services.son = s
    const fins = [jeu.bus.sur('parole', m => s.parole(m)), jeu.bus.sur('dette', m => s.dette(m)), jeu.bus.sur('sequence', m => s.sequenceDite(m))]
    const pas = (course: boolean) => s.pas(course); jeu.joueur?.surPas.push(pas)
    // sans interface, le premier clic ou la premiere touche suffit
    const geste = () => { s.demarrer().catch(e => console.warn('son absent', e)); retirer() }
    const retirer = () => { removeEventListener('pointerdown', geste, true); removeEventListener('keydown', geste, true) }
    if (!jeu.r.auto) { addEventListener('pointerdown', geste, true); addEventListener('keydown', geste, true) }
    return {
      nom: 'sonorisation',
      avancer: (dt: number) => s.avancer(dt),
      fermer() {
        for (const f of fins) f()
        retirer()
        const L = jeu.joueur?.surPas, i = L ? L.indexOf(pas) : -1; if (i >= 0) L.splice(i, 1)
        Son.arreter(); jeu.services.son = undefined
      },
    }
  },
} satisfies Definition
