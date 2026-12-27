# AUT-NRJ-CADR Trois cadrans et modes dégradés

Sous-système : [énergie embarquée](README.md). Constantes : K-E02, K-E06, K-E10, K-E13, K-E14, K-H02, K-H05, K-C07, K-M01 à K-M05. Règles : R-M02, R-M07, R-M09, R-M10, R-S02, R-V01, R-V02.

## 2. Fonction

Une plaque de laiton sur la poitrine porte trois cadrans : la vapeur en grand, le courant et le ressort en petit. Elle regarde vers l'avant. L'Ouvré ne peut la lire sans une vitre : les autres connaissent sa réserve avant lui. S'y ajoutent un levier, un volet, un clapet et un tambour de délestage. La logique est à ressorts, cames et tringles (R-M07).

## 3. Principe et calcul

### Les quatre modes de vapeur

Force au coude : pression d'huile × section du vérin de 32 mm (K-H03) ; charge d'après K-H05 ; flexions d'après la vapeur libérée (local).

| Mode | Cuve, bar absolus | Huile | Charge à la main | Flexions | Travail |
|---|---|---|---|---|---|
| Plein | 16 à 9 | 80 bar tenus | 100 kg | 80 | 46 kJ, 77 s à 600 W |
| Tiède | 9 à 4 | de 80 à 30 bar | de 100 à 37 kg | 126 | 45 kJ |
| Économie, au choix | 16 à 5 | 40 bar tenus | 50 kg | 253, puis 41 en tiède | 83 kJ au total |
| Froid | sous 4 (K-E02) | nulle | rien | 0 | chaleur seule |

Le tableau vaut pour une charge tirée d'une traite. Poser la charge quand le volet quitte l'ambre ne le ramène pas : sans chaleur ajoutée, la pression ne remonte pas. Pour durer, il travaille à mi-force dès le début, 160 s au lieu de 77 (K-E06).

Plein et tiède totalisent 91 kJ, soit 25 Wh : à 5 % de K-E04, ce qui contrôle le calcul. L'économie ne crée rien et perd même 8 kJ en étranglant la vapeur, mais chaque flexion coûte moins : 294 gestes au lieu de 206, à demi-force. Un pelleteur choisit l'économie ; un porteur ne peut pas.

### Le mode froid

Sous 4 bar absolus un clapet ferme la vapeur. Il ne rouvre qu'à 6 bar : cet écart évite qu'il batte. Ce qui reste de chaleur sert à retarder le gel (voir [accumulateur](accumulateur-vapeur.md)). L'Ouvré froid pense, voit et parle tant que la batterie et le ressort tiennent, mais ne peut plus mouvoir ses membres.

### Compteur de courant

La tension nickel-fer varie peu : on compte donc les ampères-heures. Le courant traverse un disque de cuivre baignant dans le mercure entre deux aimants ; le disque tourne proportionnellement au courant, à l'envers en charge. Pleine échelle 12,5 Ah (K-E10) sur 300°, soit 8 333 tours de disque : 0,44 tour par seconde à 2,4 A. Réduction 10 000 en quatre étages identiques de 12 et 120 dents, module 0,3 (K-M01), a = 0,3 × 132 / 2 = 19,8 mm, rendement 0,96⁴ = 85 %.

Le [verrou de batterie](batterie-nickel-fer.md) remet l'aiguille sur « plein ». Le compteur suppose que toute caisse enfichée est chargée. Une batterie à moitié chargée affiche plein : on paie 2 th, et le cadran ment avec l'autorité d'un instrument plombé.

### Aiguille du ressort

L'arbre du barillet tourne au remontage, le tambour à la détente : seul leur écart mesure la réserve. Le [différentiel de réserve](../regulateur/barillet-et-remontage.md) fait cette soustraction : 6 tours d'écart pour 30 h (K-E13) donnent 3 tours de porte-satellites, et un pignon de 12 sur une roue de 48 (module 0,3, entraxe 0,3 × 60 / 2 = 9 mm) les ramène à 270° d'aiguille. La clé de 9 mm (K-E14) fait remonter l'aiguille à vue.

### Délestage

