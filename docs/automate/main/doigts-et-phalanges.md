# AUT-MAIN-DOIGTS : Doigts et phalanges

## Fonction
Quatre doigts et un pouce enveloppent un objet de forme inconnue et le serrent. La fermeture ne demande qu'un câble par doigt : la forme se règle toute seule par les bras de levier et les ressorts. Le pincement du pouce et de l'index atteint 140 N (K-H08).

## Principe et calcul
Chaque doigt a trois articulations, nommées à l'atelier MCP (à la paume), PIP (au milieu), DIP (au bout). Le câble passe côté intérieur sur une poulie de rayon 16 mm à la MCP et 11 mm à la PIP, puis s'ancre dans la phalange médiane. La DIP n'est pas tirée : une biellette la fait plier des deux tiers de l'angle de la PIP.

**Ordre de fermeture.** Un ressort spiral rouvre chaque articulation tirée. Le câble doit dépasser C / r pour la mettre en mouvement :

| Articulation | Couple du ressort, ouvert puis fermé (N·m) | Tension équivalente (N) |
|---|---|---|
| MCP, r = 16 | 0,16 puis 0,24 | 10 puis 15 |
| PIP, r = 11 | 0,22 puis 0,36 | 20 puis 33 |

La MCP finit sa course à 15 N avant que la PIP démarre à 20 N : le doigt descend d'abord tout droit, puis s'enroule. Si la première phalange touche l'objet, la tension monte et la PIP part aussitôt. Le doigt n'a pas besoin de savoir ce qu'il tient.

**Posture de pince.** Contact au milieu du patin, 11 mm après la DIP ; MCP 45°, PIP 40°, DIP 27°. Bras de levier de la force :

- DIP : 11 mm
- PIP : 11 + 26 × cos 26,7° = 34,2 mm
- MCP : 34,2 + 40 × cos 66,7° = 50,1 mm

Un câble unique n'équilibre les deux articulations que si le rapport des poulies suit le rapport des bras : 50,1 / 34,2 = 1,46 et 16 / 11 = 1,45. Les rayons choisissent donc la posture où le doigt pince sans glisser.

**Tension**, ressorts compris (0,21 et 0,28 N·m dans cette posture), F = 140 N :

- T = (F × d + C) / r
- T_PIP = (140 × 0,0342 + 0,28) / 0,011 = 461 N
- T_MCP = (140 × 0,0501 + 0,21) / 0,016 = 451 N

Le câble se dimensionne sur 461 N côté doigt (voir [cables-et-tambours.md](cables-et-tambours.md)).

**Course.** s = r × θ : 16 × 70° = 19,5 mm, plus 11 × 90° = 17,3 mm, soit 36,8 mm. Elle ne dépend pas des longueurs de phalanges : les quatre tambours et les quatre moteurs sont interchangeables (R-M08).

**Port en crochet.** 100 kg (K-H05) sur quatre doigts font 245 N chacun, posés sur la médiane à 12 mm de la PIP : T = 245 × 12 / 11 = 267 N. La vis sans fin tient sans courant.

| Doigt | Proximale | Médiane | Distale |
|---|---|---|---|
| Index (I) | 40 | 26 | 22 |
| Médius (M) | 42 | 28 | 23 |
| Annulaire (A) | 39 | 26 | 22 |
| Auriculaire (E, « extrême ») | 33 | 22 | 20 |

Largeur 20 mm, entraxe des doigts 22 mm. Cotes locales.

## Pièces P4

### AUT-MAIN-DOIGTS-01 Phalange proximale en fourche
| Champ | Valeur |
|---|---|
| Fonction | Porte le doigt depuis l'arbre des jointures, enserre le réa sans le toucher |
| Matière | Acier au creuset (K-M07), deux flasques découpées et entretoisées |
| Cotes (mm) | Entraxe 40 ; flasques de 3 ; écartement 9 ; moyeu alésé à 10, bague bronze |
| Liaison | Enfilée sur l'arbre des jointures (PAUME-02) ; axe PIP Ø 5 à tête fendue |
| Mouvement | 0 à 70° |
| Usure visible | Arêtes intérieures polies par le manche de pelle, bleui de chauffe sur le dessus |
| Son | Choc sourd sur la butée d'ouverture |
| Défaillance | Flasque voilée par un coup de volant : le doigt ferme de travers et frotte son voisin |

### AUT-MAIN-DOIGTS-02 Réa de jointure
| Champ | Valeur |
|---|---|
| Fonction | Bras de levier de la MCP ; sa moitié haute forme la jointure au dos de la main |
| Matière | Laiton 70/30, quatre lumières, bague en bronze phosphoreux |
| Cotes (mm) | Ø 32 à l'axe du câble ; largeur 8 ; alésage 10 ; gorge de rayon 0,7 |
| Liaison | Folle sur l'arbre des jointures, entre les deux flasques proximales |
| Mouvement | La course du doigt la fait tourner de 131° ; elle revient à l'ouverture |
| Usure visible | Gorge brillante, lumières bouchées de suie, ailes polies |
| Son | Ronron bref ; couine à sec |
| Défaillance | Bague grippée : le câble frotte sur une roue arrêtée, le doigt devient lent et le moteur chauffe |

