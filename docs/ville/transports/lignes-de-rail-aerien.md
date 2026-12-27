# VIL-TRANS-RAIL Les lignes de rail aérien

## 1. Fonction

Quatre lignes, 11 km et 30 gares (local), filent entre les pignons des [Presses](../strates/presses.md) à 38 m du sol, au-dessus du plancher qui couvre l'[Étage de Cendre](../strates/etage-de-cendre.md) à 25 m. Elles transportent les relèves et les pièces brutes d'un atelier à l'autre sans prendre un mètre de chaussée. La traction est assurée par des [Bouillottes](../../bestiaire/rouleurs/locomotives-sans-foyer.md) : sans foyer, elles ne laissent tomber aucune braise sur les alcôves et boivent leur vapeur aux trompes des terminus. La Fonderie a bâti ces lignes pour raccourcir le trajet de ses endettés, qui arrivent au poste moins froids et travaillent plus tôt. Les perdants logent dessous : ombre, huile qui goutte, roulement de nuit. Plus haut, le [Pont Haut](../chantiers/chantier-du-pont-haut.md) portera le charbon à 62 m sur les mêmes travées.

## 2. Principe : la gare sur une bosse

Une rame type pèse 46,6 t (local) : la Bouillotte de 19 t, deux voitures de 8 t et 80 passagers de 145 kg. Freiner à chaque gare jetterait son élan en chaleur. Chaque quai est donc posé **1,5 m plus haut** que la voie courante, avec 50 m à 30 ‰ de part et d'autre.

**Départ.** La rame se laisse descendre. Roulement 0,005 (local), inertie des roues comptée 8 % : a = 9,81 × (0,030 − 0,005) / 1,08 = 0,23 m/s². Au bas des 50 m, v = √(2 × 0,23 × 50) = **4,8 m/s**, soit 17 km/h, l'allure de service d'une Bouillotte.

**Arrivée.** En montant, elle perd 0,32 m/s² et s'éteint en 36 m ; la machine donne un reste d'effort sur les 14 derniers.

**Gain.** La rame aborde la rampe avec 571 kJ d'élan, roues comprises. À plat, les sabots les brûleraient et la machine devrait les rendre au départ ; le dos les range en hauteur. Au rendement du canon (K-E03, K-E04), cela épargne 4,5 kg de vapeur par arrêt. À 120 arrêts par jour et par rame (local), 540 kg, soit plus de 540 th (K-A01).

**Palier.** 46 600 × 9,81 × 0,005 = 2,3 kN, soit 11 kW à 4,8 m/s. La Bouillotte en donne 104. Si elle s'arrête au milieu d'une rampe de gare, il lui faut 25 kN pour repartir, sous ses 37 kN d'adhérence.

Gares tous les 360 m, départ toutes les deux minutes : 2 400 places par heure et par sens (local). La course se vend 0,3 th (local).

**Cinq questions (R-M01).** Source : vapeur d'Artère aux terminus, pesanteur entre les gares. Transformation : pistons de la machine, pentes. Mouvement : va-et-vient sur voie de 1 000 mm. Rejet : condensats en bâche, huile, bruit. Entretien : une brigade de voie de six Ouvrés par ligne, chaque nuit, marteau, burette et jauge.

## 3. Pièces

### VIL-TRANS-RAIL-01 Travée
| Champ | Valeur |
|---|---|
| Fonction | Porter deux voies d'une pile à la suivante |
| Matière | Caisson d'acier riveté, platelage de tôle striée |
| Cotes (mm) | 30 000 × 10 000, 180 t ; rivets Ø 20 au pas de 60 (K-M06) |
| Liaison | Rivée côté fixe ; l'autre bout posé sur trois rouleaux de fonte |
| Mouvement | Allongement de 16 entre −25 et 20 °C (K-V04, été local) |
| Usure visible | Têtes de rivets rouillées en pleurs bruns, rustines boulonnées |
| Son | Grondement creux au passage, claquement au dégel |
| Défaillance | Rouleaux grippés par la suie : la travée pousse sa pile et fend le chapiteau |

Le [poseur de ponts](../../bestiaire/colosses-de-chantier/poseur-de-ponts.md) en lance une par jour.

### VIL-TRANS-RAIL-02 Pile à treillis
| Champ | Valeur |
|---|---|
| Fonction | Descendre la charge jusqu'au schiste à travers les toits |
| Matière | Quatre cornières d'acier, treillis en croix, chapiteau de pierre, massif de brique |
| Cotes (mm) | Base carrée 2 000, haut. 38 000 ; section 10 000 mm² par montant |
| Liaison | Ancrée par huit tiges filetées à 55° (K-M05), écrous carrés |
| Mouvement | Flèche de tête de quelques millimètres au freinage d'une rame |
| Usure visible | Pied noir de suie, gradins d'alcôves accrochés au treillis |
| Son | Bourdonnement qui annonce la rame avant qu'on la voie |
| Défaillance | Sol affaissé sur une ancienne galerie : la pile penche, la voie ondule |

**Charge.** Travée 180 t, rame 47 t, pile 40 t : 2,6 MN sur 40 000 mm², soit 66 MPa pour 100 admis (local).

### VIL-TRANS-RAIL-03 Rail et éclisse à trous ovales
| Champ | Valeur |
|---|---|
| Fonction | Guider les roues et laisser l'acier s'allonger |
| Matière | Rail d'acier, deux éclisses plates, quatre boulons |
| Cotes (mm) | Rail haut. 110, barres de 10 000 ; joint ouvert de 2 à 8 ; trous ovales 24 × 32 |
| Liaison | Tirefonds vissés dans des traverses de fer rivées au caisson |
| Mouvement | Le joint se ferme l'été, bâille l'hiver |
| Usure visible | Table miroir, bouts de rail matés |
| Son | Le double choc à chaque joint, que les habitués comptent pour descendre |
| Défaillance | Boulon perdu : l'éclisse claque, puis le rail casse net par grand gel |

