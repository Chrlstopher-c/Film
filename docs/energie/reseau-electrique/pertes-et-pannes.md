# ENE-ELEC-PAN Pertes et pannes

Sous-système : [réseau électrique](README.md). Constantes : K-N07, K-N09, K-P05, K-G02, K-M01, K-M02. Règles : R-M01, R-M02, R-M04, R-M09, R-F03, R-V04.

## Fonction

Savoir où part le courant qui n'arrive pas, trouver le défaut sans éventrer toute la rue, et limiter ce qu'il détruit. Les pertes en chaleur sont calculées et admises. Les fuites par la terre rongent le fer des autres services, et personne ne veut les payer.

Cinq questions (R-M01). Source : le défaut lui-même, alimenté par la salle. Transformation : courant en chaleur, en métal dissous, en flamme. Mouvement : aiguilles de pont, curseurs, plaques de regard qui sautent. Rejet : fumée, gaz, rouille. Entretien : le chercheur de terre, le tableautier, les poseurs.

## Principe et calcul

**Le charbon jusqu'à la batterie.** Un kWh électrique demande 10 kg de vapeur (K-N09). Avec une chaudière à 83 % ([bilan](../chaudiere-mere/README.md)), 14 % de chaleur convertie en courant, 98 % qui survivent aux barres et 59 % que la caisse rend (300 Wh pour 510 livrés au poste, K-P05), une batterie restitue 6 à 7 centièmes de la chaleur du charbon.

**Électrolyse.** Faraday : m = I × t × M / (z × F). Un ampère qui quitte un tuyau de fer pendant une année de 400 jours (K-G02) emporte 1 × 34 560 000 × 55,85 / (2 × 96 485) = 10 kg de fer. Une fuite de 5 A, invisible au tableau sur 4 350 A, dissout 50 kg par an, concentrés là où le courant ressort.

## Pièces

### ENE-ELEC-PAN-01 Lampes jumelles de terre

| Champ | Valeur |
|---|---|
| Fonction | Montrer qu'une des deux barres touche la terre |
| Matière | Deux lampes à filament identiques, douilles de porcelaine, plaque de cuivre enterrée |
| Cotes (mm) | Entraxe 300 sur le tableau ; prise de terre 1 000 × 500 |
| Liaison | En série entre les deux barres, leur milieu relié à la terre |
| Mouvement | Aucun |
| Usure visible | Suie du doigt sur le verre : on les essuie pour mieux comparer |
| Son | Aucun |
| Défaillance | Une ampoule vieillie brille moins que l'autre et fait chercher un défaut qui n'existe pas |

Saines, elles reçoivent chacune 57 V et rougeoient à peine. Si la barre positive touche la terre, l'une s'éteint et l'autre blanchit. La salle entière les regarde sans le vouloir.

### ENE-ELEC-PAN-02 Pont de recherche à fil

| Champ | Valeur |
|---|---|
| Fonction | Mesurer à quelle distance se trouve le défaut |
| Matière | Fil de maillechort tendu sur règle d'ardoise graduée, curseur de laiton, galvanomètre à aiguille suspendue, caisse de piles |
| Cotes (mm) | Règle 1 000 ; curseur fin réglé par crémaillère et pignon de 16 dents, module 0,5, d = 8 |
| Liaison | Aux deux barres d'un départ, réunies au bout |
| Mouvement | On glisse le curseur jusqu'à l'aiguille au zéro |
| Usure visible | Fil brillant au milieu, traits de craie des anciennes recherches sur l'ardoise |
| Son | Petit choc de l'aiguille contre sa butée |
| Défaillance | Contact sale : la mesure dérive de dix mètres, on creuse à côté |

La boucle vaut deux fois le départ. Curseur à 0,36 sur un départ de 250 m : le défaut est à 0,36 × 500 = 180 m de la salle. Le chercheur de terre porte la règle sur son dos comme une traverse, arpente 180 m à pas comptés et plante son pic. Les voisins sortent voir : une tranchée devant une porte coupe le courant pour une nuit.

### ENE-ELEC-PAN-03 Fusible et boîte à sable

| Champ | Valeur |
|---|---|
| Fonction | Fondre avant le câble |
| Matière | Fil de plomb ou lame d'étain, porte-fusible de porcelaine, sable sec, fenêtre de mica |
| Cotes (mm) | Poste : fil de 1,3 pour 16 A ; départ : lame d'étain de section équivalente à un fil de 13 pour 600 A (local) |
| Liaison | Vissé entre deux bornes, sous couvercle |
| Mouvement | Fond et se coupe en deux |
| Usure visible | Mica noirci, sable vitrifié en petit tube |
| Son | Coup sec |
| Défaillance | Remplacé par un fil de cuivre : tient tout, jusqu'à ce que le tube à bitume prenne feu |

Les fils de rechange sont comptés et poinçonnés. Un fusible de cuivre découvert vaut une inscription au livret, et la cherche se fait à la couleur du métal.

