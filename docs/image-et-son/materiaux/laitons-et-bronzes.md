# ART-MAT-LAIT Laitons et bronzes

Sous-système : [matériaux et patines](README.md). Constantes : K-M07, K-M04, K-C03, K-C06, K-V01, K-V04, K-H09. Règles : R-V01, R-V03, R-S02, R-M08, R-B07.

## 1. Fonction

Le laiton montre et mesure, le bronze frotte (R-V01). À l'image, le premier dit qui a été essuyé, contrôlé, compté ; le second n'apparaît qu'en liserés, aux paliers, là où une chose tourne sur une autre. Alliages : laiton 70/30 et bronze phosphoreux (K-M07).

## 2. Principe et calcul

**La suie efface le laiton en un jour.** À l'Étage de Cendre il retombe 4 g par m² et par jour, soit 2 mm par an de 400 jours ([étage](../../ville/strates/etage-de-cendre.md)) : 5 µm par jour. Un voile de quelques micromètres de noir de houille suffit à éteindre un reflet. Donc tout laiton brillant sur une face tournée vers le haut a été essuyé depuis la veille. Le brillant est un emploi du temps, et non un âge.

**Le frottement ne change pas la forme.** Poignée de capot, loi d'Archard V = k × F × s / H, avec k = 10⁻⁵, F = 20 N, 200 prises par jour de 40 mm, soit 3 200 m par an, H = 1,2 GPa (locaux) : V = 0,53 mm³ par an. Sur 15 × 120 mm de contact, **0,3 µm par an**. En treize ans (série VII, an 81, K-C03) : 4 µm. L'arête touchée change de couleur et de rugosité, sa géométrie reste. Une arête arrondie vient d'ailleurs : meule de cendre soufflée, lime, chocs.

## 3. Pièces

### ART-MAT-LAIT-01 Laiton essuyé

| Champ | Valeur |
|---|---|
| Emploi | Capots, lunettes de cadrans, boutons, poignées (jeu : `laiton`, 0) |
| Couleur linéaire | Neuf (0,85 ; 0,66 ; 0,36). En ville (0,80 ; 0,56 ; 0,25) |
| Métallique | 1 |
| Rugosité | 0,18 à 0,45 ; pic à 0,27 |
| Carte d'usure | `toucher` à 0,11 en traces grasses ; creux à 0,45 et brun (0,42 ; 0,24 ; 0,065) |
| Échelle des rayures | Essuyage : 0,02 à 0,08 mm, en arcs de 30 à 150 mm ; balafres de 0,3 à 1 mm, rares |
| Son au choc | Note claire, 1 à 2 s |
| Défaillance | Écroui par le martelage, il fend au coin d'un capot redressé trop de fois |

Recette : deux Wave Texture en anneaux, centres décalés de 8 et 13 cm, déformées par un bruit (échelle 0,3), donnent les arcs du chiffon de toile métallique. Elles modulent Roughness de ±0,06 et Anisotropic Rotation, avec Anisotropic à 0,4 et un nœud Tangent radial. Balafres : Voronoi Distance to Edge étiré 1 × 20, seuil étroit, en rugosité et en Bump de 0,002 cm.

À éviter : des rayures droites et parallèles sur tout un corps ; une couleur d'or saturée ; le même reflet en haut du crâne et sous le bras, où nul n'essuie.

### ART-MAT-LAIT-02 Laiton bruni

| Champ | Valeur |
|---|---|
| Emploi | Tout laiton que personne n'essuie : dos, dessous, intérieurs, vieilles machines (`laiton_mat`, 1) |
| Couleur linéaire | (0,66 ; 0,50 ; 0,26) sous voile ; nappes (0,30 ; 0,185 ; 0,066) ; foyers (0,085 ; 0,055 ; 0,026) |
| Métallique | 1, et 0 sous la suie épaisse |
| Rugosité | 0,40 à 0,72 |
| Carte d'usure | Nappes à bords fondus de 3 à 25 cm, liseré plus sombre ; suie selon `abri` |
| Échelle des rayures | Les mêmes qu'en 01, remplies de noir : elles se lisent en creux sombre |
| Son au choc | Plus sourd, le dépôt amortit |
| Défaillance | Le brun cache une fissure jusqu'à ce que l'huile la souligne (K-H09) |

Recette : bruit d'échelle 0,08 (nappes de 12 cm), Map Range en douceur, mélange de couleur puis de rugosité sur le même facteur ; second bruit d'échelle 0,8 pour les foyers. La suie de `patine_commune` vient par-dessus et ramène Metallic à 0.

À éviter : un bruit unique à petit grain, qui donne du sable ; du vert sur du laiton sec.

### ART-MAT-LAIT-03 Bronze de frottement

