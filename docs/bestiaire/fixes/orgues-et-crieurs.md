# BES-FIX-ORGUE Orgues et crieurs

Sous-système : [Fixes](README.md). Constantes : K-B09, K-N06, K-N07, K-E13, K-V04, K-V05, K-A01, K-A09. Règles : R-B03, R-B05, R-M01, R-M07, R-M09, R-M10, R-D06.

## 1. Nom, famille, code

Deux espèces voisines, deux codes : l'**Orgue de façade** (BES-FIX-ORGUE) et le **Crieur de carrefour** (BES-FIX-CRIEUR). On les scelle face à face. Matricules « ORG-VII-0307 » et « CRI-VII-0915 », Propriété de la Fonderie.

## 2. Métier, et pourquoi cette forme

Le Crieur annonce les tarifs, les coupures et les arrêts de saisie. Il faut porter loin et au-dessus des têtes : il est un mât de 5 m à trois pavillons tournants, avec une fente à cartes au pied. L'Orgue donne les airs du quartier et la mesure aux ateliers. Il n'a pas de meuble : ses tuyaux montent le long d'une façade entière, côte à côte, parce que la note la plus grave exige la plus grande longueur et que le mur la porte gratis (R-B03).

Le Crieur dit ce que la Fonderie veut ; l'Orgue, sans un mot, répond pour la rue.

## 3. Silhouette

Le Crieur : une tige, trois cornets en couronne, un ventre rond à hauteur de gabarit. L'Orgue : une rangée de tubes de tailles décroissantes sur 6 m de mur, deux grands soufflets à la base qui se gonflent tour à tour. En ombre, l'un est un chandelier à trois pavillons, l'autre une herse dressée.

## 4. Fiche chiffrée

| Grandeur | Crieur | Orgue |
|---|---|---|
| Taille | 5 m | 6 m de haut, 3 m de large |
| Masse (local) | 210 kg | 690 kg |
| Puissance électrique (local) | 60 W | 130 W de soufflerie |
| Voix | environ 0,5 W acoustique | 42 tuyaux |
| Énergie | 110 V (K-N07), barillet (K-E13) | 110 V et Capillaire 4 bar (K-N06) |

**Portée du Crieur.** Sur un hémisphère, l'intensité vaut P / (2π r²). Avec 0,5 W : 89 dB à 10 m, 77 dB à 40 m, 65 dB à 150 m. On l'entend à l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md) bien avant de le voir (K-V05).

**Longueur d'un tuyau bouché.** L = c / 4f. Pour 110 Hz à 20 °C (c = 343 m/s) : 0,78 m.

**L'accord et le froid.** La célérité suit la racine de la température absolue. À −9 °C un tuyau sonne 90 centièmes de demi-ton plus bas qu'à 20 °C ; à −25 °C (K-V04), 144. L'Orgue garde ses tuyaux dans une chemise de vapeur, tenue à 20 °C par une vanne à lame bimétal. Quand le quartier perd la pression, il se met à sonner faux dans le quart d'heure (local) : tout le monde sait avant l'annonce. C'est le seul manomètre public que personne ne peut maquiller.

**Soufflerie.** 30 L/s sous 1 500 Pa : 45 W d'air, 130 W électriques à rendement 0,35 (local).

**Cinq questions (R-M01).** Source : 110 V, Capillaire. Transformation : moteurs, soufflets, anches. Mouvement : soufflets, pavillons, cartes. Rejet : chaleur, condensats, bruit. Entretien : le Crieur par la Fonderie ; l'Orgue par qui l'aime, à ses frais.

## 5. Anatomie

### BES-FIX-CRIEUR-01 Couronne de pavillons

| Champ | Valeur |
|---|---|
| Fonction | Diriger la voix |
| Matière | Tôle de laiton repoussée, couronne sur galets |
| Cotes (mm) | 3 pavillons Ø 450 × 700, à 120° |
| Liaison | Au sommet du mât, pivot traversé par le tube de voix |
| Mouvement | Un tiers de tour entre deux phrases, moteur et roue à chevilles |
| Usure visible | Lèvres cabossées par les morceaux de mâchefer jetés d'en bas |
| Son | Grincement de galets qui prévient : il va parler |
| Défaillance | Couronne gelée : il n'annonce qu'à une rue, les deux autres ignorent la coupure |

