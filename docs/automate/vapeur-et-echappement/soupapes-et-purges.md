# Soupapes et purges (AUT-VAP-SOUP)

Sous-système : [circuit vapeur](README.md). Règles : R-M01, R-M08, R-M09, R-M10, R-S02, R-V01.

## Fonction

L'accumulateur contient 6,5 kg d'eau à 201 °C sous 16 bar (K-E01) dans le dos d'un Ouvré qui travaille devant des foyers. Cet ensemble l'empêche d'éclater et permet de savoir ce qu'il contient : une soupape tarée à 17 bar, un bouchon fusible, un manomètre, des robinets d'épreuve, des purges et une vanne d'isolement (R-M10).

Cinq questions (R-M01). Source : pression de l'accumulateur. Transformation : ressort, métal fusible, tube qui se déforme. Mouvement : clapet, aiguille, boisseaux. Rejet : sifflement, boues, eau chaude. Entretien : purge à chaque arrêt au poste, épreuve et plombage par la Fonderie chaque saison.

## Principe et calcul

**Tare.** Siège Ø 3 : S = 7,07 mm². À 17 bar absolus, l'écart avec l'air est de 16 bar, soit F = 1,6 × 10⁶ × 7,07 × 10⁻⁶ = 11,3 N.

**Ressort.** Fil Ø 1,0, enroulement moyen 7, 8 spires utiles, G = 79 GPa : k = G d⁴ / (8 D³ n) = 79 000 × 1 / (8 × 343 × 8) = 3,6 N/mm. Compression de tare : 3,1 mm. Contrainte de torsion avec correction de courbure : environ 245 MPa, loin de la limite d'une corde à piano.

**Ouverture franche.** La pleine section de passage exige une levée d'un quart du siège, 0,75 mm, ce qui ajoute 2,7 N au ressort. Une collerette autour du clapet offre alors à la vapeur une surface plus large : le clapet saute au lieu de suinter, et ne se referme qu'à 16,3 bar (local).

**Débit.** Flux critique de vapeur saturée à 17 bar : environ 2 417 kg/s·m² ; avec un coefficient de 0,6, la soupape passe 10 g/s. Le poste injecte 0,753 kg en 150 s au plus (K-P02), soit 5 g/s : marge de deux.

**Prix d'un cri.** Redescendre de 17 à 16,3 bar vaporise 6,5 × (871,9 − 862,6) / 1 928 = 31 g d'eau (table, local). Au tarif du therme (K-A01), 0,03 th. Un chauffeur qui tourne le dos à une porte de foyer juste après sa recharge chauffe sa cuve à travers les 25 mm de laine de laitier (K-E08) : avec une tôle à 400 °C, environ 190 W entrent (local). Il faut 94 kJ pour passer de 16 à 17 bar : il crie au bout de 8 minutes. Les anciens travaillent de face et s'écartent toutes les 5 minutes.

**Enveloppe.** Cuve Ø 160 (K-E07), acier riveté 3 mm : σ = p D / (2 t). Aux 16 bar effectifs de la tare, σ = 1,6 × 160 / 6 = 43 MPa ; avec un joint riveté à 0,7, 61 MPa, pour une limite de 250 MPa (local) : coefficient 4,1.

**Second rempart.** Si la soupape est calée, un bouchon fusible étain-argent fond à 221 °C (local), température de l'eau vers 23,5 bar. Le coefficient est alors encore de 2,9. Un disque de cuivre aurait dû n'avoir que 0,03 mm pour céder là : trop fragile pour un dos qui cogne des portes, d'où le choix de la chaleur plutôt que de la tôle.

## Pièces

### AUT-VAP-SOUP-01 Soupape à collerette

| Champ | Valeur |
|---|---|
| Fonction | Décharge au-delà de 17 bar absolus |
| Matière | Corps et clapet en bronze, ressort en acier au creuset, capot de cuivre |
| Cotes (mm) | Siège Ø 3, collerette Ø 5 ; levée 0,75 ; ressort fil 1, spire Ø 8 extérieur, longueur 32 |
| Liaison | Au sommet de la cuve, sortie dans la [cheminée de cuivre](cheminees-dorsales.md) ; vis de tare sous capot plombé |
| Mouvement | Fermée ; saut sec à l'ouverture |
| Usure visible | Plombs superposés, capot verdi, empreinte de clé sur la vis |
| Son | Coup de fouet puis cri |
| Défaillance | Entartrée et collée : aiguille au fond du rouge, silence, bouchon fusible en dernier recours |

### AUT-VAP-SOUP-02 Bouchon fusible

| Champ | Valeur |
|---|---|
| Fonction | Vide la cuve avant la rupture |
| Matière | Vis creuse de bronze, âme en alliage étain-argent |
| Cotes (mm) | Filet 1/2 pouce ; âme Ø 8 ; longueur 22 |
| Liaison | Vissé dans le fond haut, côté extérieur du dos, jet dirigé vers le sol |
| Mouvement | Aucun jusqu'à la fonte, puis jet de 40 s (local) |
| Usure visible | Âme grise, bombée : on la change quand elle dépasse la tête |
| Son | Détonation molle puis hurlement continu |
| Défaillance | Âme remplacée par une vis pleine, fraude de misère : plus aucun second rempart |

Après la fonte, le 0417 est froid jusqu'au poste.

### AUT-VAP-SOUP-03 Manomètre de poitrine et queue-de-cochon

