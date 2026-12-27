# BES-FIX-PORTE Portes et concierges

Sous-système : [Fixes](README.md). Constantes : K-B09, K-N07, K-E13, K-E14, K-M01, K-M02, K-M04, K-M06, K-V04. Règles : R-B03, R-B05, R-B08, R-M01, R-M02, R-M08, R-M09, R-S02.

## 1. Nom, famille, code

Concierge-dormant, famille des Fixes (K-B09), code BES-FIX-PORTE. La rue dit « la Porte » et le nom de l'impasse. Sur le jambage droit : « PTE-VI-2207, Propriété de la Fonderie » (R-S02).

## 2. Métier, et pourquoi cette forme

Laisser entrer ceux qui logent là, refuser les autres, savoir qui a passé quand. Dans le brouillard de l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md), les silhouettes se ressemblent, mais chaque corps a son poids, à quelques centaines de grammes près. Le Concierge est donc une porte dont le **sol** est l'organe principal. Il vous reconnaît par la semelle (R-B03).

Son esprit n'est pas dans le battant, qui claque et se fait enfoncer, mais dans le linteau, à 2,6 m, au sec. Le battant n'est qu'un bras.

## 3. Silhouette

Un porche de fonte trop haut, coiffé d'une boîte à toit pentu d'où pend un porte-voix évasé. Au pied, une dalle de tôle striée qui avance de 60 cm dans la rue comme un bord de quai. De nuit, on ne voit que la fente orange du linteau et la dalle polie.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 3,2 m de haut, 1,5 m de large |
| Masse | dormant 640 kg, battant 80 kg, seuil et romaine 110 kg (local) |
| Puissance de pointe | 162 W électriques au battant |
| Vitesse | 90° en 2,5 s |
| Énergie | courant 110 V (K-N07), barillet (K-E13) |
| Autonomie sans réseau | 30 h d'esprit, portes débrayées à la main |

**Calcul du battant (R-B08).** Vantail de 1,0 × 2,2 m, 80 kg : inertie autour du gond I = m w² / 3 = 26,7 kg·m². Il atteint 45°/s (0,785 rad/s) en 0,5 s, soit 1,57 rad/s² : couple d'inertie 42 N·m. Avec 20 N·m de frottement de gonds et de joint (local), 62 N·m. Puissance mécanique 62 × 0,785 = 49 W ; à travers la vis sans fin (0,45), un étage droit (0,96, K-M04) et un moteur à 0,7 (local) : **162 W**, soit 1,5 A sous 110 V. Une ouverture complète avec refermeture coûte environ 260 J ; 600 passages par jour (local) font 43 Wh.

**Cinq questions (R-M01).** Source : 110 V et ressort. Transformation : moteur, vis, pignons. Mouvement : battant, pêne. Rejet : chaleur de vis, grincement. Entretien : le locataire du bas, burette aux gonds chaque cinquaine.

## 5. Anatomie

### BES-FIX-PORTE-01 Dormant et linteau pensant

| Champ | Valeur |
|---|---|
| Fonction | Porter le battant, loger l'esprit et la boîte à parole |
| Matière | Jambages de fonte, linteau en caisson de laiton riveté, laine de laitier |
| Cotes (mm) | Jambages 160 × 120 ; linteau 1 500 × 420 × 300 ; hublot Ø 90 ; rivets Ø 10 au pas de 30 (K-M06) |
| Liaison | Huit pattes scellées à la brique, vis à tête carrée (K-M05) |
| Mouvement | Trois volets de laiton devant le hublot |
| Usure visible | Laiton bruni, arêtes claires là où les voisins frappent du doigt |
| Son | Tic-tac derrière la tôle, soupir du soufflet avant de parler |
| Défaillance | Joint de toit percé : le givre entre, les volets restent collés |

### BES-FIX-PORTE-02 Seuil à romaine

