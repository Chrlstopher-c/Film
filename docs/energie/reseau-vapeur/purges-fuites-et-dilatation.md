# ENE-VAP-PFD Purges, fuites et dilatation

Sous-système : [réseau de vapeur](README.md). Constantes : K-N01, K-N04, K-N05, K-N06, K-V04, K-M06, K-A01. Règles : R-M01, R-M09, R-M10, R-V04, R-F03.

## Fonction

Trois choses arrivent à une conduite chaude : elle fabrique de l'eau, elle change de longueur, elle se perce. Cette fiche dit par quoi on évacue l'eau, par quoi on laisse bouger le métal, et ce que coûte un trou.

Cinq questions (R-M01). Source : la chaleur perdue et la température. Transformation : vapeur en eau, degrés en millimètres. Mouvement : cloches qui tombent, arches qui plient, flotteurs. Rejet : condensats rendus à 45 % (K-N04). Entretien : crépines à chaque cinquaine, calorifuge par la [Scolopendre](../../bestiaire/rampants/scolopendre-de-conduite.md).

## Principe et calcul

**Allongement.** ΔL = α L ΔT = 12 × 10⁻⁶ × 100 m × (201 − (−9)) = 252 mm. Par une nuit à −25 °C (K-V04), 271 mm. Bloquer une [Artère](arteres.md) serait pire : E A α ΔT = 200 GPa × 19 160 mm² × 12 × 10⁻⁶ × 210 = 9,7 MN, près de 1 000 tonnes, pour un mètre comme pour cent. Aucun massif de la ville ne les retient.

**Lyre.** On fixe la conduite tous les 50 m et on met une boucle en U entre deux points fixes. Elle prend 126 mm. Posée tirée de la moitié, elle ne s'écarte que de 63 mm de sa forme libre, 31,5 par jambe. Jambe en porte-à-faux guidé : σ = 3 E D δ / H². Avec D = 620 et σ admis de 100 MPa, H = 10,8 m : on pose 11 m, et les coudes donnent la marge. La poussée sur chaque point fixe tombe vers 50 kN.

**Eau de mise en chauffe.** 100 m d'Artère pèsent 15 t d'acier. De −9 à 201 °C : 15 000 × 0,49 × 210 = 1,55 GJ, qui condensent environ 770 kg d'eau. En marche, les 244 W par mètre en font 45 kg par heure et par 100 m.

**Coup de bélier.** Un bouchon d'eau poussé à 27 m/s (K-N05) contre un coude frappe à ρ c v = 1 000 × 1 150 × 27 = 310 bar (c en conduite, local). La tôle travaillerait à 930 MPa. Elle s'ouvre bien avant.

**Fuites.** Débit d'un trou en vapeur sèche (formule de Napier) : W (kg/h) = 0,524 × section (mm²) × pression (bar absolus).

| Trou | Sur | Débit | Par jour, au therme (K-A01) |
|---|---|---|---|
| 1 mm | Capillaire 4 bar | 1,6 kg/h | 40 th |
| 10 mm | Veine 10 bar | 411 kg/h | 9 900 th |
| 10 mm | Artère 16 bar | 658 kg/h | 15 800 th |

## Pièces

### ENE-VAP-PFD-01 Lyre en arche

| Champ | Valeur |
|---|---|
| Fonction | Absorber l'allongement d'un tronçon de 50 m |
| Matière | Viroles d'Artère et quatre coudes emboutis |
| Cotes (mm) | Hauteur 11 000 ; largeur 4 000 (local) ; coudes de rayon 900 |
| Liaison | Montée par-dessus la rue, portée par deux chevalets à galets sous les coudes bas |
| Mouvement | Les jambes se rapprochent ou s'écartent de 63 mm au sommet |
| Usure visible | Calorifuge plissé aux coudes, galets à méplat, repères de course peints |
| Son | Gémissement long à la mise en chauffe |
| Défaillance | Chevalet grippé : la jambe fissure à sa base |

On la dresse debout parce que le sol est pris. Les marchands s'installent entre ses jambes : il y fait tiède, et l'on y entend tout.

### ENE-VAP-PFD-02 Point fixe

| Champ | Valeur |
|---|---|
| Fonction | Forcer la conduite à s'allonger vers sa lyre et nulle part ailleurs |
| Matière | Collier d'acier en deux coquilles, butées rivées, massif de brique et fers |
| Cotes (mm) | Collier 300 de large ; rivets Ø 20 (K-M06) ; massif 2 000 × 1 500 × 1 500 |
| Liaison | Butées rivées à la virole de part et d'autre du collier |
| Mouvement | Aucun |
| Usure visible | Brique fendue en étoile, tirants ajoutés |
| Son | Un choc sec quand un jeu se rattrape |
| Défaillance | Massif déchaussé : une lyre prend double course et l'autre rien |

Les vannes et les selles se posent près des points fixes, là où la conduite ne bouge presque pas.

### ENE-VAP-PFD-03 Suspente pendulaire

| Champ | Valeur |
|---|---|
| Fonction | Porter la conduite en la laissant glisser |
| Matière | Tige d'acier, chape, sangle de fer, tendeur |
| Cotes (mm) | Tige Ø 24 × 1 000 ; sangle 100 × 8 ; une tous les 3 000 |
| Liaison | Chape à la voûte, sangle autour de la tôle nue d'une selle de protection |
| Mouvement | Pendule : jusqu'à 3,6° de chaque côté de la verticale |
| Usure visible | Œil de chape ovalisé, coulure de rouille |
| Son | Tintement en file quand la vapeur arrive |
| Défaillance | Tige rompue : les voisines prennent la charge, 1,45 t chacune si la conduite est pleine |

