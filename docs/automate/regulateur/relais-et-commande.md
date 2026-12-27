# AUT-REG-RELAIS : Relais et commande

Sous-système : [Régulateur](README.md).

## Fonction
Cet étage transforme les levées des [deux cahiers](cahier-de-cames.md) en ordres pour le corps, sur 24 voies. Il arbitre entre VII et III, puis parle deux langages : le courant pour les organes fins (R-M06), l'huile pilotée pour les membres (R-M05).

## Principe et calculs
**La table à goupilles.** Chaque came a trois doigts suiveurs, un par piste (lent, courant, forcé) ; un seul est abaissé à la fois. Sous eux, 24 lames transversales, une par voie, comme le sommier d'un orgue. Une goupille plantée sur un doigt au droit d'une lame fait que ce geste actionne cette voie. Apprendre un geste, c'est déplacer des goupilles. La série III a sa propre table, sur les mêmes 24 voies recâblées par les assembleurs.

**L'arbitrage.** Chaque voie est un fléau de 12 mm : VII pousse un bout, III l'autre, la sortie est prise à 4 mm du côté VII. Sortie y = (2 x₇ + x₃) / 3, avec x de 0 à 6 mm, seuil d'action 3,0 mm (local).

| VII | III | Sortie | Effet |
|---|---|---|---|
| 6 | 0 | 4,0 | Le geste se fait |
| 0 | 6 | 2,0 | Rien, un frémissement |
| 3 | 6 | 4,0 | Le geste part trop tôt |
| 6 | 6 | 6,0 | Geste appuyé, plus brusque |

Règle qui en découle, sans que personne l'ait voulue : **l'autre ne peut rien commencer seul ; il peut finir, hâter ou forcer ce que le 0417 entame.**

**Voies.** V01 à V06 : les six voies de la main droite. V07 poignet, V08 mâchoire, V09 et V10 cou, V11 diaphragme, V12 mise au point. V13 à V16 : épaules et coudes. V17 main gauche. V18 à V22 : hanches, genoux, verrou de cheville. V23 sommier de voix, V24 alarme. Soit 14 voies électriques (V01 à V12, V23, V24) et 10 à tringle (V13 à V22).

**Courant.** Relais à accrochage : une impulsion de 40 ms bascule, un verrou tient. Bobine de 240 Ω : 24 / 240 = 0,10 A, 2,4 W, soit 96 mJ par bascule. À 10 bascules par seconde, **0,96 W** (local). Un relais ordinaire tenu coûterait 2,4 W par voie, et six doigts fermés videraient la part des organes (K-E11).

**Conséquence.** Batterie vide, les relais restent où ils étaient. Batterie changée au [poste](../../energie/poste-de-recharge/rituel-des-quatre-minutes.md), le moteur reprend au point exact : le 0417 termine le mot interrompu.

**Ligne.** 7 brins de cuivre de Ø 0,30 : 0,49 mm². Aller-retour de 1,6 m : 0,056 Ω, soit 0,06 V perdu à 1 A, négligeable.

**Huile.** Une tringle de came donne 1 N au plus ; un tiroir de vérin à 80 bar (K-H01) en demande bien davantage. La tringle ne manœuvre qu'un petit tiroir équilibré, dont l'huile déplace le grand : un servomoteur, comme au gouvernail des péniches.

## Pièces

### AUT-REG-RELAIS-01 Table à goupilles
| Champ | Valeur |
|---|---|
| Fonction | Distribuer les gestes sur les voies |
| Matière | Lames de laiton écroui, goupilles d'acier, peignes-guides de porcelaine |
| Cotes (mm) | 24 lames 90 × 4 × 1 au pas de 3 ; goupilles Ø 0,8 ; course 6 |
| Liaison | Sous les doigts suiveurs, démontable par deux broches |
| Mouvement | Chaque lame descend et remonte par ressort |
| Usure visible | Trous de goupilles abandonnés, trace des métiers précédents |
| Son | Cliquètement de métier à tisser |
| Défaillance | Goupille tombée : un doigt manque au geste, l'outil glisse |

### AUT-REG-RELAIS-02 Fléau d'arbitrage (24)
| Champ | Valeur |
|---|---|
| Fonction | Peser VII contre III |
| Matière | Acier bleui, côté VII ; le côté III garde les biellettes de fer d'origine |
| Cotes (mm) | 12 × 3 × 1, sortie à 4 du bout VII ; axes Ø 0,8 |
| Liaison | Suspendu entre les deux tables, à travers une fenêtre de 40 × 20 dans la [couture](../couture-des-deux-moities/desaccords-mecaniques.md) |
| Mouvement | Bascule et translate, ressort de rappel commun |
| Usure visible | Œillets ovalisés plus forts aux voies 17 et 23 |
| Son | Froissement continu quand III tourne seul : le bruit d'une dispute |
| Défaillance | Fléau grippé à mi-course : la voie suit III à parts égales avec VII, gestes dédoublés |

