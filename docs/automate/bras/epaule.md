# AUT-BRAS-EPAULE : Épaule du bras droit

## Fonction
L'épaule porte les 14 kg du bras (K-C02) avec trois axes, dans cet ordre depuis le tronc : **azimut** (rotor à palette et couronne), **levée** (vérin), **torsion** de l'humérus (crémaillère et couronne). Aucune vapeur n'y entre (R-M05) : huile à 80 bar seulement (K-H01). Masse de l'épaule : 5,0 kg (local). À l'image, elle est lente : le coude claque en une seconde (K-H06), l'épaule en met deux et demie.

## Principe et calculs

### Levée
La tête du vérin agit sur une manivelle de 90 mm (local) ; son pied est à 340 mm de l'axe d'épaule, plus bas dans le dos. La manivelle va de 10° à 120° par rapport à la droite pied-axe, ce qui impose une longueur de 252 à 393 mm, soit 141 mm de course.

Effort : F = p × π × D² / 4 = 8 N/mm² × 1 257 mm² = 10 053 N.

Cas dimensionnant, choisi volontairement dur : 100 kg (K-H05) bras tendu, à 640 mm de l'axe, plus 14 kg de bras à 280 mm. Besoin = (100 × 9,81 × 0,64 + 14 × 9,81 × 0,28) × sin φ = 666 × sin φ.

| Levée φ | Couple du vérin (N·m) | Couple demandé (N·m) |
|---|---|---|
| 0° | 212 | 0 |
| 30° | 713 | 333 |
| 60° | 902 | 577 |
| 90° | 827 | 666 |
| 110° | 678 | 626 |

Marge minimale : 1,08 à 110°. Huile par levée : 1 257 × 141 = 177 mL ; au débit d'une flexion de coude (72 mL/s, K-H07), 2,45 s. Flambage de la tige à pleine sortie : charge critique 41 kN, marge 4,1.

### Azimut
Une seule palette, car deux ne permettent qu'une centaine de degrés. Couple : T = p × b × (R² − r²) / 2 = 8·10⁶ × 0,040 × (0,045² − 0,018²) / 2 = 272 N·m.

L'axe est vertical : la charge ne pèse pas sur lui, seule son inertie compte. Pour 100 kg à 0,64 m, lancés à 60°/s en 0,5 s : I = 41 kg·m², couple 86 N·m. Les soupapes croisées limitent donc à 36 bar, soit 122 N·m au rotor.

Engrènement : z1 = 24, z2 = 36, m = 2 ; d1 = 48, d2 = 72 (K-M02) ; a = 2 × (24 + 36) / 2 = **60 mm**. Rapport 1,5 : 160° au bras exigent 240° de rotor. Couple à la couronne : 122 × 1,5 × 0,96 (K-M04) = 176 N·m.

Denture : effort tangentiel 2 × 176 / 0,072 = 4 889 N ; contrainte de flexion σ = Ft / (b × m × Y) = 4 889 / (30 × 2 × 0,34) = 240 MPa, sous les 300 MPa admis pour l'acier trempé (local). Sans les soupapes, un choc à 80 bar monterait à 533 MPa.

### Torsion
Crémaillère sur couronne z = 40, m = 2, rayon primitif 40 mm. Couple : 6 434 N (K-H03, même alésage de 32) × 0,040 × 0,96 = 247 N·m. Course pour 140° : π × 80 × 140 / 360 = 98 mm, soit 79 mL. Denture : 6 434 / (30 × 2 × 0,38) = 282 MPa.

Humérus vertical, la charge ne produit aucun couple de torsion. Bras levé de côté, coude à 90°, elle en produit le maximum : 247 N·m ne tiennent que 75 kg à 335 mm. Le 0417 baisse donc le coude avant de tourner une grosse charge.

## Pièces

### AUT-BRAS-EPAULE-01 Fourche d'azimut et bâti

