# VIL-ARCHI-STRU : Structures et passerelles

Sous-système : [architecture](README.md). Constantes : K-V02, K-V04, K-B02, K-M05, K-M06. Règles : R-M01, R-M08, R-M09, R-V03.

## Fonction

L'ossature porte les niveaux et les passages au-dessus des rues, puisque le sol est plein. Elle doit recevoir des corps lourds, supporter des écarts de température de 45 K sur une année (K-V04, de −25 à 20 °C sur les parois, local) et se démonter à la clé.

Cinq questions (R-M01). Source : le poids, la chaleur des condensats. Transformation : charge en compression dans les poteaux, en flexion dans les poutres. Mouvement : dilatation sur galets, flèche des planchers, aiguille des pesons. Rejet : eau condensée, bruit de tôle. Entretien : riveurs, journaliers, concierges pour les purges.

## Principe et calcul

**Le poteau est un tuyau.** Chaque poteau est un caisson creux qui descend les condensats du niveau d'au-dessus. L'eau y reste tiède : elle ne gèle pas, ne dégrade pas la rue en patinoire et chauffe la main qui s'y pose. Si la purge se bouche, l'eau stagne, gèle, gonfle de 9 % et fend le fer du bas en haut.

**Charge.** Cinq niveaux, 14,4 m² portés par niveau, 800 kg/m² de plancher et de charge (local) : 565 kN. Section 240 × 240 × 8 : 7 424 mm², soit σ = 76 MPa pour 100 admis (local). Le flambement ne viendrait qu'à 10 MN sur 3,6 m.

**Passerelle légère.** 4,8 m de portée, 1,5 m de large, poids propre 620 kg. Avec 600 kg au milieu : M = P L/4 + q L/8 = 10,7 kN·m, soit 5,4 par longeron. Longeron en U de 140 (module 86 cm³) : σ = 62 MPa, flèche 9 mm. L'acier tient largement. C'est le mur qui limite.

**La Cloche.** En 79 (local), la passerelle de la Cloche portait un porteur chargé et trois gabarits, 925 kg. Les longerons travaillaient vers 103 MPa, choc des pas compris, loin de la rupture. Un ancrage scellé dans une brique gelée, sous une purge qui fuyait, est sorti du mur. La Fonderie a fait essayer tous les ancrages légers à 600 kg et posé les plaques : « 600 KG SUR CE PLANCHER. PAS 601. » Elle a raison : personne ne voit l'état d'un scellement. Les porteurs y perdent : à 490 kg chargés, l'un d'eux passe seul et fait attendre tout le monde, cuve qui refroidit.

**Dilatation.** ΔL = 12 × 10⁻⁶ × L × 45 K : 2,6 mm pour 4,8 m, 26 mm pour 48 m de coursive d'un seul tenant. D'où un chariot à chaque extrémité.

## Pièces

### VIL-ARCHI-STRU-01 Poteau-descente

| Champ | Valeur |
|---|---|
| Fonction | Porter les niveaux et descendre les condensats |
| Matière | Fer riveté en caisson, coude de fonte au pied, trappe de visite |
| Cotes (mm) | 240 × 240 × 3 600, paroi 8 ; rivets Ø 10 au pas de 30 (K-M06) |
| Liaison | Platines à huit boulons de 20 à tête carrée (K-M05) entre niveaux |
| Mouvement | Aucun ; l'eau y tombe par gorgées |
| Usure visible | Vert-de-gris à la trappe, bande lustrée à hauteur d'épaule |
| Son | Glouglou bref toutes les quelques secondes |
| Défaillance | Coude bouché puis gel : fente verticale d'où sort une lame de glace |

### VIL-ARCHI-STRU-02 Pied à cale sur voûte

| Champ | Valeur |
|---|---|
| Fonction | Rattraper les tassements au-dessus des Galeries creuses |
| Matière | Semelle de fonte, vis d'acier au creuset, contre-écrou, règle gravée |
| Cotes (mm) | Semelle 600 × 600 × 60 ; vis Ø 90, course 150, pas 8 |
| Liaison | Posé sur dalle de brique, ergot central, quatre tiges d'ancrage |
| Mouvement | Réglé à la barre de 1 m, un quart de tour par visite |
| Usure visible | Traits de craie de métal sur la règle, l'un par relevé |
| Son | Grincement long sous la barre |
| Défaillance | Voûte qui cède : la porte voisine ne ferme plus, premier signe |

### VIL-ARCHI-STRU-03 Poutre treillis

| Champ | Valeur |
|---|---|
| Fonction | Franchir une double travée |
| Matière | Membrures en cornières, diagonales à plats, goussets rivés |
| Cotes (mm) | Portée 4 800, hauteur 360 ; diagonales à 45° ; rivets Ø 10 |
| Liaison | Sur consoles des poteaux, deux boulons à tête carrée par bout |
| Mouvement | Flèche de 4 à 8 |
| Usure visible | Rouille sous les goussets, où l'eau stagne |
| Son | Tintement quand un rivet a pris du jeu |
| Défaillance | Rivet cisaillé : un trou vide et un autre noirci à côté |

### VIL-ARCHI-STRU-04 Console à tirant

| Champ | Valeur |
|---|---|
| Fonction | Porter un encorbellement ou une passerelle contre une façade |
| Matière | Bras de fer, tirant rond, plaque d'ancrage traversante |
| Cotes (mm) | Saillie 1 200 ; tirant Ø 24, angle 45° ; plaque 250 × 250 |
| Liaison | Boulon traversant le mur et contre-plaque à l'intérieur |
| Mouvement | Aucun |
| Usure visible | Tête de boulon peinte en blanc quand elle a été essayée, avec l'année |
| Son | Choc sourd au marteau d'essai si le scellement tient, son creux sinon |
| Défaillance | Brique gelée, ancrage qui sort |

