# BES-FIX-HORL Horloges publiques

Sous-système : [Fixes](README.md). Constantes : K-B09, K-N07, K-E13, K-M01, K-M02, K-M03, K-M04, K-V01, K-V04, K-V05, K-A02, K-A03, K-C05. Règles : R-B03, R-B05, R-M01, R-M02, R-M03, R-M09, R-S01.

## 1. Nom, famille, code

Grande Aiguilleuse, famille des Fixes, code BES-FIX-HORL. On dit « la Vieille » quel que soit son âge. Plaque au pied : « HORL-V-0041, Propriété de la Fonderie ».

## 2. Métier, et pourquoi cette forme

Tenir l'heure d'un quartier et sonner la relève. La journée dure 12 heures (K-A02, K-A03) : qui tient l'heure tient la longueur du travail. L'Aiguilleuse n'est pas un cadran posé sur une tour, elle **est** la tour. Son poids moteur descend dans un fût, son balancier de 4 m occupe deux étages, son rouage un troisième, et quatre cadrans regardent les quatre rues (R-B03). Sans yeux, elle écoute par des cornets, et tous les porte-voix du quartier aboutissent chez elle.

## 3. Silhouette

Un fût étroit de brique et de fonte, renflé en haut par une tête cubique à quatre disques blancs. Au-dessus, une cloche à nu sous un arceau et un marteau levé. Au flanc, une fenêtre haute et mince où passe, toutes les deux secondes, l'éclair d'une lentille de laiton.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille, masse | 18 m ; 24 t avec la brique, 3,1 t de mécanisme (local) |
| Cadrans | 4 × Ø 2,4 m, émail |
| Balancier | période 4 s |
| Poids moteur | 900 kg, course 14 m |
| Puissance | 0,2 W consommés ; 250 W de remontage |
| Autonomie sans réseau | 7 jours, le poids remontant aussi son barillet (K-E13) |

**Balancier.** T = 2π √(L/g), soit L = g (T/2π)² = **3,98 m** pour 4 s.

**Réserve.** E = m g h = 900 × 9,81 × 14 = 124 kJ, 34 Wh. À 0,2 W, cela fait un peu plus de 7 jours. Le remontoir de 250 W, à rendement global 0,30 (vis sans fin 0,45 et pignons 0,96, K-M04, moteur 0,7 local), rend la journée dépensée en 4 minutes chaque soir et la réserve entière en 27. Quand un quartier est coupé, les Portes se taisent au bout de 30 h (K-E13) ; la Vieille sonne encore le sixième jour.

**Cinq questions (R-M01).** Source : un poids, remonté par le 110 V (K-N07). Transformation : rouage, échappement. Mouvement : aiguilles, marteau. Rejet : frottement, son. Entretien : le Régleur, gabarit assermenté de la Fonderie, deux fois par jour.

## 5. Anatomie

### BES-FIX-HORL-01 Balancier à gril

| Champ | Valeur |
|---|---|
| Fonction | Donner la seconde du quartier |
| Matière | Tiges d'acier et de laiton 70/30, lentille de laiton remplie de fonte, suspension à lames |
| Cotes (mm) | Longueur utile 3 980 ; 5 tiges d'acier Ø 14, 4 de laiton Ø 16 ; lentille Ø 520 |
| Liaison | Suspendu à une console scellée dans la brique, indépendante du plancher |
| Mouvement | Demi-oscillation en 2 s, amplitude 2° de part et d'autre |
| Usure visible | Lentille polie sur la tranche par des années de chiffon |
| Son | Un choc grave toutes les 2 s, qu'on sent dans les pieds |
| Défaillance | Tige grippée dans son guide : elle prend de l'avance au gel |

Une tige d'acier seule s'allonge de 11 millionièmes par degré : entre −9 et −25 °C (K-V04), l'horloge dériverait de 7,6 s par jour. Le gril fait descendre l'acier et remonter le laiton, qui se dilate 19 millionièmes. La compensation exige laiton/acier = 11/19 : **9,45 m** d'acier en série moins **5,47 m** de laiton donnent bien 3,98 m utiles.

