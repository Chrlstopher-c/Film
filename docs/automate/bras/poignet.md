# AUT-BRAS-POIGNET : Poignet du bras droit

## Fonction
Le poignet fléchit la main de ±60° et la fait tourner de ±90° (local). Il est électrique, sur la [batterie](../energie-embarquee/batterie-nickel-fer.md) de 24 V (K-E10), avec deux moteurs et un différentiel conique de module 1. Aucun moteur n'est réservé à un axe : les deux travaillent à chaque geste. Masse : 1,6 kg (local).

## Principe et calculs

### Le différentiel
Deux roues latérales A et B (z = 30) partagent l'axe de flexion. Deux satellites (z = 18) sont montés sur une cage libre autour de ce même axe ; l'un d'eux porte la main.

- Flexion : f = (θA + θB) / 2. Les deux roues vont ensemble, la cage les suit.
- Rotation de la main : r = (θA − θB) / 2 × 30 / 18. Les roues s'opposent, les satellites tournent sur eux-mêmes.

Pour f = ±60° et r = ±90°, la demi-différence vaut 90 × 18 / 30 = 54°, et chaque roue latérale doit couvrir ±114°. Angles primitifs : atan(30/18) = 59,04° et atan(18/30) = 30,96°. Génératrice commune : 0,5 × √(30² + 18²) = 17,5 mm.

### Réduction et couple
Par moteur, trois étages droits : 6 × 6 × 4 = 144. Entraxes : a = 1 × (12 + 72) / 2 = 42 mm, deux fois, puis 1 × (12 + 48) / 2 = 30 mm (K-M02). Rendement 0,96³ = 0,885 (K-M04).

Couple moteur : 6 W / (2π × 30 rad/s) = 31,8 mN·m, soit 4,05 N·m sur chaque roue latérale.
- En flexion : 2 × 4,05 = **8,1 N·m**.
- En rotation : 8,1 × 18 / 30 × 0,96 = **4,7 N·m**.

Vitesse des latérales : 1 800 / 144 = 12,5 tr/min, soit 75°/s. Flexion de 60° en 0,8 s, rotation de 90° en 0,72 s. Les deux moteurs prennent 12 W sur les 45 W alloués aux moteurs du corps (K-E11).

Denture conique : 4,05 N·m à un rayon moyen de 12,4 mm font 327 N ; avec un module moyen de 0,83 et une largeur de 6, σ = 327 / (6 × 0,83 × 0,35) = 188 MPa.

### Ce que les moteurs ne peuvent pas faire
100 kg (K-H05) tenus à 75 mm de l'axe de flexion font 74 N·m, neuf fois le couple disponible. Les dents coniques, trop petites, ne le supporteraient pas non plus. La charge ne passe donc pas par elles : un crabot relie directement la cage à la fourche. Il est commandé par l'huile du coude, sans ordre du régulateur. À 11,5 bar, soit une douzaine de kilos en main, coude à 90°, le piston de Ø 10 vainc ses 90 N et engage. En dessous, les moteurs suffisent (8 N·m / 0,736 N·m par kilo = 11 kg).

Conséquence visible : le 0417 oriente sa main, puis il force. Il ne sait pas faire l'inverse. En rotation, rien ne bloque : une charge saisie de travers pivote jusqu'à pendre sous l'axe.

## Pièces

### AUT-BRAS-POIGNET-01 Moteurs de poignet (deux)

| Champ | Valeur |
|---|---|
| Fonction | donnent le mouvement fin (R-M06) |
| Matière | carcasse de laiton, induit de cuivre émaillé, aimants d'acier, balais de charbon, fils sous tresse d'amiante |
| Cotes (mm) | Ø 36 × 60, arbre Ø 4 ; 6 W, 1 800 tr/min, 24 V |
| Liaison | couchés en travers de l'avant-bras, l'un derrière l'autre, colliers à vis |
| Mouvement | rotation continue dans les deux sens |
| Usure visible | collerette noire de poussière de charbon autour des fenêtres à balais |
| Son | deux bourdons légèrement désaccordés, battement audible quand ils s'opposent |
| Défaillance | balai usé : le poignet avance par hoquets et dévie en diagonale |

### AUT-BRAS-POIGNET-02 Trains réducteurs à trois étages (deux)

| Champ | Valeur |
|---|---|
| Fonction | réduisent 144 fois |
| Matière | pignons d'acier, roues de laiton ajourées |
| Cotes (mm) | module 1 ; 12/72, 12/72, 12/48 ; entraxes 42, 42, 30 ; largeur 8 |
| Liaison | axes Ø 4 entre deux platines vissées |
| Mouvement | deux roues en prise tournent en sens contraire (R-M03) |
| Usure visible | ajours encrassés, flancs des pignons clairs |
| Son | ronron qui monte en hauteur avec la charge |
| Défaillance | dent de pignon cassée : la main saute à chaque tour de ce pignon |

### AUT-BRAS-POIGNET-03 Roues coniques latérales z = 30 (deux)

| Champ | Valeur |
|---|---|
| Fonction | entrées du différentiel |
| Matière | acier au creuset |
| Cotes (mm) | module 1, d = 30, angle primitif 59,04°, largeur 6 |
| Liaison | face à face sur l'axe de flexion, chacune solidaire de la dernière roue d'un train |
| Mouvement | ±114° |
| Usure visible | portée brillante au tiers extérieur des dents |
| Son | frottement doux |
| Défaillance | calage perdu : la main reste de travers au repos |

