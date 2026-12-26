# ENE-POSTE-RIT Rituel des quatre minutes

Sous-système : [poste de recharge](README.md). Constantes : K-P02, K-P08, K-C05, K-C07, K-E01 à K-E03, K-M01 à K-M04, K-A04, K-A05. Règles : R-M01, R-M02, R-M07, R-B05, R-D03, R-V04.

## Fonction

Ordonner 240 secondes (K-P02) où un Ouvré se livre de dos : 90 s d'échange, 150 s d'injection, avec recouvrement. Une came fait un tour par arrêt et donne la cadence aux trois bras.

Cinq questions (R-M01). Source : barillet du postier. Transformation : échappement en rotation lente, rotation en déclics. Mouvement : came, cloche, butées. Rejet : tic-tac, sonnerie. Entretien : le postier huile les touches chaque soir.

## Principe et calcul

La came-maîtresse doit faire un tour en 240 s. Le balancier du postier bat à 2,5 Hz, comme la norme de série (K-C05), soit 5 alternances par seconde. Une roue d'échappement de 20 dents avance d'une dent toutes les deux alternances : un tour en 8 s. Il faut un rapport de 30, en deux étages : pignon de 12 sur roue de 60 (a = 0,5 × 72 / 2 = 18 mm), puis 12 sur 72 (a = 21 mm), module 0,5. 8 × 5 × 6 = 240 s.

La came mesure 160 mm : une seconde vaut 1,5° et 2,1 mm de chant, assez pour tailler une entaille par geste. Le postier peut lever le cliquet d'entraînement : le temps s'arrête, la cloche se tait. Il le fait quand quelque chose ne va pas, et toute la file le remarque.

Un client privé de sa caisse reste immobile mais conscient : le [barillet](../../automate/regulateur/barillet-et-remontage.md) garde sa régulation, alors que la batterie ôtée lui retire l'œil et les doigts, de la seconde 14 à la seconde 84.

## La séquence

| Secondes | Client | Postier |
|---|---|---|
| 0 | Pose les sabots, la dalle descend | La came s'engage |
| 1 à 4 | Recule à l'aveugle | Œil sur le miroir |
| 5 | Touche la butée | Les cornes se ferment |
| 6 à 8 | Tend son livret par-dessus l'épaule | La tirette sort et le prend |
| 9 à 10 | Se tient droit | Lit les trois cadrans dans le miroir (K-C07) |
| 11 | | Coupe la charge des lignes, arme la noria |
| 12 à 13 | Ferme les mains | La fourche saisit la poignée |
| 14 | L'œil s'éteint, les doigts se figent | Quart de tour du verrou, le couteau s'ouvre |
| 15 à 21 | | Tire la caisse sur 330 mm |
| 22 à 25 | | Noria : la caisse morte descend d'une case |
| 26 à 32 | | Brosse les mâchoires de la loge |
| 33 à 38 | | Regarde l'écran de mica et les rivets de la cuve |
| 39 à 46 | | Éprouve la caisse neuve : 5 s sous 4,8 A |
| 47 à 58 | | Amène la case choisie à hauteur |
| 59 à 68 | | Pousse la caisse jusqu'aux rails |
| 69 à 71 | Sent le choc | Engage à fond |
| 72 à 75 | | La genouillère approche, la lance cherche la bouche |
| 76 à 77 | | Bague tournée, coup de genou, verrou |
| 78 à 79 | | Purge de la lance dans le gobelet |
| 80 | La cuve cogne | Ouvre au temps bas |
| 81 à 83 | | Retire la fourche |
| 84 | L'œil se rallume, les doigts repartent | Claquement du couteau : verrou vertical |
| 85 à 89 | Cherche le miroir | Lui rend son regard, relance la charge des lignes |
| 90 à 97 | | Perce le carré de la caisse |
| 98 à 104 | | Retourne la plaque du tableau |
| 105 à 140 | Parle, ou se tait | Graisse les cornes, dit les nouvelles |
| 141 à 159 | Sent ses bras revenir | Guette la note grave qui s'éteint |
| 160 | | Bascule l'inverseur au temps haut |
| 161 à 200 | Sa cuve chauffe, sa neige dorsale fond | Ouvre le pointeau par quarts de dent |
| 201 à 224 | Regarde sa poitrine monter vers le rouge | Écoute la note monter |
| 225 à 229 | | Les coups cessent presque : ferme à l'oreille |
| 230 | Aiguille à 16 bar | Pointeau fermé, fin des 150 s |
| 231 à 232 | | Perce le rond |
| 233 à 234 | | Purge après charge |
| 235 | | Casse le genou, la bague revient |
| 236 à 237 | Reprend son livret | Retire le bras |
| 238 | | Les cornes s'ouvrent |
| 239 | Avance d'un pas | Dit le prix |
| 240 | La dalle remonte | La came revient au repos |

Sans échange (près de trois arrêts sur quatre : 1,7 échange pour 6 injections), la lance s'engage à la seconde 10 et le client repart vers la seconde 175. La came saute le secteur d'échange par un doigt qu'on rabat.