### AUT-REG-RELAIS-03 Contact à seuil
| Champ | Valeur |
|---|---|
| Fonction | Fermer à 3,0 mm, envoyer l'impulsion |
| Matière | Argent sur lames de bronze phosphoreux (K-M07), socle de mica |
| Cotes (mm) | Pastille Ø 2 ; lame 14 × 2 × 0,15 ; vis de seuil fendue |
| Liaison | 14 contacts doubles (marche et arrêt) en réglette |
| Mouvement | Fermeture avec 0,2 de frottement, qui nettoie la pastille |
| Usure visible | Piqûre noire, transfert d'argent d'une pastille à l'autre |
| Son | Grésillement bref |
| Défaillance | Encrassement : ordre perdu une fois sur trois ; il répète le geste |

### AUT-REG-RELAIS-04 Relais à accrochage (14)
| Champ | Valeur |
|---|---|
| Fonction | Commuter le moteur d'un organe et s'en souvenir |
| Matière | Fer doux, fil émaillé vitrifié, capot de laiton à couvercle de verre |
| Cotes (mm) | 22 × 14 × 18 ; armature 12 ; 240 Ω ; 30 g |
| Liaison | Deux rangées sur la plaque de porcelaine, derrière l'oreille ; numéro de voie et « Propriété de la Fonderie » (R-S02) |
| Mouvement | Armature et verrou, 0,6 de course |
| Usure visible | Un capot de verre fêlé, recollé au silicate |
| Son | Claquement net, puis silence |
| Défaillance | Verrou usé : la voie retombe sous un choc, la mâchoire s'ouvre toute seule à chaque pas |

### AUT-REG-RELAIS-05 Tiroir pilote (10)
| Champ | Valeur |
|---|---|
| Fonction | Traduire une tringle en huile |
| Matière | Tiroir d'acier rodé dans une chemise de bronze |
| Cotes (mm) | Tiroir Ø 4, course 2, effort 0,5 N ; conduites de cuivre Ø 2 |
| Liaison | En batterie au tronc ; tringles en corde d'acier sous gaine annelée par le cou |
| Mouvement | Trois positions : lever, tenir, poser |
| Usure visible | Suintement brun aux raccords (K-H09) |
| Son | Soupir d'huile à chaque ouverture |
| Défaillance | Limaille sous le tiroir : le coude dérive lentement, charge qui descend |

### AUT-REG-RELAIS-06 Tringle d'origine de la voie 17
| Champ | Valeur |
|---|---|
| Fonction | Relier directement un doigt de la pile III à la main gauche, sans fléau |
| Matière | Corde à piano noircie, gaine de fer agrafée, plombs série III |
| Cotes (mm) | Ø 1,5 ; longueur 900 (local) ; course 6 |
| Liaison | De la came III n° 5 au [bras gauche](../bras/bras-gauche-serie-iii.md), doublant la commande VII |
| Mouvement | Seulement quand III tourne |
| Usure visible | Gaine d'un autre âge, ligaturée à la tuyauterie neuve |
| Son | Grincement sec dans le cou |
| Défaillance | Aucune à ce jour. C'est le problème : la main gauche frappe deux coups sur la conduite voisine, puis s'y pose à plat |

## Montage
1. Poser la plaque de porcelaine, visser les 14 relais, serrer les bornes.
2. Poser la table VII, puis les 24 fléaux dans la fenêtre de couture.
3. Régler chaque contact à 3,0 mm avec une cale.
4. Passer les tringles par le cou avant les conduites, purger les pilotes.
5. Essayer voie par voie, moteur de cahier tourné à la main.

## Pannes et réparation de fortune
- Contact encrassé : y passer une lamelle d'argent dépoli, jamais une lime.
- Relais mort : le caler en position utile avec une goupille ; l'organe reste ouvert ou fermé.
- Se débarrasser de l'autre : couper la tringle 17 est à la portée de n'importe quelle cisaille. Le 0417 ne l'a pas fait.

## Pour la 3D
- Générateurs : tringles et conduites par courbe à gaine annelée, réglettes et bornes en instances.
- Animation : fléaux de ±6 mm, lisibles seulement en gros plan ; armatures en une image ; frémissement de 2 mm quand III agit seul.
- Détail à 10 cm : numéros de voie émaillés, fils numérotés par bagues.

## Un détail qui raconte
Sur la lame 23, celle de la voix, un postier a soudé une petite masse d'étain pour la ralentir : le 0417 répondait aux tarifs avant d'avoir fini de les entendre. Depuis, il parle avec un temps de retard, sauf au-dessus de 50 °C.
