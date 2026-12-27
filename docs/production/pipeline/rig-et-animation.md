# PRO-PIPE-RIG Rig et animation

## Fonction

Faire bouger une machine comme elle bougerait : chaque pièce tourne autour d'un axe qu'on peut montrer, avec la vitesse que lui donnent les dents, l'huile ou le ressort. Aucun maillage n'est déformé par une enveloppe d'influence : corps rigides seulement.

## Principe et calculs

**Deux familles de mouvement.** Les gestes (lever, marcher, frapper) sont des images clés sur des pivots, à 24 images par seconde, rangées en cycles. Les mouvements perpétuels (roue, piston, aiguille) sont décrits par une loi que le jeu calcule à chaque image, sans rien stocker.

**Loi d'un train.** Une roue maîtresse tourne à `n0` ; la roue `i` tourne à `ni = n0 × k_i`, avec `k_i` produit des `−z_menante / z_menée` sur le chemin. On ne saisit jamais deux vitesses à la main.

**Limite stroboscopique.** Une denture avance d'une dent toutes les `1/(n z)` seconde. Au-delà d'une demi-dent par image, la roue semble reculer. La limite est donc `n_max = i_s / (2 z)`, `i_s` images par seconde : à 24, soit 12 dents par seconde. Une roue de 12 dents est lisible jusqu'à 1 tr/s, une roue de 44 jusqu'à 0,27 tr/s, une roue de 144 jusqu'à 0,083 tr/s.

**Échappement.** 18 000 alternances par heure (K-C05) font 2,5 Hz et 5 chocs par seconde, soit un choc toutes les 4,8 images. On arrondit chaque date à l'image la plus proche, jamais chaque durée : chocs en 0, 5, 10, 14, 19 puis 24, soit des intervalles de 5, 5, 4, 5, 5 images ([rythme](../../image-et-son/son-et-mouvement/rythme-et-dynamisme.md)). L'irrégularité d'une image reste et la cadence aussi.

## Pièces

### PRO-PIPE-RIG-01 Pivot

| Champ | Valeur |
|---|---|
| Appel | `pivot(nom, p, parent=None, axe=None, x=None)` puis `with pris(pivot):` pour y attacher les pièces |
| Règle | l'axe du pivot est celui d'un `tourillon` modélisé : même point, même direction |
| Poses | `tourner(p, x, y, z)` en degrés et `placer(p, dx, dy, dz, rx, ry, rz)`, toujours depuis le repos |
| Butées | données par la fiche, écrites dans `fiche.json`, vérifiées à chaque image clé (à écrire) |
| Défaillance | pivot posé à côté de l'axe : la chape quitte son axe en bout de course |

### PRO-PIPE-RIG-02 Rotor, piston, oscillant

| Champ | Valeur |
|---|---|
| Appels | `rotor(o, tours)`, `piston(o, course, coups, phase)`, `oscillant(o, angle, battements, phase)` |
| Unités | tours par seconde, centimètres, coups par seconde, radians |
| Limite | un mouvement perpétuel ne peut pas être enfant d'un autre : l'export refuse |
| Charge | la vitesse est donnée à pleine cadence ; le jeu la ralentit quand l'habitant manque de vapeur |
| Exemple | plongeur du multiplicateur de la V2 : amplitude 11 mm à 0,83 Hz. C'est l'état du code ; la [fiche](../../automate/energie-embarquee/multiplicateur-hydraulique.md) (course 50 mm, 1 coup par seconde au travail, 3 à pleine force) fait foi |

### PRO-PIPE-RIG-03 Train à horloge maîtresse (mode film)

| Champ | Valeur |
|---|---|
| Méthode | un pilote par roue sur `rotation_euler[2]`, expression `frame/24*ω`, ω en rad/s |
| Sécurité | expressions simples (`frame`, `sin`, `floor`) : Blender les évalue sans autoriser l'exécution de scripts, essai fait sous `bpy` 5.3.1 |
| Existant | `turn()` de `personnages/0417/v2/meca.py` ; 18 pilotes dans le `.blend` V2 |
| Piège | l'export du jeu ne lit pas les pilotes : les roues de la V2 y seraient figées |
| Correction | une seule table `(roue, k_i)` qui produit soit des pilotes, soit des `rotor` |

### PRO-PIPE-RIG-04 Vérin visé

