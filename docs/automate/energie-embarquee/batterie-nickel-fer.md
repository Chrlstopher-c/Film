# AUT-NRJ-BATT Batterie nickel-fer

Sous-système : [énergie embarquée](README.md). Constantes : K-E10 à K-E12, K-C02, K-M06, K-M07, K-P02, K-P03, K-P05. Règles : R-M01, R-M06, R-M08, R-M09, R-S02.

## 2. Fonction

La batterie alimente les moteurs fins (R-M06), l'œil et les organes : 45 W et 12 W en moyenne (K-E11). C'est une caisse de 12 kg qui glisse dans un coffre à gauche du dos, de l'autre côté de la couture par rapport à la cuve, et que le postier remplace en un échange de 90 s (K-P02), dont 70 s sans courant. On se présente au poste de dos. Source : la charge au râtelier, un peu la [dynamo](dynamo-d-echappement.md). Rejet : de l'hydrogène et une buée de potasse. Entretien : le postier pour l'eau, l'Ouvré pour les lames (R-M01).

## 3. Principe et calcul

Le couple fer et nickel dans la potasse est choisi parce qu'il survit à tout : décharge complète, secousses, années de négligence. Il est lourd et charge mal, ce qui convient à qui le vend.

- Tension : 20 éléments × 1,2 V = 24 V. Énergie : 24 V × 12,5 Ah = 300 Wh (K-E10), soit 25 Wh/kg.
- Courant moyen : 57 W / 24 V = 2,4 A. Autonomie : 300 / 57 = 5,26 h, soit K-E12.
- Masse : 20 éléments de 0,52 kg = 10,4 kg ; caisse, barrettes, verrou 1,6 kg. Total 12 kg (K-C02).
- Charge : 460 Wh absorbés pour 300 rendus (K-P05). À 1,65 V par élément en moyenne (local), cela fait 13,9 Ah absorbés sur 7 h, soit 2,0 A moyens : la ligne part à 2,5 A (K-P03) et le rhéostat du râtelier baisse en fin de charge. Rendement en ampères-heures 90 %, en énergie 65 %.
- Gaz : les 1,4 Ah excédentaires décomposent l'eau, environ 0,5 g par élément, 9,7 g et 12 L d'hydrogène par batterie et par charge (local, loi de Faraday). Douze batteries au râtelier dégagent près de 150 L : le poste est ouvert à tous les vents pour cette raison.
- Eau : 25 mL de réserve au-dessus des plaques (local) donnent une cinquantaine de charges avant de découvrir les plaques.

La cuve, à 40 mm de l'autre côté de la rainure, laisse fuir au moins 140 W (K-E08) : une feuille de mica percée, au flanc de la loge, en laisse passer assez pour garder la potasse au-dessus de 0 °C. C'est la raison du voisinage, cuve à droite, caisse à gauche.

Le courant ne doit jamais s'établir sur les lames pendant qu'elles glissent : un arc près d'évents qui soufflent de l'hydrogène ferait sauter la loge. D'où un interrupteur que seul le verrou ferme, après que les lames sont en place.

## 4. Pièces

### AUT-NRJ-BATT-01 Élément

| Champ | Valeur |
|---|---|
| Fonction | Stocker 15 Wh à 1,2 V |
| Matière | Bac d'acier nickelé, plaques à pochettes d'acier perforé (fer et nickel), potasse |
| Cotes (mm) | 30 × 60 × 180 (local) ; 0,52 kg |
| Liaison | Deux rangs de dix, barrettes d'acier nickelé sous écrous carrés, cales d'émail |
| Mouvement | Le bac gonfle de 0,3 mm en charge |
| Usure visible | Sels blancs grimpants autour des bornes, bac repeint avec un ancien numéro visible dessous |
| Son | Pétillement en charge |
| Défaillance | Plaques découvertes : élément qui chauffe, batterie qui rend moitié moins |

### AUT-NRJ-BATT-02 Caisse

| Champ | Valeur |
|---|---|
| Fonction | Porter les éléments et encaisser l'échange deux à trois fois par jour |
| Matière | Tôle d'acier de 0,5 mm nervurée, cornières, patins de bronze |
| Cotes (mm) | 330 × 140 × 230 (local) ; rivets Ø 3, pas 9 (K-M06) |
| Liaison | Coulisse sur les rails de loge ; poignée en U sur la face arrière |
| Mouvement | Translation de 330 mm |
| Usure visible | Angles bosselés, plaque émaillée de série et « Propriété de la Fonderie » (R-S02), marques de craie de râtelier |
| Son | Raclement, puis butée pleine |
| Défaillance | Caisse voilée par une chute : elle entre à moitié et le verrou refuse de tourner |

### AUT-NRJ-BATT-03 Loge et rails

| Champ | Valeur |
|---|---|
| Fonction | Guider la caisse et la détromper |
| Matière | Fer noirci, rails d'acier frotté, écran de mica percé du côté de la cuve |
| Cotes (mm) | Rails 340 ; jeu 0,8 ; entrée évasée à 15° ; mica 1 mm (local) |
| Liaison | Quatre vis fendues (K-M05) au [berceau dorsal](../ossature/cage-et-berceau-dorsal.md) |
| Mouvement | Fixe ; un volet à ressort se rabat derrière la caisse absente |
| Usure visible | Deux traits d'acier brillant dans un trou noir |
| Son | Claquement du volet à vide |
| Défaillance | Rail tordu : les lames entrent de biais et brûlent |

### AUT-NRJ-BATT-04 Verrou quart de tour

