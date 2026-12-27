# ART-LUM-SRC : Sources de lumière

Sous-système : [lumière et atmosphère](README.md). Constantes : K-C04, K-N07, K-V05. Règles : R-M01, R-V02, R-V05, R-D05.

## Fonction
Fixer, pour chaque lumière du film et du jeu, sa température de couleur, son intensité, sa portée et ce qui l'éteint. Une lampe consomme : quelqu'un la paie, l'entretient et peut la couper. Aucune lumière de complaisance n'est posée hors champ sans appareil plausible (R-V05).

## Principe et calcul
**Couleur.** Un corps chaud rayonne selon sa température. Les teintes ci-dessous sont celles que rend la balance unique de 3 400 K ([étalonnage](etalonnage.md)).

**Intensité.** Unité : la candela. L'échelle relative prend pour 1 la lampe à filament de 55 W, qui donne 16 cd (local).

**Portée d'un point lumineux.** Loi d'Allard : E = I × e^(−βd) / d², avec β le coefficient d'extinction du [brouillard](brouillard-et-suie.md) et un seuil de perception de 1 µlx (local). On résout pour d.

| Source | K (local) | cd (local) | Relatif | Teinte | Portée Cendre | Portée Presses | Portée Verrière |
|---|---|---|---|---|---|---|---|
| Lueur gauche du 0417 | 1 200 | 0,1 | 0,006 | #B0220C | 70 m | 110 m | 270 m |
| Lampe d'œil, 8 W | 1 850 | 9 | 0,56 | #FFA246 | 140 m | 255 m | 1,3 km |
| Bec à gaz | 1 900 | 12 | 0,75 | #FFA64D | 145 m | 265 m | 1,4 km |
| Filament 55 W | 2 100 | 16 | 1 | #FFB568 | 150 m | 275 m | 1,5 km |
| Lanterne à réflecteur | 2 100 | 200 | 12 | #FFB568 | 200 m | 370 m | 2,6 km |
| Arc au charbon | 3 800 | 1 200 | 75 | #DBEBFF | 230 m | 445 m | 3,5 km |
| Porte de foyer ouverte | 1 540 | 3 200 | 200 | #FF8709 | dans la nef | dans la nef | sans objet |
| Fanal de signal, 200 W | 2 200 | 20 000 | 1 250 | #FFBC75 | 285 m | 565 m | 5,1 km |

La lampe d'œil porte à 140, 255 et 1 300 m, 75 m à l'Étage de Cendre en Purge : ce sont les portées des signaux de lampe (LAN-SIG). Multiplier l'intensité par 75 entre filament et arc ne fait gagner que 80 m à l'Étage de Cendre : en bas, on ne voit pas plus loin en payant plus.

**La porte de foyer comme étalon.** Une ouverture de 600 × 450 à 1 540 K, prise pour un corps noir, rayonne σT⁴S = 86 kW et envoie 12 kW/m² à 1,5 m, ce que reçoit un chauffeur devant sa porte ouverte ([foyers](../../energie/chaudiere-mere/foyers-et-grilles.md)). Sa luminance visible, 11 900 cd/m², donne 3 200 cd.

## Unités

### ART-LUM-SRC-01 Ampoule à filament de brai
| Champ | Valeur |
|---|---|
| Fonction | Lumière de base des rues, ateliers, alcôves |
| Matière | Verre vidé à la pompe à mercure, filament de brai cuit, culot de laiton, abat-jour d'émail |
| Cotes (mm) | Ampoule Ø 70, filament en épingle de 120, abat-jour Ø 300 |
| Liaison | Douille de porcelaine sur potence ou fil torsadé |
| Mouvement | Aucun ; l'abat-jour oscille au passage des tramways, 2° en 1,4 s (local) |
| Usure visible | Verre noirci du haut, réflecteur bruni en cercle |
| Son | Muette, puis un chant aigu en fin de vie |
| Défaillance | Sous 105 V elle jaunit à 2 060 K et tombe à 85 % ; à 115 V, 2 140 K et 117 % |

