# VIL-INT-HAIE : Le poste de la Haie

Constantes : K-B02, K-E09, K-N06, K-V04, K-V05, K-M05, K-M06, K-P02. Règles : R-M01, R-M02, R-M07, R-M09, R-M10, R-S01, R-F02, R-F06.

## Fonction
Loger les six membres du [peloton](../../bestiaire/ordre-et-police/peloton-de-surveillance.md) entre deux rondes et compter qui entre dans la [tour tiède](tour-tiede.md). La Compagnie l'a bâti en 92, l'année de l'ordre des quarante jours, contre la tour : des déclarés morts y dorment, et il faut savoir lesquels. La tour-lanterne est dans l'axe de la rue des Rivets : ses éclipses se lisent sur 60 m, sous les 90 m de visibilité (K-V05).

## Plan coté (mm)

```
 façade ouest, à l'angle du Puisard
   tour-lanterne 19 500 à x −3 600
   six stalles sans porte, 950 × 2 300, entraxe 1 050, de x −1 780 à 3 470
   galerie blindée au-dessus, saillie 1 100 sur consoles
        intérieur vu des stalles seulement ; emprise 9 000 × 15 000 × 19 500
```

## Énergie et calcul
**L'arbre.** Un arbre mural Ø 24 passe à hauteur de taille derrière les stalles. Chaque membre s'y accouple ; il entraîne sa pompe d'huile, la came de marche débrayée. Sans ce brassage, l'huile fige à −9 °C (K-V04). Six pompes de 25 W (local) à 0,75 tour par seconde font 32 N·m, sous les 60 N·m de la goupille de rupture.

**La machine.** Une machine à vapeur de 0,3 kW au pied de la tour, sur un Capillaire à 4 bar (K-N06), prend 12 kg à l'heure (local). Son échappement chauffe le fond des stalles : 12 kg condensés rendent 7,5 kW, au-delà des 1,7 kW que perdent six cuves dehors (local). La compagnie paie.

**Entre deux rondes.** Les cuves tiédissent de 8 h à 20 h. Avant chaque ronde, les six vont au poste de recharge du coin, six arrêts de 4 minutes (K-P02), priorité sur la file. L'injection est inscrite au livret de chaque membre.

**Cinq questions (R-M01).** Source : Capillaire. Transformation : cylindre, manivelle, arbre. Mouvement : pompes, lanterne, marteau. Rejet : chaleur au dos des stalles, condensat au caniveau. Entretien : le graisseur de la galerie, à chaque changement d'équipe.

## Pièces

### VIL-INT-HAIE-01 Stalle et accouplement
| Champ | Valeur |
|---|---|
| Fonction | Tenir un membre debout, couplé et prêt à partir |
| Matière | Tôle noire rivée, manchon à crabots, butée de fonte |
| Cotes (mm) | 950 × 2 300, profondeur 700 ; manchon Ø 60 sur l'arbre Ø 24 |
| Liaison | Cadres boulonnés à l'ossature, vis à tête carrée (K-M05) |
| Mouvement | Le membre recule, le crabot prend au premier tour |
| Usure visible | Deux traces de volet sur les joues, huile en flaque au fond |
| Son | Choc du crabot, puis ronflement de pompe |
| Défaillance | Crabot ébréché : la stalle claque à chaque tour et réveille la rue |

### VIL-INT-HAIE-02 Arbre mural et machine
| Champ | Valeur |
|---|---|
| Fonction | Brasser l'huile de six corps |
| Matière | Arbre d'acier, paliers de bronze, cylindre de fonte, volant |
| Cotes (mm) | Arbre Ø 24 × 6 300 ; cylindre Ø 90, course 150 ; volant Ø 700 ; rivets Ø 6 au pas de 18 (K-M06) |
| Liaison | Palier à chaque stalle ; vanne d'isolement, soupape, manomètre et purge (R-M10) |
| Mouvement | 45 tours par minute |
| Usure visible | Volant à découvert au pied de la tour, bielle polie, suif sur les paliers |
| Son | Halètement régulier qu'on entend depuis la tour tiède |
| Défaillance | Goupille cassée : les stalles au-delà restent figées, l'huile s'épaissit |

