# AUT-JAMBE-HANCHE : Hanches

## 2. Fonction
La hanche porte le tronc, lance la jambe et empêche le bassin de tomber de côté. À droite elle possède deux alésages, un pour la force et un pour marcher. À gauche elle n'en a qu'un. Elle laisse aussi passer, en son centre, l'arbre qui remonte le barillet.

## 3. Principe et calculs
**Force (droite).** Vérin Ø 32 mm, le même alésage qu'au coude (K-H03), à 80 bar (K-H01) : F = 8 MPa × π × 16² = 6 434 N. Bras de levier 70 mm (local) : 450 N·m à mi-course. La flexion va de −20° à +100° (assis, agenouillé devant le foyer) : course = 2 × 70 × sin 60° = 121 mm, huile 97 mL, couple réduit à 225 N·m aux deux bouts.

**Marche (droite).** Pousser 15° avec le gros vérin coûterait quatre fois trop d'huile. Un piston Ø 16 mm, à côté, donne 8 MPa × π × 8² = 1 608 N, soit 113 N·m. Course 70 × 0,262 = 18,3 mm, huile 3,7 mL, travail 29 J par pas. Pendant ce temps les deux chambres du gros vérin communiquent : la cuisse balance seule, comme un pendule.

**Marche (gauche).** La série III n'a pas de relance. Son vérin simple effet pousse 8° : 9,8 mm, 7,9 mL, 63 J. La jambe gauche boit donc deux fois plus que la droite. Le cumul, 92 J par foulée de 1,667 s, fait 55 W. Sur une charge de 26,6 Wh (K-E04), avec 0,85 de rendement d'huile (local), cela donne 24 minutes, environ 900 m, avant de compter la perte de cuve (K-E08). Voilà pourquoi il y a un poste à chaque coin de rue.

**Bassin.** En appui sur une jambe, les 134 kg portés par elle sont à 110 mm (local) de son axe : 134 × 9,81 × 0,11 = 145 N·m qui veulent renverser le bassin. Aucun vérin ne s'y oppose. Une butée l'arrête après 4° : à 60 mm de l'axe elle encaisse 2,4 kN. La chute vaut 220 × sin 4° = 15 mm côté jambe levée. Le 0417 ne retient pas son bassin, il s'assoit dessus, d'où son roulis.

## 4. Pièces

### AUT-JAMBE-HANCHE-01 Tourillons creux de flexion

| Champ | Valeur |
|---|---|
| Fonction | Axe de flexion ; le trou central porte l'arbre de remontage |
| Matière | Acier au creuset, coussinets de bronze phosphoreux (K-M07) |
| Cotes (mm) | Ø 30 extérieur, alésage 14, deux portées de 25 ; 1,14 MPa sous 1 707 N |
| Liaison | Encastrés dans la chape du bassin, goupilles fendues Ø 3 |
| Mouvement | −20° à +100° ; pivot vertical à ressort, ±15°, sous la chape |
| Usure | Portées polies sur l'avant, croûte de graisse graphitée au bord |
| Son | Soupir mat à chaque foulée |
| Défaillance | Coussinet ovalisé : la hanche claque au posé du talon |

### AUT-JAMBE-HANCHE-02 Vérin de force droit

| Champ | Valeur |
|---|---|
| Fonction | Se relever, monter, porter |
| Matière | Corps laiton 70/30, tige acier, segments de fonte, garniture d'amiante graphitée |
| Cotes (mm) | Alésage 32, tige 16, course 121 |
| Liaison | Tourillon Ø 12 au bassin, axe Ø 12 sur la cuisse |
| Mouvement | Double effet ; en dérivation pendant la marche |
| Usure | Tige miroir sur les 55 mm de la marche, terne au-delà |
| Son | Chuintement long quand il travaille, rien quand il balance |
| Défaillance | Garniture cuite : huile brune le long de la cuisse, hanche qui s'affaisse |

### AUT-JAMBE-HANCHE-03 Piston de relance

| Champ | Valeur |
|---|---|
| Fonction | Donner la poussée de chaque pas droit |
| Matière | Acier au creuset dans un fourreau de bronze |
| Cotes (mm) | Ø 16, course 18,3 |
| Liaison | Bridé au flanc du gros vérin par deux vis à tête carrée (K-M05) |
| Mouvement | Simple effet, rappel par ressort en fil de 2 (local) |
| Usure | Bout de tige maté là où il frappe la palette de la cuisse |
| Son | « Tchk » bref à l'image 20 |
| Défaillance | Grippé : la jambe droite boite à son tour et le gros vérin vide l'accumulateur |

### AUT-JAMBE-HANCHE-04 Butée de bassin

