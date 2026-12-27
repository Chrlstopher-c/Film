# BES-ROUL-FIAC Les fiacres à ressort

## 1. Nom, famille, code

Fiacre à ressort. Famille : [Rouleurs](README.md) (K-B04). Code `BES-ROUL-FIAC`.

## 2. Métier, et pourquoi cette forme

Il porte un ou deux passagers d'une porte à une autre, dans des ruelles où l'on s'arrête tous les 200 m. Son ennui n'est pas de rouler, c'est de repartir. Il porte donc une chaudière minuscule, taillée pour l'allure, et sur le flanc un gros barillet qui avale chaque freinage et chaque descente pour les rendre au démarrage. Le tambour, les trois roues et la capote haute disent le métier : partir sec, tourner court, abriter (R-B03).

## 3. Silhouette

Une guérite haute et étroite sur trois roues, coiffée d'une capote en accordéon. Sur le flanc droit, un tambour plat large comme une roue, qui tourne par à-coups au-dessus de l'essieu. Derrière, une bonbonne couchée et un tuyau court en crosse.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Longueur, largeur, hauteur | 2,6 × 1,3 × 2,5 m (local) |
| Masse | 520 kg, 670 kg avec un gabarit à bord (local) |
| Eau accumulée | 30 kg à 16 bar |
| Travail par charge | 3,5 kg de vapeur, 123 Wh |
| Barillet de traction | 60 kg de lame, 7,3 kJ |
| Puissance | 1 kW au moteur, 2,3 kW au démarrage (local) |
| Vitesse | 11 km/h |
| Autonomie | environ 4 km |
| Recharge | 2 min à un poste |

**Allure.** Pavés, roulement 0,015 (local) : 670 × 9,81 × 0,015 = 99 N ; à 3 m/s, 0,3 kW à la roue, 0,37 au moteur.

**Charge.** 30 × 0,117 = 3,5 kg de vapeur, à 35 Wh (K-E03, K-E04), soit 123 Wh. Divisés par 99 N, avec 10 % de pertes : 4 km.

**Démarrage.** Atteindre 3 m/s à 1 m/s² exige 670 + 99 = 769 N, soit 2,3 kW en fin de lancée : deux fois le moteur. La lancée, de 4,5 m, coûte 3,5 kJ, pris au ressort.

**Barillet.** Une lame spirale encaissée stocke σ²/(6E) par volume : à 1 100 MPa, 0,96 MJ/m³, 122 J/kg (local). Soixante kilogrammes donnent 7,3 kJ, soit deux lancées. C'est 60 fois moins que l'accumulateur entier : un ressort ne fait pas voyager, il fait partir.

**Récupération.** Freiner de 3 m/s rend au plus 3 kJ, dont environ 2 reviennent au ressort. Descendre de 1 m libère 6,6 kJ : une ruelle en pente le remplit. Il ne rend jamais plus qu'il n'a reçu (R-M04).

## 5. Anatomie

### BES-ROUL-FIAC-01 Barillet de flanc

| Champ | Valeur |
|---|---|
| Fonction | Stocker freinages et descentes |
| Matière | Lame d'acier au creuset (K-M07), tambour de laiton ajouré, cliquet d'acier |
| Cotes (mm) | Lame 120 × 4 × 15 900 ; couple 352 N·m ; 6,6 tours ; tambour Ø 480 |
| Liaison | Arbre dans deux paliers de bronze sur le châssis ; trois roues en ligne z 30, module 8, vers l'essieu, entraxes 240 (K-M02) |
| Mouvement | Remontage par l'arbre, détente par le tambour, dans le même sens |
| Usure | Spires visibles par les ajours, huile brune, bord du tambour poli |
| Son | Râle de cliquet qui monte, puis un froissement rapide à la détente |
| Défaillance | Lame rompue : coup de canon dans le tambour, roue arrière bloquée |

La roue du milieu ne change pas le rapport, seulement l'écart et le sens (R-M03).

### BES-ROUL-FIAC-02 Embrayage à deux griffes

| Champ | Valeur |
|---|---|
| Fonction | Choisir entre remonter, détendre et rouler libre |
| Matière | Deux manchons à griffes d'acier, fourchette de bronze |
| Cotes (mm) | Ø 90, six griffes, course 12 |
| Liaison | Sur l'arbre du barillet, fourchettes tringlées à la pédale de frein et au cahier de cames |
| Mouvement | La griffe de frein lie l'arbre à l'essieu, tambour retenu ; la griffe de départ lie le tambour, arbre retenu |
| Usure | Arêtes de griffes arrondies |
| Son | Deux claquements distincts que les habitués reconnaissent |
| Défaillance | Griffe qui saute : secousse, passager projeté vers l'avant |

### BES-ROUL-FIAC-03 Bonbonne de croupe

