# BES-FLO-CHAM Champignons de cendre

Sous-système : [flore mécanique](README.md). Constantes : K-B09, K-N03, K-N04, K-T01, K-V02, K-V04. Règles : R-B02, R-B03, R-B05, R-B08, R-F02, R-F03, R-M01, R-M09.

## 1. Nom, famille, code

Champignon de cendre, flore mécanique, code BES-FLO-CHAM. Les métiers de la suie disent « la table », pour le chapeau, ou « la tiède », pour celles qui brûlent au dedans. Aucun esprit et aucune croissance vraie : un cône de cendre que l'érosion dégage, coiffé d'un bloc dur.

## 2. Métier, et pourquoi cette forme

La ville produit 576 t de cendre par jour (K-N03). Un demi-millième tombe des convois, des joints de trémie et des pelles : **288 kg par jour**, soit 0,41 m³ à 700 kg/m³ (local), qui s'accumulent dans les [galeries](../../ville/strates/galeries.md). L'eau qui goutte et les courants d'air emportent la cendre meuble. Là où un morceau de mâchefer vitrifié repose sur le tas, il la protège comme un couvercle : autour, le sol descend ; dessous, une colonne reste. Le champignon ne pousse donc pas : c'est le terrain qui s'en va autour de lui (R-B03).

Ceux qui contiennent assez de charbon imbrûlé chauffent. Des [insolvables](../../societe/factions/insolvables.md) dorment contre eux.

## 3. Silhouette

Une colonne grise, rétrécie à la taille, qui porte un chapeau noir et luisant plus large qu'elle. Autour, d'autres de hauteurs différentes, en groupes serrés. Les grands dômes sont lisses, ronds, avec un trou au sommet d'où monte un fil gris.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | Colonnes de 0,2 à 2 m ; dômes de 0,6 à 3 m de large |
| Masse | 15 kg pour une petite table, plusieurs tonnes pour un dôme (local) |
| Puissance | Braise lente : environ 50 W pour un dôme de 1 m (local) |
| Vitesse | La colonne se découvre de 5 mm par jour (local), 40 cm en 80 jours |
| Énergie | Charbon imbrûlé, 5 % de la masse (local) |
| Autonomie | Une braise de 1 m brûle environ 95 jours |

**Calcul (R-B08).** Chaleur produite dans un dôme de rayon r : écart central ΔT = q × r² / (6 k), avec q = 100 W/m³ et k = 0,15 W/m·K (locaux). Dans une galerie à 20 °C : r = 0,3 m donne 30 °C au centre ; r = 0,6 m donne 60 °C ; r = 0,9 m donne 110 °C. Au-delà de 1,2 m de large, le cœur dépasse 60 °C, le seuil où l'échappement d'une tête se dérègle (K-T01). La règle des Galeries, rayée sur les parois : « Plus de 1,2 m : ne t'y couche pas. »

**Durée.** Un dôme de 0,52 m³ contient 18 kg de charbon ; à 52 W, il en consomme 190 g par jour (houille à 24 MJ/kg).

**Cinq questions (R-M01).** Source : charbon imbrûlé et pesanteur. Transformation : oxydation lente, hydratation, érosion. Mouvement : retrait du sol, gonflement, chutes. Rejet : chaleur, fumée, poussière, monoxyde. Entretien : [fouisseur](../rampants/fouisseur-de-cendre.md), qui les avale.

## 5. Anatomie

### BES-FLO-CHAM-01 Chapeau de mâchefer

| Champ | Valeur |
|---|---|
| Fonction | Protéger la colonne contre la goutte et le souffle |
| Matière | Mâchefer vitrifié tombé d'une chenille ou d'une trémie |
| Cotes (mm) | Ø 300 × 80 en moyenne ; 8,5 kg |
| Liaison | Posé, puis soudé par la croûte |
| Mouvement | Aucun ; bascule quand la colonne s'affine trop |
| Usure visible | Dessus lisse et poli par la goutte, bords tranchants |
| Son | Un choc creux au marteau |
| Défaillance | Chute sur ce qui passe dessous |

La colonne de Ø 80 sous ce chapeau travaille à 17 kPa ; la cendre prise tient environ 40 kPa (local). En dessous de 50 mm de diamètre, elle cède.

### BES-FLO-CHAM-02 Pied de cendre

| Champ | Valeur |
|---|---|
| Fonction | Porter le chapeau |
| Matière | Cendre tassée en couches, une par épisode de dépôt |
| Cotes (mm) | Ø 80 à 600, haut de 200 à 2 000 |
| Liaison | Encore attaché au lit d'origine |
| Mouvement | S'amincit à la taille, là où frappe le courant |
| Usure visible | Strates claires et noires : les jours de mauvais charbon |
| Son | Grain qui coule en filet |
| Défaillance | Effondrement en nuage qui aveugle 10 m |

### BES-FLO-CHAM-03 Croûte prise

