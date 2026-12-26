# AUT-BRAS-GAUCHE : Bras gauche de série III

## Fonction
Le bras gauche pèse 17 kg (K-C02), date de l'an 52 et appartient à un autre moule que le reste du côté droit (K-C03). Il est en fer noir riveté et n'a ni vérin ni huile : chaînes, câbles, roues et contrepoids. Il lève moins, **un geste à la fois**, mais tient sans énergie.

Sa force vient d'un arbre carré fourni par les [adaptateurs d'énergie](../couture-des-deux-moities/adaptateurs-d-energie.md) : 60 N·m à 60 tr/min (local), soit 377 W.

## Principe et calculs

### Un arbre, quatre gestes
La boîte envoie l'arbre vers l'épaule, le coude, le poignet ou la pince. Pour inverser le sens, elle passe de la paire directe (z 20 et 20, a = 2 × 40 / 2 = 40 mm, sortie contraire à l'entrée) à un train de trois roues (14, 16, 14), où la roue folle rend le même sens. Les centres forment un triangle de côtés 30, 30 et 40 mm, mais les deux roues de 14 ne se touchent pas : aucun blocage (R-M03).

L'Ouvré enchaîne : monter, clonk, plier, clonk, tourner, clonk, saisir. Les vieilles cames connaissent cet ordre, que le [double esprit](../regulateur/memoire-et-double-esprit.md) consulte à chaque geste à deux bras.

### Couples
Rendements : 96 % par engrènement (K-M04), 92 % par chaîne (local).
- Épaule : 60 × 0,96 × 0,92 × 48/12 = **212 N·m**. Moins les 33 N·m du poids mobile (12 kg à 0,28 m) : 27 kg bras tendu à 0,66 m. Vitesse : 60 / 4 = 15 tr/min.
- Coude : 60 × 0,96 × 0,92 × 0,92 × 36/12 = **146 N·m**, soit 41 kg à 0,36 m. Le droit en fait 100 (K-H05). Vitesse : 20 tr/min, 120° en 1 s.
- Tension de chaîne au coude : 146 / 0,073 = 2,0 kN, marge 9 sur la rupture.

### Le bras qui hausse l'épaule
La chaîne du coude passe par un relais fou sur l'axe d'épaule. Quand l'humérus se lève d'un angle δ, il tourne autour de ce pignon resté immobile : le coude se **déplie ou se plie tout seul de δ × 12/36**, un tiers. Lever de 90° déplace le coude de 30°. Les cames le compensent, sauf quand il a peur.

### Le limaçon
Avant-bras et pince, 7 kg à 0,18 m, pèsent 12,4 × sin φ N·m. Un poids constant compense ce couple variable avec une poulie de rayon variable. Câble sur la gorge de 60 à la roue de coude, 30 au tambour : la spirale vaut r = 127 × sin φ mm, avec un moyeu minimal de 15. Poids de 5 kg. Course : 2 × 127 × (1 − cos 120°) = 381 mm, sur une glissière de 400. Le moyeu tire un peu trop près de zéro : au repos, le coude gauche reste plié de 7°.

### La pince
Câble tiré à 600 N, un tiers par biellette. Près du point mort, à 8° : 200 / tan 8° = 1 423 N, puis levier 40/120 : 474 N au bec. Avec un frottement de 0,25 sur trois becs : 356 N, soit 36 kg. La genouillère une fois fermée ne demande plus rien. Froid, mort, il ne lâche pas.

### Le poignet
Vis à un filet, rapport 30, angle d'hélice 5,7° : irréversible, rendement 45 % (K-M04). La friction limite à 40 N·m, cinq fois la flexion du poignet droit. Un quart de tour prend 7,5 s. Il n'y a pas de flexion : la série III incline tout le bras.

## Pièces

### AUT-BRAS-GAUCHE-01 Boîte à crabots et inverseur

| Champ | Valeur |
|---|---|
| Fonction | envoie la force à une seule sortie, dans les deux sens |
| Matière | carter de fer riveté, roues d'acier, fourchettes de bronze |
| Cotes (mm) | 200 × 120 × 90 ; prise directe 20/20 (a = 40) ; inverse 14/16/14, deux entraxes de 30 |
| Liaison | rivetée sur le flanc gauche, carré d'entrée de 16 |
| Mouvement | baladeur à quatre crans ; levier d'inversion à deux |
| Usure visible | rivets cernés de rouille, huile noire au joint |
| Son | « clonk » à chaque changement de geste, puis le régime reprend |
| Défaillance | crabot émoussé : il saute sous charge et le geste s'arrête dans un fracas |

### AUT-BRAS-GAUCHE-02 Roue d'épaule à 48 dents et rochet

| Champ | Valeur |
|---|---|
| Fonction | lève le bras ; le cliquet le tient quand la boîte est ailleurs |
| Matière | fer forgé à six rayons, rochet d'acier |
| Cotes (mm) | chaîne au pas 12,7 : d = 194 ; rochet de 48 dents ; cliquet long de 60 |
| Liaison | clavetée sur l'axe d'épaule, chaîne depuis un pignon de 12 sur la sortie de boîte |
| Mouvement | levée 0° à 100°, à 90°/s |
| Usure visible | rayons polis par les encadrements : elle dépasse au-dessus de l'épaule |
| Son | « tic tic tic » à la montée, signature du côté gauche |
| Défaillance | cliquet cassé : le bras retombe dès que la boîte change de cran |

### AUT-BRAS-GAUCHE-03 Relais d'épaule, double pignon de 12

| Champ | Valeur |
|---|---|
| Fonction | fait passer le mouvement du coude par l'axe d'épaule |
| Matière | acier, coussinet de bronze |
| Cotes (mm) | deux dentures de 12 solidaires, d = 49, moyeu Ø 22 |
| Liaison | fou sur l'axe d'épaule, entre deux chaînes |
| Mouvement | tourne librement dans les deux sens |
| Usure visible | graisse projetée en arc sur le capot |
| Son | bourdonnement de chaîne |
| Défaillance | coussinet grippé : lever l'épaule entraîne tout le coude |

### AUT-BRAS-GAUCHE-04 Chaînes à rouleaux et tendeur

| Champ | Valeur |
|---|---|
| Fonction | transmettent la force, sans huile ni pression |
| Matière | maillons d'acier rivetés, rouleaux de bronze |
| Cotes (mm) | pas 12,7, largeur 8, rupture 18 kN (local) ; galet tendeur Ø 40 |
| Liaison | boucles fermées, maillon d'attache goupillé |
| Mouvement | deux brins, l'un tendu, l'autre mou selon le sens |
| Usure visible | maillons brillants, une rouille orange sur les plaques hors contact |
| Son | cliquetis qui monte avec la vitesse |
| Défaillance | allongement : le brin mou bat le capot ; rupture : le coude tombe, le contrepoids le suit en s'écrasant |

### AUT-BRAS-GAUCHE-05 Roue de coude à 36 dents

| Champ | Valeur |
|---|---|
| Fonction | plie l'avant-bras |
| Matière | fer forgé, moyeu claveté |
| Cotes (mm) | d = 146 ; gorge de câble rapportée de rayon 60 |
| Liaison | sur l'axe de coude, rochet et cliquet au dos |
| Mouvement | 0° à 120°, à 120°/s |
| Usure visible | dents en crochet, inclinées dans le sens du travail |
| Son | battement du cliquet |
| Défaillance | dents usées : la chaîne saute d'un maillon, le coude sursaute |

### AUT-BRAS-GAUCHE-06 Limaçon, contrepoids et glissière

| Champ | Valeur |
|---|---|
| Fonction | annule le poids de l'avant-bras à tout angle |
| Matière | tambour en colimaçon de fer, câble d'acier Ø 3, poids de fonte, deux guides |
| Cotes (mm) | gorge de rayon 30 ; spirale de rayon 15 à 126 ; poids 5 kg, course 400 |
| Liaison | le long du dos gauche, relié à la gorge de la roue de coude |
| Mouvement | le tambour fait deux tiers de tour, le poids descend quand le coude plie |
| Usure visible | guides lustrés, bords du poids mordus de chocs |
| Son | raclement lent, coup sourd en bas de course |
| Défaillance | câble rompu : le poids tombe, l'avant-bras paraît soudain trois fois plus lourd |

### AUT-BRAS-GAUCHE-07 Vis sans fin de poignet

| Champ | Valeur |
|---|---|
| Fonction | tourne la pince comme on tourne un volant de vanne |
| Matière | vis d'acier, roue de bronze à moyeu percé, friction à disques |
| Cotes (mm) | roue z = 30, module 2, d = 60, largeur 20 ; vis Ø 20 ; entraxe 40 ; passage 8 |
| Liaison | carter riveté en bout d'avant-bras, arbre souple depuis la boîte |
| Mouvement | rotation sans limite, 12°/s |
| Usure visible | limaille de bronze collée à la graisse |
| Son | plainte continue et lente |
| Défaillance | friction trop serrée : la roue perd une dent sur un volant grippé |

### AUT-BRAS-GAUCHE-08 Pince de chauffeur à trois mors

| Champ | Valeur |
|---|---|
| Fonction | saisit mâchefer, pelles, volants, tisonniers |
| Matière | mors d'acier forgé à becs rapportés, biellettes, coulisseau, câble Ø 2 et ressort d'ouverture |
| Cotes (mm) | ouverture 0 à 160 ; leviers 40 et 120 ; mors à 120° ; émerillon dans l'axe |
| Liaison | coulisseau central dans le moyeu de la roue à vis |
| Mouvement | fermeture en 0,3 s par genouillère, verrouillée au point mort |
| Usure visible | becs bleuis par les braises, différents : un des trois est neuf |
| Son | claquement de piège |
| Défaillance | biellette tordue : un mors traîne et la prise roule de côté |

## Montage dans l'ordre
1. River la boîte au flanc, présenter le carré de la couture, vérifier les quatre crans à la clé.
2. Axe d'épaule : relais, roue de 48, rochets.
3. Humérus, roue de coude, avant-bras.
4. Poser les chaînes, maillon d'attache côté dos, tendre à 5 mm de flèche.
5. Accrocher le contrepoids **en dernier**, coude tendu, poids en haut ; au démontage, le décrocher en premier.
6. Monter vis, friction, pince ; passer le câble par l'émerillon.

## Pannes et réparation de fortune
- **Maillon rompu** : maillon de rechange, sinon boulon et deux plaques taillées ; la chaîne boite à chaque tour.
- **Cliquet cassé** : une broche dans les rayons tient le bras à une hauteur.
- **Contrepoids perdu** : un sac de boulons du même poids, pesé à la balance du [poste](../../energie/poste-de-recharge/ratelier-a-batteries.md).
- **Boîte coincée** : un coup de talon de pelle sur le levier, entraînement arrêté.

## Pour la 3D
Chaînes par générateur à maillons instanciés le long d'une courbe, roues et rochets paramétriques (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Fer noir et bronze gras (R-B07). Rig : un seul axe actif à la fois, 0,3 s d'arrêt entre deux ; couplage coude-épaule au tiers ; contrepoids lié à la formule du limaçon. Plan de référence : la roue d'épaule à contre-jour.

## Un détail qui raconte
Sous la couche de noir, le carter de la boîte porte quatre lettres poinçonnées près de chaque cran, et un cinquième cran limé, sans lettre. Le levier peut encore y aller. Quand le 0417 dort, sa pince gauche cherche ce cran.
