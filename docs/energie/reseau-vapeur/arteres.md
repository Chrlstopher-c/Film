# ENE-VAP-ART Artères

Sous-système : [réseau de vapeur](README.md). Constantes : K-N01, K-N05, K-N06, K-T01, K-M05, K-M06, K-M07, K-A01, K-V02, K-V04. Règles : R-M01, R-M08, R-M09, R-M10, R-V03, R-V04.

## Fonction

Huit conduites partent en étoile de la [salle des vannes](../chaudiere-mere/salle-des-vannes.md), numérotées I à VIII depuis le nord (local). Elles portent la totalité des 1 800 t/h (K-N01) jusqu'aux détendeurs qui nourrissent les Veines. Elles courent dans les [galeries](../../ville/strates/galeries.md), puis montent en colonnes jusqu'aux Arcades (K-V02).

Cinq questions (R-M01). Source : la Chaudière-mère. Transformation : aucune. Mouvement : vapeur à 27 m/s, conduite qui s'allonge et se retire. Rejet : chaleur, condensats. Entretien : la [Scolopendre](../../bestiaire/rampants/scolopendre-de-conduite.md) pour la bande, les équipes de purge pour l'intérieur, les vanniers pour les robinets.

## Principe et calcul

**Débit (K-N05).** Chaque Artère porte 1 800 / 8 = 225 t/h, soit 62,5 kg/s. À 16 bar absolus la vapeur pèse 8,08 kg/m³ (table, local) : le volume est de 7,7 m³/s. Dans un alésage de 600 mm, section 0,283 m², la vitesse vaut 27,4 m/s.

**Ce que coûte la distance.** Perte de charge par mètre : λ / D × ρ v² / 2 = 0,015 / 0,6 × 8,08 × 27,4² / 2 = 76 Pa (λ local). Soit 0,76 bar par kilomètre. Au bout d'une Artère de 3 km (local) il reste environ 13,7 bar. La classe « 16 bar » (K-N06) est la pression au départ.

**Tôle.** 15 bar effectifs, épaisseur 10 : σ = p D / 2t = 45 MPa, 64 MPa au joint rivé à 70 % (local).

**Poids.** Acier 150 kg par mètre, vapeur 2,3 kg, calorifuge et sa tôle 50 kg : environ 200 kg/m. Pleine d'eau, pour l'épreuve ou après une purge oubliée, la conduite pèse près de 480 kg/m. Les [suspentes](purges-fuites-et-dilatation.md), tous les 3 m, sont taillées pour ce cas : 1,45 t chacune.

**Chaleur.** Sous 100 mm de laine de laitier, un mètre perd 244 W dans une galerie à 20 °C, et 283 W à l'air à −9 °C (K-V04). Une Artère de 3 km en galerie abandonne 0,73 MW, soit environ 1,4 t de condensat à l'heure.

## Pièces

### ENE-VAP-ART-01 Virole rivée

| Champ | Valeur |
|---|---|
| Fonction | Contenir la vapeur, mètre et demi par mètre et demi |
| Matière | Tôle d'acier doux roulée, rivets d'acier |
| Cotes (mm) | Alésage 600 ; épaisseur 10 ; longueur 1 500 ; rivets Ø 20 au pas de 60 (K-M06), deux rangs en long, un en travers |
| Liaison | Emboîtement sur la voisine, côté amont à l'intérieur pour ne pas arrêter l'eau qui ruisselle |
| Mouvement | Gonfle d'un dixième de millimètre à la mise en pression |
| Usure visible | Sous la bande arrachée : têtes noires, matage refait au burin, croûte blanche là où un rivet a suinté |
| Son | Grondement continu et sourd ; tintement clair quand elle refroidit |
| Défaillance | Rivet cisaillé ou couture rongée : un sifflement qui monte, puis la tôle s'ouvre le long des trous |

Aucune couture en long n'est placée en bas, où l'eau stagne.

### ENE-VAP-ART-02 Bride nue