| Charge restante | Énergie | Ce qui s'éteint |
|---|---|---|
| Au-dessus de 25 % | plus de 75 Wh | rien |
| 25 % | 75 Wh | la lampe de l'œil passe à mi-feu |
| 10 % | 30 Wh | les moteurs des doigts ; la main reste comme elle est |
| 5 % | 15 Wh | mâchoire et cou ; le 0417 ne parle plus et regarde droit devant |
| 0 | 0 | tous les moteurs : paralysé, le ressort seul pense |

Seuils locaux, gravés sur le tambour par la Fonderie.

## 4. Pièces

### AUT-NRJ-CADR-01 Plaque de poitrine

| Champ | Valeur |
|---|---|
| Fonction | Porter les trois cadrans, visibles de face |
| Matière | Laiton 70/30 de 2 mm, vis fendues, joint de toile d'amiante goudronnée |
| Cotes (mm) | 140 × 120 ; quatre vis Ø 4 (local) |
| Liaison | Sur la face avant de la [cage](../ossature/cage-et-berceau-dorsal.md), charnière à gauche |
| Mouvement | S'ouvre comme un volet pour le contrôle |
| Usure visible | Bas poli par le frottement des charges, matricule et « Propriété de la Fonderie » (R-S02) |
| Son | Sonne clair au choc |
| Défaillance | Charnière forcée : la plaque pend, trois aiguilles regardent le sol |

### AUT-NRJ-CADR-02 Manomètre

| Champ | Valeur |
|---|---|
| Fonction | Montrer la pression de cuve, 0 à 20 bar absolus, rouge au-delà de 16 (K-C07) |
| Matière | Tube courbe de laiton, secteur denté, pignon, cadran émaillé, verre bombé |
| Cotes (mm) | Cadran Ø 70 ; aiguille 30 ; secteur et pignon module 0,3 ; capillaire Ø 4 (local) |
| Liaison | Capillaire de cuivre venant du fond haut de la cuve, vanne d'isolement |
| Mouvement | Balaie 270° ; tremble à chaque bouffée |
| Usure visible | Repères à l'émail ajoutés à 9 et 4, verre étoilé |
| Son | Inaudible, sauf le spiral qui vibre quand la soupape lève |
| Défaillance | Capillaire rompu : aiguille à zéro, jet fin sous le col |

### AUT-NRJ-CADR-03 Compteur à mercure

| Champ | Valeur |
|---|---|
| Fonction | Compter les ampères-heures sortis et rentrés |
| Matière | Disque de cuivre, mercure sous verre, deux aimants, roues de laiton |
| Cotes (mm) | Disque Ø 40 ; cadran Ø 36 ; came de rappel symétrique et marteau (local) |
| Liaison | En série sur le câble positif ; tige de rappel venant du verrou |
| Mouvement | Disque lent visible par un regard, aiguille imperceptible, saut au rappel |
| Usure visible | Verre embué de gris, mercure terne |
| Son | Un « tac » du marteau à chaque échange |
| Défaillance | Mercure perdu après une chute : aiguille figée sur la dernière valeur, rassurante |

### AUT-NRJ-CADR-04 Aiguille de remontage

| Champ | Valeur |
|---|---|
| Fonction | Montrer les heures de ressort, 0 à 30 |
| Matière | Arbre d'acier, palier de bronze, aiguille bleuie |
| Cotes (mm) | Course 270° ; cadran Ø 36 |
| Liaison | Arbre fin depuis la roue de 48 du différentiel du [barillet](../regulateur/barillet-et-remontage.md) |
| Mouvement | Descend lentement, remonte par petits bonds avec la marche (K-E14) |
| Usure visible | Secteur sous 5 h peint en noir |
| Son | Muette ; la crécelle de la clé l'accompagne |
| Défaillance | Goupille du différentiel perdue : l'aiguille reste sur « plein » et le ressort s'arrête par surprise |

Son zéro est la mort.

### AUT-NRJ-CADR-05 Volet de mode

| Champ | Valeur |
|---|---|
| Fonction | Annoncer plein, tiède ou froid à ceux qui sont trop loin pour lire une aiguille |
| Matière | Tambour d'émail à trois bandes : ambre, laiton terni, bleu-gris (R-V02) |
| Cotes (mm) | Fenêtre 60 × 16 ; tambour Ø 24 (local) |
| Liaison | Petit piston à ressort branché sur le capillaire |
| Mouvement | Saute d'une bande à 9 bar puis à 4 bar |
| Usure visible | Bande ambre écaillée aux bords |
| Son | Déclic mou |
| Défaillance | Resté sur ambre : on lui confie une charge qu'il lâchera |