### VIL-ARCHI-STRU-05 Passerelle suspendue

| Champ | Valeur |
|---|---|
| Fonction | Traverser une rue de niveau à niveau |
| Matière | Deux longerons en U, tôle larmée (plaque_sol), garde-corps de tube |
| Cotes (mm) | 4 800 × 1 500 ; tôle 6 ; garde-corps à 1 100 ; suspentes Ø 16 |
| Liaison | Quatre suspentes sur consoles STRU-04, rotules de bronze |
| Mouvement | Balancement de 20 au passage d'un porteur |
| Usure visible | Larmes polies au milieu, vertes au bord |
| Son | Tôle grave sous les lourds, aiguë sous les coursiers |
| Défaillance | Suspente desserrée : le tablier penche, les billes de laiton roulent |

### VIL-ARCHI-STRU-06 Chariot de dilatation

| Champ | Valeur |
|---|---|
| Fonction | Laisser glisser l'extrémité d'un tablier |
| Matière | Boîte de fonte, trois galets d'acier, bavette de toile goudronnée |
| Cotes (mm) | Galets Ø 60 × 200 ; course 40 (local) |
| Liaison | Entre longeron et console |
| Mouvement | De 2 à 25 selon la longueur du tronçon |
| Usure visible | Galets à méplat, rouille en lunules |
| Son | Couinement au redoux |
| Défaillance | Cendre tassée : chariot grippé, le longeron cintre |

### VIL-ARCHI-STRU-07 Peson de passerelle

| Champ | Valeur |
|---|---|
| Fonction | Montrer la charge présente avant qu'on s'engage |
| Matière | Arbre de renvoi en acier, deux leviers au rapport 1/20, fléau de laiton, cadran émaillé sous verre |
| Cotes (mm) | Cadran Ø 300 ; échelle 0 à 800 kg, rouge au-delà de 600 |
| Liaison | Les quatre suspentes agissent par leviers sur un même arbre, sous le tablier |
| Mouvement | Aiguille qui oscille puis se pose en 2 s |
| Usure visible | Verre dépoli de suie, essuyé en rond par le dernier passant |
| Son | Cliquetis à chaque pas engagé |
| Défaillance | Arbre gelé : l'aiguille reste à 200 quoi qu'il arrive |

L'arbre de renvoi fait la somme des quatre suspentes : l'aiguille lit la même charge que le corps soit à gauche ou à droite, ce qu'un ressort posé à un seul bout ne saurait faire.

### VIL-ARCHI-STRU-08 Escalier à palier de poste

| Champ | Valeur |
|---|---|
| Fonction | Monter à pied entre les strates, y compris chargé |
| Matière | Limons de tôle, marches en plaque larmée, palier grillagé |
| Cotes (mm) | Marche 180 × 300 ; largeur 1 800 ; volée de 10 marches ; palier 2 400 |
| Liaison | Limons boulonnés aux poteaux, 2 volées par niveau de 360 cm |
| Mouvement | Aucun |
| Usure visible | Nez de marche creusés au milieu et au bord droit |
| Son | Martèlement des sabots, claquement des béquilles au palier |
| Défaillance | Marche descellée qui sonne : les porteurs la sautent |

La largeur laisse passer un bât et un gabarit qui le double. Un porteur monte 0,12 m/s, soit les 39 m d'une charge en cinq minutes et demie ([porteurs](../../bestiaire/gabarits/porteurs.md)). Dans les Presses, un [palier à poste](../strates/presses.md) avec sa [borne](../../energie/poste-de-recharge/facade-et-borne.md) revient tous les 12 m de dénivelé (local).

## Montage dans l'ordre

1. Poser les pieds à cale, noter la règle.
2. Dresser les poteaux, visser les platines, raccorder le coude de purge.
3. Poser poutres et consoles ; essayer chaque ancrage au marteau puis à la charge.
4. Accrocher les suspentes, poser les longerons sur les chariots, visser la tôle.
5. Accoupler l'arbre du peson, tarer à vide, contrôler avec des gueuses de 100 kg.

## Pannes et réparation de fortune

- **Fente de gel.** Collier de tôle serré sur bande d'amiante, en attendant un tronçon neuf.
- **Ancrage douteux.** Étai en tube brasé sous la console, planté dans la rue.
- **Peson bloqué.** Un concierge compte les corps et crie le total aux suivants.
- **Tôle percée.** Une plaque d'affiche retournée et rivée, texte dessous.

## Pour la 3D

- `demarrer(nom, 'structure')` ; `balayage` pour longerons et cornières, `plaque` pour goussets, `rivets_ligne`, `cadran` pour le peson (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Détail : silhouette à 10 m ; goussets et suspentes à 1 m ; larmes, coups de marteau et traits de règle à 10 cm (R-D01). Module sous 4 000 triangles en mode jeu (local).
- Animation : flèche de 9 mm sous la charge, balancement amorti de 20 mm à 0,8 Hz, aiguille de 270°, goutte à la trappe.
- Accroches : `chemin` sur le tablier avec charge admise, `file` aux deux têtes, `regard` sur le peson.

## Un détail qui raconte

Au milieu de la passerelle de la Cloche, reposée en 80, un longeron porte trois rivets de laiton parmi ceux de fer. Les trois gabarits de 79 en ont payé chacun un sur leur livret. Le quatrième, à côté, est en fer : personne n'a payé pour le porteur.