| Champ | Valeur |
|---|---|
| Fonction | Assembler les tronçons et permettre de les déposer (R-M08) |
| Matière | Deux couronnes d'acier forgé, joint de cuivre recuit ondulé, boulons d'acier au creuset |
| Cotes (mm) | Ø 780 × 45 par couronne ; 24 boulons Ø 24 à tête carrée, filet à 55° (K-M05) ; une paire tous les 24 m (local) |
| Liaison | Couronnes rivées sur la dernière virole |
| Mouvement | Aucun ; les boulons se resserrent à chaud après chaque remise en service |
| Usure visible | Acier bleu puis brun, festons de fil de cuivre rose laissés par les [araignées tireuses](../../bestiaire/menuaille/araignees-tireuses-de-fil.md), coulure de tartre sous un joint fatigué |
| Son | Chuintement fin quand le joint cède |
| Défaillance | Joint soufflé sur un secteur : jet en lame, deux boulons voisins rongés en une cinquaine |

**Calcul.** La pression tire sur la paire avec 15 bar sur un disque de 620 mm : 453 kN. Vingt-quatre boulons à noyau de 314 mm² travaillent à 60 MPa.

La Fonderie interdit de calorifuger les brides. Une fuite cachée sous la laine mouille les boulons des fournées durant, et on l'apprend quand la couronne part. Une bride nue perd environ 1,4 kW, autant que 6 m de conduite habillée : 61 kg de vapeur par jour. Cette chaleur est facturée aux quartiers comme perte de ligne ([comptage](comptage.md)).

### ENE-VAP-ART-03 Colonne montante et coude de pied

| Champ | Valeur |
|---|---|
| Fonction | Élever l'Artère des Galeries aux Arcades |
| Matière | Viroles de 12 mm, coude embouti, patin de bronze sur socle de fonte |
| Cotes (mm) | Rayon du coude 900 ; colonne de 100 m (local) ; socle 1 200 × 1 200 |
| Liaison | Le poids, 20 t, repose sur le patin du pied ; des colliers guides tous les 12 m laissent monter la colonne |
| Mouvement | La tête s'élève de 25 cm entre le froid et le chaud |
| Usure visible | Colliers polis en anneau, repères de hauteur gravés au mur |
| Son | Coups isolés quand un guide grippé lâche d'un cran |
| Défaillance | Guide soudé par la rouille : la colonne flambe et arrache son piquage de tête |

Le coude de pied reçoit toute l'eau qui redescend. Il porte le plus gros [pot de purge](purges-fuites-et-dilatation.md) du réseau.

### ENE-VAP-ART-04 Porte de visite autoclave

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la conduite pour racler le tartre entraîné par la chaudière |
| Matière | Opercule ovale d'acier, deux étriers, tresse d'amiante graphitée |
| Cotes (mm) | Passage 300 × 220 ; une porte tous les 48 m (local) |
| Liaison | L'opercule se place par l'intérieur ; les étriers le retiennent, la pression le plaque |
| Mouvement | On le pousse dedans, on le tourne d'un quart, on le ressort de biais |
| Usure visible | Portée brillante, craie des équipes : date et nombre de seaux |
| Son | Cloche grave quand on la referme à la masse |
| Défaillance | Tresse mal posée : fuite en croissant dès 2 bar |

Ovale, l'opercule entre de biais et ne peut sortir droit ; en service, la pression interdit de l'ouvrir. En [saison des Purges](../../histoire/annees-81-a-94.md), un tronçon est isolé 6 h. La paroi est alors encore vers 140 °C. Les journaliers halent entre deux portes un écouvillon de lames d'acier sur chaîne, tête à longueur de perche : leur régulateur ne supporte pas 60 °C (K-T01).

### ENE-VAP-ART-05 Selle de piquage

| Champ | Valeur |
|---|---|
| Fonction | Prendre la vapeur d'un détendeur |
| Matière | Selle emboutie, tubulure d'acier, bride |
| Cotes (mm) | Tubulure 200 à 250 ; selle 500 × 400 × 14 |
| Liaison | Rivée sur le dessus de l'Artère, avec robinet d'isolement à moins d'un bras (R-M08) |
| Mouvement | Suit la dilatation de l'Artère ; la première longueur du branchement est en col de cygne pour plier sans rompre |
| Usure visible | Calorifuge en bourrelet, boulons plus neufs que le reste |
| Son | Souffle plus aigu que celui de la conduite |
| Défaillance | Branchement trop raide : la selle se décolle à un bord à la troisième chauffe |

