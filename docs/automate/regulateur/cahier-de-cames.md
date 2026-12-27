# AUT-REG-CAMES : Cahier de cames

Sous-système : [Régulateur](README.md).

## Fonction
Le cahier contient ce que le 0417 sait faire. Une came est un mot : un geste élémentaire. Plusieurs cames embrayées ensemble font une phrase. Les tensions des ressorts et l'emplacement des goupilles, réglés par des années d'usage, font le caractère. La tête en porte deux : **VII** à droite (laiton, 24 cames, K-C05), **III** à gauche (fer noir, 18 cames, local), dont les cames n'ont pas été effacées.

## Principe et calculs
**La force et le temps sont séparés.** Le ressort ne pourrait pas pousser des cames : il les minute. Un moteur de 24 V entraîne l'arbre ; une vis sans fin le ramène à 1 tr/min ; un différentiel le compare à la roue A3 du [train](train-de-rouage.md), qui tourne à 1 tr/min en sens inverse. Tant qu'ils concordent, le porte-satellites reste immobile. Si le moteur traîne, un doigt ferme son contact ; s'il avance, il l'ouvre. Fenêtre de ±0,1° (local) : environ deux claquements par seconde.

**Vitesse.** Arbre à cames : 60 tr/min, un geste par seconde, comme une flexion à pleine puissance (K-H06). Roue de vis de 60 dents, un filet : 60 / 60 = 1 tr/min.

**Marche.** La came 14 est sur un manchon mené par renvoi : 12/24 puis 20/16, m 0,3, les deux entraxes valant 5,4 mm (12 + 24 = 20 + 16). Vitesse 60 × 12/24 × 20/16 = 37,5 tr/min : un tour en **1,6 s**, puis arrêt jusqu'au talon droit, comme le veut le [cycle de marche](../jambe/cycle-de-marche.md).

**Charge.** Quatre cames embrayées demandent 0,04 N·m (local), soit 0,25 W à 60 tr/min ; avec un moteur à 60 % et la vis à 45 % (K-M04), 0,93 W. Le moteur de 2,5 W garde la marge pour le cahier III.

**Sélection.** Cinq barres crantées, chacune tirée ou non : 2⁵ = 32 codes. Un seul des leviers trouve les cinq crans alignés et tombe. Code 0 : repos ; 1 à 24 : les cames ; 25 à 28 : quatre mots de voix envoyés au sommier à seize anches ; 29 à 31 : marques de gravure. Trois sources poussent les barres : les réflexes (toucher, chaleur, œil), la volonté, c'est-à-dire les rappels d'habitude tendus par l'usage, et la [mémoire](memoire-et-double-esprit.md).

## Les 24 gestes VII
| Feu | Atelier | Corps | Service |
|---|---|---|---|
| 01 pelleter | 05 tourner un volant | 13 tirer | 19 se retirer d'une brûlure |
| 02 piquer le feu | 06 lire un manomètre | 14 marcher | 20 saluer |
| 03 racler la grille | 09 saisir | 15 s'arrêter | 21 tendre le livret |
| 04 ramoner | 10 lâcher | 16 s'accroupir | 22 se brancher au poste |
| 07 ouvrir le foyer | 11 porter | 17 se relever | 23 boire l'huile |
| 08 fermer le foyer | 12 pousser | 18 monter l'échelle | 24 se mettre en veille |

## Pièces

### AUT-REG-CAMES-01 Arbre à cames VII
| Champ | Valeur |
|---|---|
| Fonction | Porter les cames folles et les entraîner à l'embrayage |
| Matière | Acier au creuset, 24 gorges à encoche |
| Cotes (mm) | Ø 5 ; longueur utile 84 (pas 3,5) ; roue d'extrémité 30 dents m 0,3 (d = 9) pour le passeur |
| Liaison | Sous la calotte droite, d'avant en arrière ; paliers de bronze |
| Mouvement | 60 tr/min en continu, batterie présente |
| Usure visible | Gorges brunies aux gestes fréquents, neuves aux gestes rares |
| Son | Ronronnement pulsé |
| Défaillance | Encoche matée : le geste correspondant part en retard ou pas du tout |

### AUT-REG-CAMES-02 Came de geste (24)
| Champ | Valeur |
|---|---|
| Fonction | Dessiner un geste dans le temps, à trois allures : lent, courant, forcé (24 cames, 72 profils) |
| Matière | Laiton 70/30, trois pistes rivées |
| Cotes (mm) | Rayon de base 14, levée 6 ; épaisseur 1,5 ; montée 90°, palier 150°, descente 90°, repos 30° |
| Liaison | Folle sur l'arbre, solidaire de son embrayage |
| Mouvement | Un tour par ordre ; un cran à 180° permet de tenir le geste |
| Usure visible | Came 01 amincie et brillante ; came 20, presque neuve |
| Son | Trois petits chocs de galets par tour |
| Défaillance | Profil usé : geste amputé, la pelle n'arrive plus au fond du foyer |

