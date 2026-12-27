# AUT-OSS-BASS : Bassin et colonne

[Ossature](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

Porter le tronc, le plier de 48° en avant et le redresser chargé, avec 12° de cambrure en arrière (local). La colonne n'a aucune inclinaison de côté : le 0417 se penche avec ses hanches. Masse : 11,0 kg (K-C02).

**Cinq questions (R-M01).** Source : huile à 80 bar (K-H01). Transformation : deux vérins, une moufle, une chaîne. Mouvement : quatre axes parallèles. Rejet : huile de retour, échauffement des coussinets. Entretien : graissage des axes à chaque poste, tension de chaîne chaque cinquaine, par le chauffeur lui-même ou un voisin d'équipe.

## Principe

**Une chaîne, un bras de levier constant.** Chaque étage porte en arrière un croissant de rayon 150 mm (local), centré sur son axe. Une chaîne plate court sur les dos de ces croissants. La tangente commune à deux cercles égaux reste à 150 mm des deux centres : le bras de levier ne change pas, quelle que soit la flexion.

**Quatre axes, un seul mouvement.** Une chaîne unique laisserait la colonne se tordre en S. Les étages sont donc couplés deux à deux : sur la vertèbre du milieu, une roue fixée à la vertèbre du dessous engrène avec une roue fixée à celle du dessus. Deux roues extérieures tournent en sens inverse (R-M03), ce qui, vu de la vertèbre porteuse, impose deux angles égaux. Module 4, 12 dents (K-M01, K-M03) : a = 4 × (12 + 12) / 2 = 48 mm (K-M02). Le pas de la colonne est l'entraxe de ces roues.

**Levage de 100 kg (K-H05).** Charge à 450 mm devant les axes (local), coefficient dynamique 1,25 (local), 106,5 kg de machine au-dessus du premier axe (local). Le moment de l'axe i vaut Mi = Σ m × g × x, x étant recalculé après rotation. La tension vaut T = ΣMi / (4 × 0,150).

| Posture | M1 à M4 (N·m) | Tension | Couple de couplage maximal |
|---|---|---|---|
| Droit | 551, 551, 548, 548 | 3,66 kN | 3 N·m |
| Colonne à 48° | 616, 593, 547, 485 | 3,74 kN | 88 N·m |
| 48° et hanches à 40°, charge pendue sous l'épaule | 924, 838, 741, 639 | 5,24 kN | 191 N·m |

**Capacité.** Deux vérins de coude (K-H03 : 2 × 6 434 N) poussent une poulie mobile. La moufle divise l'effort par deux et double la course ; avec 92 % de rendement (local), la chaîne reçoit 5,92 kN, soit 888 N·m. Au pire cas, la marge est de 1,13 et la charge limite de 119 kg. Dos droit, elle atteint 161 kg.

**Course et huile.** 60° au total : 150 × 1,047 = 157 mm de chaîne, soit 79 mm de tige sur 90 disponibles. Huile : 2 × π × 16² × 79 = 126 mL. Travail : 1,01 kJ, soit 1,7 s à 600 W (K-E05). Une flexion coûte 1,75 fois l'huile d'un coude (K-H07).

## Pièces

### AUT-OSS-BASS-01 Demi-bassin droit

| Champ | Valeur |
|---|---|
| Fonction | Loger la hanche droite, porter la piste basse de la couronne. 2,2 kg |
| Matière | Acier au creuset embouti, capot de laiton 70/30 (K-M07) |
| Cotes (mm) | Coque 200 × 260 × 110, paroi 4 ; alésage Ø 40 pour le coussinet de [hanche](../jambe/hanche.md) (local) |
| Liaison | Quatre vis de couture Ø 10 au demi-bassin gauche, couronne ROUL-01 dessus |
| Mouvement | Aucun |
| Usure visible | Capot poli au passage des bras, traînée d'huile sous le logement |
| Son | Choc sourd à chaque appui |
| Défaillance | Vis de couture desserrée : la couronne force et grince à un seul endroit du tour (R-M09) |

### AUT-OSS-BASS-02 Demi-bassin gauche

| Champ | Valeur |
|---|---|
| Fonction | Même office, côté série III. 2,8 kg |
| Matière | Fer noir, trois tôles rivetées à chaud |
| Cotes (mm) | 200 × 260 × 110, paroi 6 ; rivets Ø 10 au pas de 30 (K-M06) |
| Liaison | Quatre vis de couture ; cale de bronze de 1,5 mm (local) pour rattraper la hauteur de la piste |
| Mouvement | Aucun |
| Usure visible | Rouille au pied des rivets, arêtes lustrées (R-V03) |
| Son | Résonne plus grave que le droit |
| Défaillance | Rivet lâche : bourdonnement continu à la marche, halo de rouille humide |

### AUT-OSS-BASS-03 Tourelle

| Champ | Valeur |
|---|---|
| Fonction | Tourner avec le buste ; porter les vérins, la première demi-vertèbre et l'ancre de chaîne. 1,6 kg |
| Matière | Deux demi-platines, acier à droite, fer à gauche |
| Cotes (mm) | Platine Ø 290 × 8, joues hautes de 230, passage central Ø 160 (local) |
| Liaison | Vissée sur la piste haute de la couronne ; trois vis de couture |
| Mouvement | ± 35° autour de l'axe vertical |
| Usure visible | Flexibles en boucle qui ont poli un arc dans la suie |
| Son | Roulement grenu, butée mate en bout de course |
| Défaillance | Joue fissurée : la chaîne tire de travers et frotte la rainure |

### AUT-OSS-BASS-04 Demi-vertèbres V0 à V4

| Champ | Valeur |
|---|---|
| Fonction | Cinq étages, dix demi-corps, quatre axes. 2,0 kg |
| Matière | Droite : acier à joue de laiton. Gauche : fer noir forgé |
| Cotes (mm) | Demi-corps 60 × 70 × 46, pas 48, portées Ø 24 ; butées à + 12° et − 3° garnies de cuivre rouge |
| Liaison | Vis traversante par paire ; axes ROUL-03 ; alésage en ligne après assemblage |
| Mouvement | 12° de flexion et 3° de cambrure par axe |
| Usure visible | Cuivre des butées maté et débordant, fer bleui près des portées |
| Son | Quatre chocs confondus en un seul en butée |
| Défaillance | Portée ovalisée : un claquement précède chaque levage |

La série III avait trois axes au pas de 72 ; la série VII en veut quatre au pas de 48. Les deux font 144 mm : la Fonderie a recoupé le fer et percé deux portées neuves.

### AUT-OSS-BASS-05 Roues de couplage

| Champ | Valeur |
|---|---|
| Fonction | Trois paires qui égalisent les quatre angles. 0,3 kg |
| Matière | Acier au creuset trempé (K-M07) |
| Cotes (mm) | Module 4, z = 12, d = 48, largeur 25, angle 14,5° ; trois dents taillées par roue |
| Liaison | Folle sur l'axe, queue vissée par deux vis à sa vertèbre ; paires 1 et 3 à droite, paire 2 à gauche |
| Mouvement | 15° de roulement, moins d'un pas de 30° |
| Usure visible | Une seule dent franchement polie, graisse noire dans les creux |
| Son | Tic à l'inversion du mouvement |
| Défaillance | Dent cassée : la colonne se brise en S sous charge, visible à dix mètres |

Effort au primitif : 191 / 0,024 = 8,0 kN. Lewis, Y = 0,245 (local) : σ = 7 960 / (25 × 4 × 0,245) = 325 MPa, pour 400 admis (local).

### AUT-OSS-BASS-06 Croissants et chaîne Galle

| Champ | Valeur |
|---|---|
| Fonction | Tirer le buste en arrière. 0,9 kg |
| Matière | Croissants d'acier à gorge de bronze ; chaîne à plaques et axes rivés |
| Cotes (mm) | Rayon primitif 150, arc utile 40, épaisseur 12 ; pas 25, axes Ø 10 |
| Liaison | Croissants rivés par paires entre les demi-vertèbres ; chaîne ancrée au caisson en haut, à la tourelle en bas |
| Mouvement | 157 mm de défilement |
| Usure visible | Gorges luisantes, maillons huilés au pinceau |
| Son | Un claquement par maillon qui quitte un croissant |
| Défaillance | Chaîne allongée : jeu au départ du levage, coup sec ; rupture : le buste tombe en butée avant |

Cisaillement d'un axe au maximum : 5 920 / (2 × 78,5) = 38 MPa.

### AUT-OSS-BASS-07 Vérins de dos et moufle

| Champ | Valeur |
|---|---|
| Fonction | Pousser la poulie vers le bas, donc tirer la chaîne. 1,2 kg |
| Matière | Deux corps de laiton, tiges d'acier, palonnier forgé, poulie de bronze |
| Cotes (mm) | Alésage 32, course 90 (K-H03), poulie Ø 80, palonnier 110 |
| Liaison | Suspendus aux joues de la tourelle, de part et d'autre de la chaîne ; clapet de maintien vissé au fond |
| Mouvement | 79 mm ; le palonnier bascule si un vérin traîne |
| Usure visible | Tiges rayées, gouttes brunes sous la poulie |
| Son | Sifflement bref, puis chuintement du clapet |
| Défaillance | Joint fui : palonnier de travers, dos qui s'affaisse lentement |

Ce sont deux vérins de coude ordinaires : en panne au fond d'un foyer, un chauffeur peut en emprunter un à un voisin, ou démonter le sien. Le 32 mm est le seul alésage commun aux séries III et VII (local).

## Montage dans l'ordre

1. Boulonner les demi-bassins sur marbre, caler à 0,1 mm, poser la couronne.
2. Assembler la tourelle et V0.
3. Visser chaque paire de demi-vertèbres avec ses croissants.
4. Aléser en ligne les portées, axe par axe.
5. Empiler V1 à V4, glisser axes et roues, repères de dents alignés.
6. Poser la moufle, enfiler la chaîne, tendre à 2 mm de flèche.
7. Remplir, purger, essayer à vide puis à 100 kg dos droit.

## Pannes et réparation de fortune

- Dent cassée : broche de fer passée dans une vertèbre et sa voisine ; le dos devient raide, il pellette avec les hanches.
- Maillon fendu : maillon de rechange riveté à froid, charge limitée à 50 kg (local).
- Vérin fuyant : fermer son robinet, lever avec un seul, moitié de la charge.

Voir [catalogue des pannes](../entretien-et-pannes/catalogue-des-pannes.md).

## Pour la 3D

[Générateurs](../../production/pipeline/generateurs-parametriques.md) : roues (module 4), chaîne le long d'une courbe, rivets (R-P04). Un seul paramètre pilote le dos, de − 12° à 48° : chaque axe en prend le quart, la tige en suit la moitié de la chaîne. Gorges et dents en géométrie, graisse en texture.

## Un détail qui raconte

Au milieu de la demi-vertèbre gauche V2, là où rien ne tourne, un bouchon de bronze de 24 mm : l'ancien deuxième axe de la série III. L'[Assembleuse](../../bestiaire/machines-de-la-coulee/assembleuse.md) l'a bouché sans le limer. Quand le 0417 hésite, c'est là qu'il porte la main.
