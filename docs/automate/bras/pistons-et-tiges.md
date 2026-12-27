# AUT-BRAS-PISTONS : Pistons et tiges du bras droit

## Fonction
Cette fiche rassemble ce qui change la pression d'huile en poussée dans le [coude](coude.md) et l'[épaule](epaule.md) : pistons, segments, tiges, presse-étoupes et chapes. La règle de la maison est de compter peu de pièces différentes : trois des quatre grands pistons sont identiques (R-P04). Le [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) fournit 80 bar (K-H01).

## Principe et calculs

### Efforts

| Vérin | Alésage / tige | Sortie (N) | Rentrée (N) | Huile par course (mL) |
|---|---|---|---|---|
| Coude | 32 / 12 | 6 434 | 5 529 | 72 |
| Levée | 40 / 16 | 10 053 | 8 445 | 177 |
| Torsion | 32 / sans | 6 434 | 6 434 | 79 |

Sortie : F = p × π × D² / 4, soit 8 × 804 = 6 434 N au coude (K-H03 annonce 6 430 N). Rentrée : la tige retire sa section, 8 × π × (32² − 12²) / 4 = 5 529 N, 14 % de moins. La rentrée correspond à l'extension et à la descente, que le poids aide déjà. La crémaillère de torsion n'a pas de tige : elle pousse autant dans les deux sens.

### Tenue des tiges
Flambage, extrémités articulées : Fc = π² × E × I / L², avec E = 200 000 MPa et I = π × d⁴ / 64, sur la longueur d'axe à axe sorti.
- Coude : I = 1 018 mm⁴, L = 300, Fc = 22,3 kN, marge 3,5.
- Levée : I = 3 217 mm⁴, L = 393, Fc = 41 kN, marge 4,1.

Compression simple : 6 434 / 113 = 57 MPa et 10 053 / 201 = 50 MPa, pour 150 MPa admis (local).

### Pression sur les rotules
Coude : 6 434 / (10 × 14) = 46 MPa sur le bronze, pour 50 admis (local). Levée : 10 053 / (14 × 18) = 40 MPa. La rotule du coude s'use la première : c'est voulu, elle se change en deux minutes et coûte moins qu'une tige.

### Pourquoi des segments qui fuient
Une garniture souple étanche mieux mais cuit : au tronc et près des foyers, l'huile est trop chaude pour qu'une tresse tienne en frottant à 90 mm/s. La fonte tient la chaleur et s'use lentement, contre une fuite d'environ 2 mL/min par piston de 32 à 80 bar et huile chaude. Le bras paie cette fuite en dérive (calcul dans la fiche [coude](coude.md)) ; le verrou et les clapets pilotés la rattrapent. La tresse d'amiante reste aux sorties de tige, où elle se resserre de l'extérieur.

Le frottement des segments et de la tresse est pris à 80 N (local), soit 1,2 % de l'effort du coude. À froid, jusqu'à −25 °C dehors (K-V04), il triple : les premiers gestes du matin partent en retard, puis d'un coup.

## Pièces

### AUT-BRAS-PISTONS-01 Piston Ø 32 (trois exemplaires)

| Champ | Valeur |
|---|---|
| Fonction | reçoit la pression au coude et aux deux bouts de la crémaillère de torsion |
| Matière | laiton 70/30 tourné |
| Cotes (mm) | Ø 31,99, épaisseur 16, deux gorges de 1,5 × 3, alésage taraudé Ø 12 au pas de 1,5 |
| Liaison | vissé sur la tige ou sur la queue de crémaillère, goupille traversante |
| Mouvement | course 90 au coude, 98 en torsion |
| Usure visible | face poussée tachée d'un vernis d'huile brun |
| Son | souffle à la mise en pression |
| Défaillance | rayure de limaille : la fuite double et le coude dérive à vue d'œil |

### AUT-BRAS-PISTONS-02 Piston Ø 40 de levée

| Champ | Valeur |
|---|---|
| Fonction | piston du vérin d'épaule |
| Matière | laiton 70/30 |
| Cotes (mm) | Ø 39,99, épaisseur 20, deux gorges de 2 × 3,5, alésage taraudé Ø 16 |
| Liaison | vissé et goupillé sur la tige de levée |
| Mouvement | course 141 |
| Usure visible | couronne extérieure polie en anneau |
| Son | chuintement grave |
| Défaillance | goupille cisaillée : le piston se dévisse, la course raccourcit à chaque geste |

### AUT-BRAS-PISTONS-03 Segments de fonte fendus

| Champ | Valeur |
|---|---|
| Fonction | étanchent le piston contre la chemise |
| Matière | fonte grise, coupe en baïonnette |
| Cotes (mm) | section 3 × 1,5 (Ø 32) et 3,5 × 2 (Ø 40), deux par piston, coupes à 180° |
| Liaison | logés libres dans les gorges, serrés par leur propre élasticité |
| Mouvement | suivent le piston ; tournent lentement dans leur gorge |
| Usure visible | face extérieure gris miroir |
| Son | aucun tant qu'ils sont gras ; couinement à sec |
| Défaillance | segment cassé : bruit de gravier, chemise rayée en quelques cycles |

