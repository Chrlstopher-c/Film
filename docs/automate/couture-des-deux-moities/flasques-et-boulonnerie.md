# AUT-COUT-FLAS : Flasques et boulonnerie

[Couture](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

Tenir les deux demi-châssis de l'[ossature](../ossature/README.md) par 22 vis de couture (local, K-C03), les laisser se dilater chacun à sa façon, séparer laiton et fer noir, rester démontable à la clé (R-M08).

**Cinq questions (R-M01).** Source : aucune, c'est une charpente. Transformation : des efforts verticaux deviennent frottement entre les rives. Mouvement : glissements de quelques dixièmes. Rejet : condensation, craquements. Entretien : le 0417 et un voisin d'équipe, à chaque cinquaine ; aucun poste n'y touche.

## Principe et calculs

**La concordance.** La série VII perce au pas métrique, 30 mm pour du Ø 10 (trois diamètres, comme ses rivets, K-M06). La série III compte en crans de 2,25 mm (local) et perce tous les 10 crans, soit 22,5 mm. Les deux peignes ne tombent face à face que tous les 90 mm : trois pas neufs font quatre pas anciens. La vis de couture n'existe que là. Entre deux, chaque rive garde ses trous pour ses propres tôles, et l'on voit un boulon traversant, puis des perçages qui se ratent.

**Charge.** Sur le seul appui gauche, la moitié droite, environ 72 kg (local), pend à 110 mm du plan : 72 × 9,81 × 0,11 = 78 N·m, soit 155 N·m au choc du talon (coefficient 2, local). Une charge de 100 kg (K-H05) tenue à 300 mm à droite ajoute 294 N·m. Total 450 N·m. Sur 200 mm de hauteur utile au caisson, il faut 2,25 kN de traction en haut, environ 1,1 kN par vis d'une paire.

**Serrage.** Précharge 8 kN par vis (local). Couple : 0,2 × 8 000 × 0,010 = 16 N·m, soit 107 N au bout d'une clé de 150 mm. La précharge vaut sept fois l'effort qui voudrait ouvrir le joint. Cisaillement vertical : (72 + 100) × 9,81 × 2 = 3,4 kN. Frottement disponible sur les dix vis du caisson : 10 × 8 000 × 0,2 = 16 kN, marge 4,7. Les vis ne travaillent donc pas en cisaillement tant qu'elles sont serrées.

**Pourquoi la porcelaine.** Une toile goudronnée serrée flue, et la précharge tombe en une saison. Chaque vis traverse donc une galette de porcelaine de 3 mm qui porte tout l'effort : couronne Ø 24/10,5, 366 mm², 22 MPa. La toile, épaisse de 3,5 au repos, n'est écrasée qu'à 3.

**Deux températures.** Le côté droit porte la cuve et reste tiède ; le gauche loge la batterie et reste froid. Pour 50 K d'écart (local) sur 440 mm, avec 12 × 10⁻⁶ par kelvin : 0,26 mm. Les trous de la rive ancienne sont oblongs, 10,5 × 11. La [couture de tête](../tete/calotte-et-plaques.md), elle, traite la dilatation de deux métaux différents.

**Le courant.** La porcelaine n'isole pas les moitiés : la couronne de virage et les axes du dos les relient. Elle écarte seulement les métaux de 3 mm, assez pour qu'un film de condensat n'y fasse pas pile.

**Répartition des 22 vis.**

| Zone | Vis | Particularité |
|---|---|---|
| Demi-bassins | 4 | Sous la couronne, avec la cale de bronze de 1,5 |
| Tourelle | 3 | Accessibles après rotation à 35° |
| Demi-caissons | 10 | Portent les bras et la charge |
| Plastron bas | 5 | Sous le multiplicateur, les premières à se gorger d'huile |

Au dos, la rainure de 40 mm reste ouverte pour la chaîne de colonne. Les axes, la [couronne](../ossature/roulements-et-paliers.md) et la platine de sommet la pontent.

## Pièces

### AUT-COUT-FLAS-01 Rive de série VII

| Champ | Valeur |
|---|---|
| Fonction | Bord d'appui de la moitié neuve, référence de tous les gabarits |
| Matière | Acier au creuset dressé (K-M07) |
| Cotes (mm) | Plat 30 × 4 ; perçages Ø 10,5 au pas de 30 ; dressage à 0,1 |
| Liaison | Rivetée Ø 6 au pas de 18 sur les tôles (K-M06) |
| Mouvement | Fixe, c'est elle qui fait foi |
| Usure visible | Filet brun de condensat, marque « VII » et « Propriété de la Fonderie » (R-S02) |
| Son | Tinte clair sous la clé |
| Défaillance | Rive voilée par un choc : le joint bâille en haut |

### AUT-COUT-FLAS-02 Rive de série III

| Champ | Valeur |
|---|---|
| Fonction | Bord d'appui de la moitié ancienne |
| Matière | Fer noir forgé |
| Cotes (mm) | Plat 36 × 6 ; trous d'origine Ø 9 au pas de 22,5 ; un sur quatre réalésé à 10,5 × 11 |
| Liaison | Rivets Ø 6 posés à chaud, têtes irrégulières |
| Mouvement | Glisse de 0,26 sous la galette |
| Usure visible | Rouille au pied des rivets, arête lustrée, matage autour des trous agrandis |
| Son | Note sourde |
| Défaillance | Fissure partant d'un trou réalésé (voir [reprises](cicatrices-et-reprises.md)) |

### AUT-COUT-FLAS-03 Galette de porcelaine

| Champ | Valeur |
|---|---|
| Fonction | Butée dure qui fixe l'épaisseur du joint |
| Matière | Porcelaine cuite, émail sur les faces |
| Cotes (mm) | Ø 24 extérieur, 10,5 intérieur, épaisseur 3 ± 0,05 |
| Liaison | Enfilée sur la vis, entre les deux rives |
| Mouvement | Aucun ; la rive ancienne glisse dessus |
| Usure visible | Émail rayé en virgule, liseré blanc dans la suie |
| Son | Grincement fin à la dilatation |
| Défaillance | Galette éclatée : la vis se desserre, claquement à chaque pas gauche (R-M09) |

### AUT-COUT-FLAS-04 Ruban de joint

| Champ | Valeur |
|---|---|
| Fonction | Arrêter la suie et l'eau entre les vis |
| Matière | Toile d'amiante goudronnée, âme de fil de laiton |
| Cotes (mm) | 22 × 3,5, percé à l'emporte-pièce autour des galettes |
| Liaison | Collé au bitume chaud sur la seule rive VII, pour se découdre proprement |
| Mouvement | S'écrase de 0,5 au montage |
| Usure visible | Bavure noire qui ressort par temps chaud, gercée à −9 °C (K-V04) |
| Son | Aucun |
| Défaillance | Ruban percé : coulure d'eau rouillée qui descend le long du fer |

### AUT-COUT-FLAS-05 Vis de couture

| Champ | Valeur |
|---|---|
| Fonction | Les 22 liens entre les moitiés |
| Matière | Acier au creuset, écrou carré, rondelle élastique côté droit |
| Cotes (mm) | Ø 10, pas 1,5, filet à 55°, tête carrée de 16 (K-M05) |
| Liaison | Tête à droite, écrou à gauche ; numéro frappé sur la tête |
| Mouvement | Aucun si elle est serrée |
| Usure visible | Angles de tête arrondis, coulure brune sous l'écrou |
| Son | Juste, elle sonne sous le marteau ; lâche, elle claque mat |
| Défaillance | Perte : on passe une vis III de Ø 9 avec son écrou. Un écrou III ne monte pas sur une vis neuve, et une vis III dans un écrou neuf mord d'un filet puis s'arrache |

### AUT-COUT-FLAS-06 Pion de centrage

| Champ | Valeur |
|---|---|
| Fonction | Rendre aux deux moitiés la même position après chaque découture |
| Matière | Acier trempé |
| Cotes (mm) | Deux pions Ø 12 × 30, un au bassin, un au caisson ; alésage commun après assemblage |
| Liaison | Serré côté VII, glissant côté III, retenu par une goupille fendue |
| Mouvement | Coulisse selon la dilatation |
| Usure visible | Anneau poli d'un seul côté |
| Son | Choc léger quand il prend du jeu |
| Défaillance | Pion oublié : les axes de colonne forcent, la chaîne frotte la rainure |

### AUT-COUT-FLAS-07 Couvre-joint de façade

| Champ | Valeur |
|---|---|
| Fonction | Couvrir la couture de poitrine contre les escarbilles |
| Matière | Laiton 70/30, liseré d'émail en dessous |
| Cotes (mm) | 700 × 30 × 1,2 en trois longueurs (local) |
| Liaison | Vis fendues Ø 4 au pas de 18, côté droit seulement |
| Mouvement | Son bord gauche glisse librement sur le fer |
| Usure visible | Trace dorée en arc sur le fer, là où il frotte |
| Son | Chuintement sec quand le buste se plie |
| Défaillance | Bord relevé : il accroche les pelles et vibre à la cadence de la pompe |

## Montage dans l'ordre

1. Poser les deux moitiés sur la couronne, rive VII vers le haut.
2. Coller le ruban à chaud sur la rive VII, placer les 22 galettes.
3. Présenter la rive III, engager les deux pions.
4. Poser les vis sans serrer ; vérifier la rainure au gabarit de 40.
5. Serrer à 16 N·m du bassin vers le haut, en deux passes, à froid.
6. Visser le couvre-joint, frapper un trait de craie sur chaque écrou.

## Pannes et réparation de fortune

- **Vis lâche** : le trait de craie s'est décalé ; resserrer, puis passer un fil recuit en frein.
- **Galette cassée** : empiler deux rondelles de cuivre recuit de 1,5, à changer avant la saison suivante.
- **Ruban percé** : mèche d'amiante et bitume poussés à la spatule, sans découdre.

## Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : deux lignes de perçages le long de la même courbe, pas 30 et 22,5, les vis instanciées aux coïncidences (R-P04). À 10 m, la ligne seule ; à 1 m, le rythme ; à 10 cm, porcelaine et traits de craie. Animation : glissement du couvre-joint sur 2 mm quand le dos se plie ; bâillement de 0,3 mm en haut du joint si une vis est déclarée lâche.

## Un détail qui raconte

Tous les traits de craie sont droits, sauf celui de la vis 13, refait si souvent qu'il forme une tache blanche. Le 0417 la touche avant d'entrer en chaufferie. Elle n'est pas plus lâche qu'une autre.
