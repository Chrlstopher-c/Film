# VIL-TRANS-RUE Rues et règles de circulation

## 1. Fonction

Une rue de Hautfourneau reçoit dans la même largeur un scarabée de 35 mm, des gabarits, des fiacres, un tramway de 14 m et, certains jours, une rame de houille de 28 m. Elle porte aussi les conduites qui chauffent. La voirie doit les séparer par la hauteur et la largeur, puis régler ce qui reste : les carrefours, où la brume de l'Étage de Cendre limite la vue à 90 m, et à 40 en Purge (K-V05).

## 2. Principe : qui s'arrête le plus court cède

En 69 (local), au carrefour des Trois-Marteaux, un tramway sur chaussée givrée traversa une file de porteurs qui avait « la droite ». L'aiguilleuse Bertille, dite la Nouée parce qu'elle mesurait les freinages avec un câble noué à chaque mètre, proposa que la priorité ne suive ni le rang ni l'arrivée, mais la distance d'arrêt. La Fonderie l'adopta : un porteur broyé est une dette perdue. Les porteurs y perdent du temps à chaque croisement, et ce temps leur coûte de la vapeur.

Distance d'arrêt : d = v × t + v² / (2a), avec t le temps que la came de croisement met à serrer.

| Mobile | v (m/s) | a (m/s², local) | t (s) | d |
|---|---|---|---|---|
| Gabarit marchant | 1,2 | 1,5 | 0,6 | 1,2 m |
| [Fiacre](../../bestiaire/rouleurs/fiacres-a-ressort.md) | 3 | 1,5 | 0,6 | 4,8 m |
| [Coursier](../../bestiaire/gabarits/coursiers.md), givre | 4 | 1,5 | 0,6 | 7,7 m |
| [Tramway](../../bestiaire/rouleurs/tramways.md) | 4 | 1,0 | 1,0 | 12 m |
| [Convoi minier](../../bestiaire/rouleurs/convoi-minier.md) à plat | 5 | 0,4 | 1,5 | 39 m |

En Purge, le convoi s'arrête à 1 m de la limite de vue : à l'Étage de Cendre il passe alors au pas, cloche battante.

Règles qui complètent celle de la Nouée : on tient sa droite, sens des doubles voies des Galeries posées en 18 (local) ; un porteur chargé à genoux rochetés ne repart pas deux fois, on le contourne ; la menuaille n'a aucun droit et tout le monde évite d'en écraser, puisqu'elle ramasse la limaille.

**Largeurs (local).** Venelle 2,4 m, gabarits en file. Rue 6 m, deux files par sens. Rue à tramway 9 m : deux voies, trottoirs de 1,9 m, dont 1,1 pris par la dalle d'un [poste](../../energie/poste-de-recharge/facade-et-borne.md). Chaussée lourde 16 m, pour les convois et la voirie.

**Débit.** Une file de gabarits à 1,2 m/s, un tous les 1,5 m, passe 2 900 corps par heure. À la relève, 350 000 des 700 000 actifs (K-N08) se déplacent en une heure : il faut l'équivalent de 120 files dans la ville. Les rues de 6 m qui mènent aux Presses saturent.

**Hauteurs.** Jusqu'à 0,35 m, la menuaille au caniveau. Jusqu'à 3 m, gabarits et charges de porteurs. Jusqu'à 3,2 m, l'enveloppe du tramway à cheminée couchée. Au-dessus de 6 m, volants et lampes. Un colosse n'entre que dans une rue à dalles, vidée sur arrêté.

**Cinq questions (R-M01).** Source : poids des mobiles sur les dalles, courant 110 V des lampes. Transformation : fléaux et tringles. Mouvement : bras, gongs, volets. Rejet : bruit, eaux de fonte. Entretien : la voirie la nuit, un aiguilleur de carrefour le jour.

## 3. Pièces

### VIL-TRANS-RUE-01 Chaussée de cendre et pavés
| Champ | Valeur |
|---|---|
| Fonction | Porter roues et sabots, évacuer l'eau |
| Matière | Cendre et mâchefer damés ; pavés de basalte à six pans aux carrefours |
| Cotes (mm) | 200 de cendre ; pavés 250 entre plats ; bombement de 2 % vers les caniveaux |
| Liaison | Bordures de fonte boulonnées entre elles |
| Mouvement | Se gonfle au gel, se creuse au dégel |
| Usure visible | Ornières, pavés arrondis, plaques neuves plus noires |
| Son | Crissement sur la cendre, claquement sec sur le basalte |
| Défaillance | Nid-de-poule sur conduite percée : fumée au sol et boue chaude |

Le [Dameur](../../bestiaire/rouleurs/rouleaux-et-balayeuses.md) refait la surface. Là où passent les colosses, on pose à la place les [dalles de voie portante](../strates/etage-de-cendre.md) en fonte.

### VIL-TRANS-RUE-02 Caniveau à menuaille
| Champ | Valeur |
|---|---|
| Fonction | Drainer et donner à la menuaille sa propre voie |
| Matière | Auge de fonte, grilles à barreaux, ponts de tôle aux portes |
| Cotes (mm) | 200 × 350 ; barreaux espacés de 25 |
| Liaison | Scellée contre la bordure, pente de 1 % vers l'égout |
| Mouvement | Eau de fonte le jour, gel la nuit |
| Usure visible | Sillons brillants tracés par les rats, grilles tordues |
| Son | Trottinement de laiton, gouttes |
| Défaillance | Grille bouchée de limaille : la rue devient un bassin, puis une glace |