### BES-FIX-HORL-02 Écrou de marche

| Champ | Valeur |
|---|---|
| Fonction | Allonger ou raccourcir le balancier |
| Matière | Acier, collerette de laiton graduée, goupille plombée |
| Cotes (mm) | Filetage M20, pas 2,5 (local), profil 55° (K-M05) ; course 180 |
| Liaison | Sous la lentille |
| Mouvement | Soixante-quatre tours à la clé à cliquet |
| Usure visible | Filets brillants sur 160 mm, là où un réglage honnête n'en userait que deux |
| Son | Cliquet rapide, à la relève seulement |
| Défaillance | Plomb brisé : l'horloge est déclarée fausse et le témoin suspect |

C'est la pièce du crime. 80 mm de longueur en trop ou en moins changent la marche de 1 %. À la relève du matin, le Régleur descend la lentille de 160 mm ; à celle du soir, il la remonte d'autant. La journée « de 12 heures » dure alors **12 h 07**, la nuit 11 h 53, et le compte des 24 heures reste juste. Aucun ciel ne le dément : à l'Étage de Cendre on voit à 40 m (K-V05), et les [constellations](../../cosmos/ciel-constellations-et-calendrier.md) ne donnent l'heure qu'au quart près. Les Ouvrés règlent leur balancier (K-C05) sur la Vieille : ils comptent avec le mensonge.

### BES-FIX-HORL-03 Échappement et rouage

| Champ | Valeur |
|---|---|
| Fonction | Laisser tomber le poids une dent à la fois |
| Matière | Roues de laiton, pignons d'acier, ancre à palettes d'acier trempé, paliers de bronze |
| Cotes (mm) | Roue d'échappement 30 dents, 1 tour en 120 s ; train z 12/60 et 12/72, module 2, entraxes 72 et 84 (K-M02, K-M03) |
| Liaison | Platines de laiton à piliers sur le deuxième plancher |
| Mouvement | Rapport 5 × 6 = 30 : l'arbre des minutes fait 1 tour par heure |
| Usure visible | Palettes marquées d'une facette, huile figée autour des pivots |
| Son | Tac clair sur le choc grave du balancier |
| Défaillance | Huile gelée : arrêt à la dernière heure juste, qu'on prend ensuite pour la vraie |

### BES-FIX-HORL-04 Minuterie et cadrans

| Champ | Valeur |
|---|---|
| Fonction | Porter les deux aiguilles sur le même axe |
| Matière | Roues de laiton, aiguilles de tôle à contrepoids, cadran d'émail sur cuivre |
| Cotes (mm) | z 20/60 puis 16/64, module 4 : les deux entraxes valent 160 |
| Liaison | Derrière chaque cadran, renvoi par arbre et couple conique depuis le rouage central |
| Mouvement | 3 × 4 = 12 : l'aiguille des heures tourne dans le même sens que celle des minutes, douze fois moins vite (R-M03) |
| Usure visible | Émail éclaté au bas, coulures de rouille sous l'axe |
| Son | Grincement des contrepoids par grand vent |
| Défaillance | Givre sur une aiguille : un cadran contredit les trois autres |

### BES-FIX-HORL-05 Marteau et cloche

| Champ | Valeur |
|---|---|
| Fonction | Sonner la relève |
| Matière | Bronze coulé, marteau d'acier, roue à chaperon |
| Cotes (mm) | Cloche Ø 900, environ 420 kg (local) ; marteau 9 kg |
| Liaison | Second poids et second rouage, à part de celui de l'heure |
| Mouvement | La roue à chaperon compte les coups ; un volant à ailettes les espace de 2 s |
| Usure visible | Deux taches jaunes aux points de frappe |
| Son | Un coup long qui porte par-dessus les [Presses](../../ville/strates/presses.md) |
| Défaillance | Volant cassé : les coups partent en rafale, et le quartier croit à une alarme |

