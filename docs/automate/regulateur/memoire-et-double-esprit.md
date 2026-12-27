# AUT-REG-MEM : Mémoire et double esprit

Sous-système : [Régulateur](README.md).

## Fonction
La mémoire est gravée sur des cylindres de laiton : 4 pour la série VII, 6 pour la série III. Ceux de la III n'ont pas été effacés. Ils ne tournent que si une petite roue entre en prise, et elle n'entre en prise qu'au chaud.

## Principe et calculs
**Écriture.** Deux choses se gravent par frappe de poinçons. Les gestes : une ligne par seconde, cinq poinçons, le même code à 32 valeurs que les [barres](cahier-de-cames.md). Les images : 19 × 19 cupules de 0,05 mm de profondeur au plus, la trame de l'œil (K-C04), une colonne par ligne, donc **19 s par image**.

**Capacité.** Cylindre Ø 24 × 48 : circonférence 75,4 mm ; au pas de 0,6, 125 lignes par tour. Dix bagues de gestes : 1 250 s, soit **21 min**. Trois bagues d'images, six par bague : **18 images**. VII : 84 min et 72 images. III : 125 min et 108 images. Toute la vie de l'autre tient là.

**Quand on grave.** Les poinçons s'arment au-dessus de 48 °C, ou à la fermeture de V24, l'alarme. On ne retient que les moments chauds.

**Comment l'autre remonte.** Au travers de la couture, une **lame bimétallique** : un étai que l'assembleur a fait de deux chutes, laiton et fer, rivées l'une sur l'autre. Flèche δ = 0,75 × Δα × ΔT × L² / h, avec Δα = 7 · 10⁻⁶, L = 75, h = 0,6 : **0,049 mm par degré**. Elle pousse une bascule qui porte le passeur vers la roue du cahier VII. Entraxe à 20 °C : 9,98 mm ; prise pleine à 8,1 (K-M02).

| Température de tête | Entraxe | Pénétration des dents | Ce qui arrive |
|---|---|---|---|
| sous 46 °C | plus de 8,7 | aucune | Rien |
| 46 à 50 °C | 8,7 à 8,5 | jusqu'à 0,2 | Grattement, à-coups : des éclats, une image coupée |
| 50 à 54 °C | 8,5 à 8,3 | 0,2 à 0,4 | Prise intermittente |
| 54 à 58 °C | 8,3 à 8,1 | 0,4 à 0,6 | Prise franche, souvenirs suivis |
| 58 °C et plus | 8,1 (butée) | 0,6 | L'autre tourne en continu |

L'eau de tête tient 8 h (K-T04), la journée en dure 12 (K-A02). Condenseur à sec et burette vide, la fin de chaque quart appartient à l'autre.

**Rapport.** Roue VII de 30 → passeur 24 et 20 → roue III de 25 : 30/24 × 20/25 = **1,0**. La pile III tourne donc à 60 tr/min au lieu des 48 de sa tête d'origine : **ses souvenirs passent 25 % trop vite**. Sens : VII horaire, passeur antihoraire, entrée III horaire, pile III antihoraire, comme à l'origine (R-M03).

**Dans le regard.** Les 19 aiguilles de lecture III sont branchées en parallèle sur les 19 fils de colonnes de l'[œil](../tete/oeil-optique.md). Une colonne de souvenir remplace une colonne de présent, puis la suivante : un volet balaie ce qu'il voit, et derrière le volet il y a ailleurs.

**La contamination.** Entre 48 et 60 °C, les poinçons VII gravent ce qui passe sur les fils de l'œil, souvenirs III compris, et les gestes que les fléaux ont laissé passer. Le 0417 recopie l'autre dans ses propres cylindres. Au bout de quelques chauffes, il ne sait plus lesquels sont à lui.

## Pièces

### AUT-REG-MEM-01 Cylindre de mémoire
| Champ | Valeur |
|---|---|
| Fonction | Conserver gestes et images |
| Matière | Tube de laiton doux ; III : joues de fer |
| Cotes (mm) | VII Ø 24 × 48, paroi 3 ; III Ø 22,4, aminci par seize rabotages |
| Liaison | Sur broche conique, goupille d'entraînement |
| Mouvement | VII : par A3, 12/25, 1 tour en 125 s ; III : par vis et roue de 125 dents sur sa pile |
| Usure visible | Pistes III polies par les relectures ; aucune trace de meule |
| Son | Muet seul |
| Défaillance | Choc : cupules écrasées, image trouée pour toujours |

### AUT-REG-MEM-02 Râteliers tournants
| Champ | Valeur |
|---|---|
| Fonction | Présenter les cylindres à tour de rôle |
| Matière | Disques de laiton (VII), de fer (III) |
| Cotes (mm) | VII Ø 70, 4 broches ; III Ø 82, 6 broches ; croix d'indexage |
| Liaison | Derrière chaque oreille |
| Mouvement | Avance d'une broche en fin de cylindre. III rejoue dans l'ordre et reprend où il s'était arrêté, puis boucle |
| Usure visible | Numéros III frappés à la main, de 1 à 6 |
| Son | Lourd « clonk » toutes les 21 min de relecture |
| Défaillance | Indexage faussé : deux époques mêlées |

