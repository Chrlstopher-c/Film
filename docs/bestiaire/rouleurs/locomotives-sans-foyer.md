# BES-ROUL-LOCO Les Bouillottes, locomotives sans foyer

## 1. Nom, famille, code

Locomotive sans foyer, dite **Bouillotte**. Famille : [Rouleurs](README.md) (K-B04). Code `BES-ROUL-LOCO`.

## 2. Métier, et pourquoi cette forme

Elle tire berlines et équipes dans les Galeries, de −60 à 0 m (K-V02), où un foyer mangerait l'air des lampes, noircirait les voûtes et allumerait les poussières de houille. Elle n'emporte donc aucun feu : seulement de l'eau très chaude, achetée à l'Artère, selon le principe de l'[accumulateur du 0417](../../automate/energie-embarquee/accumulateur-vapeur.md) agrandi 700 fois. Sans foyer, pas de soute ni de haute cheminée : tout son corps est un réservoir couché, abaissé entre les roues pour passer sous 2,4 m de voûte (local) (R-B03).

## 3. Silhouette

Une gélule de tôle couchée sur six petites roues, sans toit, sans cabine et sans cheminée. À la proue, une trompe courte à collerette ; sur le dessus, un seul dôme bas coiffé de deux soupapes. Au tiers arrière, la chemise se creuse en une longue bande lustrée, tiède, où trois silhouettes adossées font partie du contour.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Longueur, largeur, hauteur | 7,2 × 1,9 × 2,3 m (local) |
| Masse | 19 t en ordre de marche (local) |
| Eau accumulée | 4 500 kg à 16 bar, 201 °C (même état que K-E01) |
| Vapeur par charge, de 16 à 4 bar | 528 kg |
| Travail par charge | 18,5 kWh |
| Puissance de pointe | 104 kW |
| Vitesse | 16 km/h en service, 30 à vide (local) |
| Autonomie | environ 1 h de service |
| Recharge | 7 min 20 s |
| Refroidissement immobile | environ 5 jours |

**Charge.** La fraction qui bout entre 16 et 4 bar (K-E02) vaut 1 − exp(−(858,5 − 604,7) / 2 034) = 0,117 (tables, local). Soit 4 500 × 0,117 = 528 kg. Au rendement du canon, où 0,76 kg donnent 26,6 Wh (K-E03, K-E04), un kilogramme donne 35 Wh : 528 × 35 = 18,5 kWh.

**Autonomie.** Rame de 60 t, roulement 0,005 et rampe moyenne 5 ‰ (local) : F = 60 000 × 9,81 × 0,010 = 5 886 N. À 4,5 m/s, 26,5 kW au rail, 29 kW au moteur. En charge montante continue : 38 min. En alternant montées chargées et retours à vide, moyenne de 18 kW : 1 h 02.

**Démarrage.** Deux cylindres à double effet, alésage 180, course 250, à 8 bar effectifs : 4 × 800 000 × 0,0254 × 0,25 = 20 360 J par tour, soit 3 240 N·m. Réduction 2,5, rendement 0,96 (K-M04), roues de 700 : 22,2 kN à la jante. Il en faut 18 pour lancer 60 t à 0,2 m/s² dans la rampe. L'adhérence d'environ 37 kN suffit.

**Perte à chaud.** 23 m² sous 100 mm de laine de laitier (local), même calcul que K-E08 : 2,2 kW. La bande du dos, amincie à 25 mm, en ajoute 0,4 : sa tôle reste vers 47 °C (local), sous les 60 °C qui dérèglent une tête (K-T01). La réserve utile est de 1 142 MJ. Le 0417 est froid en 3 h 20 (K-E09) ; elle, plus grosse, a proportionnellement bien moins de surface et reste chaude des jours.

**Facture.** 1 kg facturé pour 0,76 utile (K-P08) : 695 th par charge (K-A01), portés au livret de la locomotive (R-S01).

## 5. Anatomie

### BES-ROUL-LOCO-01 Cuve couchée

