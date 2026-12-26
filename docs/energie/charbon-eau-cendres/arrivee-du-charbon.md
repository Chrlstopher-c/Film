# ENE-FLUX-CHARBON Arrivée du charbon

Sous-système : [charbon, eau et cendres](README.md). Constantes : K-N02, K-N03, K-G02, K-V02, K-A09, K-B09, K-M01, K-M02, K-M04, K-M07. Règles : R-M02, R-M08, R-M09, R-M10, R-D06, R-F03.

## 1. Fonction

Amener 5 760 t de houille par jour (K-N02) des [Hauts-Carreaux](../../geographie/le-bassin.md), à 600 km, jusqu'au-dessus des grilles de la Chaudière-mère, et passer l'hiver quand la Grise gèle.

## 2. Principe et calcul

Deux routes. La voie de fer roule les 400 jours de l'année (K-G02). La Grise ne porte que 270 jours.

| Route | Unité | Par jour | Tonnes par jour |
|---|---|---|---|
| Rail | 4 rames de 24 wagons-trémies de 30 t | 96 wagons | 2 880 |
| Fleuve, saison libre | chalands de 180 t, en convois de 7, moins 1 sur 20 au péage de Pierre-Sourde | 25 chalands | 4 275 |
| Canal | une [Péniche vivante](../../bestiaire/nageurs/peniche-vivante.md) remorque un chaland | 25 remorques | 4 275 |

Les pesées s'entendent à l'arrivée. En saison libre, 7 155 t entrent et 5 760 brûlent : l'excédent de 1 395 t par jour monte sur le **Tas d'hiver**, soit 376 650 t en 270 jours. Les 130 jours de gel prennent au Tas (5 760 − 2 880) × 130 = 374 400 t. Il reste 2 250 t, c'est-à-dire **9 h 20 de feu**. Les chauffeurs appellent le Tas « Neuf-Heures ».

La clause de péage échoit à la fin de la saison des Purges ([Ligue des Écluses](../../nations/ligue-des-ecluses.md)). Si la Ligue revient à sa demande de l'an 23, un chaland sur huit, l'hiver manque de 88 875 t : quinze jours sans feu.

**Le Tas.** À 850 kg/m³ (local), 443 000 m³. Section en trapèze de 60 m à la base, 15 m de haut, talus à 38°, soit 612 m² : un mur noir de **724 m**.

**La montée.** Les wagons et les chalands se vident dans les fosses, à −60 m (K-V02, Galeries). La tête de rampe est à +84 m. Le [convoi à crémaillère](../../bestiaire/rouleurs/convoi-minier.md) y monte 1 200 t par jour ; le Tapis d'écailles monte les 4 560 autres. De là, sept goulottes inclinées, une par nef, descendent la houille sur l'anneau de rails qui remplit les 63 trémies des [foyers](../../energie/chaudiere-mere/foyers-et-grilles.md), huit heures de feu.

## 3. Pièces

### ENE-FLUX-CHARBON-01 L'Écope

| Champ | Valeur |
|---|---|
| Fonction | Vider un chaland sans le faire entrer à sec : deux Ouvrés fixes (K-B09) au cou plongeant |
| Matière | Flèche de fer riveté, godets d'acier, chaîne à axes sur bronze (K-M07) |
| Cotes (mm) | Godets de 80 L tous les deux maillons de 250 ; roue motrice à 8 dents, Ø 653 ; levée 18 m ; réducteur z 17/55 puis 18/57, module 8, entraxes 288 et 300 |
| Liaison | Pivot sur socle de maçonnerie au bord de la Darse Noire, contrepoids de fonte |
| Mouvement | Chaîne à 0,8 m/s, 294 t/h, un chaland en 35 min ; la tête se balance de poupe à proue |
| Usure visible | Lèvres des godets rechargées à la soudure, dernière maille graissée en noir |
| Son | Raclement, puis un coup sec à chaque godet qui bascule |
| Défaillance | Godet arraché dans la cale : la chaîne saute, la tête reste piquée dans le charbon |

Calcul : 1,6 godet par seconde, rempli aux trois quarts, soit 82 kg/s ; à deux, les 25 chalands passent en 7 h 20. Levée 14 kW, moteur à vapeur de 22 kW avec les frottements.

### ENE-FLUX-CHARBON-02 La Retourneuse

| Champ | Valeur |
|---|---|
| Fonction | Retourner un wagon plein sans dételer la rame : un anneau qui tient la caisse comme un creuset |
| Matière | Deux anneaux d'acier moulé, galets porteurs, quatre mâchoires à vis |
| Cotes (mm) | Couronne à 250 dents, module 20, Ø 5 000 ; pignon à 20 dents, entraxe 2 700 (K-M02) |
| Liaison | Anneaux posés sur galets ; axe de rotation aligné sur l'attelage tournant des wagons |
| Mouvement | 160° en 45 s, retour par le même pignon ; cycle de 3 min, 96 wagons en 4 h 48 |
| Usure visible | Mâchoires qui ont poli deux bandes sur chaque wagon du Bassin |
| Son | Grincement, avalanche, puis trois coups de la came pour décoller le fond |
| Défaillance | Mâchoire non serrée : le wagon glisse dans l'anneau et se couche dans la fosse |

Couple : 42 t à 0,3 m de l'axe, 124 kN·m, soit 49 kN sur la dent ; 8 kW à la couronne, 18 kW au moteur à travers la vis (45 %, K-M04).

### ENE-FLUX-CHARBON-03 Le Tapis d'écailles