| Champ | Valeur |
|---|---|
| Fonction | Tirer la caisse à fond, la retenir, commander l'interrupteur et remettre à zéro le [compteur](trois-cadrans-et-modes-degrades.md) |
| Matière | Tige et tête en marteau d'acier au creuset, rampe de bronze, poignée de laiton |
| Cotes (mm) | Tige Ø 12 ; marteau 24 × 8 ; rampe tirant de 3 ; poignée 90 (local) |
| Liaison | Sur la face de la loge ; le marteau passe dans une fente de la caisse |
| Mouvement | Quart de tour : horizontal ouvert, vertical fermé ; rondelles élastiques qui maintiennent l'appui |
| Usure visible | Poignée polie, secteur rayé en arc sur la tôle |
| Son | Deux temps : le choc de la came, puis le claquement du couteau |
| Défaillance | Rampe usée : la caisse bat à chaque pas, les moteurs hoquettent |

La poignée verticale se voit de dix mètres : on sait dans la rue si le voisin est bien fermé.

### AUT-NRJ-BATT-05 Contacts à lames

| Champ | Valeur |
|---|---|
| Fonction | Passer le courant entre caisse et loge sans vis à manœuvrer |
| Matière | Lames de laiton 70/30 (K-M07) sur la caisse, mâchoires de bronze phosphoreux sur la loge, isolants de porcelaine |
| Cotes (mm) | Lame positive 14 × 1,5, négative 10 × 1,5 ; engagement 15 ; serrage 20 N par face (local) |
| Liaison | Deux lames au fond de la caisse, câbles de cuivre de 6 mm² côté loge |
| Mouvement | Les mâchoires s'écartent de 1,5 à l'enfichage et essuient la lame |
| Usure visible | Deux bandes dorées sur la lame, le reste terni ; piqûres noires après un arc |
| Son | Crissement gras à l'engagement |
| Défaillance | Mâchoire détendue : échauffement, odeur de potasse et de métal chaud, doigts lents |

La différence de largeur interdit d'entrer la caisse à l'envers. À 10 A de pointe (local), la chute de tension aux lames reste de quelques centièmes de volt.

### AUT-NRJ-BATT-06 Couteau d'isolement et lame fusible

| Champ | Valeur |
|---|---|
| Fonction | N'ouvrir le courant qu'une fois la caisse en place ; couper un court-circuit |
| Matière | Couteau de cuivre, boîte d'émail close, fusible en lame de plomb et d'étain |
| Cotes (mm) | Course 8 ; fusible 20 A, longueur 40 (local) |
| Liaison | Poussé par une bielle depuis les vingt derniers degrés du verrou |
| Mouvement | Bascule à ressort, fermeture et ouverture brusques quelle que soit la main |
| Usure visible | Hublot de verre enfumé ; un fusible de rechange sous un clip |
| Son | Claquement net, distinct de celui du verrou |
| Défaillance | Fusible fondu : tout s'éteint d'un coup, seul le balancier de l'esprit continue |

### AUT-NRJ-BATT-07 Bouchon à évent

| Champ | Valeur |
|---|---|
| Fonction | Laisser sortir le gaz, retenir la potasse, permettre l'appoint |
| Matière | Acier nickelé, bille d'émail, chicane |
| Cotes (mm) | Filetage Ø 18 ; évent Ø 2 ; bille Ø 5 (local) |
| Liaison | Vissé sur chaque élément, vingt par caisse |
| Mouvement | La bille se soulève sous le gaz et retombe quand la caisse bascule |
| Usure visible | Croûte blanche, un bouchon dépareillé en laiton |
| Son | Vingt tout petits crachotements désaccordés |
| Défaillance | Évent bouché : bac ventru, caisse qui coince |

L'appoint se fait à l'eau de condensat, distillée par la ville elle-même (voir [condenseur](../vapeur-et-echappement/condenseur-et-retour-d-eau.md)).

## 5. Montage dans l'ordre

1. Ranger les vingt éléments et leurs cales, poser les barrettes en série, vérifier la polarité.
2. Remplir de potasse au repère, visser les évents.
3. Poser les lames de fond, fermer la caisse, riveter la plaque de série.
4. Monter rails, mâchoires et mica dans la loge.
5. Monter verrou, bielle et couteau ; vérifier que le couteau reste ouvert tant que la poignée n'a pas dépassé 70°.
6. Charger au râtelier avant le premier enfichage.

## 6. Pannes et réparation de fortune

- **Élément mort.** Le ponter d'une barrette : 22,8 V, tout marche un peu plus lentement, 285 Wh.
- **Lame brûlée.** La dresser à la lime de la [trousse](../entretien-et-pannes/trousse-de-l-ouvre.md), verrou ouvert.
- **Fusible fondu.** Jamais de fil à la place ; certains le font, et la loge leur saute au dos.
- **Verrou lâche.** Glisser une rondelle élastique de plus.

La charge est décrite au [râtelier](../../energie/poste-de-recharge/ratelier-a-batteries.md), le geste au [rituel des quatre minutes](../../energie/poste-de-recharge/rituel-des-quatre-minutes.md).

## 7. Pour la 3D

- Générateurs : tôle, rivets, vis ; un seul élément instancié vingt fois, avec variation de salissure (R-P04).
- Niveau de détail : lames, évents et plaque à 10 cm ; loge et poignée à 1 m.
- Animation : poignée 90° en 0,6 s ; couteau 8 mm en 0,05 s sur les vingt derniers degrés ; caisse 330 mm en 1,2 s avec à-coup d'inertie des 12 kg ; œil éteint et doigts figés entre les deux claquements.

## 8. Un détail qui raconte

Les caisses passent d'un corps à l'autre. Sous la poignée de l'une d'elles, une croix est rayée à la pointe. Le 0417 la cherche à chaque échange. Celle qui porte la croix tient mal la charge depuis l'hiver ; il l'a marquée pour la reconnaître, et la paie 2 th comme les autres quand elle lui revient.
