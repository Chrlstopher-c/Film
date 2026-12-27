# VIL-INT-HALLE : La Halle au Seau

Constantes : K-A01, K-A09, K-N06, K-N07, K-V02, K-V04, K-M05, K-M06. Règles : R-M01, R-M02, R-M09, R-D02, R-S01, R-F03, R-F11, R-A20.

## Fonction
Mettre la houille, l'huile et la petite pièce à l'abri de la neige, à côté de l'eau qui les apporte. La [vie de rue](../vie-de-rue/marches-huile-et-charbon.md) décrit les étals, le tambour, le fléau et la balance interdite ; cette fiche décrit le bâtiment qui les couvre, au bord du quai de la Gueuse, sous le premier plancher de l'[Étage de Cendre](../strates/etage-de-cendre.md). Une halle à charbon fermée s'emplit de poussière et de fumée de brasero : tout le volume est fait pour les chasser par le haut.

## Plan coté (mm)

```
                    mur nord : cinq plateaux de pesée
   bas-côté (haut 13 000)      nef centrale (haut 21 000)     bas-côté (haut 11 000)
   [étal][étal]           <------ allée 8 400 ------>         [étal][étal] |  pignon est
   [étal][étal]             kiosque d'Eudoxie au centre       [étal][étal] |  baie 7 600 × 9 000
   == auvent, retrait 1 600 ==  porte 4 800  == auvent, retrait 1 600 ==
                                  quai de la Gueuse
              longueur 28 800, profondeur 17 400, hauteur 21 000
```

## Air, eau et lumière
- **Ventilation** : deux ventilateurs Ø 1 800 au lanterneau, sur le 110 V (K-N07). Chacun tire 10 m³/s contre 60 Pa avec un rendement de 0,5 : 1,2 kW. La halle contient environ 7 500 m³ (local), renouvelés en un peu plus de six minutes.
- **Neige** : 500 m² de toit à 100 kg/m² (local) font 50 t, portées par huit colonnes de fonte et trois piles de brique.
- **Eau** : les colonnes sont creuses et descendent la fonte du toit au canal. À −9 °C (K-V04) elle gèlerait dedans et fendrait la fonte : un réservoir de toit, rempli au retour de condensats d'un Capillaire (K-N06), y verse de l'eau tiède à chaque relève.
- **Lumière** : le lanterneau, des vitres noires de suie, la lanterne de chaque étal. La halle n'est pas chauffée ; on s'y tient contre les bacs à bain-marie.

## Pièces

### VIL-INT-HALLE-01 Nef et piles
| Champ | Valeur |
|---|---|
| Fonction | Porter le toit sans poteau dans l'allée |
| Matière | Colonnes de fonte creuses, fermes de fer rivé, piles de brique pleine |
| Cotes (mm) | Colonnes Ø 450, huit ; piles 1 200 de large ; rivets Ø 20 au pas de 60 (K-M06) |
| Liaison | Platines boulonnées à tête carrée (K-M05) sur massifs de brique |
| Mouvement | Aucun ; les fermes glissent de quelques millimètres sur appui de bronze avec le gel |
| Usure visible | Brique noire à 2 m, cercles de rouille au pied des colonnes, lignes de craie au troisième pilier |
| Son | Coups secs de dilatation au petit matin |
| Défaillance | Colonne bouchée par la glace : elle se fend en long et arrose l'étal voisin |

### VIL-INT-HALLE-02 Lanterneau à lames
| Champ | Valeur |
|---|---|
| Fonction | Laisser sortir fumée et poussier, fermer par grand gel |
| Matière | Lames de tôle zinguée, tringle de fer, volant à vis sans fin au pied d'une pile |
| Cotes (mm) | Lames de 1 500 × 220 ; volant Ø 400 ; rotation de 0 à 75° |
| Liaison | Tringle verticale guidée par trois paliers de bronze |
| Mouvement | Trente tours de volant pour ouvrir ; la vis tient les lames sans cliquet (K-M04) |
| Usure visible | Arêtes blanchies, coulures grises sur les vitres |
| Son | Claquement des lames par vent d'est |
| Défaillance | Tringle tordue : la moitié reste ouverte, la neige tombe dans le seau du charbonnier |

