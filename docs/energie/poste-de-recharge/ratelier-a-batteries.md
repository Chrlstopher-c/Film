# ENE-POSTE-RAT Râtelier à batteries

Sous-système : [poste de recharge](README.md). Constantes : K-E10, K-P02 à K-P06, K-M01 à K-M04, K-N07. Règles : R-M01, R-M02, R-M03, R-M04, R-M07, R-M09.

## Fonction

Le râtelier charge douze caisses (K-P03) et les présente au dos du client. C'est une noria : douze berceaux sur deux chaînes, qui tournent comme des godets. Au lieu d'un bras qui soulève 12 kg à toutes les hauteurs, c'est le râtelier entier qui monte ou descend la case voulue ; il ne reste qu'à tirer et pousser à l'horizontale.

Cinq questions (R-M01). Source : ligne 110 V pour la charge, treizième caisse 24 V pour le mouvement. Transformation : courant en réaction chimique ; rotation de moteur en translation de chaîne. Mouvement : noria, tiroir-pousseur, aiguilles. Rejet : hydrogène, chaleur des rhéostats, buée de potasse. Entretien : le postier, eau tous les jours, chaîne chaque saison.

## Principe et calcul

**Charge.** Quatre lignes de trois caisses en série sur 110 V, 2,5 A au départ (K-P03). Une ligne compte 60 éléments : 81 V à plat, 99 V en moyenne, 108 V en fin de charge. Le rhéostat absorbe la différence : (110 − 81) / 2,5 = 11,6 Ω au début, 2 Ω à la fin, le courant tombant vers 1 A. Une caisse prend 13,9 Ah en 7 h et absorbe 460 Wh pour 300 rendus (K-P05) ; la ligne lui en livre 510, l'écart chauffe le rhéostat. Douze caisses en 7 h donnent 0,87 kW moyens pour 1,1 kW en pointe (K-P04), et 1,7 échange par heure (K-P06).

Trois berceaux voisins forment une ligne : ils ont reçu trois caisses à moins de deux heures d'écart. La plus ancienne surcharge un peu ; le nickel-fer le supporte, c'est pour cela qu'on l'a choisi.

**Noria.** Entraxe des berceaux 280 mm, chaîne de 12 × 280 = 3 360 mm au pas de 70. Pignons de 16 dents : diamètre primitif 70 / sin(180/16) = 358,8 mm. Entraxe des axes (3 360 − 16 × 70) / 2 = 1 120 mm. La branche montante présente une case à toute hauteur entre 0,45 et 1,57 m.

La boucle est équilibrée. Le pire balourd est une caisse manquante : 12 × 9,81 × 0,179 = 21 N·m.

**Entraînement.** Une case doit avancer en 2 s, soit 140 mm/s, donc 7,45 tr/min au pignon. Moteur à 3 000 tr/min : rapport 402. Vis à un filet sur roue de 40 dents (m 2), puis pignon de 12 sur roue de 120 (m 2, a = 2 × 132 / 2 = 132 mm) : rapport 400 (K-M01, K-M02). La vis sans fin, à 45 % (K-M04), ne se laisse pas entraîner à rebours : la noria chargée ne redescend jamais seule.

**Gaz.** Environ 12 L d'hydrogène par caisse et par charge, 20 L par heure pour le poste (local). Une cheminée grillagée au sommet suffit. Tout ce qui peut faire une étincelle est sous boîte.

## Pièces

### ENE-POSTE-RAT-01 Berceau

| Champ | Valeur |
|---|---|
| Fonction | Porter une caisse horizontale pendant le tour et la brancher |
| Matière | Fer plat riveté, rails d'acier frotté, mâchoires de bronze phosphoreux sur porcelaine |
| Cotes (mm) | Intérieur 142 × 232 × 340 ; rails jeu 0,8 |
| Liaison | Pendu par deux tourillons entre les chaînes ; galet de guidage en bas |
| Mouvement | Reste d'aplomb tout au long de la boucle |
| Usure visible | Rails brillants, sels blancs au fond, numéro de case frappé |
| Son | Tintement léger au passage des pignons |
| Défaillance | Tourillon grippé : le berceau bascule au sommet et la caisse pleure sa potasse |

### ENE-POSTE-RAT-02 Chaînes et pignons

| Champ | Valeur |
|---|---|
| Fonction | Transporter les douze berceaux |
| Matière | Maillons et rouleaux d'acier, pignons de fonte à denture taillée |
| Cotes (mm) | Pas 70 ; pignons Ø 358,8 de 16 dents ; entraxe 1 120 ; axes Ø 30 sur bronze |
| Liaison | Pignons hauts moteurs, pignons bas sur paliers coulissants à vis de tension |
| Mouvement | 140 mm/s, dans les deux sens |
| Usure visible | Graisse noire feutrée de cendre, dents crochues du côté le plus sollicité |
| Son | Cliquetis mat et régulier, un maillon neuf qui sonne plus clair |
| Défaillance | Chaîne allongée : un saut de dent, la case s'arrête 70 mm trop bas |

### ENE-POSTE-RAT-03 Collecteur à bagues