| Champ | Valeur |
|---|---|
| Fonction | Garder l'eau surchauffée |
| Matière | Acier doux riveté, laine de laitier, chemise de tôle |
| Cotes (mm) | Ø 1 400 × 4 000, tôle 14 ; rivets Ø 20 au pas de 60 (K-M06) ; contrainte 75 MPa, 107 au joint |
| Liaison | Posée sur deux berceaux du châssis, l'arrière glissant pour la dilatation |
| Mouvement | Allongement d'environ 8 entre froid et chaud (local) |
| Usure | Bande du dos lustrée ; tartre blanc sous les trous de visite |
| Son | Grondement d'eau qui ballotte à chaque arrêt |
| Défaillance | Couture qui pleure : filet sifflant au ras du ballast |

### BES-ROUL-LOCO-02 Trompe d'injection

| Champ | Valeur |
|---|---|
| Fonction | Recevoir la vapeur d'Artère (K-N06) |
| Matière | Tube d'acier, collerette de bronze, clapet à boulet |
| Cotes (mm) | Passage 80 ; sortie télescopique 300 ; crépine de 400 trous Ø 4 au fond de la cuve |
| Liaison | Traverse le fond avant par une bride à 12 vis à tête carrée (K-M05) |
| Mouvement | S'avance à l'huile et s'enfonce dans la bouche murale ; quart de tour de verrouillage |
| Usure | Collerette polie en anneau, coulures brunes dessous |
| Son | Martèlement profond qui monte d'un ton puis s'étouffe quand la cuve est pleine |
| Défaillance | Joint mâché : la station disparaît dans un nuage et il faut tout couper |

### BES-ROUL-LOCO-03 Dôme de prise

| Champ | Valeur |
|---|---|
| Fonction | Prendre une vapeur sèche, protéger la cuve (R-M10) |
| Matière | Dôme d'acier, deux soupapes de laiton, manomètre à cadran émaillé, détendeur de bronze |
| Cotes (mm) | Ø 500, haut 300 ; soupapes tarées à 17 bar (local) ; cadran Ø 250 |
| Liaison | Riveté au sommet de la cuve ; purge en point bas |
| Mouvement | Levier de régulateur tiré par tringle ; soupapes qui frémissent |
| Usure | Calotte de laiton ternie, plombs de tarage jamais brisés |
| Son | Chuchotement avant le cri |
| Défaillance | Soupape collée par le tartre : l'aiguille passe au rouge en silence |

### BES-ROUL-LOCO-04 Train moteur

| Champ | Valeur |
|---|---|
| Fonction | Changer la pression en traction |
| Matière | Cylindres de fonte, tiroirs de bronze, tiges d'acier au creuset (K-M07) |
| Cotes (mm) | Pignon z 18 sur le vilebrequin, roue z 45 sur l'essieu central, module 8, largeur 120 ; entraxe 252 (K-M02) ; trois essieux liés par bielles |
| Liaison | Cylindres boulonnés au châssis, carter d'engrènement démontable (R-M08) |
| Mouvement | Vilebrequin à 5 tours/s à 16 km/h, en sens inverse des roues (R-M03) |
| Usure | Dents brillantes, projections d'huile noire en éventail sur le ballast |
| Son | Quatre coups par tour, bielles qui claquent quand un coussinet a du jeu |
| Défaillance | Coussinet grippé : odeur d'huile brûlée, roue qui patine et crie |

### BES-ROUL-LOCO-05 Bâche de condensation

| Champ | Valeur |
|---|---|
| Fonction | Avaler l'échappement tant que son eau est froide |
| Matière | Tôle galvanisée au zinc, serpentin de cuivre |
| Cotes (mm) | 1 000 L sous le châssis, trappe de 400 |
| Liaison | Suspendue par quatre sangles d'acier |
| Mouvement | Fixe ; un flotteur entraîne une aiguille sur le flanc |
| Usure | Vert-de-gris aux raccords |
| Son | Gargouillis, puis ébullition franche |
| Défaillance | Percée : flaque fumante qui gèle près des bouches d'air |

