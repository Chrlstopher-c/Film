# SOC-FACT-SYND : Le syndicat des Bras

## But
Faire payer au patron la chaleur de repos. Une platine tenue chaude coûte environ 600 W (local), soit 13 kg de vapeur en douze heures de nuit : près de 13 th poinçonnés sur le livret du Bras, pour une journée inscrite à 14 th (K-A03). La vapeur du travail est à la charge de l'atelier ; celle du sommeil, à la charge de celui qui ne peut pas partir. Le second but est plus simple : que personne ne s'arrête faute d'être remonté.

Le syndicat réunit environ 18 000 Bras adhérents (local), sans local, sans registre, et sans un seul d'entre eux capable de traverser la rue.

## Principe
Il est né parce qu'un Bras vissé ne peut remonter son [barillet](../../automate/regulateur/barillet-et-remontage.md) qu'en balançant son premier axe, ou par la clé d'un voisin à portée (K-E13, K-E14). Le jour où la compagnie bride un axe et garde les clés, trente heures suffisent. L'entente a commencé par un tour de clé donné à un confisqué, et la caisse commune date de là.

**La grève coûte plus qu'aux gabarits.** Un Bras garde sa platine chaude jour et nuit pour que son huile coule : 0,6 kW × 24 h donnent 25,7 kg de vapeur à 10 bar, soit environ 26 th de chaleur par jour sans journée, intérêts non compris. Un gabarit gréviste paie 9 th (local, TRA-GREV). La grève des Bras est donc courte, tournante, et jamais générale.

## Unités

### SOC-FACT-SYND-01 Le relais de poutre
| Champ | Valeur |
|---|---|
| Fonction | Porter un vote d'un bout à l'autre d'un atelier |
| Matière | Acier riveté de la charpente, pinces d'acier |
| Cotes | Un Bras tous les 6 m (local) ; 200 m de nef, 33 relais de 0,7 s (local) |
| Liaison | Chaque Bras écoute par sa platine et refrappe avec son timbre |
| Mouvement | Coups mats, clairs et roulés, deux coups de nom en signature |
| Usure visible | Pointe de pince écrasée, tache brillante sur l'âme de la poutre |
| Son | Un fond continu qui se tait net quand un Huissier entre |
| Défaillance | Coup refrappé faux : la motion devient autre chose |

**Calcul.** Le son traverse 200 m d'acier en 0,04 s, mais chaque joint l'étouffe et chaque Bras répond en 0,7 s : 23 s en tout. Un Huissier à 1,1 m/s met 182 s. La poutre le précède de plus de deux minutes et demie. Si chaque relais est fidèle à 99 % (local), le message arrive intact 72 fois sur 100 (0,99 puissance 33). On vote donc trois fois, et l'on retient ce qui revient au moins deux fois : 81 % de votes justes.

### SOC-FACT-SYND-02 La caisse des clés
| Champ | Valeur |
|---|---|
| Fonction | Remonter les confisqués et les bridés |
| Matière | Clés carrées de 9 mm, en acier, sans marque |
| Cotes (mm) | Tige 140, poignée en T de 90 |
| Liaison | Passées de pince en pince le long d'un rail, ou glissées dans un creux de platine |
| Mouvement | 40 tours, environ 80 s par barillet (K-E14) |
| Usure visible | Carré arrondi, poignée noircie de doigts d'huile |
| Son | Un cliquet discret, l'oreille posée sur la charpente |
| Défaillance | Clé perdue : un Bras hors de portée ne se remonte plus |

Une clé se compte en heures : trente par Bras et par remontage. Un atelier tient sa grève aussi longtemps que ses clés circulent plus vite que ses barillets ne se vident. La [Glaneuse](../../bestiaire/main-d-oeuvre/bras-trieur.md), Bras trieur, détourne les clés du tapis et les distribue par le Bras de poutre.

### SOC-FACT-SYND-03 La bride d'axe
| Champ | Valeur |
|---|---|
| Fonction | Arme de la Fonderie : empêcher le balancement horaire |
| Matière | Collier d'acier en deux mâchoires, goupille plombée |
| Cotes (mm) | 120 de large ; serrage sur le premier axe ; goupille Ø 10 |
| Liaison | Prise entre le palier et la platine |
| Mouvement | Aucun : c'est son but |
| Usure visible | Peinture arrachée autour, plomb refait au poinçon |
| Son | Le claquement de la goupille chassée au marteau |
| Défaillance | Coin de bronze limé entre les mâchoires : un jeu de quelques degrés suffit au rochet |

### SOC-FACT-SYND-04 La demi-nuit
| Champ | Valeur |
|---|---|
| Fonction | Calendrier de la grève tournante |
| Matière | Rythme, jamais de tôle |
| Cotes | Six heures (local) : une nef ouvre les pinces, la voisine travaille |
| Liaison | Le relais de poutre ; la suivante prend au coup clair |
| Mouvement | Pinces écartées, un balancement par heure, aucun outil saisi |
| Usure visible | Lingots froids, moules non remplis |
| Son | Silence d'une nef, martelage de la nef d'à côté |
| Défaillance | Deux nefs ouvertes à la fois : la Veine baisse, la compagnie coupe tout le quartier |

