# ART-SON-CYCLE : Bibliothèque de cycles mécaniques

Sous-système : [Son et mouvement](README.md).

## Fonction
Fournir à l'animation et au son les mêmes nombres : période, images à 24 i/s, courbe, phase, bruit. Une fiche d'espèce qui donne sa propre valeur la garde ; elle est recopiée ici pour le [rig](../../production/pipeline/rig-et-animation.md).

## Principe
La courbe vient de ce qui pousse :

| Courbe | Cause | Forme |
|---|---|---|
| SIN | balancier, pendule | sinusoïde |
| DCA | piston sans volant | départ sec, course, arrêt net |
| TRAP | moteur ou vérin bridé par un orifice | accélère un tiers, tient, freine un tiers |
| CHUTE | pesanteur | distance en t² |
| SAUT | cliquet, échappement | palier, puis pas |
| BIELLE | manivelle | dissymétrique entre les deux points morts |

La phase se compte en images depuis le cycle cité. Calculs : pendule T = 2π√(L/g) ; chute t = √(2h/g). À rapport manivelle/bielle 1/4, le piston est à mi-course vers 83° et non 90°. Un régulateur à boules de bras 200 mm s'ouvre selon cos θ = g / (ω²L) : 24° à 70 tr/min, 56° à 90.

## Pièces

### ART-SON-CYCLE-01 Horlogerie
Laiton, acier, agate ; balancier Ø 56 mm, horloge de rue à balancier de 3 980 mm.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 1 | Balancier du 0417 (K-C05) | 0,4 | 9,6 | SIN | origine | froissement |
| 2 | Roue d'échappement, 12° | 0,2 | 4,8 | SAUT | chaque passage du n° 1 | tic, tac |
| 3 | Doigt du différentiel | 0,5 | 12 | SAUT | libre, ±2 | claquement double |
| 4 | Brin lâche du coude gauche | 0,2 | 4,8 | SIN | sur n° 2, au repos | cogne le capot |
| 5 | [Horloge publique](../../bestiaire/fixes/horloges-publiques.md) | 4 | 96 | SIN | choc toutes les 48 | grave, puis tac |

### ART-SON-CYCLE-02 Vapeur et pistons
Fonte, bronze, acier ; pistons de 80 mm au tronc d'un gabarit, cylindres de 180 mm sous une locomotive.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 6 | Balancier de pompe du 0417 | 0,67 | 16 | DCA | pistons opposés de 8 | toc à deux timbres |
| 7 | Tiroir à déclic et piston | 0,33 | 8 | DCA | sur n° 6 | détente, bouffée |
| 8 | Clapet de cheminée, 0 à 75° | 0,33 | 8 | DCA, 2 montée, 4 retombée | n° 7 + 2 | clac |
| 9 | [Locomotive sans foyer](../../bestiaire/rouleurs/locomotives-sans-foyer.md) à 16 km/h, roue de 700 | 0,49 | 12 | BIELLE | vilebrequin 2,5 fois plus vite, coups fondus | grondement, coussinet |
| 10 | Pompe d'exhaure | 15 | 360 | TRAP, retombée CHUTE | seule | coup de fond |
| 11 | Régulateur à boules, 90 tr/min | 0,67 le tour | 16 | SIN amortie | suit la charge, 6 de retard | ronron, collerette |
| 12 | [Moteur de dynamo](../../energie/reseau-electrique/dynamos-de-district.md), 2,5 tr/s | 0,4 | 9,6 | constante | deux chocs par tour (local) | ronflement |

### ART-SON-CYCLE-03 Souffles
Toile d'amiante goudronnée sur cadres de laiton ; clapet de mâchoire de 100 × 90 mm.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 13 | Soufflet de voix au repos | 0,90 | 21,5 | SIN | deux souffles par tour | chuintement |
| 14 | Soufflet en colère | 0,30 | 7,2 | SIN | idem | ronron aigu |
| 15 | Clapet de parole, 0 à 25° | 0,33 | 8 | TRAP | une syllabe | voyelle |
| 16 | Bouffée de couronne (K-T03) | 1 | 24 | amortie | 24 après n° 15 | souffle |
| 17 | Soupape à la levée, 0,5 mm | 0,083 | 2 | SIN | à la tare | chuchotement, cri |