Au prix légal : 1 th de vapeur et 2 th de caisse (K-A04, K-A05).

## Pièces

### ENE-POSTE-RIT-01 Came-maîtresse

| Champ | Valeur |
|---|---|
| Fonction | Déclencher chaque geste à sa seconde |
| Matière | Disque de laiton, entailles rectifiées, axe d'acier |
| Cotes (mm) | Ø 160 × 8 ; 31 entailles |
| Liaison | Clavetée sur la roue de 72, derrière une vitre ronde du guichet |
| Mouvement | Un tour en 240 s |
| Usure visible | Entailles 14 et 80 les plus creusées |
| Son | Petit déclic à chaque touche |
| Défaillance | Entaille émoussée : la purge saute, coup d'eau dans la bouche du client |

### ENE-POSTE-RIT-02 Cloche de borne

| Champ | Valeur |
|---|---|
| Fonction | Annoncer à la file les secondes 0, 84, 160 et 230 |
| Matière | Timbre de bronze, marteau sur lame |
| Cotes (mm) | Ø 90 ; marteau de 14 g |
| Liaison | Tirée par quatre bossages de la came |
| Mouvement | Un coup, amorti par un doigt de mailles |
| Usure visible | Point clair sur le bronze noirci |
| Son | Un timbre propre à chaque poste |
| Défaillance | Fêlure : son mat, la file ne sait plus où on en est |

### ENE-POSTE-RIT-03 Cliquet d'arrêt

| Champ | Valeur |
|---|---|
| Fonction | Suspendre la came en cas d'anomalie |
| Matière | Levier d'acier, ressort, poignée de porcelaine rouge |
| Cotes (mm) | Levier 70 ; course 6 |
| Liaison | Sur le pignon intermédiaire, à portée du petit bras et du client |
| Mouvement | Soulevé ou rabattu |
| Usure visible | Porcelaine ébréchée |
| Son | Le silence soudain du déclic |
| Défaillance | Coincé haut : les bras attendent une entaille qui ne vient jamais |

La Fonderie relève les arrêts au compteur de tours. Chaque minute perdue est facturée au postier.

### ENE-POSTE-RIT-04 Repère de file

| Champ | Valeur |
|---|---|
| Fonction | Ordonner l'attente sans dispute à la relève |
| Matière | Tringle de fer au mur, douilles de laiton numérotées |
| Cotes (mm) | 2 400 ; 12 douilles Ø 30 |
| Liaison | Scellée à 1 200 du sol, à gauche de la borne |
| Mouvement | Chaque arrivant y accroche son jeton de rang et avance d'un cran |
| Usure visible | Fer brillant sur les trois premiers crans |
| Son | Glissement en chaîne à chaque départ |
| Défaillance | Douille volée : querelle, parfois bousculade |

### ENE-POSTE-RIT-05 Poignée de dégagement

| Champ | Valeur |
|---|---|
| Fonction | Permettre au client de se libérer si le poste meurt |
| Matière | Poignée de fonte émaillée rouge, câble d'acier |
| Cotes (mm) | Poignée 110 ; course 60 ; câble Ø 3 |
| Liaison | Sous la corne droite, reliée au genou du bras-lance et à la tringle des cornes |
| Mouvement | Traction unique : ferme le clapet, casse le genou, ouvre les cornes |
| Usure visible | Émail intact, poussière : presque personne ne l'a tirée |
| Son | Trois claquements en cascade |
| Défaillance | Câble rouillé : il faut appeler un voisin |

Tirer la poignée hors d'un danger reconnu coûte le prix d'un arrêt complet.

## Montage dans l'ordre

1. Monter le train de la came sur sa platine, vérifier les entraxes au pige.
2. Régler le zéro : came au repos, dalle levée.
3. Tendre les tringles de déclenchement vers les trois bras.
4. Essayer un tour à vide, puis avec un client témoin, chronomètre à échappement en main.

## Pannes et réparation de fortune

- **Came arrêtée.** Le postier fait le rituel de mémoire ; il est plus lent et l'oublie parfois.
- **Déclics en retard.** Coincer une lame de laiton sous la touche.
- **Cloche muette.** Il annonce les secondes à la voix.

## Pour la 3D

- Générateurs : came et roues paramétriques (R-P04) ; la came porte la feuille de temps de l'animation.
- Animation : la table ci-dessus, à 24 images par seconde, soit 5 760 images ; en plan moyen, au moins 6 mouvements (R-D03) : came, noria, fourche, bras, miroir, vapeur.
- Cadrage : le visage du client éteint de face, le travail des bras derrière lui, net (R-V05).

## Un détail qui raconte

De la seconde 14 à la seconde 84, le client ne voit plus rien de ce qu'on lui fait. Les postiers honnêtes parlent quand même, à voix basse, pour dire ce qu'ils font : « je tire », « je brosse », « je pousse ». Celui qui n'entend rien pendant ces soixante-dix secondes sait à quel genre de poste il a tourné le dos.
