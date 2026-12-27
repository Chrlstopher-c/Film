// Le récit : branche le moteur sur le jeu. Tout service absent est contourné.
import * as THREE from 'three'
import type { Jeu } from '../noyau/jeu'
import type { Acteur, Recit as ServiceRecit } from '../noyau/services'
import scenario from '../../donnees/recit.json' with { type: 'json' }
import textes from '../../donnees/dialogues.json' with { type: 'json' }
import { Recit } from './moteur.ts'
import type { OutilsMain } from '../joueur/outils-main.module.ts'
import type { ActeurVoulu, CibleRecit, Hote, P3, Scenario, Textes } from './types.ts'

// la clé de l'interface : « recommencer » l'efface pour tout le monde
const SAUVE = 'hautfourneau.sauvegarde'
/** voix qui ne sortent pas d'un acteur placé par le récit */
const FIXES: Record<string, string> = { mathurine: 'poste', magasin: 'magasin', guichet: 'guichet', porte: 'porte_avis', forge: 'forge' }

export interface ServiceRecitEtendu extends ServiceRecit { chapitres: { id: string; titre: string }[]; chaleur: number; /** tenu par le récit : dette sans module du corps, avoir au Magasin */ compte: { dette: number; avoir: number }; allerA(etape: string, drapeaux?: Record<string, number | string | boolean>): void; nouveau(): void; passer(): void; moteur: Recit }

