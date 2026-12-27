# VIL-INT-LOGE : La Loge des Bras

Constantes : K-A01, K-A03, K-B03, K-E13, K-E14, K-N06, K-T01, K-V04, K-M01, K-M02. Règles : R-M01, R-M02, R-M05, R-M09, R-M10, R-B03, R-F02.

## Fonction
Cisailler des brides pour la Fonderie, de jour. Le [syndicat des Bras](../../societe/factions/syndicat-des-bras.md) n'a pas de local : ses votants sont vissés au plafond de cet atelier, donc la réunion a lieu là. Une poutre-caisson de 15 m traverse la façade à 6 m du sol et avance de 2,2 m sur la rue des Rivets : ce qu'un Bras y frappe s'entend dehors et d'une nef à l'autre.

## Plan coté (mm)

```
 rue des Rivets            rez ouvert 9 000 × 5 400               fond
   poutre, saillie 2 200  ====[ Ernestine au plafond ]====  coursive, saillie 900
                          [Bras de forge]      [Bras de forge]
                           cisaille à vapeur, volant Ø 3 200 contre la baie
        visitable 10 000 × 9 000, colonnes de fonte tous les 4 000, hauteur 23 400
```

## Énergie et calcul
**Cisaille.** Un plat d'acier de 100 × 16 cède à 560 kN ; la coupe demande 4 kJ. Le volant Ø 3 200, avec 1,5 t de jante à 1,45 m (local), garde 62 kJ à 60 tours/min : chaque coup lui prend 3,5 % de vitesse. Un pignon de 14 dents sur son arbre mène une roue de 70 au module 20 : d = 280 et 1 400, entraxe 840 (K-M02). La lame bat douze fois par minute. La machine à vapeur de 3 kW qui relance le volant prend environ 90 kg à l'heure sur la Veine à 10 bar (K-N06), à la charge de l'atelier.

**Nuit.** Un Bras vissé garde sa platine tiède : 600 W, 13 kg de vapeur en douze heures, près de 13 th sur son livret pour une journée inscrite à 14 th (K-A01, K-A03).

**Têtes.** Sous la voûte, l'air dépasse le seuil où un régulateur dérègle (K-T01) : quatre boîtes d'esprit en laiton sont posées sur le toit, dans le froid, reliées aux Bras par tringles.

**Cinq questions (R-M01).** Source : Veine. Transformation : détendeur, cylindre, volant, denture ; multiplicateurs des Bras. Mouvement : lame, bras, poutre. Rejet : échappement au retour, purge au caniveau, chaleur par les trois sheds. Entretien : un graisseur à chaque changement d'équipe.

## Pièces

### VIL-INT-LOGE-01 Poutre-caisson
| Champ | Valeur |
|---|---|
| Fonction | Porter les voix : c'est le [relais de poutre](../../societe/factions/syndicat-des-bras.md) |
| Matière | Deux âmes d'acier rivées, semelles, raidisseurs |
| Cotes (mm) | 15 000 × 600 × 400, tôle de 16 ; rivets Ø 20 au pas de 60 (K-M06) |
| Liaison | Posée sur deux colonnes, traversant la façade dans un manchon de brique |
| Mouvement | Flexion de quelques millimètres sous le coup |
| Usure visible | Points de frappe polis comme des miroirs, minium écaillé autour |
| Son | Coups mats et clairs qui portent à la rue voisine |
| Défaillance | Rivet lâche : la poutre rend un coup double et brouille la motion |

### VIL-INT-LOGE-02 Cisaille à vapeur
| Champ | Valeur |
|---|---|
| Fonction | Tailler les brides des coulées voisines |
| Matière | Bâti de fonte, lames d'acier trempé, volant, roue et pignon |
| Cotes (mm) | Volant Ø 3 200 ; z 14 et 70, module 20 (K-M01) ; lames de 600 |
| Liaison | Bâti boulonné sur massif, volant contre la baie, excentrique sous la roue |
| Mouvement | Douze coups par minute, course 60 |
| Usure visible | Lames retournées deux fois, copeaux bleus au pied |
| Son | Vrombissement du volant, coup sec de la lame |
| Défaillance | Embrayage à goupille cassé : la lame s'arrête haute, le volant tourne à vide |

