# BES-RAMP-SCOL Scolopendre de conduite

Sous-système : [rampants](README.md). Constantes : K-B05, K-E10, K-H01, K-M01, K-M02, K-M06, K-N05, K-N06, K-A01, K-A08. Règles : R-B03, R-B05, R-B08, R-M02, R-M05, R-M09.

## 1. Nom, famille, code

Scolopendre de conduite, famille des rampants, code BES-RAMP-SCOL. Les vieux Ouvrés disent « la bandeuse ». Matricule émaillé sur chacun des cinq tronçons.

## 2. Métier, et pourquoi cette forme

Elle refait le calorifuge des [artères](../../energie/reseau-vapeur/arteres.md), conduites de 600 mm (K-N05) à 16 bar, 201 °C. Un mètre nu dans une [galerie](../../ville/strates/galeries.md) à 20 °C perd environ 5,3 kW ; rhabillé de 100 mm de laine de laitier, 244 W (λ = 0,06 W/m·K, local). L'écart vaut 225 kg de vapeur par jour et par mètre, soit 225 th (K-A01). Dix-neuf mètres réparés épargnent en un seul jour le prix d'un corps de série VII (K-A08). La Scolopendre ne voit jamais cet argent.

La forme vient d'un seul problème : enrouler une bande autour d'un tuyau qu'on ne peut ni couper ni décrocher. Il faut un corps long qui enjambe la zone nue, tenu devant et derrière, et un anneau qui tourne au milieu. Il faut beaucoup de pattes pour franchir les suspentes, tous les 3 m, en n'en levant que quatre à la fois (R-B03).

## 3. Silhouette

Un long dos arqué à cinq bosses, dix paires de pattes en pinces refermées sous le tuyau. Au tiers avant, un grand cercle ouvert, denté, qui porte deux bobines. Deux tiges fines sondent devant.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 6 m de long, couronne de Ø 1,0 m |
| Masse | 420 kg : échine 90, vingt pattes de 8 kg, couronne 60, quatre caisses 48, bobines 30, motorisation 32 |
| Puissance | 400 W en travail, 0,82 kW en montée, pointe 1,5 kW (K-B05) |
| Vitesse | 0,2 m/s à plat, 0,1 m/s en colonne, 10 mm/s en bandant |
| Énergie | quatre caisses standard (K-E10), 1,2 kWh |
| Autonomie | 3 h de travail |

**Calcul (R-B08).** En colonne montante : m × g × v = 420 × 9,81 × 0,1 = 412 W ; avec un rendement global de 0,5 (local), 824 W électriques. Une colonne de 100 m, des Galeries aux Arcades, coûte 17 minutes et 0,23 kWh. À 400 W moyens, 1,2 kWh durent 3 h. Chaque relève lui apporte quatre caisses, que des [porteurs](../gabarits/porteurs.md) descendent sur des claies de fer.

## 5. Anatomie

### BES-RAMP-SCOL-01 Échine articulée

| Champ | Valeur |
|---|---|
| Fonction | Porter tout le corps et épouser les coudes |
| Matière | Deux longerons d'acier, entretoises rivetées, capots de laiton |
| Cotes (mm) | Cinq tronçons de 1 200 ; section 260 × 180 ; rivets Ø 6, pas 18 (K-M06) |
| Liaison | Quatre cardans à butées ±25° ; suit un coude de rayon 900 (local) |
| Mouvement | Flexion passive, guidée par les pattes |
| Usure visible | Capots brunis par la chaleur du dessous, numéros à la craie des réparations |
| Son | Long grincement de charnière dans les coudes |
| Défaillance | Butée cassée : le tronçon s'affaisse et frotte le tuyau |

### BES-RAMP-SCOL-02 Patte-pince