Elles penchent vers le point fixe à froid, vers la lyre à chaud, et sont droites vers 96 °C. Des suspentes verticales disent qu'on a coupé il y a quelques heures.

### ENE-VAP-PFD-04 Purgeur à cloche renversée

| Champ | Valeur |
|---|---|
| Fonction | Laisser sortir l'eau et retenir la vapeur |
| Matière | Corps de fonte, cloche d'acier, levier, bille et siège d'acier trempé |
| Cotes (mm) | Cloche Ø 100 × 120, 800 g ; levier au rapport 4 ; orifice Ø 4 ; évent Ø 1,5 |
| Liaison | Sous le pot, entre crépine et clapet, robinet d'essai à côté |
| Mouvement | La vapeur soulève la cloche et ferme ; l'eau la remplit, elle coule et ouvre |
| Usure visible | Siège creusé, couvercle aux têtes rondies par les démontages |
| Son | « Clac », un souffle, puis rien jusqu'au suivant |
| Défaillance | Coincé ouvert : sifflet continu et vapeur payée pour rien. Coincé fermé : bélier |

**Calcul.** À 16 bar, la bille est plaquée avec 19 N. La cloche immergée pèse 7 N, multipliés par 4 : 28 N. Elle ouvre. Le débit possible dépasse 600 kg/h (local), trois fois la mise en chauffe de 100 m étalée sur quatre heures.

### ENE-VAP-PFD-05 Pot de purge et crépine

| Champ | Valeur |
|---|---|
| Fonction | Recueillir l'eau avant que la vapeur ne l'emporte |
| Matière | Bout de tube fermé, tamis de laiton, bouchon à tête carrée |
| Cotes (mm) | Ø 300 × 450 sous une Artère ; tamis à trous de 0,8 |
| Liaison | Au point bas, au pied amont de chaque lyre et de chaque colonne |
| Mouvement | Aucun |
| Usure visible | Boue noire et limaille au dévissage |
| Son | Clapotis, martèlement s'il est trop petit |
| Défaillance | Tamis colmaté : l'eau passe au-dessus et part vers le premier coude |

### ENE-VAP-PFD-06 Calorifuge à colliers

| Champ | Valeur |
|---|---|
| Fonction | Garder la chaleur |
| Matière | Bande de laine de laitier sur treillis, tôle, colliers d'acier |
| Cotes (mm) | 100 d'épaisseur ; colliers tous les 550 ; λ = 0,06 W/m·K (local) |
| Liaison | Enroulé par la Scolopendre, serré par les colliers où elle prend pied |
| Mouvement | Suit le tube, la tôle glisse à recouvrement |
| Usure visible | Tôle enfoncée par les crampons des sabots qui coupent au plus court, plaques de neige absente |
| Son | Froissement métallique |
| Défaillance | Laine mouillée : elle conduit dix fois plus, fume à la moindre averse et ronge la tôle |

### ENE-VAP-PFD-07 Pompe à flotteur de retour

| Champ | Valeur |
|---|---|
| Fonction | Renvoyer les condensats à la chaudière sans électricité |
| Matière | Cuve de fonte, flotteur de cuivre, ressort à bascule, deux clapets |
| Cotes (mm) | Cuve Ø 700 × 900 ; 200 L par coup (local) |
| Liaison | Sous la bâche du quartier, vapeur motrice prise sur la Veine |
| Mouvement | L'eau monte, le flotteur bascule, la vapeur entre et chasse ; la cuve se vide, il rebascule |
| Usure visible | Vert-de-gris sur les brides de cuivre (R-V03) |
| Son | Un coup lourd toutes les quelques minutes, plus rapproché à l'aube |
| Défaillance | Flotteur percé : la cuve déborde dans la [galerie](../../ville/strates/galeries.md) |

Les 810 t/h de retour (45 % de 1 800) montent vers [l'adoucissement](../charbon-eau-cendres/eau-et-adoucissement.md). Sur ces tubes tièdes et sans pression, les voisins frappent leurs messages.

## Montage dans l'ordre

1. Points fixes, puis chevalets des lyres.
2. Tube en pente vers les pots, lyres tirées de 63 mm et boulonnées.
3. Suspentes réglées penchées, comme à froid.
4. Pots, purgeurs, clapets, pompes.
5. Première chauffe, robinets de queue ouverts jusqu'à la vapeur franche ; calorifuge après l'épreuve.

## Pannes et réparation de fortune

- **Trouver la fuite.** La vapeur vive est invisible sur 20 cm ; le nuage commence plus loin (R-V04). On promène une tringle devant le sifflement : l'endroit où elle se mouille donne la direction.
- **La boucher.** Jusqu'à 40 mm sur les Veines, le [Réparateur](../../bestiaire/rampants/reparateur-de-fuites.md) s'y serre lui-même.
- **Purgeur bloqué.** Un coup de masse sur le couvercle, sinon robinet d'essai laissé entrouvert.
- **Bélier.** Fermer en amont, ouvrir toutes les purges, attendre.

## Pour la 3D

- Générateurs : coudes, rivets, colliers, chaînes (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Animation : suspentes, lyre et repères pilotés par une seule température ; cloche visible en coupe.
- Vapeur : bouffée brève au purgeur, lame tendue à la fuite, panache à la soupape.

## Un détail qui raconte

Au pied d'une arche des Presses, quelqu'un a soudé une tablette juste sous le robinet d'essai. Les passants y posent leurs burettes d'huile figée. Le voisin qui l'entretient ouvre le robinet une fois par heure, et la purge du réseau y perd un peu de vapeur que personne n'a encore facturée.
