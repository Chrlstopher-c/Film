# VIL-ARCHI-FAC : Façades modulaires

Sous-système : [architecture](README.md). Constantes : K-B02, K-B04, K-N06, K-V04, K-A01, K-M05, K-M06, K-N07. Règles : R-M01, R-M08, R-M09, R-V03, R-D01.

## Fonction

La façade retient la chaleur, laisse passer des corps de tailles très différentes et exhibe ses conduites. Les modules suivent la trame de 30 cm et les accroches du [README](README.md).

Cinq questions (R-M01). Source : la chaleur des logis et du Capillaire (K-N06). Transformation : retenue par le calorifuge, perte par les portes. Mouvement : vantaux, contrepoids, volets. Rejet : chaleur fuyant par les joints, condensats. Entretien : concierge, réparateur de fuites, locataire.

## Principe et calcul

**Le mur.** Parement de tôle, 60 mm de laine de laitier, brique de 220. Coefficient U = 0,56 W/m²·K (local), contre 2,25 sans laine. Pour un module de 240 × 360 et 24 K d'écart (15 °C dedans, local ; −9 dehors) : 117 W, soit 4,7 kg de vapeur condensée par jour, contre 18,9 kg pour la brique nue. C'est à peu près la ration d'une alcôve (0,2 kg/h, [veines](../../energie/reseau-vapeur/veines-et-capillaires.md)) : un mur dont on a volé la laine perd autant que quatre alcôves.

**La porte coûte.** Chaque ouverture renouvelle environ 1 m d'air devant la baie (local). Q = ρ V c ΔT avec ρ = 1,3 kg/m³ et c = 1,005 kJ/kg·K ; la vapeur de Capillaire cède 2 133 kJ/kg.

| Classe | Passage libre (cm) | Pour qui | Vapeur par ouverture | Vantail (local) |
|---|---|---|---|---|
| P1 | 30 × 30 | menuaille, petits rampants | 1,3 g | 8 kg |
| P2 | 80 × 140 | petits corps, coulées, demi-corps | 17 g | 51 kg |
| P3 | 100 × 220 | gabarits courants | 32 g | 80 kg |
| P4 | 160 × 320 | porteurs chargés, Vannier | 75 g | 184 kg |
| P5 | 320 × 420 | rouleurs, tramways, convois | 198 g | 437 kg |

Une porte P3 à 600 passages par jour perd 19 kg de vapeur, au therme le kilogramme (K-A01). D'où la coutume des Arcades : deux portes et un sas entre elles, et l'on attend que la première se soit refermée. D'où aussi la petite porte dans la grande : on n'ouvre la P4 que pour ce qui l'exige. Le sas divise la perte par trois environ (local).

## Pièces

### VIL-ARCHI-FAC-01 Porte P1, trappe à clapet

| Champ | Valeur |
|---|---|
| Fonction | Passage des rats, scarabées et petits rampants |
| Matière | Cadre de laiton, clapet de tôle, contrepoids de plomb |
| Cotes (mm) | Passage 300 × 300 ; cadre 360 × 360 ; dans demi-travée de 600 |
| Liaison | Dans le soubassement, quatre vis à tête fendue (K-M05) |
| Mouvement | Bascule de 70°, retombe en 0,4 s |
| Usure visible | Bas du clapet poli, traces de pattes en éventail |
| Son | « Clic-clac » sec, très fréquent la nuit |
| Défaillance | Grain de cendre : clapet ouvert, filet d'air froid au ras du sol |

### VIL-ARCHI-FAC-02 Porte P2, basse à vantail

| Champ | Valeur |
|---|---|
| Fonction | Petits corps et pièces de rechange |
| Matière | Double tôle sur cadre de fer, âme de laine, butoirs de bronze |
| Cotes (mm) | 800 × 1 400 ; module 1 200 ; seuil 40 |
| Liaison | Deux gonds à grain de bronze sur jambages |
| Mouvement | Pivot 95°, ferme-porte à ressort plat |
| Usure visible | Linteau sali par les grands qui se baissent |
| Son | Deux coups : le ressort puis le loquet |
| Défaillance | Ressort rompu : la porte bat au vent |

### VIL-ARCHI-FAC-03 Porte P3, courante

| Champ | Valeur |
|---|---|
| Fonction | Entrée des logis et ateliers |
| Matière | Cadre de fer noirci, tôle emboutie, joint d'amiante graphitée |
| Cotes (mm) | 1 000 × 2 200 ; module 1 500, linteau à 2 600 |
| Liaison | Crapaudine au sol, collier haut : compatible avec le battant du [Concierge](../../bestiaire/fixes/portes-et-concierges.md) |
| Mouvement | 105°, fermeture par contrepoids dans le jambage |
| Usure visible | Trois plaques de poussée à trois hauteurs ; chez les veilleurs (2,35 m), linteau lustré où ils se courbent |
| Son | Choc creux long, puis le poids qui remonte |
| Défaillance | Câble du contrepoids effiloché : porte lourde, on la cale avec une gueuse |

Le matricule de la porte est riveté en Grille à huit sur le jambage droit, rivets Ø 6, lisible au doigt.

### VIL-ARCHI-FAC-04 Porte P4, à bât

| Champ | Valeur |
|---|---|
| Fonction | Porteurs chargés et corps larges |
| Matière | Deux vantaux de tôle nervurée, portillon P3 dans l'un |
| Cotes (mm) | 1 600 × 3 200 ; module 2 400 ; portillon 1 000 × 2 200 |
| Liaison | Gonds à billes à trois par vantail, barre de fermeture intérieure |
| Mouvement | Portillon courant ; vantaux ouverts au crochet, 3 s |
| Usure visible | Angles hauts rabotés par les charges trop larges |
| Son | Grondement de tôle, claque de la barre |
| Défaillance | Vantail affaissé : arc brillant gravé au sol |

