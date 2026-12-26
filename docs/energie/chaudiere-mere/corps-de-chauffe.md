# ENE-CHAU-CORPS : Corps de chauffe

Sous-système : [Chaudière-mère](README.md). Constantes : K-N01, K-N04, K-M06, K-M07, K-T01. Règles : R-M01, R-M08, R-M09, R-M10, R-V03.

## Fonction
Faire passer la chaleur du feu dans l'eau : 23,7 MW et 32,1 t de vapeur à l'heure par chaudière, à 16 bar et 201 °C.

## Principe et calculs
Chaque chaudière est **multitubulaire à tubes d'eau** : l'eau est dans les tubes, le feu autour. Deux ballons en haut, un faisceau incliné de 15° entre un collecteur avant haut et un collecteur arrière bas. L'eau chauffée dans les tubes monte vers l'avant, lâche sa vapeur au ballon, redescend à l'arrière. Aucune pompe ne fait ce tour : la différence de densité suffit. Une grande cuve à tubes de fumée de même débit porterait des tonnes d'eau en plus dans une seule enveloppe, et sa rupture raserait la nef.

| Grandeur | Calcul | Résultat |
|---|---|---|
| Surface d'un faisceau | 32 files × 19 rangs = 608 tubes × π × 0,102 × 5,5 | 1 072 m² |
| Production | 1 800 t/h (K-N01) ÷ 56 | 32,1 t/h, 30 kg/m²/h |
| Flux moyen | 20,6 MW au faisceau (local) ÷ 1 072 m² | 19 kW/m² |
| Économiseur | 19 kg/s de gaz × 1,07 × 150 K = 3,1 MW sur 8,9 kg/s d'eau | 34 vers 115 °C |
| Tôle de ballon | e = p D / (2 σ η) : 1,5 MPa × 1 600 / (2 × 80 MPa × 0,67) | 22,5, retenu 24 mm |
| Réserve d'eau chaude | 56 × 35 m³ à 0,865 t/m³ | 1 700 t |

**Trois minutes.** Si tous les feux mouraient, la détente de ces 1 700 t de 16 à 10 bar (Veine, K-N06) donnerait 81 t de vapeur (4,7 % de la masse). La ville en boit 30 à la minute. Il reste **2 min 40** au-dessus de la pression des Veines, moins de 7 minutes jusqu'à 4 bar, le Capillaire. Les chauffeurs de 91 le savaient : ils n'ont pas éteint.

## Pièces

### ENE-CHAU-CORPS-01 Ballon
| Champ | Valeur |
|---|---|
| Fonction | Séparer l'eau de la vapeur, garder la réserve |
| Matière | Acier doux en viroles, double couvre-joint, fonds emboutis |
| Cotes (mm) | Ø 1 600 × 6 000, tôle 24 ; rivets Ø 20 au pas de 60 (K-M06), environ 1 070 |
| Liaison | Deux par chaudière, pendus à la charpente par étriers : jamais posés sur la brique |
| Mouvement | S'allonge d'environ 14 mm à la chauffe, libre dans ses étriers |
| Usure visible | Larmes rouille sous les rivets qui ont sué, matage frais autour |
| Son | Bouillonnement sourd ; tintement d'un rivet qui travaille |
| Défaillance | Rivet lâche : un cheveu de vapeur invisible qui coupe une tringle |

On y entre par un trou de visite ovale de 400 × 300. Seul l'[inspecteur de chaudière](../../bestiaire/rampants/inspecteur-de-chaudiere.md) y sonne chaque rivet, en 36 minutes.

### ENE-CHAU-CORPS-02 Faisceau de tubes
| Champ | Valeur |
|---|---|
| Fonction | Offrir au feu la plus grande surface avec peu d'eau |
| Matière | Acier étiré, bouts mandrinés |
| Cotes (mm) | Ø 102 × 4, long 5 500, pas 150 ; pente 15° |
| Liaison | Mandrinés dans les plaques des collecteurs, sans soudure ni filet |
| Mouvement | Dilatation d'environ 13 mm vers l'arrière, libre |
| Usure visible | Suie en croûte à l'arrière des rangs, cloques sur les rangs du bas |
| Son | Grésillement quand le ramoneur à vapeur passe |
| Défaillance | Tartre : la tôle chauffe, gonfle et crève dans le foyer |

Le tartre est le seul ennemi qui compte. Sous 80 kW/m² au plus près du feu, 1 mm de dépôt ajoute 53 K au métal ; 3 mm en ajoutent 160 et le tube ramollit. L'[eau adoucie](../charbon-eau-cendres/eau-et-adoucissement.md) retarde, la neuvième chaudière répare.

### ENE-CHAU-CORPS-03 Collecteurs et tampons de visite
| Champ | Valeur |
|---|---|
| Fonction | Réunir les tubes et permettre de brosser chacun d'eux |
| Matière | Caissons d'acier forgé, tampons de fer à joint d'amiante et crabot |
| Cotes (mm) | 32 caissons sinueux de 120 de large ; 608 tampons Ø 120 par face |
| Liaison | Tirants vers les ballons par tubulures de Ø 100 ; un tampon, une barrette, un boulon |
| Mouvement | Aucun en service ; à l'arrêt, les tampons sortent un à un |
| Usure visible | Façade criblée de disques, numéros frappés, coulures blanches de calcaire |
| Son | Clé sur tête carrée (K-M05), puis choc du tampon posé à terre |
| Défaillance | Joint mâché : fuite en lame, qui creuse le métal |

