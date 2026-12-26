# PRO-PIPE-GEN Générateurs paramétriques

## Fonction

Toute roue, tige, tête de vis ou gaine sort d'une fonction partagée (R-P04). Une cote changée dans la fiche se change en un argument, et le contrôle relit la pièce. 1 unité = 1 cm (R-P03).

## Principe et calculs

**Deux bibliothèques.** `personnages/0417/v1/lib.py` a servi au buste de la V1. `production/atelier/` (`base.py`, `meca.py`, `anim.py`) sert au reste, en mode `jeu` (facettes comptées) ou `film` (lisse).

| V1, signature réelle | Ce qu'elle fait | Limite |
|---|---|---|
| `frame(loc, z, roll=0)` | Repère posé en `loc`, axe Z suivant `z` | Aucune, reprise sous le nom `repere` |
| `lathe(name, prof, M, mat, n=96, mod=None, sharp=35)` | Révolution d'un profil (rayon, z) ; `mod(angle, k)` fait le moletage ; arête vive au-delà de 35° | 96 côtés quelle que soit la taille |
| `gear(name, R, nt, th, M, mat, hub=.18, spokes=5, rim=.72, bevel=.02, tooth=.0)` | Courbe 2D extrudée, `R` rayon primitif, `nt` dents, 8 points par dent | Flancs droits, voir plus bas |
| `tube(name, pts, r, mat, res=6, radii=None, cyc=False)` | Bézier à poignées automatiques, biseau rond, 16 pas par segment, bouts fermés | 2 076 triangles pour 5 points (mesuré) |
| `rivets(P, N, r, mat, h=.55, name='rivets')` | Têtes à 14 côtés en un seul maillage | 168 triangles par rivet |
| `split(V, A, T, f, lev)` | Coupe les triangles sur l'isoligne `f = lev`, interpole les attributs `A` | Avec `keep`, `bedges`, `isopoints` : découpe des tôles et pose les rivets |

`lib.py` contient aussi `bev(pts, b=.05, s=4)` (arrondi de profil), `cyl(name, a, b, r, mat, bv=.04, n=48)` et `mesh(name, V, F, mat, smooth, attrs)`.

**Denture V1.** Hauteur `2,1 R / nt = 1,05 m` contre 2,16 m pour une dent normale ; épaisseur au primitif 0,354 pas au lieu de 0,5, soit 0,92 m de jeu. Les modules des roues du hublot vont de 0,90 à 1,21 mm, aucun n'est partagé (R-M02). On ne réutilise pas `gear`.

**Côtés d'un cercle** (`base.seg`) : `k = ⌈π / arccos(1 − tol / r)⌉`, borné. Avec `tol` = 0,022 cm, un rayon de 4,5 mm reçoit 11 côtés, un rayon de 4,4 cm en reçoit 32 ; en film, 29 et 91.

## Pièces

### PRO-PIPE-GEN-01 Roue à développante

| Champ | Valeur |
|---|---|
| État | existe : `roue(nom, m, z, ep, Mx, mat, tours=0., parent=None, trou, bras, moyeu, jante)` |
| Géométrie | d = m z (K-M02), angle 14,5°, 12 dents au moins (K-M03), saillie 1 m, creux 1,16 m, dent amincie de 3 % |
| Vérifié | recalcul des contours de 12/12 à 12/96 : recouvrement au plus 0,001 m, jeu 0,094 m, rapport de conduite 1,58 à 1,99 |
| Coût | m 2 mm, 44 dents, 5 bras : 2 940 triangles en jeu, 11 316 en film |
| À ajouter | déport `x` pour les gros plans de denture |
| Défaillance | dent cassée : l'argument `casse=[i]` rase la saillie (à écrire) |

