# AUT-OSS-CAGE : Cage et berceau dorsal

[Ossature](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

Faire du haut du tronc un seul solide, posé sur la dernière vertèbre : il loge le multiplicateur devant, pend derrière lui l'accumulateur et la batterie comme une hotte, et reçoit les épaules, la tête et les cheminées. Masse : 8,5 kg (K-C02).

**Cinq questions (R-M01).** Source et transformation : aucune, c'est une charpente. Mouvement : il suit la colonne ; la batterie coulisse, les portes s'ouvrent. Rejet : la chaleur de l'accumulateur, 140 W à l'atelier à +25 °C, 173 W à −9 °C (K-E08). Entretien : vis de couture et appuis contrôlés chaque cinquaine, batterie sortie par le postier à chaque échange.

## Principe

**La disposition.** Accumulateur à droite : cuve et laine dans un gabarit de Ø 220 (local, K-E07, K-E08). Batterie à gauche, coffre haut de 260, large de 180, profond de 340 (local), pour une [caisse](../energie-embarquee/batterie-nickel-fer.md) de 330 × 140 × 230 entrée dans sa longueur. Entre les deux, une rainure de 40 mm (local) : la couture, laissée ouverte, où passent la chaîne et les croissants de la [colonne](bassin-et-colonne.md). Largeur du dos : 180 + 40 + 220 = 440 mm. Le multiplicateur est en travers de la poitrine, devant le haut de la colonne, où il contrebalance une part du dos.

**La hotte.** Accumulateur plein 14 kg, batterie 12 kg (K-C02), appuis 2,6 kg : 28,6 kg. Avec un choc de 3 fois le poids (local) : 28,6 × 9,81 × 3 = 842 N. Le centre de masse est à 140 mm derrière le plan d'attache ; deux rangs de vis écartés de 220 mm reprennent 842 × 140 / 220 = 536 N d'arrachement. Par vis (quatre de Ø 10) : √(210² + 268²) = 341 N, soit 4,3 MPa.

**La dilatation.** L'accumulateur passe de − 9 °C (K-V04) à 201 °C (K-E01). Acier, 12 × 10⁻⁶ par degré (local) : en longueur 12 × 10⁻⁶ × 210 × 440 = 1,11 mm, en diamètre 0,42 mm. Un appui fixe en bas, un appui glissant en haut.

**Le pont de chaleur.** La cuve repose sur six plots de porcelaine de 10 × 10 mm traversant les 25 mm de laine de laitier. Conduction 1,5 W/m·K (local), écart 175 K à l'atelier : 1,5 × 6 × 10⁻⁴ × 175 / 0,025 = 6,3 W, soit 4,5 % des 140 W (K-E08). Des appuis d'acier en perdraient trente fois plus.

## Pièces

### AUT-OSS-CAGE-01 Demi-caisson droit

| Champ | Valeur |
|---|---|
| Fonction | Moitié série VII du coffre thoracique : platine d'épaule, demi-collet de cou, prise du manomètre. 1,6 kg |
| Matière | Tôle d'acier 2 mm, joues de laiton 70/30 (K-M07) |
| Cotes (mm) | 250 de haut, 230 de large, 240 de profond (local) ; bords tombés de 20 |
| Liaison | Dix vis de couture de Ø 10, tête carrée (local, K-M05) ; assise sur V4 |
| Mouvement | Aucun propre |
| Usure visible | Laiton terni sous les cerces, poli autour du manomètre (K-C07) |
| Son | Timbre clair quand une pelle le heurte |
| Défaillance | Bord fissuré à une vis : la porte droite ne ferme plus d'aplomb (R-M09) |

### AUT-OSS-CAGE-02 Demi-caisson gauche

| Champ | Valeur |
|---|---|
| Fonction | Moitié série III, mêmes offices, à gauche. 2,1 kg |
| Matière | Fer noir, cornières et tôle de 3 mm |
| Cotes (mm) | 250 × 230 × 240 ; rivets Ø 6 au pas de 18 (K-M06) |
| Liaison | Face aux dix vis du droit ; trous ovalisés de 2 mm pour l'écart des gabarits |
| Mouvement | Aucun propre |
| Usure visible | Têtes de rivets dépareillées, rouille en coulure sous le collet |
| Son | Note sourde et longue |
| Défaillance | Rivet sauté : un cliquetis à chaque pas, un trou noir dans la rangée |

### AUT-OSS-CAGE-03 Berceau d'accumulateur

| Champ | Valeur |
|---|---|
| Fonction | Tenir la [cuve](../energie-embarquee/accumulateur-vapeur.md) sans la brider ni la refroidir. 1,6 kg |
| Matière | Deux montants d'acier en U, deux sangles d'acier, six plots de porcelaine |
| Cotes (mm) | Montants 440 × 30 × 3 ; sangles 40 × 2 ; plots 10 × 10 × 25 |
| Liaison | Vissé au caisson droit ; en bas sabot fixe, en haut sangle sur lame ressort, 2 mm de jeu |
| Mouvement | La cuve s'allonge de 1,1 mm vers le haut |
| Usure visible | Trace brillante de glissement sous la sangle haute, plots jaunis |
| Son | Tics espacés pendant la chauffe, après chaque injection |
| Défaillance | Plot fêlé : la cuve ballotte, choc audible au pas, point chaud qui fume sur l'enveloppe |

Trois plots portent l'appui : 14 × 9,81 × 3 = 412 N sur 300 mm², soit 1,4 MPa.

### AUT-OSS-CAGE-04 Coulisses de batterie

| Champ | Valeur |
|---|---|
| Fonction | Recevoir le coffre de la [batterie](../energie-embarquee/batterie-nickel-fer.md) et le laisser sortir par l'arrière au poste (K-P01, K-E10). 1,0 kg |
| Matière | Coulisses de bronze de série VII sur montants de fer de série III, butoirs de cuivre |
| Cotes (mm) | Logement 156 × 232 × 340 avant cales ; course 330 |
| Liaison | Riveté au caisson gauche par une plaque d'adaptation de 4 mm |
| Mouvement | Translation horizontale ; verrou à quart de tour |
| Usure visible | Bronze lustré sur les deux tiers, peinture du postier sur l'entrée |
| Son | Glissement rauque, claquement du verrou |
| Défaillance | Montant faussé : le coffre coince à mi-course, le postier frappe au maillet, la file s'allonge |

Le logement d'origine était plus large : la série III portait un coffre qui n'existe plus au râtelier. Deux cales vissées rattrapent 14 mm (local). Voir [adaptateurs](../couture-des-deux-moities/adaptateurs-d-energie.md).

### AUT-OSS-CAGE-05 Porte-multiplicateur

| Champ | Valeur |
|---|---|
| Fonction | Tenir le [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) en travers de la poitrine et encaisser ses coups. 0,8 kg |
| Matière | Deux flasques d'acier forgé, cales de cuivre rouge |
| Cotes (mm) | Berceau pour Ø 240, longueur 420, axe transversal (local) |
| Liaison | Un flasque par demi-caisson ; quatre vis carrées Ø 8 |
| Mouvement | Aucun ; 0,3 mm de débattement sur les cales |
| Usure visible | Cales écrasées, huile brune dans le fond |
| Son | Battement mat à chaque course de pompe |
| Défaillance | Vis desserrée : tremblement de toute la poitrine, aiguille du manomètre floue |

### AUT-OSS-CAGE-06 Platine de sommet

| Champ | Valeur |
|---|---|
| Fonction | Refermer le haut de la rainure, porter les trois cheminées, l'anneau de levage et la plaque de série. 0,6 kg |
| Matière | Fer noir 6 mm, plaque de laiton rivée |
| Cotes (mm) | 180 × 90 ; plaque des cheminées 120 × 80 (K-C06) ; anneau Ø 60 ; plaque 60 × 40 |
| Liaison | À cheval sur les deux moitiés, six vis Ø 8 ; [cheminées](../vapeur-et-echappement/cheminees-dorsales.md) derrière la tête |
| Mouvement | Anneau pivotant |
| Usure visible | Suie en éventail, anneau poli par les crochets de chantier |
| Son | Tintement de l'anneau à la marche |
| Défaillance | Anneau fendu : on ne peut plus hisser le 0417 quand il est froid |

L'anneau tient 145 kg (K-C01) avec un coefficient 6 (local) : 8,5 kN. Plaque : « PROPRIÉTÉ DE LA FONDERIE · 0417 · SÉRIE VII » (R-S02, R-D06). La moitié gauche de la mention manque d'alignement : elle a été frappée en deux fois.

### AUT-OSS-CAGE-07 Portes à cerces

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la poitrine comme une porte de foyer (R-M08) et porter le capotage. 0,8 kg pour les deux |
| Matière | Droite : trois cerces d'acier à filet de laiton. Gauche : trois cerces de fer |
| Cotes (mm) | Cerces 20 × 3, cintrées au rayon 130, écartées de 70 (local) |
| Liaison | Charnières sur les flancs ; fermeture sur la couture, loquet à droite, goupille à gauche |
| Mouvement | Ouverture de 100° |
| Usure visible | Poignées polies, cerce gauche du milieu redressée au marteau |
| Son | Droite : déclic. Gauche : goupille tirée, puis gémissement de gond |
| Défaillance | Goupille perdue : la porte bat à la marche ; un fil de fer la remplace |

## Montage dans l'ordre

1. Présenter les deux demi-caissons, poser les vis de couture sans serrer.
2. Serrer depuis le milieu vers les bords, puis asseoir sur V4.
3. Poser le porte-multiplicateur, puis le multiplicateur.
4. Visser berceau et coulisses, vérifier la rainure à 40 mm avec un gabarit.
5. Poser la platine de sommet.
6. Présenter la cuve froide et vide sur ses plots, sangler, raccorder.
7. Accrocher les portes, puis engager la batterie.

## Pannes et réparation de fortune

- Plot cassé : tesson de vaisselle émaillée taillé à la meule, calé à la tresse de laine de laitier.
- Vis de couture perdue : vis de série III plus longue, rondelle de cuivre.
- Coulisse grippée : suie grasse grattée, pointe de graphite.

Voir [flasques et boulonnerie](../couture-des-deux-moities/flasques-et-boulonnerie.md) et [plan de graissage](../entretien-et-pannes/plan-de-graissage.md).

## Pour la 3D

[Générateurs](../../production/pipeline/generateurs-parametriques.md) pour vis, rivets et cerces (R-P04). La rainure doit laisser voir la chaîne en contre-jour. Animer : coulisse sur 330 mm, portes sur 100°, anneau pendant, tics de dilatation après injection.

## Un détail qui raconte

Sous le collet gauche, visible seulement porte ouverte, un matricule limé qu'on lit encore en lumière rasante : III-6158. Au-dessous, au poinçon neuf, 0417. L'Assembleuse n'a effacé que ce que le contrôle regarde.
