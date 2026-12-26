# ART-LUM-ETAL : Étalonnage

Sous-système : [lumière et atmosphère](README.md). Constantes : K-V05, K-C04, K-C07. Règles : R-V02, R-V05, R-D05, R-A21, R-F12, R-P01, R-P05.

## Fonction
Transformer la lumière calculée en image sans lui faire dire autre chose que la scène. L'étalonnage règle une balance, une exposition et une courbe ; il n'ajoute aucune source.

## Principe et calcul
**Balance.** Une seule, 3 400 K, pour tout le film et le jeu (local). Les filaments à 2 100 K sortent orange, le ciel sort bleu, l'arc à peine froid. En montant les strates, la couleur change parce que les sources changent.

**Exposition.** Luminance d'un gris à 18 % : L = 0,18 × E / π. Repère : EV100 = log₂(E / 2,5). En Cycles, avec des puissances en watts visibles (lm / 683), l'exposition qui ramène ce gris à 0,18 vaut log₂(0,18 × 683 / L).

| Moment | E (lux, local) | EV100 | Gris juste | Réglage retenu |
|---|---|---|---|---|
| Scorie sur les toits | 0,1 | −4,6 | +14,4 | +12,4 |
| Rue de Cendre, nuit | 2 | −0,3 | +10,1 | +9,1 |
| Presses, nuit | 8 | 1,7 | +8,1 | +7,4 |
| Crépuscule de relève | 50 | 4,3 | +5,4 | +5,0 |
| Cendre, midi | 300 | 6,9 | +2,8 | +2,8 |
| Devant le foyer | 1 100 | 8,8 | +1,0 | +0,5 |
| Verrière, midi | 29 000 | 13,5 | −3,8 | −3,8 |

La nuit est tenue d'une demi-valeur à deux valeurs sous le gris juste pour rester une nuit ; le foyer, une demi-valeur, pour garder la couleur de la braise.

**Prise de vue équivalente** (R-V05). Nuit de rue : ouverture f/2, la plus grande de la [caméra](../mise-en-scene/grammaire-de-camera.md), 1/48 s à 24 images, sensibilité 12 800, soit EV100 0,6 : une valeur sous la rue à 2 lux. Le grain qui en résulte est assumé.

## Unités

### ART-LUM-ETAL-01 Courbe unique
| Champ | Valeur |
|---|---|
| Fonction | Comprimer foyer et nuit dans un même cadre |
| Matière | Transformation AgX, libre, présente dans Blender et dans le moteur du jeu (R-P01) |
| Cotes | Gris 0,18 ; blanc atteint seulement par la porte de foyer, l'arc et le disque |
| Liaison | Appliquée après l'exposition, avant le grain |
| Mouvement | Exposition qui suit une porte ouverte en 1,5 s (local), jamais instantanée |
| Usure visible | Sans objet |
| Son | Aucun |
| Défaillance | Courbe différente entre film et jeu : le même laiton change de métal (R-F12) |

### ART-LUM-ETAL-02 Chaud et froid
| Champ | Valeur |
|---|---|
| Fonction | Faire de la couleur un relevé d'énergie (R-V02) |
| Matière | Palette du canon : ambre #FF7A1F, laiton #B8863B, brume #5E6A70 |
| Cotes | Chaud : teinte 20 à 40°. Froid : 195 à 215°, saturation sous 25 % (local) |
| Liaison | Le chaud vient d'une source visible ou d'un reflet d'elle |
| Mouvement | Un corps qui refroidit perd ses reflets chauds en s'éloignant des feux |
| Usure visible | Le laiton terni renvoie peu ; un Ouvré pauvre se voit moins |
| Son | Aucun |
| Défaillance | Ombres teintées en sarcelle partout : la couleur ne dit plus rien |

