# AUT-JAMBE-CYCLE : Cycle de marche boiteux

## 2. Fonction
Ce cycle fixe les gestes des deux jambes, image par image, à 24 images par seconde, et les organes qui les commandent.

## 3. Principe et calculs
**Le pendule donne le tempo.** Une jambe libre oscille avec T = 2π √(I / M g d). Droite, genou à 35° : I = 3,24 kg·m², T = 1,59 s. Gauche, genou à 18° : I = 4,46, T = 1,64 s (masses réparties, local). La demi-période, 19 à 20 images, est plus lente que la marche voulue : il faut lancer la jambe. La droite part à 108°/s (5,8 J), la gauche à 105°/s mais avec plus d'inertie (7,5 J) et un balancement plus long.

**La came suit le talon.** La came de marche, l'une des 24 (K-C05), fait un tour en 1,6 s, soit 8 alternances du balancier, puis s'arrête. Le talon droit la relâche. Foulée réelle : 40 images, 1,667 s. Sur un sol creux, elle attend : le 0417 reste un instant le pied en l'air au lieu de tomber.

**Mesures.**

| Grandeur | Droite | Gauche |
|---|---|---|
| Talon au sol | image 1 | image 23 |
| Appui | images 1 à 25 (62 %) | 23 à 4 (55 %) |
| Balancement | 26 à 40, 15 images | 5 à 22, 18 images |
| Flexion maximale du genou | 60° | 32° |
| Longueur du pas qui finit sur ce talon | 58 cm | 44 cm |

Double appui : images 23 à 25 et 1 à 4, sept en tout. Foulée 1,02 m, vitesse 0,61 m/s (2,2 km/h), 72 pas par minute. Entre les talons : 22 images puis 18.

**Garde au sol gauche.** Plier à 32° raccourcit la jambe de 420 × (1 − cos 32°) = 64 mm. La chute du bassin en prend 15, la pointe qui pend 26. Restent 23 mm : d'où le fauchage de 7° vers l'extérieur, et l'ennemi personnel du 0417, le rail de 3 cm.

