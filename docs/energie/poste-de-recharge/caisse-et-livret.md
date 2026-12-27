# ENE-POSTE-CAI Caisse et livret

Sous-système : [poste de recharge](README.md). Constantes : K-A01 à K-A09, K-P02, K-P08, K-M01, K-M02, K-M06. Règles : R-M01, R-M02, R-M07, R-S01, R-S02, R-S03.

## Fonction

Le guichet inscrit ce que chaque arrêt coûte. Il encaisse des jetons des affranchis (2 % de la population, K-A02) et perce le livret de cuivre de tous les autres. Il compte aussi, pour la Fonderie, ce que le poste a vendu, afin que le postier ne puisse rien offrir.

Cinq questions (R-M01). Source : moteur 24 V du bras de guichet. Transformation : rotation en effort de genou, puis en cisaillement. Mouvement : poinçon, tambours, trieur, tirette. Rejet : confettis de cuivre, cliquetis. Entretien : le postier vide le godet ; la Fonderie relève et plombe.

## Principe et calcul

**Des trous.** Une écriture s'efface, un trou non. La feuille de cuivre de 0,3 mm est percée selon un code : un rond pour une injection (1 th, K-A04), un carré pour une caisse (2 th, K-A05), une fente pour les intérêts du jour (3 th, K-A06), percée au premier arrêt. La journée de travail, 14 th (K-A03), est frappée par l'employeur sur deux feuilles à part, sous la couverture arrière ([livret et dette](../../societe/economie/livret-et-calcul-de-la-dette.md)). Les vingt feuilles du guichet ne portent donc que des percements que chacun sait lire.

**L'effort.** Découper demande F = résistance au cisaillement × périmètre × épaisseur, soit 160 MPa (cuivre recuit, local).

| Poinçon | Périmètre (mm) | Effort (N) |
|---|---|---|
| Rond Ø 2 | 6,3 | 302 |
| Carré 2 × 2 | 8 | 384 |
| Fente 1 × 4 | 10 | 480 |

Une genouillère à 4° donne un gain de 7 : un moteur qui pousse 80 N sur le genou obtient 560 N au poinçon.

**La place.** Une grille au pas de 3 mm sur 72 × 108 mm utiles offre 24 × 36 = 864 cases par feuille. À une douzaine de percements par jour (8 ronds, 2 ou 3 carrés, 1 fente), une feuille dure environ 75 jours ; vingt feuilles couvrent près de quatre années de 400 jours (K-G02). Un vieil Ouvré porte plusieurs livrets liés par un fil.

**Le compte.** Le solde moyen d'un jour travaillé est de −1,6 th (K-A07). Le guichet ne calcule rien : il perce. Le total est lu par la Fonderie avec ses propres peignes, qui ne se trompent jamais en faveur du porteur (R-S03).

**Le compteur.** Chaque injection fait faire un tour à l'arbre d'entrée, par une came du pointeau. Pignon de 12 dents sur roue de 120, module 0,5 : entraxe 0,5 × 132 / 2 = 33 mm (K-M01, K-M02). Le tambour des unités avance d'un chiffre par injection ; un doigt unique entraîne la dizaine au passage du 9. Cinq tambours comptent 99 999 kg, soit près de deux ans à 144 injections par jour.

Un second compteur suit les coups du [surpresseur](alimentation-du-poste.md). Comprimer 0,46 kg demande 47 coups : si les coups dépassent de beaucoup les kilos vendus, quelqu'un pique la vapeur, et le vannier vient.

## Pièces

### ENE-POSTE-CAI-01 Tirette à livret

| Champ | Valeur |
|---|---|
| Fonction | Recevoir le livret du client et le tenir sous les poinçons |
| Matière | Plateau de laiton, pince à ressort, butées d'acier |
| Cotes (mm) | Logement 80 × 120 × 8 ; sortie 140 à 1 500 du sol, hauteur d'épaule d'un série VII |
| Liaison | Coulisse dans le bâti, à gauche, à portée d'une main passée par-dessus l'épaule |
| Mouvement | Sort pour prendre, rentre ; avance pas à pas de 3 mm en deux axes |
| Usure visible | Laiton blanchi aux doigts, rayures parallèles des reliures |
| Son | Glissement, puis claquement de la pince |
| Défaillance | Pas sauté : deux trous se chevauchent, et c'est le porteur qui paie les deux |

### ENE-POSTE-CAI-02 Poinçonneuse à trois têtes

| Champ | Valeur |
|---|---|
| Fonction | Percer rond, carré ou fente |
| Matière | Poinçons et matrices d'acier au creuset trempé, barillet de bronze, genouillère de fer |
| Cotes (mm) | Barillet Ø 90 ; jeu poinçon-matrice 0,02 ; course 3 |
| Liaison | Sur la platine du guichet, au-dessus de la tirette |
| Mouvement | Le barillet tourne de 120°, le genou frappe, un ressort relève |
| Usure visible | Bavure qui s'élargit, à affûter à la pierre à chaque fournée |
| Son | « Tac » clair, plus sourd pour la fente |
| Défaillance | Poinçon cassé : le trou reste borgne, bosse sans ouverture, que la Fonderie compte quand même |

