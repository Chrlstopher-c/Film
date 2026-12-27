# AUT-NRJ-MULT Multiplicateur vapeur/huile

Sous-système : [énergie embarquée](README.md). Constantes : K-E03, K-E04, K-H01 à K-H09, K-C02, K-M06, K-M07. Règles : R-M01, R-M05, R-M08, R-M09, R-M10.

## 2. Fonction

Changer de la vapeur à 8 bar en huile à 80 bar (K-H01, K-H02) sans que la vapeur quitte le tronc (R-M05). La forme est celle d'une petite pompe de puits doublée, couchée en travers de la poitrine : deux cylindres l'un au-dessus de l'autre, axes en travers du corps, vapeur par le côté droit, chacun poussant vers la gauche un plongeur mince dans un fourreau d'huile. Entre les deux étages, à l'air libre, un balancier les lie : quand l'un travaille, il relève l'autre. Un seul tiroir sert les deux. Ni volant, ni bielle, ni engrenage, ni régulateur de vitesse.

## 3. Principe et calcul

**Rapport.** La vapeur agit sur toute la face haute du piston, l'huile résiste sur la section du plongeur. P_vapeur × S_piston = P_huile × S_plongeur, donc S_piston / S_plongeur = 10.

**Diamètres (local).** Piston D = 80 mm. Plongeur d = 80 / √10 = 25,3 mm. Sections 5 027 et 503 mm². Efforts : 0,8 MPa × 5 027 = 4,02 kN ; 8 MPa × 503 = 4,02 kN. La face basse du piston est à l'air libre et la tige, c'est le plongeur lui-même : rien ne rogne la section de vapeur.

**Débit.** Course 50 mm : 25,1 mL d'huile par coup, 251 mL de vapeur admise. Une flexion de coude demande 72 mL (K-H07), soit 2,9 coups ; en 1 s (K-H06), trois coups par seconde à pleine force, 1,5 aller-retour du balancier ; en travail courant, un coup par seconde. Puissance : 8 MPa × 75 mL/s = 600 W (K-E05).

**Vapeur.** La force d'huile doit être constante sur toute la course : on admet à pleine pression jusqu'en bas, sans détente. Volume balayé par flexion : 0,72 L à 4,66 kg/m³, soit 3,35 g. Travail utile 576 J. La consommation réelle se déduit de K-E03 et K-E04 : 95,7 kJ pour 0,763 kg, donc 125 J/g, soit 4,6 g par flexion. L'écart de 27 % est mangé par les espaces morts, la condensation sur parois froides, les fuites et le frottement. Tenir 80 bar demande au moins 9 bar dans la cuve : une charge donne environ 80 flexions à pleine pression, les 77 s de K-E06.

**Ce que l'absence de détente entraîne.** À chaque inversion, un cylindre encore à 9 bar s'ouvre d'un coup sur l'échappement. D'où la bouffée, et d'où la [dynamo](dynamo-d-echappement.md) posée sur son passage.

**Autorégulation.** Aucun organe ne règle la cadence. Membres au repos, la pression d'huile équilibre la vapeur et la pompe cale, en plein coup s'il le faut : elle ne consomme plus. Membres en mouvement, l'huile part, le piston descend. Tenir 100 kg immobile (K-H05) ne coûte pas de vapeur, seulement les fuites et la chaleur de la cuve.

**Balancier.** Bras de 65 mm, débattement ± 22,6°. Il ne transmet pas l'effort de pompage, qui passe droit du piston au plongeur : il ne porte que le retour, environ 150 N de contre-pression à 1,3 bar plus les frottements. D'où sa finesse.

**Masse.** 1,4 L d'huile (K-H09) pèsent 1,2 kg, la mécanique 4,8 kg (local) : 6 kg (K-C02). Encombrement 230 × 280 × 110 mm (local), les 280 mm suivant l'axe du [porte-multiplicateur](../ossature/cage-et-berceau-dorsal.md) (Ø 240 × 420), en travers de la poitrine, devant le haut de la colonne.

## 4. Pièces

### AUT-NRJ-MULT-01 Cylindres vapeur jumeaux