La prise se fait par le haut. L'eau reste au fond et poursuit vers la purge.

### ENE-VAP-ART-06 Bague de secteur et plaque de métrage

| Champ | Valeur |
|---|---|
| Fonction | Dire à quiconque de quelle Artère il s'agit et à quel mètre on se trouve |
| Matière | Bague de tôle émaillée, chiffres romains, plaque de laiton frappée |
| Cotes (mm) | Bague 150 de large ; chiffres de 120 ; plaque 200 × 80 |
| Liaison | Sanglée par-dessus la tôle du calorifuge, une tous les 6 m |
| Mouvement | Glisse un peu à chaque chauffe, on voit la trace propre qu'elle découvre |
| Usure visible | Émail écaillé aux chocs, matricule d'un Vannier gravé à la pointe |
| Son | Cliquette sous un courant d'air |
| Défaillance | Plaque manquante : l'équipe ouvre le mauvais tronçon |

La plaque porte : « PERCER : REFONTE ». Des faussaires en vendent de vierges pour renuméroter un tronçon percé.

### ENE-VAP-ART-07 Tête morte

| Champ | Valeur |
|---|---|
| Fonction | Fermer le bout de l'Artère et la protéger (R-M10) |
| Matière | Fond bombé riveté, soupape à levier et contrepoids, manomètre, purge |
| Cotes (mm) | Soupape : siège Ø 100, levier 900, poids 140 kg (local), tarage 17 bar ; cadran Ø 300 |
| Liaison | Sur le dernier point fixe, soupape au sommet, purge au fond |
| Mouvement | Le levier tressaute, se soulève de 5 et retombe |
| Usure visible | Suie lavée en auréole sur le mur d'en face |
| Son | Rugissement qui couvre la rue entière |
| Défaillance | Contrepoids déplacé pour gagner un bar : la conduite n'a plus de garde-fou |

Ici l'aiguille n'approche 16 que la nuit.

## Montage dans l'ordre

1. Sceller les points fixes et les potences de suspentes.
2. Poser les tronçons avec une pente de 4 mm par mètre vers les purges, réglée aux tendeurs.
3. River les selles, boulonner les brides à froid, tirer les [lyres](purges-fuites-et-dilatation.md) de la moitié de leur course.
4. Éprouver à l'eau à 25 bar (local), conduite pleine.
5. Vidanger, calorifuger les viroles, laisser les brides nues.
6. Chauffer par le by-pass des [vannes](vannes.md), purges ouvertes, resserrer à chaud.

## Pannes et réparation de fortune

- **Rivet qui suinte.** On le mate au burin sous pression. Au-delà d'un par mètre (local), on coupe.
- **Joint soufflé.** Étrier à vis autour des deux couronnes, filasse d'amiante, mastic de fer. Il tient jusqu'à la Purge suivante.
- **Collier de prise.** Le [Premier Collier](../../histoire/annees-81-a-94.md), posé en 86, serre toujours l'Artère VI sous sa fausse rouille. Le déposer sous 16 bar ferait un trou ; on le facture.
- **Rupture.** Vanne fermée à la salle des vannes : le secteur entier a 2 h 40 devant lui dans la rue (K-E09).

## Pour la 3D

- Tuyauterie, rivets, têtes carrées (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- À 10 cm : matage, craie, fil de cuivre.
- Animation : allongement lié à un paramètre de température ; bagues qui découvrent un liseré propre ; vapeur aux seules fuites et soupapes (R-V04).

## Un détail qui raconte

Sur la bride 112 de l'Artère III, les vingt-quatre têtes carrées ont leurs arêtes parallèles. Aucun règlement ne le demande. Une équipe de nuit les aligne après chaque resserrage : un boulon qui se dévisse se voit alors de dix pas.
