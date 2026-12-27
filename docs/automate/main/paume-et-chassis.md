# AUT-MAIN-PAUME : Paume, châssis et flasque de poignet

## Fonction
La paume porte l'arbre des jointures, le pivot du pouce et les butées de gaines, puis transmet les efforts au poignet. Elle ne contient aucun moteur, aucune huile, aucune vapeur (R-M05) : un chauffeur peut l'approcher d'une porte de foyer sans rien faire bouillir. Le fer porte, le laiton couvre et montre (R-V01).

## Principe et calcul
Dimensions hors tout : paume 100 × 96 × 30 mm, main ouverte 190 mm du poignet au bout du médius, 1,3 kg sans la cassette (local), sur les 14 kg du bras (K-C02).

**Arbre des jointures.** Un seul arbre porte les quatre réas et les quatre fourches, sur deux joues et un appui central, deux doigts par travée. Faces intérieures des joues aux cotes 0 et 88, appui central de 42,5 à 45,5, axes des doigts à 10,5, 32,5, 55,5 et 77,5 mm. Cas de charge prudent : 650 N par doigt, à 12,5 mm du milieu d'une joue, travée prise comme posée (majorant).

- Moment : M = 650 × 12,5 = 8 100 N·mm
- Contrainte dans un arbre Ø 10 : σ = 32 M / (π d³) = 83 MPa
- Appui central, 3 mm, arbre fixe donc sans glissement : matage 1 300 / (10 × 3) = 43 MPa, sans souci sur fer
- Bague de réa, qui glisse, largeur 8 : p = 650 / 80 = 8,1 MPa, sous les 10 MPa admis (local) pour le bronze phosphoreux

À la pince, la résultante du câble sur un réa enroulé de 45° vaut 2 × 461 × sin 22,5° = 353 N : la marge réelle est large, sauf sans graisse.

**Flasque.** Charge nominale 100 kg au bout du bras (K-H05) : 981 N à 70 mm de la face, moment 69 N·m. Flasque carrée de 40 aux cotes du [poignet](../bras/poignet.md). Deux vis travaillent à 34 mm de l'arête d'appui : 69 / (2 × 0,034) = 1 010 N par vis. Noyau d'une vis Ø 4 (filet à 55°, K-M05), environ 7,5 mm² : 135 MPa, tenable pour l'acier au creuset (K-M07).

## Pièces P4

### AUT-MAIN-PAUME-01 Étrier de paume
| Champ | Valeur |
|---|---|
| Fonction | Bâti unique : deux joues et un appui central reliant l'arbre à la flasque |
| Matière | Fer noirci, forgé puis percé ; entretoises rivetées |
| Cotes (mm) | Joues de 4 ; appui central 3 ; fond 3 ; rivets Ø 3 au pas de 9 (K-M06) |
| Liaison | Flasque rivetée par quatre rivets Ø 6 ; capots vissés |
| Mouvement | Aucun |
| Usure visible | Rouille rousse sur les arêtes mises à nu, noir gras dans les angles |
| Son | Sonne clair quand un marteau de chauffe le heurte |
| Défaillance | Joue criquée au trou de l'arbre : les doigts prennent du jeu et cliquettent |

### AUT-MAIN-PAUME-02 Arbre des jointures foré
| Champ | Valeur |
|---|---|
| Fonction | Axe commun des MCP et conduit de graisse des quatre réas |
| Matière | Acier au creuset trempé et poli |
| Cotes (mm) | Ø 10 × 96 ; canal axial Ø 3 ; quatre trous radiaux Ø 1,5 ; godet à vis en bout |
| Liaison | Ajusté dans les trois appuis de l'étrier, bloqué en rotation par un ergot, écrou carré à l'autre bout |
| Mouvement | Fixe ; fourches et réas tournent autour |
| Usure visible | Bourrelets de graisse minérale sortant des quatre jointures après un graissage |
| Son | Petit soupir quand la graisse chasse l'air |
| Défaillance | Canal bouché par la cendre : une jointure grippe, toujours la plus loin du godet |

Un quart de tour du godet au début de chaque quart suffit pour les quatre.

### AUT-MAIN-PAUME-03 Peigne et butées de gaines
| Champ | Valeur |
|---|---|
| Fonction | Recevoir les six gaines venues du poignet et présenter chaque câble dans le plan de son réa ; porter la compression des gaines |
| Matière | Bloc de bronze à six logements |
| Cotes (mm) | 60 × 12 × 10 ; logements Ø 4,5 profonds de 8 ; sorties évasées, rayon 3 |
| Liaison | Deux vis Ø 4 et deux goupilles sur le fond de l'étrier, qui reprend environ 1 800 N les quatre doigts chargés |
| Mouvement | Fixe |
| Usure visible | Sorties ovalisées en trait brillant |
| Son | Sifflement du câble à sec |
| Défaillance | Embout sorti de son logement : le doigt perd sa course et le peson lit zéro |