Le fût suit le pivot A et vise la chape de B ; la tige suit B et vise A (`viser`, contrainte d'orientation amortie). La longueur change d'elle-même, sans clé.

| Coude du 0417 ([fiche](../../automate/bras/coude.md)) | 0° | 30° | 60° | 90° | 120° |
|---|---|---|---|---|---|
| Entraxe des chapes, mm | 210,3 | 222,5 | 247,3 | 275,8 | 300,3 |
| Bras de levier, mm | 6,6 | 38,0 | 53,6 | 52,6 | 39,5 |

Ancrage sur l'humérus à 265 mm, maneton à 55 mm, `ψ = flexion + 5,5°`, `L = √(265² + 55² − 2·265·55·cos ψ)`. Course 90 mm (K-H03). La tige engagée doit rester dans le fût : `L_max − L_repos < 0,7 × (b1 − b0)`, soit un fût utile d'au moins 129 mm si l'on construit coude tendu.

### PRO-PIPE-RIG-05 Échappement saccadé

| Champ | Valeur |
|---|---|
| Roue | 15 dents, 12° par choc : `floor((frame+0.5)/24*5)*0.20943951` |
| Balancier | `oscillant`, ±250° à 2,5 Hz ([fiche](../../automate/regulateur/echappement-et-balancier.md)) |
| Ancre | bascule entre deux butées au même instant que le saut de roue |
| Arbres en amont | suivent la roue divisée par les rapports : le barillet fait un tour en 5 h et ne bouge pas à l'échelle d'un plan |
| Ressort bas | l'amplitude descend de 290° à 200°, la cadence reste |
| Défaillance | jeu : le moteur ne connaît que des lois continues ; la saccade demande un genre de plus (à demander au contrat) |

### PRO-PIPE-RIG-06 Marche boiteuse du 0417

La table de 40 images du [cycle de marche](../../automate/jambe/cycle-de-marche.md) fait foi : hanches, genoux, chevilles sont clés directement. `patte()` n'est pas employé, il ne sait pas verrouiller le genou gauche à 32°.

| Grandeur | Droite | Gauche |
|---|---|---|
| Appui sur 40 images | 25 (62 %) | 22 (55 %) |
| Recul du sabot en appui, `avance × part` | 0,64 m | 0,56 m |
| Flexion maximale | 60° | 32° |

Avance par cycle 1,02 m, durée 1,667 s, vitesse 0,61 m/s. Contrôle à écrire : position du sabot en appui plus `v × t`, constante à 5 mm près sur chaque image. Sans lui, le patinage se voit dès que la caméra descend.

Pour les autres marcheurs, `patte()` reçoit `foulee = avance × appui`, et l'avance déclarée au cycle doit être la même.

### PRO-PIPE-RIG-07 Parade contre le stroboscope

| Cas | Parade |
|---|---|
| Sous la limite | denture réelle |
| Jusqu'à 3 fois la limite (local) | flou de bougé en film ; en jeu, roue à bras dissymétriques et une dent marquée plus sombre |
| Au-delà | disque lissé de même diamètre, teinte moyenne |
| Exemple | essieu du [rat](../../bestiaire/menuaille/rats-de-laiton.md) à 0,6 m/s sur galets de 24 mm : 8 tr/s, pignon de 12 : 95 dents par seconde. Disque |

Le jeu à 60 images par seconde repousse la limite à 30 dents par seconde ; le téléphone en mode léger la ramène à 15.

### PRO-PIPE-RIG-08 Cycles et boucle

| Champ | Valeur |
|---|---|
| Déclaration | `cycle(nom, duree, pose, boucle=True, avance=0.)`, `pose(t)` avec t de 0 à 1 |
| Noms attendus | `repos`, `marche`, `travail`, `recharge`, `parle`, `peur`, `froid` |
| Contrôles de l'export | la fin rejoint le début à 0,02 près ; 254 pivots au plus ; avis si rien ne bouge |
| Expression | 3 canaux au moins par créature (R-B05), chacun un pivot : volets, posture, aiguille |
| Poids | 48 octets par os et par image : 12 os sur 576 images, 360 Ko |
| Défaillance | cycle long échantillonné tel quel : le couper en transitions courtes |

## Montage

1. Poser les pivots d'après les `tourillon`. 2. Attacher les pièces. 3. Tendre les vérins avec `viser`. 4. Enregistrer les perpétuels depuis la table des rapports. 5. Écrire les cycles, `repos` d'abord. 6. Tourner chaque articulation d'une butée à l'autre et regarder les contacts. 7. Exporter.

## Pannes et réparation de fortune

Un vérin qui se retourne : ses deux chapes passent au même point, réduire la butée. Un sabot qui flotte : la chaîne hanche, genou, cheville dépasse sa longueur. Un cycle qui saute à la reprise : la dernière image a été posée en valeur absolue au lieu de `onde(t)`. Chaîne figée en jeu : faire tourner les pignons, masquer le brin derrière le carter.

## Pour la 3D

La panne se rigge comme le reste (R-M09) : une clé `peur` fige les volets, `froid` arrête les rotors dans un ordre fixe, électrique après vapeur, ressort en dernier. Les points de sortie de vapeur sont posés par `vapeur(p, d, debit, rythme=…)` et rattachés au pivot qui les porte (R-V04).

## Un détail qui raconte

La jambe gauche du 0417 ne pourrait pas sortir d'un générateur de marche : il égaliserait les deux côtés. La boiterie est saisie angle par angle, parce que la piste de came gauche a été retouchée à la lime.
