# ENE-FLUX-EAU Eau et adoucissement

Sous-système : [charbon, eau et cendres](README.md). Constantes : K-N01, K-N04, K-N06, K-N09, K-A09, K-M01, K-M02, K-M06, K-V04. Règles : R-M02, R-M04, R-M08, R-M09, R-M10, R-F03, R-V04.

## 1. Fonction

Prendre à la Grise 990 m³/h d'eau d'appoint (K-N04), en ôter la glace, le calcaire et l'air, et la livrer à la bâche alimentaire de la [Chaudière-mère](../../energie/chaudiere-mere/corps-de-chauffe.md) avec les 810 t/h de condensats revenus du réseau, à 34 °C (local).

## 2. Principe et calcul

Le tartre est un isolant qui pousse dans les tubes : derrière la croûte le métal rougit et crève. La Fonderie retire donc le calcaire avant la chaudière, en deux temps, et le sel qui reste après.

| Étape | Calcul | Résultat |
|---|---|---|
| Pompage | 0,275 m³/s levés de 40 m, rendement 65 % (local) | 166 kW, conduite de 500 mm à 1,4 m/s |
| Chaux | dureté de 2 mmol/L dont 1,5 précipitable (local) ; 1 mole de chaux, 74 g, par mole de calcium | 110 kg/h, 2,6 t/j ; boues 7,1 t/j sèches |
| Grès échangeur | reste 0,5 mmol/L, soit 23 760 équivalents par jour | 4,2 régénérations, 4,2 t de sel par jour |
| Purge de chaudière | 990 × 200 mg/L de sels = purge × 3 000 mg/L | 66 t/h |

**La purge ne sort pas du bilan.** Elle se détend d'abord : 12 t/h repartent en vapeur vers le chauffage, et leur condensat revient. Les 54 t/h de saumure restante passent dans quatre chaudrons en cascade, où la vapeur de l'un chauffe le suivant ; ils coûtent 13,5 t/h de vapeur. L'eau distillée retourne à la bâche, qui reçoit donc 1 866 t/h pour en donner 1 800 (K-N01) : K-N04 tient.

**La boucle du sel.** Les chaudrons déposent 4,75 t de sels par jour, dont 3,84 t bonnes à régénérer (local). Il manque 360 kg. Ils viennent des murs : les locataires grattent la croûte de leurs fuites et la vendent 0,2 th le seau ([mousses de condensation](../../bestiaire/flore-mecanique/mousses-de-condensation.md)). À 15 kg le seau (local), la compagnie en achète 24 par jour, pour 4,8 th.

**Réserve.** Huit citernes de tôle de 14 m de diamètre et 10 m de fond, 12 300 m³ : douze heures d'appoint. Si la Grise se ferme ou si les Cantons retiennent leurs réservoirs, la ville a une nuit.

## 3. Pièces

### ENE-FLUX-EAU-01 Le tambour-tamis de prise

| Champ | Valeur |
|---|---|
| Fonction | Arrêter glace, ferraille et menuaille noyée avant les pompes |
| Matière | Toile de laiton à mailles de 6 sur cage de fer, serpentin de cuivre |
| Cotes (mm) | Ø 3 000 × 1 500 ; roue z 60 sur vis sans fin, module 8 |
| Liaison | Axe horizontal entre deux bajoyers de brique, à la tête du canal de prise |
| Mouvement | Un demi-tour par minute ; un jet à contre-sens décolle les prises en haut |
| Usure visible | Vert-de-gris à la ligne d'eau, pièces de toile rivetées carrées |
| Son | Ruissellement, sifflement du serpentin quand la neige tombe dessus |
| Défaillance | Serpentin crevé : la glace en aiguilles bouche la toile en vingt minutes |

Sans la vapeur d'échappement du serpentin, l'eau à peine au-dessus de zéro gèle sur la première grille qu'elle touche (K-V04).

### ENE-FLUX-EAU-02 La roue doseuse

| Champ | Valeur |
|---|---|
| Fonction | Verser la chaux en proportion de l'eau qui passe, sans surveillant |
| Matière | Roue à palettes de fer, noria de douze godets d'étain, engrenage de bronze |
| Cotes (mm) | Roue Ø 2 400 ; z 22 vers z 36, module 4, entraxe 116 (K-M02) ; godets de 0,5 L |
| Liaison | Roue dans le canal d'entrée, noria trempant dans le bac à bouillie de chaux |
| Mouvement | 10 tours/min à la roue, 6,1 à la noria, en sens contraires |
| Usure visible | Croûte blanche épaisse sur les godets, cassée au marteau chaque quart |
| Son | Clapotis et petite cascade toutes les secondes |
| Défaillance | Godet entartré qui garde sa dose : l'eau passe dure sans que rien s'arrête |

À pleine arrivée, la noria verse 2,2 m³/h d'une bouillie à 50 g/L, soit les 110 kg/h voulus. Moins d'eau, moins de tours.

### ENE-FLUX-EAU-03 Le décanteur à cône

| Champ | Valeur |
|---|---|
| Fonction | Laisser tomber le calcaire formé |
| Matière | Cuve de tôle rivetée de 8, fond conique, goulotte de laiton |
| Cotes (mm) | Quatre cuves Ø 18 000 ; rivets Ø 20 au pas de 60 (K-M06) |
| Liaison | Alimentée par le centre, débordement en couronne |
| Mouvement | Eau qui monte à 1 m/h ; une racle tourne au fond en deux heures |
| Usure visible | Bavures blanches sous chaque couture, fond rouillé sous la boue |
| Son | Gargouillis, choc du clapet de vidange |
| Défaillance | Racle calée : la boue monte et déborde en eau blanche dans les filtres |