### BES-FIX-CRIEUR-02 Lecteur de cartes

| Champ | Valeur |
|---|---|
| Fonction | Transformer une carte perforée en phrases |
| Matière | Cartes de fer-blanc, peigne de 40 palpeurs d'acier, rouleaux |
| Cotes (mm) | Plaques articulées 240 × 220 × 0,3 ; trous Ø 4 au pas de 5 ; trois rangées par syllabe |
| Liaison | Sous le ventre, fente fermée par un volet à serrure |
| Mouvement | La carte avance de 15 mm par syllabe, soit 45 mm/s |
| Usure visible | Cartes anciennes aux trous ovalisés, rayures en rails |
| Son | Crépitement des palpeurs sous la voix |
| Défaillance | Carte pliée : il répète la même syllabe jusqu'à ce qu'on coupe |

Il ne peut pas refuser une carte : les palpeurs commandent les volets de la boîte à parole sans passer par son esprit. Une annonce de quarante syllabes tient sur 600 mm de tôle.

### BES-FIX-CRIEUR-03 Came d'intonation

| Champ | Valeur |
|---|---|
| Fonction | Régler hauteur, vitesse et silences |
| Matière | Cône de bronze fraisé, galet, levier sur la soupape du soufflet |
| Cotes (mm) | Cône Ø 40 à 90, longueur 120 |
| Liaison | Entre le [cahier de cames](../../automate/regulateur/cahier-de-cames.md) et l'anche |
| Mouvement | Le galet se déplace le long du cône selon l'humeur |
| Usure visible | Une zone polie : sa manière habituelle |
| Son | Toute la différence entre « coupure à six heures » et « coupure, à SIX heures » |
| Défaillance | Galet grippé : voix plate, que la rue prend pour de la soumission |

C'est la seule pièce qui soit à lui. La Fonderie possède les mots, pas le ton. Il traîne sur le montant d'une saisie, expédie un slogan d'affiche, laisse un blanc avant un nom. La rue a appris à lire les blancs.

### BES-FIX-ORGUE-01 Tuyaux à chemise

| Champ | Valeur |
|---|---|
| Fonction | Sonner juste |
| Matière | Cuivre roulé brasé, chemise de laiton, bagues de porcelaine |
| Cotes (mm) | 42 tuyaux bouchés, de 780 à 70 de long, Ø 90 à 20 |
| Liaison | Sommier à la base, colliers à mi-hauteur scellés au mur |
| Mouvement | Aucun, sinon la dilatation : des lumières oblongues aux colliers la laissent jouer |
| Usure visible | Vert-de-gris aux brasures, bouchons dépareillés (R-B07) |
| Son | Timbre rond, sec quand il gèle |
| Défaillance | Chemise percée : un panache au milieu d'un air, et une note qui siffle |

La chemise a sa vanne d'isolement, son manomètre, sa soupape et sa purge (R-M10).

### BES-FIX-ORGUE-02 Double soufflet

| Champ | Valeur |
|---|---|
| Fonction | Tenir le vent sans à-coups |
| Matière | Flasques de tôle, plis de toile d'amiante goudronnée, contrepoids de fonte |
| Cotes (mm) | 900 × 500, ouverture 300 |
| Liaison | Deux charnières à la base, biellettes sur un vilebrequin |
| Mouvement | En opposition : l'un aspire quand l'autre pousse, 20 battements par minute |
| Usure visible | Plis rapiécés à la tôle mince et au bitume |
| Son | Inspiration lourde, qu'on entend entre deux couplets |
| Défaillance | Pli fendu : les notes graves s'effondrent les premières |

### BES-FIX-ORGUE-03 Poinçonneuse d'airs

