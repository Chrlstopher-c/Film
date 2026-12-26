# ART-MAT Matériaux et patines

## Rôle

Ce sous-système fixe ce que la lumière rencontre : quatre métaux porteurs de sens (R-V01), les vitrifiés, les souples sans rien de vivant (R-B02) et les minéraux de la ville. Chaque matière est donnée deux fois, neuve et vieillie, avec la cause physique du passage de l'une à l'autre (R-V03). Le film (Blender, Cycles) et le jeu lisent les mêmes valeurs (R-F12).

## Schéma de fonctionnement

```mermaid
flowchart TD
    BASE["Matière de base : couleur, métallique, rugosité"] --> CHAL["Chaleur : oxyde, revenu, ramollissement"]
    CHAL --> EAU["Eau : vert-de-gris, rouille, tartre, givre"]
    EAU --> DEPOT["Dépôts : suie, cendre, graisse"]
    DEPOT --> CONTACT["Contact : polissage, rayures, éclats"]
    CONTACT --> IND["Individu : graine, numéro, réparations"]
    MASQ["Attributs peints : toucher, eau, chaleur, abri"] --> CHAL
    MASQ --> EAU
    MASQ --> DEPOT
    MASQ --> CONTACT
    IND --> FILM["Cycles : nœuds"]
    IND --> JEU["Jeu : textures c, n, r"]
```

## Interfaces

| Sens | Quoi | Avec qui |
|---|---|---|
| Entre | Historique d'usure d'un corps | [Usure visible](../../automate/entretien-et-pannes/usure-visible.md) |
| Entre | Retombée de suie au sol | [Étage de Cendre](../../ville/strates/etage-de-cendre.md) |
| Sort | Valeurs de surface pour les sources | [Sources de lumière](../lumiere-et-atmosphere/sources-de-lumiere.md) |
| Sort | Timbre de choc par matière | [Bibliothèque de cycles](../son-et-mouvement/bibliotheque-de-cycles-mecaniques.md) |
| Sort | Groupes de nœuds partagés | [Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) |

## Assemblages

| Code | Fiche | Matières du jeu (indices des contrats) |
|---|---|---|
| ART-MAT-LAIT | [Laitons et bronzes](laitons-et-bronzes.md) | 0, 1, 3 |
| ART-MAT-FER | [Fers et aciers](fers-et-aciers.md) | 4 à 16, 43 |
| ART-MAT-CUIV | [Cuivres](cuivres.md) | 2 |
| ART-MAT-EMAIL | [Émaux, porcelaine et verre](emaux-porcelaine-et-verre.md) | 22 à 27, 40, 41 |
| ART-MAT-TOIL | [Toiles goudronnées et mailles](toiles-goudronnees-et-mailles.md) | 30 à 33 |
| ART-MAT-MINE | [Brique, pierre et cendre](brique-pierre-et-cendre.md) | 17 à 21, 28, 29, 34, 44 |

Les indices 35 à 39 sont des émissifs, traités avec la lumière. L'indice 42 (trou) est un noir sans reflet.

## Méthode commune

### Où vit chaque détail

Un pixel couvre `distance × 36 / (focale × 3 840)` sur un capteur de 36 mm et une image de 3 840 points (local).

| Plan (R-D01) | Distance, focale | Un pixel vaut | Ce qui se modélise | Ce qui passe en rugosité |
|---|---|---|---|---|
| Silhouette | 10 m, 50 mm | 1,9 mm | brides, gros rivets, coulures | tout le reste |
| Assemblage | 1 m, 50 mm | 0,19 mm | vis, joints, éclats | rayures fines |
| Marquage | 0,3 m, 100 mm | 0,028 mm | poinçons, tranches, fibres | rien en dessous de 0,03 |

Dans le jeu, une texture de 1 024 points répétée sur 0,8 m donne 0,78 mm par point : une rayure de 0,05 mm n'y existe que comme variation de rugosité ou bande d'anisotropie. La taille de répétition est écrite dans `matieres.json` (atelier) et `textures.json` (textures) ; les deux doivent être égales, sinon le grain est étiré.

### Valeurs

Les couleurs sont en RVB linéaire. « Neuf » est l'albédo du métal ou du minéral propre, tiré de la bibliothèque `production/textures/`. « En ville » est la teinte moyenne de `production/atelier/matieres.json`, celle qu'on voit à 10 m. Métallique vaut 1 ou 0 ; les valeurs intermédiaires ne servent qu'à la frontière floue d'un dépôt, jamais à « salir un peu ».

### Masques partagés

Un groupe de nœuds, `patine_commune`, reçoit des attributs peints par sommet (la V1 le fait déjà avec `s.attr` dans `personnages/0417/v1/mats.py`) :

| Attribut | Source | Effet |
|---|---|---|
| `toucher` | 1 là où une pièce ou un outil frotte | retire suie et ternissure, baisse la rugosité |
| `eau` | distance à une purge, un joint, une gouttière | vert-de-gris, rouille, tartre selon le métal |
| `chaleur` | température de service en °C | revenu, noircissement, bitume mou |
| `abri` | dessous, creux, faces jamais lavées | suie grasse |

Arêtes : produit scalaire entre la normale biseautée (Bevel, rayon 0,05 cm) et la normale géométrique. Creux : Ambient Occlusion. Coordonnées : **Objet**, échelle appliquée, et non la position dans le monde que `mats.py` utilise, qui fait glisser la patine sur une pièce en mouvement. Unités : 1 = 1 cm (R-P03) ; une échelle de bruit vaut 1 divisé par la taille du motif en cm.

### Individus

La graine du bruit est tirée du numéro de série. Deux exemplaires voisins diffèrent par l'usure, le numéro et au moins une réparation (R-A22, R-B07).

## Ce que l'on voit et entend

Un reflet net dit qu'on a essuyé aujourd'hui ; un mat noir, que personne ne passe là. Le laiton chaud et le cuivre se découpent sur le fer et la brique froids (R-V02). Au choc : le laiton chante longtemps, la fonte claque court, l'émail tinte puis crisse, la toile ne rend qu'un bruit mat.

## Règles et constantes appliquées

R-B01, R-B02, R-D01, R-D04, R-D05, R-M01, R-P01, R-P03, R-P04, R-V01, R-V02, R-V03, R-F12, R-A19, R-A21, R-A22. K-M07 (alliages), K-M06 (rivets), K-V04 (froid), K-C03 (deux moitiés).