| Champ | Valeur |
|---|---|
| Fonction | Amener les quatre lignes à une chaîne qui tourne |
| Matière | Cinq bagues de laiton, balais en lames de cuivre feuilleté, boîte d'émail close |
| Cotes (mm) | Bagues Ø 120, largeur 12, entretoises de porcelaine 8 |
| Liaison | Sur l'arbre haut ; les câbles courent le long d'un maillon sur trois |
| Mouvement | Rotation avec l'arbre ; la charge est coupée avant tout mouvement |
| Usure visible | Bagues miroir avec un sillon, poussière verte au fond de la boîte |
| Son | Bourdonnement nul au repos, grattement en tournant |
| Défaillance | Balai cassé : une ligne entière cesse de charger sans que rien ne s'arrête |

### ENE-POSTE-RAT-04 Minuterie de case

| Champ | Valeur |
|---|---|
| Fonction | Compter les heures de courant de chaque caisse, car la potasse du nickel-fer ne change pas de densité et rien ne trahit la charge au regard |
| Matière | Disque émaillé moitié blanc moitié rouge, roue à rochet de laiton, électro-aimant |
| Cotes (mm) | Disque Ø 60 ; 42 dents, m 1 ; fenêtre de 20 |
| Liaison | Sur la joue avant du berceau ; poussée par une règle commune que bat le régulateur toutes les 10 minutes |
| Mouvement | Une dent par battement si le courant tient le cliquet engagé ; 42 dents font 7 h |
| Usure visible | Émail rayé par l'ongle de métal du postier qui le ramène à zéro |
| Son | Douze petits coups secs ensemble, six fois par heure |
| Défaillance | Cliquet collé : une caisse vide se déclare pleine |

### ENE-POSTE-RAT-05 Tiroir-pousseur

| Champ | Valeur |
|---|---|
| Fonction | Tourner le verrou, tirer la caisse morte, pousser la chargée |
| Matière | Chariot de fer sur galets de bronze, crochet et fourche d'acier au creuset |
| Cotes (mm) | Course 560 ; fourche pour poignée de 90 ; effort 150 N |
| Liaison | Glissière entre le râtelier et la borne, vis motrice 24 V, réglée en hauteur avec la case |
| Mouvement | Translation, plus un poignet à 90° |
| Usure visible | Crochet poli, chiffons de mailles noués contre les chocs |
| Son | Raclement, butée, puis le double claquement du verrou |
| Défaillance | Vis faussée : la caisse reste à mi-course, entre le client et le poste |

### ENE-POSTE-RAT-06 Rhéostats et éprouvette

| Champ | Valeur |
|---|---|
| Fonction | Régler les quatre lignes ; éprouver une caisse avant de la donner |
| Matière | Fil de maillechort sur tambours de porcelaine, voltmètre à aiguille, lames de charge |
| Cotes (mm) | Tambours Ø 80 × 240 ; résistance d'épreuve 5 Ω ; cadran Ø 90 |
| Liaison | Derrière une tôle percée, sous la cheminée |
| Mouvement | Curseurs poussés à la main du guichet ; aiguille qui plonge à l'épreuve |
| Usure visible | Porcelaine roussie, traits de craie sur les repères |
| Son | Grésillement de la poussière sur le fil chaud |
| Défaillance | Fil rompu : ligne morte ; odeur de métal chauffé avant la rupture |

L'épreuve tire 4,8 A pendant 5 s : sous 23 V, la caisse retourne en charge (local).

## Montage dans l'ordre

1. Poser arbres et paliers, régler l'aplomb.
2. Enfiler les chaînes, pendre les berceaux deux par deux, en vis-à-vis, pour garder l'équilibre.
3. Monter vis sans fin, roue et pignon droit ; tourner à la main un tour complet.
4. Câbler les lignes sur les maillons, fermer le collecteur.
5. Poser rhéostats et minuteries, puis le tiroir-pousseur.
6. Garnir, mettre toutes les minuteries au blanc.

## Pannes et réparation de fortune

- **Ligne morte.** Charger neuf caisses au lieu de douze.
- **Moteur de noria grillé.** La vis porte un carré de 9 mm : un inscrit de la file tourne la manivelle pendant que le client de la borne se fait recharger.
- **Caisse douteuse.** La croix rayée sous sa poignée ([batterie](../../automate/energie-embarquee/batterie-nickel-fer.md)) suffit à la faire éprouver deux fois.
- **Coupure de ligne.** Un disjoncteur ouvre pour que les caisses ne se vident pas dans le réseau ([alimentation](alimentation-du-poste.md)).

## Pour la 3D

- Générateurs : chaîne et pignons à denture juste, un seul berceau instancié douze fois (R-P04).
- Niveau de détail : minuteries et numéros à 10 cm ; boucle visible à travers une porte grillagée à 1 m.
- Animation : un seul paramètre de position pilote chaînes, berceaux et pignons (16 dents × 70 = 1 120 mm par tour) ; case en 2 s, départ et arrêt amortis ; les sens des deux brins sont opposés.

## Un détail qui raconte

La case 7 charge plus lentement que les autres depuis des années. Le postier n'y met que la caisse destinée à un client qu'il n'attend pas avant le lendemain. Personne ne lui a appris cela ; la came s'est creusée toute seule à force de répétition.
