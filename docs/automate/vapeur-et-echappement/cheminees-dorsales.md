# Cheminées dorsales (AUT-VAP-CHEMIN)

Sous-système : [circuit vapeur](README.md). Règles : R-M01, R-M09, R-V01, R-V03, R-V04, R-S02.

## Fonction

Trois cheminées, trois causes de vapeur, trois voix (K-C06). Le fer rejette ce que les pistons ont utilisé : il dit l'effort. Le cuivre ne s'ouvre que si l'accumulateur dépasse sa tare : il dit le danger. Le laiton rend le trop-plein et l'air du condenseur : il dit le repos. Un spectateur qui a vu la machine dix minutes sait, de dos et dans le brouillard, ce qu'elle est en train de vivre.

Cinq questions (R-M01). Source : vapeur des pistons, de la soupape et du condenseur. Transformation : détente à l'air libre. Mouvement : deux clapets. Rejet : panache, bruit, gouttes. Entretien : ramonage à la brosse d'acier à chaque cinquaine.

## Principe et calcul

**Le pot avant la cheminée.** La distribution travaille sans détente : la vapeur sort des pistons vers 9 bar, en bouffées. Elle se détend d'abord dans un pot à 1,3 bar absolu (local), qui alimente aussi la turbine de la [dynamo d'échappement](../energie-embarquee/dynamo-d-echappement.md) (K-E15) et le [condenseur](condenseur-et-retour-d-eau.md), puis part dans le fer.

**Alésage du fer.** Débit moyen à l'effort : ṁ = 0,76 / 160 = 4,75 g/s (K-E03, K-E06). Volume massique à 1,3 bar : v = 1,325 m³/kg (table, local). Section S = π × 10² = 314 mm² pour Ø 20 : vitesse moyenne u = ṁ v / S = 20 m/s. Chaque coup, trois par seconde, représente 2,1 L. S'il passe en 0,1 s (local), la vitesse monte à 67 m/s : c'est ce qui fait aboyer la cheminée au lieu de la faire souffler.

**Le clapet de chapeau.** Poussée du jet : F = ρ u² S, avec ρ = 1 / v = 0,755 kg/m³, soit environ 1 N. Un disque de fer de 5 g pèse 0,05 N : il claque grand ouvert à chaque coup et retombe entre deux. Le fer bat donc la cadence à l'image, et la neige n'entre pas.

**Décharge du cuivre.** À la tare de 17 bar, le siège de la soupape passe 10 g/s (voir [soupapes](soupapes-et-purges.md)). Le conduit de Ø 8 (50 mm²) se termine par un sifflet à tube fermé : fréquence f = c / (4 L), avec c = 480 m/s dans la vapeur (local) et L = 40 mm, soit 3 000 Hz. Ce son perce tous les bruits graves de la chaufferie.

**Tirage du laiton.** Débit de quelques grammes par heure. Il n'y faut aucune section calculée, seulement un col de cygne qui laisse sortir l'air et les gouttes sans laisser entrer la suie : Ø 10.

**Hauteurs.** Comptées depuis la platine : fer 460 mm, cuivre 340, laiton 260 (local). La platine se trouvant vers 1,45 m (local), le fer dépasse le crâne d'environ 70 mm (K-C01). La plus haute cheminée est celle qui crache le plus, pour passer la bouffée au-dessus de la lampe et du hublot.

## Pièces

### AUT-VAP-CHEMIN-01 Pot de détente

| Champ | Valeur |
|---|---|
| Fonction | Amortit les bouffées et distribue la vapeur usée à la turbine, au condenseur et au fer |
| Matière | Fer noirci, viroles rivetées, rivets Ø 3 au pas de 9 (K-M06) |
| Cotes (mm) | Ø 90 × 240 (1,5 L) ; trois piquages Ø 20, Ø 14, Ø 20 ; purge Ø 4 |
| Liaison | Sous la [platine des cheminées](../ossature/cage-et-berceau-dorsal.md), deux colliers ; arrivée par tube annelé depuis la boîte à vapeur, à travers le haut de la cage |
| Mouvement | Fixe, tremble à chaque coup |
| Usure visible | Tôle recuite bleu-brun à l'arrivée, coulures de rouille sous la purge |
| Son | Coup sourd de grosse caisse sous le claquement du tiroir |
| Défaillance | Virole corrodée par le condensat : nappe de vapeur au bas du dos |

### AUT-VAP-CHEMIN-02 Cheminée de fer

| Champ | Valeur |
|---|---|
| Fonction | Évacue la vapeur des pistons (K-C06) |
| Matière | Tôle de fer de série III roulée, agrafée et rivetée |
| Cotes (mm) | Ø intérieur 20, épaisseur 2 ; hauteur 460 ; deux bagues de renfort ; écran pare-chaleur côté cou à 8 mm |
| Liaison | Bride à trois goujons sur la platine, joint d'amiante goudronnée |
| Mouvement | Fixe ; vibration visible de la tête du tube |
| Usure visible | Suie grasse au col, rouille en haut, givre côté vent au repos par -9 °C (K-V04) |
| Son | « Tchouf » à chaque coup, raclement quand la suie s'épaissit |
| Défaillance | Encrassée, elle fait monter la contre-pression : les coups ralentissent, le bras mollit |

### AUT-VAP-CHEMIN-03 Chapeau à clapet