| Champ | Valeur |
|---|---|
| Emploi | Coussinets, bagues, glissières, roues de vis sans fin (45 % de rendement, K-M04) (`bronze`, 3) |
| Couleur linéaire | Neuf (0,64 ; 0,45 ; 0,27). En ville (0,50 ; 0,33 ; 0,17) |
| Métallique | 1 |
| Rugosité | 0,12 sur la portée huilée, 0,36 à 0,55 ailleurs |
| Carte d'usure | Portée : bande polie dans le sens de rotation. Flancs : huile brune cuite |
| Échelle des rayures | Stries de tour, pas 0,1 à 0,3 mm ; sillons de grippage de 0,5 mm |
| Son au choc | Bref et grave ; à sec, un couinement qui monte |
| Défaillance | Palier sec : paillettes dorées dans la graisse, jeu, battement |

Recette : Tangent radial sur l'axe de la pièce, Anisotropic 0,6 ; stries par Wave en anneaux (pas 0,02 cm) en Bump de 0,0005 cm. L'huile est un Coat Weight 0,6, Coat Roughness 0,05, teinté (0,35 ; 0,18 ; 0,06), piloté par un masque coulant vers le bas depuis la gorge.

À éviter : un bronze vert de statue ; une bague sans trou de graissage (R-M08).

### ART-MAT-LAIT-04 Laiton rose

| Champ | Valeur |
|---|---|
| Emploi | Tout laiton sous une goutte chaude : lèvre de trop-plein, raccords de condenseur |
| Couleur linéaire | (0,45 ; 0,19 ; 0,13), mat |
| Métallique | 1 |
| Rugosité | 0,55 à 0,75 |
| Carte d'usure | Langue de 10 à 80 mm sous la goutte, bordure de tartre blanc |
| Échelle des rayures | Aucune lisible : surface poreuse, grain de 0,05 à 0,2 mm |
| Son au choc | Mat : la pièce atteinte ne chante plus |
| Défaillance | Le zinc est parti, reste une éponge de cuivre : un filetage cède à la main |

L'eau chaude et aérée dissout le zinc du laiton 70/30 et laisse le cuivre en place. À 0,1 mm par an (local), treize ans font 1,3 mm : davantage que la paroi d'une douille mince. Sur le 0417, c'est la lèvre de la cheminée de laiton, qui porte le trop-plein du condenseur (K-C06).

Recette : attribut `eau` multiplié par un bruit d'échelle 2 ; mélange vers la couleur rose ; Voronoi d'échelle 80 en Bump négatif.

À éviter : en mettre ailleurs que sous une source d'eau ; le confondre avec une brasure, qui est lisse.

### ART-MAT-LAIT-05 Laiton poinçonné

| Champ | Valeur |
|---|---|
| Emploi | Matricules, plaques « Propriété de la Fonderie » (R-S02) |
| Couleur linéaire | Fond de 01 ou 02 ; creux garni de noir de gravure (0,006) |
| Métallique | 1 ; 0 dans le noir |
| Rugosité | 0,3 en surface, 0,6 au fond des lettres |
| Cotes (mm) | Lettres de 4 à 12, profondeur 0,3 ; bourrelet de 0,05 au bord de chaque coup |
| Carte d'usure | Le noir reste au fond, part aux bords ; numéro limé : méplat clair à stries croisées |
| Échelle des rayures | Lime : traits de 0,15 mm, deux directions à 40° |
| Défaillance | Un poinçon mal frappé se lit deux fois : le contrôle retient la pire |

Recette : texte converti en courbe, puis en image de hauteur utilisée en Bump (film : booléen sous 30 cm de distance). Chaque lettre reçoit une rotation de ±1,5° et une profondeur de 0,2 à 0,4 : une frappe à la main n'est pas une typographie.

À éviter : du faux texte (R-A21) ; un numéro identique sur deux voisins.

## 4. Montage : ordre des couches

1. Alliage neuf.
2. Ternissure en nappes.
3. Dézincification sous les gouttes.
4. Suie selon `abri` et face tournée vers le haut.
5. Huile.
6. Essuyage et contact, qui retirent 2 et 4.

## 5. Pannes et réparation de fortune

- **Fissure de capot.** Trou d'arrêt de Ø 3 en bout de fente, puis éclisse rivetée au pas de 9 (K-M06) : un rectangle plus clair que le reste.
- **Raccord rose.** Ligature de fil et mastic de minium, à remplacer au prochain arrêt.
- **Bague usée.** Clinquant de laiton glissé sous la bague : il dépasse toujours d'un millimètre.

## 6. Pour la 3D

Étendre la fonction `metal` de `mats.py` : garder la détection d'arêtes et l'occlusion, remplacer la position monde par les coordonnées Objet, et le bruit étiré d'un seul axe par la tangente de la pièce. Film : individus peints. Jeu : textures `laiton`, `laiton_mat`, `bronze` ; la patine individuelle passe par les attributs de sommet, la suie par le nuanceur.

## 7. Un détail qui raconte

Sur la poitrine d'un vieux chauffeur, seul le verre du manomètre et un anneau de laiton autour de lui brillent, de la largeur d'un coin de toile roulé. Le reste est brun depuis des années. Il n'essuie que ce qu'il doit pouvoir lire.
