# ENE-POSTE-FAC Façade et borne

Sous-système : [poste de recharge](README.md). Constantes : K-P01, K-P02, K-P06, K-P07, K-B02, K-V04, K-M05, K-M06. Règles : R-M01, R-M08, R-B05, R-D01, R-D06, R-S02.

## Fonction

La façade est le corps visible du postier : elle loge le râtelier, le bras-lance, le guichet et les organes, et elle présente au client une borne où se garer à reculons. Un gabarit porte sa batterie et sa bouche d'injection dans le dos : le client tourne donc le dos au poste et regarde la rue.

Cinq questions (R-M01). Source : aucune pour la façade, les cornes sont serrées par un ressort qu'arme le poids du client. Transformation : poids sur la dalle en serrage aux épaules. Mouvement : dalle, cornes, volets, plaques d'inscrits. Rejet : eau de purge qui gèle, buée. Entretien : le postier chaque matin, à la cendre et à la burette.

## Principe

Le problème est de placer une bouche de 24 mm à la portée d'une lance, sur des clients de 1,2 à 2,4 m (K-B02) qui ne voient pas ce qu'ils font. La borne ne demande aucune adresse : deux rainures en V reçoivent les sabots, deux cornes matelassées de cotte de mailles prennent les épaules. Le client recule jusqu'à la butée, et son propre poids ferme la prise.

La dalle descend de 6 mm sous la charge. Un gabarit de 145 kg (K-C02 pour le 0417) produit 145 × 9,81 = 1 422 N. Par un levier de rapport 1:5, la tringle reçoit 285 N sur une course de 30 mm, soit 8,5 J disponibles. Le serrage des cornes, 60 N sur 40 mm de chaque côté, en demande 4,8 J : la marge couvre les frottements et les petits clients. Un client de 60 kg (K-B02) fournit 3,5 J et le serrage reste lâche ; le postier ajoute alors une cale de laiton sur la corne.

La position obtenue est juste à ± 15 mm (local). Le reste est rattrapé par le bras-lance, qui cherche la bouche au toucher.

Les cadrans du client sont sur sa poitrine, face à la rue : le postier, derrière lui, ne les verrait jamais. D'où le miroir sur col de cygne, à 1,2 m devant la borne. Le client y voit aussi son postier. C'est la seule façon qu'ils ont de se regarder.

La place occupée est faible : 1,6 m de façade, 0,7 m de profondeur, 0,7 m de trottoir pris par la dalle. À 77 800 postes (K-P07), la ville en a un à chaque coin de rue.

## Pièces

### ENE-POSTE-FAC-01 Bâti de façade

| Champ | Valeur |
|---|---|
| Fonction | Porter tous les organes et abriter le râtelier du givre |
| Matière | Plaques de fonte à nervures, encadrements de laiton riveté, linteau de fer |
| Cotes (mm) | 1 600 × 2 600 × 700 ; fonte 12 ; rivets Ø 10, pas 30 (K-M06) |
| Liaison | Scellé sur un socle de brique par quatre tirants Ø 24 qui descendent autour de la fosse du tampon |
| Mouvement | Fixe ; trois portes sur gonds pour l'entretien (R-M08) |
| Usure visible | Peinture disparue à 1,1 m, là où les clients s'appuient ; rouille au pied, côté purge |
| Son | La fonte tique en se dilatant quand le tampon est plein |
| Défaillance | Porte gauchie : le givre entre dans le râtelier, les maillons de la noria grincent |

### ENE-POSTE-FAC-02 Cornes d'épaules

| Champ | Valeur |
|---|---|
| Fonction | Centrer et retenir le torse du client, surtout quand ses yeux et ses doigts sont éteints |
| Matière | Fer forgé, patins de bronze gainés de cotte de mailles sur laine de laitier |
| Cotes (mm) | Longueur 280 ; écartement réglable 360 à 700 ; hauteur réglable 900 à 1 900 |
| Liaison | Coulisses à crans sur le bâti, tringle vers le levier de la dalle |
| Mouvement | Fermeture de 40 mm de chaque côté |
| Usure visible | Mailles polies, patin droit plus usé : les clients se présentent un peu de travers |
| Son | Double choc étouffé à la fermeture |
| Défaillance | Tringle tordue : une seule corne serre, le client pend de côté pendant l'échange |

### ENE-POSTE-FAC-03 Dalle à sabots

| Champ | Valeur |
|---|---|
| Fonction | Positionner les pieds, armer le serrage, lancer la came du rituel |
| Matière | Fer strié, rainures garnies de bronze, axe d'acier au creuset |
| Cotes (mm) | 800 × 700 × 40 ; deux rainures en V de 160 ; course 6 |
| Liaison | Pivot arrière, bielle vers la tringle des cornes et le cliquet de la came |
| Mouvement | Bascule de 6 en avant sous la charge, relevée par un ressort à lames |
| Usure visible | Deux creux brillants, cendre tassée dans les stries |
| Son | Un « clonc » grave qui fait lever l'œil du postier |
| Défaillance | Glace sous la dalle : elle ne descend plus, le postier la frappe avec son crochet |

