# VIL-INT-COURS : Le tableau des cours

Constantes : K-A09, K-V04, K-V05, K-M01, K-M02, K-M06. Règles : R-M01, R-M02, R-M07, R-M09, R-F02, R-F12, R-D06.

## Fonction
Afficher le prix légal de dix marchandises sans que personne ne le choisisse au guichet. Haut de 8,8 m, encastré dans le pignon est de la [Halle au Seau](halle-au-seau.md), il se lit depuis la chaussée. La cause est une querelle de craie (local) : des prix écrits à la main changeaient entre la file et le comptoir. La Fonderie a fait poser un tableau que seul le poids des réserves déplace, puis elle en a taillé les cames.

## Principe et calcul
Cinq plateaux de pesée longent le mur nord, chacun à deux casiers et deux fléaux : dix réserves, dix fils d'acier. L'équilibre se fait dans la fosse sous le plateau, par un pendule de fonte. Un levier en fosse tire le fil, qui fait tourner un secteur denté, la came et, par un second étage, le tambour d'un poids témoin : réserve vide, poids à 5 m ; réserve double, poids à 0,6 m. L'énergie vient de la marchandise qu'on pose. Aucune conduite n'arrive au tableau.

**La came.** Au repère, le prix vaut 1 ; à moitié vide, 1,5 ; au crochet nu, la vente s'arrête ; au double de la réserve, 0,8, jamais moins. La pente montante est de 1 par réserve entière, la pente descendante de 0,2 : cinq fois plus lente. L'acheteur paie l'écart.

**La course.** Le fil avance de 220 mm quand la réserve passe de vide à double. Le secteur tourne de 90°, la came de 300°, le tambour du témoin de 3,5 tours : le poids parcourt 4,4 m. Entre +20 °C et −25 °C (K-V04), un fil de 30 m raccourcit de 16 mm, soit 7 % de sa course : sans réglage au tendeur, le gel afficherait des réserves plus pleines et des prix plus bas.

**Cinq questions (R-M01).** Source : le poids des réserves. Transformation : fléau, fil, secteur, came, palpeur. Mouvement : un cran de tambour. Rejet : frottement aux poulies, claquement. Entretien : le graisseur de la halle, à la relève du matin, au suif minéral.

## Pièces

### VIL-INT-COURS-01 Fil et poulies
| Champ | Valeur |
|---|---|
| Fonction | Porter la position du plateau jusqu'au pignon |
| Matière | Câble d'acier, poulies de bronze sur axes d'acier, tendeur à vis |
| Cotes (mm) | Câble Ø 3 ; poulies Ø 120 ; jusqu'à 30 000 de long |
| Liaison | Chapes rivées Ø 6 (K-M06) sous les fermes |
| Mouvement | Va-et-vient lent de 220 mm au plus |
| Usure visible | Gorges polies, givre en chapelet les matins froids |
| Son | Chant aigu quand un seau tombe sur le plateau |
| Défaillance | Câble sauté d'une gorge : la ligne reste au dernier prix, on peut vendre à côté |

### VIL-INT-COURS-02 Secteur et came d'escargot
| Champ | Valeur |
|---|---|
| Fonction | Changer une masse en prix |
| Matière | Secteur d'acier, pignon de laiton, came de bronze (K-M07) |
| Cotes (mm) | Secteur module 4, rayon primitif 200 (25 dents sur 90°) ; pignon de 30 dents, d = 120, entraxe 260 (K-M02) ; came Ø 500 |
| Liaison | Axe sur deux paliers dans une cage à découvert, côté halle |
| Mouvement | La came tourne de 300° au plus, rayon croissant en escargot |
| Usure visible | Bord limé par un tricheur, puis frappé au poinçon de la Fonderie |
| Son | Grincement court, denture sèche |
| Défaillance | Came desserrée : le prix saute d'un coup, file qui gronde |

### VIL-INT-COURS-03 Palpeur et tambours à chiffres
| Champ | Valeur |
|---|---|
| Fonction | Écrire le prix en grand |
| Matière | Tige à galet, rochet, deux tambours de tôle émaillée, voyant de laiton |
| Cotes (mm) | Tambours Ø 400 ; chiffres de 240, lisibles à 60 m (K-V05) |
| Liaison | Galet rappelé sur la came par ressort ; rochet dans la plaque de ligne |
| Mouvement | Un cran de 36° par chiffre ; le voyant bascule quand la vente s'arrête |
| Usure visible | Émail écaillé sur les chiffres 1 et 5, qui reviennent le plus |
| Son | Un « clac » par saut, entendu de la chaussée |
| Défaillance | Ressort cassé : le tambour tombe au plus haut, personne n'achète |

### VIL-INT-COURS-04 Témoins de fonte
| Champ | Valeur |
|---|---|
| Fonction | Montrer la réserve à qui ne lit pas les chiffres |
| Matière | Poids de fonte creux à oreilles, tambour, roue et pignon d'acier, tringles rondes |
| Cotes (mm) | 200 × 200 × 120, 6 kg ; tambour Ø 400 ; roue de 84 et pignon de 20 au module 4, entraxe 208 ; course 4 400 |
| Liaison | Roue sur l'axe de la came ; poids pendu au tambour, coulissant sur deux bagues de bronze |
| Mouvement | Balancement lent après chaque pesée |
| Usure visible | Tringles brillantes entre 1 et 3 m, rouille au-dessus |
| Son | Tintement quand deux poids se frôlent |
| Défaillance | Bague grippée : réserve pleine affichée vide, on crie à l'accapareur |

## Les dix lignes
Houille, huile, graisse, eau, boulons, fer, cuivre, laine de laitier, clé de 9, genou de série VII. La plaque de l'eau est à sa place, son tambour est soudé à 0,1 th le demi-litre et sa came manque : la conduite ne pèse rien, et la citerne vend pendant les coupures au même prix.

## Métier et dette
Personne ne tient le tableau. Le graisseur est endetté, sa journée lui est inscrite et il règle les dix tendeurs à la relève ; les étaliers paient le graissage sur leur loyer de place. La Fonderie, propriétaire, gagne à la pente de la came. Le perdant est celui qui arrive en fin de marché avec l'anse vide et lit 1,5 fois le repère.

## Ce que l'on voit et entend
De la chaussée, dix lignes de chiffres blancs sous un fronton de tôle. De la halle, l'envers : secteurs, cames, palpeurs et dix poids à dix hauteurs. Un saut de tambour fait lever la tête à toute la file.

## Montage, dans l'ordre
1. Deux colonnes de fonte dans la baie. 2. Cages des cames et paliers. 3. Tambours à chiffres et témoins, puis fronton. 4. Poulies le long des fermes. 5. Fils tendus, chaque ligne réglée au poids étalon de la halle avant la pose du plomb.

## Pannes et réparation de fortune
Câble rompu : épissure à manchon, prix écrit à la craie sur la plaque en attendant, et la craie recommence la querelle. Came poinçonnée deux fois : l'Huissier l'emporte, la ligne ferme.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : dents module 4, tambours, poulies, poids. Dix lignes différentes par l'émail et la suie. Animation : saut de 36° en 0,3 s (non bouclé), poids qui oscillent de 40 mm puis se posent. Ancres : un panneau par ligne, interaction `lire_cours`.

## Un détail qui raconte
Sous la came de la houille, une seconde came est pendue à un clou, limée en escargot plus doux. Un étalier l'a taillée sur une plaque de récupération. Il ne l'a jamais montée, et le graisseur la dépoussière quand même.