### VIL-TRANS-RUE-03 Couloir des « à 4 »
| Champ | Valeur |
|---|---|
| Fonction | Laisser passer contre le mur tiède ceux dont la cuve est à 4 bar (K-E02) |
| Matière | Bande de tôle striée le long du Capillaire calorifugé, liseré émaillé |
| Cotes (mm) | Large de 700 ; liseré de 40 |
| Liaison | Vissée sur la bordure du mur qui porte la conduite |
| Mouvement | Une file à pas lent, dans les deux sens |
| Usure visible | Paroi lustrée à hauteur d'épaule |
| Son | Soufflets courts, peu de paroles |
| Défaillance | Capillaire coupé : le couloir devient le bord le plus froid de la rue et personne ne le sait avant d'y être |

On lit le droit d'entrée sur le manomètre de poitrine. Le mur coupe surtout le vent : une bise double la perte à chaud. Qui y marche avec une aiguille à 10 se fait pousser dehors.

### VIL-TRANS-RUE-04 Borne de garde
| Champ | Valeur |
|---|---|
| Fonction | Empêcher une roue de raser un mur ou un poste |
| Matière | Fonte pleine à chapeau de bronze, numéro frappé |
| Cotes (mm) | Ø 250, haute 600, enterrée 500 |
| Liaison | Coulée dans un dé de brique |
| Mouvement | Aucun ; une borne sur dix est creuse et abrite un purgeur |
| Usure visible | Chapeau poli par ceux qui s'y assoient, flancs entaillés par les moyeux |
| Son | Tintement quand un fiacre la touche pour recaler son compte-rues |
| Défaillance | Borne déplacée par un choc : les fiacres comptent faux jusqu'à la clôture de la fournée |

### VIL-TRANS-RUE-05 Dalle annonciatrice et bras de carrefour
| Champ | Valeur |
|---|---|
| Fonction | Annoncer un lourd avant qu'on le voie |
| Matière | Dalle de tôle sur fléau, tringle tubulaire sous fourreau, compensateur, bras émaillé, gong |
| Cotes (mm) | Dalle 1 200 × 2 000, seuil 3 t ; placée 40 m avant le carrefour |
| Liaison | Tringle en deux moitiés renversées par un balancier ; bras sous le [timbre de carrefour](../strates/etage-de-cendre.md) |
| Mouvement | La dalle descend de 30, le bras tombe ; un contrepoids relève en 8 s |
| Usure visible | Dalle brillante, émail craquelé |
| Son | Trois coups de gong espacés |
| Défaillance | Glace sous la dalle : silence, et le bras ne tombe pas |

Une tringle d'un bloc de 40 m bougerait de 22 mm entre −25 et 20 °C, pour une course de 30 : d'où le balancier. Des gabarits sautent à deux sur la dalle pour faire croire à un convoi ; ils pèsent 290 kg et n'y arrivent jamais, mais essaient.

### VIL-TRANS-RUE-06 Plaque de priorité
| Champ | Valeur |
|---|---|
| Fonction | Dire la règle à qui ne l'a pas en came |
| Matière | Tôle émaillée emboutie, lettres en relief |
| Cotes (mm) | 600 × 400 ; lettres de 40 |
| Liaison | Quatre vis à tête fendue (K-M05) sur le mât du bras |
| Mouvement | Aucun |
| Usure visible | Émail éclaté, suie dans les creux, essuyée à hauteur d'œil |
| Son | Vibre au passage d'un convoi |
| Défaillance | Rouillée : un nouveau venu passe devant un tramway |

Texte : « TU T'ARRÊTES VITE ? TU ATTENDS. » La came de croisement est gravée dans les corps de série VI et suivantes (local, 74). Les séries plus anciennes lisent la plaque, avec une demi-seconde de retard.

## 4. Montage, dans l'ordre

1. Poser les conduites et le calorifuge côté chaud.
2. Sceller bordures, caniveaux et égouts ; contrôler la pente à l'eau.
3. Damer la cendre en deux couches, paver les voies lourdes.
4. Poser les bornes, puis les dalles, tringles, bras.
5. Essayer chaque bras avec la Glaneuse, qui pèse juste au-dessus du seuil avec ses 3,2 t.
6. Visser les plaques.

## 5. Pannes et réparation de fortune

Bras muet : un porteur se poste au carrefour et frappe la conduite, deux coups par mobile annoncé, payé à la journée. Lampe morte : un [allumeur](../../bestiaire/volants/allumeurs-de-lampes.md) descend une lanterne sur son câble. Chaussée éventrée : une travée de fer jetée dessus, à une file. Grève de voirie : la neige réduit les rues de 6 m à 3, et les venelles se ferment les premières.

## 6. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : pavé hexagonal, ornières procédurales, grilles, bornes à numéros.
- Trois plans (R-D02) : caniveau animé au premier, file tiède au milieu, bras qui tombe au fond.
- Cycles : bras et gong, flux à deux vitesses, menuaille en essaim dans l'auge.
- Plan : caméra à 20 cm du sol, un scarabée traverse, l'ombre d'une cheminée de tramway passe sur lui, puis les trois coups.

## 7. Un détail qui raconte

Au carrefour des Trois-Marteaux, la dalle annonciatrice porte encore un câble à nœuds rivé sur sa tranche, raide de graisse. Il manque les trois derniers nœuds. Les vieux aiguilleurs disent que la Nouée les a coupés le jour où la Fonderie a voulu graver sa mesure à son propre nom.
