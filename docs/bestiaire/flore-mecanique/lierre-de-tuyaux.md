# BES-FLO-LIER Lierre de tuyaux

Sous-système : [flore mécanique](README.md). Constantes : K-A01, K-E02, K-H01, K-M05, K-M06, K-N04, K-N06, K-V02, K-V04. Règles : R-B02, R-B03, R-B08, R-F02, R-F03, R-M01, R-M05, R-M10.

## 1. Nom, famille, code

Lierre de tuyaux, flore mécanique, code BES-FLO-LIER. Les plans de la compagnie disent « réseau secondaire non relevé ». Les Ouvrés disent le lierre, parce que cela s'attache aux murs et qu'on ne sait plus par où cela a commencé. Sans esprit : personne ne l'a voulu, des centaines de travailleurs l'ont fait.

## 2. Métier, et pourquoi cette forme

Une [veine](../../energie/reseau-vapeur/veines-et-capillaires.md) percée ne se coupe pas sans froidure pour un quartier. On la contourne : une prise avant le trou, une prise après, un tube entre les deux. L'ancien tronçon reste, parce que le déposer coûte plus de thermes que son métal. Chaque client nouveau ajoute une prise, chaque fuite ajoute trois mètres (local). La forme n'est donc que l'histoire des réparations, lisible couche sur couche : la plus ancienne au ras du mur, la plus récente par-dessus toutes les autres (R-B03).

Il nourrit sa propre croissance : plus long, il perd plus de chaleur, condense davantage, use ses joints, et réclame de nouveaux contournements (R-F02). Le perdant est au bout.

## 3. Silhouette

Un faisceau de tubes fins qui longe une façade, se croise, se rejoint en nœuds à plusieurs brides, puis s'éparpille en bras morts terminés par des bouchons vissés. Des suspentes de toutes origines le tiennent de travers. En contre-jour : une grille que personne n'a dessinée.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | Faisceaux de 3 à 300 m ; tube Ø 42 extérieur, Ø 34 intérieur (local) |
| Masse | 3,7 kg par mètre de tube d'acier |
| Puissance | Il n'en produit aucune : il en perd, 242 W par mètre nu |
| Vitesse | 3 m par réparation ; une « marche » de 3,5 mm par nuit sur les murs en pente |
| Énergie | Vapeur du Capillaire à 4 bar (K-N06) |
| Autonomie | Sa longueur est bornée par son débit d'alimentation |

**Calcul (R-B08).** Tube nu par −9 °C (K-V04), h = 12 W/m²K (local) : q = 12 × π × 0,042 × 153 = **242 W/m**, soit 0,41 kg de vapeur condensée par heure et par mètre. Calorifugé de 30 mm de laine de laitier : 58 W/m, 0,10 kg/h.

**Longueur maximale.** Une prise de 108 kg/h (local) alimente un lierre dont 15 % est nu : perte moyenne 0,15 kg/h/m, donc plus de vapeur au-delà de **745 m**. Le lierre ne dépasse jamais cette taille, parce que personne ne rallonge un tube qui ne donne que de l'eau.

**Pression.** À 0,03 kg/s, la vapeur file à 15 m/s et perd 22 kPa par 100 m (frottement λ = 0,03, local). À 300 m dont 40 m nus, 39 % du débit est déjà retombé en eau (42 kg/h) : les dernières alcôves reçoivent un gargouillis.

**Cinq questions (R-M01).** Source : Capillaire. Transformation : détente et condensation. Mouvement : dilatation, coups de bélier. Rejet : chaleur, buée, condensat perdu (K-N04). Entretien : [Réparateurs](../rampants/reparateur-de-fuites.md), [Scolopendres](../rampants/scolopendre-de-conduite.md), voisins à la clé.

## 5. Anatomie

### BES-FLO-LIER-01 Collier de prise

| Champ | Valeur |
|---|---|
| Fonction | Percer une conduite et y brancher un tube |
| Matière | Deux demi-coques d'acier, joint d'amiante graphitée |
| Cotes (mm) | Largeur 90 ; deux vis M12 à tête carrée, filetage 55° (K-M05) ; poinçon de 12 |
| Liaison | Serré sur la conduite, joint écrasé, vanne d'isolement vissée dessus |
| Mouvement | Fixe ; la mèche à cliquet perce à travers la vanne ouverte |
| Usure visible | Bavure de joint débordante, vis peintes de rouge si tamponnées |
| Son | Grincement de la mèche, puis le « tchac » de la vapeur qui entre |
| Défaillance | Joint trop sec : filet qui siffle et creuse la conduite |

Avec 3 bar effectifs sur le passage de 34 mm du tube, la poussée vaut 272 N : les vis tiennent largement, le joint vieillit avant elles.

### BES-FLO-LIER-02 Contournement

| Champ | Valeur |
|---|---|
| Fonction | Faire passer la vapeur à côté d'un tronçon percé |
| Matière | Tube d'acier cintré, deux coudes forgés, brides à rivets Ø 6 (K-M06) |
| Cotes (mm) | Coudes de rayon 100 ; longueur 1 000 à 4 000 |
| Liaison | Deux colliers de prise, boulons et joints |
| Mouvement | Fixe, mais il se dilate avec le reste |
| Usure visible | Neuf sur vieux : une couleur d'acier claire au milieu d'un faisceau bruni |
| Son | Plus aigu que l'ancien tube quand il passe en charge |
| Défaillance | Coude mal cintré : érosion à l'intérieur, trou dans l'année |

Chaque coude équivaut à environ 1 m de tube droit : un faisceau de douze coudes perd autant de pression que 12 m de plus.