| Champ | Valeur |
|---|---|
| Fonction | Monter 4 560 t par jour des fosses à la tête de rampe |
| Matière | Tablier de tuiles d'acier imbriquées, à tasseaux, sur galets ; aucune courroie ne tiendrait |
| Cotes (mm) | Longueur 384 000, pente 22°, largeur 1 200 ; réducteur z 15/53 puis 17/61, module 20, entraxes 680 et 780 ; tambour Ø 1 200 |
| Liaison | Galerie couverte de tôle, sur chevalets tous les 12 m |
| Mouvement | 1,2 m/s ; un linguet sur le tambour de tête l'empêche de repartir en arrière |
| Usure visible | Tuiles remplacées plus claires, gouttière de fines sous la galerie |
| Son | Cliquetis continu qui s'entend aux Presses, silence inquiétant quand il cale |
| Défaillance | Linguet cassé à l'arrêt : 17 t de charge redescendent et s'empilent au pied |

Calcul : 53 kg/s levés de 144 m font 75 kW ; les galets et le poids du tablier, 115 kW (local). Machine de 225 kW en tête.

### ENE-FLUX-CHARBON-04 La Peseuse à roulette

| Champ | Valeur |
|---|---|
| Fonction | Compter la houille en marche, sans rien arrêter |
| Matière | Fléau d'acier à couteaux d'agate, disque de laiton, roulette trempée, compteur à tambours |
| Cotes (mm) | 4 000 de tablier pesés ; disque Ø 300 ; roulette Ø 40 |
| Liaison | Sous le Tapis ; le fléau pousse la roulette, le tablier tourne le disque |
| Mouvement | Plus la charge est lourde, plus la roulette s'écarte du centre et plus elle tourne vite |
| Usure visible | Sillon circulaire sur le disque, à la place de la charge habituelle |
| Son | Chuchotement de la roulette, claquement du compteur |
| Défaillance | Roulette qui patine sur une goutte d'huile : la houille passe sans exister |

Sa tolérance est de 2 % (local), 91 t par jour, plus que les vols estimés ([bandes](../../crime-et-justice/bandes.md)). Tout écart au-delà va au livret de l'Ouvrée qui la garde.

### ENE-FLUX-CHARBON-05 L'aiguille du Tas

| Champ | Valeur |
|---|---|
| Fonction | Trouver l'échauffement avant le feu |
| Matière | Tube d'acier à pointe, lame bimétal, cadran émaillé à la poignée |
| Cotes (mm) | Ø 40 × 8 000 en quatre tronçons vissés ; cadran Ø 90 |
| Liaison | Portée au dos du sondeur, plantée à la masse |
| Mouvement | Un point tous les 10 m : 432 sondages par ronde |
| Usure visible | Pointe bleuie, graduation rouge repassée à 60 °C (local) |
| Son | Martèlement sourd, puis attente : la lame met deux minutes à monter |
| Défaillance | Lame faussée : le Tas fume de l'intérieur sous la neige |

Un point chaud se traite à la pelle : on ouvre une tranchée, on étale, on retasse. L'eau seule chasse l'air un moment puis le ramène.

### ENE-FLUX-CHARBON-06 Registre de goulotte

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir et couper la coulée vers une nef |
| Matière | Pelle d'acier de 20 mm, crémaillère double, volant de fonte |
| Cotes (mm) | Ouverture 1 000 × 1 000 ; pignon à 12 dents module 8, Ø 96 ; volant Ø 600 |
| Liaison | Bride boulonnée en tête de goulotte ; vis sans fin 1/30 entre volant et pignon |
| Mouvement | Course d'un mètre en une centaine de tours |
| Usure visible | Jante polie, traits à la pointe marquant les ouvertures habituelles |
| Son | Ruissellement sec qui change de ton quand la tête de rampe se vide |
| Défaillance | Charbon gelé en voûte au-dessus : le registre est ouvert et rien ne tombe |

Effort : 20 kN de frottement sous la charge (local), 250 N à la jante. Un seul soutier le ferme.

## 4. Montage

1. Fonder les fosses dans les Galeries et cuveler contre l'eau.
2. Poser la galerie du Tapis de bas en haut, linguet monté avant la première tuile.
3. Dresser la tête de rampe, puis les sept goulottes et leurs registres.
4. Caler la Retourneuse sur la voie à 2 mm près (local), l'axe sur l'attelage.
5. Sceller les Écopes, tarer la Peseuse avec des gueuses poinçonnées.

## 5. Pannes et réparation de fortune

- **Voûte en goulotte** : frapper la tôle à la masse, jamais ouvrir par-dessous.
- **Wagon gelé en bloc** : brasero sous la caisse avant retournement ; le bloc qui tombe entier casse la grille de fosse.
- **Tapis arrêté** : la Longue force ses rotations sans pouvoir porter seule les 240 t par heure. Les trémies des nefs donnent huit heures pour réparer.
- **Fleuve pris en avance** : on rogne le Capillaire des quartiers bas avant de toucher au Tas.

## 6. Pour la 3D

- Générateurs : chaîne à godets, tuiles imbriquées, couronnes module 20, tas instancié ([générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Détail : silhouette du Tas à 100 m ; godets et mâchoires à 3 m ; sillon du disque à 10 cm.
- Animation : godet toutes les 0,6 s ; Retourneuse, cycle de 3 min ; poussière seulement aux chutes.
- Plan idéal : la rame roule au pas, un wagon à l'envers au milieu, les autres droits.

## 7. Un détail qui raconte

Au bout nord du Tas, à chaque début de gel, un sondeur marque d'un trait blanc, sur une tige de fer, la hauteur atteinte par le charbon. Depuis trois ans, chaque trait est plus bas que le précédent. Une affiche dit : « TAS SUFFISANT. PRIX DU SEAU INCHANGÉ. » Elle ne donne pas la hauteur.
