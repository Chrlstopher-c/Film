# ENE-FLUX Charbon, eau et cendres

Domaine : énergie de la cité. Constantes : [03-constantes.md](../../00-canon/03-constantes.md). Règles : [02-regles.md](../../00-canon/02-regles.md).

## Rôle

Ce sous-système amène à la Chaudière-mère ce qu'elle consomme : 240 t de charbon par heure (K-N02) et 990 m³ d'eau d'appoint (K-N04). Il lui retire ce qu'elle rend : 576 t de cendre par jour (K-N03) et la suie. La cendre ne quitte pas la Cuvette, et le sol de l'Étage de Cendre monte en moyenne de 1,9 cm par an, 1,8 m depuis l'an 0 (local).

## Schéma de fonctionnement

```mermaid
flowchart LR
    HC["Hauts-Carreaux"] -->|"4 rames, 96 wagons"| FOS["Fosses, -60 m"]
    HC -->|"25 chalands, saison libre"| PEN["25 remorques de péniches"]
    PEN --> FOS
    FOS <-->|"saison libre : excédent ; gel : reprise"| TAS["Tas d'hiver, 376 650 t"]
    FOS -->|"Tapis 4 560 t, Longue 1 200 t"| TREM["Tête de rampe, +84 m"]
    TREM -->|"7 goulottes, 240 t/h"| FEU["63 trémies et grilles"]
    GRISE["La Grise"] -->|"990 m3/h"| CHAUX["Chaux et grès"]
    COND["Condensats, 810 t/h"] --> BACHE["Bâche et colonne à dégazer"]
    CHAUX --> BACHE
    BACHE --> FEU
    FEU -->|"purge 66 t/h"| SEL["Chaudrons à sel"]
    SEL -->|"eau distillée"| BACHE
    SEL -->|"sel"| CHAUX
    FEU -->|"541 t/j"| BRIQ["Briqueteries"]
    FEU -->|"35 t/j"| CIEL["Sept cheminées"]
    BRIQ -->|"244 t/j de recharge"| SOL["Sol de l'Étage de Cendre"]
    CIEL --> SOL
```

## Le compte d'un jour

| Flux | Saison libre (270 j) | Gel (130 j) |
|---|---|---|
| Rames de fer (24 wagons de 30 t) | 4, soit 96 wagons et 2 880 t | 4, soit 2 880 t |
| Chalands, en convois de 7 | 25, soit 4 275 t après péage | 0 |
| Remorques de [Péniches vivantes](../../bestiaire/nageurs/peniche-vivante.md) | 25 | 0 |
| Rotations de la [Longue](../../bestiaire/rouleurs/convoi-minier.md) | 30, montée 1 200 t | 30 |
| Tas d'hiver | + 1 395 t | − 2 880 t |
| Charbon brûlé | 5 760 t | 5 760 t |
| Eau d'appoint | 23 760 m³ | 23 760 m³ |
| Sel de régénération | 4,2 t | 4,2 t |
| Cendre pesée à la grille | 576 t | 576 t |

Sur une année de 400 jours (K-G02), la marge du Tas est de 2 250 t : 9 h 20 de feu.

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Houille par fer et par eau | [Le Bassin](../../geographie/le-bassin.md), [routes](../../economie-mondiale/matieres-premieres-et-routes.md) |
| Entrée | Eau de la Grise, venue des réservoirs des Cantons | [Cantons du Ressort](../../nations/cantons-du-ressort.md) |
| Entrée | Condensats, 810 t/h | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md), [purges](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md) |
| Sortie | Charbon aux grilles | [Foyers et grilles](../../energie/chaudiere-mere/foyers-et-grilles.md), [équipes de chauffe](../../energie/chaudiere-mere/equipes-de-chauffe.md) |
| Sortie | Eau traitée et dégazée | [Corps de chauffe](../../energie/chaudiere-mere/corps-de-chauffe.md) |
| Sortie | Fumées dépoussiérées | [Cheminées et tirage](../../energie/chaudiere-mere/cheminees-et-tirage.md) |
| Sortie | Cendre et boues de chaux | briqueteries, [Étage de Cendre](../../ville/strates/etage-de-cendre.md) |
| En chantier | 823 t par jour de plus, 21 convois de 40 t | [Pont Haut](../../ville/chantiers/chantier-du-pont-haut.md) |
| Sortie | Suie vendue en noir | [Métiers de la suie](metiers-de-la-suie.md), [affiches émaillées](../../societe/lois-et-propagande/affiches-emaillees-et-slogans.md) |

## Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| ENE-FLUX-CHARBON | Arrivée du charbon | Un anneau qui retourne les wagons sans dételer la rame | [arrivee-du-charbon.md](arrivee-du-charbon.md) |
| ENE-FLUX-EAU | Eau et adoucissement | Une roue dans le courant qui dose sa propre chaux | [eau-et-adoucissement.md](eau-et-adoucissement.md) |
| ENE-FLUX-CENDRE | Évacuation des cendres | Des seuils sur vis qu'on remonte à la clé derrière la rue | [evacuation-des-cendres.md](evacuation-des-cendres.md) |
| ENE-FLUX-SUIE | Métiers de la suie | Le ramasseur gagne ce que le ramoneur décroche | [metiers-de-la-suie.md](metiers-de-la-suie.md) |

## Ce que l'on voit et entend

- Un mur de charbon de 724 m, hérissé de sondeurs, qui baisse tout l'hiver.
- Une galerie de tôle qui grimpe de biais sur 384 m et ne se tait jamais.
- La Retourneuse : trois minutes par wagon, une avalanche à chaque fois.
- Huit citernes, une noria blanche de chaux, des nageurs qui grattent sans vider.
- La vapeur des bacs d'extinction, les bennes grises qui redescendent.
- Des portes trop basses, des bornes baguées, des sacs noirs sur des chariots avant l'aube.

## Règles et constantes appliquées

Constantes : K-N01 à K-N04, K-N06, K-N09, K-V02 à K-V05, K-G02, K-M01, K-M02, K-M05, K-M06, K-H01, K-T01, K-T02, K-A03, K-A09, K-B07, K-B09.

Règles : R-B01, R-B02, R-B03, R-M01 à R-M05, R-M07 à R-M10, R-D06, R-F02, R-F03, R-S01, R-S04, R-V03, R-V04.
