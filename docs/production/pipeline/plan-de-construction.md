# PRO-PIPE-PLAN Plan de construction

## Fonction

Construire cinq choses dans l'ordre arrêté au journal : le 0417 V2, un Bras de forge, un rat de laiton, le poste de recharge, une rue. Chacune laisse à la suivante des générateurs éprouvés. Une étape est finie quand ses preuves existent, pas quand elle est belle.

## Principe et calculs

```mermaid
flowchart LR
    O0["Atelier : 3 manques"] --> E1["0417 V2"]
    E1 -->|"vérins, pivots, marche"| E2["Bras de forge"]
    E2 -->|"bras à n axes"| E3["Rat de laiton"]
    E3 -->|"créature depuis fiche"| E4["Poste"]
    E4 -->|"caisses, lance, postier"| E5["Rue"]
```

Avant l'étape 1 : `matieres_film.py`, les niveaux de détail et la table unique des rapports de roues. Preuves communes à chaque étape : export sans erreur, `apercu.png`, un cycle vu en mouvement, les cinq questions de R-M01 répondues dans la fiche, aucun nuage sans émetteur.

Triangles des quatre premières pièces au plus près : 250 000 + 2 × 60 000 + 6 000 + 62 000 = 438 000, soit 11 % des 4 millions d'une image.

## Pièces

### PRO-PIPE-PLAN-01 Le 0417 V2

| Champ | Valeur |
|---|---|
| Départ | `personnages/0417/v2/` : 191 cm hors tout, 3,56 millions de triangles, 1 520 maillages, 359 courbes |
| Cible | 1,84 m, 145 kg (K-C01) ; 250 000 triangles en jeu ; couture boulonnée front au bassin (K-C03) |
| Écart | facteur 14 |
| Fiches | [coude](../../automate/bras/coude.md), [marche](../../automate/jambe/cycle-de-marche.md), [échappement](../../automate/regulateur/echappement-et-balancier.md) |

Travaux, dans l'ordre :

