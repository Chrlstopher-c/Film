# ART-MAT-FER Fers et aciers

Sous-système : [matériaux et patines](README.md). Constantes : K-M06, K-M07, K-C03, K-C06, K-E01, K-E07, K-E08, K-V01, K-V04. Règles : R-V01, R-V02, R-V03, R-B02, R-M08.

## 1. Fonction

Le fer porte, l'acier coulisse (R-V01). Ensemble ils font le fond sombre contre lequel le laiton se lit, et la moitié gauche du héros (K-C03). Cette fiche couvre aussi les tôles, le zinc, le fer-blanc et les peintures.

## 2. Principe et calcul

**La rouille gonfle, le rivet tient.** Un joint riveté mal graissé perd du métal entre ses deux tôles. À 0,02 mm par an ([usure](../../automate/entretien-et-pannes/usure-visible.md)), la série III en a perdu 0,84 mm en 42 ans (an 52, K-C03, à an 94, K-V01). L'oxyde occupe environ 2,2 fois le volume du métal mangé (local) : 1,85 mm, soit jusqu'à **1 mm d'écartement**. Pour plier une tôle de 2 mm encastrée entre deux rivets de Ø 6, au pas de 18 (K-M06), il faut q = 2 × σ × (e / pas)² = 2 × 200 MPa × (2/18)² = 4,9 MPa (local). La rouille pousse bien davantage. Chaque rivet reprend alors q × pas² = 1,6 kN, soit 57 MPa dans sa tige : il tient. La vieille tôle prend donc la forme d'un matelas, bombée entre des rivets restés au fond.

**La couleur de chaleur exige du métal nu et chaud.** La cuve contient de l'eau à 201 °C (K-E01), mais sa tôle extérieure, sur 25 mm de laine (K-E08), perd 140 W par 0,39 m² (cylindre K-E07 habillé) et reste vers 15 à 30 °C dehors. Elle ne bleuit jamais. Le jaune d'or (vers 220 °C) et le bleu (vers 300 °C) vont aux faces qui voient la flamme.

## 3. Pièces

### ART-MAT-FER-01 Fer noir forgé

| Champ | Valeur |
|---|---|
| Emploi | Ossature et tôles de série III, ferrures, grilles (`fer_noir`, 4) |
| Couleur linéaire | (0,052 ; 0,048 ; 0,045), jusqu'à (0,22 ; 0,20 ; 0,185) sur les crêtes ; en ville (0,06 ; 0,056 ; 0,054) |
| Métallique | 1 |
| Rugosité | 0,30 à 0,62 |
| Carte d'usure | Crêtes du martelage polies ; creux gras et noirs |
| Échelle des rayures | Coups de marteau de 8 à 25 mm, creux de 0,3 à 1,4 ; rayures rares de 0,2 à 0,8 mm |
| Son au choc | Grave, court, avec un ferraillement si un rivet a du jeu |
| Défaillance | Pliure à froid par −25 °C : la paille de forge s'ouvre |

Recette : Voronoi d'échelle 0,6 (facettes de 16 mm), F1 au carré en Bump, pente aléatoire par cellule ; différence F2 moins F1 sous 0,16 pour les crêtes, qui descendent la rugosité à 0,30. Calamine bleutée (0,060 ; 0,062 ; 0,070) en nappes.

À éviter : un noir pur qui ne renvoie rien ; des facettes toutes de même taille.

### ART-MAT-FER-02 Fonte moulée

| Champ | Valeur |
|---|---|
| Emploi | Bâtis, volutes, contrepoids, pieds de colosses (`fonte`, 5) |
| Couleur linéaire | (0,165 ; 0,155 ; 0,145) ; en ville (0,11 ; 0,105 ; 0,10) |
| Métallique | 1 |
| Rugosité | 0,36 sur les sommets à 0,70 |
| Carte d'usure | Plan de joint en bourrelet de 0,5 à 2 mm, ébarbé par endroits ; soufflures noires |
| Échelle des rayures | Aucune sur la croûte brute ; meulage en stries de 0,3 mm sur les faces d'appui |
| Son au choc | Sec, mat ; une pièce fêlée sonne faux |
| Défaillance | Casse net, sans plier : cassure grise à grains |

Recette : bruit d'échelle 40 (grain de sable du moule) en Bump 0,01 cm, bruit d'échelle 3 pour l'ondulation, Voronoi seuillé pour les soufflures. Plan de joint : boucle d'arêtes extrudée, et non une texture.

À éviter : une fonte polie ou rivetable à chaud comme une tôle ; des arêtes vives, qu'un moule ne donne pas.

### ART-MAT-FER-03 Acier usiné

| Champ | Valeur |
|---|---|
| Emploi | Leviers, clés, brides dressées, dents (`acier`, 6) |
| Couleur linéaire | (0,56 ; 0,545 ; 0,52) ; en ville (0,42 ; 0,41 ; 0,40) |
| Métallique | 1 |
| Rugosité | 0,25 à 0,50 |
| Carte d'usure | Ternissure brune (0,25 ; 0,20 ; 0,145), points de rouille là où `eau` |
| Échelle des rayures | Passes d'outil, pas 0,1 à 0,5 mm, toujours dans le sens de la machine |
| Son au choc | Aigu et net |
| Défaillance | Dent écrouie qui s'écaille |

Recette : bruit étiré 60 × 1 le long de la tangente, ±0,05 de rugosité ; Anisotropic 0,5.

### ART-MAT-FER-04 Acier de tige

