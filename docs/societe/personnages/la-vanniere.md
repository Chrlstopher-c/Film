# SOC-PERSO-VANN : La Vannière, Hermance Dessous

Sous-système : [Personnages principaux](README.md). Famille : rampants. Métier : [Vannier](../../bestiaire/ordre-et-police/vannier.md) du bas de ville. Constantes : K-B05, K-E10, K-E13, K-M01, K-M02, K-M04, K-N06, K-E09, K-V04. Règles : R-A02, R-B03, R-B05, R-M02, R-M05, R-F06.

## 2. Fonction

Elle coupe la vapeur des Cendres et d'une part des Presses sans jamais les voir. Depuis 92, le volant de rue tourne seul : personne n'est à la jante, et les habitants savent qu'elle est dessous. Dans le film, c'est elle qui ferme, à F8 J19, le tronçon du poste où la [petite coulée](la-petite-coulee.md) se chauffe.

## 3. Principe et calculs

**La cause.** Au treizième jour de la grève de 91, une Vannière a regardé les fenêtres des Cendres et n'a pas tourné ([Mathurine](le-postier.md)). Le service du Réseau a réglé ce problème-là : il a fait prolonger les axes de volant par un renvoi d'angle jusqu'à la galerie, et a commandé à la coulée de 92 un corps qui ne voit que la galerie.

**Le renvoi.** Deux roues coniques de 24 dents, module 4, au primitif 96 mm : le volant de rue et le carré de galerie font le même tour, en sens opposés (R-M02, R-M03). Le volant reste là, avec ses trois serrures.

**La manœuvre.** Vanne de quartier de 250 sur la Veine (K-N06) : 56 N·m, 36 tours, 72 s à un demi-tour par seconde, cadence imposée à tout Vannier. Puissance utile : 56 × 3,14 = **176 W**. Moteur à courant continu (rendement 0,65, local), trois étages droits à 0,96 (K-M04) : 12/48 au module 1 (a = 30), 12/48 au module 2 (a = 60), 12/36 au module 2 (a = 48), soit un rapport de 48 (K-M01, K-M02), moteur à 1 440 tours par minute : **306 W** électriques, 12,7 A sous 24 V, soit 6,1 Wh par fermeture. Une caisse (K-E10) en ferait 49 ; elle en use surtout à ramper : 20 W, 15 h.

**La réaction.** Le carré pousse en retour de 56 N·m. Ses deux colliers serrent la conduite de Ø 273 (local) à 4 kN chacun, frottement 0,3 : 0,3 × 4 000 × 0,137 = 164 N·m par collier. Un seul suffirait ; elle serre les deux.

## 4. Unités P4

### SOC-PERSO-VANN-01 Identité

| Champ | Valeur |
|---|---|
| Matricule | VIII-0716 (local), coulée en 92, premier corps de ce gabarit |
| Nom d'atelier | Hermance |
| Surnom | « Dessous » : à la question où elle est, les Cendres ne répondent rien d'autre |
| Dette | Carrosserie spéciale, 6 800 th à la coulée (local), plus élevée qu'un gabarit de la même série |
| Effectif | Seule de son espèce ; deux autres commandées, non livrées |

### SOC-PERSO-VANN-02 Silhouette et mécanique

| Champ | Valeur |
|---|---|
| Fonction | Ramper sur une conduite, s'y caler, présenter une douille à un carré au-dessus d'elle |
| Matière | Deux colliers d'acier, poutre de tube riveté, cotte de mailles goudronnée aux jointures |
| Cotes | 2,6 m de long, 0,45 m de large, 95 kg (K-B05) ; douille carrée de 32 ; col relevable de 700 |
| Liaison | Colliers à vis sans fin irréversible, comme ceux du [réparateur de fuites](../../bestiaire/rampants/reparateur-de-fuites.md) |
| Mouvement | Arpente, un collier serré pendant que l'autre avance, 40 mm/s |
| Usure visible | Arrête des colliers polie, cotte brûlée en rond où elle reste couchée |
| Son | Vis de collier qui grincent, puis le silence avant les trois coups |
| Défaillance | Douille usée : elle tourne à vide, le volant de rue ne bouge pas et elle croit avoir fermé |

En ombre : un long corps plat sous une voûte, deux bagues, et un col qui se dresse à angle droit, sans tête au bout, avec une douille carrée. L'œil, une simple lentille de lampe, est logé entre les colliers et regarde le long du tuyau, jamais vers le haut.

### SOC-PERSO-VANN-03 Canaux d'expression

| Canal | Peur | Joie | Fatigue |
|---|---|---|---|
| Coups de marteau sous la conduite | Deux, puis rien | Trois pleins et réguliers | Espacés, le dernier faible |
| Vitesse du volant de rue | S'arrête au tiers, reprend | Un tour et demi par élan, butée nette | Grince, avance par crans |
| Lueur dans le soupirail du trottoir | Éteinte, lampe coiffée | Passe et repasse sous la grille | Reste fixe sous une dalle |
| Palette de purge du col | Claque | Battement lent | Pend ouverte |

