# ART-MAT-CUIV Cuivres

Sous-système : [matériaux et patines](README.md). Constantes : K-E02, K-E08, K-N06, K-N07, K-C06, K-V04, K-M06, K-A01. Règles : R-V01, R-V03, R-V04, R-M05, R-M08, R-S03.

## 1. Fonction

Le cuivre conduit : la vapeur, l'eau, le courant, et la dette, poinçonnée sur ses feuilles. Sa couleur indique la température et l'humidité d'un endroit avant qu'aucune aiguille ne soit lisible.

## 2. Principe et calculs

**Un tuyau chaud n'est jamais nu.** Capillaire à 4 bar, 144 °C (K-N06, K-E02), dehors à −9 °C (K-V04), tube Ø 40, échange de 12 W/m²·K (local) : Q = 12 × π × 0,040 × 153 = **231 W par mètre**, soit 9,3 kg de vapeur condensée par jour et par mètre, plus de 9 th (K-A01). Avec 25 mm de laine de laitier (k = 0,05), Q tombe à 53 W, 2,2 kg par jour. On calorifuge donc tout : le cuivre ne se voit qu'aux brides, aux robinets, aux supports, et là où la laine a été volée. Une longue conduite nue et brillante est une faute de décor.

**Il bouge.** Posé à froid, le même tube de 12 m s'allonge de 17 × 10⁻⁶ × 12 000 × 153 = **31 mm**. Il faut une lyre, et des supports sur lesquels il glisse. Chaque selle porte une trace claire de 31 mm, ni plus, ni moins, sur le dessous du tube.

**Le vert est froid.** À 144 °C, l'eau ne reste pas sur le métal : le cuivre fonce en brun puis en noir, sans verdir. Le vert-de-gris pousse sous la conduite, sur ce qui reçoit les condensats tièdes et les garde.

## 3. Pièces

### ART-MAT-CUIV-01 Cuivre martelé

| Champ | Valeur |
|---|---|
| Emploi | Cols, coudes, dômes, pièce neuve ou tout juste frottée (`cuivre`, 2) |
| Couleur linéaire | Neuf (0,90 ; 0,56 ; 0,45). En ville (0,72 ; 0,36 ; 0,24) |
| Métallique | 1 |
| Rugosité | 0,22 à 0,40 |
| Carte d'usure | Brun (0,40 ; 0,17 ; 0,095) en nappes, qui revient dès qu'on cesse de frotter |
| Échelle des rayures | Coups de planage ronds de 6 à 12 mm ; rayures de 0,05 à 0,5 mm autour du tube |
| Son au choc | Plus mou que le laiton, note qui s'éteint en moins d'une seconde |
| Défaillance | Écroui par les vibrations, il fissure au pied d'une bride |

Recette : Voronoi Smooth F1 d'échelle 1,2 en Bump 0,02 cm sur les zones embouties seulement ; tube étiré : lignes axiales, Anisotropic 0,3.

À éviter : un cuivre rose uniforme ; un martelage sur un tube droit, qui sort de filière.

### ART-MAT-CUIV-02 Cuivre cuit

| Champ | Valeur |
|---|---|
| Emploi | Tout raccord au service de la vapeur, cheminée de la soupape (K-C06) |
| Couleur linéaire | Brun (0,125 ; 0,048 ; 0,028) à noir (0,035 ; 0,022 ; 0,018) |
| Métallique | 0,4 à 1 ; l'oxyde noir épais est un non-métal |
| Rugosité | 0,45 à 0,70 |
| Carte d'usure | Suit `chaleur` ; irisations rouge et violette à la limite chaud-froid, sur 2 à 5 cm |
| Échelle des rayures | Une griffure traverse l'oxyde et montre le rose, puis refonce en quelques jours |
| Son au choc | Comme 01 |
| Défaillance | Écailles d'oxyde dans un robinet, qui fuit fermé |

Recette : Map Range de `chaleur` (60 à 144) vers un Color Ramp rose, rouge sombre, violet, brun, noir. Le bruit ne décale la température que de ±8 °C : la frontière reste liée à la physique.

À éviter : un arc-en-ciel sur toute la pièce.

### ART-MAT-CUIV-03 Vert-de-gris

| Champ | Valeur |
|---|---|
| Emploi | Sous les purges, brides qui suintent, bassins de retour, toits |
| Couleur linéaire | (0,085 ; 0,235 ; 0,170), crêtes (0,22 ; 0,42 ; 0,33), fonds (0,035 ; 0,095 ; 0,070) |
| Métallique | 0 |
| Rugosité | 0,75 à 0,90 |
| Carte d'usure | Plaques à bord croûteux sous la source, halo brun (0,12 ; 0,085 ; 0,055) |
| Échelle des rayures | Grain de 0,1 à 1 mm, épaisseur 0,1 à 0,3 mm |
| Son au choc | Aucun propre ; la croûte s'effrite en poudre |
| Défaillance | Il cache la piqûre qui perce |

