# ART-CAM-GRIL : Grille de densité et de diversité

Sous-système : [mise en scène](README.md). Constantes : K-V02, K-V05, K-B01, K-B08, K-T03. Règles : R-D01 à R-D06, R-B04, R-B06, R-V04, R-A19, R-A22.

## Fonction
Refuser une image avant qu'elle coûte une nuit de calcul. La grille se remplit sur l'aperçu, critère par critère ; un seul « non » renvoie le plan. Une réponse vague vaut un non.

## Principe et calculs
Le type du plan fixe les seuils. Il se lit à la largeur cadrée au sujet : **large** au-delà de 6 m, **moyen** de 1,5 à 6 m, **gros** de 0,3 à 1,5 m, **très gros** en dessous (local).

La profondeur dépend de la suie. Transmission : T = exp(−β d), avec β = 3,912 / V (K-V05).

| Strate (K-V02) | β (par m) | T à 3 m | T à 12 m | T à 40 m | Fond utile |
|---|---|---|---|---|---|
| Étage de Cendre | 0,043 | 0,88 | 0,59 | 0,18 | 20 à 70 m, au-delà des lampes seules |
| Étage de Cendre en Purge | 0,098 | 0,75 | 0,31 | 0,02 | 12 à 30 m, au-delà des lampes seules |
| Presses | 0,020 | 0,94 | 0,79 | 0,46 | 30 à 145 m |
| Verrière | 0,0013 | 1,00 | 0,98 | 0,95 | jusqu'au kilomètre |

Galeries : réglage de la Cendre. Arcades : réglage des Presses (locaux).

Un mouvement se voit s'il déplace au moins 8 points pendant le plan : p = v × t / (36 / f × d) × 3 840. La chaîne d'une grille, 2,6 mm/s, fait 18 points en 4 s à 3 m au 50 mm : elle compte. La [grue marcheuse](../../bestiaire/colosses-de-chantier/grue-marcheuse.md), 13 mm/s en moyenne, fait 4 points à 30 m au 24 mm : elle ne compte pas tant qu'elle ne lève pas un sabot.

## Unités

### ART-CAM-GRIL-01 Trois échelles (R-D01)
| Distance | On doit lire | Épreuve | Refus |
|---|---|---|---|
| 10 m | la silhouette et le métier | rendu en masque noir | deux métiers confondus |
| 1 m | les assemblages : brides, axes, capots | une vis vaut 21 points pour 4 mm au 50 mm | capot sans charnière ni vis (R-A20) |
| 10 cm | marquages, traces de prise, bavures | gros plan de contrôle sur 3 objets | métal uniforme |

Un objet qui ne sera jamais vu à moins de 5 m n'a pas besoin du troisième niveau dans ce plan ; il le garde dans son modèle.

### ART-CAM-GRIL-02 Trois plans habités (R-D02)
Nommer par écrit l'habitant du premier plan, du médian et du fond. « Une conduite » ne suffit pas : il faut un Ouvré, une menuaille ou une machine en service. Premier plan à moins de 3 m, il peut être flou et couper le bord ; médian de 3 à 12 m ; fond au-delà, réglé par le tableau des strates.

### ART-CAM-GRIL-03 Compte des mouvements (R-D03)
| Type | Minimum |
|---|---|
| Large | 12, dont 2 lents, 4 moyens et 6 vifs ([rythme](../son-et-mouvement/rythme-et-dynamisme.md)) |
| Moyen | 6 |
| Gros et très gros | 3 |

Comptent pour un : deux pièces liées rigidement, deux roues en prise d'un même train, une nuée, des panaches d'une même soupape, deux corps au même cycle et à la même phase. Ne comptent pas : ce qui fait moins de 8 points, le tremblement de caméra, la vapeur sans source (R-V04). Contrôle : passe de vecteurs de Cycles et cryptomatte, une ligne écrite par mouvement retenu avec son nom et sa source d'énergie.

### ART-CAM-GRIL-04 Diversité (R-B04)
Un plan large montre au moins 5 familles du bestiaire et au plus 3 silhouettes identiques. Exceptions écrites au plan : équipe de chauffe, peloton. Même alors, deux voisins diffèrent par trois choses parmi usure, numéro, réparation, réglage, charge (R-A22). Épreuve : cryptomatte par objet, toutes les silhouettes peintes en noir, on nomme les familles à voix haute. Une famille réduite à moins de 40 points de haut ne compte pas.

