# ENE-ELEC-DYN Dynamos de district

Sous-système : [réseau électrique](README.md). Constantes : K-N06, K-N07, K-N09, K-C05, K-M01, K-M02, K-M04, K-V04. Règles : R-M01, R-M02, R-M04, R-M09, R-M10, R-B05.

## Fonction

La salle des machines change de la vapeur en courant, à moins de 250 m de ceux qui s'en servent. Elle occupe une cave de brique voûtée de 18 × 9 m (local), sous la chaussée, avec trois groupes de 250 kW : deux tournent, le troisième attend, balais levés. Le quota de vapeur du district est celui de deux groupes ; les trois ne tournent jamais ensemble.

Cinq questions (R-M01). Source : Veine à 10 bar (K-N06). Transformation : détente dans deux cylindres, puis fil de cuivre tournant devant des aimants. Mouvement : deux pistons, un induit, un régulateur à boules. Rejet : chaleur au pavé, bruit, poussière de charbon des balais. Entretien : un tableautier, un balayeur de collecteur, un graisseur par salle.

## Principe et calcul

**Vapeur.** De 10 bar à 0,2 bar, la détente idéale libère 610 kJ par kilogramme (local). Moteur 0,70, transmission 0,94, dynamo 0,90, soit 0,59 au total : 3 600 / (610 × 0,59) = 10 kg par kWh. Les 172 salles à 500 kW tirent ainsi 860 t/h (K-N09). Un groupe avale 0,69 kg/s par une conduite de 90 mm.

**Condenseur.** Dehors il fait −9 °C (K-V04) : l'échappement se condense à 60 °C dans des serpentins sous le pavé. Chaque groupe y laisse 1,46 MW, une salle 2,9 MW. À 300 W/m² (local), il faut 9 700 m² de rue pour les absorber, un vingtième du district.

**Induit.** E = Z × Φ × n : 480 conducteurs, 0,104 Wb par pôle, 2,5 tours/s donnent 125 V à vide, ramenés à 115 V en charge. À 250 kW, 2 170 A sortent par le collecteur, et l'arbre porte 17,7 kN·m.

## Pièces

### ENE-ELEC-DYN-01 Moteur compound à manivelles croisées

| Champ | Valeur |
|---|---|
| Fonction | Détendre la vapeur en deux étages et tourner à vitesse constante |
| Matière | Cylindres de fonte chemisés de laiton, bielles d'acier au creuset, coussinets de bronze (K-M07) |
| Cotes (mm) | Cylindre haute pression Ø 320, basse pression Ø 720, course 500, arbre Ø 160 |
| Liaison | Deux bâtis boulonnés sur un massif de brique, l'induit claveté entre les manivelles calées à 90° |
| Mouvement | 150 tr/min ; boules du régulateur à 450 tr/min par roue de 90 dents et pignon de 30, module 4, a = 240 (K-M02) |
| Usure visible | Glissières miroir, coulures brunes sous les presse-étoupes |
| Son | Quatre soupirs inégaux par tour |
| Défaillance | Régulateur grippé : le moteur s'emballe, la soupape d'arrêt tombe sur son contrepoids |

### ENE-ELEC-DYN-02 Induit à tambour

| Champ | Valeur |
|---|---|
| Fonction | Produire le courant et servir de volant |
| Matière | Tôles d'acier empilées, barres de cuivre isolées au mica, frettes de fil d'acier |
| Cotes (mm) | Ø 1 800, longueur 350, 480 conducteurs |
| Liaison | Croisillon de fonte claveté sur l'arbre |
| Mouvement | 150 tr/min ; 9,4 m/s au collecteur |
| Usure visible | Vernis bruni sur les barres les plus chaudes |
| Son | Ronflement à 30 Hz qui fait vibrer les vitres du soupirail |
| Défaillance | Frette rompue : une barre se soulève et fauche l'entrefer, gerbe blanche, salle évacuée |

### ENE-ELEC-DYN-03 Collecteur et couronne de balais

| Champ | Valeur |
|---|---|
| Fonction | Recueillir le courant en sens unique |
| Matière | 240 lames de cuivre, cloisons de mica, balais de charbon pressé, porte-balais de laiton à ressort |
| Cotes (mm) | Ø 1 200 ; lame au pas de 15,7 ; 12 rangées de 4 balais de 40 × 25 |
| Liaison | Sur l'arbre ; couronne réglable par une crémaillère, à fleur de la passerelle |
| Mouvement | La couronne se décale de quelques degrés quand la charge monte |
| Usure visible | Patine chocolat sur le cuivre, poudre noire en tas sous les porte-balais |
| Son | Sifflement aigu à 600 lames par seconde, crépitement si un balai saute |
| Défaillance | Mica qui dépasse : étincelles en anneau, cuivre piqué, arrêt pour repolir à la pierre ponce |

Les balais chutent 2 V sous 2 170 A : 4,3 kW chauffent le collecteur en permanence. Entre deux lames voisines il n'y a que 5,8 V, et pourtant tout outil posé en travers de deux rangées fond. La plaque de la passerelle dit : « Une main dans le dos. »

Le balayeur de collecteur applique la consigne à la lettre. C'est un gabarit à deux bras qui en dépose un au râtelier de l'entrée avant de monter. Il ne garde que le gauche, l'avant-bras gainé de porcelaine, et se tient sur un tabouret à pieds d'isolateur. Celui de la salle 44 s'appelle Sillon : un arc lui a creusé l'émail du poignet au coude. Ses canaux (R-B05) : volets d'évent, cadence du tabouret qu'il traîne, position du bras unique.

