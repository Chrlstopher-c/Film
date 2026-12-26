# BES-FLO-ARBR Arbre à soupapes

Sous-système : [flore mécanique](README.md). Constantes : K-A01, K-B02, K-B09, K-M01, K-M02, K-M03, K-M05, K-N06, K-V04. Règles : R-B02, R-B03, R-B05, R-B08, R-M01, R-M02, R-M09, R-M10.

## 1. Nom, famille, code

Arbre à soupapes, flore mécanique, code BES-FLO-ARBR. Le mot est celui de l'atelier : un arbre distribue. Le registre dit « collecteur de décharge » ; la rue dit « le compteur », à cause de ce qu'il coûte. Installation fixe (K-B09), sans esprit.

## 2. Métier, et pourquoi cette forme

Un réseau de tubes à 4 bar (K-N06) doit pouvoir rejeter son trop-plein (R-M10). Une soupape posée au ras du sol brûlerait les passants. On les groupe donc au sommet d'une colonne, à plus de 3 m, au-dessus des plus grands gabarits (2,4 m, K-B02). Les branches partent tous les 120° et à des hauteurs différentes pour qu'un jet ne frappe pas le suivant et que les réactions se compensent. Chaque branche redescend vers le tronc pour que l'eau de condensation s'écoule. La silhouette vient de ces quatre contraintes (R-B03).

La nuit, les ateliers ferment, la demande tombe, la pression monte : l'arbre s'ouvre à la relève et pendant le sommeil. Les Arcades l'entendent, les Presses le paient.

## 3. Silhouette

Un tronc droit de fonte et d'acier, cerclé de rivets, qui porte des bras en coude coiffés chacun d'un petit chapeau conique. Sous chaque bras pend un levier avec une masse ronde au bout. Dans la neige, seul le pied est net : le sommet disparaît dans les panaches.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 4 à 7 m ; tronc Ø 200 ; 3 à 12 branches Ø 40 |
| Masse | 260 kg pour six branches (local) |
| Puissance | Jet de 520 kg/h par soupape ouverte |
| Vitesse | Ouverture en 0,2 s, fermeture 0,3 bar plus bas (local) |
| Énergie | Pression du Capillaire |
| Autonomie | Permanent ; aucune clé ni courant |

**Calcul (R-B08).** Siège Ø 20 : 314 mm². Pour la vapeur saturée, débit (formule de Napier) : 0,525 × 314 × 4,5 bar × 0,7 = **520 kg/h**. Une levée de 30 s rejette 4,3 kg, soit 4 th (K-A01). Vingt levées par nuit (local) font 87 th, répartis entre les alcôves desservies.

**Levier.** Poussée sur le clapet, 3,5 bar effectifs : 110 N. À 30 mm de l'axe, 3,3 N·m. Le levier (0,4 kg à 200 mm) en apporte 0,8 ; le contrepoids, à 300 mm, doit peser **0,85 kg**. Ajouter 0,5 kg porte l'ouverture à 6,1 bar : un joint fatigué du réseau lâche avant que la soupape ne se lève.

**Cinq questions (R-M01).** Source : vapeur en excès. Transformation : pression en levée, détente en jet. Mouvement : levier qui bascule, compteur. Rejet : vapeur, bruit, condensat. Entretien : contrôleur de la compagnie, huile, sceau, une fois par fournée.

## 5. Anatomie

### BES-FLO-ARBR-01 Tronc collecteur

| Champ | Valeur |
|---|---|
| Fonction | Réunir les arrivées et élever les soupapes |
| Matière | Tube d'acier riveté, rivets Ø 6 (K-M06), bride de pied en fonte |
| Cotes (mm) | Ø 200, paroi 5, hauteur 4 000 à 7 000 |
| Liaison | Quatre boulons d'ancrage Ø 20 à tête carrée (K-M05) dans un massif de brique |
| Mouvement | S'allonge de quelques millimètres à la chauffe |
| Usure visible | Coulures blanches au-dessous des branches, affiches émaillées vissées |
| Son | Ronflement sourd quand la vapeur monte |
| Défaillance | Boulons rongés : il penche et tire sur ses branches |

### BES-FLO-ARBR-02 Branche de décharge

| Champ | Valeur |
|---|---|
| Fonction | Porter une soupape loin des autres |
| Matière | Tube d'acier cintré à deux coudes |
| Cotes (mm) | Ø 40, portée 600, pente de retour 3 % |
| Liaison | Bride à six vis sur le tronc ; une branche ajoutée pour dix prises nouvelles (local) |
| Mouvement | Recul à chaque levée |
| Usure visible | Brides neuves à côté de brides orangées : l'âge des prises se lit là |
| Son | Coup sec au départ du jet |
| Défaillance | Fissure au pied, ouverte par les reculs répétés |

La réaction d'un jet de 0,14 kg/s à 450 m/s vaut 65 N, soit 39 N·m au bout d'une branche de 600.

### BES-FLO-ARBR-03 Soupape à levier

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir à 4,5 bar et refermer seule |
| Matière | Corps de bronze, clapet rodé, levier d'acier |
| Cotes (mm) | Siège Ø 20 ; bras 30 ; levier 300 |
| Liaison | Vissée au bout de la branche, axe à goupille fendue |
| Mouvement | Levier qui se soulève de 6°, clapet de 2 mm |
| Usure visible | Siège mat, laiton poli au point de la goupille |
| Son | « Pchaaa » qui couvre une conversation, puis claquement de fermeture |
| Défaillance | Clapet collé par le tartre : la soupape reste muette, la conduite cède |