| Champ | Valeur |
|---|---|
| Fonction | porte levée et torsion, tourne avec le bras |
| Matière | fer noirci pour les flasques, laiton 70/30 pour les capots (K-M07) |
| Cotes (mm) | deux flasques de 10 ; hauteur 420 ; entre le pied de vérin et l'axe de levée : 340 |
| Liaison | pivot vertical Ø 30 sur deux paliers de bronze dans la [ceinture scapulaire](../ossature/epaule-ceinture-scapulaire.md) |
| Mouvement | azimut de −30° à +130° |
| Usure visible | arc brillant sur le flasque qui frôle la spallière ; matricule et « Propriété de la Fonderie » frappés (R-S02) |
| Son | cloche sourde quand une butée d'azimut est touchée |
| Défaillance | fissure à un pied de flasque, soulignée par un trait d'huile noire ; l'épaule pend de quelques degrés |

### AUT-BRAS-EPAULE-02 Vérin de levée

| Champ | Valeur |
|---|---|
| Fonction | lève le bras de 0° à 110° |
| Matière | corps de laiton, tige d'acier au creuset, segments de fonte ([pistons](pistons-et-tiges.md)) |
| Cotes (mm) | alésage 40, tige Ø 16, course 141, longueur d'axe à axe 252 à 393 |
| Liaison | pied sur la fourche, tête sur la manivelle de 90 clavetée à l'humérus |
| Mouvement | 141 mm en 2,45 s ; clapet piloté en pied ([conduites](flexibles-et-conduites.md)) |
| Usure visible | tige miroir sur les 141 premiers millimètres, mate au-delà |
| Son | sept coups de multiplicateur, trois par seconde à pleine force, audibles dans la poitrine |
| Défaillance | joint de tige qui perle ; une coulure brune descend le long du dos |

### AUT-BRAS-EPAULE-03 Rotor d'azimut à une palette

| Champ | Valeur |
|---|---|
| Fonction | produit le couple de rotation autour de la verticale |
| Matière | stator de laiton coulé, rotor d'acier, palette et cloison fixe à lèvres de bronze phosphoreux |
| Cotes (mm) | stator R = 45, moyeu r = 18, largeur 40, jeu 0,05 |
| Liaison | stator vissé à la ceinture, arbre sur deux paliers, pignon en bout |
| Mouvement | 240° en 2 s, pour 160° au bras |
| Usure visible | cercle poli sur le fond du stator, visible capot ôté |
| Son | grondement continu qui s'arrête net sur la cloison |
| Défaillance | lèvre ébréchée : le rotor tourne, le bras ne suit qu'à moitié, l'huile chauffe |

### AUT-BRAS-EPAULE-04 Pignon d'azimut z = 24

| Champ | Valeur |
|---|---|
| Fonction | attaque la couronne |
| Matière | acier au creuset trempé |
| Cotes (mm) | module 2 (K-M01), d = 48, largeur 30, alésage 14, clavette 4 × 4 |
| Liaison | bout d'arbre du rotor, écrou crénelé et goupille |
| Mouvement | 1,5 tour pour 1 tour de couronne |
| Usure visible | flancs brillants d'un seul côté, côté du retour en charge |
| Son | chuintement de graisse |
| Défaillance | piqûres puis dent écaillée, à-coup à chaque passage |

### AUT-BRAS-EPAULE-05 Couronne d'azimut z = 36, secteur de 200°

| Champ | Valeur |
|---|---|
| Fonction | fait tourner la fourche |
| Matière | acier au creuset sur moyeu de laiton |
| Cotes (mm) | module 2, d = 72, largeur 30, 20 dents taillées, pas angulaire 10° |
| Liaison | quatre vis à fente Ø 6 sur le pivot de fourche (K-M05) ; entraxe 60 |
| Mouvement | 16 pas utiles (160°), 2 dents de garde à chaque bout |
| Usure visible | les dents du milieu luisent, les dents de garde gardent leur bleu de trempe |
| Son | frottement lisse, claquement si le jeu s'ouvre |
| Défaillance | dent cassée : la fourche saute de 10° sous l'effort |

### AUT-BRAS-EPAULE-06 Soupapes croisées d'azimut

