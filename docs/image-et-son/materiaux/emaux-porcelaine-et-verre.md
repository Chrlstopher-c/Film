# ART-MAT-EMAIL Émaux, porcelaine et verre

Sous-système : [matériaux et patines](README.md). Constantes : K-V04, K-V05, K-C04, K-C05, K-C07, K-T01, K-X04, K-A01. Règles : R-V03, R-D06, R-M08, R-M09, R-B02.

## 1. Fonction

Les vitrifiés portent ce qui doit rester lisible sous la suie : prix, seuils, cadrans, et les corps de la noblesse de la Verrière. Ils ne rouillent pas, ne ternissent pas, se lavent d'un coup de toile. Ils cassent.

## 2. Principe et calculs

**Une plaque pliée perd son émail.** Plaque d'affiche : tôle de 0,8 mm ([affiches](../../societe/lois-et-propagande/affiches-emaillees-et-slogans.md)) et 0,4 kg d'émail sur 1,08 m² de deux faces, soit 0,15 mm par face à 2 500 kg/m³ (local). L'émail se dilate moins que l'acier (10 contre 12 millionièmes par degré) : après 500 degrés de refroidissement, il est comprimé de 0,10 %. Il supporte encore 0,07 % de traction avant de rompre (local). Courbure limite : R = 0,55 mm / 0,0017 = **320 mm**. Tout creux ou pli plus serré qu'un rayon de 32 cm étoile l'émail ; une plaque qui ondule doucement reste intacte.

**La neige fondue casse les lampes.** Écart de température supporté d'un coup : ΔT = σ(1 − ν) / (E α). Verre à la soude : 43 °C. Verre au borax : 135 °C (σ = 35 MPa, local). Une paroi de lanterne chaude à 150 °C touchée par de l'eau à 0 °C casse dans les deux cas. Chaque lampe de rue porte donc un chapeau de tôle débordant, et ce chapeau fait partie de sa silhouette.

## 3. Pièces

### ART-MAT-EMAIL-01 Émail blanc

| Champ | Valeur |
|---|---|
| Emploi | Cadrans, plaques de porte, numéros de poste (`email_blanc`, 22) |
| Couleur linéaire | (0,70 ; 0,68 ; 0,61) |
| Métallique | 0 ; fer nu des éclats à 0 aussi, car rouillé |
| Rugosité | 0,10 à 0,18 ; 0,76 dans l'éclat |
| Carte d'usure | Éclats en coquille en trois anneaux : émail de fond bleu-noir, liseré, fer rouillé ; bave de rouille vers le bas |
| Échelle des rayures | Matités de 1 à 3 mm ; fils de craquelure de 0,05 mm autour des chocs |
| Son au choc | Tintement, puis grain crissant si un éclat part |
| Défaillance | Un chiffre tombé rend un prix ou un seuil faux |

Recette : Voronoi et bruit autour de foyers groupés (œillets, arêtes, bas de plaque) ; deux seuils concentriques donnent fond noir et fer. Bump −0,03 cm au passage de l'éclat. Ondulation de cuisson : bruit d'échelle 1,5, Bump 0,002 cm.

À éviter : des éclats répartis au hasard au milieu d'une plaque protégée ; un blanc à plus de 0,8.

### ART-MAT-EMAIL-02 Émail de couleur et encres

| Champ | Valeur |
|---|---|
| Emploi | Plaques de rue bleues, affiches, zone rouge des manomètres (`email_bleu`, 23 ; `encre`, 40 ; `encre_rouge`, 41) |
| Couleur linéaire | Bleu (0,014 ; 0,058 ; 0,235) ; noir (0,006) ; rouge (0,22 ; 0,012 ; 0,008) |
| Métallique | 0 |
| Rugosité | 0,12 à 0,25 |
| Carte d'usure | Les mêmes éclats ; suie lavée en bandes verticales sous les gouttières |
| Échelle des rayures | 0,2 à 1,5 mm, en travers, à hauteur d'épaule |
| Son au choc | Comme 01 |
| Défaillance | L'aiguille passe au-delà de la zone rouge écaillée : on ne sait plus où elle commence (16 bar, K-C07) |

Recette : couches au pochoir : masque de lettres net, débord de 0,1 mm, épaisseur 0,05 mm en Bump. Le texte vient des données, jamais d'une image au hasard (R-D06).

À éviter : des lettres de plus de 360 mm à l'Étage de Cendre, où l'on ne voit pas au-delà de 90 m (K-V05).

### ART-MAT-EMAIL-03 Porcelaine glacée

