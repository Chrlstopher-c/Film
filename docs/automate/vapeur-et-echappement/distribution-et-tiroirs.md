# Distribution et tiroirs (AUT-VAP-DISTRIB)

Sous-système : [circuit vapeur](README.md). Règles : R-M01, R-M02, R-M03, R-M05, R-M08, R-M09, R-S02.

## Fonction

La distribution fait aller et venir les deux pistons vapeur jumeaux du [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) : elle admet la vapeur sur l'un pendant qu'elle vide l'autre, puis inverse. Il n'y a ni manivelle, ni volant, ni arbre qui tourne. Le 0417 porte dans le tronc une pompe à action directe qui ne bouge que lorsqu'un membre consomme de l'huile.

Cinq questions (R-M01). Source : vapeur détendue de l'accumulateur à 8 bar effectifs (K-H02). Transformation : pression sur deux pistons liés par un balancier. Mouvement : va-et-vient à la demande. Rejet : vapeur vers le pot de détente. Entretien : glace rodée à l'atelier, culbuteur graissé à la burette à chaque octave (point 31 du [plan de graissage](../entretien-et-pannes/plan-de-graissage.md)).

## Principe et calcul

**Pourquoi pas de volant.** La charge est une pression d'huile de 80 bar (K-H01) qui ne varie pas. Quand les membres ne demandent rien, la vapeur et l'huile s'équilibrent et le piston engagé s'arrête, poussé mais immobile. Tenir une poutre à bout de bras ne coûte que les fuites.

**Pourquoi pas de détente.** Le rapport 10:1 (K-H02) ne laisse aucune marge : si l'on coupe l'admission à mi-course, la pression tombe sous la charge et le piston cale, sans élan pour finir. L'admission reste donc ouverte sur toute la course, et la vapeur sort encore sous pression, d'un coup sec.

**Contrôle avec le canon.** Travail sans détente entre 9 et 1,3 bar absolus : W = Δp × v = 7,7 × 10⁵ × 0,215 = 165 kJ/kg (v : table, local). Le canon donne 26,6 Wh pour 0,76 kg (K-E04, K-E03), soit 126 kJ/kg. Le rapport, 76 %, couvre espaces morts, condensation et frottements.

**Cadence.** À 600 W (K-E05), le débit d'huile vaut Q = P / p = 600 / 8 × 10⁶ = 75 mL/s. Un coup, la descente de 50 mm d'un piston, refoule 25 mL. À pleine force, le tronc frappe donc trois coups par seconde (un en travail courant), soit une flexion de coude (72 mL, K-H07) par seconde. La consommation est de 4,75 g/s (K-E06), soit 1,0 L/s de vapeur à 9 bar.

**Le point mort.** Un tiroir lié au balancier s'arrêterait au milieu, les deux lumières fermées, et la machine resterait bloquée. La solution est à deux étages : en bout de course, le balancier bascule un petit tiroir pilote ; la vapeur pilote lance une navette ; la navette emporte le grand tiroir d'un bord à l'autre. Le grand tiroir n'est jamais au milieu à l'arrêt.

**Effort de la navette.** Le grand tiroir (40 × 30 mm) est plaqué sur sa glace par F = 8 × 10⁵ × 0,040 × 0,030 = 960 N au plus. Avec un frottement de 0,08 (local), il faut 77 N pour le déplacer. Une navette de Ø 20 pousse 8 × 10⁵ × π × 0,010² = 251 N : marge 3,3. Son volume, 4,4 cm³ par course, coûte moins de 2 % de la vapeur d'un coup (251 mL).

**Lumières.** Une lumière d'admission de 20 × 4 = 80 mm² laisse passer 1,0 L/s à 13 m/s. La lumière d'échappement, double (160 mm²), évite de freiner le retour.

**Engrènements.** Le culbuteur attaque le pilote à travers deux secteurs dentés qui inversent le sens (R-M03) : module 2 (K-M01), denture de 36 sur le cercle entier, entraxe a = m (z1 + z2) / 2 = 2 × 72 / 2 = 72 mm (K-M02). Le compte-coups emploie le module 0,5 en deux étages 12/120 : a = 0,5 × 132 / 2 = 33 mm.