### VIL-INT-HALLE-03 Ventilateurs du faîte
| Champ | Valeur |
|---|---|
| Fonction | Empêcher la poussière de houille de s'accumuler |
| Matière | Pales de tôle rivée, moteur à courant continu, grille |
| Cotes (mm) | Ø 1 800, six pales ; arbre Ø 60 ; 240 tours/min (local) |
| Liaison | Cadre boulonné sur la panne faîtière ; câble gainé le long d'une ferme jusqu'à l'interrupteur |
| Mouvement | Rotation continue aux heures de marché |
| Usure visible | Pales bordées de noir, une pale remplacée, plus claire |
| Son | Bourdon grave qui tombe d'un ton quand le district baisse |
| Défaillance | Balais usés : arrêt, fumée qui redescend en une dizaine de minutes (local), étals qui toussent leurs volets |

### VIL-INT-HALLE-04 Rideau de maillons
| Champ | Valeur |
|---|---|
| Fonction | Fermer la porte du quai après la relève |
| Matière | Maillons d'acier en nappe, tambour, chaînes, contrepoids de fonte |
| Cotes (mm) | 4 800 × 4 000 ; rideau et contrepoids de 300 kg chacun (local) ; tambour Ø 300 |
| Liaison | Paliers sur deux piles ; contrepoids en gaine derrière la pile ouest |
| Mouvement | Une manivelle ne vainc que le frottement : 30 s pour un seul corps |
| Usure visible | Maillons polis à hauteur de poignet, deux raccords au fil de fer |
| Son | Averse de métal, puis le choc du poids |
| Défaillance | Chaîne sautée : le rideau reste de biais, on passe en se baissant |

## Métier et dette
Huit places : quatre étals de charbon au seau, deux d'huile, deux de pièces, et la nuit, au fond, l'étal à double fond de Mahaut. Chaque place coûte 1 th par jour (local), inscrit au livret du tenancier. L'argent ne reste pas sous les auvents : il part par tube chez [Eudoxie](../../bestiaire/fixes/caissiere-aux-tubes.md). Les prix montent et descendent au [tableau des cours](tableau-des-cours.md), tiré par les plateaux du mur nord. La Fonderie a raison sur un point : sous toit et sous lanterne, la triche au fléau se voit. Les étaliers ont tort de croire que la halle les protège de l'Huissier, qui entre par la même porte qu'eux.

## Ce que l'on voit et entend
Une grande nef noire entre deux bas-côtés inégaux, le palan qui dépasse du toit, la fumée aspirée entre les lames. Dans l'allée de 8,4 m, les files se croisent autour du kiosque ; les fils d'acier courent au-dessus des têtes. On entend les seaux qu'on pose, les clapets des tubes, les ventilateurs, le rideau à la fermeture.

## Montage, dans l'ordre
1. Massifs et piles. 2. Colonnes, puis fermes rivées depuis un échafaudage roulant. 3. Couverture, chéneaux raccordés aux colonnes. 4. Réservoir et tuyau de retour, essai à l'eau (R-M10). 5. Lanterneau, ventilateurs, câble. 6. Poulies et fils du tableau avant de poser les étals.

## Pannes et réparation de fortune
Courant de district coupé : lames grandes ouvertes, braseros sortis sur le quai. Vitre crevée : plaque de fer-blanc prise à une réclame, lutée au brai. Colonne fendue : collier de fer en deux coquilles et tresse d'amiante.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : fermes rivées, colonnes, lames, maillons. Lointain : trois faîtes de hauteurs différentes ; à 1 m : volant, contrepoids, platines ; à 10 cm : suie, craie, plombs. Cycles : ventilateurs, lames (0 à 75°), rideau de 4 m en 30 s, non bouclé. Ancres porte, file, accroche, chemin ; interaction `marche`.

## Un détail qui raconte
Le palan du pignon a une poulie neuve et une chaîne ancienne. La poulie vient d'un étalier qui s'est cotisé avec les sept autres après une chute de seau ; son matricule est frappé dessus, et il est parti à la refonte la fournée suivante.