| Champ | Valeur |
|---|---|
| Fonction | Affiche 0 à 20 bar, rouge au-delà de 16 (K-C07) |
| Matière | Boîtier de laiton (R-V01), cadran émaillé, aiguille d'acier bleui, tube de Bourdon |
| Cotes (mm) | Cadran Ø 70 ; boucle de cuivre Ø 4 en une spire de Ø 40 ; capillaire 450 |
| Liaison | Sur la [plaque des trois cadrans](../energie-embarquee/trois-cadrans-et-modes-degrades.md) ; robinet à clé à la prise |
| Mouvement | Aiguille sur 270° |
| Usure visible | Verre étoilé, rouge écaillé, graduation 4 marquée d'un coup de pointeau (K-E02) |
| Son | Grattement de l'aiguille au démarrage |
| Défaillance | Boucle gelée : aiguille figée à une valeur fausse |

La boucle retient un bouchon d'eau condensée : le tube de mesure ne touche jamais la vapeur à 200 °C. Elle reste au tronc.

### AUT-VAP-SOUP-04 Robinets d'épreuve

| Champ | Valeur |
|---|---|
| Fonction | Vérifient le niveau d'eau sans verre à casser |
| Matière | Deux robinets de laiton à boisseau, clés papillon |
| Cotes (mm) | Passage Ø 2 ; à 300 et 390 du fond de la cuve dressée (local) |
| Liaison | Vissés sur le flanc droit, accessibles sous le bras |
| Mouvement | Quart de tour |
| Usure visible | Clés polies, traînées de calcaire sous les becs |
| Son | Crachat bref : « tsit » de vapeur ou éclaboussure d'eau |
| Défaillance | Bec bouché : faux « vide », et une injection payée pour rien |

Cuve pleine, l'eau monte à 375 mm ; vidée de sa charge, à 310. Le robinet bas doit toujours cracher de l'eau ; s'il donne de la vapeur, on ferme la marche et on va au poste.

### AUT-VAP-SOUP-05 Purge de fond et purgeurs de cylindre

| Champ | Valeur |
|---|---|
| Fonction | Chasse les boues de la cuve et l'eau des cylindres au réveil |
| Matière | Robinets à boisseau de bronze, tringle commune en acier pour les cylindres |
| Cotes (mm) | Purge Ø 4 ; purgeurs Ø 3 ; clé carrée de 9 (K-E14) |
| Liaison | Point bas de la cuve, deux culasses et glace du multiplicateur ; becs dirigés derrière les talons |
| Mouvement | Purge de 2 s avant chaque injection, environ 0,35 kg, pour rendre les 2,8 kg de trop par jour ; purgeurs ouverts les premiers coups |
| Usure visible | Bitume brûlé sur la dalle du poste, becs blanchis |
| Son | Souffle rageur, gouttes qui crépitent |
| Défaillance | Purgeurs oubliés fermés : l'eau incompressible bloque un piston et fend une culasse |

Un cylindre froid de 3 kg porté de -9 à 150 °C (local) condense environ 110 g de vapeur, un septième de charge. Se réveiller froid coûte.

### AUT-VAP-SOUP-06 Vanne d'isolement

| Champ | Valeur |
|---|---|
| Fonction | Sépare la cuve du tronc pour ouvrir la distribution (R-M08) |
| Matière | Corps de laiton, pointeau d'acier, volant de fer à quatre rayons |
| Cotes (mm) | Passage Ø 10 ; volant Ø 50 ; 3 tours |
| Liaison | Entre cuve et détendeur ; brides à deux boulons carrés (K-M05) |
| Mouvement | Manœuvre lente à la main |
| Usure visible | Un rayon tordu, peinture rouge usée |
| Son | Couinement, puis choc sourd au siège |
| Défaillance | Volant grippé : impossible de réparer sans laisser la cuve refroidir 3 h 20 en atelier (K-E09) |

## Montage dans l'ordre

1. Visser le bouchon fusible et la purge sur la cuve vide, filets garnis de graphite.
2. Poser la soupape, puis la vanne d'isolement et les robinets d'épreuve.
3. Former la queue-de-cochon, la remplir d'eau, visser le manomètre.
4. Éprouver à l'eau froide à 25 bar (local), bouchon fusible remplacé par un tampon.
5. Tarer à chaud contre le manomètre étalon, plomber, frapper la date sur le capot (R-S02).

## Pannes et réparation de fortune

Une soupape qui suinte se rode en tournant le clapet à la main, à travers le ressort, sans toucher au plomb. Une aiguille figée se vérifie aux robinets d'épreuve. Une purge coincée se chauffe au chalumeau. Un bouchon fondu se regarnit avec une soudure prise aux Souffleurs ([souffleurs](../../societe/factions/souffleurs.md)), dont personne ne garantit le point de fusion.

## Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) pour robinets, ressorts, volant et cadran (R-P04). Cadran et plombs lisibles à 10 cm. Animation : aiguille qui tremble de 1° à chaque coup, clapet 0,75 mm en une image, panache droit du cuivre ; clés papillon à quart de tour. Plan idéal : le manomètre au premier plan, la porte de foyer floue derrière, l'aiguille qui entre dans le rouge.

## Un détail qui raconte

La vis de tare porte un plomb neuf sur les débris d'un ancien. Quelqu'un l'a serrée d'un quart de tour pour gagner 1 bar, puis desserrée. Le registre de la Fonderie note l'infraction et la facture, pas la correction.