| Champ | Valeur |
|---|---|
| Fonction | Ferme le fer contre la neige et la cendre entre deux coups |
| Matière | Disque de fer, charnière à broche d'acier, goutte de plomb qui le fait retomber |
| Cotes (mm) | Disque Ø 28 × 1 ; masse 5 g (local) ; butée à 75° |
| Liaison | Charnière rivée sur la lèvre ; broche retenue par une goupille |
| Mouvement | Bat de 0 à 75° au rythme des coups |
| Usure visible | Rond brillant sur la lèvre, disque embouti par des années de butée |
| Son | « Clac » métallique clair, qui compte le travail pour toute la salle |
| Défaillance | Gelé fermé au réveil : la vapeur force sur les bords en sifflant ; on le décolle d'une pichenette |

### AUT-VAP-CHEMIN-04 Cheminée de cuivre et sifflet

| Champ | Valeur |
|---|---|
| Fonction | Porte la décharge de la soupape au-dessus de l'épaule et la rend audible |
| Matière | Cuivre brasé à l'argent, sifflet de laiton ; vert-de-gris au pied seulement (R-V03) |
| Cotes (mm) | Ø intérieur 8 ; hauteur 340 ; chambre de sifflet 40 ; lèvre à 3 de la fente |
| Liaison | Vissée en sortie de la soupape, collier sur la platine, trou de vidange Ø 1,5 au point bas |
| Mouvement | Fixe |
| Usure visible | Lèvre noire, coulure verte sous le trou de vidange |
| Son | Muette ; puis cri à 3 000 Hz, audible à travers la brume bien au-delà des 90 m de vue dans la rue, 40 en Purge (K-V05) |
| Défaillance | Vidange bouchée : de l'eau stagne, le premier cri est un gargouillis et un crachat |

### AUT-VAP-CHEMIN-05 Cheminée de laiton

| Champ | Valeur |
|---|---|
| Fonction | Trop-plein et mise à l'air du condenseur (K-C06) |
| Matière | Laiton 70/30 étiré (K-M07), col de cygne |
| Cotes (mm) | Ø intérieur 10 ; hauteur 260 ; col de rayon 30 ; bec coupé en sifflet |
| Liaison | Raccord à écrou sur la bâche du condenseur, patte vissée à la platine |
| Mouvement | Fixe |
| Usure visible | Bec poli, traînée minérale claire sur le capotage en dessous |
| Son | Crachotement au réveil quand l'air sort, puis goutte à goutte |
| Défaillance | Pincée par un choc : la bâche monte en pression et le niveau de tête s'affole |

### AUT-VAP-CHEMIN-06 Brosse de ramonage

| Champ | Valeur |
|---|---|
| Fonction | Ramone le fer et le laiton ; outil de chauffeur, porté sur soi |
| Matière | Fils d'acier torsadés, âme en fil double, anneau de laiton |
| Cotes (mm) | Tête Ø 22 × 60 ; tige 480 ; fil Ø 0,3 |
| Liaison | Glissée dans deux brides sous la platine |
| Mouvement | Va-et-vient à la main, une fois par cinquaine |
| Usure visible | Fils couchés d'un côté, noirs à la base |
| Son | Frottement rêche, puis chute d'écailles de suie |
| Défaillance | Tête cassée dans le tube : contre-pression, à extraire avec un crochet |

## Montage dans l'ordre

1. Accrocher le pot (CHEMIN-01) sous la platine, raccorder l'arrivée et la purge.
2. Goujonner la cheminée de fer (CHEMIN-02), joint neuf, puis son écran.
3. Visser le cuivre (CHEMIN-04) sur la soupape sans la contraindre : le collier se serre en dernier.
4. Raccorder le laiton (CHEMIN-05) à la bâche.
5. Riveter le chapeau (CHEMIN-03), vérifier qu'il retombe seul, engager la brosse (CHEMIN-06).

## Pannes et réparation de fortune

Un fer percé se bande d'une toile d'amiante goudronnée liée au fil de fer recuit ; le pansement fume et pue le bitume, ce qui se voit et se raconte. Un chapeau perdu se remplace par un couvercle de burette percé d'une broche. Un cuivre fendu ne se bouche jamais : on le scie sous la fente, et le sifflet devient plus aigu. Boucher le cuivre est puni par la Fonderie ([code de la chaleur](../../societe/lois-et-propagande/code-de-la-chaleur.md)).

## Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) de tubes, brides et rivets (R-P04). Trois profils de hauteur nettement distincts, lisibles en ombre chinoise à 10 m ; rivets et goupille à 10 cm. Animation : à pleine charge, un coup tous les tiers de seconde ; chapeau 0 à 75° en 0,08 s, retombée en 0,2 s avec un rebond ; tête du fer vibrant de 1 mm. Vapeur : fer en bouffées rondes d'environ 2 L qui se dissolvent à 1,5 m dehors (local), cuivre en jet mince et droit, laiton en fil paresseux qui redescend. Aucun panache sans coup, sans soupape ou sans trop-plein (R-V04).

## Un détail qui raconte

Sous le collier du cuivre, le métal porte trente et un traits fins gravés à la pointe, groupés par cinq. Chacun marque un cri de soupape, donc une trentaine de grammes de vapeur perdus, payés au poste. Le premier groupe est d'une écriture que le 0417 ne reconnaît pas : il était là avant lui, sur le tube récupéré avec la moitié de série III.