### ART-SON-CYCLE-04 Marches
Sabots de 270 à 290 mm jusqu'aux patins des colosses.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 18 | [0417, boiteux](../../automate/jambe/cycle-de-marche.md) | 1,67 | 40 | table des 40 images | D en 1, G en 23 | CLAC, CLONK |
| 19 | Marche à 4 pattes, patte de 0,5 m (local) | 2,33 | 56 | SIN en l'air, linéaire au sol | AG 0, avG 14, AD 28, avD 42 | quatre sabots égaux |
| 20 | [Porteur](../../bestiaire/gabarits/porteurs.md), une marche d'escalier | 2 | 48 | TRAP | charge en retard de 6 | cliquet, béquille en 14 |
| 21 | [Coursier](../../bestiaire/gabarits/coursiers.md) | 0,83 | 20 | ressort, appui de 10 | queue en avance de 2 | tchak |
| 22 | [Grue](../../bestiaire/colosses-de-chantier/grue-marcheuse.md), une jambe | 100 | 2 400 | TRAP et calages | pas entier 460 s | grincement, assise |
| 23 | [Porteur de quartier](../../bestiaire/colosses-de-chantier/colosse-porteur-de-quartier.md) | 60 | 1 440 | TRAP | îlots en roulis différé | sol |

À quatre pattes : balancement d'un quart de cycle, 0,58 s, soit la demi-période d'une patte de 0,5 m. Trois pieds restent au sol : la machine peut s'arrêter à toute image.

### ART-SON-CYCLE-05 Bras et levage
Vérins à huile de 80 bar (K-H01), chaînes et poids.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 24 | Coude droit du 0417 (K-H06) | 1 | 24 | DCA amorti | 7 après le tiroir | souffle d'huile |
| 25 | Épaule gauche, 0 à 100° | 1,1 | 26 | vitesse constante | après un arrêt de 7 | cliquet |
| 26 | [Bras à six axes](../../bestiaire/main-d-oeuvre/bras-soudeur-et-riveur.md), 90° à 1,2 rad/s | 1,96 | 47 | TRAP | axes 1, 2, 3 à 0, 3, 6 | huile, couronne |
| 27 | [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md) | 1,5 | 36 | montée lente, CHUTE de 4 | tenailles entre deux coups | enclume |
| 28 | [Bras trieur](../../bestiaire/main-d-oeuvre/bras-trieur.md) | 2,4 | 58 | quart de tour en 19, en triangle | voisins décalés | pièces qui sonnent |
| 29 | [Colonie de Bras](../../bestiaire/main-d-oeuvre/colonie-de-bras.md) | 0,8 | 19 | SAUT | 4,7 ms au plus le long de l'arbre | cliquets, gong |

### ART-SON-CYCLE-06 Frappes et charges pendues
Mouton de 14 t, pilon de 12 t, câbles d'acier.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 30 | Marteleur de pieux | 2 | 48 | montée 26, CHUTE 14, repos 8 | origine du chantier | sifflement, silence, choc |
| 31 | Sœur-marteau | 4 | 96 | CHUTE 15 | 1 s après n° 30 | choc long |
| 32 | [Excavatrice](../../bestiaire/colosses-de-chantier/excavatrice-a-godets.md), un godet | 3 | 72 | constante | roue en 720 | crissement, chute sourde |
| 33 | Lampe pendue à 1 m, puis 3 m | 2,0 ; 3,47 | 48 ; 83 | SIN amortie | lancée par n° 30 | tintement |

### ART-SON-CYCLE-07 Menuaille
Capots de laiton de quelques centimètres, ressorts.

| n° | Cycle | T (s) | Images | Courbe | Phase | Son |
|---|---|---|---|---|---|---|
| 34 | [Rat de laiton](../../bestiaire/menuaille/rats-de-laiton.md), remontage à 120 tr/min | 12 | 288 | constante, 12 images par tour | queue qui s'enroule | crécelle |
| 35 | [Puce de came](../../bestiaire/menuaille/puces-de-came.md), 40 coups/s | 0,025 | 0,6 | flou, jamais image par image | contre n° 1 | « tsec » |

## Montage
1. Choisir le cycle, reporter ses images sur le rig.
2. Poser les repères sonores aux chocs, pas aux départs.
3. Décaler deux voisins identiques d'au moins 3 images et 5 % de période (R-A22).
4. Vérifier qu'aucune boucle n'est lisible à moins de 10 m.

## Pannes et réparation de fortune
- Cycle non entier (9,6 ; 4,8) : boucler sur 48 images, soit cinq périodes du balancier.
- Piston animé en sinus : remplacer par DCA, sinon il paraît mené par un volant qu'il n'a pas.
- Pied qui glisse : bloquer le contact, recalculer la hanche.

## Pour la 3D
Un générateur par courbe, paramètres : période, course, phase, jeu. Le jeu (backlash) s'ajoute en palier de 1 à 7 images à chaque inversion, plus long sur le fer de série III.

## Un détail qui raconte
Le marteleur et la boucle du balancier font tous deux 48 images. Un Ouvré qui dort dans les logements suspendus du colosse compte dix tics par coup ; quand il en compte onze, son ressort avance.
