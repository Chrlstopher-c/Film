# AUT-COUT : La couture entre les deux moitiés

[Canon](../../00-canon/03-constantes.md) · [Règles](../../00-canon/02-regles.md) · [Nomenclature](../../00-canon/05-nomenclature.md)

## Rôle

La couture est tout ce qui permet à une moitié de série VII (laiton et acier, an 81, métrique, huile à 80 bar, 24 V) et à une moitié de série III (fer noir, an 52, chaînes et câbles, 12 V, sans huile) de faire un seul 0417 (K-C03). Elle tient les deux demi-châssis, traduit l'énergie de l'un pour l'autre et encaisse leurs désaccords de cote, de raideur et de rythme. Rien n'y est fondu d'un seul tenant : on peut la découdre en une nuit, et aucune des deux moitiés ne marcherait au matin.

Ce n'est pas une pièce mais une liste de compromis. Trois lois la résument (local) :

1. **On ne serre jamais sur du mou.** Les vis portent sur de la porcelaine dure, la toile ne fait qu'étancher.
2. **L'huile reste chez elle.** Un arbre carré et un seul tuyau, celui de la hanche gauche, franchissent le plan.
3. **Le neuf paie l'écart.** Quand les deux côtés ne s'accordent pas, c'est la série VII qui attend, chauffe ou donne son huile.

## Schéma de fonctionnement

```mermaid
flowchart LR
    VII["Moitié série VII : acier, laiton, 80 bar, 24 V"]
    III["Moitié série III : fer noir, chaînes, 12 V"]
    FLAS["FLAS : 22 vis de couture sur porcelaine"]
    ADAP["ADAP : moteur à dents, arbre carré, inverseur 12 V"]
    DESA["DESA : retardeur, peigne, lisse, lèchefrite"]
    CICA["CICA : poinçons, doublante, plomb"]
    VII -->|"charge"| FLAS
    FLAS -->|"charge"| III
    VII -->|"huile et 24 V"| ADAP
    ADAP -->|"rotation 60 tr/min"| III
    ADAP -->|"12 V"| III
    III -->|"retard, jeu, mollesse"| DESA
    DESA -->|"attente imposée"| VII
    FLAS -.->|"fatigue et réparations"| CICA
```

## Interfaces

| Sens | Ce qui passe | Lien |
|---|---|---|
| Entrée | Huile à 80 bar, 75 mL/s au plus à partager | [Multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) |
| Entrée | 24 V de la batterie, plus une prise au dixième élément | [Batterie](../energie-embarquee/batterie-nickel-fer.md) |
| Entrée | Ordres par tringles et fléaux, à travers la fenêtre de couture | [Relais et commande](../regulateur/relais-et-commande.md) |
| Sortie | Arbre carré de 16, 60 N·m, 60 tr/min | [Bras gauche série III](../bras/bras-gauche-serie-iii.md) |
| Sortie | Huile à la hanche gauche, par raccord bâtard | [Hanche](../jambe/hanche.md) |
| Sortie | 12 V à l'œil gauche, à son volet et à sa grille | [Demi-visage gauche](../tete/demi-visage-gauche.md) |
| Appui | Demi-bassins, tourelle, demi-caissons | [Ossature](../ossature/README.md) |
| Appui | Joint de la tête, 17 boulons, traité avec la calotte | [Calotte et plaques](../tete/calotte-et-plaques.md) |
| Entretien | Vis, niveau de bâche, fusible du dard | [Plan de graissage](../entretien-et-pannes/plan-de-graissage.md), [catalogue des pannes](../entretien-et-pannes/catalogue-des-pannes.md) |

## Assemblages P3

| Code | Contenu | Fiche |
|---|---|---|
| AUT-COUT-FLAS | Rives, porcelaines, toile, vis concordantes, pions, couvre-joint | [Flasques et boulonnerie](flasques-et-boulonnerie.md) |
| AUT-COUT-ADAP | Huile en rotation, 24 V en 12 V, raccord et cales | [Adaptateurs d'énergie](adaptateurs-d-energie.md) |
| AUT-COUT-DESA | Débit disputé, jeux, raideurs, bruits, fuites, réglages | [Désaccords mécaniques](desaccords-mecaniques.md) |
| AUT-COUT-CICA | Treize ans de fissures, de reprises et de marques | [Cicatrices et reprises](cicatrices-et-reprises.md) |

## Ce que l'on voit et entend

- **À 10 m** : une ligne verticale du front au bassin. Laiton clair d'un côté, fer mat de l'autre, et dans le dos une rainure de 40 mm ouverte à contre-jour.
- **À 1 m** : le rythme des perçages, trois pas neufs pour quatre anciens ; un arbre carré qui tourne en travers du vide, puis s'arrête.
- **À 10 cm** : collerettes de porcelaine sous les têtes carrées, coulure d'huile brune sur le fer, poinçons numérotés qui ne se suivent pas.
- **Au son** : le miaulement du moteur à dents, le « tac » de l'inverseur toutes les 8 minutes, la droite qui attend puis repart.
- **Émotion** : les deux corps ne s'aiment pas encore. Le neuf démarre trop tôt, l'ancien trop tard ; chacun des réglages est une concession que l'un fait à l'autre, et aucune n'est définitive.

## Règles et constantes appliquées

- **Constantes** : K-C01 à K-C04, K-E10 à K-E12, K-H01, K-H05 à K-H07, K-H09, K-M01 à K-M07, K-A07, K-A09, K-V04.
- **Règles** : R-M01, R-M02, R-M03, R-M04, R-M05 (aucune vapeur à la couture), R-M06, R-M07, R-M08, R-M09, R-M10, R-B07, R-V01, R-V03, R-S02.
