# ART : Image et son

Domaine P1. Constantes : [03-constantes.md](../00-canon/03-constantes.md). Règles : [02-regles.md](../00-canon/02-regles.md), [10-anti-slop.md](../00-canon/10-anti-slop.md).

## Rôle

Le domaine fixe ce que le spectateur et le joueur voient et entendent de Hautfourneau : quelle lampe éclaire, de quoi est faite la surface qu'elle touche, d'où l'on regarde, quel bruit fait chaque pièce et pendant combien d'images. La même valeur sert au film (Blender, Cycles) et au jeu. Ce qui ne peut pas montrer sa source, son combustible ou son axe ne passe pas à l'image.

## Enchaînement des sous-systèmes

```mermaid
flowchart TD
    MAT["Matériaux et patines"] -->|"couleur, métal, rugosité"| LUM["Lumière et atmosphère"]
    MAT -->|"timbre des chocs"| SON["Son et mouvement"]
    SON -->|"bouffées calées sur les coups"| LUM
    LUM -->|"portée, brouillard, exposition"| CAM["Mise en scène"]
    SON -->|"périodes des machines"| CAM
    CAM -->|"plans, cadres, contrôle de densité"| PRO["Production : film et jeu"]
    MAT -->|"45 matières partagées"| PRO
```

On part de la surface, on l'éclaire, on lui donne son mouvement et son bruit, puis on choisit d'où la regarder. La production reçoit des plans et des budgets, et renvoie ce qu'elle ne peut pas tenir.

## Sous-systèmes et fiches

| Sous-système | Ce qu'il tranche | Fiches |
|---|---|---|
| [Lumière et atmosphère](lumiere-et-atmosphere/README.md) | d'où vient la lumière et ce qui l'arrête | [sources de lumière](lumiere-et-atmosphere/sources-de-lumiere.md), [brouillard et suie](lumiere-et-atmosphere/brouillard-et-suie.md), [vapeur animée](lumiere-et-atmosphere/vapeur-animee.md), [heures et météo](lumiere-et-atmosphere/heures-et-meteo.md), [étalonnage](lumiere-et-atmosphere/etalonnage.md) |
| [Matériaux et patines](materiaux/README.md) | ce que la lumière rencontre, neuf puis usé | [laitons et bronzes](materiaux/laitons-et-bronzes.md), [fers et aciers](materiaux/fers-et-aciers.md), [cuivres](materiaux/cuivres.md), [émaux, porcelaine et verre](materiaux/emaux-porcelaine-et-verre.md), [toiles goudronnées et mailles](materiaux/toiles-goudronnees-et-mailles.md), [brique, pierre et cendre](materiaux/brique-pierre-et-cendre.md) |
| [Mise en scène](mise-en-scene/README.md) | où se tient la caméra et ce que le cadre contient | [grammaire de caméra](mise-en-scene/grammaire-de-camera.md), [grille de densité](mise-en-scene/grille-de-densite.md), [scènes clés](mise-en-scene/scenes-cles.md), [séquence d'ouverture](mise-en-scene/sequence-d-ouverture.md) |
| [Son et mouvement](son-et-mouvement/README.md) | la durée et le bruit de chaque pièce | [signature du 0417](son-et-mouvement/signature-sonore-du-0417.md), [ambiances par strate](son-et-mouvement/ambiances-par-strate.md), [cycles mécaniques](son-et-mouvement/bibliotheque-de-cycles-mecaniques.md), [rythme et dynamisme](son-et-mouvement/rythme-et-dynamisme.md) |

## Cinq choses à retenir

1. **La couleur dit qui a de l'énergie.** Toute lumière a un appareil, un combustible et un payeur (R-V02, R-V04, R-V05). Une seule balance à 3 400 K : le filament sort orange, la voûte du ciel sort bleue.
2. **En bas, on voit peu.** La vue s'arrête à 40 m à l'Étage de Cendre (K-V05), et il ne reste que 38 % du contraste à 10 m. Les trois plans habités tiennent dans 30 m, alors qu'une lampe à filament se repère encore à 80 m.
3. **Une usure a toujours une cause.** Chaque matière est donnée neuve et vieillie, avec ce qui fait passer de l'une à l'autre (R-V03). Le vert-de-gris ne pousse que là où un condensat tiède reste sur le cuivre.
4. **Le tic d'Anselme ne se monte jamais à la main.** Cinq tics par seconde, audibles à 2,5 m (local). Pour l'entendre, on fait taire le monde avec une cause : une purge qui finit, une porte qui se ferme, la nuit.
5. **Le plan obéit au balancier.** Les durées sont des multiples de 2 s, soit 48 images et cinq périodes. La coupe tombe sur un clapet, un marteau ou un verrou.

## Ce qui n'est pas tranché ici

La cadence du multiplicateur du 0417 : la fiche de la pompe donne trois coups par seconde, celle de la distribution environ un. La [signature sonore](son-et-mouvement/signature-sonore-du-0417.md) suit la pompe, la [vapeur animée](lumiere-et-atmosphere/vapeur-animee.md) dimensionne encore une bouffée pour 4,75 g, soit un coup par seconde. Tant que l'arbitrage manque, on ne filme pas en gros plan les coups et les bouffées dans le même cadre.