### VIL-INT-LOGE-03 Cylindre et détendeur
| Champ | Valeur |
|---|---|
| Fonction | Entretenir le volant |
| Matière | Fonte, tiroir de bronze, détendeur à soupape, manomètre |
| Cotes (mm) | Cylindre Ø 180, course 300 ; piquage Ø 40 |
| Liaison | Vanne d'isolement sur la Veine, purge dans le caniveau (R-M10) |
| Mouvement | Bielle sur le plateau du volant |
| Usure visible | Calcaire blanc sous la purge, tige zébrée |
| Son | Halètement court, puis le filet d'eau au caniveau |
| Défaillance | Détendeur collé : le volant s'emballe, on chasse la courroie de frein |

### VIL-INT-LOGE-04 Quatre boîtes d'esprit
| Champ | Valeur |
|---|---|
| Fonction | Tenir au froid les régulateurs de trois Bras de forge et d'Ernestine |
| Matière | Caisses de laiton, laine de laitier, hublot, balancier |
| Cotes (mm) | 420 × 300 × 260 chacune ; tringles Ø 12 |
| Liaison | Posées sur le shed le plus haut, tringles à travers le toit dans des manchons |
| Mouvement | Balancier à 2,5 Hz, tringles qui tournent d'un quart |
| Usure visible | Neige fondue en rond autour, laiton verdi aux gouttières |
| Son | Tic-tac sous la neige |
| Défaillance | Givre sur la tringle : le Bras pense avec retard et coupe après l'ordre |

## Les Bras de la nef
Deux [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md) présentent les brides ; [Ernestine la Goutte](../../societe/factions/syndicat-des-bras.md) ouvre et ferme les votes et pend entre eux, à portée de leurs clés. La clé de 9 mm, 40 tours, remonte chaque barillet pour trente heures (K-E13, K-E14) : la compagnie qui bride un axe doit aussi surveiller le rail au-dessus.

## Métier et dette
L'atelier appartient à la Fonderie. Les Bras y gagnent une journée qui ne couvre pas la chaleur de leurs nuits. La demi-nuit, six heures (local), tombe une fois par cinquaine : les pinces s'ouvrent, la cisaille se tait, la nef voisine continue et la pince d'enseigne sous la poutre s'écarte. La Fonderie a raison sur un point : une coulée interrompue fige son métal. Le perdant est le Bras du bout du rail, hors de portée des clés.

## Ce que l'on voit et entend
En ombre chinoise : trois sheds inégaux, quatre petites caisses qui fument dans le froid, une cheminée de 5 m, un ventilateur, la citerne, le treuil, et la poutre qui sort de la façade comme une potence. Au rez, le volant passe devant la baie. On entend le coup de cisaille toutes les cinq secondes, puis, les soirs de demi-nuit, les coups sur la poutre et rien d'autre.

## Montage, dans l'ordre
1. Massif et cisaille. 2. Colonnes, poutre enfilée dans le manchon avant la brique. 3. Sheds. 4. Cylindre, détendeur, purge. 5. Platines et Bras. 6. Boîtes et tringles, réglées à la cadence.

## Pannes et réparation de fortune
Courroie de frein brûlée : bande de cotte de mailles. Tringle tordue : on la redresse sur l'enclume, à froid. Veine brisée : les Bras restent repliés, les voisins remontent les barillets à la clé.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : sheds, rivets, denture module 20, tringles. Cycles : volant continu, lame 12 fois par minute, poutre frappée avec 0,7 s entre pinces. Ancres poste `metier='bras_de_forge'` (trois), interactions `frapper_poutre` et `cles`, accroche de pince sous le bout de la poutre.

## Un détail qui raconte
Une bride ratée, coupée de travers, est posée sur la coursive au droit d'Ernestine. Elle porte la date du dernier jour où la compagnie a retiré les clés. Aucun Bras n'a le droit de la jeter, et aucun ne l'a demandé.
