# PRO-PIPE Chaîne de production Blender

## Rôle

La chaîne transforme une fiche P3 ou P4 en objet Blender, puis en fichier que le jeu anime et que le film cadre (R-P02). La source est toujours un script : le même code sort une version comptée pour le jeu et une version lisse pour le film. Elle tourne sur un processeur 4 coeurs, avec des outils gratuits seulement (R-P01).

## Schéma de fonctionnement

```mermaid
flowchart LR
    FICHE["Fiche P3 ou P4"] --> JSON["fiche.json : cotes, pivots, cycles"]
    JSON --> SCRIPT["modele.py"]
    GEN["Générateurs partagés"] --> SCRIPT
    MAT["45 matières en liste fermée"] --> SCRIPT
    SCRIPT --> CTRL["Contrôle : modules, entraxes, contacts, budget"]
    CTRL -->|"refus"| SCRIPT
    CTRL -->|"mode jeu"| BRUT["Fichier .brut : sommets, os, cycles"]
    CTRL -->|"mode film"| BLEND[".blend puis Cycles sur processeur"]
    BRUT --> JEU["Moteur du jeu"]
    BLEND --> IMG["Aperçus, images, séquences"]
```

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Géométrie des vérins et flexions | [Coude](../../automate/bras/coude.md), [pistons et tiges](../../automate/bras/pistons-et-tiges.md) |
| Entrée | Tables de marche et de rouage | [Cycle de marche](../../automate/jambe/cycle-de-marche.md), [train](../../automate/regulateur/train-de-rouage.md) |
| Entrée | Fiches d'espèces | [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md), [rats de laiton](../../bestiaire/menuaille/rats-de-laiton.md) |
| Entrée | Lieux à construire | [Poste](../../energie/poste-de-recharge/README.md), [rues](../../ville/transports/rues-et-regles-de-circulation.md), [façades](../../ville/architecture/facades-modulaires.md) |
| Entrée | Matières et patines | [Laitons et bronzes](../../image-et-son/materiaux/laitons-et-bronzes.md), [fers et aciers](../../image-et-son/materiaux/fers-et-aciers.md) |
| Sortie | Cycles mécaniques réutilisables | [Bibliothèque de cycles](../../image-et-son/son-et-mouvement/bibliotheque-de-cycles-mecaniques.md) |
| Sortie | Plans contrôlés en densité | [Grille de densité](../../image-et-son/mise-en-scene/grille-de-densite.md) |

## Assemblages (P3)

| Code | Assemblage | Question réglée | Fiche |
|---|---|---|---|
| PRO-PIPE-GEN | Générateurs paramétriques | Quelle fonction fabrique quelle pièce | [generateurs-parametriques.md](generateurs-parametriques.md) |
| PRO-PIPE-ORG | Organisation des fichiers | Où vit chaque chose, ce qui est banni | [organisation-des-fichiers.md](organisation-des-fichiers.md) |
| PRO-PIPE-RIG | Rig et animation | Quel axe tourne, à quelle vitesse | [rig-et-animation.md](rig-et-animation.md) |
| PRO-PIPE-RENDU | Rendu et budgets | Combien de secondes, de triangles, de mégaoctets | [rendu-et-budgets.md](rendu-et-budgets.md) |
| PRO-PIPE-PLAN | Plan de construction | Dans quel ordre, avec quelle preuve | [plan-de-construction.md](plan-de-construction.md) |

## Ce que l'on voit et entend

Des roues qui se touchent sur leur cercle primitif et tournent en sens inverse, des tiges qui sortent de leur fût sans le traverser, des pieds qui restent où ils se sont posés. Le son n'est pas produit ici : les cycles fixent l'image de chaque choc (talon, butée, frappe), sur laquelle le son doit tomber, et les modèles portent leurs points d'émission de vapeur.

## État constaté à la rédaction

| Élément | Emplacement | État |
|---|---|---|
| Générateurs de la V1 | `personnages/0417/v1/lib.py` | Gardés comme étude de matière |
| 0417 V2 | `personnages/0417/v2/` | Corps entier, 3,56 millions de triangles, pas encore exportable |
| Atelier commun | `production/atelier/` | Formes, organes, pivots, export, contrôle |
| Manquent | | Bras à n axes, créature depuis fiche, filetage, niveaux de détail |

L'atelier évolue pendant la rédaction : en cas d'écart, le code fait foi pour les signatures, le canon pour les chiffres.

## Règles et constantes appliquées

R-M01 à R-M04 et R-M08 (machines complètes, roues en prise, rendements, démontage). R-B01 et R-B02 (aucun maillage ni matière d'origine vivante). R-D01 à R-D03 (trois échelles, trois plans, mouvements). R-P01 à R-P05. K-M01 à K-M06 (modules, entraxes, dents, rendements, filets, rivets). K-H01 à K-H07 pour les vérins. K-C01 et K-C05 pour le 0417.