### ENE-ELEC-PAN-04 Drain de courant vagabond

| Champ | Valeur |
|---|---|
| Fonction | Ramener à la barre négative le courant passé dans les tuyaux |
| Matière | Collier de cuivre à boulons, câble sous plomb, clapet à contacts de charbon à ressort |
| Cotes (mm) | Collier pour Veine Ø 300 (local), câble 95 mm², ampèremètre Ø 80 |
| Liaison | Serré sur la Veine à 100 m autour de la salle |
| Mouvement | Le clapet à électro-aimant s'ouvre si le courant s'inverse |
| Usure visible | Tuyau piqué de cratères ronds à la sortie, sel vert autour du collier |
| Son | Petit claquement quand le clapet s'inverse |
| Défaillance | Collier oxydé : la fuite reprend par le point le plus faible, et la Veine perce |

La Veine qui nourrit la salle est la plus proche de ses barres, donc la première atteinte. Le [vannier](../reseau-vapeur/vannes.md) réclame le remplacement aux dynamos ; la salle répond que ses lampes jumelles sont égales, ce qui est vrai : deux fuites opposées se compensent à l'œil. La Fonderie possède les deux services ; tant qu'ils ne sont pas d'accord, elle ferme la Veine et le quartier gèle.

### ENE-ELEC-PAN-05 Plaque de regard soufflante

| Champ | Valeur |
|---|---|
| Fonction | Fermer une boîte et, au pire, la laisser exploser vers le haut |
| Matière | Fonte striée, quatre vis de cisaillement en plomb, joint de toile d'amiante goudronnée, évent grillagé |
| Cotes (mm) | 600 × 600 × 25 ; évent Ø 100 |
| Liaison | Sur cadre scellé dans le pavé |
| Mouvement | Saute de ses vis sous la pression |
| Usure visible | Coins tordus, plaques dépareillées dans la même rue |
| Son | Coup de mortier, puis tintement long |
| Défaillance | Vis d'acier à la place du plomb : la boîte crève par le côté, sous le mur voisin |

Le gaz des conduites d'éclairage et la distillation du bitume surchauffé s'accumulent dans les boîtes. Une étincelle de la jonction voisine suffit. D'où l'évent et le plomb : la plaque doit partir avant la maçonnerie. Les passants longent les murs les jours de dégel, et personne ne s'attarde sur un regard qui fume (R-V04).

### ENE-ELEC-PAN-06 Perche de secours et tapis émaillé

| Champ | Valeur |
|---|---|
| Fonction | Décoller un Ouvré d'une barre sous tension |
| Matière | Perche d'acier à crochet, manchon de porcelaine empilée sur âme, tapis de briques émaillées |
| Cotes (mm) | Perche 1 800 ; 40 bagues de 45 |
| Liaison | Accrochée près de chaque tableau, à hauteur de main |
| Mouvement | Crochet passé sous un bras, tiré d'un coup |
| Usure visible | Bagues fêlées remplacées par des bagues d'une autre teinte |
| Son | Grincement des bagues, puis le choc du corps sur le tapis |
| Défaillance | Bague manquante : la perche conduit, le secoureur reste collé à son tour |

Le courant continu soude. Un gabarit dont la main touche une barre et le pied la terre ne la lâche pas : ses moteurs fins brûlent (R-M06), sa batterie (K-E10) chauffe, l'odeur d'émail arrive avant la fumée.

## Montage dans l'ordre

1. Poser prise de terre et lampes jumelles avant la première mise sous tension.
2. Fusibles sur chaque départ et chaque branchement.
3. Colliers et drains sur les conduites à moins de 100 m.
4. Boîtes : évents libres, vis de plomb neuves.
5. Perche, tapis et cercle démagnétiseur en place avant d'ouvrir la salle ([dynamos](dynamos-de-district.md)).

## Pannes et réparation de fortune

- **Défaut franc.** Couper le départ, chercher au pont, ouvrir une seule boîte, ponter en volant.
- **Veine percée.** Manchon boulonné, joint d'amiante, puis drain neuf ([purges et dilatation](../reseau-vapeur/purges-fuites-et-dilatation.md)).
- **Surcharge générale.** Ouvrir les lampes dans l'ordre de [délestage](eclairage-public.md), lever les balais du groupe fumant.

## Pour la 3D

- Générateurs : vis de plomb, plaques, colliers (R-P04).
- Niveau de détail : graduations et traits de craie à 10 cm ; cratères d'électrolyse sur tuyau en gros plan.
- Animation : plaque qui part à la verticale, tourne une fois et retombe ; lampes jumelles en opposition lente.

## Un détail qui raconte

Rue des Trois-Purges (local), une Veine a été remplacée quatre fois en six ans au même endroit, sous la porte d'un atelier. Le chercheur de terre n'y a jamais trouvé de fuite. L'atelier a un tour électrique branché sur un seul fil ; le second, pour économiser le cuivre, revient par le tuyau. Le chercheur vient de jour, atelier arrêté.
