# AUT-ENT-USURE Usure visible

Sous-système : [entretien et pannes](README.md). Constantes : K-C03, K-M07, K-V01, K-V04, K-G02. Règles : R-B07, R-S02, R-V02, R-V03, R-V04, R-D04.

## 1. Fonction

Faire lire l'âge, le métier et les oublis sur le corps (R-V03). Cinq questions (R-M01) : source, frottement, eau, suie, chaleur ; transformation, matière enlevée ou déposée ; mouvement, progression en mois ; rejet, limaille, écailles ; entretien, essuyage au poste, ou rien.

## 2. Principe et calcul

**Usure d'un coussinet**, loi d'Archard : V = k × F × s / H.

Axe de colonne : charge moyenne 1 500 N par coussinet (local), oscillation de 15° sur Ø 20, soit 5,24 mm par pelletée. À 4 000 pelletées par jour (local, environ 100 J chacune, cohérent avec le travail quotidien du [bilan](../energie-embarquee/README.md)) : 21 m par jour, 8,4 km par année de 400 jours (K-G02). Dureté du bronze H = 900 MPa (local).

| État | k (local) | Volume par an | Profondeur sur 314 mm² | Jeu 0,05 à 0,30 atteint en |
|---|---|---|---|---|
| Graissé | 5 × 10⁻⁶ | 70 mm³ | 0,22 mm | environ 450 jours |
| Sec | 1 × 10⁻⁴ | 1 400 mm³ | 4,4 mm | environ 23 jours |

Oublier les [points 25 et 26](plan-de-graissage.md) divise la vie du palier par vingt.

**Deux âges.** En an 94 (K-V01), la droite a 13 ans, la gauche 42 (K-C03). Un fer nu perd ici 0,02 mm par an (local) : 0,84 mm sur la tôle gauche si rien ne l'avait protégée. D'où la règle des chauffeurs : sur le fer, on n'essuie pas le gras.

## 3. Lecture

| Signe | Droite, série VII | Gauche, série III |
|---|---|---|
| Arêtes | laiton clair, micro-rayures | fer lustré noir-bleu, bords ronds |
| Fixations | vis neuves, numéros nets | rivets remplacés, numéros limés |
| Dépôts | huile fraîche | graisse ancienne en strates |

## 4. Pièces : les neuf marques

### AUT-ENT-USURE-01 Arête de prise

| Champ | Valeur |
|---|---|
| Fonction | Dire où l'on touche |
| Matière | Laiton écroui, poli par le métal des mains voisines |
| Cotes (mm) | Bandes de 3 à 15 de large |
| Liaison | Bords de capots, poignée de la cuve, ferrure de portage |
| Mouvement | S'élargit d'environ 0,3 par an (local) : 4 à droite, 13 à gauche |
| Usure visible | Jaune clair dans du brun |
| Son | Aucun |
| Défaillance | Arête amincie et coupante : elle entaille les tresses d'amiante |

### AUT-ENT-USURE-02 Ombre de suie

| Champ | Valeur |
|---|---|
| Fonction | Dire où l'air stagne et où nul ne passe |
| Matière | Poussier gras de charbon |
| Cotes (mm) | Couche de 0,1 à 2 |
| Liaison | Creux des côtes, dessous de la spallière, derrière les brides |
| Mouvement | S'épaissit en un quart, se chasse au jet de purge |
| Usure visible | Noir mat, traces de doigts en négatif |
| Son | Aucun |
| Défaillance | Sur une cheminée chaude, couve et rougeoie |

### AUT-ENT-USURE-03 Vert-de-gris

| Champ | Valeur |
|---|---|
| Fonction | Trahir une goutte d'eau persistante |
| Matière | Carbonate de cuivre sur cuivre et laiton (`#4C7A6B`) |
| Cotes (mm) | Coulures de 5 à 200 sous la source |
| Liaison | Pied de la soupape, brides de nuque, couronne |
| Mouvement | Descend selon la verticale de la posture habituelle |
| Usure visible | Vert poudreux, liseré blanc de tartre |
| Son | Un tic de goutte sur tôle chaude |
| Défaillance | Brasure minée : la conduite cède au froid |

### AUT-ENT-USURE-04 Rouille de couture

| Champ | Valeur |
|---|---|
| Fonction | Montrer la frontière des deux moitiés |
| Matière | Oxyde de fer le long des boulons, dépôt le plus épais au contact du laiton |
| Cotes (mm) | Liseré de 2 à 8 du front au bassin |
| Liaison | [Flasques et boulonnerie](../couture-des-deux-moities/flasques-et-boulonnerie.md) |
| Mouvement | Progresse quand la neige fond sur le dos |
| Usure visible | Orangé côté fer, halo terne côté laiton |
| Son | Grincement d'un boulon au dévissage |
| Défaillance | Boulon soudé par la rouille : il casse à la clé |

