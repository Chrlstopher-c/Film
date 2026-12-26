# ENE-VAP-VEIN Veines et capillaires

Sous-système : [réseau de vapeur](README.md). Constantes : K-N06, K-N09, K-P07, K-P08, K-E03, K-E08, K-A01, K-A09, K-B03, K-M06, K-V04. Règles : R-M01, R-M05, R-M08, R-M10, R-S01, R-V03.

## Fonction

Les Veines, à 10 bar (K-N06), nourrissent tout ce qui achète de la chaleur pour s'en servir : les 77 800 postes (K-P07), les [salles de dynamos](../reseau-electrique/dynamos-de-district.md), les Bras à demeure (K-B03), les ateliers, les Fixes. Les Capillaires, à 4 bar, reçoivent surtout ce que les premiers ont déjà détendu et le portent jusqu'aux endroits où l'on ne fait que rester tiède.

Cinq questions (R-M01). Source : les [détendeurs](vannes.md) branchés sur les [Artères](arteres.md), et les échappements. Transformation : détente. Mouvement : de la vapeur en boucle ou en antenne. Rejet : 120 W par mètre de Veine de 150, l'eau des purges. Entretien : [Réparateur de fuites](../../bestiaire/rampants/reparateur-de-fuites.md) sur les petits diamètres, journaliers au détartrage.

## Principe et calcul

**Trois calibres.** La Veine maîtresse a 250 à 300 mm, la Veine de maille 150, le Capillaire 40. Sous une gaine de 150 passent, à 30 m/s et 10 bar (5,15 kg/m³, local), 2,7 kg/s, soit 9,8 t/h. Un poste en demande 10,7 kg par heure en moyenne (6 vendus, 4,7 pour son moteur) et 78 en pointe pendant une injection.

**Maille.** Les Veines forment des boucles alimentées par deux détendeurs. Entre deux robinets de section se trouvent environ onze postes, soit près de 200 inscrits : on peut couper un tronçon et servir ses voisins par l'autre côté. Sur 500 m à 30 m/s, la perte atteint 1,7 bar (λ = 0,022, local). Les postes au point bas de la boucle reçoivent 8,3 bar aux heures de relève, et leurs clients paient le même prix.

**Antenne.** Le Capillaire n'est pas bouclé. Un robinet fermé à sa racine éteint tout ce qui pend derrière. Le tube de 40 porte 195 kg/h à 20 m/s et perd 0,65 bar tous les 200 m (local) : il ne va jamais loin de la borne ou du détendeur qui le gave.

**Le second usage.** Un poste rejette environ 4,7 kg/h dans le Capillaire ([alimentation](../poste-de-recharge/alimentation-du-poste.md)). Une alcôve chauffée en prend 0,2 (voir [comptage](comptage.md)). L'échappement d'un seul poste suffit à 23 alcôves. La Fonderie a déjà vendu ce kilogramme au client de la borne ; elle le revend au dormeur. Elle répond que la pression a été consommée une fois et la chaleur pas encore, ce qui est exact.

## Pièces

### ENE-VAP-VEIN-01 Veine maîtresse

| Champ | Valeur |
|---|---|
| Fonction | Distribuer d'un détendeur à un quartier |
| Matière | Tube d'acier rivé, laine de laitier, tôle |
| Cotes (mm) | Alésage 250, jusqu'à 300 devant les dynamos ; paroi 6 ; calorifuge 60 ; 9 bar effectifs, σ = 19 MPa |
| Liaison | Consoles scellées aux façades tous les 3 m, brides aux robinets |
| Mouvement | S'allonge de 113 mm par tronçon de 50 m entre −9 et 180 °C |
| Usure visible | Tôle polie à hauteur d'épaule, là où les files s'adossent |
| Son | Souffle grave aux relèves, craquements à 3 h du matin |
| Défaillance | Eau d'une gouttière ou [courant vagabond](../reseau-electrique/pertes-et-pannes.md) près d'une dynamo : la paroi se crible sous le calorifuge |