**Table des 40 images.** Angles en degrés : hanche (positive vers l'avant), genou (flexion), cheville (positive quand la jambe penche sur le sabot). D droite, G gauche.

| Im. | D hanche/genou/cheville | G hanche/genou/cheville | Événement |
|---|---|---|---|
| 1 | +28 / 2 / 0 | -8 / -2 / +6 | talon droit : CLAC, détente de came |
| 2 | +26 / 3 / -2 | -9 / -2 / +4 | lame à boudin gauche poussée |
| 3 | +24 / 6 / -4 | -11 / 1 / +1 | gâchette du genou gauche |
| 4 | +23 / 10 / -4 | -12 / 5 / -6 | pointe gauche quitte le sol |
| 5 | +21 / 13 / -2 | -7 / 9 / -8 |  |
| 6 | +19 / 14 / -1 | -3 / 14 / -9 | flexion d'appui droite maximale |
| 7 | +18 / 14 / +1 | +2 / 19 / -10 |  |
| 8 | +16 / 12 / +2 | +7 / 22 / -10 | fauchage gauche 7° |
| 9 | +14 / 11 / +3 | +11 / 25 / -10 |  |
| 10 | +12 / 9 / +4 | +16 / 27 / -10 |  |
| 11 | +10 / 7 / +5 | +19 / 30 / -9 |  |
| 12 | +9 / 6 / +6 | +23 / 31 / -9 |  |
| 13 | +7 / 5 / +6 | +26 / 32 / -8 | genou gauche 32°, garde 23 mm |
| 14 | +5 / 4 / +7 | +28 / 31 / -8 |  |
| 15 | +4 / 4 / +8 | +29 / 29 / -7 |  |
| 16 | +2 / 4 / +8 | +30 / 26 / -7 | hanche gauche au sommet, puis recule |
| 17 | 0 / 3 / +8 | +30 / 23 / -6 | lame droite à 8° |
| 18 | -2 / 3 / +8 | +29 / 19 / -5 |  |
| 19 | -4 / 3 / +8 | +27 / 13 / -3 |  |
| 20 | -5 / 4 / +7 | +25 / 7 / -2 | relance droite ouverte |
| 21 | -7 / 7 / +7 | +22 / 1 / -1 |  |
| 22 | -9 / 11 / +4 | +19 / -2 / 0 | genou gauche repasse le point mort |
| 23 | -10 / 16 / -3 | +17 / -2 / 0 | talon gauche : CLONK |
| 24 | -12 / 22 / -9 | +16 / -2 / 0 |  |
| 25 | -14 / 30 / -12 | +15 / -2 / -2 | pointe droite quitte le sol |
| 26 | -9 / 37 / -11 | +13 / -2 / -3 |  |
| 27 | -4 / 44 / -10 | +12 / -2 / -3 |  |
| 28 | +1 / 50 / -8 | +10 / -2 / -3 |  |
| 29 | +6 / 54 / -6 | +9 / -2 / -2 |  |
| 30 | +11 / 57 / -4 | +8 / -2 / -1 |  |
| 31 | +15 / 59 / -2 | +6 / -2 / 0 |  |
| 32 | +19 / 60 / -1 | +5 / -2 / +2 | genou droit 60°, butée d'huile |
| 33 | +23 / 58 / 0 | +3 / -2 / +3 |  |
| 34 | +26 / 53 / 0 | +2 / -2 / +4 |  |
| 35 | +28 / 47 / +1 | +1 / -2 / +5 |  |
| 36 | +30 / 38 / +1 | -1 / -2 / +6 |  |
| 37 | +31 / 26 / +1 | -2 / -2 / +6 | freinage par l'orifice |
| 38 | +31 / 16 / +1 | -4 / -2 / +7 |  |
| 39 | +30 / 8 / +1 | -5 / -2 / +7 | poussée gauche ouverte |
| 40 | +28 / 3 / +1 | -6 / -2 / +7 | came arrêtée, attend le talon |

## 4. Pièces

### AUT-JAMBE-CYCLE-01 Came de marche

| Champ | Valeur |
|---|---|
| Fonction | Porter les gestes d'une foulée sur trois pistes : lent, courant, forcé |
| Matière | Disques de laiton 70/30 à profils rivés, sur un même manchon (came 14) |
| Cotes (mm) | Rayon de base 14, levée 6, soit Ø 40 au plus ; galets de bronze |
| Liaison | Dans le [cahier de cames](../regulateur/cahier-de-cames.md), entraînée par friction |
| Mouvement | Un tour en 1,6 s puis arrêt |
| Usure | Piste courante creusée, piste forcée presque neuve |
| Son | Ronflement bref sous le capotage, puis silence |
| Défaillance | Méplat sur une piste : le même geste manque à chaque pas de cette allure |

### AUT-JAMBE-CYCLE-02 Détente de talon

| Champ | Valeur |
|---|---|
| Fonction | Annoncer le posé droit et libérer la came |
| Matière | Poussoir d'acier, câble gainé de laiton |
| Cotes (mm) | Poussoir Ø 8, course 3, câble Ø 1,2 |
| Liaison | Du talon droit au bec d'arrêt de l'arbre, par la jambe et la cuisse |
| Mouvement | Tire, puis ressort de rappel |
| Usure | Gaine aplatie derrière le genou |
| Son | « Tic » noyé dans le CLAC |
| Défaillance | Câble rompu : un pas, puis le 0417 s'arrête net, sabot en arrière |

### AUT-JAMBE-CYCLE-03 Tringlerie des distributeurs

| Champ | Valeur |
|---|---|
| Fonction | Porter les levées de came jusqu'au bassin |
| Matière | Tringles d'acier, renvois d'équerre en laiton |
| Cotes (mm) | Tringles Ø 4, course 4, tendeurs à vis carrée |
| Liaison | Le long de la colonne jusqu'aux distributeurs, goupilles Ø 3 |
| Mouvement | Va-et-vient ; rien d'électrique sous le bassin |
| Usure | Guides ovalisés, tringles polies |
| Son | Cliquetis en cascade au démarrage |
| Défaillance | Tendeur déréglé d'un tour : la relance part tard, le pas raccourcit |

### AUT-JAMBE-CYCLE-04 Secteur de poussée gauche

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la poussée gauche à l'image 39 |
| Matière | Secteur d'acier rapporté, deux rivets Ø 3 |
| Cotes (mm) | Secteur de 50°, levée 6 |
| Liaison | Sur le disque d'origine de la came |
| Mouvement | Celui de la came |
| Usure | Arête du raccord qui accroche le galet |
| Son | Double tic à chaque tour |
| Défaillance | Rivet perdu : la gauche ne pousse plus, le 0417 la traîne |

### AUT-JAMBE-CYCLE-05 Manette d'allure

| Champ | Valeur |
|---|---|
| Fonction | Marcher, piétiner, stationner |
| Matière | Levier de fer, secteur de laiton à trois crans |
| Cotes (mm) | Levier 90, à la hanche droite |
| Liaison | Câble vers l'embrayage de la came et les robinets |
| Mouvement | Mû par la main du 0417 ou par le cahier |
| Usure | Peinture de cran disparue, levier luisant |
| Son | Trois clics distincts |
| Défaillance | Cran usé : saut en marche alors qu'il pellette |

### AUT-JAMBE-CYCLE-06 Plaque de réglage

| Champ | Valeur |
|---|---|
| Fonction | Donner à l'ajusteur les jeux des deux séries |
| Matière | Tôle de laiton frappée |
| Cotes (mm) | 80 × 45 × 1 |
| Liaison | Quatre rivets Ø 3 sous le capot de hanche |
| Mouvement | Aucun |
| Usure | Chiffres gauches repoinçonnés deux fois |
| Son | Aucun ; vibre si un rivet manque |
| Défaillance | Illisible : on règle à l'oreille, au rythme 22 et 18 |

## 5. Montage et réglage
1. Engager la came, pistes repérées, sans les tringles.
2. Régler les tendeurs jambe pendante, puis au banc.
3. Armer la détente, frapper le talon : un tour exactement.
4. Marcher dix foulées et écouter l'écart des talons.

## 6. Pannes et réparation de fortune
- Came qui ne repart pas : talonner fort du droit.
- Câble de détente rompu : avancer l'arbre à la main à chaque pas, à deux Ouvrés.
- Gauche sans gâchette : marcher jambe raide, fauchage de 15°.

## 7. Pour la 3D
Appliquer la table telle quelle sur le [rig](../../production/pipeline/rig-et-animation.md), boucle de 40 images, interpolation sans lissage des contacts (images 1 et 23). Bassin : roulis 4°, tombée côté levé. Les cheminées répondent avec deux images de retard (local). Rythme : [rythme et dynamisme](../../image-et-son/son-et-mouvement/rythme-et-dynamisme.md).

## 8. Un détail qui raconte
La hanche gauche monte à 30° puis recule à 17° avant de frapper : le 0417 tâte le sol. Aucune piste de la came neuve ne demande ce retrait ; il vient de la pesanteur et d'un secteur rapporté que personne ne se rappelle avoir riveté. Les chauffeurs du quart de nuit reconnaissent ce pas dans le brouillard, avant la silhouette.
