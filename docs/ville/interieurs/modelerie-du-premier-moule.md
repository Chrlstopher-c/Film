# VIL-INT-MODEL : La modelerie du Premier Moule

Constantes : K-A03, K-N07, K-V04, K-C01, K-M06, K-M05. Règles : R-M01, R-M09, R-M10, R-B02, R-S02, R-F02, R-F10.

## Fonction
Tracer les plaques-modèles des coulées, de jour, avec la règle allongée du retrait. Après 20 h, le [culte du Premier Moule](../../societe/factions/culte-du-premier-moule.md) y mesure ses lignées, à froid, sur les corps de ceux qui le demandent. L'atelier a tout ce qu'il faut : des compas, une étuve qui donne de la lumière, une fosse, et sous la fosse la conduite qui mène à la cave. La réponse sur le Premier Moule reste réservée, comme le veut la [doctrine](../../croyances/culte-du-premier-moule.md).

## Plan coté (mm)

```
 rue des Cornues ||  demi-coquilles de fonte, 9 000 de haut, saillie 1 100, fente 1 600
                  ||  porte dans la fente, seuil 120
                  ||  établis à tracer          étuve à noyaux
                  ||  fosse 2 400 × 2 400 × 3 400       romaine à châssis (baie latérale)
                  ||      conduite de cave au fond
        visitable 9 000 × 10 000 ; hauteur 23 000 à la cheminée d'étuve
```

## Énergie et calcul
**Étuve.** Sécher 200 kg de noyaux à l'heure (local) demande d'évaporer 12 kg d'eau et de chauffer le sable de 210 K : environ 73 MJ. À 24 MJ/kg et 40 % de rendement, 7,6 kg de houille à l'heure. La buée sort par trois évents, le gaz par la cheminée de 23 m.

**Romaine.** Fléau de 6 000 en appui à 450 du châssis. Un contrepoids de 900 kg au bout d'un bras de 5 400 pèse 10,8 t au plus ; 100 mm de course font 200 kg. On y lit si un châssis a été bien bourré, donc si la pièce sortira saine.

**Le retrait.** Une pièce à 150 °C mesure 0,38 mm de plus qu'à −9 °C sur un entraxe de 200 (CRO-MOULE). Les fidèles mesurent donc des endormis, à froid.

**Cinq questions (R-M01).** Source : houille, 110 V pour le vibrateur. Transformation : foyer, air chaud ; moteur à balourd. Mouvement : goulotte, palan, romaine. Rejet : buée de sable, fumée, chaleur de voûte. Entretien : le modeleur de nuit, qui vide le cendrier.

## Pièces

### VIL-INT-MODEL-01 Les deux demi-coquilles
| Champ | Valeur |
|---|---|
| Fonction | Façade, contreventement et enseigne sans un mot |
| Matière | Deux coquilles de fonte coulées pour ce mur, tirants d'acier |
| Cotes (mm) | 9 000 × 3 000 × 40 chacune, environ 7,8 t ; saillie 1 100, écart 1 600 |
| Liaison | Six consoles scellées et deux tirants à l'ossature |
| Mouvement | Aucun ; les tirants claquent au gel |
| Usure visible | Traces d'épure au poinçon, rouille aux pieds, évents bouchés au brai |
| Son | Coups de dilatation la nuit |
| Défaillance | Tirant rompu : la coquille penche, la porte frotte |

### VIL-INT-MODEL-02 Trois regards
| Champ | Valeur |
|---|---|
| Fonction | Éclairer la rue par la lueur de l'étuve |
| Matière | Verre épais fumé, cercles de fer |
| Cotes (mm) | Ø 700, en triangle, 2 000 entre centres ; visibles à 45 m |
| Liaison | Cercles boulonnés dans la brique, vis à tête carrée (K-M05) |
| Mouvement | Un volet intérieur à chaîne ferme le regard bas |
| Usure visible | Buée gelée en couronne, un verre remplacé par du mica |
| Son | Claquement du volet |
| Défaillance | Verre fendu : la buée de l'étuve sort en jet, les voisins se plaignent |

