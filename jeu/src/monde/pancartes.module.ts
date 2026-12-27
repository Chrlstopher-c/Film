// Module pancartes : compose l'atlas, visse les plaques des pieces et habille le quartier selon pancartes-du-quartier.json.
import * as THREE from 'three'
import type { Jeu, Module } from '../noyau/jeu'
import type { Ancre } from '../rendu/piece'
import type { Exemplaire } from '../rendu/lots'
import type { DefPanneau } from './panneaux.ts'
import { LOINTAINS } from './plan.ts'
import { Affichage, asseoir, composerAtlas, type Demande, type Occupe, type Vignette, type V3 } from './pancartes.ts'
import communs from '../../donnees/panneaux.json'
import quartier from '../../donnees/pancartes-du-quartier.json'

interface Emplacement { id: string; mur: string; a: number; y: number; l?: number; cadre?: boolean }
const PORTEURS = new Set(['cadre_affiche', 'plaque_rue'])
type AncrePanneau = Ancre & { id: string; largeur: number }

async function installer(jeu: Jeu): Promise<Module> {
  const t0 = performance.now(), leger = jeu.r.qualite === 'legere', monde = jeu.monde, murs = quartier.murs as unknown as Record<string, [string, number, number]>
  const defs = [...communs.panneaux, ...quartier.panneaux] as unknown as DefPanneau[], places = quartier.emplacements as Emplacement[]
  // un meme reverbere pose quarante fois ne repete pas la meme affiche
  const variantes = structuredClone(quartier.variantes) as Record<string, Record<string, string[]>>, rang = new Map<string, number>()
  // chaque lampe porte son numero : la meme plaque d'identite ne se repete pas d'un mat au suivant
  const lampe = defs.find(d => d.id === 'prop_lampe')
  if (lampe) {
    const numeros = Array.from({ length: quartier.lampes }, (_, i) => ({ ...lampe, id: `qtm_lampe_${61 + i}`, lignes: lampe.lignes.map((l, j) => j === 1 ? { ...l, texte: `4-${61 + i}` } : l) }))
    defs.push(...numeros); for (const piece of ['reverbere', 'lanterne_murale']) (variantes[piece] ??= {}).prop_lampe = numeros.map(d => d.id)
  }
  const utiles = new Set<string>([...places.map(e => e.id), ...quartier.reserve, ...monde.pancartes.map(p => p.id), ...Object.values(variantes).flatMap(o => Object.values(o).flat())])
  for (const p of monde.pieces.values()) for (const a of p.ancres) if (a.genre === 'panneau') utiles.add((a as AncrePanneau).id)
  const atlas = await composerAtlas(defs, utiles, { leger, densite: leger ? .7 : jeu.r.qualite === 'haute' || jeu.r.qualite === 'ultra' ? .8 : .72, anisotropie: leger ? 2 : Math.min(8, jeu.moteur.rendu.capabilities.getMaxAnisotropy()), polices: jeu.r.base + 'polices/' })
  const tAtlas = performance.now() - t0, aff = new Affichage(jeu.moteur.opaques, jeu.moteur.u, atlas, leger)

  // un cadre ou une platine du plan recoit le texte prevu a cet endroit
  const impose = new Map<Exemplaire, string>(), pris = new Set<Emplacement>()
  const centre = (e: Emplacement): { c: V3; n: V3; d: V3 } => { const [axe, p, s] = murs[e.mur], n: V3 = axe === 'x' ? [s, 0, 0] : [0, 0, s]; return { c: axe === 'x' ? [p, e.y, e.a] : [e.a, e.y, p], n, d: [n[2], 0, -n[0]] } }
  for (const e of places) {
    if (!e.cadre) continue
    const { c } = centre(e), pose = monde.poses.find(o => PORTEURS.has(o.p.p) && Math.hypot(o.p.x - c[0], o.p.z - c[2]) < 1.3 && Math.abs(o.p.y - c[1]) < 2.2 && !impose.has(o.ex) && o.piece.ancres.some(a => a.genre === 'panneau'))
    if (pose) { impose.set(pose.ex, e.id); pris.add(e) }
  }

  // plaques portees par les pieces : celles du plan et celles que d'autres modules mettent en route
  const vus = new WeakSet<Exemplaire>(), inconnus = new Set<string>(), z = new THREE.Vector3()
  // le texte affiche est celui qu'on lit en grand : l'ancre visee par le joueur porte le meme identifiant
  const dire = (ex: Exemplaire, avant: string, apres: string) => { const a = monde.pancartes.find(p => p.pose.ex === ex && p.id === avant); if (a) a.id = apres }
  let nPoses = -1
  const releverPortees = () => {
    // ce qui n'est pas une pose fixe peut bouger : ces plaques ont leur propre appel de dessin
    let fixes: Set<Exemplaire> | null = null; nPoses = monde.poses.length
    for (const lot of jeu.magasin.lots.values()) {
      let ancres: AncrePanneau[] | null = null
      for (const ex of lot.ex) {
        if (vus.has(ex)) continue
        vus.add(ex); ancres ??= lot.piece.ancres.filter(a => a.genre === 'panneau') as AncrePanneau[]
        if (ancres.length && !fixes) { fixes = new Set(); for (const o of monde.poses) if (o.fixe) fixes.add(o.ex) }
        for (const a of ancres) {
          const choix = variantes[lot.piece.nom]?.[a.id], k = rang.get(lot.piece.nom + a.id) ?? 0; if (choix) rang.set(lot.piece.nom + a.id, k + 1)
          const prevu = atlas.vignettes.get(a.id), v: Vignette | undefined = atlas.vignettes.get(impose.get(ex) ?? choix?.[k % choix.length] ?? a.id); if (!v) { inconnus.add(a.id); continue }
          // un texte de remplacement tient dans le cadre prevu par la piece
          let l = +a.largeur * ex.echelle; if (prevu && v !== prevu) l = Math.min(l, l * prevu.hauteur / prevu.largeur * v.largeur / v.hauteur)
          const p = aff.poser(v, z.set(0, 0, 0), new THREE.Vector3(0, 0, 1), new THREE.Vector3(1, 0, 0), l, undefined, { ex, mobile: !fixes!.has(ex) || a.os > 0, pos: a.pos, dir: a.dir, droite: a.droite, os: a.os, cle: new Float32Array(13).fill(NaN), visible: false })
          p.graine = (ex.graine + p.graine) % 1
          if (v.id !== a.id) dire(ex, a.id, v.id)
        }
      }
    }
    aff.suivre()
  }
  releverPortees()

  // habillage du quartier : chaque demande est posee sur la geometrie reelle, ou ecartee
  const choix = places.filter(e => !pris.has(e) && atlas.vignettes.has(e.id)), demandes: Demande[] = choix.map(e => { const v = atlas.vignettes.get(e.id)!, l = e.l ?? v.largeur; return { ...centre(e), l, h: l * v.hauteur / v.largeur, peint: v.peint, cadre: !!e.cadre, fixe: v.def.categorie === 'plaque_rue' } })
  const solides = monde.poses.filter(o => o.fixe && !LOINTAINS.has(o.p.p) && !o.p.p.startsWith('sol_')).map(o => ({ piece: o.piece, m: o.ex.m }))
  const occupes: Occupe[] = aff.plaques.map(p => ({ c: p.dos.toArray() as V3, n: p.n.toArray() as V3, l: p.l, h: p.h }))
  const assises = asseoir(solides, demandes, occupes, leger ? .2 : .1), ecartees: string[] = [], deplacees: string[] = []
  assises.forEach((r, i) => {
    const q = demandes[i], e = choix[i]; if (!r) { ecartees.push(`${e.id}@${e.mur}:${e.a}`); return }
    if (Math.hypot(r.du, r.dv) > .05) deplacees.push(`${e.id}@${e.mur}:${e.a}(${r.du},${r.dv})`)
    const w = r.w + (q.peint ? .005 : .001), n = new THREE.Vector3(...q.n), d = new THREE.Vector3(...q.d)
    aff.poser(atlas.vignettes.get(e.id)!, new THREE.Vector3(...q.c).addScaledVector(d, r.du).addScaledVector(n, w).setY(q.c[1] + r.dv), n, d, q.l * (r.k ?? 1), r.cellules)
  })
  aff.obstacle = (p, d, max) => monde.collisions.rayon(p, d, max)?.distance ?? null
  jeu.services.pancartes = aff
  ;(jeu.services.sauvables ??= {}).pancartes = { etat: () => aff.etat(), reprendre: e => aff.reprendre(e) }
  const bilan = { textes: atlas.vignettes.size, pages: atlas.pages, taille: atlas.taille, plaques: aff.plaques.length, portees: occupes.length, imposees: impose.size, ecartees, deplacees, inconnus: [...inconnus], msAtlas: Math.round(tAtlas), msTotal: Math.round(performance.now() - t0) }
  ;(aff as any).bilan = bilan

  let attente = 0
  return { nom: 'pancartes', avancer(dt) { attente += dt; if (attente > .5 || monde.poses.length !== nPoses) { attente = 0; releverPortees() } else aff.suivre() } }
}

export default { nom: 'pancartes', ordre: 20, installer }
