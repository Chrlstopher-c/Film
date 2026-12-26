# BES-ORD-VANN Vannier

Sous-système : [machines de l'ordre](README.md). Constantes : K-B02, K-E04, K-H01, K-M01, K-M05, K-N06, K-P02, K-A01, K-E09. Règles : R-B03, R-B05, R-B08, R-M05, R-M08, R-M10.

## 1. Nom, famille, code

Vannier, gabarit de coupure, code BES-ORD-VANN. Le métier date de [la guerre des Vannes](../../histoire/guerre-des-vannes.md) et de Corbel 0009. C'est le plus craint de tous. [La Vannière](../../societe/personnages/la-vanniere.md) a sa propre fiche.

## 2. Métier, et pourquoi cette forme

Il ouvre et ferme la vapeur d'un quartier selon un plan affiché la veille. Chaque [vanne](../../energie/reseau-vapeur/vannes.md) a sa serrure, chaque serrure sa clé, et il les porte toutes, puisqu'une clé laissée à un poste serait une clé volée (R-B03). D'où le dos : un tambour de soixante-quatre clés qui tourne pour présenter la bonne à l'épaule. Fermer un volant demande du couple et une lenteur imposée : un bras énorme bridé par un régulateur à boules. Rester des heures dans des chambres froides demande de la vapeur : il la prend sur la conduite même qu'il va couper.

## 3. Silhouette

Un gabarit court, très large, penché en avant sur des jambes écartées, avec sur le dos un tambour hérissé de tiges à béquille, plus haut que sa tête. Un bras droit deux fois plus gros que le gauche touche presque le sol. Quand il marche, les clés se heurtent : on l'entend trois rues avant de le voir, et personne n'a besoin qu'on lui dise qui vient.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 1,65 m au dos, 1,90 m au sommet du tambour ; largeur 1,10 m |
| Masse | 340 kg dont 35 kg de clés (K-B02) |
| Puissance | 280 W en marche, pointe 600 W au volant |
| Vitesse | 0,7 m/s |
| Énergie | cuve de 20 kg d'eau, remplie à la Veine 10 bar (K-N06), et une caisse de batterie |
| Autonomie | 11 minutes de marche par plein, soit 460 m |

**Calcul (R-B08).** Détente de 10 à 4 bar : m_v = 20 × (1 − e^(−158/2 074)) = 1,47 kg de vapeur, soit environ 51 Wh au rapport de K-E04. Marche : 340 × 9,81 × 0,7 × 0,12 = 280 W. 51 Wh / 280 W = 11 minutes, 460 m. Sa tournée est donc tracée de chambre de vannes en chambre de vannes, jamais à plus de 400 m l'une de l'autre.

## 5. Anatomie

### BES-ORD-VANN-01 Tambour de clés

| Champ | Valeur |
|---|---|
| Fonction | Porter soixante-quatre clés et présenter celle qu'on demande |
| Matière | Deux flasques d'acier riveté, fourreaux de bronze, axe d'acier |
| Cotes (mm) | Ø 700 × 420 ; deux rangs de 32, pas 69 ; roue 96 dents et pignon 12, module 4, a = 216 (K-M01) |
| Liaison | Berceau boulonné sur la cage dorsale, deux paliers |
| Mouvement | Tourne d'au plus un demi-tour en 6 s ; un cran par clé |
| Usure visible | Fourreaux vides bouchés au plomb, chiffres repeints |
| Son | Carillon pendant la marche, roulement sourd pendant le choix |
| Défaillance | Index décalé d'un cran : il présente la clé voisine et s'en aperçoit à la serrure |

### BES-ORD-VANN-02 Clé de secteur

| Champ | Valeur |
|---|---|
| Fonction | Libérer le cadenas d'un volant, puis servir de béquille |
| Matière | Tige d'acier au creuset, panneton taillé, béquille de fer |
| Cotes (mm) | Longueur 300 à 600 ; carré de 24 ; 0,55 kg |
| Liaison | Dans son fourreau ; chaînette d'acier au tambour |
| Mouvement | Sort à la main gauche, un quart de tour au cadenas |
| Usure visible | Panneton aux dents arrondies, poinçon « Propriété de la Fonderie » (R-S02) |
| Son | Note propre à chaque longueur : un vieux chauffeur reconnaît la clé de sa rue |
| Défaillance | Panneton rompu dans la serrure : le volant reste dans sa position, parfois fermé |

Les vieux volants ont trois serrures, dont deux bouchées au plomb depuis 38.

### BES-ORD-VANN-03 Bras de manœuvre

| Champ | Valeur |
|---|---|
| Fonction | Tourner le volant sans le lâcher |
| Matière | Fourreau d'acier, moteur à huile à pistons, mandrin à trois griffes de fer |
| Cotes (mm) | Longueur 1 100 ; mandrin ouvert à 60 ; train 12/48, module 2, a = 60 |
| Liaison | Épaule droite sur roulement ; huile du multiplicateur sous 80 bar (K-H01, R-M05) |
| Mouvement | Rotation continue à 0,5 tour par seconde, pas davantage |
| Usure visible | Griffes polies, suintement brun au joint tournant |
| Son | Grondement des pistons, gémissement de la tige de vanne |
| Défaillance | Soupape d'huile coincée : le bras force à 200 N·m et tord la tige de la vanne |

**Calcul d'une fermeture.** Vanne de 250 sur Veine, 9 bar effectifs : poussée sur l'opercule 44 kN, frottement au siège (0,3) 13,3 kN. Tige à filet 55° (K-M05), pas 7 mm, rayon moyen 18 mm : couple T = 13 300 × 0,018 × tan(3,5° + 9,6°) = 56 N·m. Course : 250 / 7 = 36 tours. Travail : 56 × 36 × 2π = 12,5 kJ, soit 3,5 Wh. Au bras : 14,5 N·m au moteur, 1,3 L d'huile par minute, 72 secondes. Couper la chaleur d'un quartier coûte au Vannier un quinzième de son plein.

### BES-ORD-VANN-04 Régulateur à boules

| Champ | Valeur |
|---|---|
| Fonction | Brider le poignet, quoi qu'on lui ordonne |
| Matière | Deux boules de laiton, bras d'acier, manchon et étrangleur sur l'huile |
| Cotes (mm) | Boules de 150 g à 70 de l'axe ; multiplication 96/12, module 1, a = 54 |
| Liaison | Pris sur l'arbre du poignet, plombé par la Fonderie |
| Mouvement | Les boules s'écartent et ferment le passage |
| Usure visible | Plomb, boules ternies, manchon brillant |
| Son | Ronronnement qui monte puis se tient |
| Défaillance | Ressort cassé : les boules restent ouvertes, le bras devient si lent que la coupure prend une heure |

À 0,5 tour par seconde au poignet, l'arbre du régulateur tourne à 4 tours : chaque boule tire 6,6 N et soulève le manchon. La lenteur protège la conduite des chocs thermiques (R-M10). Elle donne aussi aux habitants 72 secondes pour le supplier.

### BES-ORD-VANN-05 Suçon de Veine

| Champ | Valeur |
|---|---|
| Fonction | Remplir sa cuve sur la prise de la vanne avant de la fermer |
| Matière | Flexible de cuivre annelé sous toile d'amiante goudronnée, raccord à étrier |
| Cotes (mm) | Ø 25 ; 1 800 |
| Liaison | Enroulé à la taille ; l'étrier se visse sur le robinet d'épreuve de la conduite |
| Mouvement | Se raidit à la pression, tressaute au remplissage |
| Usure visible | Coudes blanchis, goutte permanente au raccord |
| Son | Rugissement qui baisse à mesure que la cuve chauffe |
| Défaillance | Étrier mal serré : un jet sec remplit la chambre de vapeur |

Il boit le quartier avant de le couper. La Fonderie porte ce plein au compte des habitants au tarif de 1 th le kilogramme (K-A01), réparti entre les livrets. Sa cuve ne monte qu'à 10 bar : la vapeur à 16 bar reste l'affaire des postes.

### BES-ORD-VANN-06 Marteau des trois coups

| Champ | Valeur |
|---|---|
| Fonction | Prévenir le réseau avant de fermer |
| Matière | Masse d'acier, manche à ressort, butée de bronze |
| Cotes (mm) | Tête 1,2 kg ; manche 350 |
| Liaison | Avant-bras gauche, armé par came |
| Mouvement | Trois frappes à une seconde d'intervalle |
| Usure visible | Tête matée, facettes ; les conduites de la ville portent ses bosses |
| Son | Trois notes pleines, portées par l'acier à des centaines de mètres |
| Défaillance | Came cassée : il frappe à la main, et le quartier dit qu'il hésite |

Trois coups sur un tuyau suffisent à faire taire un atelier.

### BES-ORD-VANN-07 Canne d'écoute

| Champ | Valeur |
|---|---|
| Fonction | Entendre si la vapeur coule encore et repérer un piquage |
| Matière | Tige d'acier, pavillon de laiton, membrane de tôle de laiton |
| Cotes (mm) | Tige 900 × Ø 8 ; pavillon Ø 90 |
| Liaison | Rangée dans un fourreau contre la tête |
| Mouvement | Posée sur la conduite, il se penche dessus |
| Usure visible | Bout écrasé, pavillon bosselé |
| Son | Pour lui seul : un chuintement qui s'éteint |
| Défaillance | Membrane percée : il coupe au jugé et peut laisser un piquage nourri |

## 6. Expression (R-B05)

Canaux : le **carillon** (libre en marche, étouffé sous une bâche de toile quand il ne vient pas couper), les **boules** du régulateur, le **manomètre** de poitrine, la **posture** du bras, levé ou traîné.

- **Peur** : il recouvre ses clés, serre le bras contre la cage, et ses boules retombent.
- **Joie** : la réouverture. Il ôte la bâche, les clés tintent librement, l'aiguille monte.
- **Fatigue** : la tête descend sous le niveau du tambour ; le bras trace un sillon dans la suie.

## 7. Comportement, langage, vie sociale

Il suit le plan de coupure à la minute. Il prévient les [veilleurs de nuit](../gabarits/veilleurs-de-nuit.md) pour que les cuves soient couvertes. Il ne regarde pas les fenêtres. Rouvrir est bien plus long que couper : 300 m de conduite de 250 pèsent 15 t ; à réchauffer de 20 à 180 °C, il faut 1,2 GJ, qui condensent 590 kg d'eau à évacuer par le by-pass de 32 à 800 kg/h (local), soit 45 minutes. Fermer en 72 secondes, rendre en 45 minutes : aucun ordre de clémence ne va plus vite que la physique. Au poste, on lui cède la place : un arrêt de 4 minutes (K-P02) à côté de lui est long.

## 8. Trois individus

- **Gervaise Cent-Clés** a porté la tournée de deux Vanniers après la grève de 91. Elle n'a jamais rendu les clés en trop et personne n'ose les lui demander.
- **Toussaint la Sourdine** bande chaque clé de toile pour couper sans bruit. L'Étude l'a signalé deux fois, car un quartier qu'on ne prévient pas gèle ses conduites.
- **Prosper 0188** frappe quatre coups, jamais trois. Les riverains de son secteur savent que le quatrième veut dire : couvrez-vous, ce sera long.

## 9. Pannes et mort

Jambe froide en chambre : il se raccorde au suçon couché sur le flanc. Tambour grippé par le givre : il dégèle l'axe au jet de sa propre cuve, au prix d'un tiers du plein. Un Vannier mort est retrouvé la main crispée sur un volant ; on retire la clé avant de bouger le bras. Ses soixante-quatre clés sont comptées, pesées et remises au suivant avant que la [refonte](../../societe/fonderie/procedure-de-refonte.md) ne prenne le corps (K-E09 : on attend qu'il soit froid).

## 10. Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : roue module 4, train module 2, clés variées par longueur et panneton, rivets (R-P04). Cycles : marche lourde avec balancement déphasé des clés, choix de clé, fermeture (72 s ramenées à des inserts), trois coups. Plan idéal : une rangée de fenêtres ambrées au fond, au premier plan le tambour de dos, la main immobile sur le volant, les fenêtres qui virent au bleu une par une.