| Champ | Valeur |
|---|---|
| Emploi | Corps de la [noblesse](../../bestiaire/noblesse-de-la-verriere/README.md), isolateurs, galettes de couture (`porcelaine`, 24) |
| Couleur linéaire | (0,73 ; 0,715 ; 0,665), reflets froids (0,66 ; 0,68 ; 0,69) |
| Métallique | 0 |
| Rugosité | 0,06 à 0,16 ; IOR 1,5 |
| Carte d'usure | Faïençage en mailles de 3 à 15 mm, sali de brun (0,24 ; 0,185 ; 0,115) ; agrafes de laiton sur les fêlures |
| Échelle des rayures | Traces grises de métal frotté, 0,1 mm : la glaçure est plus dure que ce qui la touche |
| Son au choc | Clochette ; fêlée, un bruit plat |
| Défaillance | Casse au choc ; ne résiste pas à 150 pesanteurs (K-X04) |

Recette : Subsurface Weight 0,15, Scale 0,2 cm pour les bords minces ; Coat Weight 0,5. Faïençage : Voronoi Distance to Edge, deux tailles, limité par un bruit aux zones âgées. Agrafes modelées, par paires, à cheval sur la fêlure.

À éviter : un matériau blanc cireux ; des fêlures sans agrafe chez un corps qu'on a les moyens d'entretenir.

### ART-MAT-EMAIL-04 Verre clair

| Champ | Valeur |
|---|---|
| Emploi | Hublot du régulateur Ø 94 (K-C05), verres de cadran, niveaux (`verre`, 25) |
| Couleur linéaire | (0,90 ; 0,95 ; 0,93), teinte verte visible sur la tranche |
| Métallique | 0 |
| Rugosité | 0,01 à 0,03 ; 0,35 sous la suie |
| Carte d'usure | Couronne sale contre la lunette, centre essuyé, buée en bas |
| Échelle des rayures | Arcs d'essuyage de 0,005 à 0,02 mm, visibles seulement à contre-jour |
| Son au choc | Clic sec |
| Défaillance | Buée sur le hublot : le régulateur chauffe ou fuit (K-T01) |

Recette : Principled, Transmission Weight 1, IOR 1,52 ; mélange avec un Transparent BSDF sur les rayons d'ombre (Light Path, Is Shadow Ray) pour éclairer le mécanisme derrière. Épaisseur réelle de 3 mm, jamais un plan.

À éviter : une vitre sans reflet ; un verre parfaitement propre à l'Étage de Cendre.

### ART-MAT-EMAIL-05 Verre ambre et vitre sale

| Champ | Valeur |
|---|---|
| Emploi | Lentilles et lampes (`verre_ambre`, 26), fenêtres (`vitre_sale`, 27) |
| Couleur linéaire | Ambre (1,0 ; 0,52 ; 0,14) ; vitre (0,30 ; 0,26 ; 0,20) |
| Métallique | 0 |
| Rugosité | Lentille 0,02 ; vitre 0,15 à 0,60 |
| Carte d'usure | Lentille de l'œil gauche : rayée, voilée au bord (K-C04). Vitre : coulures, coins bouchés, givre côté dehors |
| Échelle des rayures | 0,01 à 0,1 mm ; givre en aiguilles de 2 à 20 mm |
| Son au choc | La vitre vibre au passage d'un rouleur |
| Défaillance | Carreau cassé, bouché par une tôle vissée |

Recette : lentille en volume fermé avec absorption (Volume Absorption, densité 0,4 par cm) pour que le bord soit plus foncé. Vitre : Mix Shader entre verre et Diffuse sombre, facteur par bruit et distance aux coins ; pièce simulée derrière.

À éviter : de l'émission dans le verre à la place d'une lampe à l'intérieur.

## 4. Montage : ordre des couches

Support de tôle, émail de fond, couverte, lettres, cuisson (rien à modeler), puis éclats, rouille, suie, essuyage.

## 5. Pannes et réparation de fortune

- **Éclat.** Peinture de houille au pinceau de fil : une tache mate à côté du brillant.
- **Porcelaine fendue.** Deux trous et une agrafe de laiton rivée.
- **Carreau cassé.** Plaque d'affiche retournée, texte vers la rue et à l'envers.

## 6. Pour la 3D

Plaques : générateur unique qui reçoit texte, format, graine de choc. Une bosse de la géométrie produit les éclats : masque calculé depuis la courbure, seuil au rayon de 32 cm. Jeu : verres en passe transparente, vitre avec pièce simulée.

## 7. Un détail qui raconte

Une plaque « FROID ? 1 TH. » a gardé tout son blanc sauf le point d'interrogation, parti en trois éclats ronds. Depuis, la rue lit une affirmation. La Fonderie n'a pas payé le remplacement.