| Champ | Valeur |
|---|---|
| Fonction | Peser chaque arrivant |
| Matière | Dalle de tôle striée, couteaux d'acier au creuset sur coussinets de bronze, fléau de laiton gravé |
| Cotes (mm) | Dalle 1 100 × 600 × 8 ; fléau 400 ; course 12 |
| Liaison | Sous la dalle, deux leviers en série de rapport 1/20 jusqu'au fléau, dans le jambage |
| Mouvement | La dalle s'enfonce de 12 ; le curseur, poussé par une came, court jusqu'à l'équilibre |
| Usure visible | Stries effacées en deux ovales, à l'écart de deux sabots |
| Son | « Clonc » amorti, puis le curseur qui trotte |
| Défaillance | Glace sous la dalle : tout le monde pèse la même chose et la porte s'affole |

Au rapport 1/20, un 0417 de 145 kg (K-C01) ne pèse plus que 7,25 kg au bout du fléau. Celui-ci couvre 200 kg sur 400 mm, 2 mm par kilogramme : la porte lit 200 g. Une burette avalée se voit.

### BES-FIX-PORTE-03 Battant sur crapaudine

| Champ | Valeur |
|---|---|
| Fonction | Fermer le passage |
| Matière | Cadre de fer noirci, panneau de tôle emboutie, pivot bas en acier sur grain de bronze |
| Cotes (mm) | 1 000 × 2 200 × 40 ; pivot Ø 40 ; joint en tresse d'amiante graphitée |
| Liaison | Crapaudine au sol, collier haut boulonné au dormant |
| Mouvement | Rotation de 0 à 105° |
| Usure visible | Plaque de poussée lustrée à hauteur de chaque gabarit, trois zones superposées |
| Son | Choc sourd et long du métal creux à la fermeture |
| Défaillance | Grain de crapaudine usé : le battant traîne et laisse un arc clair au sol |

### BES-FIX-PORTE-04 Vis sans fin et pêne

| Champ | Valeur |
|---|---|
| Fonction | Mouvoir le battant et le tenir |
| Matière | Vis d'acier, roue de bronze phosphoreux, pignons d'acier |
| Cotes (mm) | Vis à un filet, roue 60 dents module 2 ; étage droit z 12/40, module 2, entraxe 52 (K-M02) ; pêne 40 × 20 |
| Liaison | Dans le linteau ; l'arbre du pivot haut traverse le dormant |
| Mouvement | Moteur 1 500 tr/min, roue 25 tr/min, pivot 7,5 tr/min |
| Usure visible | Limaille de bronze sous le carter, que les [rats de laiton](../menuaille/rats-de-laiton.md) viennent chercher |
| Son | Ronflement montant, claquement du pêne |
| Défaillance | Courant coupé : la porte reste dans l'état où elle était |

Sous 50 % de rendement, une vis sans fin ne se laisse pas entraîner par sa roue. Le battant est donc verrouillé sans effort, et aucune poussée ne l'ouvre. C'est aussi le piège : à la coupure, les dormeurs restent enfermés tant que personne ne tourne le **débrayage**, carré de 9 mm caché côté intérieur (R-M08).

### BES-FIX-PORTE-05 Porte-voix à volets

| Champ | Valeur |
|---|---|
| Fonction | Parler à la rue et aux façades voisines |
| Matière | Pavillon de laiton repoussé, anche, clapet d'aiguillage |
| Cotes (mm) | Pavillon Ø 180 × 250 ; départ de tube Ø 25 |
| Liaison | Sur la boîte à parole du linteau |
| Mouvement | Pavillon pivotant de 120° : vers la rue, vers l'escalier ou bouché sur le tube |
| Usure visible | Vert-de-gris au rebord du bas, où le souffle condense |
| Son | Voix nasale, sifflantes appuyées |
| Défaillance | Anche fêlée : une seule note de corne ; la porte se tait de honte |

### BES-FIX-PORTE-06 Tambour des passages

