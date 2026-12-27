# AUT-OSS-EPAU : Épaules suspendues

[Ossature](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

Porter les bras, amortir la prise d'une charge et la rendre visible. La ceinture n'est pas un cadre fermé : ce sont deux consoles, chacune pivotant sur un axe qui court d'avant en arrière, à 60 mm de la couture (local), et posée sur un ressort. Sous le poids, l'épaule descend. Les trois mouvements du bras appartiennent à [l'épaule du bras](../bras/epaule.md). Masse : 4,5 kg (K-C02).

**Cinq questions (R-M01).** Source : le poids porté. Transformation : un ressort. Mouvement : basculement de quelques degrés. Rejet : un peu de chaleur entre lames et rondelles. Entretien : graisse minérale entre les lames chaque cinquaine, coup d'œil à la réglette à chaque prise de poste.

## Principe et calcul

La platine de bras est à 260 mm de la couture, soit 200 mm du pivot ; le ressort à 140 mm, soit 80 mm du pivot. L'effort du ressort vaut donc 2,5 fois la charge en bout.

Chaque épaule doit tenir seule 100 kg (K-H05), coefficient dynamique 1,5 (local).

| Côté | Charge en bout | Moment au pivot | Effort au ressort | Flèche au ressort |
|---|---|---|---|---|
| Droit, bras de 14 kg | 1 472 + 137 = 1 609 N | 322 N·m | 4,02 kN | 6,2 mm (650 N/mm) |
| Gauche, bras de 17 kg | 1 472 + 167 = 1 639 N | 328 N·m | 4,10 kN | 7,8 mm (525 N/mm) |

Pour 100 kg posés sans choc : 981 × 2,5 = 2 452 N. L'épaule droite descend de 2 452 / 650 × 2,5 = 9,4 mm, la gauche de 2 452 / 525 × 2,5 = 11,7 mm. Soit environ un millimètre par dizaine de kilogrammes, et 2 mm d'écart entre les côtés : chargé des deux bras, le 0417 se tient de travers.

**Charge en avant.** La charge tend aussi à faire piquer la console. Bras tendu, à 560 mm du milieu des paliers (local) : 1 472 × 0,56 = 824 N·m. Les deux paliers, écartés de 120 mm, reprennent 824 / 0,12 = 6,9 kN, plus 1,2 kN de charge verticale, soit 8,1 kN sur le plus chargé. Coussinet Ø 25 × 25 : 13 MPa, pour 15 admis en oscillation lente (local).

**Charge de côté.** Bras écarté, le moment dépasse de loin le ressort : l'étrier de butée prend alors la charge, à 9 mm de flèche.

## Pièces

### AUT-OSS-EPAU-01 Console droite

| Champ | Valeur |
|---|---|
| Fonction | Relier l'axe à la platine du bras droit. 0,75 kg |
| Matière | Caisson d'acier au creuset, couvercle de laiton (K-M07) |
| Cotes (mm) | Section 40 × 60 × 2, longueur 220 (local) |
| Liaison | Deux oreilles sur l'axe EPAU-03, coupelle d'appui sous la face basse |
| Mouvement | 2,7° sous 100 kg, 6° en butée |
| Usure visible | Couvercle rayé par les caisses posées dessus, liseré de suie |
| Son | Choc net à la prise de charge |
| Défaillance | Fissure au droit de la coupelle : ligne d'huile qui s'ouvre quand il porte (R-M09) |

Au pivot, le module vaut 6 440 mm³ : 322 000 / 6 440 = 50 MPa. La pièce est dimensionnée pour la raideur.

### AUT-OSS-EPAU-02 Console gauche

| Champ | Valeur |
|---|---|
| Fonction | Même office, gabarit de série III. 0,95 kg |
| Matière | Deux flasques de fer noir et entretoises rivées |
| Cotes (mm) | Flasques 220 × 60 × 4, écart 32 ; rivets Ø 6 (K-M06) |
| Liaison | Sur l'axe EPAU-03, patin trempé contre la lame haute |
| Mouvement | 3,4° sous 100 kg |
| Usure visible | Patin creusé, flasques polis par la chaîne d'un ancien outil |
| Son | Frottement rauque du patin |
| Défaillance | Entretoise desserrée : les flasques s'écartent, la console vrille |

### AUT-OSS-EPAU-03 Axes de suspension

| Champ | Valeur |
|---|---|
| Fonction | Pivot de chaque console. 0,6 kg les deux |
| Matière | Acier au creuset rectifié |
| Cotes (mm) | Ø 25 foré à 18, portées de 25, entraxe des paliers 120 |
| Liaison | Traversent les chapes des demi-caissons, bagues ROUL-05, écrou carré goupillé |
| Mouvement | Oscillation de 7° au plus |
| Usure visible | Croissant poli en bas, graisse noire en bourrelet |
| Son | Muet ; couine à sec |
| Défaillance | Palier sec : l'épaule reste basse après dépose, puis remonte d'un coup |

### AUT-OSS-EPAU-04 Pile de rondelles coniques (droite)

| Champ | Valeur |
|---|---|
| Fonction | Ressort de série VII. 0,45 kg avec sa coupelle et sa tige |
| Matière | Acier trempé, tige-guide polie |
| Cotes (mm) | Sept rondelles Ø 50 × 25 × 2, cône 1,4, opposées une à une ; hauteur libre 23,8 (local) |
| Liaison | Entre la coupelle de la console et un siège vissé au caisson |
| Mouvement | 0,9 mm par rondelle au choc maximal |
| Usure visible | Bords bleuis, anneaux luisants au contact |
| Son | Tintement clair et étagé à la prise de charge |
| Défaillance | Rondelle fendue : l'épaule perd 1 mm et la pile grésille |

La raideur d'une rondelle est prise à 4,5 kN/mm (local), soit environ 650 N/mm pour sept en série.

### AUT-OSS-EPAU-05 Ressort à lames (gauche)

| Champ | Valeur |
|---|---|
| Fonction | Ressort de série III. 0,65 kg |
| Matière | Acier à ressort, bride de fer |
| Cotes (mm) | Trois lames, largeur 40, épaisseur 5, porte-à-faux 100, extrémités étagées |
| Liaison | Encastré dans le caisson gauche par deux vis carrées Ø 10 |
| Mouvement | Flèche de 7,8 mm au choc |
| Usure visible | Poli de glissement entre lames, rouille sur les chants |
| Son | Crissement gras, puis vibration brève à la dépose |
| Défaillance | Lame maîtresse rompue : l'épaule tombe sur sa butée et n'en remonte plus |

k = n × E × b × t³ / (6 × L³) = 3 × 210 000 × 40 × 5³ / (6 × 100³) = 525 N/mm. Contrainte : 6 × F × L / (n × b × t²) = 6 × 4 096 × 100 / 3 000 = 819 MPa, pour 1 000 admis (local).

### AUT-OSS-EPAU-06 Étriers de butée et réglettes

| Champ | Valeur |
|---|---|
| Fonction | Arrêter la descente, interdire le rebond, afficher le poids. 0,6 kg la paire |
| Matière | Acier forgé, garniture de cuivre, réglette de laiton émaillée |
| Cotes (mm) | Étrier 30 × 8, jeu bas 9 au ressort ; réglette 30 mm lisible |
| Liaison | Vissé au caisson, chevauche la console ; aiguille solidaire de la console |
| Mouvement | L'aiguille parcourt 1 mm par dizaine de kilogrammes, gravée de 0 à 150 |
| Usure visible | Cuivre maté, émail ébréché vers le chiffre 100 |
| Son | Coup mat en butée : le voisinage sait qu'il force |
| Défaillance | Aiguille tordue : la réglette ment |

L'étrier gauche se gradue à part, sa raideur étant autre. En butée latérale, il reprend environ 8 kN.

### AUT-OSS-EPAU-07 Platines de bras

| Champ | Valeur |
|---|---|
| Fonction | Recevoir le bâti de chaque bras. 0,5 kg les deux |
| Matière | Acier dressé ; plaque d'adaptation à gauche |
| Cotes (mm) | Cadre évidé 160 × 125 × 4 à quatre bossages ; vis Ø 8, entraxe 120 × 90 à droite, 130 × 100 à gauche (local) |
| Liaison | Rivée au bout de la console, pion de centrage Ø 12 |
| Mouvement | Aucun |
| Usure visible | Traces de clé, rondelles neuves sur vis anciennes |
| Son | Claquement sec si une vis prend du jeu |
| Défaillance | Vis étirée : le bras bâille de 2 mm et tremble en bout |

Vis hautes, bras tendu : 824 / 0,09 / 2 = 4,6 kN chacune, soit 125 MPa sur 36,6 mm².

## Montage dans l'ordre

1. Aléser les chapes des deux demi-caissons après leur couture.
2. Glisser les axes dans les consoles et leurs bagues.
3. Monter les rondelles à droite, les lames à gauche, sans précharge.
4. Poser les étriers, régler le jeu à 9 mm avec une cale.
5. Poser les bras, repères de pion alignés.
6. Mettre l'aiguille à zéro, bras pendants, puis graver à la charge étalon.

## Pannes et réparation de fortune

- Rondelle fendue : rondelle plate et ressort d'une vieille soupape ; épaule plus dure.
- Lame rompue : demi-lame bridée en travers, charge limitée à 40 kg (local).
- Coussinet sec : une burette de 100 mL à 0,4 th (K-A09), payée de sa poche.

Voir [usure visible](../entretien-et-pannes/usure-visible.md).

## Pour la 3D

[Générateurs](../../production/pipeline/generateurs-parametriques.md) pour rivets, vis et pile de rondelles (R-P04). Un paramètre « kilogrammes » par épaule pilote la descente, la flèche et l'aiguille ; au choc, deux rebonds amortis en 0,3 s. Les épaules sont un canal d'expression (R-B05) : on lit le poids avant de voir la charge.

## Un détail qui raconte

Sous les trois lames gauches, une quatrième, courte, qui ne figure sur aucun plan. Elle n'entre en contact qu'au-delà de 5 mm, plus que n'en prennent 100 kg posés : elle ne retient que les à-coups. Le poinçon est celui de la quatrième équipe de chauffe : un cadeau, pris sur une vieille grille de foyer (R-B07).
