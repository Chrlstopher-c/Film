# AUT-JAMBE-GENOU : Genoux

## 2. Fonction
Le genou droit plie, freine, se verrouille à l'huile et remonte le barillet (K-E14). Le genou gauche ne reçoit aucune huile : il tient parce que sa bielle a dépassé le point mort.

## 3. Principe et calculs
**Vérin droit.** Alésage 32 mm, 6 434 N à 80 bar (K-H01, K-H03), levier 45 mm (local) : 290 N·m. Flexion 0 à 110° : course 2 × 45 × sin 55° = 74 mm, 59 mL.

**Jusqu'où plier.** En appui, le genou s'écarte de la verticale d'environ 430 × sin (θ/2). Le vérin tient 145 kg jusqu'à θ = 56°. Avec 100 kg en main (K-H05), la limite sur une seule jambe tombe à 32° : un 0417 chargé monte les jambes presque droites, et s'agenouille toujours sur la droite, à vide, la gauche étendue sur le côté.

**Tenir ne coûte rien.** Robinet fermé, l'huile est prise au piège et ne consomme aucune vapeur. Elle fuit pourtant : 0,5 mL/min (local), soit 0,6 mm de tige, environ 0,8° par minute.

**Remontage.** Une crémaillère de module 1 (K-M01), portée par la tige, tourne un pignon z = 12 (d = 12). Sur une foulée, les deux flexions du genou (appui puis balancement) font 54 mm, soit 1,43 tour. L'arbre monte la cuisse à cette vitesse et la réduction se fait après, au bassin : le jeu des renvois mange deux degrés sur 500, et non sur un.

| Étage | z1 / z2 | m | a = m (z1 + z2) / 2 (K-M02) | Rapport |
|---|---|---|---|---|
| 1, 2, 3 identiques | 12 / 96 | 0,5 | 27 mm | 8 |

Rapport 512. La sortie entraîne le flexible Ø 4 qui monte à la [prise de marche](../regulateur/barillet-et-remontage.md), à la nuque, sur l'arbre du pignon de clé : un tour de flexible vaut un tour de clé. Par foulée : 1,43 / 512 = 0,0028 tour. À 2 160 foulées par heure : 6,1 tours de clé, soit 0,9 tour de barillet. Le régulateur consomme 40 tours en 30 h, soit 1,33 à l'heure (K-E13, K-E14) : une heure de marche rend 4,6 h de ressort, et 6 h 30 de marche remontent un barillet vide. Ressort à mi-course, le flexible demande 0,56 N·m, soit 0,0099 J par foulée ; avec 0,96³ (K-M04) et 0,9 de cliquet (local), la crémaillère fournit 0,012 J, soit 0,23 N. Le remontage pèse 27 J à l'heure : l'huile le paie sans que l'accumulateur le sente, mais elle le paie (R-M04).

**Bielle gauche.** Un ressort à boudin logé dans la cuisse pousse une bielle sur une manivelle de 40 mm (local) solidaire de la jambe. Tendu, l'axe de la bielle passe 3 mm derrière celui du genou : la précharge de 300 N presse la butée avec 0,9 N·m, et le poids du corps en ajoute. Ressort : fil Ø 5, enroulement Ø 32, 12 spires, k = G d⁴ / (8 D³ n) = 15,8 N/mm. À 32° il est comprimé de 21 mm, force 634 N, contrainte 510 MPa, énergie 9,9 J, rendue pour retendre la jambe.

## 4. Pièces

### AUT-JAMBE-GENOU-01 Vérin et axe de genou droit

| Champ | Valeur |
|---|---|
| Fonction | Plier, tendre, porter |
| Matière | Laiton 70/30, tige acier au creuset, segments de fonte, amiante graphitée |
| Cotes (mm) | Alésage 32, tige 14, course 74 ; axe Ø 20, coussinets de 25, 8 MPa sous 8 kN |
| Liaison | Corps sur la cuisse, tige sur la manivelle de jambe |
| Mouvement | 0 à 110° |
| Usure | Tige brillante sur 45 mm, coussinet noir |
| Son | Souffle à la flexion, coup sourd en butée |
| Défaillance | Segment usé : le genou fond lentement sous la charge |

### AUT-JAMBE-GENOU-02 Robinet d'appui

| Champ | Valeur |
|---|---|
| Fonction | Fermer, dériver ou alimenter le vérin |
| Matière | Tiroir d'acier rodé dans un corps de laiton |
| Cotes (mm) | Tiroir Ø 10, course 4 ; soupape tarée à 95 bar, manomètre 0 à 120 bar, purge (local, R-M10) |
| Liaison | Sur la cuisse, deux tuyaux de cuivre, vanne d'isolement (R-M08) |
| Mouvement | Trois positions, commandées par câble |
| Usure | Verre du manomètre rayé, levier poli |
| Son | Claquement net à la fermeture |
| Défaillance | Grain de cendre sous le tiroir : le genou ne verrouille plus |

### AUT-JAMBE-GENOU-03 Crémaillère

