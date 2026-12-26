# ART-MAT-MINE Brique, pierre et cendre

Sous-système : [matériaux et patines](README.md). Constantes : K-N02, K-N03, K-V02, K-V04, K-V05, K-A01. Règles : R-V02, R-V03, R-D02, R-D04, R-D05, R-B02.

## 1. Fonction

Les minéraux font le fond de chaque cadre. Sombres et mats, ils donnent à l'œil ses zones de repos (R-D05) et aux métaux leur contraste. Leurs salissures sont une carte lisible : où passe une conduite, où tombe la neige noire, où personne ne balaie.

## 2. Principe et calculs

**Appareil.** Appareil anglais : une assise en longueur, une en bout. Pas de 222 mm par 77, brique vue de 215 × 65, joint montant de 7 et joint d'assise de 12 (local). La texture du jeu tient 9 briques en largeur (2 000 / 9 = 222) et 26 assises (2 000 / 26 = 77) sur 2 m : un nombre pair d'assises, sinon l'appareil se rompt à la couture.

**Neige noire.** La cendre du jour est de 576 t (K-N03) ; ce qui s'en échappe retombe à raison d'environ 1,4 g par m² et par jour sur les 25 km² du centre ([cheminées](../../energie/chaudiere-mere/cheminees-et-tirage.md)). Au sol de l'Étage de Cendre, avec la suie des foyers bas, on arrive à 4 g par m² et par jour ([étage](../../ville/strates/etage-de-cendre.md)). En vingt jours sans balai, 0,1 mm : la couleur du pavé a disparu sur toute face tournée vers le haut, sauf dans le chemin des sabots.

**La chaleur écrit sur les murs.** Un module de façade isolé perd 117 W, soit 4,7 kg de vapeur condensée par jour ([façades](../../ville/architecture/facades-modulaires.md)). Là où la laine manque ou où passe un tuyau, la neige fond, la suie coule, et une bande propre ou noire de ruissellement dessine la conduite à travers la brique.

## 3. Pièces

### ART-MAT-MINE-01 Brique encrassée

| Champ | Valeur |
|---|---|
| Emploi | Murs, voûtes, cheminées (`brique`, 17) |
| Couleur linéaire | (0,205 ; 0,066 ; 0,036), variantes (0,29 ; 0,105 ; 0,046) et (0,125 ; 0,043 ; 0,034) ; surcuite (0,052 ; 0,030 ; 0,030) ; en ville (0,17 ; 0,075 ; 0,048) |
| Métallique | 0 |
| Rugosité | 0,55 sur les surcuites à 0,90 |
| Carte d'usure | Éclats de gel à la face, argile claire dessous ; croûte de suie sous les saillies ; briques jaunes de remplacement |
| Échelle des rayures | Grain de 0,5 à 3 mm ; épaufrures de 5 à 40 mm ; bombé de 2 mm par brique |
| Son au choc | Claquement sec, poussière |
| Défaillance | Brique gelée qui lâche un ancrage |

