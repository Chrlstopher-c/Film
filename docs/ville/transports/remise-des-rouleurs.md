# VIL-TRANS-REM La remise des rouleurs

Sous-système : [transports](README.md). Constantes : K-N06, K-M01 à K-M06, K-E09, K-A01, K-A03, K-V04. Règles : R-M01, R-M02, R-M04, R-M09, R-M10.

## 1. Fonction

C'est le logis des [rouleurs](../../bestiaire/rouleurs/README.md) sans compagnie, rue du Puisard. Dehors, à −9 °C (K-V04), la bonbonne d'un fiacre gèle avant le matin. Il faut donc un toit tiède, et le sol du quartier est pris : on les pend. Huit berceaux tournent sur deux chaînes, dans l'épaisseur de la façade, au-dessus d'une seule place au sol. [Fiacres](../../bestiaire/rouleurs/fiacres-a-ressort.md) et [triporteurs](../../bestiaire/rouleurs/triporteur.md) y dorment, roues pendantes. La [colmateuse](../../bestiaire/rouleurs/colmateuse.md), foyer allumé, reste sur le pavé : elle doit sortir en 10 s. Elle y prend sa houille, au détail, et son eau à la bâche du toit.

La plaque dit : « ROULEUR : 4 TH LA NUIT, CALES COMPRISES. »

## 2. Principe et calcul

**La noria.** Roues à empreintes de 36 dents au pas de 244, soit 2 800 de diamètre (K-M02). Entraxe de 54 maillons, 13,18 m. Chaque chaîne compte 144 maillons, 35,1 m, et les huit berceaux sont accrochés tous les 18 maillons, soit 4,39 m. Un tour en 160 s : 0,22 m/s, une nouvelle place au sol toutes les 20 s, 1,5 tr/min aux roues. L'axe bas est à 4,1 m ; le plancher du berceau passe du pavé à 16 m, et les roues hautes logent sous le lanterneau.

**Ce qu'il faut pousser.** Les deux brins s'équilibrent ; reste la différence. Au pire, trois fiacres de 520 kg montent face à trois berceaux vides : 1,56 t, 15,3 kN, 3,4 kW à la chaîne. La vis sans fin n'en rend que 45 % (K-M04) et les chaînes 90 % (local) : 8,3 kW à la machine. Elle en donne 8,4 à 60 tr/min.

**La vis tient toute seule.** Vapeur coupée, la noria chargée ne redescend pas : la vis à un filet ne se laisse pas entraîner par la roue (R-M04).

**La chaleur.** La Veine entre à gauche (K-N06), monte d'un palier à l'autre et chauffe huit plaques à ailettes d'environ 1 kW (local). Les 8 kW condensent 14 kg de vapeur à l'heure, 100 kg pour les sept heures de la nuit, de 22 h à 5 h. La compagnie y brûle une quinzaine de kilos de houille, 3 th, et encaisse 32 th pour huit berceaux (local). Elle ne chauffe que ce qu'il faut pour que les piquages ne gèlent pas.

**Le compte.** Une nuit coûte 4 th inscrits, près de sept [courses](../../bestiaire/rouleurs/fiacres-a-ressort.md) de fiacre. Celui qui ne paie pas dort le long d'une Veine et joue sa bonbonne. Le remiseur touche 14 th (K-A03), couche dans la soute de la machine et reste débiteur comme ses dormeurs. La Fonderie possède les murs, les chaînes et les cales.

**Cinq questions (R-M01).** Source : vapeur de Veine à 10 bar, courant 110 V pour les ventilateurs. Transformation : cylindre, balancier, volant, vis, chaînes. Mouvement : berceaux, porte, palan. Rejet : échappement au toit, condensats rendus au réseau, fumée de la colmateuse. Entretien : le remiseur, chaînes graissées chaque soir, maillons jaugés chaque fournée, grille de la colmateuse, tresses de la porteuse.

## 3. Pièces

### VIL-TRANS-REM-01 Berceau