| Champ | Valeur |
|---|---|
| Fonction | Saisir les colliers de support du calorifuge et pousser le corps |
| Matière | Fémur d'acier, mors de bronze garni de toile d'amiante graphitée, ressort hélicoïdal, vérin |
| Cotes (mm) | Bras 600 ; mors 150 × 120 ; vérin alésage 25 ; balancement ±27° (local) |
| Liaison | Vingt pattes sur axes de hanche Ø 30, cinq tronçons à deux paires |
| Mouvement | Ressort qui serre (2,1 kN au mors), huile à 80 bar (K-H01) qui ouvre : 3,9 kN disponibles |
| Usure visible | Mors usés en biseau, coulures d'huile brune sur les vérins |
| Son | Soupir du vérin, puis « clonc » du mors qui se ferme |
| Défaillance | Flexible percé : la patte ne s'ouvre plus, il faut la déposer à la clé |

Serrer par ressort et ouvrir par huile fait qu'une Scolopendre morte reste accrochée (R-M05 : l'huile dans les membres). Les colliers de tôle nue qui tiennent le calorifuge sont posés tous les 550 mm (local) : c'est exactement son pas. En colonne, seize mors sur les colliers, à une friction de 0,25 (local), tiennent 8,4 kN pour 4,1 kN de poids.

### BES-RAMP-SCOL-03 Arbre à cames de marche

| Champ | Valeur |
|---|---|
| Fonction | Donner aux pattes leur ordre et leur balancement |
| Matière | Arbre d'acier en cinq sections à cardans, cames plates, galets, tringles |
| Cotes (mm) | Arbre Ø 35 ; réducteur z 12/99 module 1 (entraxe 55,5) puis z 12/100 module 2 (entraxe 112) (K-M02) |
| Liaison | Moteur 24 V au tronçon central ; tringles vers chaque hanche |
| Mouvement | 1 500 tr/min réduits 68,75 fois : 21,8 tr/min, un pas de 550 à chaque tour, soit 0,2 m/s |
| Usure visible | Gorge de limaille sous le carter, goupilles neuves |
| Son | Cliquetis en vague qui court de l'avant vers l'arrière |
| Défaillance | Came décalée : deux pattes voisines se lèvent ensemble et la marche boite |

Les cames sont calées à 72° d'une paire à la suivante : les paires 1 et 6 se lèvent, puis 2 et 7, et ainsi de suite. Huit paires tiennent toujours.

### BES-RAMP-SCOL-04 Couronne ouverte

| Champ | Valeur |
|---|---|
| Fonction | Faire tourner les bobines autour du tuyau |
| Matière | Anneau denté de fonte d'acier en C, quatre galets, deux pignons |
| Cotes (mm) | Module 4, z 250, d = 1 000 ; ouverture 100 (11,5°) ; pignons z 25, d = 100, entraxe 550 |
| Liaison | Sur le deuxième tronçon ; pignons à ±30° du sommet, liés par une même chaîne |
| Mouvement | 6 tr/min ; pignons à 60 tr/min |
| Usure visible | Denture huilée et poussiéreuse, deux dents rapportées à la brasure |
| Son | Ronflement de meule, un choc quand l'ouverture passe sur un pignon |
| Défaillance | Galet grippé : la couronne se voile et la bande plisse |

L'ouverture laisse passer la tige d'une suspente quand la Scolopendre avance. Une seule roue menante calerait devant le vide ; deux, écartées de 60° alors que le vide n'en couvre que 11,5°, garantissent qu'une au moins engrène. La couronne ne tourne qu'entre deux suspentes, et se gare ouverture en haut. Elle ne heurte aucune patte : le deuxième tronçon porte ses deux paires à ses extrémités, et laisse au milieu une travée de 600 mm (local) que leur balancement n'envahit pas.

### BES-RAMP-SCOL-05 Bobinier

| Champ | Valeur |
|---|---|
| Fonction | Dérouler toile goudronnée et fil de fer sur les coquilles de laine |
| Matière | Deux bobines de tôle, frein à sabot, guide-fil de porcelaine |
| Cotes (mm) | Toile de 200 de large ; fil Ø 1,5 ; bobines Ø 220 (local) |
| Liaison | Sur la face extérieure de la couronne |
| Mouvement | Recouvrement à moitié : 100 d'avance par tour, soit 10 mm/s et 1 m en 100 s |
| Usure visible | Bitume en bourrelets, sabot de frein brûlé |
| Son | Craquement collant de la toile qui se décolle d'elle-même |
| Défaillance | Frein desserré : la bande flotte et s'accroche au plafond |

