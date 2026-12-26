# BES-CHI-GEANT : Géants déchus

[Greffes et chimères](README.md). Constantes : K-B08, K-E08, K-E13, K-H01, K-M01, K-M02, K-M04, K-N06, K-T01, K-V04. Règles : R-B03, R-B05, R-B08, R-M01, R-M02, R-M09, R-M10, R-S02.

## 1. Nom, famille, code
Géant déchu, famille des greffes et parias, ancien colosse (K-B08), code `BES-CHI-GEANT`. La ville dit « un Couché ».

## 2. Métier, et pourquoi cette forme
Un colosse mort ne se relève pas. La [presse de refonte](../machines-de-la-coulee/presse-de-refonte.md) en prend des tronçons, le reste devient un lieu, et ses cames sont effacées sur place devant l'équipe, qui signe. Il arrive que l'équipe signe et n'efface rien. Elle descend alors la chambre des cames dans un sabot ou un caisson de hanche, que personne n'ira ouvrir sous cent tonnes de treillis.

Le Couché garde un métier : abriter. Sa maison est devenue des logements, ses jambes des alcôves, son dos une passerelle. Ceux qui y dorment sont des locataires en règle, et trois ou huit qui ne le sont pas. Lui sait qui marche sur sa tôle, peut fermer une trappe et frapper un avertissement. Eux le remontent et le chauffent. Sa forme est celle de sa chute, et son seul organe neuf est une niche à dormir autour de son esprit (R-B03).

## 3. Silhouette
Un immeuble long et de travers, dont les fenêtres ne suivent aucun étage. D'un côté un treillis monte en rampe et porte du linge de maille ; de l'autre un sabot de cinq mètres sert de toit. Un fût de vapeur fin, venu de nulle part, sort d'un pli de la coque.

## 4. Fiche chiffrée
Cas de référence, une [grue marcheuse](../colosses-de-chantier/grue-marcheuse.md) tombée.

| Grandeur | Valeur (local) |
|---|---|
| Longueur, hauteur à terre | 90 m, 14 m |
| Masse restante | environ 900 t sur 1 400 |
| Habitants | 60 déclarés, dont 8 remonteurs |
| Puissance propre | régulation 6 W mécaniques ; gestes sur accumulateur d'huile |
| Vitesse | un volet en 4 s, une trappe en 10 s |

**Le remonter.** 6 W pendant 24 h font 518 kJ. Une manivelle de 0,3 m, poussée à 120 N et 30 tr/min, donne 113 W. Rendement : deux engrènements à 0,96 (K-M04) et barillet à 0,9, soit 0,83. Il faut 5 530 s de manivelle par jour, **1 h 32**, soit 2 760 tours. À huit, chacun en doit 345, onze minutes et demie.

**Le chauffer sans le cuire.** La chambre, 2 × 1,5 × 1,5 m, a 16,5 m² de parois, sous 150 mm de laine de laitier (λ = 0,06, local). Sa chemise d'eau ne doit pas descendre sous 5 °C, son régulateur ne doit pas passer 60 °C (K-T01). Flux perdu : q = 0,06 × 16,5 × ΔT / 0,15. Chaque dormeur dans la niche rend les 140 W que perd sa cuve (K-E08).

| Dehors (K-V04) | Minimum pour ne pas geler | Maximum avant dérèglement | Dormeurs |
|---|---|---|---|
| −9 °C | 92 W | 455 W | 1 à 3 |
| −25 °C | 198 W | 561 W | 2 à 4 |

Il lui faut quelqu'un à toute heure, par relèves, toute l'année. Huit dormeurs serrés contre lui par grand froid le feraient délirer.

**Cinq questions (R-M01).** Source : bras des remonteurs, corps des dormeurs, piquage sur Veine à 10 bar (K-N06). Transformation : ressort, chaleur, pompe à vapeur chargeant un poids. Mouvement : trappes, volets, coups. Rejet : panache mince, condensats, tic-tac. Entretien : les habitants, par tour inscrit à la craie.

## 5. Anatomie

### BES-CHI-GEANT-01 Chambre des cames déplacée
| Champ | Valeur |
|---|---|
| Fonction | Contenir ce qu'il est : régulateur, cylindres, barillet |
| Matière | Caisson de laiton riveté, chemise d'eau en cuivre, laine de laitier |
| Cotes (mm) | 2 000 × 1 500 × 1 500 ; hublot Ø 200 |
| Liaison | Sur quatre ressorts à lames dans le caisson de hanche |
| Mouvement | Balancier à 2,5 Hz, cylindres lents |
| Usure visible | Traces de palan sur le laiton, tringles rallongées par manchons neufs sur acier ancien |
| Son | Un tic-tac qu'on entend l'oreille sur la tôle, à vingt mètres |
| Défaillance | Eau gelée : la chemise éclate, et au dégel il se dérègle |

### BES-CHI-GEANT-02 Cabestan de remontage
| Champ | Valeur |
|---|---|
| Fonction | Tendre le ressort à la main |
| Matière | Manivelle de fer, roues d'acier, cliquet, compteur à tambour |
| Cotes (mm) | Module 8, z 14/70, a = 336 (K-M02) ; bras 300 |
| Liaison | Scellé au plancher de l'ancienne soute |
| Mouvement | 36 N·m à la manivelle deviennent 173 N·m au barillet |
| Usure visible | Poignée brillante, sol creusé de deux arcs par les sabots |
| Son | Cliquet lourd, un coup par dent |
| Défaillance | Cliquet cassé : la manivelle repart à l'envers et frappe |

