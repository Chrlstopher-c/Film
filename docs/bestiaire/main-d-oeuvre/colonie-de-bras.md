# Colonie de bras (BES-BRAS-COLO)

## 1. Nom, famille, code
Colonie de bras, famille des Bras, code BES-BRAS-COLO. Au singulier : on dit « la Colonie a refusé ».

## 2. Métier, et pourquoi cette forme
Elle assemble les grandes machines d'un seul tenant : pendant que seize mains tiennent un rotor, huit présentent les vis, huit serrent, huit préparent la suite. Aucun chef ne pourrait commander quarante Bras assez vite, et aucun Bras seul n'a un cahier assez épais. La Fonderie les a donc reliés par la mécanique (R-B03). La Colonie tient dans une halle de 60 m, deux rangées de vingt face à face autour d'une fosse.

## 3. Silhouette
Deux rangées de bras minces et identiques, courbés vers le même point comme les arceaux d'une voûte. Sous le plancher à claire-voie, un long arbre qui tourne. Quand elle hésite, les quarante poignets restent en l'air, à la même hauteur.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | 40 bras de 2,4 m (1,2 + 0,9 + 0,3), halle de 60 × 8 m |
| Masse | 180 kg par bras, 7,2 t au total |
| Charge | 15 kg par bras, 600 kg à quarante |
| Puissance | 1,5 kW par bras, 60 kW en pointe (K-B03) |
| Énergie | Veine 10 bar ; 60 × 25,6 = 1 540 kg/h, conduite maîtresse de 65 mm, rampe par rangée |
| Cadence | arbre de pouls à 75 tr/min, soit un temps toutes les 0,8 s |

**Cinq axes par bras.** A1 azimut, A2 épaule, A3 coude, A4 poignet, A5 roulis. Pas de sixième : quand un outil doit prendre un autre angle, un voisin présente la pièce autrement. Posture de serrage (θ2 = 45°, θ3 = −90°, θ4 = −45°) : r = 1,2·cos 45° + 0,9·cos 45° = 1,49 m.

**Épaule.** 35 kg à 0,6 m, 22 kg à 1,65 m, 8 kg à 2,25 m, 15 kg à 2,4 m : 1,09 kN·m. Vérin de 50 mm sur 0,12 m : 1,89 kN·m, marge 1,7.

## 5. Anatomie

### BES-BRAS-COLO-01 L'arbre de pouls
- **Matière et cotes** : acier plein Ø 80 mm, 60 m, paliers de bronze tous les 2 m, entraîné à une extrémité par une petite machine à vapeur.
- **Fonction** : chaque bras y prend le temps commun par une roue hélicoïdale ; les gestes partagés démarrent au même tour.
- **Calcul** : sous 200 N·m, torsion θ = TL/(GJ) = 200 × 60 / (8·10¹⁰ × 4,02·10⁻⁶) = 0,037 rad, soit 2,1°. À 75 tr/min, le dernier bras a 4,7 ms de retard : la Colonie appelle cela l'accent du bout.
- **Son et usure** : battement grave sous les pieds, paliers huilés chaque matin.
- **Panne** : arbre rompu, deux demi-Colonies qui ne sont plus d'accord.

### BES-BRAS-COLO-02 La table d'enclenchement
- **Matière et cotes** : sous la fosse, 40 tringles longitudinales d'acier 20 × 10 mm croisant des barrettes à encoches, sur 780 paires possibles de bras (40 × 39 / 2), inspirées des postes d'aiguillage.
- **Fonction** : un bras qui entre dans une zone tire sa tringle et verrouille mécaniquement les gestes voisins. Deux bras ne peuvent pas se heurter : ils ne peuvent pas le vouloir.
- **Mouvement et son** : cascade de claquements avant chaque grand geste, la « pensée audible ».
- **Usure et panne** : encoches arrondies ; limaille coincée, un verrou reste tiré et un bras s'arrête sans comprendre pourquoi.

### BES-BRAS-COLO-03 Le fléau des voix
- **Matière et cotes** : arbre creux de laiton sur couteaux, 40 ressorts spiraux égaux de 0,5 N·m chacun, came de déclic.
- **Fonction** : pour changer d'ouvrage, chaque bras tend ou non son ressort. Au-delà de 10,5 N·m, 21 voix, la came tombe et toute la table change de planche. Les couples s'additionnent sur l'arbre : le vote se compte tout seul.
- **Son** : montée de cliquets un à un, puis un coup de gong.
- **Usure et panne** : un ressort fatigué pèse moins : ce bras est ignoré sans que nul le sache. Le frottement doit rester sous une voix.

