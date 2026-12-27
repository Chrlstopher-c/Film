// Le plateau, pièce par pièce : ce qui est posé tient au sol ou au mur, ne traverse pas ses voisins, laisse les portes, les
// trottoirs et les voies libres. Chaque exception est nommée et dit pourquoi ; une exception qui ne sert plus fait échouer.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import * as THREE from 'three'
import { plan, poses, nommer, livree, estSol, estTendu, solSous, touche, chocs, dansBoite, collisions, passagesBarres, dos, enfoui, visible, voies, MURALES, type Pose } from './geo.ts'

/** compare ce que l'on trouve à ce que l'on tolère : ni défaut nouveau, ni tolérance périmée */
function seulement(trouves: string[], toleres: [RegExp, string][]) {
  assert.deepEqual(trouves.filter(t => !toleres.some(([r]) => r.test(t))), [], 'défauts nouveaux')
  assert.deepEqual(toleres.filter(([r]) => !trouves.some(t => r.test(t))).map(([r, pourquoi]) => `${r} (${pourquoi})`), [], 'tolérances périmées')
}
const bati = (o: Pose) => o.piece.genre === 'batiment'

test('rien ne flotte ni ne s’enfonce', () => {
  const R: string[] = []
  for (const o of poses) {
    if (estSol(o.nom) || estTendu(o.nom) || bati(o) || /silhouette|cheminee/.test(o.nom)) continue
    const s = solSous(o.p.x, o.p.y, o.p.z, o), bas = o.boite.min.y
    if ((Math.abs(o.p.y) < .3 || Math.abs(o.p.y - 25.2) < .3) && s && s.y - bas > .09) R.push('enfoncé ' + nommer(o))
    if ((!s || bas - s.y > .05) && !touche(o, .08)) R.push('flottant ' + nommer(o))
  }
  seulement(R, [[/flottant (peniche|filtreur)\(/, 'à l’eau']])
})

test('les pièces accrochées ont leur mur dans le dos', () => {
  const R: string[] = []
  for (const o of poses) if (MURALES.test(o.nom)) {
    const d = dos(o).filter(isFinite).sort((a, b) => a - b), m = d[d.length >> 1]
    if (d.length < 7 || Math.abs(m) > .1) R.push(`${nommer(o)} écart ${m}`)
  }
  seulement(R, [])
})

test('aucun objet ne disparaît dans un bâtiment', () => {
  const R: string[] = []
  for (const o of poses) if (!estSol(o.nom) && !estTendu(o.nom) && !MURALES.test(o.nom) && !bati(o))
    for (const b of poses) if (bati(b) && b.boite.intersectsBox(o.boite) && enfoui(o, b) > .2) R.push(`${nommer(o)} dans ${b.nom}`)
  seulement(R, [
    [/^(etal_\w+|etal_double_fond)\(.* dans halle_au_seau/, 'les étals se tiennent sous la halle'],
    [/^bras_de_forge\(.* dans loge_des_bras/, 'les bras travaillent dans la loge ouverte'],
    [/^haie_membre\(.* dans poste_de_la_haie/, 'les membres de la haie se rangent dans leur poste (volume d’attente)'],
    [/^poste_mathurine\(.* dans guichet/, 'le poste de la Mathurine est pris dans la façade du guichet'],
    [/^phalene_a_chaleur\(.* dans dynamo/, 'collée à la façade chaude'],
    [/^damase_contretemps\(.* dans soufflerie_de_laitier/, 'à son poste dans la soufflerie'],
  ])
})

test('les objets ne se traversent pas', () => {
  const petits = poses.filter(o => !estSol(o.nom) && !estTendu(o.nom) && !bati(o) && o.piece.genre !== 'structure')
  seulement(chocs(petits, petits, .12).map(c => `${c.a.nom} × ${c.b.nom}`), [
    [/^haie_membre × haie_membre$/, 'la haie est tressée'], [/^phalene_a_chaleur × phalene_a_chaleur$/, 'en essaim'],
  ])
})

test('les portes s’ouvrent', () => {
  const R: string[] = []
  for (const o of poses) for (const a of o.piece.ancres) if (a.genre === 'porte') {
    const p = new THREE.Vector3().fromArray(a.pos).applyMatrix4(o.m), d = new THREE.Vector3().fromArray(a.dir).transformDirection(o.m)
    const c = p.clone().addScaledVector(d, .75); c.y = p.y < 1.5 ? o.p.y + 1.1 : p.y
    for (const b of dansBoite(c, new THREE.Vector3(.55, .8, .5), Math.atan2(d.x, d.z), b => b !== o && !estSol(b.nom))) R.push(`porte de ${o.nom}(${+o.p.x.toFixed(1)};${+o.p.z.toFixed(1)}) : ${b.nom}`)
  }
  seulement(R, [
    [/magasin_pieces.* : pilier_quatre_pieux/, 'porte latérale à 17 cm du pilier : la pièce du Magasin est à revoir'],
    [/immeuble_a.* : greffeur/, 'les deux façades se recouvrent de 1,1 m (porte haute)'],
    [/immeuble_b\(-72;.* : immeuble_c/, 'fond de décor derrière le viaduc'],
    [/tour_tiede.* : lucien_trente_neuf/, 'Lucien attend à la porte'],
    [/maison_de_la_grille.* : sceau/, 'le sceau est posé sur la porte'],
  ].filter(([r]) => livree('lucien_trente_neuf') || R.some(t => (r as RegExp).test(t))) as [RegExp, string][])
})

test('un joueur passe sur chaque tronçon du graphe', () => {
  const N = plan.vie.noeuds
  seulement(passagesBarres(collisions()).map(p => `${N[p.de].x},${N[p.de].z} → ${N[p.a].x},${N[p.a].z}`), [
    [/^14,9 → 34.5,7$/, 'liaison d’escalier du belvédère, qui monte'],
  ])
})

test('les véhicules ne heurtent rien le long de leurs voies', () => {
  seulement(voies().map(v => `${v.ligne} : ${v.pose} en ${v.en}`), [])
})

test('toute pièce posée se voit d’au moins un côté', () => {
  seulement(poses.filter(o => !estSol(o.nom) && !estTendu(o.nom) && !bati(o) && livree(o.nom) && !visible(o)).map(nommer), [])
})

test('les pièces sans module ont leur place au plan', () => {
  const poses_ = new Set(poses.map(o => o.nom))
  assert.deepEqual(['concierge', 'banc_veine', 'compteur_vapeur', 'main_courante', 'batterie', 'enseigne_potence', 'ramoneur', 'escalier_u'].filter(n => !poses_.has(n)), [])
})