### AUT-MAIN-PAUME-04 Capot dorsal ajouré
| Champ | Valeur |
|---|---|
| Fonction | Protéger les flancs et l'arrière des réas en les laissant voir |
| Matière | Laiton 70/30 embouti de 0,8 ; quatre échancrures |
| Cotes (mm) | 92 × 70 ; échancrures de 10 sur 24 ; six vis fendues Ø 3 (K-M05) |
| Liaison | Sur six pattes de l'étrier, rondelles de laiton |
| Mouvement | Fixe ; s'ôte pour le câblage |
| Usure visible | Laiton poli sur la crête, coup mat près de l'auriculaire, numéro de série |
| Son | Tintement si une vis manque |
| Défaillance | Capot enfoncé contre un réa : raclement continu, doigt lent |

### AUT-MAIN-PAUME-05 Écran de chaleur intérieur
| Champ | Valeur |
|---|---|
| Fonction | Garder la graisse sous 90 °C (local) quand la main tient un volant brûlant |
| Matière | Deux tôles de fer-blanc, lame d'air, face externe en cotte de mailles sur amiante |
| Cotes (mm) | 90 × 70 ; tôles de 0,5 écartées de 3 sur quatre entretoises de porcelaine |
| Liaison | Quatre vis à tête carrée, démontables à la pince |
| Mouvement | Fixe |
| Usure visible | Mailles bleuies, fer-blanc irisé, escarbilles incrustées |
| Son | Bourdonne sous la pelle qui vibre |
| Défaillance | Entretoise cassée : les tôles se touchent, la graisse coule en gouttes au poignet |

### AUT-MAIN-PAUME-06 Pivot d'opposition du pouce
| Champ | Valeur |
|---|---|
| Fonction | Amener le pouce face à l'index ou le ranger à plat pour prendre un manche |
| Matière | Tourillon d'acier, chape de fer, secteur de laiton |
| Cotes (mm) | Tourillon Ø 8, incliné de 40° ; levier de câble 18 ; débattement 60° |
| Liaison | Voie O de la cassette ; spiral de rappel vers la pose ouverte |
| Mouvement | 18,8 mm de câble pour 60°. La pince de 140 N, à 35 mm de l'axe, donne 4,9 N·m, soit 272 N tenus par la vis sans fin |
| Usure visible | Secteur frotté en éventail |
| Son | Roulement grave suivi d'un arrêt net |
| Défaillance | Câble rompu : le pouce s'écarte sous la charge et l'objet tombe |

### AUT-MAIN-PAUME-07 Flasque de poignet
| Champ | Valeur |
|---|---|
| Fonction | Liaison démontable avec la cage du différentiel |
| Matière | Fer noirci ; quatre vis en acier au creuset |
| Cotes (mm) | 40 × 40 × 4 ; quatre vis Ø 4 à tête carrée sur cercle de 40 ; goupille de centrage Ø 6 ; passage Ø 10 pour le câble électrique |
| Liaison | Sur le porte-satellites de [poignet.md](../bras/poignet.md) ; les gaines passent à l'extérieur, en boucle côté intérieur |
| Mouvement | Suit la flexion (±60°) et la rotation (±90°) |
| Usure visible | Coups de burin de repérage, peinture mangée sous les têtes |
| Son | Claque si une vis a pris du jeu |
| Défaillance | Vis rompue : la main bâille et tire sur les signaux |

## Montage dans l'ordre
1. Riveter la flasque à l'étrier.
2. Poser le peigne et le pivot du pouce.
3. Présenter les doigts, enfiler l'arbre à travers fourches, réas et appuis ; serrer l'écrou.
4. Passer les câbles et loger les embouts de gaines.
5. Visser l'écran intérieur, le capot, puis la flasque sur le poignet.
6. Garnir le godet, faire cinq fermetures à vide, essuyer.

## Pannes et réparation de fortune
- Joue criquée : une bride de tôle rivetée à cheval sur la crique, deux rivets Ø 3.
- Vis de flasque rompue : trois vis et un lien de fil d'acier, charge à diviser par deux.
- Canal bouché : le déboucher à l'aiguille de laiton, pousser de l'huile minérale tiède, regarnir.

## Pour la 3D
Étrier et peigne modélisés à la main ; rivets, vis et godet par les générateurs partagés (R-P04, [generateurs-parametriques.md](../../production/pipeline/generateurs-parametriques.md)). Trois lectures (R-D01) : bosses des jointures à 10 m, capot et réas à 1 m, marquages et mailles à 10 cm. La paume ne s'anime pas ; prévoir le démontage du capot et le suintement de graisse.

## Un détail qui raconte
La plaque rivetée sur le capot dit « PROPRIÉTÉ DE LA FONDERIE, 0417 VII, main D » (R-S02). En dessous, à l'intérieur de l'écran, là où aucun contrôle ne regarde, cinq petits traits ont été gravés à la pointe, un par doigt, et le cinquième est barré. Le 0417 ne sait pas qui l'a fait. L'écran vient d'une autre main.
