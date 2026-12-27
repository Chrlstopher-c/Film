# BES-ROUL-TRIP Le triporteur

## 1. Nom, famille, code

Livreur de caisses, dit **Triporteur**. Famille : [Rouleurs](README.md) (K-B04). Code `BES-ROUL-TRIP`.

## 2. Métier, et pourquoi cette forme

Un râtelier rend 1,7 échange à l'heure (K-P06). Aux relèves la file en demande davantage, et une ligne coupée n'en rend aucun. Le triporteur comble l'écart : il part de la dynamo avec huit [caisses](../../automate/energie-embarquee/batterie-nickel-fer.md) pleines, passe de poste en poste, échange les plus vides. Les caisses pèsent, il les place bas entre ses deux roues avant ; il doit les sortir à la main, son buste est penché dessus ; il n'a besoin de rien lire d'autre que leur charge, sa tête est un voltmètre (R-B03).

## 3. Silhouette

Deux grandes roues encadrant une cage basse hérissée de bornes. Derrière, une seule roue et un buste étroit courbé en avant, deux bras à pinces pendant dans la cage. En haut, un disque avec une aiguille.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Longueur, largeur, hauteur | 2,2 × 1,1 × 1,9 m (local) |
| Masse chargée | 320 kg (local) |
| Charge utile | huit caisses de 12 kg, 2 400 Wh (K-E10) |
| Énergie propre | deux caisses sous la selle, 600 Wh |
| Moteur | 24 V, 500 W, pointe 1 kW (local) |
| Vitesse | 2,5 m/s |
| Autonomie | 24 km |

**Allure.** Roues cerclées sur cendre tassée, roulement 0,02 (local) : 320 × 9,81 × 0,02 = 63 N, soit 157 W à la roue à 2,5 m/s. Moteur 0,8, engrenage 0,96 (K-M04), chaîne 0,95 : 215 W électriques, plus 12 W d'organes (K-E11). 600 Wh tiennent 2 h 38, soit 24 km.

**Démarrage.** Prendre 0,3 m/s² demande 159 N à la jante, 48 N·m à la roue arrière, 2,8 N·m au moteur.

**Dette.** Chaque caisse posée au râtelier lui est inscrite 0,1 th (local). Cinq tournées par jour, sept caisses échangeables : 3,5 th au mieux. La nuit à la remise en coûte 4, les intérêts 3 (K-A06), ses deux caisses de selle environ 0,3 (K-A05). Le solde est de −3,8 th par jour, quand tout va. Vanne de la dynamo fermée, il reste à quai et le solde tombe à −7,3.

**Cinq questions (R-M01).** Source : la [dynamo de district](../../energie/reseau-electrique/dynamos-de-district.md), par les caisses. Transformation : moteur, engrenage, chaîne. Mouvement : roue arrière, bras. Rejet : chaleur du moteur, buée de potasse. Entretien : le tableautier pour l'eau des éléments, lui pour la chaîne.

## 5. Anatomie

### BES-ROUL-TRIP-01 Cage à huit alvéoles

| Champ | Valeur |
|---|---|
| Fonction | Porter huit caisses au plus bas sans qu'elles se touchent |
| Matière | Cornières de fer rivées, rails d'acier frotté, taquets à ressort |
| Cotes (mm) | 660 × 620, fond à 250 du sol ; alvéole 150 × 240 |
| Liaison | Longerons du châssis, entre les deux roues avant |
| Mouvement | Tressaute de 5 sur les joints de pavé |
| Usure | Croûte blanche de potasse séchée sous chaque alvéole, rails rayés |
| Son | Carillon mat de huit caisses qui cognent leurs taquets |
| Défaillance | Rail tordu : la caisse coince et ne sort plus |

La troisième alvéole est condamnée : rail faussé, taquet arraché, sa caisse tenue par un fil de fer torsadé. Il la promène sans pouvoir la vendre ni la rendre, 12 kg de plus à chaque tournée.

### BES-ROUL-TRIP-02 Caisses à bornes

| Champ | Valeur |
|---|---|
| Fonction | Être la marchandise |
| Matière | Tôle d'acier nervurée, lames de laiton 70/30 (K-M07), verrou quart de tour |
| Cotes (mm) | 330 × 140 × 230, posées debout, lames en l'air |
| Liaison | Chacune sur son pivot d'alvéole, retenue par un taquet |
| Mouvement | Bascule de 90° à la sortie, pour se présenter à plat au râtelier |
| Usure | Lames dorées à l'engagement, craie de râtelier, matricule et « Propriété de la Fonderie » (R-S02) |
| Son | Raclement, butée |
| Défaillance | Caisse morte mêlée aux pleines : le client repart avec et s'arrête à mi-rue |

### BES-ROUL-TRIP-03 Transmission

| Champ | Valeur |
|---|---|
| Fonction | Réduire le moteur à la roue |
| Matière | Moteur à collecteur apparent, pignon d'acier, roue de fonte, chaîne à blocs sous carter ajouré |
| Cotes (mm) | Pignon z 14 et roue z 70, module 2, entraxe 84 (K-M02) ; chaîne 12 vers 45, pas 25 ; roue arrière Ø 600 |
| Liaison | Sous la selle ; arbre intermédiaire sur deux paliers de bronze |
| Mouvement | Moteur 1 500 tours/min, roue 80 : rapport 5 puis 3,75 |
| Usure | Blocs polis, huile et cendre en pâte sur le carter |
| Son | Chant du moteur, grignotement de la chaîne |
| Défaillance | Bloc cassé : la chaîne s'enroule, roue bloquée en pleine file |