Recette : Brick Texture pour les identifiants seulement, ou géométrie ; couleur, pose (±2 mm) et bombé par cellule (White Noise sur l'identifiant). Gel : bruit d'échelle 0,2 limité à la face, Displacement −0,3 cm.

À éviter : des briques toutes alignées ; un joint blanc ; la répétition visible à moins de 10 m (R-A21).

### ART-MAT-MINE-02 Mortier de mâchefer

| Champ | Valeur |
|---|---|
| Emploi | Joints, coulis, bétons (`beton`, 21) |
| Couleur linéaire | Joint (0,040 ; 0,033 ; 0,028), sel et givre (0,33 ; 0,31 ; 0,28) ; béton (0,15 ; 0,133 ; 0,112) |
| Métallique | 0 |
| Rugosité | 0,82 à 0,95 |
| Carte d'usure | Joint creusé de 3 à 8 mm, rejointoyé par plaques d'une autre teinte ; salpêtre au ras |
| Échelle des rayures | Scories de 2 à 20 mm, vacuoles noires |
| Son au choc | Mat, grenu |
| Défaillance | Joint parti : la brique bouge |

Recette : Voronoi à trois échelles pour les scories, bruit fin pour le sable ; profondeur −0,55 cm sous la face de brique.

À éviter : un joint affleurant et lisse comme une maquette.

### ART-MAT-MINE-03 Pierre noircie

| Champ | Valeur |
|---|---|
| Emploi | Soubassements, arches, bornes (`pierre`, 19) ; brique de four (`refractaire`, 34) |
| Couleur linéaire | Pierre (0,17 ; 0,155 ; 0,135) ; réfractaire (0,34 ; 0,17 ; 0,085), vitrifiée (0,05 ; 0,035 ; 0,03) face au feu |
| Métallique | 0 |
| Rugosité | 0,75 à 0,92 ; 0,20 sur la vitrification |
| Carte d'usure | Arêtes polies à hauteur de charge, croûte noire épaisse à l'abri, blocs de 27 à 40 cm de haut |
| Échelle des rayures | Coups de ciseau parallèles de 3 à 8 mm ; ornières de roues de 10 à 30 mm |
| Son au choc | Plein, sans résonance |
| Défaillance | Réfractaire qui coule et colle la porte d'un foyer |

Recette : bruit en couches étiré 4 × 1 pour le lit, Voronoi pour la taille au ciseau, sens alterné d'un bloc à l'autre.

À éviter : des moellons arrondis de chaumière.

### ART-MAT-MINE-04 Carreaux vernissés

| Champ | Valeur |
|---|---|
| Emploi | Halls de poste, escaliers, tavernes à huile (`brique_vernissee`, 18 ; `carreau_ciment`, 44) |
| Couleur linéaire | Vernissé (0,50 ; 0,45 ; 0,34), joints noirs ; ciment (0,19 ; 0,17 ; 0,15) |
| Métallique | 0 |
| Rugosité | Vernis 0,08 à 0,25 ; ciment 0,60 |
| Cotes (mm) | 150 × 75, en quinconce ; carreau de sol 200 × 200 (local) |
| Carte d'usure | Bande graisseuse à hauteur d'épaule, carreaux fendus, un sur trente dépareillé ; sol creusé devant le guichet |
| Échelle des rayures | 0,2 à 2 mm |
| Son au choc | Tintement bref |
| Défaillance | Carreau qui sonne creux et tombe |

Recette : une normale par carreau inclinée de ±0,6° : les reflets se cassent d'un carreau à l'autre.

À éviter : un miroir continu.

### ART-MAT-MINE-05 Pavé de laitier

| Champ | Valeur |
|---|---|
| Emploi | Chaussées (`pave`, 20) |
| Couleur linéaire | (0,075 ; 0,07 ; 0,068) |
| Métallique | 0 |
| Rugosité | 0,25 poli ou mouillé à 0,80 |
| Cotes (mm) | 200 × 100, bombés, joints creux pleins de cendre |
| Carte d'usure | Deux files polies au pas des roues, gel dans les joints, flaques d'huile irisées |
| Échelle des rayures | Stries de sabots de 0,5 à 3 mm, dans le sens de marche |
| Son au choc | Sonne sous le fer : chaque pas s'entend |
| Défaillance | Pavé déchaussé, qui bascule sous un porteur |

Recette : bombé par cellule, attribut `toucher` peint le long des trajets de la foule, Coat Weight 0,8 dans les creux mouillés.

À éviter : une rue mouillée partout à −9 °C : l'eau n'existe que près d'une source chaude.

### ART-MAT-MINE-06 Cendre, charbon et suie

| Champ | Valeur |
|---|---|
| Emploi | Sols, tas, dépôts sur toute matière (`cendre` 29, `charbon` 28) |
| Couleur linéaire | Cendre (0,10 ; 0,09 ; 0,08), mâchefer clair (0,175 ; 0,16 ; 0,14) ; charbon (0,018 ; 0,018 ; 0,02) ; suie (0,016 ; 0,0135 ; 0,012) |
| Métallique | 0 |
| Rugosité | Cendre et suie 0,92 à 1 ; charbon 0,15 sur les cassures à 0,60 |
| Carte d'usure | Traces de sabots, talus à 35° (local), crête lissée par le vent |
| Échelle des rayures | Poussier sous 0,1 mm ; grains de 2 à 30 ; morceaux de 40 à 150 |
| Son au choc | Crissement pour la cendre, cascade cassante pour le charbon |
| Défaillance | Tas qui s'éboule, poussier qui s'enflamme |

Recette : charbon en morceaux instanciés à faces planes, Specular IOR Level 0,6 ; suie en couche commune, facteur = normale vers le haut plus `abri`, moins `toucher`, limité par la distance aux sources.

À éviter : une poussière grise uniforme sur tout ; des tas lisses en cônes parfaits.

## 4. Montage : ordre des couches

Appareil, couleur par bloc, gel et éclats, mortier, sel, coulures de chaleur, suie, passage.

## 5. Pannes et réparation de fortune

- **Brique manquante.** Tôle vissée ou carreau de four posé à plat.
- **Ancrage descellé.** Tige traversante et plaque de l'autre côté, visible dans la rue voisine.
- **Pavé parti.** Mâchefer tassé, puis bitume.

## 6. Pour la 3D

Façades par modules ; variation par graine de module et décalage de texture. Un masque « distance à la source » (purge, gouttière, conduite) pilote coulures, givre et [mousses](../../bestiaire/flore-mecanique/mousses-de-condensation.md). À 10 m et au-delà (K-V05), seules restent les grandes plaques de suie.

## 7. Un détail qui raconte

Un mur des Cendres porte un rectangle propre de 60 sur 90 cm, avec quatre chevilles de plomb. L'affiche qui était là est partie. La suie n'a pas encore eu le temps de dire depuis quand : elle est d'hier.