### VIL-TRANS-RAIL-04 Dos de gare
| Champ | Valeur |
|---|---|
| Fonction | Freiner à l'arrivée, relancer au départ |
| Matière | Selles d'acier empilées sous la voie, quai de tôle, butée à cliquet |
| Cotes (mm) | Dénivelé 1 500, rampes de 50 000, plateau de 24 000 |
| Liaison | Boulonnées à trois travées renforcées |
| Mouvement | Une butée escamotable retient la rame à quai, lâchée au levier |
| Usure visible | Rail poli par le patinage dans la rampe montante |
| Son | Silence du départ, puis les joints de plus en plus rapprochés |
| Défaillance | Rail gras ou givré : la rame n'atteint pas le plateau et redescend ; sablières vides, elle oscille dans le creux |

### VIL-TRANS-RAIL-05 Aiguille et tringle compensée
| Champ | Valeur |
|---|---|
| Fonction | Envoyer la rame sur l'une ou l'autre voie |
| Matière | Lames d'acier, coussinets de fonte, tringle tubulaire, balancier de renvoi |
| Cotes (mm) | Lames 4 000 ; course 140 ; tringle Ø 40, jusqu'à 60 m |
| Liaison | De la cabine de l'aiguilleur à la pointe de voie, renvois sur paliers de bronze |
| Mouvement | Levier à contrepoids ; le balancier au milieu renverse le sens et annule la dilatation |
| Usure visible | Lame brillante d'un seul côté, graisse figée |
| Son | Coup de levier, long raclement, choc de verrou |
| Défaillance | Glace entre lame et rail : verrou refusé, le signal reste fermé |

Sur 60 m et 45 °C d'écart, une tringle d'un seul tenant bouge de 32 mm, près du quart de la course. Deux moitiés de sens contraire s'annulent.

### VIL-TRANS-RAIL-06 Sémaphore à pédale
| Champ | Valeur |
|---|---|
| Fonction | Fermer le canton derrière une rame |
| Matière | Pédale de voie, tringle, bras de tôle émaillée, lampe, gong de bronze |
| Cotes (mm) | Bras 1 200 sur mât de 4 000 ; canton de 120 m (local) |
| Liaison | La roue écrase la pédale, qui lâche un poids ; la rame suivante le relève |
| Mouvement | Le bras tombe en 1 s, remonte en 4 |
| Usure visible | Pédale creusée, émail éclaté |
| Son | Gong sec |
| Défaillance | Tringle cassée : le bras tombe de son propre poids, la ligne s'arrête au lieu de se heurter |

Par brouillard, les [guetteurs de brume](../../bestiaire/volants/guetteurs-de-brume.md) doublent le signal à la cloche.

### VIL-TRANS-RAIL-07 Crémaillère de la rampe aux trémies
| Champ | Valeur |
|---|---|
| Fonction | Hisser la houille là où l'adhérence ne suffit plus |
| Matière | Tronçons d'acier à dents, boulonnés entre les deux rails de 1 500 |
| Cotes (mm) | Module 20, pas 62,8, largeur 120, tronçons de 2 000 |
| Liaison | Sur chaque traverse par deux boulons à tête carrée |
| Mouvement | Fixe ; reçoit les pignons z 18 du [convoi minier](../../bestiaire/rouleurs/convoi-minier.md) et ses griffes de recul |
| Usure visible | Flancs montants polis, pâte noire au fond des creux |
| Son | Martèlement entendu trois rues plus haut |
| Défaillance | Tronçon déboulonné : le pignon saute, seules les griffes tiennent |

## 4. Montage, dans l'ordre

1. Forer jusqu'au schiste, maçonner le massif, sceller les tiges.
2. Dresser la pile par tronçons à la [grue marcheuse](../../bestiaire/colosses-de-chantier/grue-marcheuse.md), poser le chapiteau.
3. Lancer la travée depuis la précédente, riveter le bout fixe.
4. Empiler les selles des gares, régler le dénivelé au niveau à eau.
5. Poser traverses, rails et éclisses en laissant les jeux selon la température du jour.
6. Monter aiguilles, tringles, pédales, puis épreuve : une rame lestée de gueuses, à vide de tout passager.

## 5. Pannes et réparation de fortune

Rail cassé : deux éclisses serrées par des étaux et passage au pas. Sablières vides : on jette de la cendre tamisée. Gong fêlé : un guetteur frappe la pile, un coup par rame. Bouillotte froide en plein creux : la suivante la pousse jusqu'à la gare, et les deux mécaniques se facturent la vapeur pendant des fournées. Aucun colosse ne franchit une ligne : la grue se démonte, le porteur de quartier fait le tour.

## 6. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : treillis, rivets, crémaillère module 20, rail répété avec joints (R-P04).
- Détail : travées à trois variantes de rustines, rivets réels à moins de 10 m.
- Animation : rame pilotée par la courbe des pentes (accélération, palier, extinction) ; bras de sémaphore en 24 images ; aiguille en 2 s.
- Plan : depuis une alcôve sous la voie, un niveau d'huile frémit, puis les gouttes tombent en ligne.

## 7. Un détail qui raconte

Sur la pile 17 (local), à hauteur de la première traverse, les locataires ont vissé une gouttière de fer-blanc qui mène l'huile des éclisses vers une burette. Elle en recueille une par fournée, 0,4 th (K-A09). La brigade de voie connaît la gouttière et graisse ce joint un peu plus que les autres.