### ART-LUM-ETAL-03 Noirs
| Champ | Valeur |
|---|---|
| Fonction | Laisser à l'œil ses zones calmes, environ 20 % du cadre (R-D05) |
| Matière | Fer noirci #2B2826, toile goudronnée #2A211B |
| Cotes | Plancher à 2 % en sortie (local) ; aucun aplat à zéro hors d'une gueule de conduite |
| Liaison | Le brouillard relève les noirs avec la distance : c'est la profondeur |
| Mouvement | Sans objet |
| Usure visible | Le fer de série III reste lisible par ses rivets en lumière rasante |
| Son | Aucun |
| Défaillance | Noirs relevés au premier plan : voile gris sans cause |

Le demi-visage gauche est le test : sur chaque gros plan, au moins une arête de son fer accroche une source.

### ART-LUM-ETAL-04 Rouge réservé
| Champ | Valeur |
|---|---|
| Fonction | Garder le rouge saturé pour le danger et le second esprit |
| Matière | Zone des cadrans au-delà de 16 bar (K-C07), signaux, lueur de l'œil gauche (K-C04) |
| Cotes | Aucun autre rouge au-dessus de 50 % de saturation (local) |
| Liaison | La braise reste orange, les peintures de minium restent brunes |
| Mouvement | L'aiguille entre dans le rouge : le spectateur le voit à 2 m |
| Usure visible | Encre rouge passée sur les vieux cadrans |
| Son | Aucun |
| Défaillance | Signalétique rouge vif dans la rue : la lueur du 0417 se perd |

### ART-LUM-ETAL-05 Halo d'objectif
| Champ | Valeur |
|---|---|
| Fonction | Rendre ce que fait un verre réel, en plus de l'auréole de l'air |
| Matière | Voile et reflets internes d'une lentille ancienne |
| Cotes | Voile de 2 % de l'intensité sur 1° ; éclat seulement sur arc, porte de foyer, disque |
| Liaison | Suit la source, meurt quand un corps la masque |
| Mouvement | Reflets qui glissent en sens inverse du cadre |
| Usure visible | Objectif embué en entrant au chaud : une fois par séquence au plus |
| Son | Aucun |
| Défaillance | Lueur diffuse sur tout métal clair : interdite (R-A21) |

### ART-LUM-ETAL-06 Grain et regard
| Champ | Valeur |
|---|---|
| Fonction | Lier les images et distinguer les points de vue |
| Matière | Grain fin, plus visible dans les noirs, 1 % en rue de nuit (local) |
| Cotes | Aucun filtre de couleur sur le présent ; seul le souvenir passe en monochrome, colonne par colonne sur 19 (K-C04, [caméra](../mise-en-scene/grammaire-de-camera.md)) |
| Liaison | Le grain change à chaque image ; dans le regard, la tache d'un arc persiste quelques secondes |
| Mouvement | La tache rémanente suit l'œil |
| Usure visible | Points morts fixes dans la mosaïque |
| Son | Cliquetis de l'iris sous le changement d'exposition |
| Défaillance | Grain figé : verre sale |

Au Siège, le Banc de lecture éclaire seul la salle par ses volets : la scène sort en noir et blanc sans traitement.

## Montage
1. Rendu en linéaire sans courbe. 2. Balance 3 400 K. 3. Exposition du tableau. 4. AgX. 5. Halo d'objectif. 6. Grain. 7. Contrôle sur trois vignettes : silhouettes lisibles en niveaux de gris, une zone calme, une source qui explique chaque tache chaude.

## Pannes et réparation de fortune
Image boueuse : vérifier la densité du brouillard avant de toucher la courbe. Orange envahissant : une lampe de trop, ou la balance réglée à 6 500 K par défaut. Laiton qui vire au jaune citron : albédo trop haut dans la matière, à corriger là et non au rendu.

## Pour la 3D
Prévisualisation sous 60 s (R-P05) : 32 échantillons, débruitage, volume sans rebond, même balance et même courbe que le final, pour qu'un aperçu ne mente pas ([rendu et budgets](../../production/pipeline/rendu-et-budgets.md)). Les réglages par moment sont des données lues par les deux moteurs.

## Un détail qui raconte
Sur la première planche d'essai d'une rue, on règle toujours la balance sur la plaque d'émail du poste, qu'on suppose blanche. Elle ne l'est pas : trente ans de suie cuite l'ont jaunie. Le réglage retenu part donc des sources, et la plaque reste sale.
