# BES-FLO Flore mécanique

Constantes : K-A01, K-B09, K-E03, K-N03, K-N04, K-N06, K-T01, K-V02, K-V04. Règles : R-B01, R-B02, R-M01, R-M02, R-M09, R-M10, R-D04, R-F02, R-F03.

## 1. Titre et rôle

La flore de Hautfourneau, ce sont les choses qui grandissent sans avoir été coulées d'un bloc : parterres d'agrément à la Verrière, croûtes, conduites rallongées, cônes de cendre, colonnes de soupapes. Aucune ne vit et aucune ne pense (R-B02) : elle se dépose, elle est prolongée par des rampants, ou un ressort et une bande de métal la font bouger. Chacune sert de cadran à quelqu'un, et chacune coûte à quelqu'un d'autre.

**Mots d'atelier.** Aucun Ouvré n'a vu de plante, puisqu'il n'y en a pas. « Arbre » désigne une pièce longue qui distribue, « champignon » une tête ronde sur une tige, « mousse » une matière pleine de vides, « lierre » ce qui s'attache le long d'un mur, « jardin » un enclos vitré sur le devis du verrier.

## 2. Schéma de fonctionnement

```mermaid
flowchart LR
    CAP["Capillaire 4 bar"] --> JARD["JARD : parterres à bilames"]
    CAP --> LIER["LIER : lierre de tuyaux"]
    LIER -->|"fuites"| MOUS["MOUS : mousses de condensation"]
    LIER -->|"dix prises, une branche"| ARBR["ARBR : arbre à soupapes"]
    ASH["Cendre tombée des convois"] --> CHAM["CHAM : champignons de cendre"]
    EAU["Gouttes de condensat"] --> CHAM
    FUIT["Réparateurs et Scolopendres"] -->|"rallonges"| LIER
    MOUS -->|"épaisseur relevée"| COMPT["Comptage : facture"]
    ARBR -->|"levées comptées"| COMPT
    CHAM -->|"cendre à débiter"| FOUI["Fouisseur de cendre"]
```

## 3. Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur à 4 bar (K-N06) | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Entrée | Rallonges posées sans plan | [Réparateur de fuites](../rampants/reparateur-de-fuites.md), [Scolopendre](../rampants/scolopendre-de-conduite.md) |
| Entrée | Fuites, purges, eau perdue (K-N04) | [Purges, fuites et dilatation](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md), [eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Entrée | Cendre échappée de la filière (K-N03) | [Évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) |
| Sortie | Épaisseurs de croûte et levées de soupape facturées en thermes (K-A01) | [Comptage](../../energie/reseau-vapeur/comptage.md), [Huissier](../ordre-et-police/huissier-de-chaleur.md) |
| Sortie | Sel gratté et mâchefer vendus | [Petits métiers](../../ville/vie-de-rue/petits-metiers.md), [marchés](../../ville/vie-de-rue/marches-huile-et-charbon.md) |
| Sortie | Cônes à débiter | [Fouisseur de cendre](../rampants/fouisseur-de-cendre.md) |
| Sortie | Parterres loués et entretenus | [Actionnaires de porcelaine](../noblesse-de-la-verriere/actionnaires-de-porcelaine.md), [serviteurs silencieux](../noblesse-de-la-verriere/serviteurs-silencieux.md) |

## 4. Assemblages (P3)

| Code | Croissance | Ce qui la fait grandir | Vitesse | Où (K-V02) | Fiche |
|---|---|---|---|---|---|
| BES-FLO-JARD | Parterre thermométrique, loué | Commande de l'atelier ; bilames et ressort | Aucune pousse, un tour par cinquaine | Verrière | [jardins-de-la-verriere.md](jardins-de-la-verriere.md) |
| BES-FLO-MOUS | Croûtes de sel, rouille, givre | Fuite qui s'évapore ou gèle | 0,4 mm par jour de sel, 2,4 de givre (local) | Toutes, surtout Cendre et Galeries | [mousses-de-condensation.md](mousses-de-condensation.md) |
| BES-FLO-LIER | Réseau de tuyaux rajoutés | Prises et contournements | 3 m par réparation (local) | Étage de Cendre, Presses | [lierre-de-tuyaux.md](lierre-de-tuyaux.md) |
| BES-FLO-CHAM | Cônes et dômes de cendre | Gouttes, courants d'air, braise | 5 mm par jour (local) | Galeries | [champignons-de-cendre.md](champignons-de-cendre.md) |
| BES-FLO-ARBR | Colonne de décharge à branches | Une branche soudée par prise nouvelle | Une branche par groupe de dix prises (local) | Presses, Arcades | [arbre-a-soupapes.md](arbre-a-soupapes.md) |

Trois causes suffisent à tout faire grandir : le dépôt, l'érosion et le travail ajouté. La dilatation et le ressort ne font que déplacer. Aucune de ces choses n'entre dans les familles de K-B01 à K-B09 comme un être ; les installations fixes suivent les échelles des Fixes (K-B09).

## 5. Ce que l'on voit et entend

- Une couleur qui dit le métal d'en dessous : blanc sur brique, vert sur cuivre, orangé sur fer, noir de suie par-dessus (R-V03).
- Des sons lents : goutte qui tombe toutes les quatre secondes, claquement d'une soupape, coup de bélier, petit grincement d'une lame de parterre.
- Des traces d'usage : marques de raclette, plombs de la compagnie, numéros à la craie sur les conduites (R-D06).
- Trois échelles dans un cadre : la colonne de 4 m, le manchon à 1 m, l'aiguille de sel à 10 cm (R-D01).

## 6. Règles et constantes appliquées

R-B01 et R-B02 : ni matière vivante, ni être qui respire ; les parterres sont de laiton, d'acier, de verre et de porcelaine. R-M01 : chaque fiche répond aux cinq questions. R-M09 : chaque assemblage a une panne visible et audible. R-M10 : toute capacité sous pression a sa soupape, c'est la raison d'être de l'arbre. R-F02 : chaque croissance a une cause, une image et un perdant. R-F03 : l'eau, le sel et la cendre viennent d'un flux nommé et finissent quelque part.