Les quatre cuves font 1 018 m², assez pour que 990 m³/h montent moins vite que les grains ne tombent. Les boues vont aux briqueteries avec la cendre.

### ENE-FLUX-EAU-04 Le filtre à grès

| Champ | Valeur |
|---|---|
| Fonction | Échanger le calcium restant contre du sodium |
| Matière | Vase clos de fonte émaillée, grains de zéolite sur plancher de laiton percé |
| Cotes (mm) | Six vases, lit de Ø 3 000 × 2 000, 14 m³ chacun |
| Liaison | En parallèle ; cinq travaillent, un se refait |
| Mouvement | Un arbre à cames ouvre à son heure détassage, saumure et rinçage (R-M07) |
| Usure visible | Sel en barbe aux brides, numéros de vase au pochoir |
| Son | Grondement du détassage, puis goutte à goutte |
| Défaillance | Came usée : la saumure part vers la bâche et la chaudière mousse |

Chaque lit tient 5 650 équivalents, à 0,4 par litre (local) : 28 heures de service, puis une tonne de sel.

### ENE-FLUX-EAU-05 Le chaudron à sel

| Champ | Valeur |
|---|---|
| Fonction | Rendre l'eau de la purge et garder le sel |
| Matière | Quatre caisses d'acier à faisceaux de cuivre, hublots, racle à main |
| Cotes (mm) | Ø 3 500 × 5 000 chacune ; faisceau de tubes de 40 |
| Liaison | En cascade, la vapeur de chaque caisse chauffant la suivante sous une pression plus basse |
| Mouvement | Bouillonnement derrière les hublots ; la racle tire le sel vers la trappe |
| Usure visible | Croûtes rosâtres, tubes bouchonnés au tampon de laiton quand ils fuient |
| Son | Ébullition sourde, raclement lent |
| Défaillance | Tube percé : la vapeur de chauffe passe dans la saumure, le niveau monte |

Chaque caisse porte soupape, manomètre et purge (R-M10).

### ENE-FLUX-EAU-06 La colonne sur échasse

| Champ | Valeur |
|---|---|
| Fonction | Chasser l'air dissous, qui ronge les tubes de l'intérieur |
| Matière | Fût de tôle épaisse cerclé, plateaux percés en acier, trompe à vapeur en bronze |
| Cotes (mm) | Ø 4 000 × 8 000, huit plateaux au pas de 800 ; tube de descente Ø 500 × 10 500 |
| Liaison | Perchée au-dessus de la bâche, le pied du tube noyé dedans |
| Mouvement | L'eau bout à froid de plateau en plateau, sous vide, et descend par son poids |
| Usure visible | Coulures rouges aux brides, plateaux piqués, repeints aux joints |
| Son | Sifflement continu de la trompe, pluie dans un tambour |
| Défaillance | Bride desserrée : le vide aspire l'air, les piqûres apparaissent un an plus tard |

La trompe tient 5,3 kPa, pression à laquelle l'eau de 34 °C bout. La colonne d'eau du tube équilibre la différence avec l'air libre, (101 − 5) / 9,81 = 9,8 m : aucune pompe n'a besoin d'arracher l'eau au vide, d'où l'échasse.

## 4. Montage

1. Battre le canal de prise en amont des rejets de la ville.
2. Poser le tambour, puis les pompes à balancier, sur massifs séparés.
3. Monter les cuves vides, les éprouver à l'eau deux jours (local).
4. Charger les lits de grès sous eau, pour ne pas y enfermer d'air.
5. Percher la colonne, noyer le pied du tube, faire le vide ; ouvrir la purge en dernier.

## 5. Pannes et réparation de fortune

- **Couture suintante** : les [plongeurs de citerne](../../bestiaire/nageurs/plongeurs-de-citerne.md) sondent les rivets sans vider et matent la tôle au marteau.
- **Plus de sel** : on espace les régénérations et on ouvre la purge en grand ; la ville perd de la vapeur pour sauver ses tubes.
- **Pompe arrêtée** : les citernes donnent douze heures, puis le [Vannier](../../bestiaire/ordre-et-police/vannier.md) coupe par quartiers.
- **Tartre découvert dans les tubes** : saison des Purges, tronçon isolé, détartreurs au jour.

## 6. Pour la 3D

- Générateurs : rivetage, toile à mailles, noria, faisceaux de tubes (R-P04).
- Détail : huit citernes à 100 m ; cames et vannes à 3 m ; grains de sel et pochoirs à 10 cm.
- Animation : roue et noria en prise réelle (R-M03), racle très lente, panache seulement à l'évent.
- Plan idéal : depuis une passerelle, la noria blanche au premier plan, les plongeurs au fond.

## 7. Un détail qui raconte

Sur la cloison du poste de chaux, une plaque de laiton polie reçoit chaque heure une goutte d'eau adoucie, posée à la tige. La goutte sèche et laisse un anneau. Le Chaulier, qui n'a qu'un œil de sélénium et aucun autre instrument pour la dureté, compare l'anneau à trois anneaux gravés en témoins. Le troisième, le pire toléré, a été regravé deux fois, chaque fois un peu plus large.
