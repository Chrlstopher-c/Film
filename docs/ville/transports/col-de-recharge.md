# VIL-TRANS-COL Le col de recharge

Sous-système : [transports](README.md). Constantes : K-N06, K-P06, K-P08, K-A01, K-A03, K-M01, K-M02, K-M06, K-V04. Règles : R-M01, R-M02, R-M05, R-M08, R-M10, R-V04.

## 1. Fonction

Une colonne de plein pour rouleurs, piquée sous l'Artère au coin des Rivets. La [porteuse de vapeur](../../bestiaire/rouleurs/porteuse-de-vapeur.md) y reprend ses 23 kg à vendre ; la [citerne](../../bestiaire/rouleurs/citerne.md) y prend sa vapeur et son eau, tiède, vers 30 °C (local) ; la [chèvre](../../bestiaire/rouleurs/chevre-a-vapeur.md) et les autres foyers, leur eau. Deux cols superposés pivotent au-dessus de la chaussée : en haut la vapeur, en bas l'eau. Un poste ne suffit pas : il livre 16 bar, et la porteuse en demande 20 pour servir des clients à 16 ([alimentation du poste](../../energie/poste-de-recharge/alimentation-du-poste.md)).

## 2. Principe et calcul

**Le surpresseur.** La vapeur à comprimer vient de l'[Artère](../../energie/reseau-vapeur/arteres.md) à 16 bar. La vapeur motrice en vient aussi, ramenée à 10 bar par un détendeur, admise au quart de la course puis détendue jusqu'à 4 bar (K-N06).

- Pression moyenne motrice : 10 × 0,25 × (1 + ln 4) = 6,0 bar, soit 2,0 nets sur Ø 260 : 9,0 kN à 85 %.
- Résistance à 20 bar : (20 − 16) bar sur Ø 160 = 8,0 kN.

La machine cale d'elle-même vers 20,4 bar, sans régulateur.

**Un plein.** Course 250, double effet : 10 L par tour, 73 g à 16 bar (8,08 kg/m³, rendement de remplissage 0,9, local). Un coup par seconde pendant 5 min 30 : 330 coups, **24 kg**. C'est ce que 1 000 kg d'eau rendent en retombant de 20 à 16,3 bar. La motrice en boit 11 de plus, rendus au Capillaire et revendus.

**La citerne.** Il ne lui faut que 16 bar. Un robinet de dérivation la branche droit sur l'Artère, pistons arrêtés.

**Au bout de ligne.** Une Artère perd 0,76 bar par kilomètre. Quand elle n'arrive qu'à 13,7 bar, le col cale vers 18 : la porteuse repart avec la moitié de ses injections.

**Le compte.** Le compteur avance d'un therme tous les onze coups : 330 coups, 30 th (K-A01, au barème du kilo facturé, K-P08). Il compte les coups et non la pression. Un col qui cale bas facture le même plein. La porteuse paie, et ses clients de la fin de tournée restent froids. Par la dérivation, aucun coup ne tombe : le pompiste frappe à la citerne un plein entier, 62 th, quoi qu'il restât dans sa cuve. L'eau se compte en litres sur un second tambour. Un pompiste tient la colonne pour 14 th par jour (K-A03), jamais versés.

**Le joint tournant.** La vapeur vive ne passe une articulation que chez les gros Ouvrés (R-M05). Le col, qui n'en est pas un, ne tourne donc jamais sous pression : un verrou retient le volant de vanne tant que le col n'est pas au-dessus de la chaussée, et la vanne ouverte retient le col.

**Cinq questions (R-M01).** Source : vapeur d'Artère ; conduite d'eau adoucie de la ville. Transformation : détente motrice en compression, engrenage, volant. Mouvement : pistons, vilebrequin, pivots des cols. Rejet : échappement à 4 bar vers le Capillaire, chaleur des cylindres, eau de purge. Entretien : le pompiste, graissage chaque jour, presse-étoupe chaque cinquaine.

## 3. Pièces

### VIL-TRANS-COL-01 Fût cannelé et socle

| Champ | Valeur |
|---|---|
| Fonction | Porter les deux cols et cacher les montées |
| Matière | Fonte cannelée en trois tronçons boulonnés, socle de fonte, scellement de brique |
| Cotes (mm) | Fût Ø 450, haut 5 000 ; socle 1 100 × 1 100 |
| Liaison | Tubulure prise sur le dessus de l'Artère, col de cygne descendant dans la tête du fût, robinet d'isolement à portée de bras (R-M08) |
| Mouvement | Aucun |
| Usure visible | Garde-boues de la porteuse imprimés à 60 cm, peinture refaite en minium |
| Son | Sonne creux sous la clé du pompiste |
| Défaillance | Selle décollée à la tête : un panache à 5 m qui blanchit tout le carrefour |

### VIL-TRANS-COL-02 Col à vapeur

| Champ | Valeur |
|---|---|
| Fonction | Amener la vapeur comprimée au-dessus du flanc de la cuve |
| Matière | Tube de cuivre, laine de laitier sous tôle, joint tournant à presse-étoupe de bronze, bec à baïonnette |
| Cotes (mm) | Tube Ø 60, calorifuge 50 ; portée 2 600 ; axe à 3 600 ; volant de vanne Ø 300 à 1 200 du sol |
| Liaison | Sur la tête du fût, haubané par une tige à chape ; dérivation vers l'Artère avec son robinet, sous le volant de vanne |
| Mouvement | Pivote de 90° en 5 s ; rabattu contre le trottoir au repos |
| Usure visible | Tartre au joint, tôle du calorifuge martelée par les coups de lance |
| Son | Trois clics de baïonnette, puis le souffle |
| Défaillance | Tresse cuite : jet à la rotation, au-dessus des têtes |