| Champ | Valeur |
|---|---|
| Fonction | dérivent l'huile d'une chambre à l'autre sur un choc |
| Matière | billes d'acier, sièges de laiton, ressorts d'acier |
| Cotes (mm) | bille Ø 7, siège Ø 6, tarage 36 bar, deux soupapes tête-bêche |
| Liaison | vissées dans le couvercle du stator, bouchons plombés |
| Mouvement | levée de 0,8 à l'ouverture |
| Usure visible | plomb de la Fonderie écrasé, puis refait avec un plomb sans tampon |
| Son | sifflement bref et aigu quand le bras cogne |
| Défaillance | bille collée ouverte : l'azimut mollit et dérive à la moindre poussée |

### AUT-BRAS-EPAULE-07 Vérin à crémaillère de torsion

| Champ | Valeur |
|---|---|
| Fonction | fait tourner l'humérus sur son propre axe |
| Matière | deux chemises de laiton, crémaillère d'acier entre deux pistons |
| Cotes (mm) | alésage 32, course 98, crémaillère module 2, pas 6,28, 21 dents |
| Liaison | vissé entre les flasques de la fourche, tangent à la couronne de torsion |
| Mouvement | ±70° en 1,1 s |
| Usure visible | crémaillère luisante au centre, liseré de graisse grise aux bouts |
| Son | deux chocs mats en fin de course |
| Défaillance | piston grippé : le coude reste tourné en dehors, le bras accroche les portes |

### AUT-BRAS-EPAULE-08 Couronne de torsion z = 40 à moyeu creux

| Champ | Valeur |
|---|---|
| Fonction | reçoit la crémaillère et laisse passer les conduites par son centre |
| Matière | acier au creuset trempé |
| Cotes (mm) | module 2, d = 80, largeur 30, passage Ø 46 |
| Liaison | clavetée sur le tube d'humérus, entre deux roulements ([paliers](../ossature/roulements-et-paliers.md)) |
| Mouvement | ±70° |
| Usure visible | dents polies sur un tiers du tour seulement ; le reste est couvert d'une croûte de suie |
| Son | cliquetis fin à l'inversion |
| Défaillance | dent fêlée : un claquement toujours au même angle |

## Montage dans l'ordre
1. Visser le stator d'azimut à la ceinture, poser le rotor, la cloison, le couvercle.
2. Monter fourche, couronne z = 36 et pignon ; entraxe 60, jeu 0,15.
3. Passer le tube d'humérus dans la couronne z = 40, enfiler les conduites avant de fermer les roulements.
4. Engager la crémaillère, caler la position médiane sur la dent marquée d'un coup de pointeau.
5. Poser manivelle et vérin de levée, bras pendu au palan.
6. Remplir, purger au point haut, plomber les soupapes croisées.

## Pannes et réparation de fortune
- **Fuite au vérin de levée.** Resserrer l'écrou de presse-étoupe d'un quart de tour. Sans pince, un fil de fer torsadé autour de l'écrou l'empêche de redescendre.
- **Dent de couronne cassée.** Retourner la couronne de 180° si ses vis le permettent, pour mettre les dents de garde au travail ; sinon souder un bouton et le reprendre à la lime.
- **Soupape collée.** Rôder la bille à la cendre fine.
- **Vérin vidé, bras levé.** Le clapet piloté le retient. Ne jamais dévisser le raccord sans palan : le bras tombe.

## Pour la 3D
Générateurs : engrenages paramétriques (deux roues, une couronne, une crémaillère), vis à fente, tubes ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04). Dents à 1 m, plombs à 10 cm (R-D01). Amplitudes : azimut −30° à +130° (pignon animé à 1,5 fois la couronne, en sens inverse), levée 0° à 110°, torsion ±70° (crémaillère 98 mm). Piloter par la longueur du vérin ([rig](../../production/pipeline/rig-et-animation.md)).

## Un détail qui raconte
Le plomb de la soupape droite porte le tampon de la Fonderie, celui de gauche une empreinte d'écrou carré. Quelqu'un a rouvert le tarage, une seule fois, d'un sixième de tour : assez pour retenir une porte de foyer qui retombe.
