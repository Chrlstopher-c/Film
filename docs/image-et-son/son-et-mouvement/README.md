# ART-SON : Son et mouvement

## Rôle
Ce sous-système donne à chaque machine sa durée, sa courbe et son bruit, calculés à partir de ses pièces. Il règle ce que l'oreille isole : le boitement du 0417, les cinq tics par seconde de son régulateur, la relève d'une strate. Il fixe la loi qui rend le gros lent et le petit nerveux.

## Schéma de fonctionnement

```mermaid
flowchart LR
  MECA["Fiches d'organes : masse, course, pression"] --> CYC["Bibliothèque : période, images, courbe"]
  CYC --> RIG["Animation à 24 images par seconde"]
  CYC --> EVT["Repères de son posés sur les chocs"]
  LOI["Rythme : lois d'échelle et arrêts"] --> CYC
  EVT --> SIG["Signature du 0417"]
  EVT --> AMB["Ambiances des cinq strates"]
  SIG --> MIX["Mélange : distance, fond, occlusion"]
  AMB --> MIX
  MIX --> ECRAN["Film et jeu"]
```

## Interfaces

| Sens | Ce qui passe | Vers ou depuis |
|---|---|---|
| Entrée | Balancier, différentiel, tic | [échappement et balancier](../../automate/regulateur/echappement-et-balancier.md) |
| Entrée | Quarante images de marche | [cycle de marche](../../automate/jambe/cycle-de-marche.md) |
| Entrée | Pompe, clapet, sifflet | [multiplicateur](../../automate/energie-embarquee/multiplicateur-hydraulique.md), [cheminées dorsales](../../automate/vapeur-et-echappement/cheminees-dorsales.md) |
| Entrée | Voix à seize anches | [mâchoire](../../automate/tete/machoire.md) |
| Entrée | Fonds sonores et niveaux | [strates](../../ville/strates/galeries.md), [vie de rue](../../ville/vie-de-rue/foules-et-comportements.md) |
| Sortie | Courbes et repères | [rig et animation](../../production/pipeline/rig-et-animation.md) |
| Sortie | Bouffées calées sur les coups | [vapeur animée](../lumiere-et-atmosphere/vapeur-animee.md) |
| Sortie | Durées de plans | [grammaire de caméra](../mise-en-scene/grammaire-de-camera.md), [grille de densité](../mise-en-scene/grille-de-densite.md) |

## Assemblages

| Code | Fiche | Contenu |
|---|---|---|
| ART-SON-SIGN | [signature-sonore-du-0417.md](signature-sonore-du-0417.md) | tic, talons, pompe, voix, sifflet, froid |
| ART-SON-STRATE | [ambiances-par-strate.md](ambiances-par-strate.md) | cinq fonds, relève, grands marteaux, brouillard |
| ART-SON-CYCLE | [bibliotheque-de-cycles-mecaniques.md](bibliotheque-de-cycles-mecaniques.md) | trente-cinq cycles chiffrés |
| ART-SON-RYTHME | [rythme-et-dynamisme.md](rythme-et-dynamisme.md) | échelle, grille d'images, arrêts, densité |

## Ce que l'on voit et entend
Chaque choc entendu a sa pièce à l'image, ou juste hors champ, et chaque bouffée son coup. Une nuit à l'Étage de Cendre, où l'œil porte à 90 m, 40 en Purge (K-V05), le spectateur entend un pas inégal avant de voir une silhouette. Dans une alcôve, le monde se tait assez pour que le tic remonte. Quand la vapeur d'un quartier baisse, les cadences ralentissent avant toute annonce.

## Production
Tout son sort d'une synthèse ou d'un enregistrement libre de métal, de verre, de porcelaine, de brique ou d'eau (R-P01, R-B02). Aucune prise de voix n'entre dans le mélange : la parole est calculée depuis les anches et la caisse (R-B01).

## Règles et constantes appliquées
- R-M01, R-M07, R-M09 : tout bruit a une source, un rejet et un mode de panne.
- R-B05 : la cadence et le timbre sont des canaux d'expression.
- R-D02, R-D03, R-D05 : trois plans sonores, mouvements comptés, repos.
- R-V04 : pas de souffle sans orifice.
- K-C05, K-E03, K-E06, K-H06, K-V02, K-V04, K-V05.