| Champ | Valeur |
|---|---|
| Fonction | Composer ses propres cartes |
| Matière | Emporte-pièces d'acier, marteau à came, chutes de fer-blanc rivées bout à bout |
| Cotes (mm) | Même pas que les cartes du Crieur |
| Liaison | Sur le flanc du sommier, commandée par son esprit |
| Mouvement | Un trou par coup |
| Usure visible | Tas de confettis de tôle au pied, que la [menuaille](../menuaille/rats-de-laiton.md) emporte |
| Son | Petits chocs la nuit, quand la rue croit qu'il dort |
| Défaillance | Poinçon émoussé : bavures qui accrochent les palpeurs |

## 6. Expression (R-B05)

Crieur : **rotation** de la couronne, **intonation**, longueur des **silences**, volets du ventre. Orgue : **justesse**, **ampleur** des soufflets, **tremblement** d'une note tenue, panache de chemise.

- **Peur** : le Crieur baisse la voix jusqu'à obliger à s'approcher ; l'Orgue retient ses soufflets à demi pleins.
- **Joie** : le Crieur tourne sans rien avoir à dire ; l'Orgue ajoute une voix aiguë au-dessus d'un air ancien.
- **Fatigue** : syllabes détachées, soufflets inégaux, note grave manquante.

## 7. Comportement, langage, vie sociale

Ils se répondent depuis des années. Après chaque annonce, l'Orgue joue : trois notes montantes pour « faux », un air de coulée pour « encore un de saisi ». Sans paroles, pas de délit au [Code de la chaleur](../../societe/lois-et-propagande/code-de-la-chaleur.md) ; les juristes de la Fonderie y travaillent.

L'Orgue est la mémoire longue du lieu : chaque disparu reçoit quelques mesures, poinçonnées la nuit même, chronique que seuls les anciens savent entendre. Les passants paient un air d'un morceau de charbon pour le brasero qui garde ses soufflets souples, ou d'une [burette](fontaines-a-huile.md) versée aux charnières, à 0,4 th (K-A09). Le Crieur, lui, s'ennuie de ses cartes. Entre deux annonces, il répète à voix basse les commérages des [Portes](portes-et-concierges.md), et il arrive qu'un potin parte dans les trois rues au volume d'un arrêt officiel.

## 8. Trois individus

- **Le Muet**, Crieur, marque un silence de 2 secondes exactement avant chaque nom sur une liste de refonte. La Fonderie a fait limer son cône ; il fait désormais le silence en retenant son soufflet.
- **La Fêlée**, Orgue, a un tuyau greffé, plus court que l'ancien, et ne sait plus jouer juste son plus vieil air. Elle refuse qu'on le change, parce que celui qui l'a brasé est parti à la refonte.
- **Deux-Cents**, Crieur, a lu sans pouvoir la refuser une carte poinçonnée en secret par l'Orgue d'en face. La rue a appris de sa voix officielle que le [Vannier](../ordre-et-police/vannier.md) devait deux cents thermes.

## 9. Pannes et mort

Pannes : carte coincée, anche fêlée, couronne gelée, chemise percée (R-M09). Réparation de fortune : un pavillon remplacé par un tuyau de poêle, une anche coupée dans une carte ancienne. Mort : au Crieur, on change l'esprit et les annonces reprennent le jour même, au ton plat. À l'Orgue, personne n'est remplacé ; les tuyaux partent au cuivre, et parfois un auget de dynamo en laiton garde trois lettres de son nom.

## 10. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : tuyaux par fréquence (longueur calculée), cartes à trous pilotées par une grille, pavillons de révolution.
- [Animation](../../production/pipeline/rig-et-animation.md) : soufflets en opposition, boucle de 72 images ; palpeurs déclenchés par la position de la carte ; couronne par pas de 120°.
- Plan idéal : le [carrefour](../../ville/vie-de-rue/foules-et-comportements.md) vu de haut, l'annonce fige la foule, puis les soufflets d'en face se gonflent et les têtes se tournent vers le mur.
