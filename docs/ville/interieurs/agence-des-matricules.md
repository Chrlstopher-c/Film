# VIL-INT-AGEN : L'agence des Matricules

Constantes : K-A01, K-N07, K-V04, K-M01, K-M02, K-M04, K-M05. Règles : R-M01, R-M02, R-M07, R-M09, R-S02, R-S03, R-F02, R-F11.

## Fonction
Tenir le casier de chaque corps du secteur et recevoir les pochoirs. Le [Bureau des Matricules](../../politique/administration-et-formulaires.md) garde ses trois salles en haut ; cette annexe de quartier a été ouverte pour que le nouveau coulé, à 38 m du moule, ait un casier avant sa première injection. 1 152 casiers couvrent cinq quartiers de 230 corps (local). La [file aux guichets](../../politique/administration-et-formulaires.md) reste l'un des rares endroits où une ligne fausse peut être corrigée.

## Plan coté (mm)

```
 angle est : tour ronde Ø 4 200, haute de 18 000, saillie 900
   ( tambour Ø 3 000 : 24 couronnes de 48 tiroirs ; roue en pied )
 salle visitable 11 000 × 8 000 × 4 800, trois guichets ; niche du guichetier en façade
 toit : cône de zinc, réservoir d'air, compresseur sous auvent
```

## Énergie et calcul
**Tambour.** 24 couronnes au pas de 300, soit 7,2 m de haut, 48 secteurs chacune. Un tour en 96 s : un tiroir passe devant le lecteur toutes les 2 s. Une roue de 160 dents (d = 3 200) menée par un pignon de 16 (d = 320) au module 20, entraxe 1 760 (K-M02). Masse tournante 5,5 t (local) ; frottement de butée à rayon 250 : environ 700 N·m, soit 44 W à l'arbre du tambour, 46 W au pignon (K-M04). Un moteur de 0,5 kW sur le 110 V (K-N07) suffit, avec réducteur à vis.

**Accès.** Le lecteur monte à 0,3 m/s : 24 s pour les 7,2 m. Un casier se trouve en 96 s au pire, 48 en moyenne. Le reste de l'attente est du guichet : 9 minutes par demande.

**Tubes.** Sept conduites de Ø 60 sous 0,5 bar ([tubes](../../communications/tubes-pneumatiques.md)), un réservoir d'air sur le toit, un compresseur de 3 kW sous auvent.

**Cinq questions (R-M01).** Source : 110 V. Transformation : moteur, vis, denture ; compresseur, air. Mouvement : tambour, lecteur, cartouches. Rejet : chaleur du compresseur, sifflement, condensats. Entretien : le graisseur de la tour, qui descend au pied une fois par fournée.

## Pièces

### VIL-INT-AGEN-01 Tambour à casiers
| Champ | Valeur |
|---|---|
| Fonction | Amener 1 152 casiers devant le même bras |
| Matière | Arbre d'acier, 24 couronnes de fer, tiroirs de laiton |
| Cotes (mm) | Ø 3 000 ; hauteur 7 200 ; tiroir de 190 de front, 250 de haut, 400 de profond |
| Liaison | Crapaudine à grain de bronze en pied, palier haut sous le cône |
| Mouvement | Un tour en 96 s, arrêt net par doigt à came |
| Usure visible | Poignées claires sur les couronnes basses, plaques des éteints tournées à l'envers |
| Son | Ronflement continu, choc du doigt |
| Défaillance | Tiroir mal poussé : il accroche la colonne, le tambour s'arrête et la file aussi |

### VIL-INT-AGEN-02 Roue et pignon de pied
| Champ | Valeur |
|---|---|
| Fonction | Faire tourner la charge lentement |
| Matière | Roue d'acier en quatre quarts, pignon cémenté, vis sans fin |
| Cotes (mm) | z 160 et 16, module 20 (K-M01) ; denture de 80 ; boulons à tête carrée (K-M05) |
| Liaison | Roue boulonnée à la base de l'arbre ; pignon sur socle |
| Mouvement | Pignon à 6,25 tours/min |
| Usure visible | Graisse noire en bourrelets, deux quarts plus polis que les autres |
| Son | Un grondement grave, qu'on sent aux semelles |
| Défaillance | Vis grillée : on pousse le tambour à la main à deux, à la barre |