| Champ | Valeur |
|---|---|
| Fonction | Retenir qui est passé |
| Matière | Ruban de fer-blanc entre deux bobines, poinçons d'acier |
| Cotes (mm) | Ruban 40 × 0,2 ; une ligne tous les 2 mm |
| Liaison | Relié au fléau et au rouage des heures |
| Mouvement | Avance d'un cran par pesée ; un poinçon marque le poids, un autre l'heure |
| Usure visible | Bobine pleine grasse, scellée d'un plomb |
| Son | « Clic » après chaque « clonc » |
| Défaillance | Ruban déchiré : un trou dans la mémoire, que l'Huissier facture comme une fraude |

600 pesées à 2 mm font 1,2 m par jour, 24 m par fournée de vingt jours. À la clôture du livret, l'[Huissier de chaleur](../ordre-et-police/huissier-de-chaleur.md) emporte la bobine.

## 6. Expression (R-B05)

Quatre canaux : les **volets** du linteau, le **timbre** de l'anche, le **jeu du battant** au millimètre près, le **claquement du pêne**.

- **Peur** : volets clos, pêne qui claque deux fois, battant plaqué contre sa butée. Elle ne répond plus, même à ses locataires.
- **Joie** : volets en éventail l'un après l'autre, battant entrouvert avant même la pesée pour un habitué.
- **Fatigue** : la phrase s'arrête au milieu pour reprendre de l'air, le battant se ferme en deux temps.

## 7. Comportement, langage, vie sociale

Une Porte lit les histoires en kilogrammes. Deux kilos de moins chez le voisin du troisième : une plaque de capotage vendue. Six de plus, le soir : de la marchandise sous le tablier. Les façades le savent avant l'intéressé.

Le ruban part à chaque clôture, mais son cahier de cames garde les pas qu'elle a aimés, et elle entrouvre parfois pour un poids disparu depuis des années, quand un inconnu fait le même sur la dalle. Contre l'ennui, elle joue à annoncer le poids avant que le curseur s'arrête.

Les [Souffleurs](../../societe/factions/souffleurs.md) savent qu'on trompe une Porte en entrant à deux, l'un portant l'autre, ou en se lestant de ferraille pour garder le poids d'un absent. Si elle s'en aperçoit et se tait, c'est sa seule résistance possible.

## 8. Trois individus

- **La Porte de l'impasse aux Écrous** n'annonce jamais le poids d'un insolvable tel qu'il est : elle ajoute ou retire quatre kilos, et le ruban désigne un inconnu. L'Huissier a changé trois fois sa romaine sans penser à interroger ses cames.
- **La Debout** se tient seule au milieu d'un quartier rasé, murs partis, câble encore branché. Elle demande le nom à qui la contourne et refuse le passage à ceux qui ne le donnent pas, ce qu'ils font en passant à côté.
- **Maître Onze-Kilos** a confondu pendant une saison une [petite coulée](../gabarits/petites-coulees.md) avec la caisse qu'elle portait. Depuis, il exige que les charges soient posées à part, ce qui triple l'attente à la relève.

## 9. Pannes et mort

Pannes : glace sous la dalle, anche fêlée, vis grippée à −25 °C (K-V04), bobine pleine non relevée. Réparation de fortune : de la braise en seau sous le seuil, une cale de laiton dans l'anche, le battant tenu par une chaîne. Mort : 30 h de coupure sans voisin à clé (K-E14). Si la maison est démolie, la Porte part à la refonte avec elle, à moins qu'on ne la desscelle avant, ce qui est une greffe sans tampon.

## 10. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : dormant riveté (largeur, hauteur, pas des rivets), tôle striée avec masque d'usure à deux ovales, volets, ruban sur bobines.
- [Animation](../../production/pipeline/rig-et-animation.md) : dalle qui descend de 12 mm en 6 images, curseur qui oscille puis se pose en 18 images, volets décalés de 4 images, battant en 60 images avec rebond de pêne.
- Plan idéal : au ras du sol, deux sabots se posent sur la dalle ; le point remonte du seuil au linteau où les volets s'ouvrent, avant qu'on ait vu le visiteur.