| Champ | Valeur |
|---|---|
| Fonction | Arrêter la chute du bassin à 4° |
| Matière | Fer forgé, pile de rondelles élastiques en acier |
| Cotes (mm) | Patin 30 × 40 à 60 de l'axe d'abduction, 4 rondelles Ø 40, vis W 3/8 |
| Liaison | Vissée au bassin, face à un bossage du haut de cuisse |
| Mouvement | Choc à chaque appui ; le pivot d'abduction va librement de 4° dedans à 10° dehors (local) |
| Usure | Bossage brillant, rondelles bleuies |
| Son | Toc grave, une fois par pas |
| Défaillance | Rondelle fendue : le roulis double et les cheminées oscillent (R-M09) |

### AUT-JAMBE-HANCHE-05 Renvoi coaxial de remontage

| Champ | Valeur |
|---|---|
| Fonction | Faire franchir la hanche à l'arbre venu du genou, à tout angle |
| Matière | Deux paires coniques, acier contre laiton |
| Cotes (mm) | z 16 et z 16, module 1 (K-M01), arbre Ø 6 dans le tourillon creux, petit joint à croisillon après la hanche |
| Liaison | Carter en laiton sur la cuisse, deux paliers par roue (R-M02) |
| Mouvement | Tourne avec le genou ; le balancement de la cuisse lui ajoute 0,12 tour par foulée |
| Usure | Dents luisantes, limaille au fond du carter |
| Son | Ronron discret, sensible à l'oreille collée au bassin |
| Défaillance | Goupille de pignon cisaillée : le genou travaille et le barillet ne reçoit rien |

Un joint à croisillon seul ne supporterait pas 100° de flexion. Deux renvois coniques autour de l'axe s'en moquent.

### AUT-JAMBE-HANCHE-06 Longeron de cuisse droit

| Champ | Valeur |
|---|---|
| Fonction | Ossature porteuse entre hanche et genou |
| Matière | Deux plats d'acier, entretoises de laiton |
| Cotes (mm) | 430 entre axes, plats 40 × 8 écartés de 90 ; 72 MPa sous 306 N·m |
| Liaison | Vis fendues ; soufflet de toile d'amiante goudronnée au pli de hanche, deux colliers |
| Mouvement | Rigide |
| Usure | Arêtes polies par le tablier d'amiante du chauffeur |
| Son | Tinte quand une pelle le heurte |
| Défaillance | Entretoise desserrée : grincement à chaque appui |

### AUT-JAMBE-HANCHE-07 Vérin et cuisse de série III

| Champ | Valeur |
|---|---|
| Fonction | Pousser la jambe gauche et loger sa boîte à ressort |
| Matière | Fer noir riveté, fonte pour le corps du vérin |
| Cotes (mm) | Alésage 32, course 90 ; plats 50 × 8, rivets Ø 6 au pas de 18 (K-M06) |
| Liaison | Raccords au filet ancien, adaptés au bassin de série VII |
| Mouvement | Pousse en arrière ; la pesanteur et l'élan font le retour |
| Usure | Rouille aux têtes de rivets, deux rivets neufs en laiton |
| Son | Cognement quand l'huile arrive d'un coup |
| Défaillance | Rivet cisaillé : la cuisse se vrille et le sabot pointe dehors |

## 5. Montage dans l'ordre
1. Chasser les coussinets, engager les tourillons creux dans la chape.
2. Glisser l'arbre coaxial, caler les deux renvois, vérifier qu'il tourne à deux doigts.
3. Présenter le longeron, goupiller, poser le vérin puis la relance.
4. Régler la butée à 4° avec une cale, freiner la vis au fil d'acier.
5. Raccorder, purger au point haut, essayer à 80 bar, fermer le soufflet.

## 6. Pannes et réparation de fortune
- Relance grippée : la démonter, marcher sur le gros vérin, compter un poste supplémentaire par jour.
- Rondelle de butée fendue : empiler des rondelles de chaudronnerie, au prix d'un toc plus sec.
- Fuite de garniture : resserrer le presse-étoupe d'un sixième de tour, pas plus, sinon la hanche durcit.

## 7. Pour la 3D
Engrenages, rivets et vis par les [générateurs partagés](../../production/pipeline/generateurs-parametriques.md) (R-P04). Amplitude en marche : droite −14° à +31°, gauche −12° à +30°, roulis du bassin 4°, fauchage gauche 7°. Lisible à 1 m : deux tiges à droite, une seule à gauche. Matières : [laitons](../../image-et-son/materiaux/laitons-et-bronzes.md), [fers et aciers](../../image-et-son/materiaux/fers-et-aciers.md).

## 8. Un détail qui raconte
Sur la butée gauche, quelqu'un a glissé une cinquième rondelle, d'un diamètre différent, poinçonnée d'un « 7 ». Elle réduit le roulis d'un degré. La Fonderie n'en pose que quatre : un autre chauffeur s'est fatigué de le voir tanguer.