### AUT-REG-CAMES-03 Embrayage à un tour
| Champ | Valeur |
|---|---|
| Fonction | Lier la came à l'arbre pour un tour, puis la rendre |
| Matière | Clavette tournante d'acier trempé, ressort en fil de 0,3 |
| Cotes (mm) | Moyeu Ø 10 × 2 ; clavette 1,5 × 1,5 |
| Liaison | Dans le moyeu de la came ; retenue par le levier de sélection |
| Mouvement | Levier retiré : la clavette tombe dans l'encoche ; au retour il la rattrape par sa rampe |
| Usure visible | Bec de clavette arrondi |
| Son | « Clic » au départ, « clac » à la reprise |
| Défaillance | Clavette restée prise : le geste se répète sans fin, salut ou pelletée à vide |

### AUT-REG-CAMES-04 Barres de code
| Champ | Valeur |
|---|---|
| Fonction | Traduire cinq tirants en un levier |
| Matière | Laiton durci ; électroaimants à fil émaillé vitrifié sur carcasse de porcelaine |
| Cotes (mm) | 5 barres 100 × 6 × 0,8 ; course 1,2 ; 32 leviers au pas de 3 |
| Liaison | En peigne sous l'arbre |
| Mouvement | Positionnement, chute d'un levier, rappel, en 0,1 s |
| Usure visible | Crans des codes habituels polis : on lit le métier sur les barres |
| Son | Petite grêle avant chaque geste, l'hésitation audible |
| Défaillance | Barre tordue : un code pour un autre, il lâche quand il veut saisir |

### AUT-REG-CAMES-05 Moteur et vis de cahier
| Champ | Valeur |
|---|---|
| Fonction | Fournir la force |
| Matière | Moteur à courant continu, balais de charbon ; vis d'acier, roue de bronze ; volant de laiton |
| Cotes (mm) | Moteur Ø 28 × 40 ; vis Ø 6 ; roue d = 18, entraxe 12 ; volant Ø 30 |
| Liaison | Sur la flasque, à l'avant de l'arbre |
| Mouvement | 45 à 75 tr/min instantanés à l'arbre, lissés par le volant |
| Usure visible | Poudre de charbon sous les balais |
| Son | Zonzon qui monte dans l'effort |
| Défaillance | Balai usé : arrêts par secousses, paroles et gestes hachés |

### AUT-REG-CAMES-06 Différentiel de cadence
| Champ | Valeur |
|---|---|
| Fonction | Asservir la force au temps |
| Matière | Coniques de laiton, doigt d'acier, contacts d'argent |
| Cotes (mm) | m 0,3 ; planétaires 30, satellites 15 ; doigt de 25 |
| Liaison | Entre la roue de vis et la conique de A3 |
| Mouvement | Frémit entre deux butées à 0,1° |
| Usure visible | Contacts piqués, petit dépôt noir |
| Son | Le claquement double, signature de la concentration |
| Défaillance | Contacts collés : le cahier s'emballe à 75 tr/min, tout trop vite, comme en panique |

### AUT-REG-CAMES-07 Pile de cames III
| Champ | Valeur |
|---|---|
| Fonction | Les gestes de l'autre |
| Matière | Fer noir forgé, cames épaisses, goupilles rivées à la main |
| Cotes (mm) | 18 cames, rayon de base 17, levée 6, pas 4, longueur 72 ; renvoi d'entrée m 0,5, 48/48, a = 24 |
| Liaison | Sous la calotte gauche, derrière la flasque ; entrée par le passeur ; ses propres barres de code et embrayages, commandés par ses cylindres |
| Mouvement | Immobile à froid ; 60 tr/min en prise, pour 48 d'origine (ancien balancier à 14 400) ; antihoraire |
| Usure visible | Profils usés par des gestes que le 0417 n'a jamais appris ; huile figée couleur goudron |
| Son | Roulement plus grave que VII, décalé |
| Défaillance | Came 9 voilée : elle accroche, et la main gauche reste à moitié fermée après la crise |

## Montage
1. Enfiler cames et embrayages VII dans l'ordre, rondelles de 0,5 entre eux.
2. Poser l'arbre, les barres, les leviers ; chaque code de 1 à 24 doit faire tomber un seul levier.
3. Monter moteur, vis, différentiel ; engrener la conique avec A3.
4. Alimenter : ajuster les butées jusqu'à deux claquements par seconde.
5. La pile III ne se monte pas : elle était là. On la contourne.

## Pannes et réparation de fortune
- Geste faux : chercher la goupille tombée au fond du capot, la riveter.
- Moteur mort : on peut tourner l'arbre à la manivelle pour finir un geste, par exemple lâcher une charge.
- Barre faussée : redresser à froid sur un marbre.

## Pour la 3D
- Cames : profil paramétrique (base, levée, quatre angles) ; 24 instances VII, 18 III avec variantes d'usure.
- Animation : arbre à 60 tr/min, soit 15° par image à 24 images/s ; chaque came active fait un tour en 24 images (la 14 en 38) ; doigt du différentiel à 2 Hz.
- Détail à 10 cm : numéros frappés, rivets, goupilles de rechange liées par un fil de laiton.

## Un détail qui raconte
La 20e came, « saluer », est neuve à droite. À gauche, la came la plus usée de tout le cahier III a le même profil de départ : un bras qui monte, puis s'arrête, tenu longtemps au cran de maintien. L'autre saluait beaucoup, et on ne sait pas qui.