### AUT-MAIN-DOIGTS-03 Phalange médiane et galet de PIP
| Champ | Valeur |
|---|---|
| Fonction | Reçoit l'ancrage du câble et loge la biellette |
| Matière | Coque laiton 70/30 sur âme d'acier ; galet en bronze |
| Cotes (mm) | Entraxe 26 ; galet Ø 22, alésage 5 ; chape d'ancrage à 9 sous l'axe |
| Liaison | Sur l'axe PIP ; embout serti du câble retenu par un axe Ø 2,5 et une goupille fendue |
| Mouvement | 0 à 90° |
| Usure visible | Coque rayée en biais, goupille brillante car souvent changée |
| Son | Tic de la goupille qui prend son jeu |
| Défaillance | Goupille cisaillée : le câble part, les spiraux rouvrent le doigt d'un coup |

### AUT-MAIN-DOIGTS-04 Biellette de couplage
| Champ | Valeur |
|---|---|
| Fonction | Fait suivre la DIP : deux tiers de l'angle PIP ; reprend 140 × 0,011 = 1,54 N·m |
| Matière | Tige d'acier au creuset |
| Cotes (mm) | Ø 3 ; entraxe 27 ; levier 6 à la distale, soit 257 N en bout de tige |
| Liaison | Croisée dans la médiane, de la proximale à la distale, deux axes Ø 3 |
| Mouvement | Pousse et tire, DIP de 0 à 60° |
| Usure visible | Ligne luisante sur la tige, croissant de graisse dans la fenêtre de visite |
| Son | Aucun ; un jeu donne un claquement double |
| Défaillance | Biellette tordue : le bout du doigt reste levé ou crochu |

### AUT-MAIN-DOIGTS-05 Ressorts spiraux de rappel
| Champ | Valeur |
|---|---|
| Fonction | Rouvrir le doigt et ordonner la fermeture |
| Matière | Lame d'acier à ressort, bleuie |
| Cotes (mm) | Cage ouverte Ø 14 ; lame 4 × 0,5 à la MCP, 4 × 0,6 à la PIP |
| Liaison | Centre claveté à l'axe, queue accrochée à un téton de la phalange suivante |
| Mouvement | Les spires se resserrent à la fermeture, visibles sur le flanc |
| Usure visible | Spires ternies, une lame changée plus bleue que ses voisines |
| Son | Friselis métallique au retour |
| Défaillance | Lame rompue : le doigt reste mou et fermé, le câble ne sachant que tirer |

### AUT-MAIN-DOIGTS-06 Phalange distale à patin de mailles
| Champ | Valeur |
|---|---|
| Fonction | Toucher l'objet, accrocher sans fondre, loger le bouton à charbon |
| Matière | Coque laiton ; cotte de mailles de bronze sur toile d'amiante nue, sans goudron qui collerait au chaud |
| Cotes (mm) | 22 × 18 ; anneaux Ø 2 en fil de 0,4 ; logement Ø 12 (CAPTEURS-01) ; bec arrière de 2 pour soulever une goupille |
| Liaison | Axe DIP Ø 4 ; mailles serrées par un cadre à quatre vis fendues Ø 1,6 |
| Mouvement | Suit la biellette |
| Usure visible | Mailles aplaties et dorées au point de pince, noires autour |
| Son | Grattement fin sur la tôle |
| Défaillance | Anneaux rompus : l'amiante s'effiloche, la prise glisse |

### AUT-MAIN-DOIGTS-07 Pouce
| Champ | Valeur |
|---|---|
| Fonction | Contre-appui de la pince ; un seul mouvement tiré, le bout couplé |
| Matière | Acier au creuset, coque laiton |
| Cotes (mm) | Phalanges 36 et 24 ; réa Ø 32 à la base ; bout couplé à 20° en pince |
| Liaison | Sur le pivot d'opposition (PAUME-06), câble propre |
| Mouvement | Flexion 0 à 60°, course 16,8 mm |
| Usure visible | Patin le plus aplati des cinq |
| Son | Coup mat quand il rencontre l'index |
| Défaillance | Biellette du bout desserrée : la pince ripe |

Pince du pouce : bras de 11 + 36 × cos 20° = 44,8 mm, T = (140 × 0,0448 + 0,2) / 0,016 = 405 N.

## Montage dans l'ordre
1. Assembler la distale et la médiane sur l'axe DIP, poser la biellette.
2. Monter le galet, la proximale et l'axe PIP, accrocher les spiraux.
3. Présenter les flasques autour du réa et enfiler l'arbre des jointures.
4. Coucher le câble en gorge, goupiller l'embout sur la médiane.
5. Fermer à la main : la base doit plier avant le bout.
6. Graisser les axes par leur vis-bouchon Ø 3 (R-M08).

## Pannes et réparation de fortune
- Goupille perdue : un rivet Ø 3 (K-M06) enfilé et simplement replié.
- Spiral rompu : une bande de toile d'amiante tendue au dos du doigt rouvre mal, mais rouvre.
- Biellette tordue : la redresser à froid ; faute de tige, la remplacer par un fil d'acier triplé qui bloque la DIP à 25°.

## Pour la 3D
Générateur de doigt paramétrique (longueurs, rayons, largeur) à ajouter à [generateurs-parametriques.md](../../production/pipeline/generateurs-parametriques.md) ; mailles par le même outillage (R-P04). Détail à 10 cm : anneaux, têtes fendues, lettres. Animation : une valeur de fermeture pilote MCP (0 à 70° sur la première moitié), PIP (0 à 90° sur la seconde), DIP = 2/3 de PIP, réa du même angle que la MCP, puis encore 62° pendant la PIP (131° en tout).

## Un détail qui raconte
Le réa de l'annulaire n'est pas de série. On l'a tourné dans un petit volant de vanne réformé de la Chaudière-mère : entre deux lumières on lit encore la moitié d'une flèche et « OUVR ». Chaque fois que le 0417 ferme le poing, la flèche tourne à rebours de ce qu'elle annonce.