Sous `2 / sin² 14,5° = 31,9` dents, l'outil réel sous-coupe le pied. Le déport `x = 1 − z sin² 14,5° / 2` l'évite, et la roue menée reçoit `−x` pour que `a = m (z1 + z2) / 2` reste vrai. Condition : `z1 + z2 ≥ 64`. Exemple m 2, 12 et 54 dents : x = 0,624 ; extérieurs 30,5 et 109,5 mm ; entraxe 66 mm ; rapport de conduite 1,58.

### PRO-PIPE-GEN-02 Train d'engrenages

| Champ | Valeur |
|---|---|
| État | existe : `train(nom, Mx, etages, tours, mats, ep, pas_z)`, `etages = [(m, z_menante, z_menée, angle)]` ; `engrener` cale la phase |
| Vitesse | `n_sortie = n_entrée × ∏ (−z_menante / z_menée)` |
| Exemple | [rouage du 0417](../../automate/regulateur/train-de-rouage.md) : 96/12, 90/12, 80/16, 120/12, rapport 3 000 |
| À ajouter | platine, ponts, paliers de bronze : aujourd'hui les arbres tiennent dans le vide (R-M02) |
| Contrôle | modules égaux, entraxe à 0,12 m près, sens et vitesses, aucune roue sans partenaire |
| Défaillance | vis sans fin et roues d'angle échappent au contrôle |

### PRO-PIPE-GEN-03 Vérin à huile

| Champ | Valeur |
|---|---|
| État | existe : `verin(p, q, D=4.4, tige=1.8, sortie=.45, mat, prises, pivots=None)` |
| Parties | fût, presse-étoupe six pans, tige polie, deux chapes, deux prises d'huile rendues à l'appelant |
| Force | `F = π D_al² / 4 × 80 bar` (K-H01) : alésage 32 mm, 6 434 N (K-H03) |
| Règle d'engagement | course ≤ 0,7 × longueur utile du fût, sinon la tige sort par le presse-étoupe à l'animation |
| Coût | 2 000 triangles en jeu, 12 508 en film |
| À ajouter | argument `alesage` séparé du diamètre extérieur, contrôle de la course |

### PRO-PIPE-GEN-04 Tuyau et gaine

| Champ | Valeur |
|---|---|
| État | existe : `conduite(pts, r, mat, ecrous, coude)`, `flexible(pts, r, mat, colliers, pas)`, `bride`, `robinet` |
| Tracé | rigide : droites et coudes (`coudes`) ; souple : courbe passant par les points |
| Rayon de cintrage | au moins 3 diamètres (local) : 27 mm pour un tube de 9 mm |
| Coût | gaine de 30 cm, rayon 3,8 mm : 1 580 triangles en jeu, 7 332 en film |
| Contrôle | les deux bouts finissent sur un écrou, une bride ou une prise (R-A19) |
| À ajouter | gaine qui suit deux pivots en se déformant |

### PRO-PIPE-GEN-05 Vis et filetage

| Champ | Valeur |
|---|---|
| État | existe : `vis(p, n, r, mat, tete='carree' ou 'fendue', rondelle)`, `couronne_vis`, `rivets`, `rivets_ligne` (K-M05, K-M06) |
| Mesure | 500 vis : 1 000 objets, 240 ms ; 500 instances liées : 9 ms |
| À ajouter | maillage partagé par taille et type de tête, puis `filetage(p, q, d, pas)` |
| Filet à 55° | hauteur théorique H = 0,9605 p, profondeur 0,640 p, arrondi 0,137 p ; boulon de 36 mm au pas de 4 (local) : creux de 2,56 mm |
| Vis sans fin | pas axial π m ; rendement 45 % (K-M04) ; à m 2 sur Ø 20, hélice de 5,7°, proche de l'irréversibilité |
| Défaillance | un filet modélisé sous 2 px à l'écran scintille : le remplacer par la carte de relief |

### PRO-PIPE-GEN-06 Chaîne à rouleaux

