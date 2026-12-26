# SOC-FOND : La Fonderie

[Canon](../../00-canon/03-constantes.md) · [Règles](../../00-canon/02-regles.md) · [Lexique](../../00-canon/04-lexique.md)

## Rôle

La Compagnie Générale de la Fonderie et des Vapeurs coule les Ouvrés, leur vend la chaleur, écrit leur dette et récupère leur métal. Elle se tient pour leur mère et en donne des preuves : aucune grille arrêtée faute de fonds depuis 38, une braise allumée à chaque seuil, une carte à chaque anniversaire de coulée. La facture de ces soins est inscrite au livret, ligne par ligne, avec exactitude.

## Schéma de fonctionnement

```mermaid
flowchart TD
    CONS["Conseil des Sept Cheminées : tarifs"] --> GER["Gérance : ordres en plaques frappées"]
    GER --> COUL["La Coulée : corps neufs"]
    GER --> REP["La Reprise : corps froids ou saisis"]
    GER --> CPT["Bureaux de compte : livrets, matricules, soifs"]
    GER --> RES["Réseau : postiers et vanniers"]
    GER --> NOUV["Bureau des Nouvelles : cartes de chauffe"]
    COUL -->|"4 202 th au livret"| CPT
    CPT -->|"solde du jour"| RES
    CPT -->|"solde de l'an"| NOUV
    CPT -->|"liste des quarante jours"| REP
    REP -->|"métal pesé, disques rabotés"| COUL
```

## Interfaces

| Sens | Ce qui passe | Vers ou depuis |
|---|---|---|
| Entrée | Tarifs et commandes de fournée | [Gouverner Hautfourneau](../../politique/gouverner-hautfourneau.md), [actionnaires](../../bestiaire/noblesse-de-la-verriere/actionnaires-de-porcelaine.md) |
| Sortie | Corps neufs, dette de naissance | [Machines de la coulée](../../bestiaire/machines-de-la-coulee/README.md), [salle de coulée](../../ville/interieurs/salle-de-coulee.md) |
| Sortie | Lignes de dette, intérêts | [Livret](../economie/livret-et-calcul-de-la-dette.md) |
| Sortie | Demandes, recours | [Formulaires](../../politique/administration-et-formulaires.md), [tribunaux](../../crime-et-justice/tribunaux.md) |
| Entrée | Corps froids, insolvables | [Fourgon](../../bestiaire/ordre-et-police/fourgon-de-refonte.md), [Huissier](../../bestiaire/ordre-et-police/huissier-de-chaleur.md), [rites de mort](../../croyances/rites-de-mort.md) |

## Assemblages P3

| Code | Fiche | Question |
|---|---|---|
| SOC-FOND-HIST | [Histoire](histoire.md) | Comment un atelier coopératif est-il devenu une mère à factures ? |
| SOC-FOND-HIER | [Hiérarchie et services](hierarchie-et-services.md) | Qui fait quoi, et avec quels mots ? |
| SOC-FOND-COUL | [Coulée et dette de naissance](coulee-et-dette-de-naissance.md) | Que doit-on avant le premier pas ? |
| SOC-FOND-REF | [Procédure de refonte](procedure-de-refonte.md) | Comment un corps rentre-t-il, et que vaut-il ? |
| SOC-FOND-SYMB | [Symboles et livrées](symboles-et-livrees.md) | À quoi reconnaît-on la maison ? |

## Ce que l'on voit et entend à l'image

- La devise « RENTREZ AVANT D'ÊTRE FROID. » au fronton des halles, avec sous elle un trait de scie.
- Une lanterne à braise à chaque porte de la compagnie, seule tache orange d'une rue en Purge (R-V02).
- Des agents qui disent « la maison », « nos coulés », « rentré ».
- Le bruit sec d'une presse à cartes : une nouvelle toutes les quatre secondes.
- Aux alcôves, des cartes de fer-blanc enfilées sur un fil, qui tintent quand on ferme le volet.

## Ce que la compagnie défend, et ce qu'elle tait

Elle a un argument solide : un corps froid qu'on ne ramasse pas se fend, se fait dépecer, et son métal manque à la coulée suivante. Elle tait le prix du neuf facturé pour des pièces d'occasion. Les familles ont tort sur un point : garder un mort au-delà de ses trente heures coûte une cuve à quelqu'un.

## Règles et constantes appliquées

R-B01, R-B02, R-M01, R-M08, R-S01, R-S02, R-S03, R-S05, R-V02, R-D06 ; K-A01 à K-A09, K-C05, K-E09, K-E13, K-E14, K-M01, K-M02, K-P07, K-P08, K-V01. Toute autre valeur est marquée (local).