| Champ | Valeur |
|---|---|
| Fonction | Raidir la surface |
| Matière | Chaux contenue dans la cendre, mouillée par le condensat (K-N04) |
| Cotes (mm) | 3 à 40 d'épaisseur |
| Liaison | Cimente la surface au cœur meuble |
| Mouvement | Prend en trois à quatre cinquaines, puis se fissure |
| Usure visible | Craquelures en plaques, sels blancs dans les fentes |
| Son | Croûte qui casse sous une chenille |
| Défaillance | Fausse solidité : la croûte porte la main et rompt sous le corps |

### BES-FLO-CHAM-04 Cœur dormant

| Champ | Valeur |
|---|---|
| Fonction | Chauffer, sans flamme, pendant des fournées entières |
| Matière | Poches de charbon imbrûlé |
| Cotes (mm) | 100 à 800 de diamètre |
| Liaison | Noyé dans la masse ; respire par les fentes |
| Mouvement | Migre lentement vers l'air |
| Usure visible | Sommet brûlé brun-rouge, lueur orange dans les fentes la nuit |
| Son | Petits craquements de dilatation |
| Défaillance | Un courant d'air neuf : la braise s'enflamme |

### BES-FLO-CHAM-05 Évent

| Champ | Valeur |
|---|---|
| Fonction | Dire qu'il y a du feu dedans |
| Matière | Canal creusé par les gaz, lèvres vitrifiées |
| Cotes (mm) | Ø 5 à 60 |
| Liaison | Au sommet des dômes |
| Mouvement | Bouffée toutes les 20 à 90 s |
| Usure visible | Anneau jaune soufré |
| Son | Un souffle rauque et bref |
| Défaillance | Bouché par la goutte : le gaz se fraie un passage de côté |

### BES-FLO-CHAM-06 Dalle soulevée

| Champ | Valeur |
|---|---|
| Fonction | Révéler une poussée du lit |
| Matière | Sulfates issus du soufre et de la chaux, qui gonflent en cristallisant |
| Cotes (mm) | Soulèvement de 10 à 150 sur une aire de 2 m |
| Liaison | Sous les dalles et les rails de galerie |
| Mouvement | Quelques millimètres par fournée |
| Usure visible | Rails désalignés, joints ouverts en étoile |
| Son | Craquement de pierre, la nuit |
| Défaillance | Wagon déraillé, conduite cisaillée |

## 6. Expression (R-B05)

Canaux : le fil de fumée, la couleur du sommet, le craquement, la chaleur au dos. La peur est un évent qui siffle et une lueur qui s'élargit. Le repos : gris uniforme, sec, froid. La fin : croûte affaissée, poussière qui file par la fente.

## 7. Comportement, langage, vie sociale

Une « tiède » vaut pour les Galeries ce que vaut l'alcôve chauffée des Presses, sans 2 th la nuit. Les insolvables s'y relaient et s'annoncent leur tour par un nombre de coups frappés dans un tuyau. La compagnie a raison sur un point : ces braises brûlent sans contrôle et ont déjà fait éclater des conduites. Les insolvables se trompent en croyant que la chaleur ne coûte rien : celui qui cuit sa tête oublie des noms, puis des gestes. Les [métiers de la suie](../../energie/charbon-eau-cendres/metiers-de-la-suie.md) cassent les chapeaux pour vendre le mâchefer comme lest.

## 8. Trois individus

- **L'Aiguillage** brûle depuis 93 sous un aiguillage mort, et une vingtaine d'Ouvrés se la partagent selon un tour gravé sur une tôle. Le Fouisseur la contourne, ce que personne n'a osé lui demander.
- **Le Couvercle** porte un chapeau de 90 kg tombé d'une trémie brisée. Deux fois, des rampants ont poussé la colonne pour le faire tomber, et deux fois il est resté.
- **Sept Étages** montre sept bandes nettes, une par cargaison de mauvais charbon de l'an 90, année du quota aux ateliers. Les gamins de moule les comptent pour apprendre les nombres.

## 9. Pannes et mort

Une colonne tombe, un dôme s'ouvre et brûle, une galerie se bouche. Le [Fouisseur](../rampants/fouisseur-de-cendre.md) les avale au rythme de 9 kg par seconde ; la cendre part vers l'[évacuation](../../energie/charbon-eau-cendres/evacuation-des-cendres.md). Sur une braise, il faut noyer avant : sinon, la vis transporte du feu. Réparation de fortune d'un insolvable : une tôle plantée entre son dos et le cœur.

## 10. Pour la 3D

- Générateurs : colonnes par érosion procédurale d'un champ de hauteur avec masque de blocs, strates horizontales, fissures par cellules.
- Animation : fil de fumée en particules (R-V04), lueur pulsée de 0,05 à 0,2 Hz, chute de chapeau physique avec poussière.
- Plan idéal : galerie noire, une seule fente orange, et le profil d'un dormeur immobile dont seuls les volets de tête bougent.
