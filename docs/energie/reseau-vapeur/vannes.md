# ENE-VAP-VAN Vannes

Sous-système : [réseau de vapeur](README.md). Constantes : K-N05, K-N06, K-M01, K-M02, K-M03, K-M04, K-M05, K-E09, K-A01. Règles : R-M01, R-M02, R-M03, R-M08, R-M10, R-S04.

## Fonction

Couper, rouvrir, détendre, et décider qui a la main sur le volant. Une ville où l'on perd sa chaleur en 2 h 40 dehors (K-E09) se gouverne par ses robinets. Aux Presses, deux volants d'Artère portent les noms que les équipes leur ont donnés, la Corbel et la Fourneuf ([figures](../../histoire/figures-historiques.md)).

Cinq questions (R-M01). Source : les bras qui tournent. Transformation : un couple au volant devient une poussée sur la tige. Mouvement : opercules et clapets. Rejet : suintement au presse-étoupe, sifflement du siège. Entretien : graissage des vis à chaque cinquaine, rodage des sièges à la Purge.

## Principe et calcul

**Vanne d'Artère.** Fermée contre 15 bar effectifs, un opercule de 600 reçoit π × 0,3² × 15 × 10⁵ = 424 kN. Avec 0,25 de frottement au siège (local), la tige doit tirer 106 kN. Vis de 80 à filet 55° (K-M05), pas 12, rayon moyen 37 mm, frottement 0,15, collerette portée sur galets et comprise (local) : couple à l'écrou 924 N·m.

Une roue de 72 dents, module 8, est solidaire de l'écrou. Un pignon de 12 (K-M03) porte le volant : a = 8 × (12 + 72) / 2 = 336 mm (K-M02). Les deux tournent en sens inverses (R-M03). Rendement 0,96 (K-M04) : couple au volant 160 N·m, soit 320 N à la jante d'un Ø 1 000. Course 620 mm, donc 52 tours d'écrou et 312 tours de volant. À un demi-tour par seconde, cadence imposée au [Vannier](../../bestiaire/ordre-et-police/vannier.md), il faut plus de dix minutes.

**Vanne de quartier.** Sur Veine de 250 : 13,3 kN à la tige, 56 N·m, 36 tours, 72 secondes (calcul sur la fiche du Vannier).

**Détendre.** La vapeur qui traverse une fente perd de la pression sans donner de travail. On passe de 16 à 10 bar, puis de 10 à 4 (K-N06). La soupape posée en aval doit avaler tout ce que la fente peut laisser passer grand ouverte : c'est elle qui sauve les tubes minces.

## Pièces

### ENE-VAP-VAN-01 Vanne à coin d'Artère

| Champ | Valeur |
|---|---|
| Fonction | Isoler un secteur entier |
| Matière | Corps d'acier moulé, coin double, portées de bronze rodées |
| Cotes (mm) | Passage 600 ; corps 1 400 × 2 300 avec arcade ; course 620 ; 3,8 t (local) |
| Liaison | Entre brides, posée sur son propre massif pour que le tube ne la porte pas |
| Mouvement | Le coin monte dans son chapeau ; la tige filetée sort par le haut de 620 |
| Usure visible | Filet enduit de graisse noire de schiste, repères peints sur la tige : quart, moitié, plein |
| Son | Râle de bronze, puis un choc mat quand le coin s'assied |
| Défaillance | Coin coincé à chaud puis refroidi : il faut réchauffer le corps au brasero |

On ferme à chaud, on donne un quart de tour en arrière. Sans ce jeu, le métal qui se rétracte serre le coin pour de bon.

### ENE-VAP-VAN-02 Volant et train démultiplicateur

