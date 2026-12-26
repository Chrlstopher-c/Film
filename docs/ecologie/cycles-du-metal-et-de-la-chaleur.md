# ECL-CYC : Cycles du métal et de la chaleur

Domaine : [Écologie mécanique](README.md). Rien ne se crée : le métal change de propriétaire, la chaleur descend d'un cran et finit au ciel.

## Principe et cause

Le métal se conserve mais se disperse. La chaleur se conserve aussi, mais chaque usage la rend plus tiède, donc moins utile. La première cause est physique : un frottement arrache des grains, une paroi chaude rayonne. La seconde est comptable : ramasser coûte, et l'on ne ramasse que ce qui paie. La Fonderie récupère les corps entiers parce que refondre demande bien moins de houille que tirer le métal du minerai ([métallurgie](../techniques/metallurgie.md)) : fondre une tonne d'acier demande au moins 1,4 GJ, 4 à 5 en comptant les pertes du four (local), contre près de 30 pour une tonne de fonte neuve au coke. Elle ne ramasse pas les grains.

## Comment ça marche

```mermaid
flowchart LR
    MIN["Minerai et ferraille de guerre"] --> COUL["Coulée"]
    COUL --> CORPS["Corps : environ 200 000 t"]
    CORPS -->|"refonte"| COUL
    CORPS -->|"usure et chutes"| SOL["Limaille au sol"]
    SOL -->|"balayeurs"| COUL
    SOL -->|"menuaille et nicheurs"| MAR["Marché noir"]
    MAR --> CORPS
    SOL -->|"caniveaux, Traînée, Grise"| PERDU["Perdu"]
    CH["Chaudière-mère"] -->|"vapeur"| USA["Corps et ateliers"]
    USA --> RUE["Chaleur des rues"]
    RUE --> CIEL["Ciel"]
```

## Éléments nommés

### ECL-CYC-01 Le stock debout
1,4 million d'Ouvrés à 145 kg en moyenne (local, gabarit commun, K-C01) font environ 203 000 t de métal qui marche, sans compter les colosses et les bâtis. C'est la plus grande mine du Bassin, et la seule que la Fonderie possède en entier.

### ECL-CYC-02 La part qui tombe
Usure : environ 700 kg par jour, plus 2,3 t de chutes d'atelier, pour 3 t de limaille au sol ([chaîne de la menuaille](../bestiaire/menuaille/chaine-alimentaire.md), local). Les balayeurs en prennent 70 %, la menuaille 15 %, et 15 % part aux caniveaux et à la Traînée, soit environ 180 t par an de métal dispersé pour toujours : le poids de 1 200 gabarits.

### ECL-CYC-03 Le fer du ciel
La grenaille venue de [Limaille](../cosmos/limaille.md) tombe à moins de 5 kg par an sur toute la ville. Les enfants de moule la récoltent au peigne aimanté et la vendent en fiole. Elle ne compense rien : moins d'une partie sur trente mille de la perte annuelle.

### ECL-CYC-04 La mine de guerre
La [Grande Casse](../nations/grande-casse.md) en retire environ 230 000 t par an. Le stock se vide dans onze ans. Une fois épuisé, la faune lourde du Seuil n'aura plus de pièces et le Bassin plus de ferraille à bon marché.

### ECL-CYC-05 La cascade des chaleurs
La vapeur à 16 bar (K-N01) fait tourner les dynamos, injecte les accumulateurs et chauffe l'industrie (K-N09). Ce qui en sort tiédit les murs, les alcôves, puis la neige. À elles seules, les pertes d'accumulateur des 700 000 actifs font 98 MW (K-E08, K-N08), davantage que la puissance électrique des postes (86 MW, K-P07). Les rats boivent au bout des arbres, les phalènes au souffle des grilles : la menuaille mange la dernière marche.

### ECL-CYC-06 La couronne de gel
Sur 1 800 t de vapeur par heure, 45 % reviennent en condensats (K-N04). Le reste s'échappe en purges, fuites et échappements, et 990 m³ d'eau neuve sortent chaque heure de la Grise. En condensant dehors, cette vapeur perdue rend encore environ 600 MW de chaleur (local) puis retombe en givre. La couronne blanche autour de la ville est l'eau que personne n'a récupérée.

### ECL-CYC-07 La sortie au ciel
Tout finit rayonné. La ville ajoute 64 W par m² aux 107 qu'Enclume absorbe en moyenne ([Enclume](../cosmos/enclume-la-planete.md)). Hors de la Cuvette, cela ne se sent plus. Le climat mondial ne bouge pas ; celui de Hautfourneau est fabriqué.

## La contradiction

La Fonderie peint sur ses bacs de refonte : « CHAQUE PIÈCE REVIENT. LA VÔTRE AUSSI. » L'affiche omet que 15 % de la limaille quittent la ville pour toujours. Elle dit vrai pour les corps, et c'est le scandale : un Ouvré mort rentre au moule avec ses cames effacées, alors que la suie qu'il a produite reste sur la neige. La compagnie facture l'usure des pièces au livret, y compris les grains que ses propres balayeurs ramassent puis refondent : le même gramme lui est payé deux fois. Elle a un point : sans ses balayeurs, les paliers des Bras grippent en une saison.

## Vu depuis Hautfourneau

Le cycle du métal se lit au matin : les balayeurs vident leurs bennes dans les trémies, les nicheurs pèsent au fléau sous les brides, une petite coulée racle un grain resté dans une fente. Celui de la chaleur se lit à la neige : grise en ville, craquante sur la couronne, blanche à une journée de marche. Au marché, le kilo de laiton trié vaut 2 th (local), à peu près le prix d'une nuit d'alcôve (K-A09).

## À l'image

1. Un grain de laiton suivi en un seul travelling : arraché d'un coude, roulé dans la rigole, pris par un rat, embouti dans un nid, vendu, riveté sur un genou.
2. La benne du balayeur et la balance du nicheur dans le même cadre, à trois mètres l'une de l'autre, chacun surveillant l'autre.
3. Vue depuis une passerelle à l'aube : la neige fond au centre, gèle en anneau, et les filets de vapeur des purges retombent en poudre sur les Dormeuses.
