# BES-COUL : Machines de naissance et de refonte

[Canon](../../00-canon/03-constantes.md) · [Règles](../../00-canon/02-regles.md) · [Nomenclature](../../00-canon/05-nomenclature.md)

## Rôle

Cinq machines de la [Fonderie](../../societe/fonderie/coulee-et-dette-de-naissance.md) font entrer les Ouvrés dans la ville et les en retirent : la Matrice coule, l'Assembleuse monte et remonte le premier ressort, la Graveuse taille le cahier de cames, la Presse de refonte efface et compacte, la Trieuse de membres sépare ce qui resservira de ce qui retourne au feu. Elles forment une boucle fermée : le métal d'un mort redevient pièce, et la came rabotée d'un mort devient le disque vierge d'un nouveau-né. À chaque tour de boucle, la Fonderie vend de nouveau le même laiton, au prix d'un corps neuf (K-A08).

## Schéma de fonctionnement

```mermaid
flowchart LR
    FOUR["Fourgon de refonte"]
    ANTI["Antichambre de la Presse : vidange, détente du barillet, effacement"]
    TRI["Trieuse de membres"]
    PRES["Presse de refonte"]
    FEU["Creusets de la halle"]
    MAT["Matrice : moulage, coulée, décochage"]
    ASS["Assembleuse : ébarbage, alésage, montage, premier remontage"]
    GRA["Graveuse de cames"]
    NEUF["Nouvel Ouvré, livret ouvert"]
    FOUR -->|"corps froids ou saisis"| ANTI
    ANTI -->|"corps désarmé"| TRI
    ANTI -->|"disques effacés, cylindres à raboter"| GRA
    TRI -->|"membres bons : réserve"| ASS
    TRI -->|"rebut trié par métal"| PRES
    PRES -->|"paquets d'un seul métal"| FEU
    FEU -->|"laiton liquide"| MAT
    MAT -->|"grappe brute"| ASS
    MAT -->|"jets sciés"| FEU
    GRA -->|"cahier neuf"| ASS
    ASS --> NEUF
```

## Interfaces

| Sens | Ce qui passe | Vers ou depuis |
|---|---|---|
| Entrée | Corps froids, insolvables saisis | [Fourgon de refonte](../ordre-et-police/fourgon-de-refonte.md), [procédure de refonte](../../societe/fonderie/procedure-de-refonte.md) |
| Entrée | Vapeur de Veine à 10 bar (K-N06), courant de 110 V (K-N07), coke | Réseau de la cité |
| Sortie | Ouvrés neufs, dette de naissance inscrite (K-A08) | [Coulée et dette](../../societe/fonderie/coulee-et-dette-de-naissance.md), [livret](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Sortie | Corps et cahiers mal appariés | [Petites coulées](../gabarits/petites-coulees.md) |
| Norme | Architecture du cahier, barillet, mémoire | [Cames](../../automate/regulateur/cahier-de-cames.md), [barillet](../../automate/regulateur/barillet-et-remontage.md), [mémoire](../../automate/regulateur/memoire-et-double-esprit.md) |
| Lieu | Halles de coulée des Presses | [Salle de coulée](../../ville/interieurs/salle-de-coulee.md) |

**Débit (local).** 1,4 million d'Ouvrés (K-V01) renouvelés sur une trentaine d'années de 400 jours (K-G02) font environ 120 corps par jour pour la ville. La Fonderie en coule 130 : 120 à la salle de coulée, 10 grands corps à la fosse. 10 partent à l'export, 120 restent et 120 corps passent à la refonte : la ville ne grandit pas.

**Grands corps.** Leurs dix coulées quotidiennes se font en châssis de sable, au sol de la halle voisine de la rotonde, sans Matrice. Chacun refroidit trois jours : trente fosses tournent.

## Assemblages P3

| Code | Machine | Nombre en service (local) | Fiche |
|---|---|---|---|
| BES-COUL-MAT | Matrice de coulée, Fixe | 4, plus 2 au séchage | [matrice de coulée](matrice-de-coulee.md) |
| BES-COUL-ASSEM | Assembleuse, Fixe | 12 | [assembleuse](assembleuse.md) |
| BES-COUL-GRAV | Graveuse de cames, Fixe | 3 | [graveuse de cames](graveuse-de-cames.md) |
| BES-COUL-PRES | Presse de refonte, Fixe | 2 | [presse de refonte](presse-de-refonte.md) |
| BES-COUL-TRI | Trieuse de membres, machine sans conscience | 1, plus 1 en réserve | [trieuse de membres](trieuse-de-membres.md) |

## Ce que l'on voit et entend à l'image

- La Matrice bascule d'un quart de tour, lentement, et quatre points orange montent à son sommet ; quand elle s'ouvre, la halle disparaît dans la vapeur.
- L'Assembleuse : une couronne de 3,5 m qui tourne autour d'un corps immobile, jusqu'au petit battement sec d'un balancier.
- La Graveuse : un long bras qui monte et descend d'un geste ample pendant qu'au bout un outil minuscule bouge quatre fois moins.
- La Presse : trois coups sourds séparés par des sifflements, précédés du cliquet d'une clé qui tourne à l'envers.
- La Trieuse : un rail où descendent des bras et des jambes, qui tombent chacun dans sa fenêtre avec un bruit différent.
- Lumière : l'orange du métal contre le bleu des quais de refonte, où tout est froid (R-V02).

## Règles et constantes appliquées

R-M01 à R-M10, R-B01, R-B02, R-B03, R-B05, R-B07, R-B08, R-S02, R-S03, R-S05, R-V02, R-V04 ; K-E01, K-E03, K-E13, K-E14, K-H01, K-H09, K-C05, K-M01 à K-M07, K-N06, K-N07, K-A01, K-A08, K-B09, K-G02, K-V01. Toute autre valeur est marquée (local).
