# AUT-REG-BARIL : Barillet et remontage

Sous-système : [Régulateur](README.md).

## Fonction
Le barillet est la réserve de vie du 0417 : 30 h de marche (K-E13). Il est logé à la nuque, à cheval sur la couture : c'est la seule pièce neuve que les deux moitiés de la tête se partagent. Il se remonte par la marche, à défaut avec une clé carrée de 9 mm (K-E14).

## Principe et calculs
**Ressort.** Lame de 34 × 0,75 mm, longue de 4,0 m, dans un tambour de Ø intérieur 90 autour d'un noyau de Ø 24 (local).
- Couple bandé : M = σ b t² / 6 avec σ = 1 490 MPa → **4,75 N·m**.
- Raideur : E I = 210 000 MPa × 34 × 0,75³ / 12 = 0,251 N·m² ; chute sur 6 tours : ΔM = 2π E I × 6 / L = **2,37 N·m**, couple en fin de course 2,38.
- Énergie utile : (4,75 + 2,38) / 2 × 6 × 2π = **134 J**, pour 127 J demandés par le [train](train-de-rouage.md) : 6 % de marge.
- Masse de la lame : 102 cm³, **0,80 kg**.

La lame pourrait donner près de 12 tours. L'**arrêtage** à croix n'en laisse passer que 6, au milieu : ni le haut, qui casse, ni le bas, où le couple s'effondre. L'Ouvré ne ralentit donc pas en mourant. Il s'arrête d'un coup, à pleine cadence.

**Clé.** Pignon de 12, roue de 80, module 0,5, entraxe 23,0 mm. Rapport 6,67 : 6 tours × 6,67 = **40 tours de clé** (K-E14). Couple à la main : 4,75 / (6,67 × 0,96) = **0,74 N·m**, 40 secondes à un tour par seconde.

**Marche.** La réserve se vide de 4,8 tours par jour. Le [genou droit](../jambe/genou.md) rend 6,1 tours de clé par heure marchée, soit 6,1 / 6,67 = 0,9 tour de barillet et 0,9 × 2π × 3,57 = **20 J/h**, 5,7 mW. Quatre heures de marche (local) en rendent 3,7 sur 4,8 : le reste se donne à la clé. Les jours de longue marche, l'excédent ne doit pas casser la lame. L'accroche extérieure n'est donc pas un crochet mais une **bride glissante** : au-delà de 4,75 N·m, elle patine contre la paroi (R-M04 : le surplus part en chaleur).

Un chauffeur posté 12 h à sa grille piétine et marche peu : il finit ses journées à la clé, ou dépense son lendemain.

## Pièces

### AUT-REG-BARIL-01 Tambour
| Champ | Valeur |
|---|---|
| Fonction | Enfermer le ressort, porter la roue de 96 |
| Matière | Laiton 70/30 (K-M07), joue démontable |
| Cotes (mm) | Ø ext. 96, hauteur 42, paroi 3 ; six encoches internes pour la bride |
| Liaison | Tourne sur l'arbre par deux bagues de bronze ; arbre Ø 8 tenu par la cage et un pont de nuque à cheval sur la couture |
| Mouvement | 1 tour en 5 h |
| Usure visible | Bosse polie à la nuque : on s'adosse dessus |
| Son | Un coup sourd quand la bride saute d'une encoche |
| Défaillance | Joue dévissée : la lame déborde et frotte, réserve réduite de moitié |

### AUT-REG-BARIL-02 Ressort et bride glissante
| Champ | Valeur |
|---|---|
| Fonction | Stocker 134 J, limiter le remontage |
| Matière | Acier au creuset revenu bleu ; bride d'acier de 1,2 ; graisse au graphite |
| Cotes (mm) | 34 × 0,75 × 4 000 ; bride de 140 |
| Liaison | Œil intérieur sur un ergot du noyau ; bride en appui sur la paroi |
| Mouvement | S'enroule sur le noyau, se détend vers la paroi |
| Usure visible | Spires marbrées, une soudure de réparation à 30 cm de l'œil |
| Son | Bride qui cède : « clac » mou, répété quand la marche continue ressort plein |
| Défaillance | Lame rompue : le tambour frappe en arrière, trois tics, puis la dernière minute. Aucun remplacement ne tient dans ce délai |