| Champ | Valeur |
|---|---|
| Fonction | Donner à un seul Vannier la force de 106 kN |
| Matière | Volant de fonte à six bras, pignon d'acier, roue de bronze phosphoreux (K-M07), arcade de fonte |
| Cotes (mm) | Volant Ø 1 000 ; z12 et z72, module 8 (K-M01) ; entraxe 336 |
| Liaison | Axe du volant sur deux paliers de l'arcade ; carter vissé à fentes de regard |
| Mouvement | 312 tours pour la course entière |
| Usure visible | Jante nue et claire en deux secteurs opposés, là où les mors reviennent |
| Son | Cliquet à chaque tour, qui permet de compter de loin |
| Défaillance | Dent cassée : le volant saute un cran et revient en arrière d'un coup |

Le cliquet n'est pas une commodité. Une équipe voisine compte les clacs et sait où en est la coupure.

### ENE-VAP-VAN-03 By-pass d'égalisation

| Champ | Valeur |
|---|---|
| Fonction | Mettre la même pression des deux côtés avant d'ouvrir, et réchauffer l'aval |
| Matière | Robinet à pointeau d'acier, tube à deux cintres |
| Cotes (mm) | Ø 80 ; volant Ø 300 |
| Liaison | Piqué de part et d'autre du corps principal |
| Mouvement | Ouvert d'un huitième, puis davantage sur des heures |
| Usure visible | Pointe rongée en rainure, calorifuge brûlé au coude |
| Son | Chuintement qui descend d'une octave quand les pressions se rejoignent |
| Défaillance | Ouvert trop vite : la vapeur chasse l'eau froide devant elle et brise un coude |

Sans lui, on tirerait le coin contre 424 kN et les portées seraient rayées en une saison.

### ENE-VAP-VAN-04 Vanne de quartier plombable

| Champ | Valeur |
|---|---|
| Fonction | Priver ou rendre une maille de Veine |
| Matière | Corps de fonte, opercule à portée de bronze, tige d'acier, trois gâches |
| Cotes (mm) | Passage 250 ; course 250 ; tige au pas de 7 ; by-pass de 32 |
| Liaison | En [chambre de vannes](veines-et-capillaires.md), volant à hauteur de mandrin |
| Mouvement | 36 tours |
| Usure visible | Plombs de la Compagnie superposés, dates frappées |
| Son | La tige gémit, le quartier l'entend par ses propres tuyaux |
| Défaillance | Tige tordue par un bras trop fort : la vanne reste entrouverte |

Un atelier qui n'a pas payé voit sa vanne [plombée à midi](../../economie-mondiale/crises-et-faillites.md). Rouvrir prend trois quarts d'heure, le temps de chasser 590 kg d'eau.

### ENE-VAP-VAN-05 Détendeur à contrepoids

| Champ | Valeur |
|---|---|
| Fonction | Tenir l'aval à 10 bar quelle que soit la demande |
| Matière | Corps d'acier, double clapet équilibré, piston à segments, levier, poids de fonte |
| Cotes (mm) | Entrée 200, sortie 250 ; levier 800 ; poids 60 kg (local) ; soupape aval tarée à 11 bar |
| Liaison | Entre deux robinets, avec un contournement à main plombé (R-M08) |
| Mouvement | Le levier monte et descend avec la ville, lentement le jour, par saccades aux relèves |
| Usure visible | Curseur du poids marqué par tous ses réglages |
| Son | Grondement continu |
| Défaillance | Clapet collé ouvert : la soupape aval hurle jusqu'à l'arrivée d'un Vannier |

Reculer le poids d'un cran soulage un quartier riche ou affame un quartier pauvre. Le curseur est sous clé.

### ENE-VAP-VAN-06 Tas de frappe

| Champ | Valeur |
|---|---|
| Fonction | Recevoir les trois coups sans marteler la paroi, et les porter loin |
| Matière | Bossage d'acier forgé, semelle cintrée |
| Cotes (mm) | 160 × 90 × 50 ; semelle rivée par quatre Ø 10 (K-M06) |
| Liaison | Sur la conduite, côté aval, à portée du bras gauche |
| Mouvement | Aucun |
| Usure visible | Surface matée en cuvette, brillante au milieu de la suie |
| Son | Note pleine, propre à chaque diamètre |
| Défaillance | Rivet lâche : le coup sonne fêlé et le quartier croit à une panne |