Le courant est continu (K-N07) : aucun papillotement. Si une lampe tremble à l'image, c'est son support ou son contact.

### ART-LUM-SRC-02 Arc au charbon
| Champ | Valeur |
|---|---|
| Fonction | Éclairer les carrefours surveillés et les chantiers proches d'une salle |
| Matière | Crayons de coke et de brai, globe dépoli armé de fil, lanterne de tôle |
| Cotes (mm) | Crayons Ø 16 et Ø 11 ; globe Ø 350 ; lanterne à 8 m |
| Liaison | Par paires en série sur 110 V, rhéostat commun |
| Mouvement | Le point lumineux erre de 5 mm, deux fois par seconde ; rattrapage par à-coups toutes les 20 à 40 s |
| Usure visible | Globe voilé d'un côté, cratère au crayon du haut |
| Son | Bourdonnement grésillant, cliquetis du régulateur |
| Défaillance | Crayon humide : éclairs violets et ombres qui sautent ; une lampe morte éteint sa jumelle |

C'est la seule source publique plus blanche que la balance : sous elle, le laiton paraît pâle et la suie bleuit.

### ART-LUM-SRC-03 Bec à gaz en queue de poisson
| Champ | Valeur |
|---|---|
| Fonction | Éclairer les façades des Presses là où le cuivre ne monte pas |
| Matière | Bec de stéatite, cage de laiton à verres minces |
| Cotes (mm) | Cage 280 × 280 × 420 ; flamme en éventail de 70 × 40 |
| Liaison | Conduite montante Ø 50, robinet à carré |
| Mouvement | La flamme se couche au vent, pulse de ±20 % (local) ; pied bleu-vert, traces d'ammoniaque du gaz mal épuré |
| Usure visible | Chapeau noir, verre remplacé par une tôle percée : le côté aveugle |
| Son | Chuintement qui monte avec la pression |
| Défaillance | Robinet ouvert sans flamme : la rue reste noire et le gaz s'amasse sous la corniche |

Environ 100 L de gaz à l'heure (local). Les [allumeurs](../../bestiaire/volants/allumeurs-de-lampes.md) les allument une à une : la façade s'éclaire par vague de 0,8 m/s, jamais d'un coup.

### ART-LUM-SRC-04 Porte de foyer
| Champ | Valeur |
|---|---|
| Fonction | Charger la grille ; première source des nefs de la Chaudière-mère |
| Matière | Fonte doublée de brique, hublot de mica, contrepoids |
| Cotes (mm) | Ouverture 600 × 450, seuil à 900 |
| Liaison | Façade de pignon du foyer |
| Mouvement | Levée en 0,6 s, chute en 0,3 s ; la lumière balaie le sol puis le plafond |
| Usure visible | Encadrement bleui par la chauffe, traînée de cendre au seuil |
| Son | Ronflement d'air aspiré, choc de la porte |
| Défaillance | Chaîne rompue : porte close, l'angle s'éteint, il ne reste que le hublot |

L'ombre d'un chauffeur devant elle mesure 4 à 8 m au mur. Fermée, le hublot donne une tache de 2 cd (local). Les forges des Presses suivent la même loi, à plus petite bouche.

### ART-LUM-SRC-05 Lampe et lueur du 0417
| Champ | Valeur |
|---|---|
| Fonction | Œil droit : éclairer ce qu'il regarde. Œil gauche : témoin de la barrette (K-C04) |
| Matière | Lampe annulaire derrière verre ambre ; à gauche, lampe de 1,5 W derrière verre rouge et chicane |
| Cotes (mm) | Faisceau droit d'environ 40° (local) ; lampe gauche Ø 12 |
| Liaison | Batterie 24 V (K-E10) |
| Mouvement | L'iris change la forme de la tache ; le volet gauche coupe la lueur en 0,08 s |
| Usure visible | Verre ambre rayé : une ombre fixe dans le faisceau, toujours au même endroit |
| Son | Cliquetis de l'iris, claquement du volet |
| Défaillance | Batterie basse : l'ambre vire au brun avant que les membres ralentissent |

