# Graveuse de cames (BES-COUL-GRAV)

[Sous-système](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## 1. Nom, famille, code
Graveuse de cames, famille des Fixes (K-B09), code BES-COUL-GRAV. Trois en service (local).

## 2. Métier, et pourquoi cette forme (R-B03)
Elle taille le [cahier de cames](../../automate/regulateur/cahier-de-cames.md) : les gestes d'un métier, inscrits dans des profils de laiton larges de quelques centimètres. Un profil faux de deux dixièmes donne une pelle qui rate le foyer. Elle ne sculpte donc pas à l'échelle : elle suit une came maîtresse quatre fois plus grande, et un long levier réduit le mouvement au quart. Les erreurs sont réduites d'autant. Son corps est ce levier : un col immense sur un bâti étroit.

## 3. Silhouette
Un pied de fonte mince d'où part une barre horizontale longue et nervurée. À un bout, un doigt descend sur un grand disque bosselé ; près du pivot, un outil minuscule travaille sous une loupe ronde. Derrière elle, un mur de disques accrochés.

## 4. Fiche chiffrée
Valeurs (local) sauf identifiant.

| Grandeur | Valeur |
|---|---|
| Taille, masse | 2,8 m de haut, barre de 1,6 m ; 650 kg |
| Puissance | 0,4 kW |
| Vitesse | 0,5 mm de profil par seconde |
| Énergie | courant de 110 V (K-N07) ; contrepoids pour l'appui du doigt |
| Autonomie | illimitée ; barillet d'esprit de 30 h (K-E13) remonté par le relevage de la barre |

**Réduction.** Pivot à 1 200 mm du doigt et à 300 mm de l'outil : rapport 4. La came finie a un rayon de base de 14 et une levée de 6 ; la maîtresse, 56 et 24. Un défaut de 0,2 mm sur la maîtresse devient 0,05 sur la pièce.

**Synchronisme.** Maîtresse et ébauche tournent du même angle et dans le même sens : roue de 60, intermédiaire de 40, roue de 60, module 2, deux entraxes de 100 mm (K-M02, R-M03).

**Durée.** Périmètre moyen 2 π × 17 = 107 mm, à 0,5 mm/s : 3,6 min par profil. Un cahier de série VII compte 24 cames (K-C05) de trois profils : 72 profils, **4,3 h**. Huit broches en ligne taillent huit ébauches sur la même maîtresse : huit cahiers par lot, 45 par jour, environ 135 pour les trois Graveuses.

De là vient que les Ouvrés d'un même lot bougent à l'identique le premier jour. L'usage les sépare ensuite (R-B07).

**Deuxième vie.** Un disque neuf de Ø 40 est taillé jusqu'à une base de rayon 14. Effacé, il est tourné à Ø 28 : plus aucune bosse. Retaillé, sa base tombe à 8 et le galet du récepteur doit être avancé par une cale de 6 mm. La contrainte de contact croît comme l'inverse de la racine du rayon : √(14/8) = 1,32. Une came d'occasion s'use un tiers plus vite. Une troisième taille mettrait la base sous le moyeu (rayon 5) : après deux vies, le disque fond. Les [petites coulées](../gabarits/petites-coulees.md) reçoivent des disques d'occasion : les plus endettés oublient plus tôt.

**Cinq questions (R-M01).** Énergie : réseau électrique. Transformation : moteur, roues, levier. Mouvement : rotation lente des disques, va-et-vient de la barre. Rejet : copeaux fins, chaleur d'outil, sifflement. Entretien : elle change ses propres outils ; un coursier emporte les copeaux pesés au creuset.

## 5. Anatomie

### BES-COUL-GRAV-01 La barre réductrice
- **Matière, attache** : poutre d'acier ajourée, pivot à deux lames flexibles croisées, sans jeu.
- **Cotes** : 1 500 mm utiles, bras de 1 200 et 300 ; contrepoids coulissant de 8 kg.
- **Mouvement** : débat de 24 mm au doigt, 6 mm à l'outil.
- **Son** : aucun au pivot ; la barre vibre comme un diapason quand on la heurte.
- **Usure** : peinture partie là où elle s'empoigne elle-même.
- **Défaillance** : lame fendue, tous les gestes du lot sont décalés, et personne ne le voit avant qu'ils marchent.

### BES-COUL-GRAV-02 Doigt et maîtresses
- **Matière, attache** : galet d'acier trempé ; disques maîtres de bronze sur broche conique.
- **Cotes** : galet Ø 24 (quatre fois le galet du récepteur) ; maîtresses Ø 112 à 160 mm, épaisseur 8.
- **Mouvement** : le galet roule, la barre suit.
- **Son** : roulement grave, trois chocs par tour.
- **Usure** : profils des gestes courants rechargés à la brasure et relimés à la main ; un défaut de reprise passe à toute une génération.
- **Défaillance** : maîtresse tombée, bosse au bord : le mur entier est recompté.

Le mur porte un crochet par geste connu d'un métier. Il est la seule copie complète des gestes de tous les métiers : qui le détient peut refaire un peuple.

### BES-COUL-GRAV-03 Fraise et poupée à huit broches
- **Matière, attache** : fraises d'acier au creuset sur un arbre commun sous la barre ; poupée d'ébauches sur coulisse.
- **Cotes** : fraises Ø 6 à 3 000 tr/min, 57 m/min ; huit broches au pas de 45 mm.
- **Mouvement** : les huit outils montent et descendent ensemble.
- **Son** : huit sifflements qui n'en font qu'un.
- **Usure** : fraise émoussée reconnaissable à son ton plus sourd ; bavure sur le huitième disque, le plus loin du pivot.
- **Défaillance** : une fraise casse, un seul des huit naît avec un geste incomplet.

### BES-COUL-GRAV-04 Tour à raboter les cylindres
- **Matière, attache** : porte-outil à vis micrométrique au pied du bâti, pour les [cylindres de mémoire](../../automate/regulateur/memoire-et-double-esprit.md) venus de l'Antichambre.
- **Cotes** : une passe de 0,1 au rayon efface des cupules de 0,05 au plus ; de Ø 24 à Ø 22, dix effacements possibles.
- **Mouvement** : avance d'un bout à l'autre du tube.
- **Son** : long chuintement.
- **Usure** : tas de rubans de laiton, souvenirs en copeaux, pesés au gramme.
- **Défaillance** : passe trop légère, des restes d'images passent au suivant.

Elle mesure chaque tube : son diamètre dit combien de fois il a servi.

### BES-COUL-GRAV-05 Banc d'essai à manivelle
- **Matière, attache** : arbre à cames de contrôle et tambour à tirants, sur son flanc.
- **Cotes** : codes 1 à 24 pour les gestes, 29 à 31 pour les marques de gravure.
- **Mouvement** : elle fait tourner chaque cahier fini, geste après geste, sur un mannequin de tringles.
- **Son** : grêle de leviers, frappes du poinçon.
- **Usure** : mannequin aux axes très lâches.
- **Défaillance** : mannequin faussé, elle condamne des cahiers justes.

### BES-COUL-GRAV-06 Œil à loupe
- **Matière, attache** : œil à mosaïque 19 × 19 (K-C04) derrière une lentille de 90 mm du Verre-Blanc, sur un col articulé.
- **Cotes** : grossissement 6 ; lampe de 8 W.
- **Mouvement** : suit l'outil, broche par broche.
- **Son** : petit déclic de col.
- **Usure** : lentille essuyée en cercle, voile sur le pourtour.
- **Défaillance** : lampe morte, elle grave à l'oreille et ralentit de moitié.

## 6. Expression (R-B05)
Canaux : **hauteur de la barre**, **volets de l'œil**, **ton des fraises**, **cadence de la manivelle**. La peur, à la visite d'un contrôleur : la barre se lève haut, outils dégagés, et ne redescend qu'à la porte fermée. La joie : un lot dont les huit cahiers passent au banc sans retouche ; elle fait alors jouer le geste 20, saluer, huit fois. La fatigue : la barre reste posée de tout son poids sur la maîtresse et le trait s'épaissit.

## 7. Comportement, langage, vie sociale
Elle ne choisit pas les gestes, le bureau livre la liste. Elle choisit l'ordre et la finesse, et cela suffit à faire des différences. Elle est la seule Ouvrée de la halle à lire un cahier à l'œil ; des chauffeurs lui apportent une came ébréchée et attendent qu'elle dise ce qu'ils vont perdre. Les [Souffleurs](../../societe/factions/souffleurs.md) voudraient ses maîtresses. Elle note chaque sortie du mur sur une plaque, et laisse parfois la plaque blanche.

## 8. Trois individus
- **La Difficile** refuse de tailler des disques d'occasion en fin de poste, quand sa loupe chauffe. On l'a menacée deux fois de la presse ; ses lots d'occasion sont les seuls qui ne reviennent pas.
- **La Gauchère**, montée avec une barre récupérée qui pivote à l'envers des autres. Elle a dû apprendre ses maîtresses en miroir et se trompe seulement quand on lui parle.
- **L'Hésitante** a ajouté au geste « s'arrêter » d'un lot un temps d'un quart de seconde. Ces huit-là hésitent avant de lâcher une charge, et aucun contrôle n'a trouvé pourquoi.

## 9. Pannes et mort
Fraise cassée, lame de pivot, courroie de toile goudronnée rompue. Réparation de fortune : limer une came à la main sur la maîtresse posée dessous, une nuit pour un geste. Elle meurt à son propre tour : une collègue rabote ses cylindres et garde son cahier de graveuse à un crochet du mur, contre le règlement.

## 10. Pour la 3D
Profil de came paramétrique partagé avec le 0417, variantes Ø 40 et Ø 28 (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Animation : barre pilotée par la courbe de la maîtresse, huit outils au quart, déplacements identiques. **Plan idéal** : très gros plan sur une fraise, recul continu le long de la barre jusqu'au grand disque, puis le mur de centaines de gestes (R-D01).