### VIL-ARCHI-FAC-05 Porte P5, charretière à rideau

| Champ | Valeur |
|---|---|
| Fonction | Dépôts de tramways et entrées de convois |
| Matière | Lames de tôle articulées, tambour sous linteau, treuil à vis sans fin |
| Cotes (mm) | 3 200 × 4 200 ; module 4 800 sur deux niveaux ; lames de 150 |
| Liaison | Glissières de fer, contrepoids en gaine le long des poteaux voisins |
| Mouvement | Montée à 0,2 m/s, 21 s ; une moitié reste baissée l'hiver |
| Usure visible | Lames pliées à hauteur de tampon, repeintes en rouge |
| Son | Cliquet continu et fracas des lames |
| Défaillance | Lame sortie de glissière : rideau de travers, un tramway attend dans la rue |

La vis sans fin (rendement 45 %, K-M04) tient le rideau sans frein : lâcher la manivelle ne le fait pas tomber.

### VIL-ARCHI-FAC-06 Mur plein calorifugé

| Champ | Valeur |
|---|---|
| Fonction | Fermer une travée sans ouverture |
| Matière | Brique, laine de laitier, parement de tôle à joints couverts |
| Cotes (mm) | 2 400 × 3 600 × 300 ; 6 panneaux de 1 200 × 1 200 |
| Liaison | Couvre-joints vissés têtes carrées, démontables un par un |
| Mouvement | Dilatation de 1,3 par panneau |
| Usure visible | Panneau refait d'une autre teinte, rouille sous les vis |
| Son | Tic de la tôle au lever |
| Défaillance | Panneau décollé : la laine pend et l'alcôve derrière refroidit |

### VIL-ARCHI-FAC-07 Fenêtre à volet de fonte

| Champ | Valeur |
|---|---|
| Fonction | Laisser voir, puis fermer la nuit |
| Matière | Double vitrage de verre soufflé épais, volet de tôle doublé de mailles |
| Cotes (mm) | 600 × 900 ; lame d'air 20 ; volet 650 × 950 |
| Liaison | Cadre de laiton vissé, deux pentures |
| Mouvement | Volet rabattu à la nuit par une tringle depuis l'intérieur |
| Usure visible | Vitre ternie de l'intérieur, essuyée en demi-lune |
| Son | Claquement du volet au couvre-chaud |
| Défaillance | Vitre fêlée colmatée au mastic de bitume |

### VIL-ARCHI-FAC-08 Corniche porte-conduites

| Champ | Valeur |
|---|---|
| Fonction | Porter Capillaire, câble et gaine, avec accès |
| Matière | Fer profilé, colliers, isolateurs de porcelaine, robinet et purge |
| Cotes (mm) | Saillie 250 à z = 3 200 ; Capillaire Ø 40 ; colliers tous les 1 200 |
| Liaison | Vis carrées dans la tête de mur ; une lyre tous les 25 m |
| Mouvement | La lyre s'ouvre de quelques millimètres ; la purge crache par bouffées |
| Usure visible | Glaçons sous la purge, calorifuge recousu, vert-de-gris |
| Son | Coups de bélier le matin |
| Défaillance | Collier cassé : la conduite plie, se fend et fait un panache (R-V04) |

Chaque module a sa vanne d'isolement et sa purge (R-M08) : on coupe une alcôve sans couper la rue.

## Montage dans l'ordre

1. Dresser les poteaux et poutres ([structures](structures-et-passerelles.md)).
2. Monter la brique entre poteaux, réserver les baies aux cotes de classe.
3. Poser la corniche, raccorder les conduites aux accroches, essayer à 4 bar.
4. Garnir la laine, visser les parements, poser portes et fenêtres.
5. Poser matricules et plaques, purger, ouvrir la vanne.

## Pannes et réparation de fortune

- **Porte forcée.** Barre transversale dans deux crochets de fortune.
- **Joint brûlé.** Tresse d'amiante récupérée d'une vanne, bourrée au tournevis.
- **Vitre brisée.** Disque de tôle rivé, avec un trou pour l'œil.
- **Corniche qui fuit.** Collier à deux mâchoires et bande de toile goudronnée, qu'un [réparateur](../../bestiaire/rampants/reparateur-de-fuites.md) remplace plus tard.

## Pour la 3D

- `demarrer(nom, 'batiment')` ; `boite`, `plaque` pour les tôles percées, `conduite` avec `coude`, `bride`, `robinet`, `rivets_ligne`, `balayage` pour la corniche (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Matières : brique, tole, fonte, fer_noir, verre, vitre_sale, cuivre.
- Détail : à 10 m, baies de cinq tailles et corniche ; à 1 m, gonds, joints, colliers ; à 10 cm, rivets, matricule, traces de poussée. Moins de 3 000 triangles par module en mode jeu (local).
- Variantes : S, U, R, N ; une porte remplacée sur sept, d'une classe parfois murée en P2 dans une ancienne P3.
- Animation : P1 70° en 0,4 s ; P3 105° avec rebond ; P5 à 0,2 m/s ; contrepoids visible par une fente.
- Accroches : `porte` avec classe, `poignee`, `raccord`, `panneau`.

## Un détail qui raconte

Dans l'impasse des Ferrailles, une porte P4 est murée jusqu'à mi-hauteur et n'a plus qu'une P2. Son propriétaire a calculé qu'aucun porteur ne venait depuis deux ans. Le porteur qui logeait là passait de côté, le bât démonté, et y rentrait encore la cinquaine dernière.
