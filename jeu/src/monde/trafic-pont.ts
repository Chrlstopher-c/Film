// Le pont levant vu par le jeu : joue le cycle « ouvre », tourne les collisions du tablier avec lui, arrete au seuil ce qui marche, sonne.
// La manoeuvre elle-meme est dans trafic.ts (Pont) : la peniche paie 2 th par traversee pour la chaine (VIL-TRANS-CANAL) et le pont lui cede.
import type { Jeu } from '../noyau/jeu'
import { PONT, surTablier, type EtatPont, type Reseau } from './trafic'

/** les collisions ne sont recalees que par quarts de course : l'arbre entier du quartier se reajuste a chaque fois */
const CRANS = 4, ANGLE = 60 * Math.PI / 180, lisse = (u: number) => u * u * (3 - 2 * u)

export function installerPont(jeu: Jeu, R: Reseau): (dt: number) => void {
  const pose = jeu.monde.poses.find(o => o.p.p === 'pont_canal'), clip = pose?.piece.clips.find(c => c.nom === 'ouvre'), os = pose?.piece.os.find(o => o.nom === 'tablier')
  if (!pose || !clip || !os) return () => { }
  // le cycle n'avance plus tout seul avec le monde : c'est la manoeuvre qui le tient (piece posee a lacet nul)
  const ex = pose.ex; ex.jouer('ouvre', 0); ex.cadence = 0; ex.poids = 0
  const yc = pose.p.y + os.pos[1], zc = pose.p.z + os.pos[2]
  // les triangles fixes du tablier, butees comprises, releves une fois dans l'arbre des collisions
  const bvh = jeu.monde.collisions.bvh, P = bvh.geometry.getAttribute('position').array as Float32Array, sommets: number[] = []
  const dedans = (i: number) => Math.abs(P[i] - pose.p.x) < 6.45 && P[i + 1] > pose.p.y - .5 && P[i + 1] < pose.p.y + 1.25 && P[i + 2] > pose.p.z + 7.15 && P[i + 2] < pose.p.z + 16.25
  for (let t = 0; t + 8 < P.length; t += 9) if (dedans(t) && dedans(t + 3) && dedans(t + 6)) sommets.push(t, t + 3, t + 6)
  const bas = Float32Array.from(sommets.flatMap(i => [P[i + 1], P[i + 2]]))
  let cran = 0
  function caler(c: number) {
    cran = c; const a = ANGLE * c / CRANS, co = Math.cos(a), si = Math.sin(a)
    for (let k = 0; k < sommets.length; k++) { const i = sommets[k], y = bas[k * 2] - yc, z = bas[k * 2 + 1] - zc; P[i + 1] = yc + y * co + z * si; P[i + 2] = zc - y * si + z * co }
    bvh.refit()
  }
  const son = (nom: string, v = 1) => jeu.services.son?.jouer(nom, { x: pose.p.x, y: 2, z: PONT.seuil } as never, v)
  const coups: number[] = []
  const pres = () => { const J = jeu.joueur; return !!J && Math.hypot(J.pos.x, J.pos.z - PONT.seuil) < 30 }
  R.pont.signal = (e: EtatPont) => {
    if (e === 'annonce') {
      coups.push(0, .6, 1.2)
      if (pres()) { const J = jeu.joueur.pos; jeu.bus.dire('avis', surTablier(J.x, J.y, J.z) ? { texte: 'Sortez du tablier : la péniche attend.', genre: 'danger' } : { texte: 'Péniche à 2 th : pont levé, attendez.', genre: 'info' }) }
    } else if (e === 'monte' || e === 'descend') son('verin_course', .9)
    else son('choc_tole', .7)
  }
  // la ligne des feux, pour la foule : des corps fixes que les habitants contournent tant que le pont n'est pas baisse
  const barrage = Array.from({ length: 15 }, (_, i) => ({ x: pose.p.x + i - 7, y: 0, z: PONT.seuil, r: .95 }))
  let pose0 = false, avant = jeu.joueur?.pos.z ?? 0
  return dt => {
    const F = jeu.services.foule as unknown as { acteurs: { pos: { x: number; y: number; z: number }; cache?: boolean }[]; obstacles?: { x: number; y: number; z: number; r: number }[] } | undefined
    let autre = false
    if (F) {
      for (const a of F.acteurs) if (!a.cache && surTablier(a.pos.x, a.pos.y, a.pos.z)) { autre = true; break }
      if (F.obstacles && R.pont.ferme !== pose0) { pose0 = R.pont.ferme; if (pose0) F.obstacles.push(...barrage); else for (const o of barrage) { const i = F.obstacles.indexOf(o); if (i >= 0) F.obstacles.splice(i, 1) } }
    }
    R.pont.autre = autre
    // le joueur ne s'engage plus ; celui qui est deja dessus reste libre d'en sortir
    const J = jeu.joueur
    if (J) {
      if (R.pont.ferme && avant <= PONT.seuil + .05 && J.pos.z > PONT.seuil && J.pos.z - avant < 1 && Math.abs(J.pos.x - pose.p.x) < PONT.demi && J.pos.y > -1.2) J.pos.z = PONT.seuil
      avant = J.pos.z
    }
    ex.ta = Math.min(R.pont.h, clip.duree - 1e-3)
    // vers le haut le cran suivant des que le tablier bouge ; vers le bas seulement une fois redescendu d'autant
    const veut = Math.ceil(lisse(R.pont.h / PONT.levee) * CRANS - 1e-6)
    if (veut !== cran) caler(veut)
    for (let i = coups.length - 1; i >= 0; i--) if ((coups[i] -= dt) <= 0) { coups.splice(i, 1); son('cloche_tram') }
  }
}