Chauffer 1 000 kg d'eau de 10 à 90 °C absorbe 335 MJ, donc environ 150 kg de vapeur, 29 % de la charge. Pendant 11 à 18 minutes la machine roule sans un nuage. Ensuite elle fume blanc. Au poste, l'eau chaude est vidée et vendue pour les alcôves.

### BES-ROUL-LOCO-06 Balances de banquette

| Champ | Valeur |
|---|---|
| Fonction | Peser ce qu'elle porte sur le dos, pour freiner juste et reconnaître les siens |
| Matière | Fléaux d'acier sur couteaux, tringles, aiguille de laiton |
| Cotes (mm) | Banquette 1 800 × 300 de chaque côté ; précision 5 kg (local) |
| Liaison | Banquette posée sur les fléaux, tringlée vers un cahier de cames logé sous le dôme |
| Mouvement | 15 de débattement |
| Usure | Lattes de tôle creusées à trois places |
| Son | Un déclic quand quelqu'un s'assoit |
| Défaillance | Couteau rouillé : elle croit porter quelqu'un parti depuis longtemps et n'ose pas reculer |

## 6. Expression

Quatre canaux (R-B05) : **sifflet** à trois tons ; **deux lanternes** à volets à la proue ; **assiette**, car ses ressorts la font saluer ou se cabrer ; **échappement**, invisible puis blanc.

- **Peur** : volets grands ouverts, freins serrés, soupapes au bord du sifflement.
- **Joie** : deux notes montantes et une légère oscillation qui berce les passagers.
- **Fatigue** : panache blanc, coups espacés, sifflet grave. Ses habitués descendent et marchent à côté dans la dernière rampe.

## 7. Comportement et vie sociale

Elle parle en sifflets dans les tunnels et en coups de piston frappés dans le rail à l'arrêt, qu'une autre machine entend à 500 m (local). Ses passagers sont les équipes des Galeries et les [chauffeurs et soutiers](../gabarits/chauffeurs-et-soutiers.md). Le trajet est dû ; la chaleur de la bande est offerte, et ce partage obéit à un ordre : le plus froid au milieu. La balance lui dit si un habitué manque. Elle attend alors deux minutes, qui lui coûtent peu en vapeur mais beaucoup en amende. La nuit, elle se range près d'une alcôve de fortune où des insolvables se collent à son flanc, et ne siffle pas quand passe un [huissier de chaleur](../ordre-et-police/huissier-de-chaleur.md).

## 8. Trois individus

- **La Quatre-Jours** : coincée derrière un éboulement, elle est restée tiède assez longtemps pour garder onze porteurs en marche jusqu'au déblaiement. Depuis, elle refuse de rouler avec la banquette vide.
- **Grande-Odile** : son sifflet fêlé ne donne plus qu'une note, elle module donc avec la durée. Les jeunes machines ont copié ce code et prennent son défaut pour la norme.
- **La 212** : matricule limé puis reposé à l'envers, proue venue d'une autre lignée après un tamponnement (R-B07). Elle prétend ne pas se souvenir du choc et ralentit toujours au même aiguillage.

## 9. Pannes et mort

Le gel ne la menace qu'après des jours d'abandon ; vidange obligatoire alors. Une rupture de cuve détruit la galerie : d'où les épreuves annuelles à 25 bar (local). Elle meurt quand son barillet d'esprit s'arrête au fond d'une voie condamnée. La [refonte](../machines-de-la-coulee/presse-de-refonte.md) découpe la cuve ; on en garde souvent un disque, qui devient la porte d'un fourneau.

## 10. Pour la 3D

- Générateurs : rivets, engrenages, tubes ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04).
- Cycles : roulement avec bielles (boucle de 2 tours de roue), injection de la trompe (4 s), salut sur ressorts, panache à deux états ([rig](../../production/pipeline/rig-et-animation.md)).
- Plan idéal : à hauteur de rail, elle entre dans la station sans un nuage, trois dos adossés ; un sifflet, la trompe s'emboîte, tout blanchit.