Corbel frappait la tôle nue. Après trois conduites ébréchées, la Commune a rivé des tas (local). Les conduites pirates n'en ont pas.

### ENE-VAP-VAN-07 Tringle des têtes de vanne

| Champ | Valeur |
|---|---|
| Fonction | Relayer vers les têtes des vannes hautes le couple monté par l'[arbre à torsion](../../societe/factions/actionnaires.md) du second volant, un quart par tringle |
| Matière | Arbres d'acier, joints de cardan, paliers de bronze, fourreau de tôle |
| Cotes (mm) | Arbres Ø 60 par longueurs de 3 000 ; renvois à pignons coniques de 24 dents, module 4 |
| Liaison | De la chambre de vannes de la Verrière à la tête, par une boîte à crabots qui débraye le volant local |
| Mouvement | Rotation lente ; sous 200 N·m, la tringle se tord de 7° sur 60 m avant d'entraîner la tête |
| Usure visible | Fourreau neuf au milieu de maçonneries anciennes |
| Son | Ronflement dans les murs, avant que rien ne bouge |
| Défaillance | Cardan grippé : la Verrière ferme à moitié et ne le sait qu'au froid |

Depuis [la grève de 91](../../travail/greves.md), une équipe au volant ne peut plus priver les hauts étages (R-S04). La tringle ne sert aucune vanne du bas.

### ENE-VAP-VAN-08 Serrure à trois gâches

| Champ | Valeur |
|---|---|
| Fonction | Bloquer le volant et dire qui peut le libérer |
| Matière | Boîtier d'acier, trois pênes, chaîne, plomb |
| Cotes (mm) | 220 × 140 × 70 ; entrées carrées de 24 |
| Liaison | Rivée à l'arcade, chaîne passée dans un bras du volant |
| Mouvement | Un quart de tour par pêne |
| Usure visible | Sur les vieux volants, deux entrées bouchées au plomb |
| Son | Claquement du pêne, puis le choc de la chaîne qui tombe |
| Défaillance | Plomb coulé dans la mauvaise entrée : on scie la chaîne |

Le [Serment des Trois Vannes](../../histoire/allumage-et-fondation.md) voulait trois clés. Le métal des trois trous est encore là. La plaque voisine porte : « FRAPPÉ TROIS FOIS. FERMÉ À L'HEURE. »

## Montage dans l'ordre

1. Maçonner le massif, poser le corps coin baissé.
2. Boulonner les brides, puis le by-pass.
3. Monter arcade, écrou, train ; régler le jeu aux dents.
4. Roder à la potée, éprouver les deux faces.
5. Poser tas, serrure, plomb. Graisser.

## Pannes et réparation de fortune

- **Siège fuyard** : la vanne « fermée » nourrit l'aval ; les Souffleurs le savent avant la Compagnie.
- **Presse-étoupe** : on serre le fouloir d'un quart de tour, on ajoute une tresse.
- **Clé rompue** : le volant reste comme il est, parfois fermé.
- **Volant arraché** : une clé à griffes sur le carré de la tige, deux porteurs.

## Pour la 3D

- Générateurs : roues dentées à module réel, vis, volants, chaînes (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Animation : pignon et roue liés au rapport 6, tige à 12 mm par tour d'écrou, sans glissement.
- Amplitude : tige de 0 à 620 ; levier de détendeur ±8°.
- Gros plan : le tas, la tête du marteau, la suie qui saute en anneau.

## Un détail qui raconte

Sur la jante de la Fourneuf, entre les deux secteurs polis, il y en a un troisième, plus étroit, à une hauteur où aucun Vannier ne prend le volant. Une petite coulée y a posé ses pinces, souvent, sans avoir la force de le faire bouger.
