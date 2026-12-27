# AUT-MAIN-CAPTEURS : Capteurs de toucher à grains de carbone

## Fonction
Six boutons remplis de grains de charbon, un sous chaque patin et un à la base du pouce, disent au 0417 qu'il touche, combien il serre et si l'objet file. Les efforts forts sont lus ailleurs, par les pesons de gaine (voir [cables-et-tambours.md](cables-et-tambours.md)). Aucun calculateur : des résistances, des bobines et des lames (R-M07).

## Principe et calcul
Des grains serrés se touchent par davantage de points : la résistance baisse. Modèle de conception (local), F en newtons :

- R(F) = 20 + 580 / (1 + F / 4), en ohms
- Alimentation 24 V (K-E10) à travers 4 700 Ω : V = 24 × R / (4 700 + R)

| Force (N) | R (Ω) | V (V) | Courant (mA) |
|---|---|---|---|
| 0 | 600 | 2,72 | 4,5 |
| 1 | 484 | 2,24 | 4,6 |
| 5 | 278 | 1,34 | 4,8 |
| 20 | 117 | 0,58 | 5,0 |
| 40 | 73 | 0,37 | 5,0 |
| 140 | 36 | 0,18 | 5,1 |

Chaque pont tire environ 9,4 mA sur ses deux branches : les six voies prennent 1,4 W sur les 12 W d'organes (K-E11).

La courbe est très pentue sous 20 N et presque plate au-delà de 40 N, où le peson prend le relais : **le charbon pour le délicat, le ressort pour le fort**.

**La consigne par pont.** La batterie baisse en se vidant, et une tension seule mentirait. Chaque bouton forme donc un pont : d'un côté 4 700 Ω et le charbon, de l'autre 4 700 Ω et une résistance étalon. Un relais à cadre mobile, entre les deux milieux, bascule quand R(F) passe sous l'étalon, quelle que soit la tension. La came du geste choisit l'étalon, donc la force :

| Geste | Étalon (Ω) | Force à l'arrêt |
|---|---|---|
| Verre de lampe | 278 | 5 N |
| Godet d'huile | 117 | 20 N |
| Outil | 73 | 40 N |

**Le glissement.** Un objet qui file frotte le patin et fait frémir les grains. Une bobine d'induction laisse passer ce frémissement, pas le courant continu ; il excite une lame accordée vers 200 Hz (local) dont le contact envoie au moteur une impulsion de 20 ms. Le câble avance d'environ 0,5 mm. Raideur en série du câble (135 N/mm) et du peson (186 N/mm) : 78 N/mm, soit 40 N de plus au tambour, environ 10 N au patin. Pour un verre de lampe, la came raccourcit l'impulsion à 5 ms (environ 2,5 N). La main resserre avant que les cames sachent pourquoi.

**Le tassement.** Après une heure de prise ferme, les grains restent tassés et le bouton croit toucher. Le 0417 tapote trois fois ses doigts sur sa cuisse : les grains se redistribuent. Chez les autres Ouvrés, ce geste passe pour de l'impatience.

## Pièces P4

### AUT-MAIN-CAPTEURS-01 Bouton à grains
| Champ | Valeur |
|---|---|
| Fonction | Transformer la pression en résistance |
| Matière | Coupelle de laiton, paroi intérieure émaillée ; grains de charbon de cornue |
| Cotes (mm) | Ø 12 × 4 ; lit de grains de 2 ; grains de 0,2 à 0,4 ; 0,2 g |
| Liaison | Enfoncé dans la phalange distale (DOIGTS-06), tenu par le cadre des mailles |
| Mouvement | Écrasement de 0,15 sous 40 N |
| Usure visible | Poussière noire au joint, coupelle brunie |
| Son | Friture légère quand on le secoue près de l'oreille |
| Défaillance | Eau de condensation : grains collés, résistance figée, le doigt devient sourd |

### AUT-MAIN-CAPTEURS-02 Membrane de mica et piston
| Champ | Valeur |
|---|---|
| Fonction | Fermer le bouton et y porter la force des mailles sans laisser fuir les grains |
| Matière | Mica clivé ; piston de porcelaine ; joint d'amiante graphitée |
| Cotes (mm) | Mica Ø 12 × 0,1 ; piston Ø 8 × 2, bombé ; butée à 0,2 de course |
| Liaison | Sertie par une bague de laiton filetée |
| Mouvement | Flexion de 0,15 |
| Usure visible | Mica irisé qui se dépolit, fente en étoile |
| Son | Un craquement sec, unique, quand il cède |
| Défaillance | Mica fendu : traînée de grains noirs au bout du doigt |

Au-delà de la butée, la force passe dans la coupelle : 140 N ne broient pas le charbon.

### AUT-MAIN-CAPTEURS-03 Fils perlés
| Champ | Valeur |
|---|---|
| Fonction | Un fil par bouton, retour commun par la masse de l'étrier |
| Matière | Cuivre ; perles de porcelaine sur les parties droites, tresse d'amiante au droit des axes |
| Cotes (mm) | Fil Ø 0,5 ; perles Ø 2 × 3 ; boucle de 15 à chaque articulation |
| Liaison | Vis fendue Ø 1,6 au bouton, barrette de laiton à six bornes au poignet |
| Mouvement | Les perles glissent et s'écartent quand le doigt plie, comme un collier |
| Usure visible | Perle ébréchée, cuivre vert dans l'intervalle |
| Son | Cliquetis minuscule, plus fin que celui des câbles |
| Défaillance | Perle perdue : le fil touche la phalange, le bouton annonce 140 N, le moteur s'arrête sur du vide |