| Champ | Valeur |
|---|---|
| Emploi | Tiges de vérins, axes, plongeurs, acier au creuset (K-M07) (`acier_poli`, 7) |
| Couleur linéaire | (0,60 ; 0,585 ; 0,565) ; revenu bleu (0,16 ; 0,20 ; 0,32) hors course |
| Métallique | 1 |
| Rugosité | 0,08 dans la course, 0,25 en dehors |
| Carte d'usure | Zone miroir aux bornes nettes, film d'huile, bourrelet de crasse à chaque fin de course |
| Échelle des rayures | Axiales, 0,01 à 0,05 mm sur les tiges ; circulaires sur les axes tournants |
| Son au choc | Tintement long |
| Défaillance | Strie profonde, garniture coupée, fuite |

Recette : la course est un attribut calculé depuis l'animation, minimum et maximum de la tige dans la garniture. Color Ramp en Constant sur cet attribut.

À éviter : des tiges entièrement miroir ; des rayures en travers d'une tige.

### ART-MAT-FER-05 Rouille de joint

| Champ | Valeur |
|---|---|
| Emploi | Joints rivetés anciens, pieds de poteaux, tôles percées (`tole_rouillee`, 9) |
| Couleur linéaire | Trois tons : (0,055 ; 0,018 ; 0,008), (0,19 ; 0,062 ; 0,018), (0,36 ; 0,14 ; 0,038) |
| Métallique | 0 |
| Rugosité | 0,75 à 0,95 |
| Carte d'usure | Feuillets de 0,2 à 1 mm aux joints, coulures verticales sous chaque foyer |
| Échelle des rayures | Aucune : un frottement ôte la rouille et montre le fer |
| Son au choc | Écailles qui tombent, son étouffé |
| Défaillance | Tôle percée là où elle paraissait seulement tachée |

Recette : distance aux rivets et au recouvrement, bruitée ; Displacement de 0,1 cm entre rivets (le matelas du calcul) ; coulures par bruit étiré 1 × 12 le long de la verticale de l'objet au repos.

À éviter : une rouille orange uniforme ; de la rouille sèche sur une pièce huilée chaque jour.

### ART-MAT-FER-06 Tôles, zinc et fer-blanc

| Champ | Valeur |
|---|---|
| Emploi | Capotages de rue, toits, bidons (`tole` 8, `zinc` 10, `fer_blanc` 11, `plaque_sol` 43) |
| Couleur linéaire | Tôle (0,31 ; 0,305 ; 0,295) ; zinc (0,36 ; 0,385 ; 0,40) ; fer-blanc (0,60 ; 0,59 ; 0,555) |
| Métallique | 1 |
| Rugosité | Fer-blanc 0,20 à 0,45 ; tôle 0,40 à 0,70 ; zinc 0,35 à 0,82 |
| Carte d'usure | Zinc : cristaux de 2 à 6 cm, coulures blanches. Fer-blanc : rouille au pli, où l'étain craque |
| Échelle des rayures | 0,1 à 1 mm ; larmes de plancher polies sur le dessus seulement |
| Son au choc | Tôle : grondement ; zinc : sourd ; fer-blanc : crépitement |
| Défaillance | Tôle qui bat au vent et se déchire à l'œillet |

Recette : bruit d'échelle 0,03 en Bump 0,1 cm (aucune tôle n'est plane) ; zinc : Voronoi d'échelle 0,3 modulant couleur et rugosité de ±0,14.

### ART-MAT-FER-07 Peinture sur fer

| Champ | Valeur |
|---|---|
| Emploi | Rouleurs, façades, mobilier (`peinture_*`, 12 à 16). Liant : vernis de houille cuit ; le rouge est au minium |
| Couleur linéaire | Noir (0,022 ; 0,022 ; 0,024), vert (0,025 ; 0,075 ; 0,05), rouge (0,24 ; 0,045 ; 0,025), crème (0,52 ; 0,45 ; 0,31), bleu (0,02 ; 0,045 ; 0,10) |
| Métallique | 0, et 1 au fer mis à nu |
| Rugosité | 0,30 à 0,60 |
| Carte d'usure | Écailles aux arêtes, liseré de minium entre la teinte et le fer |
| Échelle des rayures | Griffures de 0,2 à 2 mm, qui traversent jusqu'au minium |
| Son au choc | Comme la tôle portée, un peu amorti |
| Défaillance | Cloque sur une paroi qui chauffe |

Recette : trois étages par deux seuils sur le même champ d'usure : teinte, minium, métal. Bump de 0,015 cm au bord de l'écaille.

## 4. Montage : ordre des couches

Forme (matelas, martelage), métal, oxydes, rouille, peinture, suie, graisse, polissage de contact.

## 5. Pannes et réparation de fortune

- **Rivet sauté.** Boulon à tête carrée et contre-écrou : il dépasse, neuf parmi des vieux.
- **Tôle percée.** Pièce rapportée, mastic de minium débordant.
- **Fonte fêlée.** Agrafes d'acier posées à chaud, qui serrent en refroidissant.

## 6. Pour la 3D

Rivets et vis par les générateurs (R-P04) ; le matelas est un modificateur qui lit les positions des rivets, donc il suit toute tôle. Film : déplacement réel sous 3 m. Jeu : cuit dans la normale.

## 7. Un détail qui raconte

Au milieu d'une tôle gauche bombée, une case reste plate. Quelqu'un y a remplacé deux rivets, gratté le joint et graissé avant de refermer. Le travail tient dans un rectangle de 18 sur 36 mm : il n'avait que deux rivets.