| Champ | Valeur |
|---|---|
| Fonction | Donner l'allure et remonter le ressort à l'arrêt |
| Matière | Acier riveté, laine de laitier, petit moteur à deux pistons |
| Cotes (mm) | Ø 300 × 600, 42 L ; tôle 4 ; rivets Ø 6 (K-M06) ; soupape et purge (R-M10) |
| Liaison | Berceau sur ressorts à lames, chaîne vers l'essieu arrière |
| Mouvement | Pistons à 6 coups/s |
| Usure | Coulures de calcaire, sangle de fer lustrée |
| Son | Halètement léger, sifflement à la soupape |
| Défaillance | Soupape entartrée, ou gel s'il reste dehors sans charge |

À 0,4 kW utiles, le moteur remplit le ressort en une vingtaine de secondes : un fiacre qui attend ronronne et se tend.

### BES-ROUL-FIAC-04 Fourche directrice

| Champ | Valeur |
|---|---|
| Fonction | Tourner sur place |
| Matière | Fer forgé, bandage d'acier, crémaillère et pignon |
| Cotes (mm) | Roue Ø 600 ; pignon z 14 module 4 ; braquage ± 80° |
| Liaison | Pivot à billes sous la proue, crémaillère poussée par un vérin d'huile à deux chambres |
| Mouvement | De butée à butée en 2 s |
| Usure | Bandage aplati d'un côté par les caniveaux |
| Son | Couinement de pivot par grand froid |
| Défaillance | Crémaillère sautée d'une dent : il marche de travers et le sait |

### BES-ROUL-FIAC-05 Compte-rues

| Champ | Valeur |
|---|---|
| Fonction | Retrouver les adresses en comptant les tours de roue |
| Matière | Compteur à doigts, disques d'itinéraire en laiton |
| Cotes (mm) | Disques Ø 110, réserve de 60 (local) ; un tour de roue vaut 1,9 m |
| Liaison | Câble tournant depuis la fourche |
| Mouvement | Avance continue, recalage en heurtant du bout de la roue une borne connue |
| Usure | Disques favoris brillants, poinçonnés d'un signe |
| Son | Grésillement fin, déclic à chaque carrefour |
| Défaillance | Bandage neuf : toutes les distances fausses d'un centième, il frappe à la porte voisine |

### BES-ROUL-FIAC-06 Capote et marchepied

| Champ | Valeur |
|---|---|
| Fonction | Abriter de la condensation, peser le client |
| Matière | Toile goudronnée, arceaux de fer, marche de tôle sur fléau |
| Cotes (mm) | Cinq arceaux, ouverture 1 100 ; marche 500 × 250 |
| Liaison | Compas articulés ; fléau tringlé au cahier de cames |
| Mouvement | Capote de fermée à haute en 3 s |
| Usure | Toile cassante aux plis, marche creusée |
| Son | Claquement de voile raide |
| Défaillance | Compas tordu : un flanc s'affaisse |

## 6. Expression

Quatre canaux (R-B05) : **capote** (haute, rabattue, frémissante), **tambour** (il tictaque, se tend ou se vide), **lanterne** à deux volets, **assiette** sur les ressorts à lames.

- **Peur** : capote refermée, ressort serré prêt à bondir.
- **Joie** : petits reculs élastiques, capote qui bat.
- **Fatigue** : ressort vide, départ poussif, il demande au passager de pousser du pied.

## 7. Comportement et vie sociale

Il parle par volets et crans de cliquet, en phrases courtes, et argumente le tarif : 0,6 th la course (local), poinçonné sur son livret et celui du client. Un fiacre sait qui sort, à quelle heure, de chez qui. Les habitués achètent son silence en burettes d'huile (K-A09). Aux Arcades il coupe l'échappement et file sur le seul ressort, sur les dix mètres qui précèdent la porte.

## 8. Trois individus

- **Carillon** : il ramène depuis neuf ans le même vieux [veilleur](../gabarits/veilleurs-de-nuit.md) dont le compte-pas est faussé. Il la fait à perte : plus un poinçon depuis la troisième année.
- **Troisième-Rue** : des disques effacés par une chute, il n'en sait plus qu'un. Quelle que soit la demande, il passe d'abord par cette rue, puis demande le chemin.
- **Bec-de-Lampe** : son tambour vient d'un grand ascenseur et pousse bien plus fort que le corps ne supporte. Il démarre en se cabrant et les [Souffleurs](../../societe/factions/souffleurs.md) le louent pour cela.

## 9. Pannes et mort

Lame fatiguée après environ 20 000 détentes (local), griffes usées, gel de la bonbonne. Il meurt barillet d'esprit arrêté, souvent capote baissée au fond d'une impasse. Sa lame de traction est alors récupérée la première : c'est la pièce qui vaut le plus.

## 10. Pour la 3D

- Générateurs : spirale paramétrique, engrenages, ressorts à lames ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04).
- Cycles : freinage (tambour qui se serre), départ (spires qui s'ouvrent, assiette qui se cabre), capote.
- Plan idéal : gros plan sur le flanc pendant une descente, les spires se resserrent ; coupe sur le départ sans un bruit de vapeur.
