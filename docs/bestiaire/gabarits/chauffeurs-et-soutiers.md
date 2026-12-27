# BES-GAB-CHAUF Chauffeurs et soutiers

## 1. Nom, famille, code
Gabarits (K-B02). Deux métiers jumeaux : le **chauffeur** (`CHAUF`) sert le feu, le **soutier** (`SOUT`) lui amène le charbon. Le plus connu des chauffeurs est [le 0417](../../societe/personnages/anselme-0417.md).

## 2. Métier, et pourquoi cette forme (R-B03)
Le chauffeur sert, porte ouverte, les angles que les grilles mécaniques alimentent mal ([foyers et grilles](../../energie/chaudiere-mere/foyers-et-grilles.md)). Le danger vient d'un côté : il est blindé et poli devant, nu et ailetté derrière pour rendre la chaleur à l'ombre.

Le soutier travaille sur le tas, dans le noir et la poussière. Il n'a rien à craindre du rayonnement, tout à craindre de l'enfoncement et de l'étincelle. Il est donc bas, à trois larges pieds, et chaque moteur est sous treillis coupe-flamme.

## 3. Silhouette
Le chauffeur est un coin penché : un grand masque plat en avant, les cheminées en arrière, une pelle au bout d'un bras plus long que l'autre. Le soutier est une cloche à trois pattes rondes, coiffée d'une trémie et armée d'une perche qui dépasse de deux mètres. L'un recule entre deux gestes, l'autre ne lève jamais deux pieds.

## 4. Fiche chiffrée
| Grandeur | Chauffeur | Soutier |
|---|---|---|
| Taille | 1,75 à 1,95 m | 1,35 m |
| Masse | 145 à 190 kg | 190 kg (local) |
| Puissance de pointe | 600 W (K-E05) | 600 W |
| Vitesse | 2,2 km/h chargé (local) | 1,2 km/h (local) |
| Énergie | accumulateur, batterie, barillet (K-E01, K-E10, K-E13) | idem |
| Membres, yeux | 2 bras, 2 jambes, 2 yeux | 2 bras, 3 jambes, 0 à 2 yeux |

**La pelletée.** 8 kg de charbon et 4 kg de pelle (local), levés de 0,5 m et lancés à 3,5 m/s : E = 12 × 9,81 × 0,5 + ½ × 12 × 3,5² = **132 J**. Avec 60 % entre le travail de vapeur et le fer de pelle (local), elle coûte 221 J des 95,8 kJ d'une charge (K-E04) : 434 pelletées si rien d'autre ne fuyait.

**Ce qui fuit.** À 10 pelletées par minute, la demande est de 37 W mécaniques, soit 633 W pris sur les 1 650 kJ stockés (rapport 17,2). On ajoute 140 W de pertes (K-E08, chaufferie à 25 °C ou plus) : autonomie = 1 650 000 / (633 + 140) = 2 133 s, **35 minutes, 355 pelletées, 2,8 t**. Huit injections (K-A04) font 4 h 45 de pelle et 22,8 t par journée ; le reste des douze heures va au piquage, au râclage et à l'attente.

**Portance du soutier.** Trois disques de 350 mm : p = 190 × 9,81 / (3 × π × 0,175²) = **6,5 kPa**. Un chauffeur de 145 kg sur deux sabots de 30 × 16 cm (local) presse à 14,8 kPa, le double sur un seul. Sur un tas, il s'enfonce.

**Cinq questions (R-M01).** Vapeur au [poste](../../energie/poste-de-recharge/bras-d-injection.md) ; multiplicateur et huile à 80 bar (K-H01) ; pelle ou perche ; bouffées, chaleur, suie ; lui-même, au plan de graissage, chaque soir, burette à la main (K-A09).

## 5. Anatomie
### BES-GAB-CHAUF-01 Masque pare-feu
- **Matière, attache** : laiton 70/30 poli (K-M07), vitre de mica fumé, deux charnières sur l'épaule, non sur la tête.
- **Cotes** : 380 × 300 mm, épaisseur 2, lame d'air de 40 mm.
- **Calcul** : une porte de 0,6 × 0,45 m à 1 300 °C vue à 1,5 m envoie 11,9 kW/m² (ε = 0,9, local). Sur une tête de 0,04 m² : 477 W. Poli (10 % absorbés) : 48 W, proche des 40 W de la chemise d'eau (K-T02). Encrassé (95 %) : 453 W ; les 413 W en trop, sur 6,2 kJ/K de tête, portent le régulateur de 40 à 60 °C (K-T01) en **5 minutes**, porte ouverte.
- **Mouvement** : bascule vers le front quand la porte se ferme.
- **Son** : deux chocs clairs.
- **Usure** : centre poli au chiffon de mailles, bords noirs.
- **Défaillance** : suie non essuyée, la couronne fume, les gestes se décalent.

### BES-GAB-CHAUF-02 Poignet à retournement
- **Matière, attache** : train d'acier au creuset sur paliers de bronze, à la place du poignet droit, pelle verrouillée par broche.
- **Cotes** : deux étages, 12/60 module 1 (a = 36 mm) puis 14/56 module 2 (a = 70 mm), rapport 20 (K-M02).
- **Mouvement** : un moteur à 3 000 tr/min donne 150 tr/min, un demi-tour en 0,2 s. Pour 7 N·m à la pelle, il tire 0,38 N·m, 119 W en pointe (rendement 0,96², K-M04).
- **Son** : « zzic » à chaque jetée.
- **Usure** : 28 des 56 dents de la roue de sortie, seules à travailler, brillantes.
- **Défaillance** : dent cassée, le charbon tombe en tas à la porte au lieu de s'étaler.

