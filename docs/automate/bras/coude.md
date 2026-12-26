# AUT-BRAS-COUDE : Coude du bras droit

## Fonction
Le coude plie l'avant-bras de 0° (tendu) à 120°. C'est l'articulation de force : 100 kg à la main, coude à 90° (K-H05), flexion complète en 1 s (K-H06). Il se verrouille mécaniquement quand la pression disparaît. Cotes locales : humérus 300 mm, coude au poignet 260 mm, poignet au centre de prise 75 mm.

## Principe et calculs

### Le couple suit le poids
Le vérin, articulé sur l'humérus à 265 mm de l'axe, pousse directement un maneton de 55 mm. Sa longueur est L = √(265² + 55² − 2 × 265 × 55 × cos ψ), où ψ est l'angle entre l'humérus et la manivelle. Le bras de levier utile est h = 265 × 55 × sin ψ / L. La flexion φ vaut ψ − 5,5°.

Besoin : 100 × 9,81 × 0,335 × sin φ, plus 8 N·m pour les 5 kg d'avant-bras, poignet et main.

| Flexion φ | Longueur (mm) | h (mm) | Couple disponible (N·m) | Couple demandé (N·m) |
|---|---|---|---|---|
| 0° | 210,3 | 6,6 | 43 | 0 |
| 30° | 222,5 | 38,0 | 245 | 168 |
| 60° | 247,3 | 53,6 | 345 | 292 |
| 90° | 275,8 | 52,6 | 338 | 337 |
| 120° | 300,3 | 39,5 | 254 | 292 |

Le maximum, h = 55 mm et 354 N·m (K-H04), tombe à 72°. À 90° il reste 338 N·m : la charge nominale est tenue sans réserve. Au-delà de 90°, elle retombe à 85 kg.

Près de l'extension, le levier est presque nul. C'est sans conséquence humérus vertical, où le poids ne tire pas encore. Bras tendu à l'horizontale, en revanche, le coude ne peut pas ramener une charge : il faut d'abord baisser l'épaule.

### Le rythme du geste
Vitesse de tige constante, 90 mm/s. Les 30 premiers degrés ne demandent que 12 mm de course et passent en 0,14 s ; les trois tranches suivantes prennent 0,28 s, 0,32 s et 0,27 s. L'avant-bras part en coup de fouet et ralentit au milieu, là où il est le plus fort. C'est la courbe à donner à l'animation.

Énergie : 6 434 N × 0,090 m = 579 J par flexion, soit 579 W sur une seconde, contre 600 W de pointe pour tout le corps (K-E05). Pendant une flexion à pleine charge, les jambes ne font rien.

### La dérive
Les segments de fonte fuient. Au repos, le tiroir ferme la chambre de poussée et laisse l'autre à la bâche. Fuite par le jeu annulaire : Q = π × D × j³ × Δp / (12 × μ × l), avec j = 0,005 mm, μ = 0,03 Pa·s, l = 8 mm (local), Δp = 80 bar. Q = 2,1 mL/min : la tige rentre de 2,6 mm par minute et le coude descend de 2,8° par minute. Le 0417 se recale d'un coup sec, sans y penser, comme on remonte un sac.

### Le verrou
Charge à tenir : 354 N·m sur un rayon de 40 mm, soit 8 850 N tangentiels. Répartis sur quatre dents : σ = 8 850 / (4 × 25 × 2 × 0,25) = 177 MPa. Avec un angle de pression de 14,5° (K-M03), les dents repoussent le sabot avec 8 850 × tan 14,5° = 2 289 N. Aucun ressort raisonnable ne tient cela. Le coin le fait : sa pente de 5° est inférieure à l'angle de frottement graissé, 5,7° (μ = 0,1, local), il ne peut pas reculer seul. Le retirer sous charge coûte environ 257 N, plus 120 N de ressort ; le piston Ø 12 donne 905 N à 80 bar. Le verrou s'engage sous 11 bar et se libère en charge au-dessus de 33 bar.

## Pièces

### AUT-BRAS-COUDE-01 Vérin de coude

| Champ | Valeur |
|---|---|
| Fonction | fournit la force de flexion (K-H03) |
| Matière | corps de laiton 70/30, tige d'acier Ø 12, deux segments de fonte |
| Cotes (mm) | alésage 32, course 90, longueur d'axe à axe 210 à 300 |
| Liaison | pied sur un tourillon à 265 au-dessus de l'axe du coude ; tête sur le maneton |
| Mouvement | 90 mm en 1 s (K-H06), 72 mL (K-H07) ; oscille de quelques degrés sur son pied |
| Usure visible | tige striée près du presse-étoupe, corps lustré où passe le chiffon |
| Son | souffle d'huile au départ, coup mat à l'arrivée |
| Défaillance | fuite au presse-étoupe, goutte noire qui pend sous l'avant-bras |

### AUT-BRAS-COUDE-02 Manivelle à deux flasques

| Champ | Valeur |
|---|---|
| Fonction | ergot de levier qui dépasse derrière le coude et reçoit la poussée |
| Matière | acier au creuset forgé, joues capotées de laiton |
| Cotes (mm) | rayon 55 (K-H04), deux flasques de 8 écartées de 20, maneton Ø 10 |
| Liaison | d'une pièce avec la tête d'avant-bras, frettée sur l'axe par deux clavettes 6 × 6 |
| Mouvement | 120° avec l'avant-bras ; couchée contre l'humérus bras tendu, saillante en arrière à 90° |
| Usure visible | arête arrière polie par les encadrements |
| Son | tintement sec si le maneton a du jeu |
| Défaillance | clavette cisaillée : l'avant-bras tombe, le vérin continue seul |

