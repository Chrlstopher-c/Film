# AUT-TETE-OEIL · Œil optique droit

## Fonction

L'œil droit (K-C04) donne au régulateur une image de 19 × 19 points, sans couleur, et dit si la forme vue lui est connue. Il ne filme pas : il compare. Ce pour quoi le 0417 n'a pas de gabarit, il le voit sans pouvoir le reconnaître.

Cinq questions (R-M01). Source : batterie 24 V (K-E10). Transformation : lumière en courant par le sélénium, courant en mouvement d'aiguilles. Mouvement : iris, bascule, tambour. Rejet : chaleur de la lampe, cliquetis. Entretien : le 0417 essuie le verre chaque prise de poste ; le postier change la lampe.

## Principe et calcul

**Champ.** Objectif f = 28 mm, mosaïque de 19 points au pas de 1,2 mm (local), soit 22,8 mm. Champ horizontal : 2 × atan(11,4 / 28) = 44,3°, 2,33° par point. À 10 m, un point couvre 1000 × 1,2 / 28 = 43 cm : une silhouette de gabarit tient sur quatre points de haut.

**Pas de mise au point.** À 150 mm, le tirage devrait croître de 28² / (150 − 28) = 6,4 mm ; laissé à l'infini, le flou est de 10 × 6,4 / 34,4 = 1,9 mm à f/2,8. À 300 mm il tombe à 0,9 mm, sous le pas de 1,2. Au-delà de 25 cm, tout est net à l'échelle de la mosaïque.

**Longue-vue.** Le vrai manque est le grossissement. Une lunette de Galilée bascule devant l'objectif : lentille +75 mm, lentille −25 mm, longueur 75 − 25 = 50 mm, grossissement 3. Focale équivalente 84 mm, champ 15,5°, un point couvre 14 cm à 10 m.

**Iris.** Pupille f/N : 10,0 mm à f/2,8, 1,75 mm à f/16, soit 33 fois moins de lumière. C'est la marge entre une ruelle et la gueule d'un foyer.

**Lecture au tic.** La queue de l'ancre effleure un contact-cheveu à chaque alternance, 5 par seconde (K-C05). Chaque contact excite un électro-aimant qui avance d'une ligne un tambour à rochet. Image complète : 19 × 0,2 = 3,8 s. Coût pour le balancier : 0,5 mN × 0,05 mm = 25 nJ (local), contre 80 µJ par oscillation ([échappement](../regulateur/echappement-et-balancier.md)). Ce qui bouge vite apparaît penché : le haut et le bas ne sont pas lus au même instant.

## Pièces

### AUT-TETE-OEIL-01 Objectif et globe

| Champ | Valeur |
|---|---|
| Fonction | Former l'image ; porter l'iris et la lampe |
| Matière | Doublet de verre, barillet en laiton 70/30 (K-M07), globe de verre ambré |
| Cotes (mm) | Lentille Ø 14 ; barillet Ø 36 × 34 ; globe Ø 58 |
| Liaison | Bride vissée à la plaque orbitaire par dix vis fendues Ø 3 (K-M05) |
| Mouvement | Fixe |
| Usure visible | Suie en croissant sous la bride, essuyage en arcs sur le globe |
| Son | Aucun |
| Défaillance | Globe fêlé par le froid après le foyer : une barre claire traverse l'image |

### AUT-TETE-OEIL-02 Iris à neuf lames

| Champ | Valeur |
|---|---|
| Fonction | Doser la lumière ; premier canal d'expression |
| Matière | Lames de laiton 0,2 mm, anneau denté, pignon d'acier |
| Cotes (mm) | Anneau m = 0,3, z = 60, d = 18 ; pignon z = 12, d = 3,6 ; a = 0,3 × 72 / 2 = 10,8 (K-M02) |
| Liaison | Anneau sur palier de bronze phosphoreux dans le barillet ; petit moteur à courant continu (R-M06) |
| Mouvement | Quart de tour de l'anneau, soit 1,25 tour de pignon, en 0,4 s |
| Usure visible | Arcs polis sur les lames, une lame bleuie par un retour de flamme |
| Son | Froissement sec, un clic en butée |
| Défaillance | Lame sortie de son ergot : pupille en demi-lune, l'œil paraît loucher |

### AUT-TETE-OEIL-03 Bascule de longue-vue

| Champ | Valeur |
|---|---|
| Fonction | Tripler le grossissement pour lire au loin |
| Matière | Tube de laiton, charnière de bronze, ressort d'acier |
| Cotes (mm) | Tube Ø 24 × 50 ; bras 42 ; secteur m = 0,5, z = 48 (quart utile), pignon z = 12, entraxe 15 |
| Liaison | Charnière sur la tempe de l'orbite ; came à deux positions stables |
| Mouvement | Rabattement de 90° en 0,25 s : secteur 12 dents, pignon 1 tour |
| Usure visible | Marque de butée brillante sur le globe et sur le tube |
| Son | Claquement net, reconnaissable à dix mètres |
| Défaillance | Ressort cassé : la lunette pend et bat contre la joue à chaque pas |

