# ENE-VAP-CPT Comptage

Sous-système : [réseau de vapeur](README.md). Constantes : K-A01, K-A04, K-A07, K-A09, K-N05, K-N06, K-E08, K-E13, K-P08, K-M01, K-M02. Règles : R-S01, R-S03, R-M02, R-M07, R-F02.

## Fonction

Le therme est un kilogramme de vapeur (K-A01) : mesurer le réseau, c'est battre monnaie. Trois instruments le font, à trois échelles : un intégrateur à l'entrée de chaque secteur, un enregistreur dans les chambres, un auget dans chaque alcôve. La différence entre ce qui entre et ce qui est compté porte un nom et se répartit.

Cinq questions (R-M01). Source : la vapeur elle-même et un barillet. Transformation : écart de pression en hauteur de mercure, puis en rayon sur un plateau. Mouvement : flotteur, roulette, augets. Rejet : rien que des chiffres et l'eau mesurée. Entretien : le releveur remonte, lit, plombe.

## Principe et calcul

**Étrangler pour mesurer.** Un disque percé freine la vapeur ; la chute de pression croît comme le carré du débit. Sur une [Artère](arteres.md) de 600 avec un trou de 420, à 62,5 kg/s et coefficient 0,62 (local), l'écart vaut 25 kPa, soit 187 mm de mercure. Sur une Veine de 150 avec un trou de 97, à 2 kg/s, 112 mm.

**Redresser le carré.** Pour totaliser des kilos il faut un mouvement proportionnel au débit : une came taillée en racine carrée le donne. Un plateau tourné par barillet entraîne une roulette que la came écarte du centre ; la roulette tourne d'autant plus vite qu'elle est loin.

**Ce que le compteur ignore.** Il est réglé pour de la vapeur à 10 bar. À 8 bar, elle pèse 4,16 kg/m³ au lieu de 5,15 ; il affiche alors √(5,15 / 4,16), soit 11 % de trop. La pression baisse au bout des mailles et pendant les Purges : ceux qui reçoivent le moins paient le kilo le plus cher. La rumeur veut que la Fonderie lime ses cames. La fiche dit le vrai : elle n'en a pas besoin, et un projet de flotteur correcteur dort dans ses bureaux (local).

**La nuit.** Une alcôve aux Presses coûte 2 th (K-A09), 2 kg condensés en 10 h (local), soit 0,2 kg/h. Chaque kilo rend environ 2 360 kJ : 131 W, à peu près les 140 W qu'un accumulateur perd (K-E08). L'alcôve chère ne réchauffe pas. Elle empêche de refroidir.

## Pièces

### ENE-VAP-CPT-01 Diaphragme et pots de niveau

| Champ | Valeur |
|---|---|
| Fonction | Créer l'écart de pression et le porter au compteur |
| Matière | Disque d'acier à arête vive, prises en cuivre, deux pots de laiton |
| Cotes (mm) | Ø 600 / trou 420 / épaisseur 8 ; prises Ø 12 ; pots Ø 100 |
| Liaison | Entre deux brides au départ de chaque Artère ; cadrans au mur de la [salle des vannes](../chaudiere-mere/salle-des-vannes.md) |
| Mouvement | Aucun |
| Usure visible | Arête du trou arrondie, qu'on vérifie à la pointe d'une pince |
| Son | Chuintement régulier à l'oreille sur la bride |
| Défaillance | Arête émoussée : le compteur marque moins qu'il ne passe |

Les pots gardent de l'eau condensée au-dessus du mercure : il ne touche jamais la vapeur, et les deux colonnes d'eau s'annulent parce qu'elles ont la même hauteur.

### ENE-VAP-CPT-02 Tube à mercure et came

| Champ | Valeur |
|---|---|
| Fonction | Changer l'écart de pression en position de roulette |
| Matière | Tube d'acier en U, flotteur de fer, crémaillère, came de laiton |
| Cotes (mm) | Branches Ø 50 ; course 200 ; came Ø 160, rayon en racine de la levée ; crémaillère module 1 (K-M01) |
| Liaison | Flotteur, crémaillère, pignon de 72 dents sur l'axe de came, qui fait moins d'un tour sur la course |
| Mouvement | Lent, avec un tremblement aux pointes |
| Usure visible | Came à profil bruni là où la ville consomme le plus souvent |
| Son | Léger grincement de crémaillère aux relèves |
| Défaillance | Flotteur encrassé : la roulette reste où elle était et le secteur paie une relève toute la journée |

### ENE-VAP-CPT-03 Intégrateur à plateau

| Champ | Valeur |
|---|---|
| Fonction | Additionner les kilos |
| Matière | Plateau d'acier rectifié, roulette trempée, barillet, rouleaux chiffrés de laiton |
| Cotes (mm) | Plateau Ø 240, un tour par minute ; roulette Ø 30 ; train en 1:10 entre rouleaux |
| Liaison | Sous verre, dans un coffre de fonte à deux plombs |
| Mouvement | La roulette dérive du centre au bord ; les rouleaux avancent par à-coups (R-M02) |
| Usure visible | Sillons concentriques sur le plateau |
| Son | Tic d'échappement, clac au passage d'un millier |
| Défaillance | Barillet à plat : tout s'arrête |

Le barillet tient 30 h (K-E13). Si le releveur trouve l'intégrateur arrêté, le secteur est facturé au plein débit depuis le dernier relevé. Personne n'a donc intérêt à ce que le releveur soit en retard, sauf celui qui le paie.

### ENE-VAP-CPT-04 Disque enregistreur

