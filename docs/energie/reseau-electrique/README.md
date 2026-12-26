# ENE-ELEC Réseau électrique à courant continu

Domaine : énergie de la cité. Constantes : [03-constantes.md](../../00-canon/03-constantes.md). Règles : [02-regles.md](../../00-canon/02-regles.md).

## Rôle

Le réseau donne aux 77 800 postes (K-P07), aux lampes et aux Ouvrés scellés leur courant continu à 110 V (K-N07). Personne ne sait élever ni abaisser une tension continue : on transporte donc l'énergie en vapeur et on la transforme au bout de la rue, dans 172 salles de dynamos (local). Ce qui reste après les postes va surtout à la lumière, qui s'éteint quand les râteliers tirent trop.

## Pourquoi une salle par quartier

La chute de tension d'un départ, charge répartie sur toute sa longueur, vaut ΔU = ρ × L × I / S, avec ρ = 1,75 × 10⁻⁸ Ω·m (local) et une barre aller et une barre retour. Une salle vend 500 kW, soit 4 350 A à 115 V au tableau (local), répartis sur huit départs de 500 mm² (local) : 544 A chacun.

| Longueur du départ | Chute | Tension au bout | Conséquence |
|---|---|---|---|
| 250 m | 4,8 V | 110,2 V | Le poste charge ses caisses à plein |
| 500 m | 9,5 V | 105,5 V | Sous les 108 V de fin de charge : caisses incomplètes |
| 1 000 m | 19 V | 96 V | Un volt de marge avant que le coupe-ligne du poste lâche, à 95 V |

D'où la règle de la Fonderie (local) : **postes et arcs à moins de 250 m d'une salle, filaments à moins de 500 m, gaz au-delà et en hauteur**. Porter 1 MW à 500 m avec 5 V de chute demanderait 32 000 mm² de cuivre, soit 283 t. Un tuyau de Veine coûte moins cher.

## Le compte d'une salle

| Poste du bilan | Calcul | Valeur |
|---|---|---|
| Vapeur reçue | 860 t/h (K-N09) / 172 | 5 t/h à 10 bar |
| Courant produit | 10 kg de vapeur par kWh | 500 kW |
| Postes rattachés | 77 800 / 172 (K-P07) | 452 |
| Râteliers, moyenne | 452 × 0,87 kW | 395 kW |
| Râteliers, pointe | 452 × 1,1 kW (K-P04) | 497 kW |
| Reste en moyenne pour la ville | 500 − 395 | 105 kW |
| Reste à la pointe | 500 − 497 | 3 kW |

Sur toute la cité : 86 MW installés (K-P07). La marge n'existe que parce que les râteliers ne sont pas tous au maximum à la fois. À la relève du soir (K-A02), les postes garnissent leurs quatre lignes ensemble et les rues perdent leurs lampes à l'heure où elles servent.

## Schéma de fonctionnement

```mermaid
flowchart LR
    VEINE["Veine 10 bar"] --> MOT["Moteur compound"]
    MOT --> DYN["Dynamo 115 V"]
    MOT -->|"vapeur à 0,2 bar"| COND["Serpentins sous le pavé"]
    COND -->|"condensats"| RET["Retour à la Chaudière-mère"]
    DYN --> TAB["Tableau de marbre"]
    TAB --> DEP["Huit départs sous tube à bitume"]
    DEP -->|"250 m"| POSTE["Postes de recharge"]
    DEP -->|"250 m"| ARC["Lampes à arc"]
    DEP -->|"500 m"| FIL["Filaments, fixes, treuils"]
    DEP --> BORNE["Bornes à câble traîné"]
    GAZ["Gaz des fours à coke"] --> LG["Lanternes hautes et rues lointaines"]
    DEP -.->|"fuites par la terre"| FER["Veines rongées"]
```

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entre | Vapeur à 10 bar (K-N06, K-N09) | [Veines et capillaires](../reseau-vapeur/veines-et-capillaires.md), [vannes](../reseau-vapeur/vannes.md) |
| Entre | Gaz d'éclairage | [Arrivée du charbon](../charbon-eau-cendres/arrivee-du-charbon.md) |
| Sort | 110 V, 10 A par poste | [Alimentation du poste](../poste-de-recharge/alimentation-du-poste.md), [râtelier](../poste-de-recharge/ratelier-a-batteries.md) |
| Sort | Courant des Ouvrés scellés | [Portes](../../bestiaire/fixes/portes-et-concierges.md), [horloges](../../bestiaire/fixes/horloges-publiques.md) |
| Sort | Lumière et treuils | [Allumeurs](../../bestiaire/volants/allumeurs-de-lampes.md), [guetteurs de brume](../../bestiaire/volants/guetteurs-de-brume.md), [Œil de rue](../../bestiaire/ordre-et-police/oeil-de-rue.md) |
| Sort | Câble traîné | [Fouisseur de cendre](../../bestiaire/rampants/fouisseur-de-cendre.md) |
| Sort | Condensats et chaleur | [Purges et dilatation](../reseau-vapeur/purges-fuites-et-dilatation.md) |
| Subit | Piquages clandestins | [Souffleurs](../../societe/factions/souffleurs.md) |

## Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| ENE-ELEC-DYN | Dynamos de district | Une salle qui tourne à la cadence d'un balancier et dérègle ceux qui y travaillent | [dynamos-de-district.md](dynamos-de-district.md) |
| ENE-ELEC-CAB | Câbles et tableaux | Des barres couchées dans le bitume, un compteur qu'on pèse | [cables-et-tableaux.md](cables-et-tableaux.md) |
| ENE-ELEC-ECL | Éclairage public | La couleur d'une lampe donne la distance à la salle | [eclairage-public.md](eclairage-public.md) |
| ENE-ELEC-PAN | Pertes et pannes | Le courant qui s'échappe mange le fer des voisins | [pertes-et-pannes.md](pertes-et-pannes.md) |

## Ce que l'on voit et entend

- Des bandes de pavé noir et fumant au milieu de la neige : les serpentins des salles.
- Un battement sourd à 2,5 coups par seconde sous les pieds, doublé d'un sifflement aigu au soupirail.
- Des lampes blanches près d'une salle, jaunes au bout de la rue (R-V02).
- À la relève, des rues entières qui baissent, puis s'éteignent dans un ordre toujours identique.

## Règles et constantes appliquées

Constantes : K-N06, K-N07, K-N09, K-P03 à K-P07, K-A02, K-C05, K-E12, K-G02, K-V04, K-V05, K-M01 à K-M06.

Règles : R-M01, R-M02, R-M04, R-M06, R-M07, R-M09, R-M10, R-B01, R-B02, R-B05, R-D03, R-D06, R-V02, R-V04, R-F02, R-F03.
