# ENE-FLUX-SUIE Métiers de la suie

Sous-système : [charbon, eau et cendres](README.md). Constantes : K-A03, K-A07, K-A09, K-N06, K-T01, K-T02, K-V02, K-V05, K-M01, K-M02. Règles : R-S01, R-S04, R-M01, R-M05, R-M09, R-V03, R-F02.

## 1. Fonction

Décoller la suie de tout ce qui doit échanger de la chaleur ou laisser passer la lumière (tubes, conduits, carapaces, vitres), la ramasser, la peser et la revendre.

## 2. Principe et calcul

La suie est du carbone non brûlé, léger, gras, mauvais conducteur. Sur un tube, elle prend le charbon deux fois : il faut en brûler plus, et la croûte peut s'enflammer. Sur un masque de chauffeur, elle fait passer la tête de 40 à 60 °C (K-T01) en cinq minutes devant une porte ouverte ([chauffeurs](../../bestiaire/gabarits/chauffeurs-et-soutiers.md)). Celui qui nettoie vend donc de la chaleur à l'un et de l'esprit à l'autre.

**Gisement des conduits.** 20 000 conduits de foyers (local), ramonés tous les 40 jours : 500 par nuit. Un conduit de 440 mm sur 30 m offre 41 m² ; 3 mm de dépôt à 250 kg/m³ (local) font **31 kg**. La ville ramasse 15,5 t par nuit.

**Prix.** 0,05 th le kilo sec (local), soit 1,55 th par conduit. Le [Ramoneur annelé](../../bestiaire/rampants/ramoneur-annele.md) n'en touche rien : la suie appartient au ramasseur qui l'attend en bas. Huit conduits par nuit font 12,4 th en jetons, moins la location des sacs, 1 th (local). C'est sous la journée de 14 th (K-A03), mais compté en jetons qu'aucun livret ne voit.

| Métier | Il nettoie | Qui paie | Débouché |
|---|---|---|---|
| Lanceur | tubes de chaudière | la compagnie | trémies à cendre |
| Ramasseur | pied des conduits | le peseur | noir |
| Décrasseur de rue | carapaces et masques | le client | rien, la suie tombe |
| Cuiseur de noir | rien : il transforme | les émailleurs | pigment, charbons d'arc |
| Racleur de verrière | vitres | les actionnaires | rien, elle tombe plus bas |

## 3. Pièces

### ENE-FLUX-SUIE-01 La lance à décrasser

| Champ | Valeur |
|---|---|
| Fonction | Souffler la suie des faisceaux, feu allumé |
| Matière | Tube d'acier à buses, joint tournant à presse-étoupe, poignées gainées de tresse d'amiante |
| Cotes (mm) | Ø 48 × 4 000 ; six buses de 8 en hélice |
| Liaison | Raccord à vis sur un piquage de Veine à 10 bar (K-N06), vanne d'isolement |
| Mouvement | Poussée et tournée à deux bras, un aller-retour par rangée de tubes |
| Usure visible | Buses évasées, tube cintré qu'on redresse à l'enclume |
| Son | Hurlement qui monte quand la buse passe entre deux tubes |
| Défaillance | Condensat dans la lance : le premier jet est de l'eau et fend un tube chaud |

On purge donc la lance hors du foyer avant de l'entrer (R-M10). Aux visites, les lanceurs montent aussi à tour de rôle dans les carneaux des [cheminées](../../energie/chaudiere-mere/cheminees-et-tirage.md), peu de temps à chaque fois.

### ENE-FLUX-SUIE-02 Le sac de pied

| Champ | Valeur |
|---|---|
| Fonction | Recevoir ce qui tombe du conduit sans noircir l'alcôve |
| Matière | Toile d'amiante goudronnée, col à cerclage de fer, trappe de tôle |
| Cotes (mm) | Ø 500 × 900, 0,18 m³, soit 44 kg |
| Liaison | Cerclé sous la trappe de suie par deux crochets |
| Mouvement | Se gonfle par à-coups au rythme des anneaux qui montent |
| Usure visible | Coutures repiquées au fil de fer, noir luisant aux poignées |
| Son | Chute sourde, puis le cerclage qui tinte sur ses crochets |
| Défaillance | Sac troué : la suie fine gagne la pièce, et l'habitant réclame un décrassage à 0,2 th (local) |

Un sac mouillé pèse plus et ne vaut rien : le peseur en frotte une pincée sur sa plaque chaude.

### ENE-FLUX-SUIE-03 La romaine du peseur

| Champ | Valeur |
|---|---|
| Fonction | Peser le sac et fixer le paiement |
| Matière | Fléau d'acier gradué, poids curseur de fonte, couteaux trempés, crochet |
| Cotes (mm) | Fléau de 900 ; petit bras 80 ; curseur de 5 kg |
| Liaison | Suspendue à une potence sur le chariot du peseur |
| Mouvement | Le curseur glisse jusqu'au niveau ; un cran par kilo |
| Usure visible | Crans les plus usés entre 28 et 34, poids d'un conduit ordinaire |
| Son | Glissement, petit choc du fléau |
| Défaillance | Curseur alourdi d'une coulée de plomb : un sac de 31 kg en marque 29, au détriment du porteur |