### AUT-BRAS-PISTONS-04 Tige de coude Ø 12

| Champ | Valeur |
|---|---|
| Fonction | porte la poussée hors du corps |
| Matière | acier au creuset trempé, rectifié et poli (K-M07) |
| Cotes (mm) | Ø 12, longueur 185, filetage Ø 12 au pas de 1,5, profil 55° (K-M05) |
| Liaison | piston d'un bout, chape vissée de l'autre avec contre-écrou carré |
| Mouvement | translation sans rotation imposée |
| Usure visible | bande miroir sur 90, points de rouille derrière la chape |
| Son | sifflement sec sur une strie |
| Défaillance | tige faussée : grippage à mi-course ; visible en roulant la tige sur un marbre |

### AUT-BRAS-PISTONS-05 Tige de levée Ø 16

| Champ | Valeur |
|---|---|
| Fonction | même rôle à l'épaule |
| Matière | acier au creuset trempé |
| Cotes (mm) | Ø 16, longueur 270, filetage Ø 16 au pas de 2 |
| Liaison | piston et chape goupillés |
| Mouvement | 141 de sortie |
| Usure visible | cannelure de strie sur la génératrice exposée aux cendres |
| Son | gémissement à froid |
| Défaillance | strie profonde qui déchire la garniture à chaque sortie |

### AUT-BRAS-PISTONS-06 Presse-étoupe à tresse

| Champ | Valeur |
|---|---|
| Fonction | retient l'huile autour de la tige et la guide |
| Matière | bague de bronze phosphoreux, tresse d'amiante graphitée, fouloir et écrou de laiton |
| Cotes (mm) | bague 25 de long ; trois tours de tresse 4 × 4 ; écrou carré de 22 (Ø 12) ou 26 (Ø 16) |
| Liaison | vissé dans le nez du corps |
| Mouvement | immobile ; la tresse se tasse |
| Usure visible | collerette noire de graphite, écrou aux angles arrondis par les clés |
| Son | léger crissement quand il est trop serré |
| Défaillance | suintement au-delà de 0,5 mL par heure (local) : resserrer, puis retresser |

### AUT-BRAS-PISTONS-07 Chape à rotule

| Champ | Valeur |
|---|---|
| Fonction | attache chaque extrémité sans transmettre de flexion à la tige |
| Matière | chape d'acier forgé, rotule de bronze phosphoreux, axe d'acier |
| Cotes (mm) | coude : axe Ø 10, portée 14 ; levée : axe Ø 14, portée 18 ; graisseur Ø 6 |
| Liaison | axe à tête, rondelle, goupille fendue |
| Mouvement | débattement ±5° hors plan |
| Usure visible | cambouis en bourrelet, métal nu sur la tête d'axe |
| Son | claquement à chaque inversion quand le jeu vient |
| Défaillance | rotule usée : jeu de plusieurs degrés à la main, choc à chaque départ |

## Montage dans l'ordre
1. Ébavurer les gorges, essayer chaque segment seul dans sa chemise : la coupe doit garder 0,1 à 0,2.
2. Visser le piston sur la tige, serrer, percer au travers si la goupille ne tombe pas en face, goupiller.
3. Huiler, ouvrir les segments au fil, les poser, croiser les coupes à 180°.
4. Introduire le piston avec une bague conique, sans accrocher la coupe.
5. Enfiler la bague, les trois tours de tresse coupés en biseau et décalés de 120°, le fouloir.
6. Serrer l'écrou à la main puis d'un quart de tour ; vérifier qu'on rentre encore la tige en pesant dessus.
7. Visser les chapes à la cote d'axe à axe : 210 au coude, 252 à la levée, tige rentrée.

## Pannes et réparation de fortune
- **Segment cassé, aucun de rechange.** Retirer les morceaux, garder l'autre : le vérin marche, dérive deux fois plus.
- **Tige striée.** Rabattre les lèvres de la strie à la pierre, dans le sens de la tige, puis noyer d'huile.
- **Tresse morte.** Un cordon de toile d'amiante roulé dans du graphite tient cinq jours.
- **Tige faussée.** Redressage à froid sous la presse entre deux vés de cuivre ; elle garde une marque et perd un quart de sa marge au flambage.
- **Axe perdu.** Un boulon lisse du même diamètre, jamais fileté dans la portée.

## Pour la 3D
Pièces de révolution paramétriques ; vis, écrous carrés et goupilles du générateur commun (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Trois niveaux : à 10 m, seule la tige claire ; à 1 m, écrou, chape, graisseur ; à 10 cm, strie, tresse noire, gouttes (R-D01). Pistons et segments modélisés seulement pour les plans d'atelier, vérin ouvert. Animation : translation liée aux pivots, goutte sous le presse-étoupe toutes les quelques secondes sur les vérins fatigués.

## Un détail qui raconte
Le piston avant de la torsion porte deux numéros de série : celui d'un Ouvré passé à la refonte, à demi effacé, et le 0417 refrappé par-dessus, de biais. Le laiton a été récupéré avant la fonte. Aucun registre ne le mentionne ; officiellement cette pièce n'existe plus, et officiellement elle est encore à la Fonderie (R-S02).