### AUT-BRAS-COUDE-03 Axe de coude creux

| Champ | Valeur |
|---|---|
| Fonction | porte l'avant-bras et laisse passer conduites et fils |
| Matière | tube d'acier au creuset, coussinets de bronze phosphoreux |
| Cotes (mm) | Ø extérieur 30, passage Ø 18, longueur 96 |
| Liaison | deux chapes d'humérus, écrous crénelés goupillés, un graisseur à chaque bout |
| Mouvement | rotation de 120° |
| Usure visible | cerne de graisse grise, vis-bouchon bleuie |
| Son | silence ; un grincement signale le graisseur bouché |
| Défaillance | coussinet grippé : le geste devient saccadé et le manomètre monte |

### AUT-BRAS-COUDE-04 Secteur de verrou z = 40

| Champ | Valeur |
|---|---|
| Fonction | donne au verrou une prise solidaire de l'avant-bras |
| Matière | acier au creuset trempé |
| Cotes (mm) | module 2 (K-M01), d = 80, largeur 25, 18 dents taillées, pas angulaire 9° |
| Liaison | quatre vis à fente Ø 6 sur la tête d'avant-bras, concentrique à l'axe |
| Mouvement | défile sous le sabot sur 120° |
| Usure visible | pointes émoussées aux angles de travail habituels, vers 90° |
| Son | aucun tant que le sabot est retiré |
| Défaillance | dent arrachée : le verrou glisse d'un cran puis accroche |

### AUT-BRAS-COUDE-05 Sabot de verrou à quatre dents

| Champ | Valeur |
|---|---|
| Fonction | arc de denture creuse qui vient coiffer le secteur |
| Matière | acier au creuset dans un coulisseau de bronze |
| Cotes (mm) | denture intérieure module 2, rayon de taille identique au secteur, largeur 25, course radiale 6 |
| Liaison | coulisseau vissé sur l'humérus, derrière le coude |
| Mouvement | radial, 6 mm ; ne tourne jamais : ses dents et celles du secteur partagent quatre contacts |
| Usure visible | quatre facettes claires sur un bloc noir |
| Son | « clac » unique, très lisible, quand la pression tombe |
| Défaillance | suie dans le coulisseau : le sabot reste en arrière, le coude n'est plus tenu |

### AUT-BRAS-COUDE-06 Coin, ressort et piston de retrait

| Champ | Valeur |
|---|---|
| Fonction | pousse le sabot et l'empêche de ressortir sous charge ; l'huile le rappelle |
| Matière | coin d'acier, ressort à boudin, petit piston de laiton à segment |
| Cotes (mm) | coin à 5°, ressort 120 N, piston Ø 12, course du coin 70 |
| Liaison | derrière le sabot, chambre du piston reliée à l'arrivée 80 bar |
| Mouvement | le ressort engage, la pression retire |
| Usure visible | coin poli en biseau, spires grises |
| Son | sifflement court au retrait |
| Défaillance | ressort cassé : rien ne verrouille, et rien ne le signale avant la chute |

### AUT-BRAS-COUDE-07 Butées à rondelles d'acier

| Champ | Valeur |
|---|---|
| Fonction | arrêtent à 0° et 120° ; la butée de 0° interdit le passage du point mort |
| Matière | pile de six rondelles élastiques coniques entre deux pastilles de bronze |
| Cotes (mm) | Ø 24, épaisseur libre 14, écrasement 3, réglage par vis à tête carrée de 8 |
| Liaison | deux logements dans la tête d'humérus, contre un talon de l'avant-bras |
| Mouvement | s'écrasent sur les 2 derniers degrés |
| Usure visible | pastilles matées, marque de clé sur la vis |
| Son | choc métallique amorti, avec une résonance brève |
| Défaillance | rondelle fendue : claquement aigu à chaque extension |

## Montage dans l'ordre
1. Passer conduites et fils dans l'axe creux, puis poser la tête d'avant-bras sur les chapes.
2. Caler les deux clavettes, goupiller les écrous.
3. Visser le secteur ; présenter le sabot à la main, vérifier que les quatre dents portent à 0° et à 117°.
4. Monter coin, ressort et piston, brancher la prise de 80 bar.
5. Régler la butée d'extension avant d'accrocher le vérin : manivelle à 5,5°, jamais en dessous.
6. Accrocher le vérin, purger, faire dix flexions à vide puis une avec 50 kg.

## Pannes et réparation de fortune
- **Verrou collé ouvert.** Avant chaque poste, fermer la vanne du bras et écouter le « clac » (R-M09). S'il manque, souffler le coulisseau et le noyer d'huile.
- **Verrou collé fermé** (huile froide) : un coup de maillet de cuivre sur la queue du coin, bras soutenu.
- **Ressort cassé** : un fil de fer tendu rappelle le coin, pour un poste.
- **Maneton matté** : le remplacer par une queue de foret du même diamètre, retenue par un fil recuit.

## Pour la 3D
Engrenages paramétriques pour le secteur et la denture creuse du sabot (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Secteur et quatre dents réels à 10 cm. Amplitudes : flexion 0° à 120°, sabot 6 mm, coin 70 mm, vérin piloté par la distance entre ses deux pivots. Courbe de vitesse selon les quatre tranches ci-dessus, puis un rebond de 2° sur les rondelles.

## Un détail qui raconte
La dix-huitième dent du secteur ne sert jamais : le coude ne va pas jusque-là. Quelqu'un y a gravé au burin douze petits traits serrés, un par verrou qui a tenu quand la vapeur du 0417 est tombée à zéro.
