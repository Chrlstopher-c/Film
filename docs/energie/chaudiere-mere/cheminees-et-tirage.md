# ENE-CHAU-CHEM : Cheminées et tirage

Sous-système : [Chaudière-mère](README.md). Constantes : K-V02 à K-V05, K-N02, K-N03. Règles : R-M01, R-M09, R-D06, R-V04.

## Fonction
Aspirer à travers 56 foyers 1 000 kg d'air par seconde sans ventilateur, et jeter les fumées au-dessus de la Verrière.

## Principe et calculs
Une colonne de gaz chaud pèse moins qu'une colonne d'air froid de même hauteur. La différence pousse l'air sous la grille. Aucune machine n'est nécessaire : tant que la brique est chaude, la ville respire la première.

| Grandeur | Calcul | Résultat |
|---|---|---|
| Densité de l'air à −9 °C (K-V04) | 1,293 × 273 / 264 | 1,34 kg/m³ |
| Densité des fumées à 200 °C (local) | 1,293 × 273 / 473 | 0,75 kg/m³ |
| Tirage | 9,81 × 240 × (1,34 − 0,75) | 1 390 Pa, 142 mm d'eau |
| Pertes du circuit (local) | grille 250, faisceau 200, économiseur 150, carneaux et sortie 200 | 800 Pa |
| Marge, avalée par le registre | 1 390 − 800 | 590 Pa |
| Gaz par cheminée | 66,7 kg/s de houille × 16 ÷ 7 | 152 kg/s, 204 m³/s |
| Vitesse en tête, Ø 5,2 m | 204 ÷ (π × 2,6²) | 9,6 m/s |

**La nuit à −25 °C**, l'air pèse 1,42 kg/m³ et le tirage monte à 1 590 Pa, 14 % de plus. Les feux s'emballent quand la ville a le plus froid, les soupapes chantent, et il faut fermer les registres. Un tireur de registre de nuit est le seul corps de la nef qui surveille le thermomètre du dehors.

## La cheminée elle-même
Sept fûts de brique, à 150 m du centre, un par nef. Elles dépassent la Verrière (120 à 180 m, K-V02) de 60 m : la suie retombe plus loin, sur les Presses et les Cendres, où la visibilité tombe à 90 m, 40 en Purge (K-V05). Chacune porte à 31 m (local) une bande de brique plus sombre, à la hauteur du premier conduit de l'an 0.

| Grandeur | Valeur (local) |
|---|---|
| Diamètre au pied / en tête | 18 m / 6,5 m extérieur, 5,2 m de passage |
| Épaisseur de paroi | 2,5 m au pied, 0,65 m en tête |
| Briques, mortier compris | environ 6,4 millions, 12 150 m³, 23 000 t |
| Pression au pied | 226 MN sur 122 m² : 1,9 MPa |
| Vent de 30 m/s | 1,24 MN appliqués à mi-hauteur, moment de 149 MN.m au pied |
| Moment résistant du seul poids | 776 MN.m : marge de 5,2 |

Elle tient par son poids, sans aucun hauban. En tempête, la tête se déplace de près de 20 cm, et un corps qui la monte le sent dans ses niveaux à bulle.

## Pièces

### ENE-CHAU-CHEM-01 Fût
| Champ | Valeur |
|---|---|
| Fonction | Tenir la colonne de gaz chaud au-dessus de la ville |
| Matière | Brique pleine et mortier de chaux, chemise réfractaire sur les 60 premiers mètres |
| Cotes (mm) | 240 000 de haut ; briques 220 × 110 × 65 |
| Liaison | Sur un socle octogonal de 24 m et un massif de maçonnerie fondé à −20 m |
| Mouvement | La tête oscille au vent, période d'environ 9 s |
| Usure visible | Traînées noires sous le vent, joints refaits en bandes claires |
| Son | Grondement grave, perçu dans le sol plus que dans l'air |
| Défaillance | Fissure verticale par choc thermique : l'air froid entre et le tirage baisse |

### ENE-CHAU-CHEM-02 Ceintures de fer
| Champ | Valeur |
|---|---|
| Fonction | Empêcher la dilatation d'ouvrir la maçonnerie |
| Matière | Feuillards d'acier, serrages à vis et cales |
| Cotes (mm) | 150 × 20, un cercle tous les 6 m, 39 par cheminée |
| Liaison | Deux moitiés serrées par boulons carrés Ø 36 (K-M05) |
| Mouvement | Les cercles se tendent à chaud, se relâchent au repos |
| Usure visible | Rouille en larmes sous chaque serrage |
| Son | Claquement sec la nuit quand un cercle se détend |
| Défaillance | Cercle rompu : une bande de briques se bombe |

La cheminée III porte 12 ceintures de plus sur 30 m (local), depuis le coup de foudre de 77 (local) qui l'a fendue. Les chauffeurs l'appellent la Rapiécée.