### AUT-NRJ-CADR-06 Levier d'économie

| Champ | Valeur |
|---|---|
| Fonction | Seul choix laissé à l'Ouvré : retarer le détendeur à 5 bar |
| Matière | Levier de fer, poignée de laiton, câble d'acier, secteur à deux crans |
| Cotes (mm) | Levier 80 ; course 40° (local) |
| Liaison | Sur le flanc droit, à portée de main, câble vers la vis du [détendeur](accumulateur-vapeur.md) |
| Mouvement | Deux positions franches |
| Usure visible | Poignée usée, encoche limée pour le bloquer entre deux crans |
| Son | Deux claquements différents, à l'aller et au retour |
| Défaillance | Câble rompu : le ressort revient en plein, réserve brûlée sans le vouloir |

### AUT-NRJ-CADR-07 Clapet de froid

| Champ | Valeur |
|---|---|
| Fonction | Fermer la vapeur sous 4 bar, rouvrir à 6 |
| Matière | Corps de bronze, clapet à bascule, ressort d'acier |
| Cotes (mm) | Passage Ø 12 ; bascule 5 (local) |
| Liaison | En amont du détendeur |
| Mouvement | Tout ou rien |
| Usure visible | Tige carrée de secours aux angles mâchés |
| Son | Un coup lourd, puis le silence des pompes : le 0417 s'arrête au milieu de son geste |
| Défaillance | Collé ouvert : la cuve se vide entière et le gel vient des heures plus tôt |

### AUT-NRJ-CADR-08 Tambour de délestage

| Champ | Valeur |
|---|---|
| Fonction | Couper les circuits dans l'ordre du tableau |
| Matière | Tambour de laiton à plots, quatre lames de bronze phosphoreux, isolants de porcelaine |
| Cotes (mm) | Ø 30 × 50 ; levée 2 ; quatre contacts (local) |
| Liaison | Sur l'axe de l'aiguille de courant, à travers un levier à ressort qui soulage le compteur |
| Mouvement | Un cran à chaque seuil, armé par le [barillet](../regulateur/barillet-et-remontage.md) |
| Usure visible | Plots piqués, un pont de fil de cuivre posé en fraude |
| Son | Claquement, suivi de la partie qui s'éteint |
| Défaillance | Lame cassée : la main meurt à pleine batterie |

## 5. Montage dans l'ordre

1. Éprouver le manomètre contre un témoin, puis le visser à la plaque.
2. Remplir le compteur de mercure, poser le couvercle, monter la tige du verrou.
3. Raccorder l'arbre du différentiel à ressort détendu, aiguille calée sur zéro.
4. Poser volet, levier, clapet et tambour ; vérifier les bascules à la pompe d'épreuve.
5. Fermer la plaque et plomber.

## 6. Pannes et réparation de fortune

- **Manomètre aveugle.** Pincer le capillaire, compter les gestes : 80 pleins d'une traite après une injection, 166 avec des repos.
- **Compteur mort.** Tenir le compte à la craie depuis l'échange : une heure vaut un cinquième de caisse.
- **Clapet collé fermé.** Le basculer à la clé par la tige carrée.
- **Délestage intempestif.** Ponter la lame d'un fil, jusqu'au prochain contrôle.

## 7. Pour la 3D

- Générateurs : engrenages module 0,3, vis, cadrans à graduations paramétriques (R-P04).
- Niveau de détail : graduations et plombs lisibles à 10 cm ; volet lisible à 10 m comme point ambre ou bleu-gris.
- Animation : quatre paramètres (pression, ampères-heures, tours, mode) pilotent aiguilles, volet, tambour et état des moteurs. Aiguille de vapeur 270°, tremblement 2° à la cadence des pompes.

## 8. Un détail qui raconte

Au bord du manomètre, un minuscule trait d'émail rouge marque 6 bar : le point où le clapet de froid rouvre, que la Fonderie n'indique pas. Le 0417 l'a peint après un quart entier perdu sur une injection trop courte, qui l'avait laissé à 5,8 bar, facturé 1 th et incapable de remuer un membre.