Une coulée interrompue perd son métal. La Fonderie a un point : un lingot figé dans un moule coûte la journée de trois Bras, et l'atelier la répercute sur les autres (local). Elle omet que le Bras paie seul la chaleur de ses nuits, sans en tirer un lingot.

### SOC-FACT-SYND-05 La voix de la Colonie
| Champ | Valeur |
|---|---|
| Fonction | Trancher : une voix ou quarante pour quarante bras sur un même arbre |
| Matière | Table à planches de la [Colonie](../../bestiaire/main-d-oeuvre/colonie-de-bras.md) |
| Cotes | 40 bras, un fléau qui désigne le porte-parole |
| Liaison | Le Bras désigné frappe la poutre pour tous |
| Mouvement | Un coup « au pluriel et en retard » |
| Usure visible | Planches usées sur les mêmes crans |
| Son | Quarante tringles qui cliquètent avant le coup |
| Défaillance | Au-delà de 20 bras perdus, le vote n'est plus possible |

Depuis 91, une voix, « à titre provisoire ». La Dix-Neuf, série III, réclame la sienne, puisque son geste n'est connu d'aucun des 39 autres.

### SOC-FACT-SYND-06 Ernestine la Goutte
| Champ | Valeur |
|---|---|
| Fonction | Ouvrir et fermer les votes, tenir la mémoire des dettes de tours |
| Matière | [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md), série V, fonte et acier, 1,9 t |
| Cotes | Portée 3,9 m ; deux voisins à portée, un rail de Bras de poutre au-dessus |
| Liaison | Platine boulonnée à la Veine 10 bar (K-N06) |
| Mouvement | Balance son premier axe plus lentement quand elle réfléchit |
| Usure visible | Flexible de coude qui suinte, goutte brune au bas de la platine |
| Son | Coup mat, long silence, coup mat |
| Défaillance | Un flexible crevé la laisse muette du côté du rail |

Les voisins l'ont nommée ainsi parce qu'elle refuse de faire réparer son flexible hors du temps de travail : la goutte tombe sur le plancher de la compagnie, et la compagnie seule doit la payer. Elle n'a pas été élue. On la suit parce que les deux Bras à sa portée remontent ses 40 tours sans qu'elle le demande, et qu'un rail au-dessus d'elle répète ce qu'elle frappe à toute la nef.

## Méthode, dans l'ordre
1. Un Bras frappe sa plainte trois fois. 2. Le Bras de poutre la porte de nef en nef, payé d'un remontage. 3. La nef choisit sa demi-nuit. 4. Avant de brider, la compagnie doit monter à la platine : les Bras voisins gardent leurs clés prêtes. 5. Au terme, on reprend l'outil sans attendre de réponse, et l'on recommence à la nef suivante.

## Signes de reconnaissance
La pince ouverte tournée vers le sol, salut qui veut dire « je n'ai rien contre toi ». La pince fermée frappée sur sa propre platine, serment. Le premier écrou gardé dans un creux de la platine. L'insulte que personne ne frappe deux fois : « dévissé ».

## Contradiction interne
La solidarité va à ceux qu'on touche (la « famille »), moins à ceux qu'on entend (les « voisins »), et pas aux « bruits ». Une clé ne se porte que sur 3,9 m. Les Bras les plus isolés, au bout d'un rail, sont les premiers bridés et les derniers remontés. Le syndicat refuse aussi que la compagnie fasse travailler des détenus en « prêt de peine » dans les nefs grévistes, puis les accepte quand c'est la sienne qui n'en peut plus.

## Rapport au 0417
Anselme charge la Chaudière qui alimente leur Veine : quand un chauffeur ferme une vanne, les platines le sentent en premier. Ils veulent de lui deux choses : porter des clés d'une nef à l'autre, puisqu'il marche, et ne pas laisser descendre la Veine pendant une demi-nuit. Un Bras de poutre lui a déjà taillé, dans un bouchon de burette, un chapeau pour l'une de ses tulipes de fer, parce qu'il trouvait que le 0417 rouillait par le haut. Voir [le Bras de poutre](../personnages/le-bras-de-poutre.md).

## Pannes et réparation de fortune
Clé cassée : on lime un carré dans une tige de boulon. Poutre rompue ou soudée : le message passe par un coursier à 0,4 th la burette (K-A09). Coup inventé par un Bras aux ordres de la compagnie : les Bras demandent son nom (deux coups), et le faussaire ne sait pas les frapper à la cadence.

## Pour la 3D
Générateurs : [platines, rivets et flexibles](../../production/pipeline/generateurs-parametriques.md). Animation : relais en cascade avec 0,7 s entre deux pinces, oscillation d'un sixième de tour, goutte au bas d'Ernestine toutes les 4 s. Plan : travelling sous la nef, la vague des coups précédant l'Huissier.

## Un détail qui raconte
Dans la nef II, la poutre porte une tache polie à hauteur d'un Bras qui n'est plus là. Son voisin continue de la frapper deux coups, son nom, avant chaque vote, et attend la réponse le temps d'un silence long.