La bavure sort toujours du même côté. Un trou rebouché à la brasure se voit à la lampe : la grande spécialité des [Souffleurs](../../societe/factions/souffleurs.md) est de le faire sans que cela se voie.

### ENE-POSTE-CAI-03 Le livret

| Champ | Valeur |
|---|---|
| Fonction | Porter la dette et l'identité |
| Matière | Vingt feuilles de cuivre à percer, deux feuilles de frappe, couvertures de laiton, deux anneaux d'acier |
| Cotes (mm) | 80 × 120 ; feuille 0,3 ; épaisseur totale 8 |
| Liaison | Chaînette au flanc de son porteur |
| Mouvement | Se feuillette |
| Usure visible | Cuivre bruni, coins cornés, vert-de-gris chez ceux qui dorment dehors |
| Son | Bruissement métallique, très reconnaissable dans une file |
| Défaillance | Perdu : la Fonderie en frappe un neuf au total le plus défavorable connu |

Couverture : matricule, série, moule, « Propriété de la Fonderie » (R-S02).

### ENE-POSTE-CAI-04 Trieur à jetons

| Champ | Valeur |
|---|---|
| Fonction | Encaisser le paiement comptant des affranchis et rejeter les faux |
| Matière | Rampe de laiton, gabarit d'acier, balance à fléau, godet de fonte |
| Cotes (mm) | Jeton de 1 th : Ø 28 × 2,5 ; fente 29 × 3 ; masse 13 g à ± 0,4 |
| Liaison | Sous l'enseigne, vers un coffre scellé dans le socle |
| Mouvement | Le jeton roule, tombe sur le fléau, bascule vers le coffre ou revient |
| Usure visible | Rampe polie en un sillon, marques de pinces sur la serrure |
| Son | Roulement, puis un « ting » ou un retour sec |
| Défaillance | Fléau encrassé : les bons jetons reviennent, l'affranchi s'emporte |

### ENE-POSTE-CAI-05 Compteur à tambours

| Champ | Valeur |
|---|---|
| Fonction | Totaliser les kilos facturés |
| Matière | Tambours de fer-blanc émaillé, roues de laiton, axes d'acier, vitre épaisse |
| Cotes (mm) | 5 tambours Ø 33 × 14 ; 12 et 120 dents, m 0,5 ; fenêtre 80 × 18 |
| Liaison | Came du pointeau, tringle et rochet ; capot plombé |
| Mouvement | Un chiffre par injection, report en cascade |
| Usure visible | Chiffres jaunis, plombs superposés |
| Son | Ronflement bref quand trois tambours tournent ensemble |
| Défaillance | Doigt de report cassé : mille injections disparaissent, et le postier est accusé |

### ENE-POSTE-CAI-06 Godet à confettis

| Champ | Valeur |
|---|---|
| Fonction | Recueillir les découpes de cuivre |
| Matière | Tiroir de tôle, couvercle à clé |
| Cotes (mm) | 60 × 90 × 40 |
| Liaison | Sous les matrices |
| Mouvement | Se vide à chaque relevé |
| Usure visible | Poussière rouge aux angles |
| Son | Grésil léger à chaque frappe |
| Défaillance | Plein : les découpes remontent et coincent le barillet |

La Fonderie pèse le godet : environ 8 mg par rond. Il manque toujours quelques grammes.

## Montage dans l'ordre

1. Fixer la platine et les matrices, aligner les poinçons au calibre.
2. Monter la tirette et ses deux rochets de pas.
3. Accoupler genouillère, barillet et moteur ; percer une feuille d'essai.
4. Monter compteur, came du pointeau et trieur.
5. Plomber le compteur ; la Fonderie relève le chiffre de départ.

## Pannes et réparation de fortune

- **Poinçonneuse bloquée.** Poinçon à main et maillet de fonte, sur un tas de laiton ; le client témoigne.
- **Coffre plein.** Les jetons vont dans un sac de mailles pendu à l'intérieur, au risque du postier.
- **Compteur faux.** Aucun remède autorisé. Un postier qui ouvre le plomb est refondu.

## Pour la 3D

- Générateurs : engrenages paramétriques aux dents exactes, feuille de livret à trous générés depuis un compte réel (R-P04).
- Niveau de détail : bavures et code lisibles à 10 cm ; tirette et trieur à 1 m.
- Animation : tirette 0,5 s, barillet 0,3 s, frappe 0,08 s avec un recul de la platine ; un confetti tombe.

## Un détail qui raconte

À la dernière feuille d'un livret resté sur le guichet, les ronds s'arrêtent au milieu d'une ligne. Ferréol ne l'a pas rendu à la Fonderie. Chaque matin, il déplace la tirette d'un pas, puis la ramène, sans frapper.