### ENE-ELEC-DYN-04 Inducteurs et rhéostat de champ

| Champ | Valeur |
|---|---|
| Fonction | Créer le champ et régler la tension |
| Matière | Carcasse de fonte, 12 pôles bobinés de fil de cuivre guipé d'amiante, résistances de maillechort sur porcelaine |
| Cotes (mm) | Carcasse Ø 2 600 ; rhéostat 600 × 900 ; volant à main par roue de 96 dents et pignon de 16, module 2, a = 112 |
| Liaison | Carcasse sur le massif ; rhéostat en dérivation, derrière le tableau |
| Mouvement | Frotteur sur 40 plots |
| Usure visible | Plots du milieu noircis, les extrêmes neufs |
| Son | Petit claquement à chaque plot |
| Défaillance | Fil de champ coupé : la tension tombe, les coupe-lignes des 452 postes lâchent ensemble |

Le champ consomme 1,5 % de la sortie, 3,8 kW (local). Au démarrage, seul le fer des pôles garde un reste d'aimantation qui amorce la machine. Une dynamo restée froide trop longtemps se réveille avec une caisse (K-E10) branchée quelques secondes sur ses pôles.

### ENE-ELEC-DYN-05 Cercle démagnétiseur

| Champ | Valeur |
|---|---|
| Fonction | Rendre à un régulateur sa marche juste |
| Matière | Bobine de cuivre émaillé sur cerceau de laiton, tambour inverseur à lames, chariot sur rails |
| Cotes (mm) | Ouverture Ø 600, 200 tours, 5 A ; chariot sur 1 500 de course |
| Liaison | Scellé près de l'escalier de sortie |
| Mouvement | Le tambour renverse le courant 15 fois par seconde pendant que le chariot éloigne la tête, lentement |
| Usure visible | Siège poli, repère de fin de course usé à la craie |
| Son | Bourdonnement saccadé qui faiblit avec la distance |
| Défaillance | Chariot tiré trop vite : on sort plus aimanté qu'en entrant |

Les pôles laissent fuir un champ qui colle les spires du spiral d'acier : le balancier à 2,5 Hz (K-C05) prend de l'avance, parfois plusieurs minutes par heure (local). L'Ouvré parle vite, s'impatiente, mange ses pauses. Le moteur tourne à 2,5 tours par seconde : un travailleur de salle compare son propre tic-tac au coup des pistons et, quand les deux se séparent, va s'asseoir au cercle. Tous portent en service une calotte de fer doux percée d'un jour devant le hublot, qui détourne une partie du champ.

### ENE-ELEC-DYN-06 Borne de district

| Champ | Valeur |
|---|---|
| Fonction | Prêter du courant à un câble traîné et le compter |
| Matière | Fût de fonte, mâchoires de cuivre, fusible sous porte de laiton, compteur à zinc |
| Cotes (mm) | Hauteur 1 100 ; broches Ø 20, entraxe 90 ; fusible de 80 A |
| Liaison | En bout de départ, scellée au trottoir |
| Mouvement | Un levier verrouille les broches et ne se lève que courant coupé |
| Usure visible | Peinture écaillée, mâchoires bleuies |
| Son | Claquement du levier, puis le moteur au loin qui s'alourdit |
| Défaillance | Broche mal serrée : elle chauffe et soude la fiche dans la borne |

Le [fouisseur de cendre](../../bestiaire/rampants/fouisseur-de-cendre.md) y prend 50 A pour ses 5,5 kW.

## Montage dans l'ordre

1. Maçonner le massif, sceller les bâtis, aligner les paliers au fil.
2. Caler l'induit et la carcasse, régler l'entrefer à 6 mm sur les 12 pôles.
3. Monter moteur, bielles, régulateur ; tourner à froid à la barre.
4. Raccorder Veine, condenseur, retour d'eau, chaque conduite avec sa vanne (R-M08), soupape et purge (R-M10).
5. Roder les balais à la toile abrasive sur le collecteur.
6. Coupler : monter au rhéostat jusqu'à ce que la lampe-témoin, branchée entre la machine et la barre, s'éteigne, puis fermer.

## Pannes et réparation de fortune

- **Couplage raté.** La lampe encore allumée et le couteau fermé : la machine la plus forte entraîne l'autre comme un moteur, le fusible saute.
- **Balais épuisés.** Retaillés dans un crayon d'arc jeté, qui use le cuivre deux fois plus vite.
- **Veine coupée par le [vannier](../reseau-vapeur/vannes.md).** La salle se tait en quelques tours ; les postes vivent sur leurs caisses.

## Pour la 3D

- Générateurs : engrenages, rivets, tuyauterie (R-P04), barres de cuivre par balayage.
- Niveau de détail : collecteur et balais modélisés lame par lame ; induit flou en rotation au-delà de 3 m.
- Animation : un angle unique pour arbre, bielles et induit, 2,5 tours/s ; boules du régulateur au rapport 3 ; étincelles aux balais seulement quand la charge monte.
- Son : [bibliothèque de cycles](../../image-et-son/son-et-mouvement/bibliotheque-de-cycles-mecaniques.md).

## Un détail qui raconte

Le tableautier de la salle 44 répond à toute question par la tension du moment. « Quinze », dit-il quand on lui demande l'heure, le temps qu'il fait ou des nouvelles d'un voisin. Les autres l'appellent Quinze. Le jour où il a répondu « neuf », trois rues ont compris avant que les lampes ne baissent.
