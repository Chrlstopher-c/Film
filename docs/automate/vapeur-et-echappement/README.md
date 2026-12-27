# Circuit vapeur, échappement et condenseur (AUT-VAP)

## Rôle

Ce circuit prend la vapeur de l'accumulateur et la fait travailler dans le tronc, sur les deux pistons du multiplicateur, seul endroit du 0417 où elle pousse (R-M05). Il rejette ce qui est usé par trois cheminées qui disent l'effort, le danger et le repos (K-C06). Il distille enfin une partie de cette vapeur pour refroidir la tête, de sorte que l'esprit dépend du travail du corps.

## Schéma de fonctionnement

```mermaid
flowchart TB
    P["Poste : injection à 16 bar"] --> A["Accumulateur : 6,5 kg d'eau"]
    A -->|"détendeur, 8 bar effectifs"| R["Robinet de marche"]
    R --> D["Tiroir et navette"]
    D --> M["Deux pistons du multiplicateur"]
    M -->|"huile à 80 bar"| H["Membres"]
    D -->|"bouffées"| E["Pot de détente, 1,3 bar"]
    E --> T["Turbine de la dynamo"]
    T --> F["Cheminée de fer"]
    A -->|"au-delà de 17 bar"| C["Cheminée de cuivre et sifflet"]
    E --> K["Peigne condenseur"]
    K --> B["Bâche à condensats"]
    B -->|"poussée des coups"| Q["Réservoir de tête"]
    Q -->|"retour en bronze"| B
    B -->|"trop-plein et air"| L["Cheminée de laiton"]
    A -->|"surplus, purge au poste"| G["Dalle du poste"]
    Q -->|"évaporation"| V["Couronne du crâne"]
```

La logique tient sans aucune pièce qui tourne en continu : la charge d'huile commande les pistons, leur balancier commande le tiroir, chaque coup pousse l'eau vers la tête. À l'arrêt, tout s'arrête, sauf les pertes.

## Interfaces

| Sens | Ce qui passe | Autre sous-système |
|---|---|---|
| Entrée | Vapeur à 16 bar, 1 kg facturé pour 0,76 kg utiles (K-P08) | [bras d'injection](../../energie/poste-de-recharge/bras-d-injection.md) |
| Entrée | Vapeur détendue à 8 bar effectifs | [accumulateur](../energie-embarquee/accumulateur-vapeur.md) |
| Sortie | Poussée et va-et-vient | [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) |
| Sortie | Vapeur usée à 1,3 bar, 30 W électriques au plus (K-E15) | [dynamo d'échappement](../energie-embarquee/dynamo-d-echappement.md) |
| Sortie | Eau distillée, 60 g/h à évaporer (K-T02) | [couronne et chemise d'eau](../tete/couronne-et-chemise-d-eau.md) |
| Entrée | Traction de commande issue des cames | [relais et commande](../regulateur/relais-et-commande.md) |
| Appui | Platine, colliers, berceau de la cuve | [cage et berceau dorsal](../ossature/cage-et-berceau-dorsal.md) |
| Entretien | Graisse, ramonage, rodage | [plan de graissage](../entretien-et-pannes/plan-de-graissage.md) |

## Assemblages

| Code | Assemblage | Idée |
|---|---|---|
| AUT-VAP-DISTRIB | [Distribution et tiroirs](distribution-et-tiroirs.md) | Pompe sans manivelle, qui ne bat que si un membre consomme |
| AUT-VAP-CHEMIN | [Cheminées dorsales](cheminees-dorsales.md) | Trois voix : clapet qui bat, sifflet, goutte |
| AUT-VAP-COND | [Condenseur et retour d'eau](condenseur-et-retour-d-eau.md) | La tête est remplie par les coups du piston |
| AUT-VAP-SOUP | [Soupapes et purges](soupapes-et-purges.md) | Tare à 17 bar, fusible, épreuve aux robinets |
| AUT-VAP-COU | [Tuyauterie du cou](tuyauterie-du-cou.md) | Dix conduites sans vapeur vive |

## Ce que l'on voit et entend à l'image

À 10 m : trois tuyaux de hauteurs inégales dans le dos, le plus haut, en fer, coiffé d'un clapet qui bat en bouffées rondes. La cadence dit l'effort : silence à l'arrêt, un « clac » par seconde en travail courant, trois à pleine force, et un boitement « clac, clac-clac » propre au 0417.

À 1 m : le peigne d'ailettes sur le côté gauche, noir et mouillé près de la prise, givré plus loin ; le collier de spires de cuivre autour du cou ; à la poitrine, la plaque des trois cadrans et, sous elle, la jauge d'eau de tête.

À 10 cm : plombs de la Fonderie, chiffres de la bague de passage, traits gravés sous le collier du cuivre, un par cri de soupape.

Sons, du grave au aigu : coup sourd du pot, claquement du tiroir, clapet du fer, gargouillis de la bâche, sifflet à 3 000 Hz.

## Règles et constantes appliquées

- **R-M01, R-M09** : chaque assemblage a sa source, son rejet, son entretien et ses pannes visibles et audibles.
- **R-M02, R-M03, K-M01, K-M02** : secteurs en module 2 et compte-coups en module 0,5, sens inverses par engrènement.
- **R-M04** : la dynamo et la montée d'eau prélèvent sur le piston et le pot, sans rien créer.
- **R-M05, R-M06, R-M07** : vapeur au tronc, fin mouvement électrique, commande par came et câble.
- **R-M08, R-M10** : vannes d'isolement, soupape, manomètre et purges.
- **R-V01, R-V04** : laiton pour mesurer, cuivre pour conduire ; toute vapeur a une bouche identifiée.
- **R-S02** : glace, soupape et compte-coups portent numéro et plomb.
- **K-H01, K-H02, K-C06, K-C07, K-E07, K-E08** : huile, multiplicateur, cheminées, cadran, cuve et isolation.

### Les chiffres qui tiennent ensemble

- Une charge : 0,76 kg de vapeur, 26,6 Wh, 77 s à 600 W ou 160 s à mi-force (K-E03 à K-E06).
- Cadence à pleine force : trois coups de 25 mL par seconde, soit 75 mL d'huile par seconde (local).
- Recharge : 0,76 kg par arrêt (K-P08). Huit arrêts apportent 6,1 kg pour 3,3 kg tirés au travail : 2,8 kg à purger par jour.
- Eau de tête : 0,5 L pour 8 h (K-T04), journée de 12 h (K-A02), donc 240 g à distiller en route.
- Sûreté : soupape à 17 bar, fusible vers 23,5 bar (local), rouge dès 16 (K-C07).
