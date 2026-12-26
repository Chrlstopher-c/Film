# ENE-POSTE-POS Le postier vivant

Sous-système : [poste de recharge](README.md). Constantes : K-P06, K-P07, K-E10, K-E13, K-E14, K-C05, K-T01, K-B02, K-B09. Règles : R-M01, R-M07, R-M09, R-B03, R-B05, R-B07, R-S02, R-S05. Personnage : [le postier](../../societe/personnages/le-postier.md).

## Fonction

Le postier est le poste. Il n'a pas de cabine où se tenir : la façade est son corps, la borne son établi, le tampon son ventre. Il recharge les autres et se recharge à la même table. Il est de la famille des fixes (K-B09), coulé à sa place et jamais déplacé.

Cinq questions (R-M01). Source : treizième caisse 24 V pour les bras et l'œil, barillet pour l'esprit, Capillaire pour la voix. Transformation : cames en gestes, vapeur en son. Mouvement : trois bras, miroir, jalousies, trieur. Rejet : buée des anches, hydrogène, chaleur. Entretien : lui-même, ses clients, et une fois l'an un ajusteur.

## Principe et calcul

**Sa propre charge.** La treizième caisse est identique aux douze autres (K-E10), dans une loge à sa hauteur. Sa consommation : 12 W pour l'œil, la régulation et les aimants ; 130 W de moteurs pendant les quelque 3 minutes actives de chaque arrêt, soit 39 W en moyenne pour 6 arrêts. Total 51 W : 300 / 51 = 5,9 h sans réseau. En temps normal la ligne la maintient pleine. Au passage de relève, on l'échange pour la faire éprouver avec les autres. Ses bras, privés de courant, ne peuvent pas le faire : un inscrit tire la caisse et pousse la neuve à la main, et le postier reste 20 s aveugle.

**Son esprit.** Même balancier à 2,5 Hz qu'un gabarit (K-C05), mais barillet remonté par le [surpresseur](alimentation-du-poste.md). Autonomie 30 h (K-E13). Le régulateur est logé au coin nord, loin du tampon, pour rester sous 60 °C (K-T01) ; l'hiver, un volet se ferme pour le garder tiède.

**Sa place dans la ville.** 18 inscrits, 9 actifs à la fois (K-P06). Il les connaît par la forme de leurs épaules, le jeu de leurs rivets, le poids sur la dalle. Sa vue de dos est meilleure que leur mémoire d'eux-mêmes.

**Sa dette.** Comme tout Ouvré il appartient à la Fonderie (R-S02). Un corps de poste vaut 38 000 th (local). Son livret est rivé à l'intérieur de sa porte : il se poinçonne lui-même, et ne peut pas tricher sans que les tambours le disent.

## Expression

Trois bras, et aucun visage (R-B05). Cinq canaux :

| Canal | Joie | Peur | Fatigue |
|---|---|---|---|
| Jalousies | Ouvertes, qui frémissent | Ferment du bas vers le haut | Mi-closes, inégales |
| Cadence du cœur | Coups ronds | Saute un coup | Traîne |
| Voix | Claire, deux anches ensemble | Se tait | Plus grave, souffle |
| Miroir | Suit le client parti | Se tourne vers le mur | Penche |
| Bras | Petit bras qui tape la mesure | Les trois repliés en croix | Pendent sous leur butée |

Quand il est content, il fait avancer la noria d'une case pour rien.

## Pièces

### ENE-POSTE-POS-01 Œil de linteau

| Champ | Valeur |
|---|---|
| Fonction | Voir la borne et le miroir |
| Matière | Lentille de verre, iris à 9 lames d'acier, plaque de sélénium, tube de laiton |
| Cotes (mm) | Ø 80 ; tube 140 ; à 2 300 du sol |
| Liaison | Rotule sur le linteau, deux moteurs et câbles |
| Mouvement | ± 40° en lacet, ± 30° en site |
| Usure visible | Visière cabossée, suie essuyée en demi-lune |
| Son | Froissement de lames |
| Défaillance | Lame cassée : un coin de lumière blanche, il confond les séries proches |

### ENE-POSTE-POS-02 Pavillon et anches