1. Porter les formes de `meca.py` (V2) vers l'atelier et `demarrer('0417', 'creature')`, export avec `heros=True`.
2. Réduire. Les plus lourds : doublure de tête 469 000, viroles de tête 277 000, doublure de torse 227 000, rivets 200 000, viroles gauches 183 000, ressorts 166 000, conduites 125 000, gaines 116 000, 508 rondelles 81 000 : 1,84 million à eux neuf. En mode `jeu`, `surface()` divise chaque direction par 2,4, donc les coques par près de 6 ; les doublures invisibles sont supprimées.
3. Renommer les matières (table de l'[organisation](organisation-des-fichiers.md)) et purger la bibliothèque héritée.
4. Refaire la brosse de ramonage : ses 2 600 brins sont des courbes de fibres que l'export ignore, et la [fiche](../../automate/tete/demi-visage-gauche.md) n'en demande qu'environ 600. 200 fils d'acier à 3 côtés et 3 segments : 3 600 triangles.
5. Changer les 18 pilotes en `rotor` et `piston`.
6. Cycles : `repos`, `marche` (table de 40 images), `travail` (pelletée), `recharge`, `peur`, `froid`.

Preuves : manomètre lisible à 1 m (K-C07), hublot de 94 mm avec balancier visible, sabots sans patinage, aperçus de face, de profil gauche, de dos.

### PRO-PIPE-PLAN-02 Un Bras de forge

| Champ | Valeur |
|---|---|
| Source | [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md) |
| Cotes | segments 1,6 + 1,4 + 0,9 m ; 5 axes ; épaule à 3,6 m ; 1,9 t |
| Organes | platine et multiplicateur, couronne 112 dents sur pignon 14, module 8, entraxe 504 mm, vérins Ø 100, tenailles, boîte de toit, 6 volets |
| Générateur nouveau | `bras` à n axes |
| Budget | 60 000 triangles ; la boîte de toit est une seconde pièce de 6 000 |

Cycles : `travail` (frappe en 1,5 s, chute en 0,15 s, soit moins de 4 images), `repos` (oscillation de 60° en 6 s), `peur` (poignet figé), `froid` (la charge descend). Preuve chiffrée : en posture de forge (−20°, −50°, −20°), la portée vaut 1,98 m, la descente 2,76 m, l'enclume est à 0,84 m. `au_sol=False`. On livre le frappeur en second, avec la même fonction et une masse de 25 kg.

### PRO-PIPE-PLAN-03 Un rat de laiton

| Champ | Valeur |
|---|---|
| Source | [Rats de laiton](../../bestiaire/menuaille/rats-de-laiton.md) |
| Cotes | 26 cm queue comprise, corps 17 cm, haut de 45 mm, 420 g |
| Générateur nouveau | créature depuis fiche : six organes, six titres `BES-MEN-RAT` |
| Budget | 6 000 : capot 1 500, pattes 1 000, galets 400, queue 1 280, brosse 600, nez 200, ailettes 100, trémie 200, train visible capot ouvert 700 (local), total 5 980 |

Train à module 0,5 (K-M01), 60 sur 12 puis 64 sur 12, entraxes 18 et 19 mm ; galets et ailettes en disques lissés. La queue : 20 anneaux sur 20 pivots, enroulés par une seule valeur de charge. Cycles : roulage, grimpe en diagonale, remontage 12 s, arrêt à vide. Trois individus par la graine : Borgne-de-Nez (carré fendu), La Douze (anneaux dépareillés), Sans-Frein (ailettes arrachées).

Preuve : douze rats dans le cadre, aucun jumeau (R-A22).

### PRO-PIPE-PLAN-04 Le poste

| Champ | Valeur |
|---|---|
| Sources | [façade et borne](../../energie/poste-de-recharge/facade-et-borne.md), [bras d'injection](../../energie/poste-de-recharge/bras-d-injection.md), [râtelier](../../energie/poste-de-recharge/ratelier-a-batteries.md), [postier](../../energie/poste-de-recharge/le-postier-vivant.md), [rituel](../../energie/poste-de-recharge/rituel-des-quatre-minutes.md) |
| Cotes | bâti 1 600 × 2 600 × 700 mm ; miroir 300 × 200 à 2,1 m |
| Budget | 62 000 : façade 30 000, noria 14 000, lance 10 000, postier 8 000 (local) |
| Découpe | deux pièces : le râtelier (12 caisses, 2 arbres) et la borne (3 bras, miroir, volets, 12 pivots au plus) |

L'arrêt dure 4 minutes (K-P02). Échantillonné d'un bloc avec 30 os, il pèserait 240 × 24 × 31 × 48 = 8,6 Mo. Le râtelier ne reçoit qu'un cycle de 3 s, un cran de noria : 72 images × 15 matrices × 48 octets = 52 Ko. La borne reçoit huit transitions de 3 s (accrochage, miroir, pousse-caisse, lance, verrou, purge, retrait, départ) : 576 × 13 × 48 = 360 Ko. Entre elles, le jeu tient la pose et lance les émetteurs.

Preuve : un 0417 à reculons, sabots dans les rainures, lance dans sa bouche de 24 mm sans interpénétration.

### PRO-PIPE-PLAN-05 Une rue

| Champ | Valeur |
|---|---|
| Sources | [rues](../../ville/transports/rues-et-regles-de-circulation.md), [façades modulaires](../../ville/architecture/facades-modulaires.md), [grille de densité](../../image-et-son/mise-en-scene/grille-de-densite.md) |
| Tracé | rue à tramway de 9 m, trottoirs de 1,9 m, tronçon de 30 m (local), Étage de Cendre |
| Kit | modules sur trame de 30 cm, larges de 0,6 à 4,8 m ; caniveau à menuaille 200 × 350 mm ; bornes Ø 250 |
| Habitants | 115, au moins 5 familles (R-B04), tableau de [rendu](rendu-et-budgets.md) |

Ordre : sol et caniveau, gabarit des façades, conduites et vannes (chaque capillaire a les deux bouts), deux postes, mobilier, habitants, brume. Les façades viennent du kit, les différences de la graine : usure, panne, enseigne, fuite.

Preuves : trois plans habités (R-D02), 12 mouvements indépendants (R-D03), aucun doublon à moins de 10 m, images tenues à 60 par seconde sur la cible.

## Montage

Chaque étape : lire la fiche, écrire `fiche.json`, bloquer la silhouette, poser les organes, rigger, exporter, rendre, noter les écarts dans la fiche ou dans le canon, jamais dans le seul script.

## Pannes et réparation de fortune

Budget dépassé : retirer d'abord les rivets hors de vue, puis les faces cachées. Fiche muette sur une cote : la choisir, la marquer (local) dans la fiche avant de modéliser (R-P02). Générateur pas prêt : livrer la pièce sans l'organe plutôt qu'un faux.

## Pour la 3D

Plans de démonstration : le 0417 en contre-jour de forge ; le Bras vu depuis l'enclume ; le rat au ras du sol, nez sur un arbre ; le poste vu dans son miroir ; la rue depuis une borne, brume de Purge à 40 m.

## Un détail qui raconte

Le poste passe en quatrième et non en premier : pour vérifier qu'il recharge quelqu'un, il faut d'abord quelqu'un à recharger.
