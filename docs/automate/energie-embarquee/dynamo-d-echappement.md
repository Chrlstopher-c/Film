# AUT-NRJ-DYN Dynamo d'échappement

Sous-système : [énergie embarquée](README.md). Constantes : K-E05, K-E15, K-C06, K-M01 à K-M07. Règles : R-M01, R-M02, R-M03, R-M04, R-M09.

## 2. Fonction

Le [multiplicateur](multiplicateur-hydraulique.md) travaille sans détente : chaque inversion jette une bouffée de vapeur encore vive. La dynamo pose un moulin sur ce rejet avant la cheminée de fer (K-C06). Elle rend au plus 30 W pendant l'effort (K-E15), 5 % de la pointe (K-E05). Elle ne recharge pas la batterie : elle la soulage. Source : l'échappement. Produit : du courant continu. Rejet : vapeur détendue, sifflement, gouttes. Entretien : balais et graisse (R-M01).

## 3. Principe et calcul

**Vapeur disponible.** À pleine puissance, 4,75 g/s (K-E06). Les bouffées se lissent dans un pot à environ 1,3 bar, puis se détendent jusqu'à l'air. Chute isentropique de 1,3 à 1,013 bar avec un titre initial de 0,896 : 38 kJ/kg (tables, local). Puissance théorique : 4,8 g/s × 38 = 182 W.

**Turbine.** Jet à √(2 × 38 000) = 276 m/s. Une roue lente n'en tirerait rien : il faut de la vitesse périphérique. Ø 100 mm à 12 000 tr/min donne 63 m/s, soit 0,23 fois le jet, rendement retenu 30 % (local) : 55 W à l'arbre.

**Chaîne.** Engrènement droit 96 % (K-M04), génératrice 65 % (local) : 55 × 0,96 × 0,65 = 34 W. Le régulateur à boules écrête à 30 W. La récupération reste très inférieure à ce que la vapeur contenait (R-M04).

**Réduction.** Module 1 (K-M01), pignon de 12 dents sur la turbine, roue de 48 sur la génératrice (K-M03). Diamètres primitifs 12 et 48 mm, entraxe a = 1 × (12 + 48) / 2 = 30 mm (K-M02). La génératrice tourne à 3 000 tr/min, en sens inverse de la turbine (R-M03). Vitesse au primitif 7,5 m/s ; à 55 W, l'effort sur la dent est d'environ 7 N.

**Tension.** En charge au râtelier, un élément monte bien au-delà de 1,2 V : une génératrice de 26 V (local) ne peut pas charger la batterie. Elle fournit environ 1,15 A, moins que les 2,4 A moyens consommés : elle prend une part de la dépense et la batterie donne le reste. Sous sa tension, un conjoncteur la débranche, sinon la batterie la ferait tourner en moteur.

**Bilan.** Sur 12 h, les 4,3 charges consacrées au travail (voir [le bilan](README.md)) donnent 115 Wh de travail (K-E04), dont la dynamo rend 5 % (K-E15), soit 5,8 Wh. Six minutes d'autonomie gagnées par jour. En économie, débit et pression plus bas, environ 18 W (local).

## 4. Pièces

### AUT-NRJ-DYN-01 Pot à bouffées

| Champ | Valeur |
|---|---|
| Fonction | Recevoir les coups d'échappement et les changer en souffle régulier |
| Matière | Fer noirci riveté, le pot de détente des [cheminées dorsales](../vapeur-et-echappement/cheminees-dorsales.md) ; clapet de sûreté de laiton |
| Cotes (mm) | Ø 90 × 240, 1,5 L ; clapet à 2 bar (local) |
| Liaison | Sous la platine des cheminées ; arrivée du tiroir par un tube Ø 22, bride démontable |
| Mouvement | Les flancs martelés vibrent à chaque coup |
| Usure visible | Tôle recuite bleu-brun à l'arrivée, coulures de rouille sous la purge |
| Son | Basse creuse à 3 coups par seconde |
| Défaillance | Virole percée : jet latéral, turbine muette |

### AUT-NRJ-DYN-02 Tuyère

| Champ | Valeur |
|---|---|
| Fonction | Donner sa vitesse à la vapeur et la viser sur les augets |
| Matière | Bronze tourné |
| Cotes (mm) | Col Ø 7, longueur 30, inclinaison 20° sur le plan de la roue (local) |
| Liaison | Vissée au carter, joint de cuivre recuit |
| Mouvement | Fixe |
| Usure visible | Bec érodé en biseau par les gouttes |
| Son | Sifflement qui porte le plus loin de tout le dos |
| Défaillance | Calamine au col : la turbine peine, le pot monte en pression et les pompes ralentissent |

### AUT-NRJ-DYN-03 Roue à augets

| Champ | Valeur |
|---|---|
| Fonction | Prendre l'impulsion du jet |
| Matière | Disque d'acier, augets de laiton 70/30 rivés |
| Cotes (mm) | Ø 100, 36 augets de 10 × 8, rivets Ø 3 (K-M06) ; arbre Ø 6 ; jeu 0,5 |
| Liaison | Entre deux paliers de bronze phosphoreux à bague d'huile ; pignon taillé dans l'arbre |
| Mouvement | Jusqu'à 12 000 tr/min ; continue 8 s après la dernière bouffée (local) |
| Usure visible | Augets piqués, un auget neuf plus jaune que les autres |
| Son | Montée aiguë, puis longue plainte descendante |
| Défaillance | Auget arraché : balourd, tout le dos tremble, choc dans le carter |

Le carter est fendu d'une grille sur sa moitié haute : on voit la roue devenir un disque flou.