### BES-BRAS-COLO-04 La mémoire partagée
- **Matière et cotes** : dans chaque platine, un cahier de cames de 24 disques Ø 90 mm (K-C05) ; chaque geste de la Colonie est gravé dans 3 bras.
- **Calcul** : si k bras sont perdus, un geste donné disparaît avec la probabilité C(k,3)/C(40,3) : 0,1 % pour 5, 1,2 % pour 10, 11,5 % pour 20.
- **Fonction** : un seul bras sait peu ; il tient ses tours et sa voix.
- **Panne** : trois refontes mal choisies et la Colonie ne sait plus faire une chose qu'elle faisait la veille. Elle reste les mains ouvertes à l'endroit du geste manquant.

### BES-BRAS-COLO-05 Bras individuel et pince à outils
- **Matière et cotes** : caissons d'acier de 4 mm, huile à 80 bar à la platine, multiplicateur, vanne, manomètre et soupape propres (R-M10) ; pince à queue d'aronde qui change d'outil en 3 s ; numéro 1 à 40 sur émail Ø 120 mm (R-D06).
- **Mouvement et son** : fluide, départs sur le temps ; un soupir de tiroir par axe.
- **Usure** : au milieu de la rangée, les bras sont polis et fatigués ; aux bouts, presque neufs.
- **Panne** : bras bloqué en travers, les enclenchements figent ses huit voisins.

### BES-BRAS-COLO-06 La tringle de garde
- **Matière et cotes** : longue barre Ø 30 mm à 40 cames, clé carrée de 9 mm au bout de chaque platine, relais de rochets entre voisins.
- **Fonction** : le remontage commun. Le balancement de chaque A1 alimente son barillet (K-E14) et, par cette tringle, celui d'un voisin en panne.
- **Son** : grincement lent, la nuit, qui court d'un bout à l'autre.
- **Panne** : la Fonderie la démonte en temps de grève : chacun redevient seul.

## 6. Expression
- **Hauteur des poignets** : tous levés, attente ; vague qui parcourt la rangée, rire ; tous posés sur la fosse, deuil.
- **Claquements de la table** : rafale serrée, agitation ; rares et espacés, réflexion.
- **Accent** : quand elle est troublée, les bouts prennent un temps de retard, puis deux.
- **Purges** : les quarante en même temps, un non.

La peur replie les bras vers le mur, chaque rangée tournant le dos à l'autre. La joie est la vague. La fatigue est un vote qui n'atteint plus 21 voix : personne ne veut rien, et l'ancien ouvrage continue.

## 7. Comportement, langage, vie sociale
Entre eux, les quarante ne se parlent presque pas : ils sont la phrase. Avec les autres Bras, l'un d'eux, désigné par le fléau, frappe sur la poutre ; les voisins disent que la Colonie parle « au pluriel et en retard ». Chaque bras garde pourtant une fantaisie que la table n'enclenche pas : un doigt qui tambourine, un objet ramassé. Quand on en remplace un, les 39 autres lui apprennent son geste en lui guidant le poignet, plusieurs semaines durant. Le [syndicat des Bras](../../societe/factions/syndicat-des-bras.md) la courtise : compte-t-elle pour une voix ou pour quarante ?

## 8. Trois individus
Trois membres, car la Colonie de la halle des Presses a aussi ses personnes.
- **Le Un**, côté machine, sans accent. Il se croit premier en tout et vote presque toujours avec la majorité, par peur d'être vu seul.
- **La Dix-Neuf**, fer noir de série III, remise sans effacement après une panne de la presse de refonte. Elle sait un geste qu'aucun des 39 ne possède et le répète la nuit, à vide.
- **Le Quarante**, au bout de l'arbre. Arrivé en retard sur tout, il a fait de son accent une manière : on le reconnaît à l'oreille, et il est le seul à dire « je ».

## 9. Pannes et mort
Limaille dans la table (les [rats de laiton](../menuaille/rats-de-laiton.md) sont tolérés pour cela), ressort de voix détendu, palier chaud. Réparation de fortune : brider une tringle au fil de laiton, ce qui isole un bras qui travaille alors à la main, à contretemps. La Colonie meurt par morceaux : au-delà de 20 bras perdus, le vote est impossible et la table reste sur sa dernière planche, que les survivants rejouent sans pièce, jusqu'au dernier ressort.

## 10. Pour la 3D
Générateurs : un seul bras paramétrique instancié 40 fois avec usure selon la position (R-B07), arbre, tringles et encoches. Animation : une horloge commune pilotant tous les cycles, décalage de 0 à 4,7 ms le long de l'arbre, vague volontairement exagérée à l'écran (local). Plan idéal : descente sous le plancher pendant un vote, les cliquets se comptent, le gong tombe, et au-dessus quarante poignets partent ensemble.