Recette : attribut `eau` plus un bruit étiré 1 × 6 vers le bas, seuil dur ; anneau de halo obtenu par un second seuil plus large moins le premier. Bump 0,02 cm.

À éviter : le vert sur une face sèche ; une statue verte à 10 m, alors que R-V03 le veut rare et situé.

### ART-MAT-CUIV-04 Brasure et étamage

| Champ | Valeur |
|---|---|
| Emploi | Joints de tubes (brasure au laiton), intérieur des réservoirs d'eau (étain) |
| Couleur linéaire | Brasure (0,75 ; 0,55 ; 0,28) ; étain (0,62 ; 0,60 ; 0,56) |
| Métallique | 1 |
| Rugosité | 0,30 à 0,55 |
| Carte d'usure | Cordon de 2 à 6 mm, coulure figée, auréole de fondant brûlé (brun mat) |
| Échelle des rayures | Ondes de prise de 0,5 mm ; traces de lime là où l'on a dressé |
| Son au choc | Aucun propre |
| Défaillance | Brasure froide : un liseré noir d'un côté, et la fuite en sort |

Recette : anneau modelé par le générateur de brides, bruit d'échelle 3 sur son rayon ; auréole par distance au cordon.

À éviter : des tubes qui se rejoignent sans cordon ni bride (R-A19).

### ART-MAT-CUIV-05 Feuille de livret

| Champ | Valeur |
|---|---|
| Emploi | Les pages du [livret](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Couleur linéaire | Fond (0,55 ; 0,28 ; 0,18) terni, bords frottés (0,90 ; 0,56 ; 0,45) |
| Métallique | 1 |
| Rugosité | 0,25 au coin feuilleté, 0,55 au centre |
| Cotes (mm) | 80 × 120 × 0,3 ; percements : rond Ø 2, carré 2 × 2, fente 1 × 4 ([guichet](../../energie/poste-de-recharge/caisse-et-livret.md)) |
| Carte d'usure | Les anciens percements brunis, les derniers clairs : l'âge se lit rang par rang |
| Échelle des rayures | 0,02 mm, en diagonale depuis le coin qu'on tourne |
| Son au choc | Cliquetis de feuilles minces |
| Défaillance | Coin plié vingt fois, qui casse et emporte une rangée de percements |

Recette : attribut « rang du percement » qui fixe la ternissure de chaque trou ; trous ronds, carrés et fentes en géométrie ou en alpha, bavure levée au revers de la feuille. Seule la feuille de naissance porte des chiffres frappés, de 8 ([livret](../../societe/economie/livret-et-calcul-de-la-dette.md)).

À éviter : des chiffres ou un total écrits sur les feuilles courantes, qui ne portent que des trous (R-S03).

### ART-MAT-CUIV-06 Fil et gaine

| Champ | Valeur |
|---|---|
| Emploi | Courant continu : réseau de rue à 110 V (K-N07) ; câbles de tête et de doigts à 24 V (K-E10) |
| Couleur linéaire | Âme de 01 ; tresse d'amiante bitumée (0,05 ; 0,036 ; 0,026) ; perles de porcelaine près des parois chaudes |
| Métallique | Âme 1, gaine 0 |
| Rugosité | Âme 0,3 ; tresse 0,7 à 0,9 ; perle 0,1 |
| Carte d'usure | Tresse effilochée au passage d'une cloison, âme à nu brunie |
| Échelle des rayures | Pas de tressage de 2 mm |
| Son au choc | Cliquetis des perles |
| Défaillance | Deux âmes à nu : arc bleu, perle noircie |

Recette : courbe avec biseau, UV le long du fil, deux Wave croisées à ±45° en Bump.

À éviter : une gaine lisse et luisante de matière inconnue du monde.

## 4. Montage : ordre des couches

Forme et martelage, brasures, couleur de chaleur, condensats et vert, suie, contact. La laine et la toile se posent ensuite par-dessus, en objets séparés.

## 5. Pannes et réparation de fortune

- **Fuite à la bride.** On resserre en croix ; si le joint est mort, tresse d'amiante graphitée.
- **Tube percé.** Collier à deux coquilles et quatre vis, plus clair que le tube.
- **Laine volée.** Toile roulée et fil de fer, qui fume à la neige.

## 6. Pour la 3D

Tuyaux, lyres, selles et brides par les générateurs (R-P04). Animer la lyre et le glissement sur la selle à la mise en pression. Chaque nuage sort d'un joint ou d'une purge modelés (R-V04).

## 7. Un détail qui raconte

Sur une selle d'une ruelle des Presses, la trace claire ne fait plus que 26 mm au lieu de 31. La conduite est tombée de 4 à 2 bar, 120 °C au lieu de 144 : en amont, quelqu'un tire de la vapeur qu'aucun compteur ne voit.