Elle parle peu et seulement en rythmes : elle n'a pas d'anches. Les passants de l'Étage de Cendre lisent la palette et la grille ; les riverains savent que trois coups en bas sont suivis de 72 secondes, et remplissent leurs seaux pendant ce temps.

### SOC-PERSO-VANN-04 Objet fétiche et secret : l'éclat de miroir

| Champ | Valeur |
|---|---|
| Fonction | Voir les fenêtres qu'elle éteint |
| Matière | Éclat de glace étamée, serti dans une bague de cuivre |
| Cotes (mm) | 40 × 30 ; tige d'acier de 1 100 |
| Liaison | Glissé par l'évent d'une purge morte qui débouche au ras du trottoir |
| Mouvement | Tourné du bout de la douille, un huitième de tour à la fois |
| Usure | Étain piqué au bord, une goutte sèche au milieu |
| Défaillance | À la réouverture, les condensats du by-pass remontent l'évent et couvrent la glace de buée |

Elle l'a taillé elle-même dans le miroir d'un réverbère cassé. La compagnie l'a coulée pour qu'elle ne voie rien ; elle voit, et personne ne le sait. À cause de la buée, elle n'a jamais vu une fenêtre se rallumer : seulement une à une virer au bleu, pendant 72 secondes, puis plus rien. Elle compte les vitres, et le compte est gravé sur la face intérieure d'un collier, en traits de cinq.

### SOC-PERSO-VANN-05 Le binôme

Depuis le procès de 91, les Vanniers coupent à deux pour qu'aucun ne soit seul à refuser. Au-dessus, Gervaise Cent-Clés ([Vannier](../../bestiaire/ordre-et-police/vannier.md)) ouvre le cadenas et frappe un coup sur la tige ; en bas, Hermance répond trois et tourne. Gervaise s'en va sans regarder le volant : la règle demande qu'on lance la coupure, pas qu'on la suive. Les deux coupeuses ne se sont jamais vues de face. Hermance connaît Gervaise au carillon qui s'éloigne ; Gervaise connaît Hermance à la vitesse de la jante. Quand Gervaise porte la tournée d'un autre, un coup plus lourd descend, et Hermance attend qu'il se répète.

### SOC-PERSO-VANN-06 La relation à Anselme

| Moment | Ce qu'elle perçoit |
|---|---|
| Depuis 93 | Une pompe qui bat « clac, clac-clac » passe au-dessus de sa galerie vers le poste des Cendres |
| F8 J19, heure de coupure | Elle frappe trois coups sous le poste et ferme pour six heures |
| 2 h du matin | Le même battement, pressé, sur 1,1 km ; dans le miroir, un boiteux seul qui colle son flanc gauche contre une petite coulée |
| Depuis | Elle note son heure de passage, sans s'en servir |

Elle ne peut pas rouvrir plus tôt : la vanne n'obéit qu'au plan, et rouvrir prend 45 minutes de purge. Elle n'a jamais pensé à le faire ; elle a commencé à compter les fenêtres deux fois.

## 5. Montage dans l'ordre

1. Couler les deux colliers et la poutre ; poser les vis sans fin.
2. Monter moteur, trois étages, douille et col.
3. Sceller le renvoi d'angle sous le volant, carré vers le bas.
4. Descendre le corps par la trappe de la chambre : il n'en remonte que démonté.
5. Essai à blanc : un tour de douille, un tour de volant.

## 6. Pannes et réparation de fortune

Douille foirée : une cale de tôle entre pan et carré. Collier grippé par la suie : elle dégrippe en laissant pendre la purge chaude sur la vis. Batterie vide en galerie : une fermeture de 6 Wh manque à l'heure affichée, la plaque de veille reste vraie, la vapeur non ; un [coursier](../../bestiaire/gabarits/coursiers.md) lui apporte une caisse sur le dos. Elle meurt froide là où la dernière caisse l'a laissée, sous une voûte, les colliers serrés (K-E09, K-V04).

## 7. Pour la 3D

Générateurs : colliers, rivets, roues coniques. Animation : arpentage en cycle de 4 s, col qui se dresse en 1,5 s, douille à 180° par seconde. Jamais de vue d'ensemble d'elle au complet avant le miroir : on montre le volant qui tourne seul, la lueur dans le soupirail, puis, une seule fois, la douille.

## 8. Un détail qui raconte

Au-dessus du renvoi, la rue a peint sur le volant une flèche et le mot « fermé », pour que les nouveaux venus sachent dans quel sens il part. Sous la voûte, à l'endroit correspondant, une autre flèche est gravée à l'envers : elle pointe vers le haut, du côté du miroir.