| Champ | Valeur |
|---|---|
| Fonction | Recevoir la vapeur, guider les pistons |
| Matière | Acier alésé, culasses de laiton, chemises de laine de laitier sous lattes de laiton |
| Cotes (mm) | Alésage 80 ; hauteur 100 ; paroi 3 ; entraxe 130 |
| Liaison | Culasses boulonnées à six vis ; bâti commun serré dans le porte-multiplicateur |
| Mouvement | Fixes ; vibrent à la cadence |
| Usure visible | Laiton bruni en haut, gouttes d'eau à la base, une latte remplacée en fer |
| Son | Choc mat à chaque admission |
| Défaillance | Joint de culasse soufflé : panache à travers le filet de la poitrine |

### AUT-NRJ-MULT-02 Pistons vapeur

| Champ | Valeur |
|---|---|
| Fonction | Transmettre 4 kN au plongeur |
| Matière | Fer coulé, deux segments de bronze phosphoreux (K-M07) |
| Cotes (mm) | Ø 80 × 22 ; segments 4 ; course 50 |
| Liaison | Plongeur vissé au centre et goupillé ; face basse ouverte à l'air |
| Mouvement | Translation alternée, en opposition |
| Usure visible | Alésage en miroir, visible par le dessous ouvert, liseré d'eau grasse |
| Son | Chuintement gras au retour |
| Défaillance | Segment usé : buée continue sous le piston, réserve qui fond en tenant une charge |

### AUT-NRJ-MULT-03 Plongeurs et presse-tresses

| Champ | Valeur |
|---|---|
| Fonction | Mettre l'huile à 80 bar et l'empêcher de sortir |
| Matière | Acier au creuset rectifié ; tresse d'amiante graphitée, fouloir de bronze |
| Cotes (mm) | Plongeur Ø 25,3 × 150 ; fourreau Ø extérieur 36 ; 4 tours de tresse de section 5 |
| Liaison | Fouloir serré par deux écrous à créneaux, goupillés |
| Mouvement | Course 50 |
| Usure visible | Anneau d'huile brune laissé à chaque course, gouttière de tôle dessous |
| Son | Succion brève au retour |
| Défaillance | Tresse usée : suintement puis jet fin, traînée brune jusqu'aux sabots |

### AUT-NRJ-MULT-04 Balancier de couplage

| Champ | Valeur |
|---|---|
| Fonction | Relever le plongeur au repos pendant que l'autre travaille |
| Matière | Plat d'acier, coulisseaux et palier de bronze phosphoreux, pivot à graisseur |
| Cotes (mm) | 160 × 20 × 8 ; bras 65 ; pivot Ø 14 |
| Liaison | Pivot sur le bâti ; extrémités fendues coiffant une traverse de chaque plongeur |
| Mouvement | Bascule ± 22,6°, jusqu'à 1,5 Hz |
| Usure visible | Acier clair au milieu d'un dos noir, bavure de graisse au pivot |
| Son | « Toc » aux butées garnies de laiton, deux timbres inégaux |
| Défaillance | Pivot à sec : couinement qui suit la cadence, entendu avant d'être vu |

### AUT-NRJ-MULT-05 Tiroir unique à déclic

| Champ | Valeur |
|---|---|
| Fonction | Admettre d'un côté pendant que l'autre s'échappe |
| Matière | Coquille de bronze sur glace, navette et pilote, culbuteur à lame d'acier ([distribution et tiroirs](../vapeur-et-echappement/distribution-et-tiroirs.md)) |
| Cotes (mm) | Tiroir 40 × 30, course 14 ; deux lumières 20 × 4, échappement 20 × 8 |
| Liaison | Entre les deux culasses ; culbuteur armé par la biellette du balancier |
| Mouvement | La lame passe le point haut en bout de course, bascule le pilote, la navette jette le grand tiroir : jamais de point mort |
| Usure visible | Culbuteur poli sur deux faces, couvercle souvent rouvert |
| Son | Détente sèche suivie de la bouffée |
| Défaillance | Lame cassée : le pilote reste à mi-course, la pompe cale en plein geste |

### AUT-NRJ-MULT-06 Clapets à bille

| Champ | Valeur |
|---|---|
| Fonction | Aspirer à la bâche, refouler vers les membres |
| Matière | Billes d'acier trempé, sièges de bronze, ressorts de bronze phosphoreux |
| Cotes (mm) | Quatre billes Ø 9 ; sièges Ø 7 ; levée 2 |
| Liaison | Deux par fourreau, sous bouchons à tête carrée (K-M05) |
| Mouvement | Levée à chaque coup |
| Usure visible | Bouchons aux arêtes arrondies par la clé |
| Son | Cliquetis fin sous le coup principal |
| Défaillance | Limaille sur un siège : un côté pompe à vide, le balancier devient boiteux |