### AUT-REG-MEM-03 Graveur à poinçons
| Champ | Valeur |
|---|---|
| Fonction | Écrire |
| Matière | Poinçons d'acier trempé, électroaimants, chariot sur vis |
| Cotes (mm) | 5 poinçons de geste, 19 d'image au pas de 0,25 ; frappe 5 N |
| Liaison | Sur le râtelier VII ; rien de tel ne subsiste côté III |
| Mouvement | Avance d'une bague par tour |
| Usure visible | Pointes émoussées : les souvenirs récents sont plus pâles |
| Son | Crépitement rapide de télégraphe, sous la tempe |
| Défaillance | Poinçon cassé : une ligne aveugle dans toutes les images suivantes |

### AUT-REG-MEM-04 Rabot d'oubli
| Champ | Valeur |
|---|---|
| Fonction | Planer la plus vieille bague avant de la regraver |
| Matière | Lame d'acier, porte-outil à vis micrométrique |
| Cotes (mm) | Passe de 0,05 au rayon ; 20 passes avant le minimum Ø 22 |
| Liaison | Devant les poinçons, même chariot |
| Mouvement | Ne descend que râtelier plein |
| Usure visible | Copeaux de laiton, fins comme de la suie, au fond du capot |
| Son | Chuintement long |
| Défaillance | Passe trop profonde : des années d'un coup |

### AUT-REG-MEM-05 Peigne de lecture
| Champ | Valeur |
|---|---|
| Fonction | Relire au toucher et amplifier 20 fois |
| Matière | Aiguilles d'acier à pointe d'agate, coupelles de grains de charbon |
| Cotes (mm) | 5 et 19 aiguilles ; appui 0,02 N |
| Liaison | VII : relevable, muni d'un volet de retenue qui coupe les barres, pour revoir sans rejouer. III : abaissé en permanence, sans volet |
| Mouvement | Suit les cupules |
| Usure visible | Pointes III piquées, anciennes |
| Son | Grattement de pointe sur une tôle |
| Défaillance | Aiguille III tordue : une bande noire traverse toujours le même endroit des souvenirs |

### AUT-REG-MEM-06 Passeur sur bascule
| Champ | Valeur |
|---|---|
| Fonction | Donner la force de VII à III |
| Matière | Roue et pignon de laiton, bras de fer |
| Cotes (mm) | 24 dents m 0,3 ; 20 dents m 0,5 ; bascule autour de l'axe d'entrée III, a = 11,25 |
| Liaison | Toujours en prise avec la roue III de 25 ; vient chercher la roue VII de 30 |
| Mouvement | Pivote de la valeur de la flèche |
| Usure visible | Bouts de dents mâchés par les demi-prises ; poinçon du banc d'effacement de la Fonderie sur le bras |
| Son | Le grattement, puis le « tchac » de la prise : l'annonce |
| Défaillance | Dent cassée : III saute, les souvenirs bégaient |

### AUT-REG-MEM-07 Lame de couture
| Champ | Valeur |
|---|---|
| Fonction | Étayer, officiellement ; sentir la chaleur, de fait |
| Matière | Laiton 70/30 et fer, 0,3 + 0,3 |
| Cotes (mm) | Longueur libre 75, largeur 6 ; poussée 0,07 N ; butée d'entraxe à 8,1 |
| Liaison | Deux rivets Ø 3 (K-M06) sur la [flasque](../couture-des-deux-moities/flasques-et-boulonnerie.md) |
| Mouvement | Fléchit de 1,9 mm entre 20 et 58 °C |
| Usure visible | Irisation de revenu, côté fer roux |
| Son | Muette |
| Défaillance | Rivet cisaillé : l'autre ne revient plus |

## Montage
1. III : ne rien démonter sans repérer ; l'ordre des six broches est la seule chronologie.
2. Poser râtelier, chariot, rabot, poinçons, peigne VII.
3. Présenter la bascule, contrôler au calibre 9,98 mm à 20 °C.
4. Raccorder les 19 fils III au bornier de l'œil.

## Pannes et réparation de fortune
- Faire taire l'autre : remplir la réserve d'eau, sortir au froid (K-V04), ou coincer une cale de mica sous la bascule.
- L'appeler : boucher un échappement de la couronne. La tête monte ; à 60 °C l'échappement se dérègle (K-T01). La fenêtre est de dix degrés.
- Cylindre tombé : ne pas essuyer, souffler.

## Pour la 3D
- Cylindres : relief par texture de déplacement issue de vraies trames 19 × 19 ; râteliers en instances.
- Animation : bascule de 1,9 mm pilotée par la température ; passeur visible derrière le balancier, à 7 heures dans le hublot.
- Volet de souvenir : en vue subjective, 19 bandes remplacées à une par seconde, image III en 19 × 19, lueur rouge sombre de l'œil gauche (K-C04).

## Un détail qui raconte
La dernière bague du sixième cylindre III s'arrête au tiers d'une image. Dix-neuf colonnes étaient prévues, sept sont frappées : le bas d'une grille de foyer et une forme penchée. Personne n'a relevé les poinçons. Ils ont cessé de frapper pendant qu'il regardait.