| Champ | Valeur |
|---|---|
| Fonction | Parler |
| Matière | Pavillon de laiton repoussé, seize anches de laiton (la gamme que lisent les [peignes d'écoute](../../automate/tete/oreille-et-hublot.md)), sommier de bronze, tiroirs à cames |
| Cotes (mm) | Pavillon Ø 220 ; anches 20 à 90 ; prise Ø 8 sur le Capillaire |
| Liaison | Au-dessus du guichet ; soufflet de secours en toile goudronnée |
| Mouvement | Tiroirs ouvrant une ou deux anches, volet de timbre au col |
| Usure visible | Vert-de-gris à la lèvre du pavillon, anche remplacée plus claire |
| Son | Voix d'harmonium lente, qui bave quand l'eau condense |
| Défaillance | Veine coupée : il ne reste que le soufflet, un chuchotement |

### ENE-POSTE-POS-03 Cornets d'écoute

| Champ | Valeur |
|---|---|
| Fonction | Entendre le client et juger la charge à l'oreille |
| Matière | Deux cornets de cuivre, diaphragme de tôle mince, tringle vers les relais |
| Cotes (mm) | Ouverture Ø 120 et Ø 60 |
| Liaison | L'un contre la lance, l'autre vers la rue |
| Mouvement | Diaphragme à peine visible, petite aiguille témoin |
| Usure visible | Grillage enfoncé par un coup ancien |
| Son | Aucun : ils reçoivent |
| Défaillance | Diaphragme fendu : il arrête l'injection trop tôt ou trop tard, et le client juge son honnêteté là-dessus |

### ENE-POSTE-POS-04 Petit bras de guichet

| Champ | Valeur |
|---|---|
| Fonction | Percer, peser, régler le pointeau, essuyer le miroir, remonter |
| Matière | Tringles de laiton, poignet à câbles, main à trois doigts garnis de cuivre |
| Cotes (mm) | Longueur 720 en trois segments ; pince 40 |
| Liaison | Épaule dans le bâti, derrière la vitre |
| Mouvement | Le plus rapide et le plus libre des trois |
| Usure visible | Doigts noircis, un anneau offert glissé à la base d'un doigt |
| Son | Cliquetis de tambours à câble |
| Défaillance | Câble rompu : un doigt pend, il écrit mal ses trous |

Les deux autres membres sont décrits aux fiches [râtelier](ratelier-a-batteries.md) et [bras d'injection](bras-d-injection.md).

### ENE-POSTE-POS-05 Régulateur et cahier de cames

| Champ | Valeur |
|---|---|
| Fonction | Tenir l'esprit : rituel, visages de dos, caractère, mémoire |
| Matière | Platine de laiton, balancier, cylindres gravés, rubis de verre aux pivots |
| Cotes (mm) | Boîtier 300 × 240 × 160 ; hublot Ø 94 ; 40 cames de geste (local) |
| Liaison | Suspendu par quatre ressorts, à l'écart des chocs de la dalle |
| Mouvement | Balancier à 2,5 Hz, tambours qui avancent quand il se souvient |
| Usure visible | Vitre du hublot rayée, came ajoutée de travers |
| Son | Tic-tac perceptible l'oreille contre la fonte |
| Défaillance | Surchauffe : il répète un geste, repousse la même caisse |

### ENE-POSTE-POS-06 Carré de remontage

| Champ | Valeur |
|---|---|
| Fonction | Remonter l'esprit quand le cœur ne bat plus |
| Matière | Carré d'acier de 9, capuchon de laiton à chaînette, roue à rochet |
| Cotes (mm) | 9 × 9 × 14 ; 40 tours (K-E14) |
| Liaison | Sur le barillet, dépasse de la façade à 1 000 du sol |
| Mouvement | Manuel, à la clé |
| Usure visible | Angles arrondis, métal brillant : beaucoup de clés y sont passées |
| Son | Cliquet lent |
| Défaillance | Carré foiré : il faut un ajusteur avant la trentième heure |

## Montage dans l'ordre

1. Coulée du régulateur à part, cames d'origine gravées à la Fonderie.
2. Pose du bâti, puis des bras, puis de l'œil et de la voix.
3. Remontage à la clé, mise en route du balancier : c'est sa naissance.
4. Présentation des dix-huit inscrits, de dos, un par un.

## Pannes et réparation de fortune

- **Vapeur coupée trop longtemps.** Les clients se relaient à la clé, quelques tours chacun. La Fonderie ne l'interdit pas, elle ne l'a simplement pas prévu.
- **Œil mort.** Il travaille au toucher et demande aux clients de se nommer.
- **Arrêt total.** Barillet immobile, il est mort ; la [refonte](../../societe/fonderie/procedure-de-refonte.md) efface les cames et recoule la façade pour un autre.

## Pour la 3D

- Générateurs : façade et roues communes, bras à trois segments (R-P04).
- Niveau de détail : anches, hublot et carré à 10 cm ; jalousies et miroir à 1 m ; silhouette à 10 m, une niche à un œil au-dessus d'un col de cygne.
- Animation : battement lent des jalousies, 4 s, miroir qui accompagne les départs, petit bras à vitesse rapide contre les deux autres, lents et lourds.

## Un détail qui raconte

Ferréol, postier du 4-0112, est de série V, coulé en l'an 67. Une de ses jalousies ne ferme plus depuis un hiver de coupure où ses inscrits l'ont tenu éveillé à la clé pendant trois jours. Il aurait pu la faire redresser. Il l'a payée, la pièce est dans son socle, et il ne la pose pas.