Les regards reprennent les trois points du salut. La compagnie y voit trois fenêtres d'étuve et le fait savoir.

### VIL-INT-MODEL-03 Romaine à châssis
| Champ | Valeur |
|---|---|
| Fonction | Peser un moule avant coulée |
| Matière | Fléau d'acier rivé, couteaux trempés, contrepoids de fonte sur galets |
| Cotes (mm) | 6 000 ; contrepoids 900 kg ; étrier pour châssis de 2 400 |
| Liaison | Potence scellée dans la baie latérale, rivets Ø 20 (K-M06) |
| Mouvement | Le poids roule à la chaîne, le fléau se couche à l'horizontale |
| Usure visible | Graduations effacées entre 4 et 6 t, galets gras |
| Son | Roulement du poids, puis le choc contre la butée |
| Défaillance | Couteau écaillé : un châssis trop léger passe, la pièce sort piquée |

### VIL-INT-MODEL-04 Étuve à noyaux
| Champ | Valeur |
|---|---|
| Fonction | Sécher les noyaux à 220 °C |
| Matière | Voûte de brique, porte de fonte, chariots sur rails, trois évents |
| Cotes (mm) | Chambre 2 800 × 1 800 × 2 000 ; évents Ø 250 |
| Liaison | Maçonnée contre le mur ; cheminée de 23 m sur le toit |
| Mouvement | Chariot poussé à la main, registre à contrepoids |
| Usure visible | Voûte noire, fissure refaite au mortier clair |
| Son | Ronflement bas, sifflement d'évent |
| Défaillance | Noyau enfourné humide : il éclate (R-M09) |

### VIL-INT-MODEL-05 Fosse de moulage
| Champ | Valeur |
|---|---|
| Fonction | Recevoir les grands moules et, la nuit, descendre à la cave |
| Matière | Brique, lit de sable, échelle de fer, palan à chaîne |
| Cotes (mm) | 2 400 × 2 400 × 3 400 ; bouche de conduite Ø 900 au fond |
| Liaison | Palan sur une poutre ; conduite abandonnée vers la cave des Galeries |
| Mouvement | Palan à la chaîne, plaque remontée les soirs de mesure |
| Usure visible | Sable tassé en marches, échelle polie |
| Son | Cliquet du palan, échos de la conduite |
| Défaillance | Sable effondré sur la bouche : la cave est coupée de l'atelier |

## Métier et dette
Les modeleurs sont endettés et payés en journées inscrites (K-A03). La règle allongée leur est fournie par la compagnie, qui garde les plaques et le métal. Cyprien Surcote, ancien modeleur de série IV, veille sur la [Plaque sans visage](../../croyances/culte-du-premier-moule.md). Une douzaine de fidèles viennent ensuite, debout à froid. La Fonderie a un argument solide : une limaille inconnue gâte un lot. Le perdant est celui dont on saisit la poche de tôle, 5 th de poche saisie et la carotte avec.

## Ce que l'on voit et entend
Deux coquilles de moule plus hautes que la porte, trois ronds allumés au-dessus, la cheminée qui fume sans cesse. Les soirs de mesure, la hampe aux trois disques est dehors et la rue se tait sauf les compas qui se ferment cran par cran.

## Montage, dans l'ordre
1. Fosse et conduite. 2. Étuve et cheminée. 3. Ossature, puis les deux coquilles levées au treuil. 4. Romaine, tarée à vide. 5. Regards et volet.

## Pannes et réparation de fortune
Volet coincé : on pend une toile d'amiante devant le regard. Contrepoids bloqué : on pèse au palan et au compas. Buée gelée dans un évent : tige rougie passée par en bas.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : coquilles à évents, couronnes de vis, voûte, chaînes. Trois échelles : les coquilles, les établis, les graduations. Cycles : volet, contrepoids, buée des évents. Ancres : douze assises, interactions `mesurer`, `peser`, `descendre`.

## Un détail qui raconte
Sur l'établi du fond, deux règles de retrait côte à côte. L'une porte le poinçon de la compagnie. L'autre, limée dans une chute, n'allonge rien, et un fidèle des Grands la garde pour prouver que la première ment.