### VIL-INT-HAIE-03 Galerie blindée
| Champ | Valeur |
|---|---|
| Fonction | Voir sans être vu |
| Matière | Tôle d'acier 4, meurtrières vitrées, consoles de fonte |
| Cotes (mm) | 5 500 × 1 100 ; meurtrières de 300 × 60, à 3 000 |
| Liaison | Sur six consoles au-dessus des stalles |
| Mouvement | Volet intérieur à coulisse |
| Usure visible | Verre rayé là où le veilleur essuie, neige tassée sur le dessus |
| Son | Coulisse sèche quand un volet s'ouvre |
| Défaillance | Meurtrière givrée : le veilleur sort sur la coursive et se fait voir |

### VIL-INT-HAIE-04 Bobine des mandats et marteau
| Champ | Valeur |
|---|---|
| Fonction | Raviver le ruban que porte le chef de ligne |
| Matière | Bobine de cuivre, enclumette, marteau à came |
| Cotes (mm) | Bobine Ø 300 ; ruban de 4 800, 800 mandats au pas de 6 |
| Liaison | Derrière la galerie, tringle depuis l'arbre |
| Mouvement | Le marteau écrase les trous rayés, puis un poinçon frappe le nouveau |
| Usure visible | Cuivre écrouie en écailles, matricules frappés sur d'anciens |
| Son | Coups rapprochés, puis un coup seul |
| Défaillance | Ruban cassé : tout le monde passe jusqu'au soir |

### VIL-INT-HAIE-05 Tour-lanterne
| Champ | Valeur |
|---|---|
| Fonction | Appeler l'Huissier ou le fourgon, montrer les encoches |
| Matière | Fer en treillis, lentille, volet battant, came, tringles apparentes, volet rouge |
| Cotes (mm) | 19 500 ; lentille Ø 400 ; volet 500 × 500 |
| Liaison | Sur massif ; tringles descendant à la machine |
| Mouvement | Volet battant selon la came choisie ; volet rouge qui tombe à dix encoches (local) |
| Usure visible | Molette aux crans usés, verre enfumé, rouille aux nœuds |
| Son | Battement de tôle à la cadence du message |
| Défaillance | Came folle : faux appel, fourgon dans une rue vide |

## Métier et dette
Les six sont endettés au même tarif que ceux qu'ils contrôlent. Le veilleur de galerie inscrit les passages à la tour tiède sur des bordereaux envoyés par tube. La Compagnie a raison sur un point : une rue sans compte laisse la tour se remplir de prises volées. Le perdant est le corps dont le matricule tombe sur la bande : 9,6 s de peigne à la poitrine, puis le timbre ou rien. Plaque sur la tour : « LANTERNE ROUGE : RESTEZ OÙ VOUS ÊTES. »

## Ce que l'on voit et entend
Six joues noires ouvertes, six corps immobiles de 210 kg, leurs volets à plat ; au-dessus, les fentes éclairées ; à gauche la tour qui bat. Toit : six tuyères, la quatrième refaite en cuivre, réservoir, treuil, cloche, séchoir à volets. On repeint la tôle à chaque fournée. Un seuil-bascule sonne sous qui s'avance.

## Montage, dans l'ordre
1. Massifs et tour. 2. Ossature des stalles. 3. Arbre aligné au cordeau, paliers. 4. Machine, purge. 5. Galerie, bobine. 6. Lanterne, came réglée au signal du quartier.

## Pannes et réparation de fortune
Capillaire coupé : braseros devant les stalles et pompes à bras, une heure sur deux. Lanterne éteinte : un coursier court à l'Étude. Seuil faussé : on le cale au coin de bronze.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : arbre, crabots, rivets, tuyères ; six stalles à usure différente. Cycles : arbre à 45 tours/min, volant, volet de lanterne, marteau. Ancres : poste `metier='haie'` (six), interaction `fiche`.

## Un détail qui raconte
La cinquième stalle a une cale de 20 mm sous la butée, que seul le cinquième membre de la file accepte. Elle vient d'un prédécesseur plus grand, parti à la refonte, et personne n'a pensé à la retirer.