export default {
  nom: 'recit', ordre: 80,
  installer(jeu: Jeu) {
    const sc = scenario as unknown as Scenario, tx = textes as unknown as Textes, V = (p: P3) => new THREE.Vector3(p[0], p[1], p[2])
    let cibles: CibleRecit[] = [], retraits: (() => void)[] = [], posees = false, invite = '', gesteT = 0, base: [number, number] | null = null, lancee = false
    const acteurs = new Map<string, { a: Acteur; cle: string; prete: boolean }>(); let voulus = new Map<string, ActeurVoulu>(), aPlacer = false

    // Secours d'affichage tant que l'interface n'est pas là : objectif, réplique, invite.
    const cases: Record<string, HTMLElement> = {}; let finTexte = 0
    const montrer = (quoi: 'objectif' | 'parole' | 'invite', t: string) => {
      if (jeu.services.ihm || jeu.r.auto || typeof document === 'undefined') return
      let d = cases[quoi]
      if (!d) { d = cases[quoi] = document.createElement('div'); d.style.cssText = `position:fixed;z-index:5;pointer-events:none;color:#e9dcc4;font:16px/1.35 Georgia,serif;text-shadow:0 1px 3px #000;max-width:80vw;${quoi === 'objectif' ? 'left:16px;top:14px' : quoi === 'parole' ? 'left:50%;bottom:9vh;transform:translateX(-50%);text-align:center' : 'left:50%;bottom:4vh;transform:translateX(-50%)'}`; document.body.appendChild(d) }
      d.textContent = t
    }
    const dire = (t: string, s: number) => { montrer('parole', t); finTexte = s }

    const acteurDe = (qui: string) => acteurs.get(qui)?.a ?? [...acteurs].find(([id]) => id.startsWith(qui))?.[1].a
    const congedier = (id: string) => { const x = acteurs.get(id)!; if (x.prete) x.a.regarder(null); else jeu.services.foule?.retirer(x.a); acteurs.delete(id) }
    const placerActeurs = () => {
      const f = jeu.services.foule; if (!f || jeu.services.sequences?.enCours) return; aPlacer = false
      for (const [id, x] of acteurs) { const v = voulus.get(id); if (!v || x.cle !== v.piece + v.pos.join()) congedier(id) }
      for (const [id, v] of voulus) {
        if (acteurs.has(id)) continue
        try {
          // la tenancière est déjà à son comptoir : on ne la double pas
          const la = v.piece === 'eulalie' ? f.proche(V(v.pos), 8).find(a => (a as unknown as { piece?: string }).piece === 'eulalie') : undefined
          acteurs.set(id, { a: la ?? f.creer(v.piece, tx.qui[id.split('_')[0]]?.nom ?? id, V(v.pos), v.cap * Math.PI / 180), cle: v.piece + v.pos.join(), prete: !!la })
        } catch (e) { console.warn('récit : acteur', id, e) }
      }
    }
    const poserCibles = () => {
      for (const r of retraits) r(); retraits = []; const I = jeu.services.interactions; posees = !!I; if (!I) return
      for (const c of cibles) retraits.push(I.ajouter({ action: c.action, nom: c.nom, pos: V(c.pos), rayon: c.rayon, info: { recit: c.id }, actif: c.actif }))
    }
    /** les portes de chauffe des façades 3 et 4, si la pièce sait s'ouvrir */
    const porteDe = (lieu: string) => jeu.monde.poses.find(p => p.p.p === 'chaudiere' && p.p.o?.rang === (lieu === 'facade4' ? 4 : 3))

    /** l'état lu et pas encore repris : on le garde, il ne doit pas se perdre à la sauvegarde suivante */
    let enAttente: Record<string, unknown> = {}
    const autresEtat = () => {
      const o: Record<string, unknown> = { ...enAttente }
      for (const [nom, s] of Object.entries(jeu.services.sauvables ?? {})) try { const e = s.etat(); if (e !== undefined) o[nom] = e } catch (x) { console.warn('récit : état de', nom, x) }
      return Object.keys(o).length ? o : undefined
    }
    const autresReprendre = (o: Record<string, unknown>) => { enAttente = { ...o }; rendreAutres() }
    const rendreAutres = () => {
      for (const nom in enAttente) { const s = jeu.services.sauvables?.[nom]; if (!s) continue; const e = enAttente[nom]; delete enAttente[nom]; try { s.reprendre(e) } catch (x) { console.warn('récit : reprise de', nom, x) } }
    }

    // relu à chaque image, sans rien allouer
    const ici: P3 = [0, 0, 0]
    const hote: Hote = {
      pos: () => { const p = jeu.joueur.pos; ici[0] = p.x; ici[1] = p.y; ici[2] = p.z; return ici }, cap: () => (jeu.joueur.cap ?? 0) * 180 / Math.PI, vitesse: () => jeu.joueur.vitesse, heure: () => jeu.jour.heure,
      corps: () => jeu.services.corps ?? null,
      parole(qui, nom, voix, texte, duree) {
        const a = acteurDe(qui), f = FIXES[qui], p = a?.pos ?? (f ? V(sc.lieux[f].pos as P3).setY(1.6) : undefined)
        a?.regarder(jeu.joueur.pos)
        // une réplique du récit s'entend toujours : la position n'est donnée que de près
        jeu.bus.dire('parole', { qui: nom, texte, voix, recit: true, ...(p && p.distanceTo(jeu.joueur.pos) < 20 ? { pos: { x: p.x, y: p.y, z: p.z } } : {}), duree }); dire(`${nom} : ${texte}`, duree)
      },
      legende(texte, duree) { if (jeu.services.ihm) jeu.services.ihm.soustitre('', texte, duree); else { jeu.bus.dire('avis', { texte }); dire(texte, duree) } },
      vrais: () => !!jeu.services.interactions,
      occupe: () => !!(jeu.services.interactions as unknown as { occupe?: string | null } | undefined)?.occupe,
      poserPelle: () => (jeu.services.interactions as unknown as { annuler?: () => void } | undefined)?.annuler?.(),
      corpsEtat: () => jeu.services.corps?.etat?.(),
      corpsReprendre: o => jeu.services.corps?.reprendre?.(o),
      autresEtat, autresReprendre,
      avis(texte, genre) { jeu.bus.dire('avis', { texte, genre }); if (genre !== 'dette' && genre !== 'gain') dire(texte, Math.min(7, 2 + texte.length * .05)) },
      dette: (montant, motif, solde) => jeu.bus.dire('dette', { montant, motif, solde }),
      objectif(o) { jeu.bus.dire('objectif', o); montrer('objectif', o ? `${o.titre} : ${o.texte}` : '') },
      lire: (titre, lignes, pied) => jeu.services.ihm?.lire(titre, lignes, pied) ?? null,
      choix: (titre, options) => jeu.services.ihm?.choix(titre, options) ?? null,
      sequence: id => jeu.services.sequences?.jouer(id) ?? null,
      carton: (titre, sous) => jeu.services.ihm?.carton(titre, sous, 3.5) ?? null,
      fondu: (v, s) => jeu.services.ihm?.fondu(v, s) ?? null,
      son: (nom, p) => jeu.services.son?.jouer(nom, p ? V(p).setY(p[1] + 1) : null, 1),
      porte(lieu, ouverte, p) {
        const o = porteDe(lieu), clip = o?.piece.clips.find(c => c.nom.includes(ouverte ? 'ouvr' : 'ferm') || c.nom === 'porte'); if (o && clip) o.ex.jouer(clip.nom, .2)
        const s = jeu.services; s.son?.jouer(ouverte ? 'porte_fonte' : 'porte_fonte_claque', V(p).setY(1.3), ouverte ? .8 : .5); if (ouverte) s.particules?.bouffee(new THREE.Vector3(p[0] - 1.8, 1.2, p[2]), 'etincelles', 1, new THREE.Vector3(1, .4, 0))
      },
      geste(nom) {
        // « lancer » : une pelletée au foyer, la pelle dans la main le temps du geste
        if (nom === 'lancer') { (jeu.services as { outilsMain?: OutilsMain }).outilsMain?.tenir('pelle_charbon'); gesteT = .9; return }
        if (jeu.joueur.ex.lot.piece.clips.some(c => c.nom === nom)) { jeu.joueur.geste = nom; gesteT = .9 }
      },
      fixerHeure: h => { jeu.jour.heure = h },
      ellipse() { const fait = (jeu.services.corps as { ellipse?(): string } | undefined)?.ellipse?.(); if (fait) jeu.bus.dire('avis', { texte: fait, genre: 'info' }) },
      coupure(oui) { jeu.jour.courant = oui ? 0 : 1; jeu.bus.dire('coupure', { rue: 0, ouverte: !oui }) },
      purge: v => { jeu.jour.purge = v },
      allure(v) { const j = jeu.joueur; base ??= [j.marche, j.course]; j.marche = base[0] * v; j.course = v < 1 ? base[0] * v : base[1] },
      teleporter([x, y, z], cap) { const r = cap * Math.PI / 180; jeu.joueur.aller(x, y, z, r); jeu.joueur.lacet = r },
      cibles(L) { cibles = L; poserCibles() },
      acteurs(m) { voulus = m; aPlacer = true; placerActeurs() },
      sauver(s) { if (!jeu.r.auto) try { localStorage.setItem(SAUVE, s) } catch { /* mode privé : pas de sauvegarde */ } },
      etape: id => jeu.bus.dire('etape', id)
    }

    const moteur = new Recit(sc, tx, hote)
    const service: ServiceRecitEtendu = {
      get etape() { return moteur.etape }, set etape(v) { moteur.allerA(v) },
      get objectif() { return moteur.objectif }, set objectif(_) { /* lecture seule */ },
      get drapeaux() { return moteur.drapeaux }, set drapeaux(_) { /* lecture seule */ },
      get chapitres() { return moteur.chapitres }, get chaleur() { return moteur.chaleur }, get compte() { return moteur.etat.compte },
      allerA: (e, d) => { lancee = true; moteur.allerA(e, d) }, sauver: () => moteur.sauver(), charger: s => { lancee = true; moteur.charger(s) },
      nouveau: () => { lancee = true; enAttente = {}; moteur.nouveau() }, passer: () => moteur.passer(), moteur
    }
    jeu.services.recit = service
    jeu.bus.sur('agir', c => { const id = c.info?.recit; if (typeof id === 'string') moteur.agir(id); else moteur.evenement(c.action, c.pos, c.info ?? {}) })
    // une séquence a ses propres figurants : les nôtres sortent du champ
    jeu.bus.sur('sequence', s => { if (s.debut) for (const id of [...acteurs.keys()]) congedier(id); else aPlacer = true })

    /** une étape « abriter » : sans pousser pour marcher, le corps se met à côté de l'autre, se penche et passe le bras derrière ; marcher le relève */
    let abri = -1
    const abriter = (dt: number) => {
      const j = jeu.joueur, qui = moteur.abri, v = qui ? voulus.get(qui) : undefined, e = jeu.entrees
      let tient = false
      if (v && Math.abs(e.avance) + Math.abs(e.cote) <= .3 && j.ex.lot.piece.clips.some(c => c.nom === 'abriter')) {
        // l'autre est à 46 cm sur sa gauche, 14 cm en avant, tous deux tournés du même côté
        const cap = v.cap * Math.PI / 180, x = v.pos[0] - .46 * Math.cos(cap) - .14 * Math.sin(cap), z = v.pos[2] + .46 * Math.sin(cap) - .14 * Math.cos(cap)
        if (Math.hypot(x - j.pos.x, z - j.pos.z) < (abri < 0 ? 1.2 : 1.5)) {
          const k = Math.min(1, dt * 4); j.pos.x += (x - j.pos.x) * k; j.pos.z += (z - j.pos.z) * k; j.cap += Math.atan2(Math.sin(cap - j.cap), Math.cos(cap - j.cap)) * k
          abri = Math.max(0, abri) + dt; j.geste = abri < 2.8 ? 'abriter' : 'abrite'; tient = true
        }
      }
      if (!tient && abri >= 0) { abri = -1; if (j.geste === 'abriter' || j.geste === 'abrite') j.geste = null }
    }

    /** sans module d'interactions : la cible la plus proche, et la touche E */
    const viser = () => {
      let m: CibleRecit | null = null, d = 1e9; const p = jeu.joueur.pos
      for (const c of cibles) { const k = Math.hypot(c.pos[0] - p.x, c.pos[2] - p.z); if (k < c.rayon && k < d && Math.abs(c.pos[1] - 1.1 - p.y) < 2 && c.actif()) { m = c; d = k } }
      const n = m?.nom ?? ''; if (n !== invite) { invite = n; jeu.services.ihm?.invite(n || null, 'E'); montrer('invite', n ? `E : ${n}` : '') }
      if (m && jeu.entrees.presse('KeyE')) moteur.agir(m.id)
    }

    return {
      nom: 'recit',
      avancer(dt: number) {
        if (dt <= 0) return
        if (!lancee && !jeu.r.auto) { lancee = true; let s: string | null = null; try { s = localStorage.getItem(SAUVE) } catch { /* rien */ } if (s) moteur.charger(s); if (!moteur.demarre) moteur.demarrer() }
        if (!moteur.demarre) return
        if (!posees && jeu.services.interactions) poserCibles()
        // un module inscrit après la reprise reçoit son état dès qu'il se présente
        for (const _ in enAttente) { rendreAutres(); break }
        if (aPlacer) placerActeurs()
        if (jeu.entrees.presse('Space', 'Enter')) moteur.passer()
        if (gesteT > 0 && (gesteT -= dt) <= 0) { jeu.joueur.geste = null; (jeu.services as { outilsMain?: OutilsMain }).outilsMain?.tenir('') }
        if (finTexte > 0 && (finTexte -= dt) <= 0) montrer('parole', '')
        moteur.avancer(dt)
        abriter(dt)
        if (!jeu.services.interactions) viser()
      }
    }
  }
}