| Champ | Valeur |
|---|---|
| Fonction | Porter un rouleur, roues calées |
| Matière | Plancher de tôle striée à deux ornières, flasques de fer plat, quatre cales à vis |
| Cotes (mm) | 2 000 de large, 4 600 de profondeur ; 2 700 de l'axe au plancher ; environ 300 kg |
| Liaison | Pendu à l'avant et à l'arrière à un axe de chaque chaîne : il reste horizontal au passage des roues |
| Mouvement | Monte d'un côté, descend de l'autre |
| Usure visible | Ornières polies, huile de dix rouleurs en flaque noire, numéro repeint sur l'ancien |
| Son | Grincement de l'axe, choc de la cale serrée |
| Défaillance | Cale oubliée : le fiacre roule dans le vide au passage d'en haut |

### VIL-TRANS-REM-02 Chaînes et roues à empreintes

| Champ | Valeur |
|---|---|
| Fonction | Porter les huit berceaux en boucle |
| Matière | Maillons et axes d'acier, roues de fonte, vis de tension |
| Cotes (mm) | Pas 244, plat de 80 × 16 ; roues Ø 2 800, 36 empreintes ; arbre bas Ø 160 |
| Liaison | Une chaîne devant, une derrière. En bas, un arbre traversant lie les deux roues, au-dessus des berceaux qui passent dessous ; en haut, chaque roue tourne sur son moyeu, sans rien entre elles |
| Mouvement | 0,22 m/s, dans un sens ou dans l'autre |
| Usure visible | Maillons allongés, empreintes crochues, graisse noire en stalactites |
| Son | Un coup sourd à chaque maillon qui entre dans la roue |
| Défaillance | Une chaîne saute d'une dent : les berceaux penchent et la noria se bloque sur sa goupille |

Un berceau se présente toutes les 20 s. La coulisse de la machine renverse la marche : aucun rouleur n'attend plus de 80 s.

### VIL-TRANS-REM-03 Machine à balancier

| Champ | Valeur |
|---|---|
| Fonction | Mener la noria |
| Matière | Cylindre de fonte, balancier d'acier riveté sur colonne, bielle, volant à huit rayons |
| Cotes (mm) | Cylindre 220 × 550 ; balancier 3 200 ; volant Ø 2 600 |
| Liaison | Au rez, derrière une grille ; prise de Veine à vanne d'isolement, soupape, manomètre, purge au caniveau (R-M10) |
| Mouvement | 60 tr/min au volant, deux coups par tour, renversement par coulisse |
| Usure visible | Tige brillante, peinture verte écaillée, tôle de garde bosselée à hauteur de genou |
| Son | Soupir, choc, soupir ; le volant ronfle encore après l'arrêt |
| Défaillance | Segment cassé : la machine souffle et la noria chargée ne monte plus |

### VIL-TRANS-REM-04 Vis et roue 1:40

| Champ | Valeur |
|---|---|
| Fonction | Ramener 60 tr/min à 1,5 et retenir la charge |
| Matière | Vis d'acier à un filet, roue à couronne de bronze, carter d'huile |
| Cotes (mm) | Roue z 40, module 20, Ø 800 ; vis Ø 200 ; entraxe 500 |
| Liaison | La vis reçoit le mouvement du volant par chaîne 1:1 ; la roue est clavetée sur un arbre qui monte aux roues basses par une seconde chaîne 1:1 |
| Mouvement | Quarante tours de vis pour un tour de roue |
| Usure visible | Bronze creusé, limaille dorée au fond du carter |
| Son | Gémissement continu |
| Défaillance | Carter à sec : la couronne chauffe et grippe, la noria s'arrête avec sa charge en l'air |

### VIL-TRANS-REM-05 Palier chauffé