| Champ | Valeur |
|---|---|
| État | existe : `chaine(pts, pas=1.27, w=.75, ferme)`, `pignon_chaine(p, axe, z, pas, ep, mat, tours)` |
| Diamètre | `d = pas / sin(180° / z)` : 12 dents 49,1 mm, 24 dents 97,3 mm |
| Longueur | `N = 2C/p + (z1+z2)/2 + (z2−z1)² p / (4π² C)`, arrondi au pair ; C = 400 mm donne 81,1, donc 82 maillons et C = 405,7 mm |
| Coût | boucle de 60 cm : 3 264 triangles en jeu |
| Limite | maillage fixe ; en film, instances sur courbe décalées de `v t` modulo 2 pas |

### PRO-PIPE-GEN-07 Patte

| Champ | Valeur |
|---|---|
| État | existe : `patte(cuisse, tibia, pied, H, K, A, t, foulee, leve, appui=.62, pli, bassin, sol)` dans `anim.py` |
| Méthode | deux segments résolus par le triangle (`cinematique2`), pied en appui à vitesse constante |
| Invariant | avance par cycle = `foulee / appui`, sinon le sabot glisse |
| Contrôle à ajouter | cible hors de portée : la fonction la ramène sans le dire ; lever une erreur au-delà de 5 mm |

### PRO-PIPE-GEN-08 Bras à n axes

| Champ | Valeur |
|---|---|
| État | à écrire |
| Signature | `bras(nom, base, segments, charge_kg)` ; segment : longueur, axe, butées, masse, actionneur (`verin`, `couronne`, `moteur`), ancrages |
| Sortie | chaîne de pivots, fonction `poser(angles)`, tableau couple demandé / disponible tous les 10° |
| Cas test | [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md) : 20,0 kN·m à l'épaule, 44 kN·m par deux vérins de 100 mm à 80 bar sur 0,35 m |
| Refus | butée dépassée, segment qui traverse la voûte ; marge sous 1 : avertissement chiffré |

La marge n'est pas toujours tenue : le coude du 0417 à 120° offre 254 N·m pour 292 demandés. Le générateur l'affiche, et l'animation n'y lève pas la charge nominale.

### PRO-PIPE-GEN-09 Créature depuis sa fiche

| Champ | Valeur |
|---|---|
| État | à écrire : `creature('fiche.json', graine)` |
| Entrée | cotes saisies à la main depuis la fiche : le texte français n'est pas analysé |
| Organe | `{code, generateur, arguments, pivot}` |
| Refus | un titre `### BES-…` de la fiche sans organe ; moins de 3 canaux d'expression (R-B05) ; taille hors de 7 % |
| Individus | la graine change au moins trois choses : usure, numéro, réparation, réglage, charge (R-A22) |

## Montage

Dans l'ordre : ajouts aux vis, car toutes les pièces en dépendent ; platine du train ; contrôle de course du vérin ; bras à n axes ; créature depuis fiche ; filetage et déport en dernier, ils ne se voient qu'à 10 cm.

## Pannes et réparation de fortune

Un trou qui touche le contour remplit mal la courbe 2D et rend une roue pleine : réduire `jante`. Un profil de tour parcouru à l'envers montre des faces noires : `base.tour` les retourne, `lathe` non. Un nom de matière absent de la liste arrête l'export : poser la propriété `jeu` sur la matière.

## Pour la 3D

Silhouette à 10 m par `tour`, `plaque` et `tole` ; assemblages à 1 m par `tourillon`, `longeron`, `verin` ; à 10 cm par vis, graisseurs, plaques gravées (R-D01). `tourillon(p, axe, r, L, mat)` pose d'un coup moyeu, joues, axe, vis et graisseur.

## Un détail qui raconte

Dans le hublot de la V1, deux paires de roues posées dans le même plan se traversent de 1,6 et 2,2 mm, et personne ne le voit sur l'image rendue. `controle.py` refuserait aujourd'hui les quatre roues : modules différents, entraxes faux.
