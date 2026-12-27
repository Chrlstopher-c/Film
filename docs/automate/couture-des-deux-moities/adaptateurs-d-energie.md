# AUT-COUT-ADAP : Adaptateurs d'énergie

[Couture](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

La moitié neuve a de l'huile et 24 V. La moitié ancienne attend une rotation et 12 V : son moteur de tronc et son accumulateur d'origine ont disparu avec lui. Les adaptateurs tirent ces deux énergies des réserves de la série VII, et rattrapent ce qui ne se visse pas.

**Cinq questions (R-M01).** Source : huile à 80 bar (K-H01) et batterie (K-E10). Transformation : pression en rotation, 24 V partagés en deux fois 12 V. Mouvement : arbre carré, tambour d'inverseur. Rejet : huile de fuite, étincelle sous capot, chaleur au diaphragme. Entretien : burette, fusible, goupille de rechange dans la [trousse](../entretien-et-pannes/trousse-de-l-ouvre.md).

## Principe et calculs

### De l'huile à l'arbre
Le [bras gauche](../bras/bras-gauche-serie-iii.md) demande 60 N·m à 60 tr/min (local), soit 377 W. Le plus fruste des moteurs suffit : deux roues de 12 dents (K-M03) qui engrènent dans un carter serré, l'huile passant autour d'elles. Module 4 (K-M01), entraxe a = 4 × (12 + 12) / 2 = 48 mm (K-M02), largeur 52. Cylindrée approchée : 2π × m² × z × b = 62,7 mL par tour.

À 70 bar aux bornes, avec 85 % de rendement (local) : couple = 7 × 10⁶ × 62,7 × 10⁻⁶ / 2π × 0,85 = 59 N·m. Les 10 bar restants tombent dans un diaphragme percé à Ø 1,6, qui borne le débit à 63 mL/s et la vitesse à 60 tr/min. Sans lui, un bras à vide s'emballerait et avalerait toute la pompe.

**Le prix.** La pompe donne 75 mL/s au plus. Le bras ancien en prend 63 ; il en reste 12 pour le droit. À pleine puissance, moteur à huile compris, 502 W entrent pour 377 sortis : 75 %. L'ancien lève moins que le neuf et coûte presque autant.

### De 24 à 12 V
La batterie n'a que deux lames. Mais ses vingt éléments sont rangés en deux rangs de dix, et la barrette qui les relie, au fond de la caisse, est exactement à 12 V. Un dard entre par le trou de pige que le postier utilise pour sonder les éléments (local).

Prendre toujours la même moitié serait fatal. Avec 4 W en 12 V (local) sur les 57 W moyens (K-E11) : le 24 V tire 53 / 24 = 2,21 A, la moitié chargée en plus 0,33 A, total 2,54 A. Elle s'éteint à 12,5 / 2,54 = 4 h 55, l'autre gardant 1,6 Ah inutiles. Un inverseur change donc de moitié toutes les 8 minutes : chacune débite 2,38 A en moyenne et dure 5 h 15 (K-E12). Le déséquilibre ne dépasse pas 0,05 Ah.

Le retour du 12 V passe par le fer noir, comme en l'an 52. Le 24 V reste à deux fils. Un seul fil neuf usé contre le châssis ne fait rien voir ; il étincelle à la bascule suivante.

## Pièces

### AUT-COUT-ADAP-01 Moteur à dents

| Champ | Valeur |
|---|---|
| Fonction | Convertir l'huile en rotation, dans un seul sens ; la boîte du bras inverse |
| Matière | Carter de bronze, roues d'acier trempé, paliers bronze |
| Cotes (mm) | 130 × 90 × 90 ; roues m 4, z 12, largeur 52, de sens opposés (R-M03) |
| Liaison | Vissé au demi-caisson droit, contre la rainure ; tiroir d'admission mené par tringle |
| Mouvement | 60 tr/min ; calé, il pousse à 80 bar sans boire |
| Usure visible | Buée brune au joint de sortie, plombs sur le diaphragme |
| Son | Miaulement à douze temps par tour, plus grave sous charge |
| Défaillance | Carter rayé par la limaille : l'arbre rampe, le bras ancien monte mollement |

### AUT-COUT-ADAP-02 Arbre carré à deux cardans

| Champ | Valeur |
|---|---|
| Fonction | Porter la rotation à travers la rainure, seule chose que le bras ancien reçoit de la moitié neuve |
| Matière | Acier ; goupille de cisaillement en laiton |
| Cotes (mm) | Carré de 16 ; portée 140 ; goupille Ø 4 à deux sections, rupture vers 75 N·m (local) |
| Liaison | Cardan à chaque bout : moteur à droite, boîte à gauche |
| Mouvement | Coulisse de 3 selon la dilatation, admet 8° de désalignement |
| Usure visible | Arêtes du carré polies, graisse projetée en couronne |
| Son | Cognement unique à chaque mise en route |
| Défaillance | Goupille coupée : le moteur miaule à vide, le bras ne répond plus (R-M09) |

### AUT-COUT-ADAP-03 Raccord bâtard de hanche

| Champ | Valeur |
|---|---|
| Fonction | Visser une conduite métrique sur le vérin gauche à filet ancien |
| Matière | Laiton massif, joint de cuivre recuit |
| Cotes (mm) | Longueur 46 ; un bout Ø 12 au pas de 1,5 ; l'autre Ø 4,5 crans, pas 1/2 cran, soit 10,1 et 1,125 (local) ; deux méplats de clé |
| Liaison | Entre le flexible du bassin et la [hanche](../jambe/hanche.md) gauche ; vanne d'isolement en amont (R-M08) |
| Mouvement | Fixe ; fouetté à chaque coup d'huile |
| Usure visible | Filets matés, ligature de fil, goutte pendante |
| Son | Coup sec dans la conduite |
| Défaillance | Filet arraché : jet brun, la cuisse gauche ne pousse plus |

### AUT-COUT-ADAP-04 Cales de coffre

| Champ | Valeur |
|---|---|
| Fonction | Faire tenir la batterie standard dans les [coulisses](../ossature/cage-et-berceau-dorsal.md) prévues pour un coffre ancien |
| Matière | Deux plats de bronze |
| Cotes (mm) | 7 d'épaisseur chacun, soit les 14 à rattraper ; longueur 200 |
| Liaison | Quatre vis fendues Ø 4, têtes noyées |
| Mouvement | La caisse glisse entre elles |
| Usure visible | Deux chemins dorés, une cale plus usée que l'autre |
| Son | Raclement au rituel d'échange |
| Défaillance | Vis sortie : la caisse accroche, le postier cogne |

### AUT-COUT-ADAP-05 Dard de milieu

| Champ | Valeur |
|---|---|
| Fonction | Toucher la barrette du dixième élément, à 12 V |
| Matière | Tige d'acier, pointe de bronze, fourreau de porcelaine, fusible à lame |
| Cotes (mm) | Ø 5, course 12, trou de caisse Ø 8 ; fusible 3 A (local) |
| Liaison | Au fond de la loge ; poussé par la bielle du verrou après la fermeture du couteau |
| Mouvement | Recule avant que la caisse ne bouge : pas d'arc près des évents |
| Usure visible | Point brillant sur la barrette de chaque caisse qui a servi le 0417 |
| Son | Petit choc après les deux claquements du verrou |
| Défaillance | Fusible fondu : lueur gauche éteinte, volet fermé par son ressort |

Le dard n'a aucun tampon. Le postier le voit à chaque échange.

### AUT-COUT-ADAP-06 Inverseur à bascule

| Champ | Valeur |
|---|---|
| Fonction | Brancher le 12 V tantôt sur la moitié basse, tantôt sur la haute |
| Matière | Deux couteaux de cuivre, socle de porcelaine, ressort d'acier, came de laiton |
| Cotes (mm) | 70 × 45 × 30 ; came à deux crans sur un arbre d'un tour en 16 minutes, mené depuis la roue de vis du cahier (1 tr/min) par deux étages 12/24 et 12/96, m 0,5, a = 9 et 27 (local) |
| Liaison | Sur la plaque des relais ; mené par le moteur du [cahier de cames](../regulateur/cahier-de-cames.md), sans rien prendre au barillet |
| Mouvement | La came arme, le ressort bascule en 10 ms ; les deux pôles ouvrent avant de fermer |
| Usure visible | Couteaux noircis, verre de capot piqué |
| Son | « Tac » toutes les 8 minutes, et la lueur gauche cligne |
| Défaillance | Ressort cassé : une moitié se vide seule, il reste 4 h 55 au lieu de 5 h 15 |

## Montage dans l'ordre

1. Cales dans les coulisses, essai de la caisse à la main.
2. Dard et bielle, verrou ouvert ; régler l'avance du couteau avant le dard.
3. Inverseur, fil du milieu par la gaine électrique du [cou](../vapeur-et-echappement/tuyauterie-du-cou.md).
4. Moteur, arbre, goupille neuve ; tourner l'arbre à la main.
5. Raccord de hanche, purge au point haut, essai à 80 bar.

## Pannes et réparation de fortune

- **Goupille** : un clou d'acier la remplace et ne casse plus ; la prochaine secousse prendra une dent à la boîte.
- **Fusible du dard** : brin unique de fil de plomb, jamais de cuivre.
- **Diaphragme bouché** : le percer à l'aiguille. Trop large, il donne un bras gauche vif et un droit presque mort.

## Pour la 3D

[Générateurs](../../production/pipeline/generateurs-parametriques.md) pour les deux roues, les vis et les tubes (R-P04). Animation : arbre à un tour par seconde, départ et arrêt nets ; dard 12 mm après le verrou ; couteaux en une image, avec clignement de la lueur sur deux. Capot du moteur fermé, capot de l'inverseur en verre.

## Un détail qui raconte

Le 0417 ne possède pas de montre. Dans les files et les nuits de veille, il compte les clignements de sa moitié gauche : sept font près d'une heure.
