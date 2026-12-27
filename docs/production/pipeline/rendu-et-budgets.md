# PRO-PIPE-RENDU Rendu et budgets

## Fonction

Fixer ce que chaque image, chaque pièce et chaque cycle ont le droit de coûter, sur un processeur 4 coeurs sans carte graphique de rendu. Un aperçu reste sous 60 s (R-P05).

## Principe et calculs

**Mesures.** Fichier 0417 V2 : 3 560 269 triangles, `bpy` 5.3.1, Cycles sur 4 fils, débruiteur, fond vide. La machine faisait d'autres travaux (charge 5 à 9) : tout chiffre ci-dessous est (local).

| Image | Échantillons | Charge 5,5 | Charge 6 à 9 |
|---|---|---|---|
| 360 × 540 | 1 | 3 s | 7 s |
| 360 × 540 | 16 | 12 à 14 s | 24 à 30 s |
| 720 × 1080 | 16 | 31 s | 63 s |

Mémoire de pointe : 1,66 Go.

**Formule.** `t = t_fixe + L × H × s × c`, avec `t_fixe` de 3 à 7 s (synchronisation, arbre d'accélération, débruitage) et `c` de 2 à 8 µs par pixel et par échantillon. Un décor plein remplit le cadre : compter le double (local).

**Une minute de film.** 1 440 images. À 1920 × 804, 64 échantillons, c = 3,5 µs : environ 6 min par image, soit 6 jours de calcul continu, le double en décor plein. Conséquence : les séquences se tournent dans le moteur du jeu ; Cycles est gardé pour les images fixes et les plans courts du héros.

## Pièces

### PRO-PIPE-RENDU-01 Aperçu de contrôle

| Champ | Valeur |
|---|---|
| Réglages | 360 × 540, 16 échantillons, seuil adaptatif 0,1, 5 rebonds, caustiques coupées |
| Durée | 12 à 30 s sur la V2 |
| Lumière | trois sources rectangulaires fixes, chaude à gauche, froide à droite, contre-jour orange (R-V02) |
| Juge | silhouette, contacts, pièces oubliées ; pas la matière |
| Défaillance | dépasse 60 s : retirer volumes et matières procédurales avant de baisser la définition |

### PRO-PIPE-RENDU-02 Image fixe

| Champ | Valeur |
|---|---|
| Réglages | 1080 × 1350, 64 échantillons, seuil 0,03, 7 rebonds, AgX contraste moyen à fort |
| Durée estimée | 1,46 Mpx × 64 × 3,5 µs : 5 à 6 min, en tâche de fond |
| Retouche locale | option `--border` de `scene.py` : ne recalculer que le rectangle modifié |
| Défaillance | grain dans la vapeur : monter les échantillons de la zone, pas de l'image |

### PRO-PIPE-RENDU-03 Plan animé en Cycles

| Champ | Valeur |
|---|---|
| Réglages | 1280 × 536, 32 échantillons : 50 à 180 s par image |
| Plan de 5 s | 120 images, de 1 h 40 à 6 h |
| Règle | caméra fixe : fond calculé une fois, parties mobiles en bordure par-dessus |
| Reprise | une image par fichier PNG ; un arrêt ne perd que l'image en cours |
| Défaillance | graine fixe : le grain reste collé à l'écran ; graine liée à l'image |

### PRO-PIPE-RENDU-04 Matières du film

| Champ | Valeur |
|---|---|
| Recette | `metal()` : occultation (6 échantillons) pour la crasse des creux, arête adoucie (4 échantillons) pour l'usure (R-V03) |
| Coût | retirer ces deux noeuds fait gagner 10 à 40 % du temps total (mesuré, dispersion due à la charge) |
| Règle | les garder en image fixe ; en aperçu et en animation, remplacer par les valeurs déjà calculées par sommet, comme `export.py` le fait pour le jeu |
| Textures | photos CC0 projetées en boîte, sans dépliage |

### PRO-PIPE-RENDU-05 Brume et vapeur

| Champ | Valeur |
|---|---|
| Loi | extinction `σ = 3,912 / V`, V visibilité (K-V05) |
| Étage de Cendre | V = 90 m : σ = 0,043 par mètre, densité 0,00043 par unité, 65 % du contraste à 10 m ; en Purge, V = 40 m : σ = 0,098, 38 % |
| Presses | V = 200 m : densité 0,00020 ; 82 % à 10 m |
| Brume homogène | composée après coup avec la profondeur : `pixel = T × surface + (1 − T) × brume`, `T = e^(−σd)`, coût nul |
| Vapeur à source | volume à bruit seulement là où un émetteur existe (R-V04), 1 rebond |
| Conséquence | à l'Étage de Cendre on ne construit rien de détaillé au-delà de 90 m |

### PRO-PIPE-RENDU-06 Budgets par pièce

| Genre | Cible du plan du jeu | Refus de `export.py` | Poids visé |
|---|---|---|---|
| Héros | 250 000 | 260 000 | 3 Mo |
| Habitant (`creature`) | 60 000 | 62 000 | 0,9 Mo |
| Menuaille, `objet` | 6 000 | 6 500, 9 000 | 0,1 Mo |
| Véhicule | | 90 000 | |
| Bâtiment | 120 000 | 130 000 | 1,5 Mo |
| Grande structure, colosse | 200 000 | `structure` 110 000, `colosse` 210 000 | 2 Mo |

On modèle pour la cible ; la marge de l'export sert aux retouches. L'export refuse une `structure` dès 110 000 : une grande structure se déclare `colosse`. Repères mesurés en jeu : roue de 44 dents 2 940, vérin 2 000, 60 cm de chaîne 3 264, 1 000 rivets 36 000. Les rivets sont le premier poste à surveiller.

### PRO-PIPE-RENDU-07 Budget d'une rue

Image complète : 4 millions de triangles, 900 appels de dessin, 60 images par seconde (30 sur téléphone).

| Contenu | Nombre × triangles | Total |
|---|---|---|
| Bâtiments | 12 × 120 000 | 1 440 000 |
| Structures | 3 × 110 000 | 330 000 |
| Habitants proches, moins de 6 m | 15 × 60 000 | 900 000 |
| Habitants moyens | 35 × 15 000 | 525 000 |
| Habitants lointains | 65 × 2 500 | 162 500 |
| Menuaille | 40 × 4 000 | 160 000 |
| Postes | 2 × 62 000 | 124 000 |
| Rouleurs | 2 × 90 000 | 180 000 |
| Mobilier | 50 × 3 000 | 150 000 |
| Somme | 115 habitants | 3 971 500 |

La marge est de 28 500 triangles : les niveaux 15 000 et 2 500 sont obligatoires et l'atelier ne les produit pas encore. Méthode à écrire : tolérance de corde multipliée par 4, puis par 12, vis et rivets supprimés, cycles réduits à `marche` et `repos`. Un maillage par espèce et par niveau, dessiné en instances.

### PRO-PIPE-RENDU-08 Mémoire

| Champ | Valeur |
|---|---|
| Mesure | 1,66 Go pour 3,56 millions de triangles, soit environ 0,4 Go par million une fois ôté un socle supposé de 0,3 Go (local) |
| Plafond | 8 Go de pointe pour un rendu, soit 19 millions de triangles distincts ; les instances ne comptent presque pas |
| Textures du jeu | 16 Mo au total |
| Défaillance | mémoire pleine sans espace d'échange : le processus est tué sans message ; un rendu à la fois |

## Montage

1. Aperçu à chaque changement. 2. Export et contrôle. 3. Image fixe quand la pièce est acceptée. 4. Animation en dernier, après un essai à 1 image sur 8.

## Pannes et réparation de fortune

Machine chargée par d'autres travaux : les temps doublent, ne pas changer les réglages pour autant. Image noire : source de lumière dans un volume fermé. Lucioles dans le laiton : `sample_clamp_indirect` à 6.

## Pour la 3D

Zones de repos d'environ 20 % (R-D05) : un cadre calme dans l'ombre se calcule plus vite, l'échantillonnage adaptatif y abandonne tôt. Douze mouvements en plan large (R-D03) coûtent au jeu des pivots, pas des triangles.

## Un détail qui raconte

À 90 m, l'Étage de Cendre efface tout, à 40 m en Purge. Le budget de la rue la plus pauvre est le plus facile à tenir : ses habitants ne voient pas l'immeuble d'en face, le moteur non plus.