Détartrer une chaudière, c'est 1 216 tampons à ôter et à remettre dans le même ordre, parce que chacun s'est fait à son siège.

### ENE-CHAU-CORPS-04 Soupapes et manomètre
| Champ | Valeur |
|---|---|
| Fonction | Empêcher la pression de dépasser ce que le ballon supporte (R-M10) |
| Matière | Clapet de bronze, levier et contrepoids de fonte, cadran émaillé |
| Cotes (mm) | Deux soupapes Ø 80, tarées à 16,5 et 17 bar (local) ; cadran Ø 600, 0 à 25 bar |
| Liaison | Brides sur le dôme de chaque chaudière ; échappement par la toiture |
| Mouvement | Le levier frémit, puis se lève d'un coup |
| Usure visible | Siège rodé clair, plomb de tarage sur le contrepoids |
| Son | Un chant aigu qu'on entend jusqu'aux Arcades |
| Défaillance | Levier calé par un fil de fer pour ne plus perdre de vapeur : le délit le plus puni de la nef |

Une soupape Ø 80 débite environ 37 t/h à 17,6 bar (formule de Napier, coefficient 0,8, local) : chacune passe à elle seule toute la production. La Fonderie compte chaque cri et l'impute à la pointe de l'équipe.

### ENE-CHAU-CORPS-05 Niveaux, bouchon fusible et pompe alimentaire
| Champ | Valeur |
|---|---|
| Fonction | Ne jamais laisser les tubes sans eau |
| Matière | Deux tubes de verre armé, bouchon de plomb étain, pompe à vapeur à deux cylindres |
| Cotes (mm) | Verre Ø 25 × 400 ; bouchon Ø 40 ; pompe de nef : 260 t/h, 115 kW hydrauliques |
| Liaison | Niveaux à la façade avec robinets d'épreuve ; bouchon au fond du ballon ; deux pompes par nef, une en secours |
| Mouvement | Colonne d'eau qui danse ; pistons en alternance, 20 coups par minute |
| Usure visible | Verre voilé de calcaire, traits à la craie au niveau normal |
| Son | Le battement double des pompes, qu'on remarque quand il manque |
| Défaillance | Robinet de niveau bouché : le verre montre de l'eau qui n'y est plus |

L'explosion de la grille de l'an 11, 212 morts, vient d'un niveau faux. Depuis, deux verres et trois robinets.

### ENE-CHAU-CORPS-06 Économiseur à grattoirs
| Champ | Valeur |
|---|---|
| Fonction | Chauffer l'eau d'alimentation avec les fumées perdues |
| Matière | Tubes de fonte verticaux, colliers grattoirs, chaînes et poulies |
| Cotes (mm) | 560 tubes Ø 115 × 3 000, soit 600 m² (local) ; grattoirs à 10 mm/s |
| Liaison | Dans le carneau derrière la chaudière ; chaînes renvoyées sur un arbre au plafond |
| Mouvement | La moitié des grattoirs monte quand l'autre descend : les poids s'équilibrent |
| Usure visible | Tubes polis en bandes, tas de suie au pied |
| Son | Raclement lent, cliquet d'inversion toutes les cinq minutes |
| Défaillance | Chaîne sortie de gorge : la suie s'accumule, le tirage faiblit |

### ENE-CHAU-CORPS-07 Vanne de prise et clapet de retenue
| Champ | Valeur |
|---|---|
| Fonction | Isoler la chaudière et interdire à la nef de la remplir en retour |
| Matière | Corps de fonte d'acier, clapet de bronze, volant à rayons |
| Cotes (mm) | Ø 250 vers le collecteur de nef ; vitesse 22 m/s |
| Liaison | Entre ballon et collecteur, à 12 m de haut, desservie par passerelle |
| Mouvement | Le clapet se ferme seul si un tube crève |
| Usure visible | Volant entouré d'une chaîne à plaque pendant les visites |
| Son | Un coup de bélier quand le clapet retombe |
| Défaillance | Clapet grippé : toute la batterie souffle dans la chaudière qui a crevé |

## Montage dans l'ordre
Charpente, ballons pendus, collecteurs, tubes mandrinés un par un, épreuve à froid à 24 bar (local), brique, calorifuge de laine de laitier, robinetterie, plombs de soupape, puis la chauffe lente à 1 bar par heure (local).

## Pannes et réparation de fortune
Un tube crevé : on éteint, on attend, on bouche ses deux bouts avec des tampons coniques et une tige traversante. La chaudière repart avec 607 tubes. Certaines en portent quarante ; la façade les signale par des ronds de minium. Un rivet qui sue : on le mate à froid ; à chaud, on colle un emplâtre de limaille et on le note. Une chaudière refroidie mettrait des jours à rendre sa chaleur : on la vidange après 48 heures (local), et l'inspecteur entre dans une cuve encore à 80 °C.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de rivets (rangées de couvre-joint exactes), tubes en réseau, tampons instanciés, chaînes. Ballons en géométrie détaillée à moins de 15 m. Animation : grattoirs 10 mm/s en opposition, levier de soupape à 4 Hz quand elle crache, colonne de niveau ±15 mm, pompes à 0,33 Hz. Vapeur seulement aux purges, soupapes et fuites (R-V04).

## Un détail qui raconte
Sur le ballon II-4, un rivet porte une croix à la craie, renouvelée après chaque visite, jamais remplacé. Il sonne juste. L'inspecteur le frappe deux fois quand même.