### AUT-TETE-OEIL-04 Lampe annulaire ambre

| Champ | Valeur |
|---|---|
| Fonction | Éclairer l'iris de l'intérieur (8 W, K-C04) sans éclairer la mosaïque |
| Matière | Filament de carbone, ampoule de verre en tore, chicane de fer noirci |
| Cotes (mm) | Tore Ø 44, section 8 ; 24 V, 0,33 A, 72 Ω à chaud |
| Liaison | Deux broches à ressort derrière le globe |
| Mouvement | Aucun ; un rhéostat la ramène à 3 W au repos (local) |
| Usure visible | Verre noirci vers le haut, ambre devenu brun |
| Son | Chant ténu quand le filament vieillit |
| Défaillance | Filament rompu : l'œil voit toujours, mais les autres ne savent plus où il regarde |

### AUT-TETE-OEIL-05 Mosaïque de sélénium 19 × 19

| Champ | Valeur |
|---|---|
| Fonction | Convertir 361 éclairements en courants (K-C04) |
| Matière | Sélénium gris sur plaque de porcelaine, barres de platine |
| Cotes (mm) | 22,8 × 22,8 × 3 ; pas 1,2 ; 19 fils de ligne, 19 de colonne |
| Liaison | Cadre de laiton, deux lames ressorts, fond du barillet |
| Mouvement | Aucun |
| Usure visible | Taches mates là où un foyer a été fixé trop longtemps |
| Son | Aucun |
| Défaillance | Au-delà de 70 °C (local), image rémanente : il voit encore la flamme dans la rue |

### AUT-TETE-OEIL-06 Tambour de lignes et galvanomètres

| Champ | Valeur |
|---|---|
| Fonction | Choisir la ligne lue et traduire les 19 courants de colonne en 19 aiguilles |
| Matière | Tambour de porcelaine à 19 plots de laiton, balais de cuivre, 19 galvanomètres à spiral |
| Cotes (mm) | Tambour Ø 22 × 30 ; aiguilles au pas de 3, rangée de 57, levée 1,5 |
| Liaison | Derrière l'orbite, deux vis fendues sur la chemise d'eau |
| Mouvement | Un pas par alternance, un tour en 3,8 s ; aiguille levée si le point est clair |
| Usure visible | Plots creusés, poussière verte aux balais |
| Son | Cliquet à 5 coups par seconde, couvert par le tic |
| Défaillance | Aiguille collée : une colonne toujours claire, tout objet paraît fendu |

### AUT-TETE-OEIL-07 Gabarits de vue

| Champ | Valeur |
|---|---|
| Fonction | Reconnaître une silhouette apprise |
| Matière | Bandes de cuivre poinçonnées en 19 × 19, bouclées sur un porte-bande à 8 voies |
| Cotes (mm) | Bande 60 de large, 0,3 d'épaisseur, trous Ø 1,6 |
| Liaison | Entraînée par l'axe du tambour ; changement de voie par came après chaque image |
| Mouvement | Une voie comparée par image ; chaque désaccord avance un compteur à rochet |
| Usure visible | Trous allongés, numéro de gabarit frappé, une bande rapiécée |
| Son | Coup de marteau minuscule quand le compte reste sous 40 (local) |
| Défaillance | Bande déchirée : il ne reconnaît plus une espèce entière |

Une voie par image : reconnaître prend 3,8 s au mieux, 8 × 3,8 = 30 s au pire. L'ordre des bandes est un aveu de priorités. La première est l'huissier de chaleur.

## Montage dans l'ordre

1. Mosaïque au fond du barillet, faisceau de 38 fils sorti vers l'arrière.
2. Iris, puis objectif ; vérifier à l'infini sur une enseigne éloignée.
3. Tore et chicane : lampe allumée, obturateur fermé, aucune aiguille ne doit bouger.
4. Globe et bride.
5. Tambour, galvanomètres, porte-bande ; caler la ligne 1 sur le trou de repère.
6. Bascule de longue-vue en dernier.

## Pannes et réparation de fortune

- Lame d'iris sortie : la replacer avec une pointe de laiton, goutte de graphite.
- Fil de colonne coupé : brasure à l'étain ; en attendant, pencher la tête répartit le trou noir.
- Globe fêlé : verre de manomètre taillé, teinté au noir de fumée.

## Pour la 3D

- [Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : anneau z = 60, secteur z = 48, pignons, vis fendues (R-P04).
- À 10 m : point ambre et tube qui bascule. À 1 m : lames, tambour par la grille arrière. À 10 cm : trous des bandes.
- Vue subjective : grille 19 × 19 ambre et noir, rafraîchie ligne par ligne sur 3,8 s, jamais d'un bloc.
- Amplitudes : iris 1,75 à 10 mm ; bascule 90°.

## Un détail qui raconte

La huitième voie porte une bande poinçonnée à la main, hors gabarit de la Fonderie : une silhouette courte, ronde, à deux cheminées inégales. Le 0417 l'a faite au clou, un trou par nuit. Il veut reconnaître quelqu'un du premier coup et n'a pas osé la mettre en première voie, où un contrôleur regarde.