### AUT-BRAS-POIGNET-04 Satellites z = 18, dont un de sortie

| Champ | Valeur |
|---|---|
| Fonction | le satellite de sortie porte la main ; son jumeau équilibre l'effort |
| Matière | acier au creuset sur coussinets de bronze phosphoreux (K-M07) |
| Cotes (mm) | module 1, d = 18, angle primitif 30,96°, arbre de sortie Ø 14 percé à 10 |
| Liaison | engrènent les deux latérales, jamais entre eux |
| Mouvement | roulent autour de l'axe de flexion et tournent sur leur propre axe |
| Usure visible | le satellite libre est plus usé que prévu : il tourne toujours |
| Son | roulement feutré |
| Défaillance | coussinet ovalisé : la main tremble en fin de rotation |

### AUT-BRAS-POIGNET-05 Cage porte-satellites et flasque de main

| Champ | Valeur |
|---|---|
| Fonction | le corps du poignet : fléchit avec les satellites et présente la flasque |
| Matière | laiton coulé, fourche en fer noirci |
| Cotes (mm) | cage Ø 60 × 34 ; flasque 40 × 40, quatre trous Ø 4 sur cercle Ø 40, goupille Ø 6, passage Ø 10 |
| Liaison | tourillonne dans la fourche d'avant-bras ; reçoit la [paume](../main/paume-et-chassis.md) |
| Mouvement | flexion ±60°, sortie ±90° |
| Usure visible | vert-de-gris au fond, matricule frappé sur la joue (R-S02) |
| Son | claquement sur les butées |
| Défaillance | joue fendue : les coniques désengrènent et crissent |

### AUT-BRAS-POIGNET-06 Crabot de charge

| Champ | Valeur |
|---|---|
| Fonction | raidit la flexion quand le coude force |
| Matière | deux couronnes à dents frontales d'acier, petit piston, ressort |
| Cotes (mm) | 60 dents sur un rayon de 30 ; piston Ø 10, ressort de rappel 90 N, course 2 |
| Liaison | une couronne sur la cage, l'autre coulisse dans la fourche ; piston relié à la chambre de poussée du coude |
| Mouvement | engage au-dessus de 11,5 bar, se retire au ressort |
| Usure visible | dents frontales luisantes sur deux secteurs seulement |
| Son | « tchac » sec juste avant que le coude ne soulève |
| Défaillance | ressort grippé : poignet raide à vide, gestes de planche |

### AUT-BRAS-POIGNET-07 Totalisateur de course

| Champ | Valeur |
|---|---|
| Fonction | suit la position du moteur A et coupe le courant en bout de course |
| Matière | roues de laiton, aiguille d'acier, deux contacts d'argent |
| Cotes (mm) | module 1 ; 12/48, 12/60, 12/72 ; entraxes 30, 36, 42 ; rapport 120 |
| Liaison | sur l'arbre du moteur A, cadran sous un verre au dos de l'avant-bras |
| Mouvement | 91 tours moteur font 273° d'aiguille |
| Usure visible | graduations noircies, verre étoilé |
| Son | deux tics aux extrémités |
| Défaillance | contact encrassé : le moteur force en butée et sent le vernis chaud |

## Montage dans l'ordre
1. Monter les trains entre leurs platines, contrôler les entraxes au pied à coulisse, tourner à la main : aucun point dur.
2. Présenter les deux latérales, puis les satellites dans la cage ; caler le jeu conique à 0,1 par rondelles.
3. Poser la couronne mobile du crabot et son piston, raccorder au coude.
4. Coucher les moteurs, engager les pignons, serrer les colliers.
5. Mettre l'aiguille du totalisateur à mi-cadran, poignet droit, main de face.
6. Enfiler le câble électrique de la main par le satellite percé, boulonner la flasque.

## Pannes et réparation de fortune
- **Balai usé** : tailler un charbon dans une barre de foyer, le roder au collecteur.
- **Un moteur mort** : la main part en diagonale, à la fois fléchie et tournée, à demi-vitesse. Le 0417 compense en se plaçant de biais.
- **Dent cassée sur une roue de 72** : dent rapportée en laiton, brasée et reprise à la lime ; quelques jours.
- **Crabot qui ne sort plus** : fermer sa prise et rappeler la couronne avec un fil ; le poignet ne tiendra plus de charge.

## Pour la 3D
Engrenages droits et coniques paramétriques, module 1 (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Capot ajouré côté dos : les deux latérales et les satellites se voient à 1 m. Rig : deux angles pilotes seulement, θA et θB, dont flexion et rotation se déduisent par les formules ci-dessus. Moteurs à 144 fois θ, flous au-delà de 20 tr/min à l'image ; crabot, translation de 2 mm ; aiguille à θA × 144 / 120.

## Un détail qui raconte
Le satellite libre est neuf, d'un acier plus clair que son jumeau, et porte un numéro limé. Le 0417 a roulé un an avec une seule pièce de ce côté, la charge de travers. La seconde vient d'un tiroir des Souffleurs, et n'a jamais été portée à son livret.