On dit « tiens la Veine » pour « garde ma place au chaud ». Les bancs de tôle des ateliers sont vissés dessus.

### ENE-VAP-VEIN-02 Té de sectionnement

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la maille : deux passages et un départ, chacun coupable |
| Matière | Té d'acier moulé, trois robinets de bronze à soupape, purge au fond |
| Cotes (mm) | 150 × 150 × 150 ; entre brides 450 ; volants Ø 400 à carré de 24 |
| Liaison | Dans une chambre de brique sous trappe de fonte, sur deux berceaux |
| Mouvement | Volants à neuf tours ; les tiges sortent quand on ouvre |
| Usure visible | Peinture de la trappe refaite à chaque fermeture, avec le jour et l'heure |
| Son | Gémissement de la tige, puis le silence d'un côté seulement |
| Défaillance | Siège rayé par le tartre : le tronçon « coupé » reste tiède et un Réparateur s'y brûle les mors |

La longueur des tiges dépassantes se lit par la grille : sorties, le quartier est servi.

### ENE-VAP-VEIN-03 Piquage en col de cygne

| Champ | Valeur |
|---|---|
| Fonction | Prendre de la vapeur sèche et absorber la dilatation |
| Matière | Tube d'acier cintré, selle rivée |
| Cotes (mm) | Ø 25 à 40 ; monte de 300, redescend ; rayon 120 |
| Liaison | Toujours sur la génératrice du haut |
| Mouvement | Le col s'ouvre et se ferme de quelques millimètres |
| Usure visible | Calorifuge craquelé au sommet |
| Son | Aucun tant qu'il est sain |
| Défaillance | Piquage fait par le bas : la lance reçoit de l'eau, coups secs, clapets brisés |

La position du col trahit l'auteur. Un branchement pirate est souvent posé de côté : sous la conduite on voit mieux, mais on boit de l'eau.

### ENE-VAP-VEIN-04 Descente de poste

| Champ | Valeur |
|---|---|
| Fonction | Amener la Veine au surpresseur et à la lance |
| Matière | Tube de cuivre brasé, robinet à béquille, crépine, petit purgeur |
| Cotes (mm) | Ø intérieur 25 ; 22 g/s en pointe à 25 m/s exigent 15 mm, on pose 25 contre le tartre |
| Liaison | Du col de cygne à la fosse, gaine de brique sous le trottoir |
| Mouvement | Vibre à chaque coup du piston |
| Usure visible | Vert-de-gris au presse-étoupe, neige fondue en bande au-dessus |
| Son | Battement sourd, une fois par seconde pendant l'injection |
| Défaillance | Crépine bouchée : le poste pompe lentement, la file grogne |

La bande de trottoir sans neige mène droit au poste. Les coulées récentes la suivent sans lever l'œil.

### ENE-VAP-VEIN-05 Capillaire de rue

| Champ | Valeur |
|---|---|
| Fonction | Porter la chaleur basse aux logis et aux Fixes |
| Matière | Tube de cuivre, manchons brasés, coquille de laine de laitier sous toile goudronnée |
| Cotes (mm) | Ø 40, paroi 2,5 ; calorifuge 30 ; perd 60 W par mètre habillé, 227 W nu |
| Liaison | Colliers à vis carrées, le long des corniches, avec une petite lyre tous les 25 m |
| Mouvement | Glisse de 65 mm sur ses colliers en chauffant |
| Usure visible | Toile raidie, raccords de toutes les époques, chiffon de toile au point qui goutte |
| Son | Clapotis quand la pente est mal tenue |
| Défaillance | Gel au bout de l'antenne après une coupure : le cuivre se fend et l'on ne le sait qu'au retour |

À −25 °C la nuit (K-V04), un Capillaire fermé sans vidange se fend en quelques heures. Le Vannier doit ouvrir le robinet de queue avant de partir, ce qu'il n'oublie pas quand la rue est à la Compagnie.