## Pièces

### AUT-VAP-DISTRIB-01 Grand tiroir en coquille

| Champ | Valeur |
|---|---|
| Fonction | Met un cylindre à l'admission et l'autre à l'échappement |
| Matière | Bronze phosphoreux (K-M07), semelle rodée |
| Cotes (mm) | 40 × 30 × 16 ; coquille creuse 24 × 14 ; course 14 ; recouvrement 2 (local) |
| Liaison | Pris sans vis dans la fourche de la navette, libre de s'appliquer sur la glace |
| Mouvement | Saute de 14 mm d'un bord à l'autre à chaque fin de course, en moins de 0,1 s |
| Usure visible | Semelle miroir, bords arrondis, stries brunes d'huile cuite |
| Son | Claquement net, la « dent » du coup |
| Défaillance | Semelle rayée : vapeur directe vers l'échappement, chuintement continu et fumée à l'arrêt |

### AUT-VAP-DISTRIB-02 Glace et boîte à vapeur

| Champ | Valeur |
|---|---|
| Fonction | Porte le tiroir et les trois lumières |
| Matière | Fer noir coulé de série III, glace rapportée en bronze ; couvercle riveté puis boulonné |
| Cotes (mm) | Boîte 110 × 70 × 45 ; deux lumières 20 × 4 ; échappement 20 × 8 |
| Liaison | Six goujons sur le bâti, entre les deux culasses, joint de cuivre recuit ; numéro au dos (R-S02) |
| Mouvement | Fixe |
| Usure visible | Suie grasse autour du couvercle, un angle refait à la brasure |
| Son | Tambourine à chaque coup |
| Défaillance | Joint soufflé : jet blanc à travers le filet de la poitrine, sifflement aigu |

### AUT-VAP-DISTRIB-03 Navette et tiroir pilote

| Champ | Valeur |
|---|---|
| Fonction | Lance le grand tiroir sans point mort |
| Matière | Navette en laiton à deux segments ; pilote en acier au creuset |
| Cotes (mm) | Navette Ø 20, course 14 ; pilote 12 × 8, course 4 ; canaux Ø 2,5 |
| Liaison | Alésage en tête de boîte, deux bouchons filetés à tête carrée (K-M05) |
| Mouvement | Coups alternés, amortis par un coussin de vapeur piégée sur les 2 derniers mm |
| Usure visible | Segments polis, dépôt blanc dans les canaux |
| Son | Petit « tchic » juste avant le claquement |
| Défaillance | Canal bouché : la navette hésite, le 0417 cale en plein geste puis repart sur un coup de poing au couvercle |

### AUT-VAP-DISTRIB-04 Biellette et culbuteur à bascule

| Champ | Valeur |
|---|---|
| Fonction | Signale au pilote que le balancier arrive en bout de course (± 22,6°) |
| Matière | Biellette en acier, deux butées à contre-écrou, ressort de bascule en lame |
| Cotes (mm) | Biellette Ø 8, prise à 30 du pivot du balancier, soit 23 de course ; butées écartées de 27 ; culbuteur 70 de long |
| Liaison | Goupillée au balancier ; culbuteur sur axe Ø 6 |
| Mouvement | Bascule de 20° ; le ressort passe le point haut et finit seul le mouvement |
| Usure visible | Deux empreintes brillantes sur le culbuteur, goupille noire de graisse |
| Son | Tic sec de la lame |
| Défaillance | Lame cassée : le pilote reste à mi-course ; on le pousse à la main par la trappe |

### AUT-VAP-DISTRIB-05 Secteurs inverseurs

| Champ | Valeur |
|---|---|
| Fonction | Retournent le sens du culbuteur avant d'attaquer la tige pilote |
| Matière | Laiton 70/30, axes en acier, paliers bronze |
| Cotes (mm) | Module 2 ; secteurs de 70° sur diamètre primitif 72 ; entraxe 72 ; largeur 6 |
| Liaison | L'un claveté au culbuteur, l'autre à la biellette du pilote |
| Mouvement | ±10°, sens opposés |
| Usure visible | Quatre dents seulement polies sur chaque secteur |
| Son | Léger choc de jeu à l'inversion |
| Défaillance | Dent cassée : un coup sur deux manque, le bras monte par à-coups |

