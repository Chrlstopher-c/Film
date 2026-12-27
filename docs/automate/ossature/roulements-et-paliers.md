# AUT-OSS-ROUL : Roulements et paliers

[Ossature](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

Laisser tourner sans laisser jouer : la couronne de virage entre bassin et tourelle, les quatre axes de la colonne, les paliers des épaules. Un chauffeur pique dans le tas devant lui et jette sur le côté, dans l'ouverture du foyer : son buste pivote de 35° de chaque côté (local) sans que les pieds bougent. Masse : 2,0 kg (K-C02).

**Cinq questions (R-M01).** Source : aucune en propre ; la couronne est entraînée par l'élan des bras. Transformation : un ressort spiral emmagasine une part de cet élan et la rend. Mouvement : rotations et oscillations. Rejet : chaleur de frottement, graisse usée. Entretien : à la prise de poste, les crans du [plan de graissage](../entretien-et-pannes/plan-de-graissage.md) sur chaque graisseur ; couronne lavée au pétrole lampant à chaque saison.

## Principe et calcul

**Paliers lents, donc paliers lisses.** Les axes oscillent de quelques degrés sous forte charge : une bille y marquerait sa piste. Ils portent sur du bronze phosphoreux (K-M07). La couronne tourne large sous charge faible : elle roule sur billes.

**Compression de la colonne.** La chaîne tire le buste vers le bas : sa tension charge les axes autant que le poids. Au pire cas, 5,24 kN de chaîne et (106,5 + 100) × 9,81 × 1,25 = 2,53 kN de poids : environ 7,8 kN. Deux portées de 20 × 20 de chaque côté du joint : 7 800 / 800 = 9,8 MPa, pour 15 admis (local). Sans compter la chaîne, on aurait dimensionné trois fois trop petit.

**L'axe.** Creux, Ø 20 extérieur, Ø 14 intérieur. Flexion : 7,8 / 2 kN × 20 mm = 78 N·m ; module 597 mm³ ; 131 MPa. Double cisaillement : 7 800 / 320 = 24 MPa.

**La couronne.** Charge axiale Fa = (106,5 + 100 + 4) × 9,81 × 1,25 = 2,58 kN. Moment de renversement M = 1 000 N·m (local). La piste est pleine : 102 billes, une porteuse de 8 mm et une entretoise de 7,9 en alternance. Bille la plus chargée, contact à 45° : Fa / (z × sin 45°) + 4M / (z × D × sin 45°), avec z = 51 porteuses et D = 0,26 m : 72 + 427 = 499 N. Admis pour une bille de 8 en gorge : 20 × 8² = 1 280 N (local). Marge 2,6.

**Le rappel.** Raideur 30 N·m par radian (local). À 35°, soit 0,611 rad : 18 N·m et 5,6 J emmagasinés. Le ressort en rend 4,5 environ, jamais plus qu'il n'a reçu (R-M04). Lame de 25 × 2,5 : contrainte 6 × 18 300 / (25 × 2,5²) = 703 MPa ; longueur utile E × I / k = 210 000 × 32,5 / 30 000 = 228 mm.

## Pièces

### AUT-OSS-ROUL-01 Couronne de virage

| Champ | Valeur |
|---|---|
| Fonction | Porter tout le haut du corps et le laisser pivoter. 0,9 kg |
| Matière | Deux pistes d'acier trempé, 101 billes d'acier, une de laiton |
| Cotes (mm) | Cercle des billes Ø 260, billes Ø 8 et 7,9, pistes 8 × 7, passage central Ø 160 |
| Liaison | Piste basse vissée aux deux demi-bassins, piste haute à la tourelle ; douze vis fendues par piste |
| Mouvement | ± 35°, butées dans la tourelle |
| Usure visible | Bourrelet de graisse noire, secteur avant droit plus brillant |
| Son | Roulement continu, grain par grain, sous le bruit de la pelle |
| Défaillance | Bille écaillée : un cran audible et un à-coup toujours au même angle (R-M09) |

La couronne est la seule grande pièce d'un seul tenant sous la couture : c'est sur elle que les deux moitiés se dressent.

### AUT-OSS-ROUL-02 Ressort de rappel

| Champ | Valeur |
|---|---|
| Fonction | Ramener le buste de face. 0,15 kg |
| Matière | Lame d'acier à ressort enroulée en spirale, barillet de laiton |
| Cotes (mm) | Lame 25 × 2,5 × 228 ; barillet Ø 90 × 30 (local) |
| Liaison | Centre claveté sur la tourelle, bout accroché au demi-bassin droit, à côté du passage central |
| Mouvement | Armé dans les deux sens par un double taquet |
| Usure visible | Spires bleuies, taquet maté |
| Son | Ronronnement montant à l'armement, soupir au retour |
| Défaillance | Lame cassée : le buste reste de travers et il se replace avec les pieds, en raclant |

### AUT-OSS-ROUL-03 Axes de colonne

| Champ | Valeur |
|---|---|
| Fonction | Charnières des quatre étages ; goupilles de la couture au niveau du dos. 0,5 kg les quatre |
| Matière | Acier au creuset, portées polies |
| Cotes (mm) | Ø 20 / Ø 14, longueur 100 |
| Liaison | Traversent demi-vertèbre basse gauche, haute gauche, haute droite, basse droite ; tête carrée d'un côté, écrou goupillé de l'autre |
| Mouvement | Fixes dans la paire basse, la paire haute oscille |
| Usure visible | Portée matée côté arrière, rainure de graissage encrassée |
| Son | Craquement sec si la graisse manque |
| Défaillance | Axe cisaillé : l'étage glisse de côté, la chaîne saute du croissant |

L'âme creuse sert de réserve de graisse : quatre trous de 3 mm (local) la mènent aux portées.

Chasser les quatre axes, c'est séparer le 0417 en deux sur toute la hauteur du dos.

### AUT-OSS-ROUL-04 Coussinets de colonne

| Champ | Valeur |
|---|---|
| Fonction | Seule surface qui s'use par dessein. 0,28 kg les seize |
| Matière | Bronze phosphoreux coulé puis alésé (R-V01) |
| Cotes (mm) | Intérieur Ø 20, paroi 1,5, longueur 20, rainure en huit ; jeu neuf 0,05, limite 0,30 (local) |
| Liaison | Chassés à la presse dans les demi-vertèbres |
| Mouvement | Oscillation de 15° |
| Usure visible | Jaune vif là où il porte, brun ailleurs ; bavure de limaille au bord |
| Son | Muet neuf, clappement usé |
| Défaillance | Coussinet tourné dans son logement : trou de graissage bouché, grippage, dos figé |

Les demi-vertèbres de fer ont reçu des coussinets à collerette, plus épais de 2 mm à l'extérieur, pour rattraper le vieux perçage.

### AUT-OSS-ROUL-05 Bagues d'épaule

| Champ | Valeur |
|---|---|
| Fonction | Paliers des deux [consoles](epaule-ceinture-scapulaire.md). 0,12 kg les quatre |
| Matière | Bronze phosphoreux |
| Cotes (mm) | Intérieur Ø 25, paroi 1,5, longueur 25 |
| Liaison | Chassées dans les chapes des demi-caissons, arrêtées par une vis pointeau |
| Mouvement | Oscillation de 7° |
| Usure visible | Ovale en bas, là où le poids appuie toujours |
| Son | Couinement à la dépose de charge |
| Défaillance | Bague fendue : l'épaule claque avant de descendre |

Charge maximale : 8,1 kN sur 625 mm², soit 13 MPa.

### AUT-OSS-ROUL-06 Graisseurs à chapeau

| Champ | Valeur |
|---|---|
| Fonction | Pousser la graisse : un quart de tour du chapeau, une dose. 0,05 kg |
| Matière | Laiton 70/30 moleté, ressort de rappel à cran |
| Cotes (mm) | Chapeau Ø 14, hauteur 18, filet à 55° (K-M05) |
| Liaison | Vissés : un par axe de colonne, deux sur la couronne, un par axe d'épaule, soit huit |
| Mouvement | Le chapeau descend à mesure qu'il se vide |
| Usure visible | Molette polie par les doigts ; un chapeau vissé à fond signale l'oubli |
| Son | Cran sec à chaque quart de tour |
| Défaillance | Chapeau perdu : la limaille entre, bouchon de fortune en fil de cuivre enroulé |

## Montage dans l'ordre

1. Chasser coussinets et bagues à la presse, trous de graissage en face.
2. Aléser en ligne les demi-pièces assemblées.
3. Garnir la piste basse, poser les billes en alternance, celle de laiton en dernier.
4. Coiffer de la piste haute, régler le jeu par cales de clinquant.
5. Accrocher le ressort, buste de face, sans tension.
6. Enfiler les axes, goupiller, remplir, visser les chapeaux.

## Pannes et réparation de fortune

- Billes manquantes : sacrifier des entretoises pour garder les porteuses, jamais moins de 45 (local), charge réduite.
- Coussinet fini : clinquant de laiton roulé autour de l'axe, bon cinq jours.
- Ressort cassé : riveter un œil neuf au bout de la lame, deux rivets Ø 3 (K-M06).

Voir [plan de graissage](../entretien-et-pannes/plan-de-graissage.md) et [trousse de l'Ouvré](../entretien-et-pannes/trousse-de-l-ouvre.md).

## Pour la 3D

[Générateurs](../../production/pipeline/generateurs-parametriques.md) : billes en instances, vis et graisseurs partagés (R-P04). La tourelle tourne de − 35° à 35° avec un léger dépassement au retour. Cycle de pelletage : 2 s (local), armement lent à la charge, détente au jet. Billes visibles seulement porte de visite ouverte.

## Un détail qui raconte

Une seule entretoise est en laiton. Plus petite d'un dixième, elle ne porte rien, tant que la couronne est saine. Quand la graisse sort pailletée d'or, c'est que les pistes ont pris du jeu et que la charge l'atteint. Les chauffeurs disent alors, sans rire, que leur voisin devient riche : il est temps de lui payer la graisse.