### BES-FLO-LIER-03 Bras mort

| Champ | Valeur |
|---|---|
| Fonction | Aucune : le tronçon abandonné, fermé à un bout |
| Matière | Acier corrodé, bouchon vissé |
| Cotes (mm) | 200 à 6 000 |
| Liaison | Resté branché à l'un des colliers |
| Mouvement | S'emplit d'eau, gèle, se vide d'un coup |
| Usure visible | Gonflement au point bas, rouille en anneaux |
| Son | Coup de marteau qui court d'un mur à l'autre |
| Défaillance | Éclatement, l'hiver ou au premier bouchon d'eau lancé |

Un bouchon de 2 L remplit 2,2 m de tube. Lancé à 20 m/s par la vapeur puis arrêté net au fond, il produit une surpression théorique de 280 bar (formule de Joukowsky, célérité 1 400 m/s). La nuit, c'est ce coup que les voisins redoutent.

### BES-FLO-LIER-04 Suspente de fortune

| Champ | Valeur |
|---|---|
| Fonction | Porter le faisceau |
| Matière | Bielle dépareillée, chaîne, bande de tôle, tige filetée |
| Cotes (mm) | 100 à 800 ; vis de scellement Ø 10 |
| Liaison | Chevillée à la brique ou accrochée au tube voisin |
| Mouvement | Balance quand le tube dilate |
| Usure visible | Entaille brillante là où le tube glisse |
| Son | Tintement à chaque refroidissement |
| Défaillance | Scellement arraché : le faisceau s'affaisse et tire sur les prises |

### BES-FLO-LIER-05 Pied de marche

| Champ | Valeur |
|---|---|
| Fonction | Appui sans lyre qui fait avancer la conduite |
| Matière | Sabot de fonte posé sur une platine inclinée |
| Cotes (mm) | 120 × 80 ; pente du mur 2 à 6 % (local) |
| Liaison | Posé, non boulonné |
| Mouvement | La conduite se dilate vers le bas et se rétracte moins loin |
| Usure visible | Traces parallèles sur la platine, comme des échelons |
| Son | Un « cran » au refroidissement du matin |
| Défaillance | La conduite dépasse son appui et bascule |

Un tube droit de 30 m s'allonge de 12×10⁻⁶ × 30 000 × 153 = 55 mm en chauffant. Bloqué, il pousse de 175 kN (section 478 mm², module 200 GPa) : assez pour arracher les scellements. Sans lyre, il avance un peu à chaque nuit de coupure.

### BES-FLO-LIER-06 Nœud à brides

| Champ | Valeur |
|---|---|
| Fonction | Répartir la vapeur entre cinq clients ou plus |
| Matière | Corps de fonte, brides, volants de laiton, purgeur à flotteur |
| Cotes (mm) | 400 × 300 × 180 ; volants Ø 110 |
| Liaison | Suspendu par deux tiges, raccords à boulons |
| Mouvement | Volants à deux tours et demi |
| Usure visible | Numéros à la craie effacés et réécrits, plombs coupés |
| Son | Glouglou continu du purgeur |
| Défaillance | Purgeur coincé : tous les clients reçoivent de l'eau |

## 6. Expression (R-B05)

Canaux : la buée aux joints, les coups de bélier, la température au toucher. La peur est un cognement rapide avant une rupture. Le plein régime se reconnaît à un faisceau sec, égal, sans bruit. La fatigue : bouts froids et givrés pendant que la base fume.

## 7. Comportement, langage, vie sociale

Le lierre n'a qu'un langage, celui de ses tubes : les rampants y frappent leurs coups, et un bras mort les renvoie en retard, ce qui fait des messages doubles. La compagnie lui reconnaît un mérite : sans ces rallonges, chaque fuite gèlerait 200 Ouvrés (local). Elle le facture au mètre posé et laisse les mètres morts au client. Le [Vannier](../ordre-et-police/vannier.md) ne peut pas en isoler un morceau sans priver dix voisins. Les [Souffleurs](../../societe/factions/souffleurs.md) y piquent sans peine : un collier de plus ne se voit pas parmi cent.

## 8. Trois individus

- **La Rallonge** est née d'un mètre ajouté pour un Ouvré qui voulait chauffer son alcôve deux mètres plus loin. Elle en compte aujourd'hui 41, et lui a toujours froid.
- **Marche-Seule** a descendu 1,4 m en un an, un cran par nuit, sur une façade des Presses. Ses voisins ont tracé un trait de craie chaque septième jour.
- **Les Neuf Coudes** contournent neuf trous d'une même veine que la compagnie n'a jamais changée. Le plus ancien coude porte le poinçon d'un atelier fermé depuis l'an 60 (local).

## 9. Pannes et mort

Éclatement au gel, érosion des coudes, prise qui fuit, purgeur noyé. Réparation de fortune : un [collier d'obturation](../rampants/reparateur-de-fuites.md), ou du fil de fer serré sur une toile goudronnée. Le lierre ne meurt qu'à la [démolition](../../ville/chantiers/demolition-d-un-quartier.md) : on le découpe en tronçons, on pèse, et la compagnie rachète le métal au cours.

## 10. Pour la 3D

- Générateurs : tracé de tube sur graphe de prises, datation par couche (teinte et rouille selon l'âge), brides et suspentes aléatoires mais uniques (R-P04).
- Animation : dilatation de 0 à 55 mm sur un paramètre lent, secousse de bélier de 6 images, buée aux raccords.
- Plan idéal : façade vue de face à l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md), la caméra remontant le faisceau jusqu'à l'unique fenêtre éteinte.