### AUT-NRJ-MULT-07 Bâche et tamis

| Champ | Valeur |
|---|---|
| Fonction | Reprendre l'huile de retour, compenser les tiges des vérins, retenir la limaille |
| Matière | Tôle d'acier, tamis de toile de laiton, niveau à tube de verre |
| Cotes (mm) | 220 × 90 × 50, contenance 0,5 L ; maille 0,1 |
| Liaison | Sous les fourreaux, évent à chicane |
| Mouvement | Niveau qui monte et descend avec les gestes |
| Usure visible | Verre culotté brun, traits de niveau gravés à la main |
| Son | Glouglou au repliement d'un membre |
| Défaillance | Niveau bas : air dans l'huile, geste spongieux et claquant |

### AUT-NRJ-MULT-08 Soupape, manomètre et purge d'huile

| Champ | Valeur |
|---|---|
| Fonction | Limiter la pression, la montrer, évacuer l'air (R-M10) |
| Matière | Corps de bronze, bille d'acier, cadran émaillé |
| Cotes (mm) | Soupape tarée à 95 bar, siège Ø 4, ressort 120 N ; cadran Ø 30, 0 à 120 bar ; vis de purge au point haut |
| Liaison | Sur le collecteur de refoulement, retour direct à la bâche |
| Mouvement | Aiguille qui bat à chaque coup |
| Usure visible | Verre gras, repère rouge repeint |
| Son | Sifflement étranglé à 95 bar, quand un membre force en butée |
| Défaillance | Aiguille faussée : on force sans le savoir jusqu'à rompre un flexible |

### AUT-NRJ-MULT-09 Purgeurs de cylindre

| Champ | Valeur |
|---|---|
| Fonction | Chasser l'eau condensée au démarrage à froid |
| Matière | Robinets à boisseau de bronze |
| Cotes (mm) | Passage Ø 3, un par culasse et un sur la glace |
| Liaison | Tringle commune et tube vers les [soupapes et purges](../vapeur-et-echappement/soupapes-et-purges.md) |
| Mouvement | Ouverts à la main aux premiers coups, fermés dès que la vapeur sort sèche |
| Usure visible | Deux traînées de tartre sur le capot inférieur |
| Son | Crachats puis claquement |
| Défaillance | Bouché ou oublié fermé : coup d'eau, culasse fendue |

## 5. Montage dans l'ordre

1. Fixer le bâti, aligner fourreaux et cylindres à la tige étalon.
2. Entrer plongeurs par les tresses, visser les pistons, poser les culasses.
3. Poser le balancier, régler les butées pour 50 mm de course.
4. Monter tiroir et déclic ; vérifier à la main qu'aucune position ne reste morte.
5. Visser clapets, bâche, soupape ; remplir et purger aux flexibles ([conduites](../bras/flexibles-et-conduites.md)).
6. Admettre la vapeur à 3 bar, purgeurs ouverts, puis monter.

## 6. Pannes et réparation de fortune

- **Un côté mort.** Fermer son clapet de refoulement : une seule pompe, gestes deux fois plus lents, par saccades.
- **Tresse qui fuit.** Un quart de tour aux écrous, alternés.
- **Déclic cassé.** Un voisin pousse le pilote par la trappe à chaque coup ; on rentre ainsi, lentement, sans rien porter.
- **Huile blanche.** Eau dans la bâche : vidanger et refaire la tresse.

## 7. Pour la 3D

- Générateurs : tubes, écrous, ressorts, rivets paramétriques (R-P04).
- Niveau de détail : culbuteur et presse-tresses à 10 cm ; grille et balancier à 1 m.
- Animation : un seul paramètre de débit pilote pistons (± 25 mm), balancier (± 22,6°), tiroir (saut de 14 mm en 0,03 s en fin de course), bouffée et aiguille. À débit nul, tout s'arrête où il est.

## 8. Un détail qui raconte

Le balancier porte une bague de laiton rapportée, gravée d'un matricule qui n'est pas celui du 0417. Elle ne sert à rien mécaniquement, sauf à équilibrer un côté qui frappait plus fort. Quelqu'un l'a ajustée de ses propres outils, à l'oreille, pour qu'il n'ait plus à s'entendre boiter la nuit.
