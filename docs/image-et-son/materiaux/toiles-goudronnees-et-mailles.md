# ART-MAT-TOIL Toiles goudronnées et mailles

Sous-système : [matériaux et patines](README.md). Constantes : K-V04, K-E08, K-T01, K-E05, K-H09, K-M06, K-V05. Règles : R-B02, R-M08, R-M09, R-V03, R-D04.

## 1. Fonction

Tout ce qui plie, couvre, ceinture ou amortit : soufflets, tabliers, capes, bâches, calorifuge, courroies. Fibres minérales et fils de métal seulement (R-B02). Aucune gomme : les étanchéités sont des segments, des tresses graphitées et des rodages ([hydraulique](../../techniques/hydraulique.md)).

## 2. Principe et calculs

**Le bitume a deux visages.** Sous −10 °C il est cassant : une toile pliée dehors la nuit (jusqu'à −25 °C, K-V04) blanchit et fend aux plis. Au-delà de 60 °C (local) il coule, luit, prend la cendre et ne la rend plus. Entre les deux, il est mat et souple. Une même cape porte les deux histoires : craquelée aux genoux, vernie au dos.

**Une courroie tient par frottement.** Toile d'amiante tissée de fil d'acier, bitumée, sur poulie de fonte, µ = 0,35 (local), enroulement π : T1/T2 = e^(µθ) = 3,0. Pour 1 kW d'atelier à 500 tours par minute sur une poulie de Ø 300 mm, soit 7,85 m/s : T1 − T2 = 127 N, T2 = 64 N, **T1 = 191 N**. Le brin tendu est plat, le brin mou fait un ventre : les deux ne se dessinent pas de la même façon, et le ventre est en haut quand la courroie est bien montée.

## 3. Pièces

### ART-MAT-TOIL-01 Toile d'amiante goudronnée

| Champ | Valeur |
|---|---|
| Emploi | Tabliers, capes, bâches, housses (`toile`, 31) |
| Couleur linéaire | (0,05 ; 0,036 ; 0,026) ; fil gris (0,22 ; 0,21 ; 0,19) où le bitume est parti |
| Métallique | 0 |
| Rugosité | 0,70 à 0,92 ; 0,30 là où le bitume a coulé |
| Carte d'usure | Plis blanchis, genoux et épaules mis à nu, ourlet raide de cendre |
| Échelle des rayures | Armure : 10 fils par cm, fil de 1 mm ; accrocs de 5 à 40 mm |
| Son au choc | Claquement mat ; raide et craquant par grand froid |
| Défaillance | Pli fendu : la chaleur fuit, la laine dessous prend l'eau |

Recette : deux Wave croisées sur UV (pas 0,1 cm) multipliées, en Bump 0,03 cm ; Sheen Weight 0,2 pour les fibres à nu. Masque de pli peint ou calculé depuis la courbure de la forme au repos. `chaleur` mène la rugosité de 0,9 à 0,3.

À éviter : un drapé de tissu léger (cette toile pèse et fait de gros plis) ; une trame visible à 10 m.

### ART-MAT-TOIL-02 Soufflet

| Champ | Valeur |
|---|---|
| Emploi | Cous, poignets, raccords de gaines, diaphragmes |
| Couleur linéaire | Comme 01 ; cerclages de laiton ou de fer |
| Métallique | 0 pour la toile, 1 pour les cercles |
| Rugosité | Crêtes 0,75 ; fonds 0,55, gras |
| Cotes (mm) | Pas de 12 à 40, deux plis au moins, cerclage à chaque fond |
| Carte d'usure | Crêtes élimées et claires, fonds pleins d'huile brune (K-H09) et de suie |
| Échelle des rayures | Celle de 01 |
| Son au choc | Soupir d'air à chaque compression |
| Défaillance | Crevé : ligature de fil recuit, ventre qui bâille |

Recette : géométrie en accordéon animée par l'écart des deux brides, pas une texture. Attribut « crête ou fond » depuis le rayon.

À éviter : un soufflet qui s'étire sans que ses plis changent d'angle.

### ART-MAT-TOIL-03 Laine de laitier

| Champ | Valeur |
|---|---|
| Emploi | Sous les tôles et les toiles ; visible aux déchirures (`laine_laitier`, 33) |
| Couleur linéaire | (0,42 ; 0,38 ; 0,30), grise à noire si mouillée et encrassée |
| Métallique | 0 |
| Rugosité | 0,92 à 1 |
| Carte d'usure | Tassée en bas, croûte brune côté chaud |
| Échelle des rayures | Fibres de 0,01 mm en touffes de 3 à 15 mm ; grenailles de verre noir de 0,5 mm |
| Son au choc | Étouffe tout |
| Défaillance | Mouillée, elle conduit et gèle : la perte dépasse les 140 W de service (K-E08) |

Recette : surface bosselée (Displacement, bruit d'échelle 1) plus Sheen Weight 0,5 ; près de la caméra, dispersion de courbes courtes. Grenailles : Voronoi seuillé, rugosité 0,15.

À éviter : un aspect de neige ou de nuage ; un jaune vif.

### ART-MAT-TOIL-04 Cotte de mailles

| Champ | Valeur |
|---|---|
| Emploi | Protège-articulations, rideaux de forge, filets, sacs (`mailles`, 32) |
| Couleur linéaire | (0,30 ; 0,29 ; 0,28), points de contact (0,55 ; 0,53 ; 0,50) |
| Métallique | 1 |
| Rugosité | 0,25 au contact, 0,60 au fond |
| Cotes (mm) | Fil Ø 1,2, anneau intérieur 6, un dans quatre |
| Carte d'usure | Rouille dans les recoins, anneaux ouverts par endroits, pièces d'un autre fil |
| Échelle des rayures | Aucune lisible ; usure en méplats à chaque croisement |
| Son au choc | Ruissellement métallique |
| Défaillance | Anneau ouvert qui accroche une dent |

Chaque anneau pèse π × 0,6² × π × 7,2 mm³ d'acier, soit 0,20 g ; à 35 700 anneaux par m² (local), **7,2 kg par m²**. Un rideau de 1 × 2 m pèse 14 kg : il s'écarte à l'épaule et retombe sans flotter.

Recette : sous 0,5 m, anneaux instanciés par Geometry Nodes ; au-delà, normale et hauteur répétées sur 25 cm, creux à alpha plein. Au loin, fondu vers une surface unie de rugosité 0,45 pour supprimer le moiré.

À éviter : un grillage plat ; des mailles qui ondulent comme de l'étoffe.

### ART-MAT-TOIL-05 Bitume coulé

| Champ | Valeur |
|---|---|
| Emploi | Joints de toits, rustines, fonds de caniveaux, scellements (`bitume`, 30) |
| Couleur linéaire | (0,030 ; 0,028 ; 0,027) ; rustine fraîche (0,013 ; 0,012 ; 0,012) |
| Métallique | 0 |
| Rugosité | 0,20 frais, 0,66 vieux |
| Carte d'usure | Bords figés en lèvre, retrait en craquelures, empreintes prises à chaud |
| Échelle des rayures | Craquelures de 0,2 à 2 mm ; grains de laitier de 2 à 8 |
| Son au choc | Sourd |
| Défaillance | Fente au gel, eau qui descend dans le mur |

Recette : bruit en plaques, seuil net pour les rustines, Bump 0,08 cm au bord.

À éviter : un asphalte moderne, grenu et régulier.

## 4. Montage : ordre des couches

Armure, bitume, plis et froid, coulures à chaud, cendre collée, contact, pièces rapportées.

## 5. Pannes et réparation de fortune

- **Accroc.** Pièce de toile et rivets de cuivre de Ø 3 au pas de 9 (K-M06).
- **Pli fendu.** Bitume chaud étalé à la spatule : une bande luisante.
- **Courroie qui patine.** Poudre de brique sur la face, qui rosit la poulie.

## 6. Pour la 3D

Capes et bâches simulées puis figées par plan ; dans le jeu, quelques os rigides et une carte de plis. Courroies : courbe fermée sur les poulies, ventre sur le brin mou, texture qui défile à la vitesse calculée. Tout se démonte : chaque bord porte ses œillets ou son cercle (R-M08).

## 7. Un détail qui raconte

La cape d'un veilleur a une épaule vernie et l'autre craquelée. Il dort debout contre la même conduite chaude, toujours du même côté, et tourne à la rue le flanc qui gèle.