| Champ | Valeur |
|---|---|
| Fonction | Changer la course du vérin en rotation |
| Matière | Acier au creuset trempé, glissières de bronze |
| Cotes (mm) | Module 1, longueur 90, largeur 8 |
| Liaison | Vissée sur la chape de tige, visible sur la face externe |
| Mouvement | Translation de 74 au plus, 54 cumulés par foulée |
| Usure | Flancs polis sur la zone de marche, neufs sur la zone d'agenouillement |
| Son | Râpement léger, deux fois par pas |
| Défaillance | Dent cassée ou cendre tassée : saut, puis barillet oublié ; 30 h avant l'arrêt |

### AUT-JAMBE-GENOU-04 Pignon à roue libre et arbre de cuisse

| Champ | Valeur |
|---|---|
| Fonction | Ne transmettre que la flexion, monter la rotation à la hanche |
| Matière | Acier ; rochet de laiton à 24 dents |
| Cotes (mm) | Pignon z 12, renvoi conique z 16 / z 16 module 1, arbre Ø 6 |
| Liaison | Deux paliers de bronze, fourreau de cuivre contre la suie |
| Mouvement | Un cran pour 1,6 mm de crémaillère ; rien à l'extension |
| Usure | Bec de cliquet arrondi |
| Son | Cliquetis de clé qu'on tourne, à chaque flexion |
| Défaillance | Ressort de cliquet cassé : silence, et plus de remontage |

### AUT-JAMBE-GENOU-05 Réducteur de bassin

| Champ | Valeur |
|---|---|
| Fonction | Diviser par 512, couper l'effort si le flexible coince |
| Matière | Platines et roues laiton, pignons acier |
| Cotes (mm) | 3 étages 12 / 96, m 0,5, entraxe 27 ; boîte 130 × 70 × 30 ; embrayage à friction 0,8 N·m, au-dessus des 0,74 que demande le ressort plein |
| Liaison | Seconde roue libre à l'entrée ; en sortie, carré de 4 du flexible qui remonte le dos jusqu'à la [prise de marche](../regulateur/barillet-et-remontage.md) |
| Mouvement | Trois engrènements extérieurs : sortie de sens contraire à l'entrée (R-M03), renvois montés en conséquence |
| Usure | Poussière de friction autour du disque |
| Son | Grésillement de l'embrayage quand le flexible coince |
| Défaillance | Friction grippée : l'arbre casse sa goupille |

Sans la seconde roue libre, le balancement de hanche pousserait contre le cliquet du barillet et tordrait l'arbre.

### AUT-JAMBE-GENOU-06 Boîte à ressort et bielle gauches

| Champ | Valeur |
|---|---|
| Fonction | Verrouiller sans huile, rappeler la jambe |
| Matière | Tube de fer riveté, ressort en acier au creuset, bielle forgée |
| Cotes (mm) | Boudin 5 × 32 × 12 spires, bielle 110, manivelle 40, course 40 (local) ; flexion 0 à 70° |
| Liaison | Tube pivotant sur un tourillon de cuisse, bielle goupillée à la jambe |
| Mouvement | Repos à −2°, contre la butée |
| Usure | Lumière d'inspection noire de graisse, bielle brillante aux œils |
| Son | « Gloung » du ressort à chaque retour |
| Défaillance | Spire cassée : le genou bat librement, le chauffeur marche jambe raide en la cerclant |

### AUT-JAMBE-GENOU-07 Gâchette de point mort

| Champ | Valeur |
|---|---|
| Fonction | Casser le verrou gauche juste avant de lever le sabot |
| Matière | Bec d'acier, tringle de fer Ø 6 |
| Cotes (mm) | Bec 40, tirage 12 |
| Liaison | Tringle depuis la pointe articulée du sabot gauche |
| Mouvement | À l'image 3, pousse la bielle de 4 mm en avant de l'axe |
| Usure | Encoche dans la bielle, à force de coups |
| Son | Petit « tac » avant chaque pas gauche |
| Défaillance | Tringle tordue : le genou reste droit, le sabot racle |

## 5. Montage dans l'ordre
1. Axe et coussinets, puis vérin droit ; contrôler 74 mm de course.
2. Crémaillère sur la tige, pignon, roue libre ; tourner à la main avant de fermer le fourreau.
3. Réducteur sur platine, friction réglée au peson.
4. Gauche : comprimer le boudin à la presse, goupiller la bielle, relâcher.
5. Gâchette réglée sabot à plat : 1 mm de jeu (local).

## 6. Pannes et réparation de fortune
- Dent cassée : remontage à la clé carrée de 9 mm, 40 tours (K-E14), en attendant.
- Robinet fuyant : engager le [crochet de station](suspension-et-recuperation.md).
- Boudin fatigué : ajouter une rondelle de calage de 5 mm sous le ressort.

## 7. Pour la 3D
Denture par les [générateurs](../../production/pipeline/generateurs-parametriques.md) : z 12, 96 (m 0,5), z 16 coniques, crémaillère m 1. Animer la crémaillère sur la courbe du genou, le pignon seulement à la montée. À gauche, le ressort se raccourcit à vue dans sa lumière.

## 8. Un détail qui raconte
Le longeron gauche porte quatre trous taraudés bouchés à la vis, exactement au gabarit d'une crémaillère. La série III remontait aussi quelque chose par ce genou. Le numéro de la pièce retirée a été limé.
