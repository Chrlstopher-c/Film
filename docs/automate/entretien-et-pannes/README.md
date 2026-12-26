# AUT-ENT : Entretien, lubrification, usure et pannes

Sous-système du 0417. [Constantes](../../00-canon/03-constantes.md) · [Règles](../../00-canon/02-regles.md).

## Rôle

Il tient en marche un corps de 145 kg (K-C01) monté à partir de deux normes de fabrication, l'une de l'an 81, l'autre de l'an 52 (K-C03). Il réunit les gestes de graissage, l'outillage porté, le diagnostic des pannes et la lecture de l'usure. Sa loi vient de la géométrie : le 0417 n'atteint seul qu'une partie de ses graisseurs, les autres dépendent d'un voisin.

## Schéma de fonctionnement

```mermaid
flowchart TD
    PRISE["Prise de quart : 17 points quotidiens"] --> SEUL["Points atteints seul"]
    PRISE --> DEUX["Points de dos et de bras droit : un voisin"]
    SEUL --> SIGNES["Chapeaux, cadrans, oreille, chaleur"]
    DEUX --> SIGNES
    SIGNES -->|"tout normal"| TRAVAIL["Travail"]
    SIGNES -->|"écart"| DIAG["Diagnostic à la baguette d'écoute"]
    DIAG -->|"trousse"| FORTUNE["Réparation de fortune"]
    DIAG -->|"poste ou atelier"| OFFIC["Réparation tamponnée, inscrite au livret"]
    FORTUNE --> USURE["Trace visible sur le corps"]
    OFFIC --> USURE
    USURE --> SIGNES
```

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Huile minérale (K-H09), graisses, burettes à 0,4 th (K-A09) | [Marchés d'huile et de charbon](../../ville/vie-de-rue/marches-huile-et-charbon.md) |
| Entrée | Pièces sans tampon | [Marché noir](../../societe/economie/marche-noir.md), [greffeuse](../../societe/personnages/la-greffeuse.md) |
| Sortie | Tarifs d'atelier poinçonnés | [Livret et calcul de la dette](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Échange | Contrôles pendant les 4 minutes (K-P02) | [Postier](../../energie/poste-de-recharge/le-postier-vivant.md), [rituel](../../energie/poste-de-recharge/rituel-des-quatre-minutes.md) |
| Échange | Graisseurs, paliers, coussinets | [Roulements et paliers](../ossature/roulements-et-paliers.md), [paume](../main/paume-et-chassis.md), [coude](../bras/coude.md), [bras gauche](../bras/bras-gauche-serie-iii.md) |
| Échange | Niveaux, soupapes, tresses | [Multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md), [accumulateur](../energie-embarquee/accumulateur-vapeur.md), [soupapes et purges](../vapeur-et-echappement/soupapes-et-purges.md) |
| Sortie | Défauts hérités des deux normes | [Désaccords mécaniques](../couture-des-deux-moities/desaccords-mecaniques.md), [cicatrices et reprises](../couture-des-deux-moities/cicatrices-et-reprises.md) |

## Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| AUT-ENT-GRAIS | Plan de graissage | 41 points, dont 28 qu'il ne peut pas servir seul | [plan-de-graissage.md](plan-de-graissage.md) |
| AUT-ENT-TROUS | Trousse de l'Ouvré | Un rouleau d'outils qui contient aussi le moyen de se voir de dos | [trousse-de-l-ouvre.md](trousse-de-l-ouvre.md) |
| AUT-ENT-PANNE | Catalogue des pannes | 23 pannes, chacune avec son bruit et son prix | [catalogue-des-pannes.md](catalogue-des-pannes.md) |
| AUT-ENT-USURE | Usure visible | Le corps tient le compte que le livret ne tient pas | [usure-visible.md](usure-visible.md) |

## Ce que l'on voit et entend

- À la prise de quart, une file d'Ouvrés où chacun visse le chapeau dans le dos de celui qui le précède.
- Des crans secs, quatre par tour de chapeau, puis le soupir de la graisse qui chasse l'air.
- Une baguette d'acier posée sur une cuve ou un palier, l'autre bout contre un tympan.
- Un chapeau vissé à fond, des bourrelets de graisse noire, une goutte brune sous une tresse.
- Un miroir d'acier que le 0417 incline sous sa poitrine pour lire sa propre pression.

## Règles et constantes appliquées

- R-M01 (chaque fiche dit qui entretient, quand et avec quoi), R-M08 (tout se démonte, chaque articulation a son graisseur), R-M09 (chaque panne se voit et s'entend), R-M10 (purge avant d'ouvrir une capacité sous pression).
- R-M02, R-M07, R-S01, R-S02, R-S03, R-B02, R-B07, R-V03, R-V04.
- K-C01 à K-C05, K-H01, K-H02, K-H09, K-M01, K-M05, K-M06, K-M07, K-E14, K-P02, K-A01 à K-A09.