Avec 80 mm d'un côté, le curseur de 5 kg équilibre 31 kg à 496 mm de l'autre, fléau équilibré à vide. La Fonderie plombe les curseurs une fois l'an ; le plomb se refond sur un réchaud.

### ENE-FLUX-SUIE-04 Le tour à décrasser

| Champ | Valeur |
|---|---|
| Fonction | Brosser les ailettes, les masques et les hublots des passants |
| Matière | Brosse de fils de laiton, pierre de polissage, pédale, volant de fonte |
| Cotes (mm) | Brosse Ø 160 ; volant Ø 500 ; roue z 60 sur pignon z 15, module 2, entraxe 75 (K-M02) |
| Liaison | Monté sur un chariot à deux roues, flexible à âme d'acier jusqu'à la brosse |
| Mouvement | 60 tours/min à la pédale, 240 à la brosse |
| Usure visible | Fils couchés dans un sens, tache brune sur la dalle où le chariot stationne |
| Son | Ronron aigu qui grimpe, raclement quand il touche une arête |
| Défaillance | Flexible vrillé : la brosse s'arrête et le volant continue |

Il occupe les coins de rue près des [postes](../../energie/poste-de-recharge/README.md), pour les clients qui attendent quatre minutes dos tourné. Sa plaque dit : « 0,2 TH LE DOS. MASQUE COMPRIS. »

### ENE-FLUX-SUIE-05 La presse à charbons d'arc

| Champ | Valeur |
|---|---|
| Fonction | Faire des baguettes d'arc avec la suie et le brai |
| Matière | Cylindre de fonte chauffé, piston, filière de bronze, four à creusets |
| Cotes (mm) | Piston Ø 200 ; filière Ø 20 ; baguettes de 300 |
| Liaison | Piston poussé par un vérin d'huile à 80 bar au bâti (K-H01) |
| Mouvement | Extrusion lente ; la baguette est coupée au fil tendu puis cuite trois jours (local) |
| Usure visible | Filière ovalisée, murs vernis de goudron |
| Son | Soupir du vérin, claquement du fil |
| Défaillance | Grain de mâchefer dans la pâte : la filière se raye, les baguettes cassent à l'arc |

Le vérin pousse 251 kN (80 bar sur 314 cm²). Le reste du noir part aux émailleurs : les lettres noires des affiches viennent des cheminées de ceux qui les lisent. Le brai vient du [cuiseur](../../travail/cinquante-metiers.md) voisin.

### ENE-FLUX-SUIE-06 La nacelle à raclette

| Champ | Valeur |
|---|---|
| Fonction | Garder claires les vitres de la Verrière (120 à 180 m, K-V02) |
| Matière | Panier de fer, treuil à deux tambours, raclette à lame d'étain |
| Cotes (mm) | 1 500 × 700 ; câbles Ø 10 ; lame de 600 |
| Liaison | Chariot sur un rail de faîtage, griffe de sécurité sur un troisième câble |
| Mouvement | Descente par bandes de 600, un passage aller et retour |
| Usure visible | Lame ébréchée, coulures grises sur les vitres du dessous |
| Son | Crissement doux, cliquet du treuil |
| Défaillance | Câble gelé sur le tambour : la nacelle penche, le racleur attend la relève |

L'air de la Verrière porte à 2 km (K-V05) parce qu'on y essuie. L'eau de rinçage, chauffée, ruisselle noire sur les toits des Arcades (R-S04).

## 4. Montage

Le chariot du ramasseur se monte dans cet ordre : essieu, plancher de tôle, potence, romaine, ridelles, puis les sacs vides roulés sur le dessus. Il part avant le Ramoneur et pose son sac, trappe fermée. Il ne l'ouvre qu'aux trois coups de griffe frappés d'en haut.

## 5. Pannes et réparation de fortune

- **Feu de conduit** : fermer le registre d'air au pied, ne jamais jeter d'eau dans un conduit de tôle rouge, qui se déchire.
- **Suie dans un joint** : burette d'huile à 0,4 th (K-A09), rincer, essuyer à l'étoupe minérale.
- **Romaine faussée** : deux peseurs comparent leurs curseurs sur le même sac.
- **Ailettes de condenseur colmatées** : peigne de laiton à sec, jamais d'eau dure, qui laisse sa croûte sur la chaleur à évacuer.

## 6. Pour la 3D

- Générateurs : câbles, brosse à fils instanciés, sacs cerclés ; suie en masque d'occlusion, là où l'air stagne (R-V03).
- Détail : chariot et potence à 10 m ; romaine à 1 m ; crans usés et plomb à 10 cm.
- Animation : brosse à 4 tours par seconde, sac qui se gonfle, raclette laissant une bande claire.
- Plan idéal : d'en bas, une bande propre s'ouvre dans le vitrage et la lumière descend sur un seul visage de fonte.

## 7. Un détail qui raconte

Un capot noir de suie rayonne neuf fois plus qu'un capot poli, et l'[Œil de rue](../../bestiaire/ordre-et-police/oeil-de-rue.md) le voit d'autant mieux. Un insolvable qui veut traverser un carrefour se fait donc polir d'abord, à 0,2 th, et ressort brillant comme un affranchi. Les décrasseurs le savent. Celui qui travaille devant le poste de la rue des Trois-Purges (local) demande le double aux clients pressés et ne dit jamais pourquoi.