### BES-CHI-GEANT-03 Niche des dormeurs et trappe
| Champ | Valeur |
|---|---|
| Fonction | Capter la chaleur des cuves au profit de l'esprit |
| Matière | Banquettes de tôle, rideaux de maille, trappe à contrepoids |
| Cotes (mm) | Quatre places de 1 900 × 600 ; trappe 500 × 500 |
| Liaison | Autour de trois faces de la chambre |
| Mouvement | La trappe s'ouvre quand une lame bimétallique passe 45 °C dans la chambre |
| Usure visible | Quatre empreintes polies, une plaque « DEUX AU MOINS. TROIS AU PLUS. » |
| Son | La trappe tombe d'un coup, et le froid réveille tout le monde |
| Défaillance | Lame faussée : la trappe reste fermée, il se met à fermer des volets au hasard |

### BES-CHI-GEANT-04 Accumulateur à poids
| Champ | Valeur |
|---|---|
| Fonction | Fournir l'effort des gestes sans chaudière |
| Matière | Piston d'acier, cylindre récupéré d'un vérin de jambe, tronçon de flèche en contrepoids |
| Cotes (mm) | Piston Ø 200, course 1 000 ; masse 25,6 t pour 80 bar (K-H01) |
| Liaison | Vertical dans l'ancien mât couché, sur guides |
| Mouvement | Stocke 31 L et 251 kJ ; une petite pompe à vapeur le relève en un quart d'heure |
| Usure visible | Guides suiffés, colonne graduée où l'on lit sa réserve |
| Son | Soupir long quand le poids redescend |
| Défaillance | Joint percé : le poids se pose en une nuit et le géant ne bouge plus (R-M09) |

31 L poussent un vérin de 100 mm, 63 kN, sur 4 m de course en tout. Le Couché a quatre mètres de gestes par charge.

### BES-CHI-GEANT-05 Nerf de tringles
| Champ | Valeur |
|---|---|
| Fonction | Sentir les pas, commander trappes et marteaux |
| Matière | Tringles d'acier sur guides de bronze, renvois d'équerre, palpeurs |
| Cotes (mm) | Ø 12, jusqu'à 60 m par ligne ; un guide tous les 1 500 |
| Liaison | De la chambre aux marches, portes et poutres |
| Mouvement | 5 à 30 mm de course |
| Usure visible | Raccords de six aciers différents |
| Son | Grincement qui court le long du mur avant qu'une porte ne bouge |
| Défaillance | Tringle prise dans le givre : un quart de lui ne répond plus |

## 6. Expression (R-B05)
Canaux : les coups dans la coque, les volets, la trappe, le panache.
- **Peur** : tous les volets clos, plus un coup, la trappe fermée malgré la chaleur.
- **Joie** : au retour d'un locataire attendu, il frappe quatre longs et deux brefs, le rythme des Souffleurs.
- **Fatigue** : ressort bas, les coups s'espacent, un volet s'arrête à mi-course et y reste.

## 7. Comportement, langage, vie sociale
Il parle avec ses pièces : un volet qu'on soulève et lâche pour « oui », deux pour « non ». Au pas d'un [Huissier](../ordre-et-police/huissier-de-chaleur.md), plus lourd qu'un voisin, il abaisse la trappe de la niche. La Fonderie le voit comme un immeuble sans titre et facture 2 th la nuit d'alcôve (K-A09). Les habitants versent, pour que personne ne vienne compter.

## 8. Trois individus
- **Grand-Pas**, grue tombée en travers de l'Étage de Cendre, loge du monde dans ses quatre jambes. Il refuse de fermer sa trappe tant que son ancien contremaître, froid et endetté, n'est pas rentré dormir.
- **La Culée**, tronçon d'un [poseur de ponts](../colosses-de-chantier/poseur-de-ponts.md) manquant à la pesée des sept wagons, porte le bout d'une passerelle de fortune. Elle corrige les passants trop chargés en frappant une fois, et n'admet pas qu'on passe à deux.
- **Midi**, [marteleur](../colosses-de-chantier/marteleur-de-pieux.md) assis sur son dernier pieu, ne frappe qu'un coup par jour, à midi, de son marteau à demi bloqué. Les galeries règlent leur piquage dessus, et il le déplace de sept minutes quand un contrôle est annoncé.

## 9. Pannes et mort
Chemise gelée, barillet oublié, voûte qui cède sous le poids. Il meurt d'un quartier vidé : sans huit paires de bras, personne ne tient 1 h 32 de manivelle par jour longtemps. Réparation de fortune : une chute d'eau de purge sur une roue, qui remonte mal mais sans dormir. Découvert, il est effacé pour de bon et ses signataires de l'effacement passent aux comptes pour faux (R-S02).

## 10. Pour la 3D
- **Générateurs** : treillis déformé par la chute, rivets, tringles et renvois, linge de maille ([générateurs](../../production/pipeline/generateurs-parametriques.md)).
- **Cycles** ([rig](../../production/pipeline/rig-et-animation.md)) : manivelle à 30 tr/min ; course d'une tringle visible sur quatre guides puis volet ; descente du contrepoids.
- **Plan idéal** : un locataire tourne la manivelle en plan serré. Derrière le hublot, les cylindres avancent, et au fond du cadre une fenêtre à quinze mètres se ferme.