À 1 m, le droit donne 9 lux : assez pour lire un poinçon. La lueur gauche n'éclaire jamais la joue ; on la voit, on ne voit rien par elle. Ces deux teintes ne sont réutilisées sur aucun autre visage.

### ART-LUM-SRC-06 Foyer et ciel
| Champ | Valeur |
|---|---|
| Fonction | Jour d'au-dessus : un disque direct et une voûte diffuse |
| Matière | Étoile à 4 500 K de surface (COS-FOYER), air et suie |
| Cotes | Disque de 0,6° ; 500 W/m² au sol par ciel net, soit environ 35 000 lux de face (local) |
| Liaison | Entre par les baies, la Verrière et les trouées entre pignons |
| Mouvement | 15° par heure |
| Usure visible | Escarbilles lisibles au couchant, quand la brume filtre |
| Son | Aucun |
| Défaillance | Chape : disque net au-dessus des Arcades, disparu en dessous |

Direct haut : 3 930 K, #D6EBFF. Direct à 5° : 2 100 K, #FFB64A. Voûte claire seule : 11 800 K, #4D94FF. Ce sont des calculs de corps noir à 4 500 K filtré par la diffusion de l'air.

### ART-LUM-SRC-07 La Scorie
| Champ | Valeur |
|---|---|
| Fonction | Seul éclairage des toits sans lampe la nuit |
| Matière | Basalte gris (COS-SCOR) |
| Cotes | Disque de 0,55° ; pleine, 0,1 lux au sol (local) |
| Liaison | Ciel ouvert, donc Arcades hautes et Verrière |
| Mouvement | Phases sur 18,85 jours |
| Usure visible | Sa face : quatre cratères à rayons |
| Son | Aucun ; les conduites claquent de froid ces nuits-là |
| Défaillance | Ciel couvert : elle disparaît, et la portée tombe à celle des lampes |

Teinte 4 000 K (local). Elle dessine le givre et les arêtes, pas les couleurs.

## Montage
1. Poser le ciel ou rien. 2. Poser les feux de métier (grilles, forges). 3. Poser les lampes publiques selon le tableau de la rue et son ordre de délestage. 4. Poser les lampes portées par les corps. 5. Couper tout ce dont on ne peut montrer ni l'alimentation ni le payeur (R-A20).

## Pannes et réparation de fortune
Un globe cassé se remplace par une tôle percée de 40 trous, qui jette une étoile de taches au sol. Une ampoule introuvable cède la place à une mèche dans une burette, 1 cd (local), 0,4 th l'huile (K-A09). La paire d'arcs orpheline brûle sur un fil de maillechort qui rougeoie.

## Pour la 3D
- Cycles : couleur par nœud corps noir ; 1 unité = 1 cm (R-P03), donc puissance d'un point lumineux P = 184 × I watts (4πI/683, multiplié par 10⁴). Une ampoule : 2 900 W avant exposition.
- Jeu : intensité en candelas dans `lampes.bin`, matières 35 à 39 pour les surfaces émissives (`docs/production/contrats.md`). Les candelas posées dans l'atelier sont des unités de réglage de l'image, sans valeur de canon : les intensités du monde sont celles du tableau.
- Rayon de source : filament 30 mm, globe d'arc 175 mm, porte de foyer 300 mm, pour des ombres justes.
- Au loin, une lampe devient un disque émissif et son halo ([brouillard](brouillard-et-suie.md)).
- R-D05 : une lampe sur trois peut manquer ou être voilée ; l'ombre fait le repos.

## Un détail qui raconte
Devant le poste d'un quartier impayé, la seule lumière est la porte d'une chaufferette que le Postier laisse entrouverte d'un doigt. Huit clients attendent dans la bande orange de 4 cm qu'elle trace au sol, l'un derrière l'autre, sans la quitter.