La tension est de 80 N à 0,41 m de l'axe : 33 N·m, 21 W. Les coquilles de laine arrivent moulées en demi-cylindres ; les deux pattes avant les tiennent pendant que la couronne les ferme.

### BES-RAMP-SCOL-06 Tâteurs

| Champ | Valeur |
|---|---|
| Fonction | Trouver les zones chaudes et les tubes amincis |
| Matière | Tiges d'acier creuses, lame bilame au bout, cornet de laiton |
| Cotes (mm) | Longueur 700, Ø 8 ; bilame 40 × 6 × 0,4 (local) |
| Liaison | Deux douilles à rotule à l'avant |
| Mouvement | Balayage alterné, 0,5 Hz ; tapotement sur la tôle |
| Usure visible | Pointes noircies |
| Son | Deux petits coups, silence, deux petits coups |
| Défaillance | Bilame tordue : elle refait un calorifuge sain et laisse le percé |

## 6. Expression (R-B05)

Canaux : la **vague des pattes**, les **tâteurs**, le **rythme de la couronne**, les coups sur la conduite.

- **Peur** : au sifflement d'un joint, les vingt mors se ferment d'un bloc et la couronne tourne son ouverture vers le sol.
- **Joie** : un calorifuge fini, elle fait courir une vague à vide de la première à la dernière paire.
- **Fatigue** : les tâteurs tombent et traînent sur la tôle avec un bruit de fil.

## 7. Comportement, langage, vie sociale

Elle vit dans les galeries et monte rarement. Deux Scolopendres qui se croisent sur la même artère ne peuvent pas se dépasser : la plus légère descend sur les supports et pend la tête en bas le temps du passage. Elles se racontent le réseau en frappant le tuyau, que l'acier porte à des centaines de mètres ; le [Vannier](../ordre-et-police/vannier.md) écoute, et la Fonderie note [qui frappe quoi](../../societe/lois-et-propagande/surveillance-mecanique.md). Les Souffleurs leur demandent de rhabiller, très proprement, les piquages clandestins.

## 8. Trois individus

- **Célestine** a onze paires : la onzième vient d'une Scolopendre du même moule tombée froide, greffée sans tampon. Elle marche avec une paire d'avance sur la cadence et jure que l'autre la presse.
- **Longue-Bande** a perdu son tronçon de queue dans une rupture d'artère et travaille à quatre. Elle garde la plaque du cinquième vissée sous son échine et la lit à voix basse, matricule par matricule.
- **Bastringue** emballe les tuyaux avec des affiches émaillées dépliées quand la toile manque. Une galerie entière des Presses porte ainsi le mot CHALEUR en lettres à demi recouvertes.

## 9. Pannes et mort

Un jet de vapeur vive sur la motorisation grille les isolants d'amiante des bobines du moteur ; la Scolopendre s'arrête, pinces fermées. Une caisse à plat en colonne la fige à mi-hauteur : un porteur grimpe avec une caisse dans le dos. Réparation de fortune : ligoter une patte en l'air et marcher à dix-neuf. Morte, elle devient un support de plus ; on attend souvent la [refonte](../../societe/fonderie/procedure-de-refonte.md) des mois, parce que dévisser vingt mors coûte plus de thermes que le métal.

## 10. Pour la 3D

- Générateurs : patte-pince instanciée vingt fois avec usure variable, couronne dentée par module et nombre de dents avec secteur retiré, tuyau calorifugé à colliers.
- Animation : cycle de marche de 2,75 s en cinq phases, décalage par paire ; couronne à un tour en 10 s ; bande générée le long d'une hélice.
- Plan idéal : galerie vue de dessous, la couronne qui passe et repasse devant une lampe, hachant la lumière sur la neige de vapeur d'une [fuite](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md).