### AUT-VAP-DISTRIB-06 Robinet de marche

| Champ | Valeur |
|---|---|
| Fonction | Dose la vapeur entre le détendeur et la boîte ; c'est l'esprit qui ouvre sa propre force |
| Matière | Boisseau conique de bronze dans un corps de laiton |
| Cotes (mm) | Passage Ø 10 ; levier 30 ; 90° du fermé à l'ouvert |
| Liaison | Sur la conduite d'arrivée ; câble venu de la tête ([tuyauterie du cou](tuyauterie-du-cou.md)), ressort de fermeture |
| Mouvement | Suit les cames de geste (K-C05) |
| Usure visible | Levier luisant, secteur gradué en quarts au burin |
| Son | Grincement bref, puis montée du souffle |
| Défaillance | Câble rompu : le ressort ferme, l'esprit veille dans un corps sans force |

### AUT-VAP-DISTRIB-07 Compte-coups plombé

| Champ | Valeur |
|---|---|
| Fonction | Permet à la Fonderie de vérifier le travail fourni |
| Matière | Boîtier laiton, cadran émaillé, rochet en acier, roues en laiton |
| Cotes (mm) | Rochet 100 dents ; deux étages 12/120, module 0,5 ; boîtier Ø 80 |
| Liaison | Cliquet poussé par le culbuteur ; capot fermé par un plomb |
| Mouvement | Une dent par coup ; aiguilles à 100, 1 000 et 10 000 coups par tour |
| Usure visible | Émail jauni, plomb remplacé de nombreuses fois |
| Son | Cliquet minuscule sous le claquement |
| Défaillance | Cliquet usé : des coups non comptés, que l'huissier facture au forfait |

Les 4,3 charges consacrées au travail chaque jour ([bilan](../energie-embarquee/README.md)), à 480 coups la charge (0,76 kg, K-E03, à 1,6 g le coup), font environ 2 060 coups : la grande aiguille fait un tour en 4,8 jours.

## Montage dans l'ordre

1. Roder la semelle (DISTRIB-01) sur la glace à la poudre de brique fine, en huit, puis laver à l'huile.
2. Poser la boîte (DISTRIB-02) sur le cylindre, joint neuf, goujons serrés en croix.
3. Glisser la navette et le pilote (DISTRIB-03), boucher, vérifier qu'ils tombent sous leur poids.
4. Goupiller la biellette, monter culbuteur et secteurs (DISTRIB-04, 05) avec 0,1 mm de jeu de denture.
5. Régler les butées : le ressort doit basculer 1 mm avant la fin de course.
6. Raccorder le robinet (DISTRIB-06), armer le compte-coups (DISTRIB-07), essayer à l'air comprimé, plomber.

## Pannes et réparation de fortune

Une navette collée se décolle au maillet de cuivre sur le bouchon. Une lame de bascule cassée se remplace par une lame de scie détrempée puis retrempée bleu. Une glace rayée se rode sur place en déposant le couvercle, au prix d'une nuit sans force. Une goupille de biellette perdue se remplace par un rivet de fer maté à froid.

## Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) de denture pour DISTRIB-05 et 07, de goujons et rivets pour la boîte (R-P04). Couvercle démontable avec tiroir et navette modélisés dedans. Animation : biellette ±11,5 mm, culbuteur ±10° avec accélération brutale au passage du ressort, tiroir 14 mm en deux images, compte-coups en pas francs. Ne jamais animer un mouvement sinusoïdal : sans volant, les pistons partent, courent et s'arrêtent net.

## Un détail qui raconte

La butée gauche est de série III, plus courte de 0,5 mm que la droite. Le coup de retour part un rien tard : « clac, clac-clac ». Aucun ajusteur ne l'a corrigé, parce que personne ne l'a payé. Les autres chauffeurs reconnaissent Anselme à ce boitement, dans le brouillard, avant de voir sa lampe.