| Champ | Valeur |
|---|---|
| Fonction | Tenir les bonbonnes au-dessus du gel |
| Matière | Colonne montante d'acier, plaques à ailettes, purgeurs à flotteur, garde-corps de fer |
| Cotes (mm) | Colonne Ø 60 ; plaques de 1 500 × 600, une tous les 2 m de haut |
| Liaison | Prises sur la colonne, chacune avec son robinet ; dernier palier raccordé à l'échappement du toit |
| Mouvement | Flotteurs qui lâchent l'eau par à-coups |
| Usure visible | Ailettes tordues, chandelles de glace sous les purgeurs, traces de dos sur la plaque du rez |
| Son | Coups de bélier à la mise en chauffe |
| Défaillance | Purgeur bloqué : la plaque se remplit d'eau froide, le berceau voisin gèle |

### VIL-TRANS-REM-06 Ossature, porte et toit

| Champ | Valeur |
|---|---|
| Fonction | Porter la noria chargée et abriter |
| Matière | Poteaux de fonte jusqu'au pavé, croix de contreventement, remplissages de brique et de tôle de wagon |
| Cotes (mm) | Façade de 19 400 sur 19 400 de fond, baie de la noria 7 000 × 16 000 ; hauteur 21 600 ; [porte P5](../architecture/facades-modulaires.md) de 3 200 × 4 200, praticable sur 9 m |
| Liaison | Paliers des roues hautes sur une poutre double ; sur le toit, lanterneau, cheminée cerclée, bâche à eau, palan, deux ventilateurs à 110 V |
| Mouvement | Rideau de la porte, ventilateurs, palan |
| Usure visible | Suie au-dessus de la baie, brique rejointoyée au minium, tôle à l'ancien matricule d'un wagon |
| Son | Vibration des croix quand la noria repart |
| Défaillance | Croix dévissée : la façade vrille d'un doigt et les berceaux frottent au passage |

Sur le flanc gauche, vu des Chandeliers, une coursive et un râtelier où pendent les roues de rechange, par taille.

## 4. Montage, dans l'ordre

1. Sceller les poteaux et les croix, poser la poutre des roues hautes.
2. Monter la machine et la vis, aligner les deux arbres.
3. Poser les roues, engager les chaînes, tendre par les vis du haut.
4. Accrocher les berceaux par paires opposées, pour ne jamais charger un seul brin.
5. Raccorder la Veine, les paliers, l'échappement et les retours.
6. Faire un tour à vide, puis un tour avec trois berceaux lestés d'un même côté.

## 5. Pannes et réparation de fortune

- **Veine coupée.** La noria reste où elle est. Les rouleurs du haut y passent la journée ; on leur monte une braise par le palan.
- **Maillon fendu.** Deux plats boulonnés par-dessus, et le berceau voisin reste vide jusqu'à la pièce neuve.
- **Noria calée en charge.** Le remiseur et deux porteurs tournent le volant à la main, roue après roue.
- **Gel d'un palier.** Le fiacre descend au rez et dort contre la colmateuse, à 1 th de plus (local).

## 6. Ce qu'on voit et entend

Une façade ouverte où montent et descendent des roues qui ne touchent rien. Le matin les berceaux se vident, à 22 h ils se remplissent : la rue y lit l'heure. Au rez, derrière la grille, le balancier salue lentement et le volant passe devant la lampe. Des panaches courts au toit, un choc de maillon, des condensats qui tombent d'un étage à l'autre.

## 7. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : chaîne, roues à empreintes, rivets, croix, briques (R-P04). 120 000 triangles au plus.
- Cycles : repos (purges, ventilateurs) ; travail (noria d'une place en 20 s, balancier, volant à la vitesse calculée) ; ouvre (rideau de la porte).
- Ancres : poste metier='remiseur', file, une accroche par berceau ; porte ouverte, sol praticable sur 9 m.
- Plan idéal : depuis le fond de la halle, à contre-jour, un fiacre endormi passe devant la baie et la rue apparaît entre ses roues.

## 8. Un détail qui raconte

Le septième berceau ne porte pas de numéro repeint mais une entaille par nuit impayée. Le remiseur les compte à la place du livret, et il en oublie une de temps en temps, pour le fiacre qui ramène un veilleur à perte.
