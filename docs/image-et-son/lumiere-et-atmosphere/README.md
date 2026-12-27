# ART-LUM : Lumière, vapeur et brouillard

Domaine : image et son.

## Rôle
Ce sous-système dit d'où vient chaque photon de Hautfourneau, ce qui l'arrête et ce qui le colore. La couleur indique qui a de l'énergie (R-V02) : un foyer est orange, une rue que personne n'alimente prend la teinte du ciel à travers la suie. Aucune lumière ni aucun nuage n'existe sans un appareil, un combustible et un payeur (R-V04, R-V05, R-F03).

## Schéma de fonctionnement

```mermaid
flowchart LR
  FOY["Foyer, ciel et Scorie"] --> AIR["Brouillard et suie par strate"]
  LAMP["Lampes, arcs, gaz, portes de foyer"] --> AIR
  RES["Réseau de vapeur et corps"] --> PAN["Panaches et bouffées"]
  PAN --> AIR
  EAU["Condensats perdus et fumées"] --> AIR
  HEUR["Heure, saison, vent"] --> FOY
  HEUR --> AIR
  HEUR --> PAN
  AIR --> CAM["Objectif, balance 3 400 K, exposition"]
  CAM --> IMG["Image du film et du jeu"]
```

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Lampes publiques, délestage, 110 V (K-N07) | [Éclairage public](../../energie/reseau-electrique/eclairage-public.md) |
| Entrée | Lueur des grilles, fumées des sept cheminées | [Foyers](../../energie/chaudiere-mere/foyers-et-grilles.md), [cheminées](../../energie/chaudiere-mere/cheminees-et-tirage.md) |
| Entrée | Purges, fuites, bouffées | [Réseau](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md), [cheminées dorsales](../../automate/vapeur-et-echappement/cheminees-dorsales.md) |
| Entrée | Lampe d'œil, couronne | [Œil optique](../../automate/tete/oeil-optique.md), [couronne](../../automate/tete/couronne-et-chemise-d-eau.md) |
| Sortie | Volumes, sources, exposition | [Rendu et budgets](../../production/pipeline/rendu-et-budgets.md) |
| Sortie | Portée des silhouettes, zones calmes | [Grille de densité](../mise-en-scene/grille-de-densite.md), [grammaire de caméra](../mise-en-scene/grammaire-de-camera.md) |
| Liaison | Verres, globes, givre, patines | [Émaux, porcelaine et verre](../materiaux/emaux-porcelaine-et-verre.md) |
| Liaison | Cadence des purges et des sifflets | [Rythme](../son-et-mouvement/rythme-et-dynamisme.md), [ambiances](../son-et-mouvement/ambiances-par-strate.md) |

## Assemblages

| Code | Fiche | Question tranchée |
|---|---|---|
| ART-LUM-SRC | [Sources de lumière](sources-de-lumiere.md) | quelle température, quelle intensité, jusqu'où |
| ART-LUM-BROU | [Brouillard et suie](brouillard-et-suie.md) | quelle densité à chaque strate, de quoi elle est faite |
| ART-LUM-VAP | [Vapeur animée](vapeur-animee.md) | quelle taille, quelle vitesse, quelle durée pour un nuage |
| ART-LUM-HEUR | [Heures et météo](heures-et-meteo.md) | quel ciel à quelle heure et quel jour du film |
| ART-LUM-ETAL | [Étalonnage](etalonnage.md) | comment la scène devient une image |

## Ce que l'on voit et entend
En bas, on voit des points ambre avant de voir des corps : une lampe porte à quelque 150 m là où une silhouette s'efface à 90, 40 en Purge (K-V05). Les nuages partent d'un trou précis, montent, s'amincissent par les bords et disparaissent ; chacun a son bruit, claquement d'échappement, toux de bouche à purge, gémissement de fuite. Les arcs grésillent et dérivent, les filaments ne clignotent pas (courant continu), le gaz souffle. En montant, la couleur passe de l'ambre serré au jour bleuté de la Verrière, sans retouche : l'air change.

## Règles et constantes appliquées
R-M01, R-M09, R-V02, R-V03, R-V04, R-V05, R-D02, R-D05, R-S04, R-F01, R-F03, R-F12, R-A21, R-P04, R-P05. K-V02, K-V04, K-V05, K-N04, K-N06, K-N07, K-C04, K-C06, K-E03, K-T02, K-T03.