### VIL-INT-AGEN-03 Lecteur à crémaillère
| Champ | Valeur |
|---|---|
| Fonction | Grimper jusqu'à la couronne et tendre le bras au bon tiroir |
| Matière | Chariot d'acier, bras de laiton à trois doigts, cadran et came de lecture |
| Cotes (mm) | Chariot 500 × 300, 80 kg ; pignon de 16 dents module 8 (d = 128) ; bras de 600 |
| Liaison | Crémaillère boulonnée sur un montant de la tour, câble d'alimentation en boucle |
| Mouvement | Monte, s'arrête, tire le tiroir de 350, lit au peigne, repousse |
| Usure visible | Doigts noircis, crémaillère usée à la couronne 3 |
| Son | Cliquetis de crémaillère, glissement du tiroir |
| Défaillance | Came de lecture décalée : il sert le casier voisin et personne ne vérifie |

### VIL-INT-AGEN-04 Éventail des sept tubes
| Champ | Valeur |
|---|---|
| Fonction | Porter les pochoirs du guichet au compte |
| Matière | Tube de laiton, coudes à grand rayon, bourrelets d'amiante |
| Cotes (mm) | Ø 60 ; coudes de 600 de rayon |
| Liaison | Colliers sur la façade, chacun jusqu'à sa bouche de guichet |
| Mouvement | Une cartouche à la fois par ligne |
| Usure visible | Laiton poli aux coudes, givre sur le trajet extérieur |
| Son | Sifflement qui descend, claquement |
| Défaillance | Condensat gelé dans un coude par −25 °C (K-V04) : la ligne se tait, la demande est perdue |

## Façade et toit
Carreaux ivoire lavés par un bras de façade dont la course s'arrête à 6 m ; au-dessus, la suie prend. Le [guichetier à tiroirs](../../politique/administration-et-formulaires.md), dans sa niche, frappe, plombe et refuse, dans cet ordre. Sa file s'étire sur le trottoir. Plaque : « POCHOIR REMPLI : DÉPOSEZ. BLANC : REPARTEZ. »

## Métier et dette
Les agents sont endettés, payés par des lignes sur leurs propres livrets. Une correction de ligne coûte trois heures de file, donc une injection, 1 th (K-A01). La Fonderie a raison sur un point : une ligne corrigée sans preuve serait un tampon offert. Le perdant est celui que le Bureau a déclaré éteint : il doit déposer en vivant une preuve qu'il l'est.

## Ce que l'on voit et entend
Une tour ronde de verre armé où l'on voit le tambour tourner et un petit chariot grimper le long des casiers, puis un bras se tendre. Autour, la façade claire et noire, les tubes en éventail, la file de dix, le ronflement sans pause.

## Montage, dans l'ordre
1. Massif, crapaudine, arbre. 2. Couronnes empilées, tiroirs un à un. 3. Montant et crémaillère. 4. Verrière ronde, cône. 5. Tubes essayés à l'air, puis guichets.

## Pannes et réparation de fortune
Courant coupé : le tambour reste arrêté, le guichet accepte les pochoirs et les empile sans les classer. Tube bouché : coursier à pied, 0,4 th la burette. Verre fendu : plaque de fer-blanc rivée.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : tiroirs, denture module 20, tubes suivis jusqu'aux guichets. Chaque tiroir a sa poignée, sa plaque et son usure. Animation : tambour 3,75° par seconde, lecteur 0,3 m/s, bras 0,35 m en 1,5 s. Ancres : file (dix), interactions `pochoir`, `casier`.

## Un détail qui raconte
À la couronne 11, un tiroir porte deux plaques vissées l'une sur l'autre. La première dit « éteint ». Le corps s'est représenté avec son livret, un jour d'atelier ; la seconde donne la date, et la première n'a pas été retirée.