### BES-FLO-ARBR-04 Contrepoids scellé

| Champ | Valeur |
|---|---|
| Fonction | Fixer la pression d'ouverture |
| Matière | Boule de fonte, goupille, fil et plomb de la compagnie |
| Cotes (mm) | Ø 60, 0,85 kg |
| Liaison | Enfilée sur le levier, arrêtée par la goupille |
| Mouvement | Balance après la fermeture |
| Usure visible | Plombs anciens empilés sur le fil |
| Son | Tintement contre la butée |
| Défaillance | Poids ajouté par un piqueur : la pression monte jusqu'à l'éclatement |

### BES-FLO-ARBR-05 Chapeau de branche

| Champ | Valeur |
|---|---|
| Fonction | Écarter la neige et la suie de l'orifice (K-V04) |
| Matière | Tôle de cuivre repoussée |
| Cotes (mm) | Ø 150, hauteur 60 |
| Liaison | Trois pattes à vis |
| Mouvement | Tremble sous le jet |
| Usure visible | Vert-de-gris au bord qui goutte |
| Son | Chuintement de la neige qui fond dessus |
| Défaillance | Plié, il renvoie le jet vers le bas, sur la rue |

### BES-FLO-ARBR-06 Pot de pied

| Champ | Valeur |
|---|---|
| Fonction | Recueillir l'eau avant qu'elle ne fasse un bouchon |
| Matière | Fonte, purgeur à flotteur en cuivre |
| Cotes (mm) | 250 × 200 ; évacuation Ø 25 |
| Liaison | Vissé sous le tronc, avec vanne d'isolement |
| Mouvement | Le flotteur lève le clapet toutes les quelques minutes |
| Usure visible | Grande auréole verte et flaque de glace l'hiver |
| Son | Gargouillis rythmé |
| Défaillance | Flotteur percé : le tronc se remplit, coup de bélier |

### BES-FLO-ARBR-07 Compteur à cliquet

| Champ | Valeur |
|---|---|
| Fonction | Compter les levées pour la facture |
| Matière | Roue à cliquet, pignons de laiton, aiguilles sur cadran émaillé |
| Cotes (mm) | Roue z 100 ; report z 12 vers z 120, module 0,5 (K-M01, K-M03), entraxe 33 (K-M02) |
| Liaison | Tringle depuis chaque levier, coffret à serrure au pied |
| Mouvement | Un cran par levée ; la grande roue fait un tour pour 1 000 |
| Usure visible | Verre rayé devant le chiffre des unités |
| Son | « Clic » discret après chaque jet |
| Défaillance | Tringle tordue : il compte deux fois |

## 6. Expression (R-B05)

Canaux : le panache, le claquement, le mouvement des masses, le chiffre du cadran. La peur : plusieurs soupapes levées à la fois, le tronc qui vibre. Le calme : aucune levée, neige posée sur les chapeaux. La fatigue : un levier qui retombe mal, un sifflement qui ne s'arrête plus.

## 7. Comportement, langage, vie sociale

Les passants s'arrêtent sous les jets pour se réchauffer une minute, puis lèvent la tête vers le cadran : la chaleur qu'ils prennent est déjà payée par eux. La compagnie soutient que sans lui les conduites éclatent, et c'est exact ; elle omet de dire que la pression monte aussi parce qu'elle réduit ses purges de nuit. La facture est affichée au pied : « 1 levée : 4 th. Payée le 3. » Les Souffleurs volent de la pression en chargeant un levier ; les voisins qui le voient se taisent ou touchent 2 th (local). Les [Huissiers](../ordre-et-police/huissier-de-chaleur.md) lisent les cadrans à la jumelle.

## 8. Trois individus

- **La Bavarde** lève toutes les trois minutes dans une rue des Presses où trois ateliers ont fermé. Personne n'ose demander à réduire sa pression, de peur d'avoir à payer l'expertise.
- **Trois-Poids** porte trois contrepoids au lieu d'un sur sa branche du milieu. Le plomb de la compagnie est neuf et les autres sont coupés ; il faudra bien que quelqu'un le dise.
- **Le Muet** n'a pas levé depuis une année entière. Le contrôleur a noté « sans dépense », et les voisins ont cessé de passer dessous.

## 9. Pannes et mort

Clapet collé, siège fendu, boulon rongé, poids ajouté. Réparation de fortune : un coup de masse sur le levier pour décoller le clapet, qui marche une fois sur trois. Un arbre ne meurt que si le [réseau](lierre-de-tuyaux.md) qu'il protège est démoli ; ses soupapes sont alors revendues au poids, poinçons limés.

## 10. Pour la 3D

- Générateurs : branches instanciées avec hauteur, angle et âge de brides propres, leviers et contrepoids, cadran à aiguilles ([paramétriques](../../production/pipeline/generateurs-parametriques.md)).
- Animation : levier en 5 images à 24 i/s, panache calé sur la levée, rebond du contrepoids, clic du compteur une image après.
- Plan idéal : contre-plongée à la relève, depuis les [Presses](../../ville/strates/presses.md) vers les [Arcades](../../ville/strates/arcades.md), six panaches qui s'allument l'un après l'autre et la file qui lève ses optiques.