### BES-GAB-CHAUF-03 Dos ailetté
- **Matière, attache** : 28 lames de cuivre rivées (Ø 3, K-M06) sur la tôle dorsale, hors de l'isolant de la cuve.
- **Cotes** : 300 × 60 × 1 mm, pas de 12.
- **Mouvement** : aucun ; l'air chaud monte entre les lames.
- **Son** : tintements quand il s'écarte du feu et que le métal se rétracte.
- **Usure** : vert-de-gris sous la purge.
- **Défaillance** : lames écrasées contre un mur, chaleur piégée dans la cage.

### BES-GAB-CHAUF-04 Tisonnier d'avant-bras
- **Matière, attache** : acier, couché le long du bras gauche dans deux colliers de bronze.
- **Cotes** : Ø 20, 1 100 mm déployé, crochet de 90.
- **Mouvement** : coulisse par came 02 du [cahier](../../automate/regulateur/cahier-de-cames.md).
- **Son** : raclement long, choc sur le mâchefer.
- **Usure** : pointe bleuie puis amincie, raccourcie de 1 cm par saison (local).
- **Défaillance** : tige voilée, ne rentre plus : l'Ouvré marche lance en avant.

### BES-GAB-CHAUF-05 Tablier à anneaux
- **Matière, attache** : toile d'amiante goudronnée doublée de cotte de mailles, six crochets au bassin.
- **Cotes** : 700 × 850 mm, 6 kg.
- **Mouvement** : balance avec un retard d'un tiers de pas.
- **Son** : froissement lourd et cliquetis.
- **Usure** : brûlures rondes, pièces cousues au fil de fer.
- **Défaillance** : braise logée dans un pli, goudron qui fume près des flexibles.

### BES-GAB-SOUT-01 Pieds-raquettes
- **Matière, attache** : disque de tôle ajourée sur rotule de bronze.
- **Cotes** : Ø 350, bord relevé de 30, 9 kg les trois.
- **Mouvement** : un pied après l'autre, les deux autres en appui triangulaire.
- **Son** : « chouff » dans le charbon, cloche sur la fonte.
- **Usure** : bord ourlé et poli.
- **Défaillance** : rotule grippée de poussière, le pied se pose sur la tranche.

### BES-GAB-SOUT-02 Perche de voûte
- **Matière, attache** : trois tubes d'acier télescopiques sur une fourche d'épaule.
- **Cotes** : 0,8 à 2,6 m, pointe Ø 12.
- **Mouvement** : pique le tas devant chaque pas. Une croûte peut cacher un vide : sous 1,5 m, le charbon pèse 12 kPa (800 kg/m³, local) et avale qui crève la croûte.
- **Son** : le soutier la colle à son oreille mécanique ; mat veut dire plein, creux veut dire recule.
- **Usure** : encoches de profondeur limées, polies aux mains.
- **Défaillance** : tube coincé, il sonde trop court.

### BES-GAB-SOUT-03 Lampe sous double treillis
- **Matière, attache** : deux cylindres de fil de laiton (maille de 0,5 mm) autour d'une ampoule, sur col articulé.
- **Cotes** : Ø 90 × 140.
- **Mouvement** : le col suit la perche.
- **Son** : grésillement.
- **Usure** : mailles bouchées, brossées à chaque sortie.
- **Défaillance** : treillis percé. La poussière en suspension s'allume ; les autres soutiers cognent trois fois les parois et fuient.

## 6. Expression (R-B05)
Trois canaux : **volets** du masque ou de la lampe, **cheminées**, **cadence** du geste. La peur : masque rabattu à contretemps, couronne qui fume hors effort, pelle tenue à plat devant soi ; chez le soutier, les trois pieds s'écartent et le col rentre. La joie : une jetée qui sonne sur la grille au fond du foyer, suivie de deux coups de pelle au sol, que les voisins rendent. La fatigue : la pelle racle à la remontée, le bras long traîne, les bouffées du multiplicateur s'espacent.

## 7. Comportement, langage, vie sociale
Ils travaillent par couples et se parlent à coups de perche contre la goulotte. Un coup : encore. Deux : stop. Trois : fuis. Au repos, les chauffeurs se serrent autour des soutiers, plus froids. Les [équipes de chauffe](../../energie/chaudiere-mere/equipes-de-chauffe.md) partagent la première burette.

## 8. Trois individus
- **Tisonne 1130**, chauffeuse série III, a gravé 41 marques au revers de son masque, une par hiver passé derrière. Le masque porte toujours « Propriété de la Fonderie » ; elle polit la mention chaque soir et laisse ses marques dans la crasse.
- **Gros-Jais**, soutier, a perdu un pied dans un effondrement et marche sur un couvercle de marmite à charbon rivé à la rotule. Il pique désormais deux fois chaque dalle des trottoirs.
- **Recule 2291**, chauffeur, a eu le régulateur cuit un soir de suie et compte désormais ses pelletées à voix d'anche, une de trop à chaque dizaine. Son soutier compte avec lui, à l'envers, pour le corriger.

## 9. Pannes et mort
Flexible percé par une braise ; purge gelée en soute froide ; enfouissement, où la batterie lâche avant le ressort et laisse un esprit éveillé sous le charbon pendant 30 h (K-E13). On le cherche à l'oreille. Cuve froide trop longtemps, barillet arrêté : [refonte](../../societe/fonderie/procedure-de-refonte.md).

## 10. Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) d'engrenages, rivets, tuyaux et mailles (R-P04). Cycles à 24 i/s : jetée en 36 images (6 s par geste complet à 10 par minute, dont attente), pas de soutier en trois temps de 20 images. **Plan idéal** : contre-plongée depuis la soute, goulotte au premier plan, soutier au plan médian, porte de foyer au fond qui découpe le chauffeur en ombre ; à l'ouverture, seul le masque renvoie l'orange (R-V02).