### ENE-VAP-VEIN-06 Dosseret d'alcôve

| Champ | Valeur |
|---|---|
| Fonction | Rendre au dos d'un occupant ce que son accumulateur perd |
| Matière | Serpentin de cuivre dans une plaque de fonte, grille de fer devant |
| Cotes (mm) | Plaque 500 × 700 × 40 ; tube Ø 10, 6 m ; grille à 30 du métal |
| Liaison | Au mur du fond, entre la [pastille](comptage.md) et le purgeur |
| Mouvement | Immobile ; la plaque tinte en prenant sa chaleur |
| Usure visible | Sur la grille, une bande verticale polie, là où les cuves s'adossent |
| Son | Glouglou bref, puis le purgeur |
| Défaillance | Serpentin entartré : tiède en haut, froid en bas |

La bande a la longueur de la cuve dorsale d'un série VII, 440 mm ([accumulateur](../../automate/energie-embarquee/accumulateur-vapeur.md)). Les corps d'autres moules la touchent trop haut ou de biais, et ajoutent la leur à côté.

### ENE-VAP-VEIN-07 Chambre de vannes

| Champ | Valeur |
|---|---|
| Fonction | Réunir robinets, purges et compteur d'un secteur à l'abri du gel et des mains |
| Matière | Brique, voûte à deux rouleaux, porte de fer à trois gâches |
| Cotes (mm) | 2 400 × 1 800 × 2 100 (local) |
| Liaison | Sous la rue ou en encorbellement ; jamais à plus de 400 m de la suivante |
| Mouvement | La porte sue et fume quand on l'ouvre |
| Usure visible | Marches creusées, traînées des sabots, clous pour pendre la bâche des clés |
| Son | Tous les purgeurs du tronçon, ensemble, dans une caisse de résonance |
| Défaillance | Soupirail bouché par la suie : la chambre se remplit et personne ne peut entrer |

L'espacement vient du [Vannier](../../bestiaire/ordre-et-police/vannier.md), qui n'a que 460 m d'autonomie par plein : la ville est découpée à la mesure de ses jambes.

## Montage dans l'ordre

1. Poser les chambres, puis les tés.
2. Tirer les Veines de chambre en chambre, pente de 4 mm par mètre vers les purges.
3. Piquer par le haut, poser cols de cygne et robinets (R-M08).
4. Brancher postes et Bras, puis les Capillaires sur leurs échappements.
5. Poser un détendeur d'appoint en tête d'antenne pour les nuits sans clients, avec soupape (R-M10).
6. Chauffer lentement, purge de queue ouverte.

## Pannes et réparation de fortune

- **Fuite de 10 mm sur une Veine** : 411 kg/h. Le Réparateur la serre sans couper.
- **Nuit creuse.** Les postes dorment, les échappements tombent, le détendeur d'appoint ne suffit pas : les alcôves de queue refroidissent les premières.
- **Capillaire gelé.** Braseros le long du tube, depuis l'aval vers la racine, pour que l'eau dégelée trouve une sortie.
- **Manque de pression.** Les postes du point bas passent aux demi-charges ; les files se reportent sur la borne d'en face.

## Pour la 3D

- Générateurs : tuyauterie avec pente, consoles, rivets, robinets (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Densité : une façade porte une Veine, deux cols de cygne et un Capillaire à manchons dépareillés.
- Couleur : liseré de condensation chaude sous les Veines servies, givre sur les antennes coupées (R-V02).
- Animation : tiges de robinet, purgeurs, gouttes.

## Un détail qui raconte

Aux Galeries, un Capillaire contourne une grille d'aération par quatre coudes et revient sur sa ligne. Chaque coude coûte un peu de pression à tout ce qui suit. La grille était le logis d'un voisin qui, couché là, ne voulait pas de la chaleur sur son œil. Il est parti à la refonte depuis neuf ans ; personne n'a redressé le tube.