### ENE-CHAU-CHEM-03 Carneau de nef
| Champ | Valeur |
|---|---|
| Fonction | Conduire les fumées de 9 chaudières au pied du fût |
| Matière | Voûte de brique sur la fosse, trappes de fonte |
| Cotes (mm) | Deux branches de 80 000, une derrière chaque rang ; section commune 5 000 × 4 500 |
| Liaison | Chaque chaudière s'y raccorde par une trappe à clapet |
| Mouvement | Aucun ; les gaz à 200 °C y filent jusqu'à 9 m/s |
| Usure visible | Suie de 20 cm au radier, traces de reptation |
| Son | Souffle continu derrière la brique |
| Défaillance | Trappe de chaudière éteinte mal fermée : l'air froid court-circuite la nef |

On y envoie les [métiers de la suie](../charbon-eau-cendres/metiers-de-la-suie.md) pendant les visites, à tour de rôle et jamais longtemps : un corps y prend la température du gaz.

### ENE-CHAU-CHEM-04 Registre
| Champ | Valeur |
|---|---|
| Fonction | Régler le tirage de toute la nef |
| Matière | Plaque de fonte en trois panneaux, chaînes, contrepoids, secteur gradué |
| Cotes (mm) | 5 000 × 4 500, 9 t, contrepoids de 8,6 t |
| Liaison | Coulisse dans une fente du carneau, treuil à roue de 40 dents et vis sans fin |
| Mouvement | Descend lentement ; son index monte le long d'une règle de laiton |
| Usure visible | Fente noircie, chaîne polie sur la poulie |
| Son | Cliquet lourd du treuil, sifflement dans la fente quand il est presque fermé |
| Défaillance | Chaîne rompue : il tombe, la nef refoule, les flammes sortent par les portes |

La différence de 400 kg fait qu'il se ferme seul si le treuil lâche. L'article affiché : « REGISTRE TOMBÉ ? PORTES FERMÉES AVANT DE RELEVER. »

### ENE-CHAU-CHEM-05 Chambre à poussière
| Champ | Valeur |
|---|---|
| Fonction | Laisser tomber la cendre volante avant le fût |
| Matière | Caisson de brique, chicanes de tôle, trémies à guillotine |
| Cotes (mm) | 12 000 × 8 000 × 8 000, 5 chicanes |
| Liaison | En sous-sol, au niveau des cendriers, entre le carneau et le socle |
| Mouvement | Gaz ralentis à 3 m/s ; les grains tombent aux trémies |
| Usure visible | Chicanes rongées, cônes de poudre grise |
| Son | Vidange en sable fin dans les bennes |
| Défaillance | Trémie pleine : la poussière repart au ciel |

Sur les 576 t de cendre du jour (K-N03), un cinquième (local) s'envole. Les chambres en gardent 70 %. Il reste environ 35 t par jour qui retombent en neige noire sur les 25 km² du cœur de la ville, à peu près 1,4 g par mètre carré.

### ENE-CHAU-CHEM-06 Échelle, guetteur et paratonnerre
| Champ | Valeur |
|---|---|
| Fonction | Monter inspecter ; conduire la foudre à la terre |
| Matière | Échelons de fer scellés, cage, barre de cuivre 30 × 5, pointes de cuivre doré |
| Cotes (mm) | 960 échelons au pas de 250 ; repos tous les 30 m |
| Liaison | Échelons scellés au mortier ; la barre descend jusqu'à l'eau sous les fondations |
| Mouvement | Aucun |
| Usure visible | Échelons polis au milieu jusqu'à 60 m, rouillés au-delà |
| Son | Vent dans la cage, note aiguë |
| Défaillance | Échelon descellé, barre volée pour son cuivre |

Monter les 240 m à un gabarit de 145 kg coûte 145 × 9,81 × 240 = 340 kJ, soit un peu plus de 3,5 charges d'accumulateur à 95,8 kJ (K-E04). On le fait en emportant un seau de braise, posé sous la cuve à chaque repos pour refaire la pression, et peu montent.

## Montage dans l'ordre
Massif de fondation, socle, fût par anneaux depuis un échafaudage intérieur qui grimpe avec la maçonnerie (la brique monte par un treuil central), ceintures posées à mesure, paratonnerre en dernier. Une cheminée neuve sèche une année avant qu'on lui donne du gaz chaud.

## Pannes et réparation de fortune
Fissure : mortier neuf injecté de l'extérieur et ceinture provisoire serrée à deux clés. Tirage nul au rallumage, par temps doux et brique froide : on allume un feu de paille d'acier huilée au pied du fût pour amorcer la colonne. Tant qu'elle ne tire pas, la nef fume à l'intérieur.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de brique en cône (carte d'instances, pas de briques réelles au-delà de 20 m), ceintures paramétriques, échelle répétée. Fumée : panache sombre à la base, gris qui s'aplatit sous le vent au-dessus de 240 m, couleur liée à la phase du feu (noire après chargement à la main, claire sur grille régulière). Plan idéal : de la Verrière, sept colonnes à hauteur d'yeux, et les porcelaines qui ferment leurs volets.

## Un détail qui raconte
Sur le premier échelon de la cheminée I pend une plaque de matricule, vissée d'un seul côté. Elle ne porte pas de nom. Le vent la fait tinter contre le fer quand le tirage faiblit ; les tireurs de registre s'en servent avant de regarder le secteur.