| Champ | Valeur |
|---|---|
| Fonction | Garder la trace de la pression et du débit heure par heure |
| Matière | Disque de fer-blanc noirci au bitume, deux stylets d'acier, horloge |
| Cotes (mm) | Disque Ø 300 ; un tour en 24 h ; 24 rayons frappés |
| Liaison | Sur l'axe d'heures, stylets reliés au flotteur et à un manomètre |
| Mouvement | Les stylets montent et descendent en grattant le noir |
| Usure visible | Courbes claires en dents aux relèves |
| Son | Crissement très fin |
| Défaillance | Stylet tordu : journée blanche, qui sera « estimée » |

La courbe est une preuve : au [tribunal](../../crime-et-justice/tribunaux.md), elle montre une coupure ou un piquage à l'heure près. Seule la Compagnie détient les disques.

### ENE-VAP-CPT-05 Robinet d'égalisation plombé

| Champ | Valeur |
|---|---|
| Fonction | Mettre le compteur à zéro pour le régler |
| Matière | Bloc de bronze à trois pointeaux |
| Cotes (mm) | 180 × 90 × 70 ; pointeaux à carré de 8 |
| Liaison | Entre les deux prises, avant le tube |
| Mouvement | Un tour |
| Usure visible | Fil de plomb refait, traces de pince |
| Son | Petit soupir quand les deux côtés se rejoignent |
| Défaillance | Entrouvert : l'écart tombe, la vapeur passe et le compteur somnole |

C'est la fraude des [bandes](../../crime-et-justice/bandes.md) et de quelques releveurs : un huitième de tour, et un secteur entier devient moins cher. Plus le plomb est neuf, plus la Compagnie regarde.

### ENE-VAP-CPT-06 Auget d'alcôve

| Champ | Valeur |
|---|---|
| Fonction | Compter l'eau qu'une alcôve a refroidie |
| Matière | Balancelle de laiton à deux godets, roue à rochet, deux chiffres |
| Cotes (mm) | Godet 60 × 40 × 30 ; bascule à 50 g ; rochet de 40 dents |
| Liaison | Sous le purgeur du [dosseret](veines-et-capillaires.md), dans une boîte vitrée |
| Mouvement | Un godet se remplit, bascule, se vide ; l'autre prend sa place |
| Usure visible | Vitre embuée, arêtes vertes |
| Son | « Clac », puis goutte à goutte pendant quinze minutes |
| Défaillance | Axe entartré : l'auget reste penché, l'eau passe sans être comptée |

Quarante clacs font une nuit. La plaque dit : « 40 CLACS : VOTRE NUIT. » Le logeur paie à la Compagnie les kilos comptés et encaisse 2 th ferme. Tout clac qui manque est à lui.

### ENE-VAP-CPT-07 Pastille de nuit

| Champ | Valeur |
|---|---|
| Fonction | Limiter le débit à 0,2 kg/h |
| Matière | Rondelle de bronze percée, poinçonnée |
| Cotes (mm) | Ø 20 × 3 ; trou Ø 0,35 |
| Liaison | Vissée en tête du dosseret, derrière un raccord plombé |
| Mouvement | Aucun |
| Usure visible | Trou ovalisé, ou bavure d'un coup de pointeau |
| Son | Sifflet à peine audible |
| Défaillance | Grain de tartre : alcôve froide |

**Calcul.** 0,2 = 0,524 × section × 4 bar, section 0,095 mm², diamètre 0,35. Un logeur qui mate le trou d'un coup de pointeau garde l'argent et sert moins chaud. Les occupants s'endorment en comptant : moins de quatre clacs à l'heure, on va chercher les voisins.

### ENE-VAP-CPT-08 Tableau des pertes de ligne

| Champ | Valeur |
|---|---|
| Fonction | Afficher l'écart du secteur et sa répartition |
| Matière | Tôle émaillée, chiffres à crochets |
| Cotes (mm) | 900 × 600 ; chiffres de 80 |
| Liaison | Scellé à la façade d'une chambre de vannes |
| Mouvement | Changé à chaque fournée par le releveur |
| Usure visible | Crochets tordus, coups de masse |
| Son | Cliquetis des plaques par vent fort |
| Défaillance | Chiffre volé : on affiche le précédent majoré |

La perte réunit brides nues, fuites, colliers pirates et erreurs de compteur. Elle est divisée entre les livrets du secteur. Sur 100 kg/h perdus et 1 000 corps (local), chacun doit 2,4 th par jour, plus que son déficit ordinaire (K-A07). Un collier toléré est donc payé par ses voisins (R-S03).

## Montage dans l'ordre

1. Poser le diaphragme à 10 diamètres de tout coude (local).
2. Prises, pots à niveau, remplissage à l'eau, puis mercure.
3. Zéro au robinet d'égalisation, caler la came, plomber.
4. Armer le barillet, noircir le disque, relever l'index de départ.

## Pannes et réparation de fortune

- **Gel d'une prise** : aiguille au maximum ; braise sous les pots, réclamation au guichet.
- **Mercure perdu** : l'intégrateur marque zéro, le secteur sera estimé.
- **Auget collé** : une chiquenaude. Les occupants savent qu'il vaut mieux ne pas la donner.

## Pour la 3D

- Générateurs : roues, rochets, chiffres, plombs (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Animation : rayon de la roulette et vitesse des rouleaux liés ; auget à bascule franche en 0,2 s.
- Gros plan : la goutte, la balancelle qui hésite, le clac.

## Un détail qui raconte

Dans une alcôve des Cendres, une série de traits à la pointe monte sur le montant, par paquets de quarante. Le dernier paquet s'arrête à trente et un, à chaque nuit de la même fournée. En dessous, d'une autre pointe : « C'est le logeur. »