### ART-CAM-GRIL-05 Échelles du bestiaire (R-B06)
De 2 cm (K-B01) à 90 m (K-B08), chaque échelle existe dans chaque quartier : la grille contrôle donc le quartier, puis le cadre. Dans le cadre large : au moins une créature de moins de 30 cm, une de la taille d'un gabarit, une de plus de 4 m ou sa partie (un sabot de grue suffit). Un scarabée de 35 mm fait 131 points à 1 m au 35 mm, 13 à 10 m : la menuaille ne compte qu'à moins de 4 m, ou par son éclat sur fond sombre.

### ART-CAM-GRIL-06 Repos de l'œil (R-D05)
Découper le cadre en 10 × 6, soit 60 cases. Au moins 12 sont calmes : brouillard, ombre pleine ou tôle nue, sans mouvement compté. Elles forment au plus deux plages, dont une touche le sujet et le détache. Un brouillard posé pour cacher un vide est refusé (R-A21).

### ART-CAM-GRIL-07 Texte lisible (R-D06)
Hauteur de capitale au moins 24 points pour être lue (local), soit 6,4 mm par mètre de distance au 35 mm, 9,4 au 24 mm, 2,6 au 85 mm. Le texte destiné à l'action reste 3 s à l'écran et net. Il est en français, orthographe et typographie du lieu, jamais une bouillie de signes. Prix et dates suivent le registre de la cité (R-F12).

### ART-CAM-GRIL-08 Détail qui raconte (R-D04)
Pour chaque ajout du plan : qui l'a mis là, quand, pourquoi. Puis le test du doigt : chaque tuyau, câble, chaîne part d'une source et arrive à un organe (R-A19), y compris quand il sort du cadre, où l'on garde son trajet sur 1 m.

## Feuille de contrôle avant rendu
| N° | Question | Réponse attendue |
|---|---|---|
| 1 | Type de plan et largeur au sujet ? | un nombre en mètres |
| 2 | Qui habite les trois plans ? | trois noms |
| 3 | Combien de mouvements de plus de 8 points ? | liste numérotée |
| 4 | Familles et silhouettes répétées ? | ≥ 5 et ≤ 3 |
| 5 | Plus petit, moyen, plus grand ? | trois tailles |
| 6 | Cases calmes sur 60 ? | ≥ 12 |
| 7 | Textes, hauteur en points ? | ≥ 24 |
| 8 | Une vapeur ou un tuyau sans bout ? | aucun |
| 9 | Grandeur qui bouge ? | pression, dette, charge, confiance ou distance |

Pour un gros plan, les lignes 4 et 5 se jugent sur la scène entière.

## Montage du contrôle, dans l'ordre
1. Aperçu 960 × 402, peu d'échantillons, sous 60 s (R-P05). 2. Première, milieu et dernière image ; mesures converties à 3 840. 3. Masque noir. 4. Vecteurs sur trois paires d'images. 5. Feuille remplie, gardée avec le fichier du plan. 6. Rendu final en tâche de fond.

## Pannes et réparation de fortune
- **Neuf mouvements sur douze** : ouvrir une purge sur une conduite existante, faire passer un rat vers son arbre, lancer le petit bras d'un poste. Jamais une roue libre posée pour tourner.
- **Quatre familles** : ajouter un Fixe au décor (porte, fontaine) qui réagit au passage.
- **Cadre saturé** : éteindre une lampe motivée, laisser une nef dans l'ombre.

## Pour la 3D
Une collection par profondeur (avant, milieu, fond) pour compter et alléger. Chaque animation porte un nom et sa source. La menuaille est instanciée avec décalage de phase et d'usure ; deux instances voisines n'ont jamais la même pose.

## Un détail qui raconte
La ligne 6 est la seule qu'on satisfait en retirant. Les plans de coupure se tournent en moyen, où 6 mouvements suffisent et où les cases calmes montent à 40 sur 60 (local) : un plan large y manquerait à R-D03.