Le collier ne s'entend que quand la main remue à vide.

### AUT-MAIN-CAPTEURS-04 Boîte des ponts
| Champ | Valeur |
|---|---|
| Fonction | Réunir six ponts, les étalons et les relais sensibles |
| Matière | Bobines de maillechort guipées d'amiante, cadres mobiles sur pivots, boîtier laiton |
| Cotes (mm) | 80 × 40 × 30 ; six relais, seuil 0,05 mA (local) |
| Liaison | Sur la platine de cassette ; lames d'étalon poussées par les cames via [relais-et-commande.md](../regulateur/relais-et-commande.md) |
| Mouvement | Cadres qui pivotent de quelques degrés |
| Usure visible | Contacts d'argent noircis, guipage des bobines roussi |
| Son | Tic discret, six timbres voisins |
| Défaillance | Contact d'étalon sale : la voie reste sur « outil » et écrase un verre de lampe |

### AUT-MAIN-CAPTEURS-05 Lame de glissement
| Champ | Valeur |
|---|---|
| Fonction | Entendre ce qui file |
| Matière | Bobine d'induction sur noyau de fils de fer doux ; lame d'acier bleui, pointe d'argent |
| Cotes (mm) | Bobine Ø 14 × 30 ; lame 22 × 3 × 0,3 ; une par voie I et P |
| Liaison | Primaire en série avec le bouton, secondaire sur l'électroaimant de la lame |
| Mouvement | Vibration de quelques centièmes, contact intermittent |
| Usure visible | Pointe piquée, lame marquée au pied |
| Son | Bref zonzon de tôle à chaque dérapage |
| Défaillance | Lame déréglée : la main resserre à chaque coup de pelle, jusqu'au contact de 140 N |

### AUT-MAIN-CAPTEURS-06 Bouton de la base du pouce
| Champ | Valeur |
|---|---|
| Fonction | Dire que le manche est au fond de la main, avant de fermer |
| Matière | Bouton identique aux autres sous une calotte de laiton mobile |
| Cotes (mm) | Calotte Ø 24, course 0,3, ressort de 2 N |
| Liaison | Sur l'étrier, à travers l'écran intérieur |
| Mouvement | S'enfonce sous le manche et lance la fermeture des cinq doigts |
| Usure visible | Calotte polie comme un jeton |
| Son | Déclic mou |
| Défaillance | Calotte coincée par une escarbille : la main se ferme toute seule, poing clos |

### AUT-MAIN-CAPTEURS-07 Bilame de brûlure
| Champ | Valeur |
|---|---|
| Fonction | Signaler une surface trop chaude pour la graisse |
| Matière | Lame d'acier et de laiton soudés, contact d'argent, vis de réglage |
| Cotes (mm) | 18 × 4 × 0,6 ; fermeture vers 120 °C (local) |
| Liaison | Sous la calotte de la base du pouce |
| Mouvement | Se courbe avec la chaleur, en quelques secondes |
| Usure visible | Irisation de recuit |
| Son | Tac au contact, second tac au refroidissement |
| Défaillance | Lame fatiguée : plus d'alerte, les gaines fondent leur graisse et fument (R-V04) |

Le contact n'ouvre pas la main : il prévient le régulateur et laisse la came du geste décider. Un chauffeur ne lâche pas un volant de vanne parce qu'il brûle.

## Montage dans l'ordre
1. Verser les grains à la mesure, poser joint, mica et piston, visser la bague.
2. Lire la résistance à vide : 600 Ω à 10 % près ; sinon ajouter ou ôter des grains.
3. Enfiler les perles, visser les fils, loger boutons et cadres de mailles.
4. Poser la boîte et les lames sur la cassette.
5. Peser chaque patin à 5, 20 et 40 N, retoucher les étalons à la lime sur le fil de maillechort.

## Pannes et réparation de fortune
- Grains noyés : ouvrir, sécher sur la tôle d'une conduite chaude, tamiser.
- Grains perdus : piler un balai de moteur usé et tamiser ; le toucher revient, plus rude.
- Mica fendu : une lamelle clivée dans un regard de foyer mis au rebut.
- Fil coupé : épissure sous un tube de porcelaine.
- Étalon mort : ponter vers « outil », et ne plus rien confier de fragile à cette main.

## Pour la 3D
Bouton, perle et bague à modéliser une fois puis instancier (R-P04). Coupe éclatée utile en gros plan : mailles, piston, mica, grains. Animation : piston 0,15 mm invisible à 1 m ; montrer le toucher par le tic des relais, le frémissement de la lame et les trois tapotements (amplitude des doigts 15°, cadence 3 par seconde).

## Un détail qui raconte
Le bouton de l'index ne contient pas que du charbon de la Fonderie. Au dernier échange de grains, faute de stock, l'ouvré a pilé un morceau de charbon de la grille n° 3, où il travaille. Ce doigt est plus sensible que les autres, et le 0417 s'en sert pour éprouver la chaleur des choses et la sincérité des poignes.