Le courant naît entre les deux métaux mouillés et ronge le fer ; une rondelle isolante de mica (local) l'arrête là où on l'a posée.

### AUT-ENT-USURE-05 Éventail de tartre

| Champ | Valeur |
|---|---|
| Fonction | Signer une fuite de vapeur |
| Matière | Calcaire blanc cristallisé |
| Cotes (mm) | Croûte de 0,5 à 6, en éventail |
| Liaison | Rivets de cuve, bouche d'injection, robinets d'épreuve |
| Mouvement | Pousse à chaque chauffe |
| Usure visible | Blanc cassé, centre creusé par le jet |
| Son | Craque et tombe au refroidissement |
| Défaillance | Masque un rivet perdu jusqu'à ce qu'on la gratte |

### AUT-ENT-USURE-06 Bourrelet de graisse

| Champ | Valeur |
|---|---|
| Fonction | Prouver qu'un point est servi |
| Matière | Graisse chassée, chargée de cendre |
| Cotes (mm) | Boudin de 1 à 5 autour des portées |
| Liaison | Coudes, hanches, jointures |
| Mouvement | Gonfle à chaque cran, tombe en lambeaux |
| Usure visible | Noir ; paillettes d'or si le bronze part, grises si l'acier part |
| Son | Succion à la flexion |
| Défaillance | Durci en pâte d'émeri : il use ce qu'il protégeait |

### AUT-ENT-USURE-07 Lèvre de tige

| Champ | Valeur |
|---|---|
| Fonction | Dire quelle course sert vraiment |
| Matière | Acier au creuset (K-M07) |
| Cotes (mm) | Zone brillante : 45 au genou, sur une course de 74 |
| Liaison | Tiges de [vérins](../bras/pistons-et-tiges.md) et plongeurs |
| Mouvement | Va-et-vient ; le reste de la tige garde son bleu |
| Usure visible | Miroir rayé dans l'axe |
| Son | Sifflet ténu quand une strie passe la garniture |
| Défaillance | Strie profonde : fuite |

### AUT-ENT-USURE-08 Or et bleu de chaleur

| Champ | Valeur |
|---|---|
| Fonction | Dire où le corps approche les foyers |
| Matière | Film d'oxyde sur acier : jaune d'or vers 220 °C, bleu vers 300 °C |
| Cotes (mm) | Dégradés de 30 à 200 |
| Liaison | Avant-bras, doigts, genoux, pied de la cheminée de fer |
| Mouvement | Irréversible, ne s'efface qu'à la pierre |
| Usure visible | Irisation orientée vers le foyer habituel |
| Son | Tôle qui tique en refroidissant |
| Défaillance | Acier détrempé : le ressort bleui au-delà de son revenu s'affaisse |

Chez un chauffeur, un flanc est plus coloré que l'autre : celui qu'il présente à la gueule.

### AUT-ENT-USURE-09 Plomb et poinçon

| Champ | Valeur |
|---|---|
| Fonction | Distinguer réparation tamponnée et greffe (R-S02) |
| Matière | Pastille de plomb sur fil de fer tressé |
| Cotes (mm) | Ø 8 × 3, sceau en creux |
| Liaison | Soupapes, détendeur, compte-coups |
| Mouvement | Pend et balance |
| Usure visible | Sceaux d'années différentes ; un plomb lisse, refondu sans tampon |
| Son | Petit choc mou |
| Défaillance | Plomb absent au contrôle : visite de l'[huissier](../../societe/personnages/l-huissier.md) |

## 5. Montage dans l'ordre (ordre de patine en 3D)

1. Métal de base par série.
2. Oxydes et bleus de chaleur.
3. Dépôts : tartre, vert-de-gris, suie.
4. Graisse fraîche.
5. Polissage des arêtes en dernier : il retire les couches précédentes.

## 6. Pannes et réparation de fortune

- **Arête coupante.** Rabattre au maillet.
- **Brasure verte.** Manchon serti et goutte d'étain.
- **Boulon rouillé.** Huile de pétrole une nuit, puis clé.
- **Suie couvante.** Étouffer à la toile d'amiante, jamais d'eau froide sur une cheminée.

## 7. Pour la 3D

Masques procéduraux : courbure pour les arêtes, occlusion pour la suie, coulures suivant la gravité, distance aux rivets pour le tartre. Un jeu de masques par moitié, coupé à la couture ([laitons](../../image-et-son/materiaux/laitons-et-bronzes.md), [fers](../../image-et-son/materiaux/fers-et-aciers.md)). Chaque tache a une source placée (R-D04).

## 8. Un détail qui raconte

Sur l'arrière de la console gauche, trois rayures parallèles brillent dans le fer : la largeur de trois mors très petits. Aucune ronde de travail ne les explique. Quelqu'un de petit s'y accroche souvent.