### BES-FIX-HORL-06 Couronne de cornets

| Champ | Valeur |
|---|---|
| Fonction | Entendre |
| Matière | Tôle de laiton, membranes de clinquant |
| Cotes (mm) | 8 cornets Ø 300 ; tubes Ø 25 jusqu'à la chambre pensante |
| Liaison | Sous les cadrans, un par demi-rue |
| Mouvement | Volet obturateur sur chaque tube |
| Usure visible | Grillages bourrés de suie, sauf celui de la taverne, toujours propre |
| Son | Aucun : c'est le seul organe muet |
| Défaillance | Nid de [phalènes de suie](../menuaille/phalenes-de-suie.md) : elle devient sourde d'un côté et invente ce qui manque |

## 6. Expression (R-B05)

Quatre canaux : la **grande aiguille** qu'elle peut faire trembler dans son jeu, les **lampes** derrière les cadrans, la **cadence** du marteau, les **volets** de cornets.

- **Peur** : les volets se ferment un à un, les lampes baissent, le marteau reste levé sans retomber.
- **Joie** : un soir de fête, les quatre aiguilles frétillent ensemble et la lampe passe d'un cadran à l'autre.
- **Fatigue** : au dernier jour de réserve, elle n'allume plus qu'un cadran, celui de la rue où l'on peut venir l'aider.

## 7. Comportement, langage, vie sociale

Elle parle peu et tard, avec les mots de son année de scellement. Sa mémoire du lieu est un compte : tant de relèves, tant de coups, et les noms de ceux qui ne sont plus passés sous elle. Son ennui est régulier ; elle le trompe en chronométrant chaque porteur et en signalant aux Portes ceux qui traînent. Elle arbitre les rumeurs, parce qu'elle seule peut dire « à quelle heure ».

Sait-elle qu'elle ment ? Son balancier le sent : les jours de marche lente, ses cornets lui rapportent que la rue s'essouffle avant le douzième coup. Le [Code de la chaleur](../../societe/lois-et-propagande/code-de-la-chaleur.md) lui interdit d'en parler. Elle sonne.

## 8. Trois individus

- **La Vieille du Carreau** frappe parfois un treizième coup, très faible, que seuls ses voisins entendent. Il tombe sept minutes après le douzième, et les [Souffleurs](../../societe/factions/souffleurs.md) ont mis une saison à comprendre ce qu'il mesurait.
- **Sept-Minutes**, scellée près d'une fonderie de cloches, a vu son plomb brisé par une secousse et a marché juste pendant toute une fournée. Trois ateliers ont débrayé plus tôt, et elle a payé l'amende sur son propre livret.
- **La Borgne** a perdu un cadran dans un incendie et refuse la tôle neuve. Elle affiche l'heure aux trois rues qui l'ont aidée à éteindre et tourne le dos à la quatrième.

## 9. Pannes et mort

Pannes : huile figée, givre sur les aiguilles, câble du poids effiloché (R-M09). Réparation de fortune : un brasero dans le fût, une gueuse de fonte accrochée sous le poids quand le rouage est encrassé. Mort : le ressort de son esprit casse, mais le poids, lui, continue. Une Vieille morte donne encore l'heure pendant des jours, et le quartier ne le remarque qu'au premier mot qu'elle ne répond pas.

## 10. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : roues par module et nombre de dents, gril (tiges alternées acier et laiton), cadran à chiffres émaillés, maçonnerie de fût.
- [Animation](../../production/pipeline/rig-et-animation.md) : balancier en boucle de 96 images à 24 images par seconde ; une demi-dent d'échappement toutes les 48 ; tremblement d'aiguille de 0,5°.
- Plan idéal : descente continue le long du fût, du marteau à la clé à cliquet qu'une main mécanique tourne en comptant jusqu'à soixante-quatre.