### ENE-POSTE-FAC-04 Miroir à col de cygne

| Champ | Valeur |
|---|---|
| Fonction | Montrer au postier les trois cadrans et l'œil du client |
| Matière | Glace argentée dans un cadre de laiton, col en tube de laiton cintré |
| Cotes (mm) | Glace 300 × 200 ; col Ø 32 ; portée 1 200 ; hauteur 2 100 |
| Liaison | Chape au linteau, deux câbles vers un tambour au guichet |
| Mouvement | Inclinaison de ± 25°, essuyage par une raclette de mailles fines |
| Usure visible | Tain piqué dans un coin, croûte de suie sur le bord supérieur |
| Son | Couinement bref quand il suit un grand client |
| Défaillance | Câble cassé : le miroir pend vers le ciel, le postier travaille à l'aveugle et demande aux clients de lire leurs cadrans à voix haute |

### ENE-POSTE-FAC-05 Tableau des dix-huit

| Champ | Valeur |
|---|---|
| Fonction | Tenir la liste des inscrits (K-P06) et dire qui manque |
| Matière | Plaques de tôle émaillée à deux faces, crochets de laiton |
| Cotes (mm) | 18 plaques de 110 × 40 ; panneau 360 × 420 |
| Liaison | Rangées sous le guichet, à la vue de la rue |
| Mouvement | Le postier retourne la plaque : face ivoire venu, face noire attendu |
| Usure visible | Matricules repeints, trous de crochets agrandis, un nom gratté au dos |
| Son | Tintement d'émail |
| Défaillance | Crochet rompu : la plaque tombe dans la cendre, mauvais présage dans la rue |

Une plaque restée noire 22 heures annonce un inscrit que le gel a sans doute pris. Le postier attend un jour de plus avant de la décrocher.

### ENE-POSTE-FAC-06 Enseigne des tarifs

| Champ | Valeur |
|---|---|
| Fonction | Afficher le prix légal et la propriété |
| Matière | Fer-blanc embouti, émail ivoire, lettres noires et rouges |
| Cotes (mm) | 600 × 300 × 1 |
| Liaison | Quatre vis à tête fendue (K-M05) au linteau |
| Mouvement | Fixe ; bat au vent quand une vis manque |
| Usure visible | Émail éclaté autour des vis, prix ancien qui transparaît |
| Son | Claquement de tôle |
| Défaillance | Aucune mécanique ; une enseigne illisible vaut une amende au postier |

Texte : « POSTE 4-0112. VAPEUR 1 THERME. CAISSE 2 THERMES. TOUT ARRÊT EST DÛ. PROPRIÉTÉ DE LA FONDERIE. » (R-S02, R-D06)

## Montage dans l'ordre

1. Creuser la fosse, poser le tampon, couler le socle de brique autour des tirants.
2. Dresser le bâti, vérifier l'aplomb au fil lesté.
3. Poser la dalle, puis la tringle et les cornes ; régler le serrage avec une charge de 150 kg.
4. Accrocher le col de cygne et passer les câbles.
5. Monter la noria, le bras et le guichet (fiches voisines).
6. Riveter la plaque de série, visser l'enseigne, pendre les plaques.

## Pannes et réparation de fortune

- **Cornes mortes.** Une sangle de mailles passée autour du client, nouée par lui-même.
- **Dalle gelée.** Une pelletée de braise sous le bord, et l'on attend.
- **Miroir brisé.** Un fond de chaudron poli, qui déforme tout et fait rire la file.
- **Verglas.** Cendre jetée à la pelle (K-N03 en fournit sans compter).

## Pour la 3D

- Générateurs : rivets, plaques et tubes ([générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md), R-P04) ; kit de [façades modulaires](../../ville/architecture/facades-modulaires.md) pour le raccord au mur.
- Niveau de détail : à 10 m, une niche verticale surmontée d'un miroir ; à 1 m, cornes, plaques, enseigne ; à 10 cm, émail écaillé et mailles (R-D01).
- Animation : dalle 6 mm en 0,3 s ; cornes 40 mm en 0,5 s avec un léger rebond ; miroir lissé, 1 s par réglage ; plaques retournées en 0,4 s.

## Un détail qui raconte

La corne gauche porte, à 1,1 m du sol, un second crochet rapporté, brasé de travers. Ferréol, le postier du 4-0112, y pend une cape de toile goudronnée qu'un inscrit a laissée l'hiver dernier. La plaque de cet inscrit est toujours dans le tableau, face noire. La Fonderie a facturé le crochet au postier.