Les deux caisses de selle sont en parallèle : le moteur garde ses 24 V.

### BES-ROUL-TRIP-04 Bras à pinces

| Champ | Valeur |
|---|---|
| Fonction | Sortir une caisse et l'enfiler dans un berceau |
| Matière | Tubes d'acier, vérins d'huile, pinces de fer à mors de bronze, câbles |
| Cotes (mm) | Bras 350 + 350 ; ouverture de pince 100 ; vérin d'épaule Ø 20 |
| Liaison | Épaules sur le buste ; petite pompe à huile menée par un moteur 24 V |
| Mouvement | Sortie, bascule et pose en 5 s ; huile à 80 bar (K-H01), mors au câble (R-M06) |
| Usure | Mors brillants à la largeur d'une poignée |
| Son | Hoquet de pompe, deux claquements de mors |
| Défaillance | Câble rompu : pince ouverte, caisse de 12 kg sur la chaussée |

### BES-ROUL-TRIP-05 Buste à voltmètre

| Champ | Valeur |
|---|---|
| Fonction | Voir, compter la charge, loger l'esprit |
| Matière | Tôle de laiton, cadran émaillé, aiguille d'acier, petite lentille |
| Cotes (mm) | Buste 280 de large ; cadran Ø 180, gradué de 0 à 30 V ; lentille Ø 20 |
| Liaison | Charnière de taille sur le châssis, au-dessus de la selle |
| Mouvement | Se penche de 45° sur la cage ; aiguille qui plonge à chaque démarrage |
| Usure | Verre rayé, chiffre 24 repassé à la craie |
| Son | Tic-tac du régulateur derrière le cadran |
| Défaillance | Aiguille tordue : il se croit plein, et s'arrête sans comprendre |

Son barillet d'esprit (K-E13) est remonté par la roue arrière en roulant, comme la marche remonte un gabarit (K-E14).

### BES-ROUL-TRIP-06 Direction et frein

| Champ | Valeur |
|---|---|
| Fonction | Tourner à deux roues et tenir la charge en pente de caniveau |
| Matière | Deux fusées d'acier, barre d'accouplement, ruban de frein sur tambour |
| Cotes (mm) | Roues avant Ø 700, voie 1 000 ; tambour Ø 160 |
| Liaison | Barre tringlée aux hanches du buste ; frein à pédale sur la roue arrière |
| Mouvement | Braquage de 30° en penchant le buste du côté du virage |
| Usure | Bandages avant usés sur l'arête intérieure |
| Son | Couinement du ruban |
| Défaillance | Barre faussée : les deux roues se contrarient et laissent deux sillons noirs |

## 6. Expression

Quatre canaux (R-B05) : **aiguille** de tête, **inclinaison** du buste, **claquement** des mors, **carillon** de la cage qu'il secoue d'un coup de pédale.

- **Peur** : buste couché sur la cage, les deux pinces refermées sur les caisses.
- **Joie** : la cage vidée de ses mortes, il claque trois fois des mors.
- **Fatigue** : aiguille au bas, départ lent, il roule sur l'élan et ne freine plus qu'à la fin.

## 7. Comportement et vie sociale

Il passe toutes les quatre heures de 5 h à 22 h. Il parle bref, en coups de mors, et annonce sa charge avant de dire bonjour. Le postier compte avec lui les caisses et ses lames ; aucun des deux ne fait confiance à l'autre depuis qu'une caisse morte a été posée chez l'un par l'autre, sans qu'on sache lequel. Un passant qui porte une caisse de la cage au râtelier est inscrit 0,1 th, et le triporteur ne l'est pas pour celle-là. Il laisse faire : la file avance et la [porteuse](porteuse-de-vapeur.md) derrière lui cesse de taper de la soupape. La nuit, il dort pendu à la noria de la remise, roues pendantes.

## 8. Trois individus

- **Menteuse** : son aiguille est tordue de 2 V vers le haut depuis une chute. Elle se fie au poids de ses départs et refuse qu'on la redresse, de peur de ne plus savoir corriger.
- **Cahot** : ses taquets sont tous détendus et on l'entend depuis la rue voisine. Les postiers préparent leur caisse vide au son et lui gagnent vingt secondes par arrêt.
- **Tenaille** : sa pince droite vient d'un riveur. Elle tient les caisses si fort qu'elle les marque, et la Fonderie lui en a facturé onze.

## 9. Pannes et mort

Chaîne enroulée, collecteur encrassé, batteries figées par une nuit à −25 °C (K-V04) dont il ne tire plus que les quatre cinquièmes (local). Renversé, il perd ses caisses dans la cendre et l'Huissier compte les lames tordues. Refondu, sa cage passe au suivant avec l'alvéole toujours condamnée, fil de fer compris.

## 10. Pour la 3D

- Générateurs : engrenages module 2, chaîne à blocs, rayons et bandages ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04). 45 000 triangles au plus. Caisses en huit pivots masquables.
- Cycles : repos, marche (avance = 1, la cage tressaute), travail (sort une caisse et la bascule au râtelier, 5 s), parle, froid.
- Ancres : prise par alvéole, interaction action='caisse', main droite et gauche.
- Plan idéal : à hauteur de la cage, les bornes brillent une à une sous le réverbère, puis la pince en retire une et l'aiguille frémit.