### AUT-NRJ-DYN-04 Train 12/48

| Champ | Valeur |
|---|---|
| Fonction | Ramener 12 000 tr/min à 3 000 |
| Matière | Pignon d'acier au creuset, roue de bronze phosphoreux |
| Cotes (mm) | Module 1 ; 12 et 48 dents ; largeur 8 ; entraxe 30 ; angle de pression 14,5° (K-M03) |
| Liaison | Pignon sur l'arbre de turbine, roue clavetée sur l'arbre de génératrice |
| Mouvement | Sens opposés |
| Usure visible | Flancs brillants, bronze qui s'use avant l'acier, gouttes d'huile projetées |
| Son | Chant d'engrenage à 2 400 chocs de dents par seconde, à peine audible sous la tuyère |
| Défaillance | Dent cassée : crécelle, puis roue folle et turbine emballée |

### AUT-NRJ-DYN-05 Génératrice à balais

| Champ | Valeur |
|---|---|
| Fonction | Produire 26 V et 30 W au plus |
| Matière | Inducteurs à aimants d'acier, induit bobiné de cuivre isolé à l'émail, collecteur à lames séparées par du mica, balais de charbon aggloméré |
| Cotes (mm) | Induit Ø 40 × 45 ; collecteur Ø 22, 16 lames ; balais 6 × 8 × 16 (local) |
| Liaison | Carcasse boulonnée au carter par trois vis fendues ; deux câbles vers le conjoncteur |
| Mouvement | 3 000 tr/min |
| Usure visible | Poussière noire sous les balais, collecteur cuivré et rayé |
| Son | Bourdon et crépitement d'étincelles bleues visibles par un regard |
| Défaillance | Balais usés : étincelles en couronne, odeur d'émail cuit |

### AUT-NRJ-DYN-06 Régulateur à boules et dérivation

| Champ | Valeur |
|---|---|
| Fonction | Tenir 30 W et empêcher l'emballement à vide (K-E15) |
| Matière | Deux masselottes de laiton, manchon d'acier, clapet de bronze |
| Cotes (mm) | Masselottes Ø 7 ; écartement 14 à 24 ; dérivation Ø 8 (local) |
| Liaison | En bout d'arbre de génératrice ; tringle vers un clapet entre pot et cheminée |
| Mouvement | Les boules s'écartent, le manchon glisse de 4, la vapeur contourne la turbine |
| Usure visible | Tringle rectifiée à la main, plomb de réglage |
| Son | Un second souffle, plus grave, quand la dérivation s'ouvre |
| Défaillance | Tringle grippée : la turbine hurle, les augets partent |

### AUT-NRJ-DYN-07 Conjoncteur

| Champ | Valeur |
|---|---|
| Fonction | Relier la génératrice seulement quand elle dépasse la tension de la batterie |
| Matière | Électroaimant de cuivre émaillé, armature de fer doux, contacts d'argent, ressort |
| Cotes (mm) | Boîtier 40 × 30 × 25 sous couvercle de verre ; course 1,5 (local) |
| Liaison | Entre génératrice et couteau de la [batterie](batterie-nickel-fer.md) |
| Mouvement | Armature qui claque à la fermeture et retombe quand le courant s'inverse |
| Usure visible | Contacts noircis, coups de lime fine répétés sur l'argent |
| Son | Petit « clac » au début et à la fin de chaque effort |
| Défaillance | Contacts soudés : la batterie fait tourner la génératrice à l'arrêt, le 0417 se vide en ronronnant |

C'est le bruit qui trahit qu'il va se mettre au travail : un claquement au bas du dos, avant le premier geste complet.

## 5. Montage dans l'ordre

1. Emmancher la roue, équilibrer sur deux couteaux jusqu'à ce qu'elle s'arrête n'importe où.
2. Poser les paliers, vérifier le jeu des augets.
3. Monter la génératrice, caler l'entraxe de 30 mm, contrôler la denture à la feuille de clinquant.
4. Poser tuyère, pot, dérivation et régulateur.
5. Câbler le conjoncteur, batterie débranchée.
6. Régler à 30 W sur le banc de la Fonderie et plomber.

## 6. Pannes et réparation de fortune

- **Balais courts.** Les caler d'une rondelle derrière le ressort.
- **Auget perdu.** Retirer l'auget opposé pour rééquilibrer : on perd du rendement, on garde la roue.
- **Contacts soudés.** Les séparer d'une lame, puis retirer un fil tant qu'ils ne sont pas dressés.
- **Turbine bloquée par le gel.** La dérivation est ouverte à l'arrêt ; la première bouffée tiède la libère. Ne jamais forcer à la main.

Graissage au [plan de graissage](../entretien-et-pannes/plan-de-graissage.md), pannes au [catalogue](../entretien-et-pannes/catalogue-des-pannes.md).

## 7. Pour la 3D

- Générateurs : engrenages module 1, rivets, augets instanciés (R-P04).
- Niveau de détail : augets, dents et étincelles à 10 cm ; pot à 1 m ; panache intermittent à 10 m.
- Animation : turbine à flou de rotation ; rapport -1/4 sur la génératrice ; décroissance sur 8 s ; boules pilotées par la vitesse ; conjoncteur en tout ou rien.

## 8. Un détail qui raconte

L'auget le plus jaune a été taillé dans le pavillon d'un crieur refondu. Il porte encore, à l'envers, trois lettres estampées. Posé par les [souffleurs](../../societe/factions/souffleurs.md) une nuit de l'an passé sans tampon, donc greffe illégale. À 12 000 tours, personne ne peut le lire.
