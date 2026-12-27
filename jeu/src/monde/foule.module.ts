// Module « foule » : cree la simulation, l'accorde avec l'heure du monde et donne un corps a ce qui s'y passe.
import type { Jeu } from '../noyau/jeu'
import type { Definition } from '../noyau/modules'
import { plan } from './chargeur'
import { Vie, type Quartier } from '../vie/index.ts'
import { FouleVivante } from './foule.ts'
import { Menuaille } from './foule-menuaille.ts'
import { doublure, EN_PLUS } from './foule-doublures.ts'

const GRAINE = 417
/** duree de simulation jouee avant l'ouverture, pour que les rues soient deja pleines (h) */
const AVANCE = 1.5

/** une piece pas encore fabriquee recoit sa doublure ; elle reste signalee absente */
function doubler(jeu: Jeu, noms: string[]) {
  for (const nom of noms) {
    // une silhouette sans fiche a soi : la foule la charge sous son nom
    if (!jeu.monde.pieces.has(nom)) jeu.monde.absentes.push(nom)
    if (!jeu.monde.absentes.includes(nom)) continue
    // deja posee dans le decor : on ne change pas la piece sous ses pieds
    const lot = jeu.magasin.lots.get(nom)
    if (lot?.ex.length) continue
    const p = doublure(nom)
    if (!p) continue
    lot?.liberer(); jeu.magasin.lots.delete(nom); jeu.monde.pieces.set(nom, p)
  }
}

export default {
  nom: 'foule', ordre: 20,
  async installer(jeu: Jeu) {
    const pieces = Object.entries(plan.gabarits).filter(([n, g]) => n !== 'anselme' && (g.genre === 'creature' || g.genre === 'menuaille')).map(([n]) => n)
    await Promise.all([...pieces, 'balayeuse'].map(n => jeu.monde.piece(n)))
    doubler(jeu, [...pieces, 'balayeuse', ...EN_PLUS])
    const h0 = jeu.jour.heure, allure = jeu.allure || 30
    const vie = new Vie(GRAINE, plan.vie as Quartier, { heureDepart: (h0 - AVANCE + 24) % 24, dureeJour: 86400 / allure })
    vie.avancer(AVANCE * 3600 / allure)
    const poser = (h: number) => { const v = vie.horloge; v.t = Math.round((v.t - h * 3600) / 86400) * 86400 + h * 3600 }
    poser(h0)
    vie.evenements.length = 0
    const foule = new FouleVivante(jeu, vie), betes = new Menuaille(jeu, foule)
    let heure = h0

    /** met la simulation a l'heure demandee : en la jouant, ou en la reculant de moins de deux heures */
    const caler = (voulue: number) => {
      const v = vie.horloge, cible = ((voulue % 24) + 24) % 24, delta = (cible - v.heure + 24) % 24
      heure = jeu.jour.heure = cible
      if (delta < 1e-5 || delta > 24 - 1e-5) return
      if (delta >= 22) {
        v.t -= (24 - delta) * 3600
        if (v.t < 0) v.t += 86400
        for (const h of vie.habitants) { if (h.tMaj < 1e14) h.tMaj = Math.min(h.tMaj, v.t); h.tActivite = Math.min(h.tActivite, v.t) }
      } else vie.avancer(delta * 3600 / v.echelle)
      poser(cible)
      vie.evenements.length = 0
      if (delta > .15 && delta < 22) foule.replacer()
    }
    foule.caler = caler
    jeu.services.vie = vie
    jeu.services.foule = foule
    foule.tenirPostes()
    // la sauvegarde du recit emporte la simulation entiere : reserves, livrets, files, vannes
    ;(jeu.services.sauvables ??= {}).foule = {
      etat: () => ({ v: 1, vie: vie.sauver() }),
      reprendre(e: any) {
        if (e?.v !== 1) return
        vie.charger(e.vie)
        heure = jeu.jour.heure = vie.horloge.heure
        foule.replacer()
      },
    }
    // chacun est a sa place des la premiere image
    foule.avancer(0)

    return {
      nom: 'foule',
      avancer(dt: number) {
        const v = vie.horloge
        if (jeu.allure > 0) v.dureeJour = 86400 / jeu.allure
        const du = jeu.minuterie ? dt * jeu.allure / 3600 : 0
        // un autre module a change l'heure : la simulation la rejoint
        let ecart = (jeu.jour.heure - heure - du) % 24
        ecart -= 24 * Math.round(ecart / 24)
        if (Math.abs(ecart) > .002) caler(jeu.jour.heure - du)
        const t0 = v.t
        vie.avancer(dt)
        // horloge arretee : la vie continue, seule l'heure ne tourne pas
        if (!jeu.minuterie && v.t !== t0) {
          const d = v.t - t0
          v.t = t0
          for (const h of vie.habitants) { h.tMaj -= d; h.tActivite -= d }
          for (let i = vie.evenements.length - 1; i >= 0; i--) if (/^(heure|jour|sirene|purges|criee|pause_eau|tour_mort|porte)$/.test(vie.evenements[i].type)) vie.evenements.splice(i, 1)
        }
        heure = jeu.jour.heure = v.heure
        foule.avancer(dt)
        betes.avancer(dt)
      },
      fermer() { foule.retablir(); delete jeu.services.sauvables?.foule },
    }
  },
} satisfies Definition