Le bec du col porte la même baïonnette que la bouche d'un client. La porteuse, arrêtée dans la file, déplie sa lance vers le haut et s'y branche : la vapeur remonte vers la cuve par le chemin de la vente.

### VIL-TRANS-COL-03 Col à eau et manche

| Champ | Valeur |
|---|---|
| Fonction | Remplir les caisses et les bâches des foyers |
| Matière | Tube de tôle galvanisée, manche de mailles d'acier à anneaux de bronze, chaînette |
| Cotes (mm) | Tube Ø 150 ; axe à 3 000 ; manche de 400, bas à 2 550 au plus bas |
| Liaison | Pivot indépendant sous le col à vapeur ; vanne enterrée à vis et vidange au pied |
| Mouvement | Pivote de 90° ; on guide la manche à la chaînette |
| Usure visible | Glace en barbe au bout, vert-de-gris aux anneaux, chaînette polie |
| Son | Grand bruit d'eau dans une caisse vide |
| Défaillance | Vidange bouchée : l'eau reste dans le fût, gèle et fend la fonte (K-V04) |

### VIL-TRANS-COL-04 Surpresseur

| Champ | Valeur |
|---|---|
| Fonction | Porter la vapeur de 16 à 20 bar |
| Matière | Deux cylindres de fonte en tandem, tige d'acier au creuset, tiroirs, excentrique |
| Cotes (mm) | Motrice Ø 260, compression Ø 160, course 250 ; soupape à 22 bar, purge (R-M10) |
| Liaison | Au pied du fût, derrière une grille, sur bâti de fonte |
| Mouvement | Un aller-retour par seconde |
| Usure visible | Suintement brun à la tige, peinture cloquée au cylindre moteur |
| Son | Deux coups inégaux et un soupir ; le quartier les compte |
| Défaillance | Détendeur fatigué : il cale à 18 bar et personne ne le voit avant la troisième rue |

### VIL-TRANS-COL-05 Engrenage et volant

| Champ | Valeur |
|---|---|
| Fonction | Passer les fins de course |
| Matière | Roue de fonte, pignon d'acier, volant à jante lourde |
| Cotes (mm) | Roue z 120 et pignon z 30, module 4, entraxe 300 (K-M01, K-M02) ; volant Ø 700 |
| Liaison | Manivelle sur l'arbre de la roue, volant sur celui du pignon, paliers de bronze |
| Mouvement | 60 et 240 tr/min, en sens inverses |
| Usure visible | Jante brillante, dents noires de graisse |
| Son | Ronron qui dure dix secondes après le dernier coup |
| Défaillance | Arrêt au point mort : le pompiste lance la jante de la main, ou y laisse deux doigts |

### VIL-TRANS-COL-06 Cadrans, compteur et purge

| Champ | Valeur |
|---|---|
| Fonction | Dire la pression, compter la dette, chasser l'eau |
| Matière | Manomètre double sous verre, deux tambours chiffrés, robinet de laiton |
| Cotes (mm) | Cadran Ø 250, aiguille noire pour l'Artère, rouge pour le refoulement ; chiffres de 40 |
| Liaison | Sur la face du fût côté trottoir, à 1,6 m ; compteur mené par l'excentrique |
| Mouvement | Les tambours avancent d'une unité tous les onze coups |
| Usure visible | Langue de glace sous la purge, verre rayé à la hauteur de la marque des 20 bar |
| Son | Déclic du tambour, crachat de purge |
| Défaillance | Aiguille rouge collée à 20 : la porteuse part à 18 en se croyant pleine |

## 4. Montage, dans l'ordre

1. Poser le socle et la fosse de purge.
2. Aligner le bâti du surpresseur, la manivelle, la roue, le volant.
3. Boulonner le fût, raccorder l'Artère, fermer son robinet, puis le Capillaire et l'eau.
4. Poser les cols, régler le verrou, essayer la rotation vanne fermée.
5. Éprouver à 30 bar à froid, chauffer une heure purges ouvertes.

## 5. Pannes et réparation de fortune

- **Artère fermée.** Plus de plein : la porteuse vit sur ce qu'elle a, les corps arrêtés attendent. L'eau coule encore.
- **Segment cassé.** Il reste la dérivation : la porteuse repart à 16 bar et ne vend que des demi-charges.
- **Col gelé sur son pivot.** Une braise au pied, jamais un coup de masse sur le joint.
- **Manche arrachée.** Un tube de tôle serré au collier, qui éclabousse la chaussée et la glace.

## 6. Ce qu'on voit et entend

Un fût sombre à deux bras, plus haut que les têtes, à côté des cinq mètres de l'Artère. Au plein, le col de cuivre tourne au-dessus de la file, le volant s'emballe, la grille rougit à la lampe, et la rue entend 330 coups réguliers. Vapeur seulement à la purge et à la soupape (R-V04). La nuit, la manche goutte et dresse sous elle un cône de glace.

## 7. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : fonte cannelée, brides, engrenages module 4, mailles (R-P04). 30 000 triangles au plus.
- Cycles : repos (cols rabattus, goutte) ; travail (pistons à un coup par seconde, volant à quatre tours, aiguilles) ; ouvre (cols, 90° en 5 s).
- Ancres : prise, interaction action='vanne', poste metier='pompiste'.
- Plan idéal : de la chaussée, le col pivote devant l'Artère, puis la caméra descend jusqu'au volant derrière la grille.

## 8. Un détail qui raconte

Sur le socle, un pompiste a tracé à la pointe un trait par plein où le volant n'a pas fait ses 330 tours. Il y en a onze. Au-dessous, d'une autre main, quelqu'un a gravé le matricule de la porteuse.