### AUT-REG-BARIL-03 Croix d'arrêtage
| Champ | Valeur |
|---|---|
| Fonction | Borner la course à 6 tours |
| Matière | Acier trempé |
| Cotes (mm) | Croix à 7 branches, la septième pleine, Ø 22 ; doigt sur disque Ø 16 ; épaisseur 2,5 |
| Liaison | Doigt claveté sur l'arbre, croix sur un tenon de la joue |
| Mouvement | Un septième de tour par tour relatif arbre-tambour |
| Usure visible | La branche pleine est matée par les butées répétées |
| Son | « Toc » sec toutes les 5 h ; butée franche à chaque extrémité |
| Défaillance | Doigt cisaillé : surremontage possible, ou fin de course molle avec gestes pâteux |

### AUT-REG-BARIL-04 Remontoir à clé et rochets
| Champ | Valeur |
|---|---|
| Fonction | Faire entrer le travail, l'empêcher de ressortir |
| Matière | Roue de 80 en bronze, pignon de 12 et cliquets en acier |
| Cotes (mm) | m 0,5 ; d = 40 et 6 ; large 5 (contrainte 380 MPa) ; carré mâle de 9 sous un volet ; rochet 48 dents |
| Liaison | Roue folle sur l'arbre, liée par deux cliquets à ressort |
| Mouvement | Horaire seulement |
| Usure visible | Volet de nuque au bord luisant, carré aux arêtes arrondies |
| Son | Crécelle à la clé, sept claquements par tour |
| Défaillance | Cliquet cassé : la clé revient dans la main et tourne 40 tours, pince brisée possible |

### AUT-REG-BARIL-05 Prise de marche
| Champ | Valeur |
|---|---|
| Fonction | Recevoir le flexible venant de la [jambe](../jambe/genou.md) |
| Matière | Corde d'acier torsadée sous gaine de laiton annelée ; roue libre à galets |
| Cotes (mm) | Flexible Ø 4 ; carré femelle de 4 |
| Liaison | Roue libre sur l'arbre du pignon de clé ; écrou moleté à la nuque, démontable sans outil (R-M08) |
| Mouvement | Par à-coups, au rythme des pas ; un tour de flexible vaut un tour de clé, et la roue libre empêche le ressort de revenir |
| Usure visible | Gaine redressée et recourbée, bagues de réparation en cuivre |
| Son | Vrille brève à chaque pas, audible cou tourné |
| Défaillance | Corde rompue : on ne s'en aperçoit qu'à l'amplitude du balancier, des heures plus tard |

### AUT-REG-BARIL-06 Différentiel de réserve
| Champ | Valeur |
|---|---|
| Fonction | Soustraire la détente du remontage, donner ce qui reste |
| Matière | Deux planétaires et deux satellites coniques en laiton |
| Cotes (mm) | m 0,3 ; 24 et 16 dents ; sortie pignon 12 vers roue 48 (a = 9,0) |
| Liaison | Un planétaire sur l'arbre, l'autre sur le tambour à travers un renvoi qui inverse son sens |
| Mouvement | 6 tours d'écart = 3 tours de porte-satellites = 270° d'aiguille, vers les [trois cadrans](../energie-embarquee/trois-cadrans-et-modes-degrades.md) |
| Usure visible | Laiton clair, peu sollicité |
| Son | Muet |
| Défaillance | Goupille perdue : l'aiguille reste sur « plein » ; panne meurtrière |

## Montage
1. Lover la lame à l'estrapade, jamais à la pince ; la glisser dans le tambour graissé.
2. Accrocher l'œil au noyau, poser la joue et la croix sur la position « vide ».
3. Visser la roue de 96, présenter le barillet entre cage et pont de nuque.
4. Monter roue de 80, cliquets, pignon de clé, puis la roue libre de la prise de marche.
5. Remonter 40 tours : la croix doit buter. Laisser filer 2 tours d'essai.

## Pannes et réparation de fortune
- Pas de clé : une clé à molette ouverte à 9, ou l'entraide ; prêter sa clé est une politesse qui engage.
- Lame criquée près de l'œil, vue à l'entretien : casser à la crique, repercer au rouge et raccourcir ; on perd une demi-heure de réserve par 7 cm. Rompue en service, elle tue.
- Flexible rompu : le déposer et remonter à la clé au début et à la fin de chaque quart.

## Pour la 3D
- Ressort : spirale paramétrique dont le rayon suit la réserve ; visible joue démontée.
- Croix d'arrêtage et roue de 80 par les générateurs partagés ([générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Animation : clé 1 tr/s, crécelle ; tambour fixe à l'échelle d'un plan ; flexible qui tressaille à chaque pas.

## Un détail qui raconte
Sous le volet de nuque, une encoche à la lime pour chaque fois que le 0417 est tombé à moins d'une heure de réserve. Il y en a onze. Les trois premières sont d'une autre lime, plus grosse, et le volet est pourtant neuf : quelqu'un a reproduit, de mémoire, un compte qu'il tenait ailleurs.
