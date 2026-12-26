# BES-RAMP-FOUI Fouisseur de cendre

Sous-système : [rampants](README.md). Constantes : K-B05, K-M01, K-M02, K-M04, K-N03, K-N07, K-E10. Règles : R-B03, R-B05, R-B08, R-M02, R-M08, R-M09, R-M10.

## 1. Nom, famille, code

Fouisseur de cendre, famille des rampants, code BES-RAMP-FOUI. Dans les galeries, on l'appelle « l'avaleur ». Matricule peint au minium sur les deux flancs, à demi effacé par l'abrasion.

## 2. Métier, et pourquoi cette forme

Il débouche les trémies et les galeries de cendre des [foyers](../../energie/chaudiere-mere/foyers-et-grilles.md) et des districts. La ville en produit 576 t par jour (K-N03) ; quand un conduit d'[évacuation](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) se bouche, la grille étouffe en une heure. Pelleter dans une galerie d'un mètre est impossible : il n'y a pas de place pour le geste. Le Fouisseur est donc un tube qui avance dans son propre bouchon. Il mange devant, la vis fait passer la cendre à travers lui, il la rejette derrière. Son corps est la galerie de transport (R-B03).

## 3. Silhouette

Un cylindre couché, bas, au front denté en couronne, sur deux chenilles larges. Une crête de boulons court sur le dos, deux lanternes à grille au front. Derrière, un clapet en volet et une queue épaisse de câble et de tuyau qui le suit dans la poussière.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 3,8 m de long, 0,9 m de large, 0,85 m de haut |
| Masse | 1,8 t |
| Puissance | 5,5 kW en travail, pointe 8 kW (K-B05) |
| Vitesse | 0,1 m/s ; en attaque de bouchon, 0,01 m/s |
| Débit | 9 kg/s, soit 33 t/h |
| Énergie | courant continu 110 V par câble traîné (K-N07), 16 mm², 100 m ; une caisse de secours (K-E10) pour reculer |
| Autonomie | illimitée tant que le câble tient ; environ 1 h de recul sur la caisse de secours |

**Calcul (R-B08).** Vis : section π/4 × (0,50² − 0,12²) = 0,185 m² ; pas 0,35 m ; 40 tr/min ; remplissage 0,3 (local) ; cendre à 700 kg/m³ (local). Débit 9,1 kg/s. Puissance de transport : Q × g × (λ L + H) = 9,1 × 9,81 × (4 × 3 + 1) = 1,16 kW, avec λ = 4 pour la cendre abrasive (local). Plus la fraise (1,5 kW) : 2,7 kW sur l'arbre, 3,9 kW électriques. Chenilles : 1,46 kW. Pompe d'eau et lanternes : 0,2 kW. Total 5,5 kW, soit 50 A. Le câble a 0,22 Ω aller-retour : il perd 11 V et 550 W, qui le chauffent. La borne de [district](../../energie/reseau-electrique/dynamos-de-district.md) le compte au compteur. La caisse de secours, en 24 V sur des moteurs bobinés pour 110 V, les fait ramper vers 0,015 m/s en tirant environ 13 A (local) : de quoi sortir, pas de quoi creuser.

Un seul avalerait le débit de cendre de toute la ville, 24 t/h (K-N03). Ils sont là pour les bouchons, pas pour le courant normal.

## 5. Anatomie

### BES-RAMP-FOUI-01 Tête fraiseuse

| Champ | Valeur |
|---|---|
| Fonction | Briser les mâchefers et la croûte |
| Matière | Couronne de fonte d'acier, dents d'acier au creuset rapportées |
| Cotes (mm) | Ø 860 ; 18 dents de 90 × 40 ; clavettes à cône (local) |
| Liaison | En bout d'arbre de vis, les dents tenues par goupille |
| Mouvement | Rotation avec la vis, 40 tr/min |
| Usure visible | Dents émoussées en dôme, une sur trois neuve et claire |
| Son | Grondement, puis claquements secs sur les blocs vitrifiés |
| Défaillance | Dent perdue : elle tourne dans la vis, sonne, finit par bloquer |

### BES-RAMP-FOUI-02 Vis transporteuse

| Champ | Valeur |
|---|---|
| Fonction | Traîner la cendre du front à la queue |
| Matière | Arbre creux d'acier, spires de tôle de 8 mm soudées, bord chargé en métal dur |
| Cotes (mm) | Ø 500, pas 350, arbre Ø 120, longueur 3 000 |
| Liaison | Palier avant à graisseur, palier arrière de bronze phosphoreux |
| Mouvement | 40 tr/min ; inversable pour se dégager |
| Usure visible | Bord des spires effilé comme un couteau, jeu visible |
| Son | Froissement continu de gravier |
| Défaillance | Spire déchirée : la cendre reflue dans le corps |

### BES-RAMP-FOUI-03 Réducteur et goupille de sûreté

| Champ | Valeur |
|---|---|
| Fonction | Démultiplier le moteur et casser avant la vis |
| Matière | Carter de fonte, pignons d'acier au creuset, goupille de laiton |
| Cotes (mm) | Étage 1 : z 12/90, module 2, entraxe 102 ; étage 2 : z 14/70, module 4, entraxe 168 ; goupille Ø 7 (K-M02) |
| Liaison | Moyeu de sortie tenu à l'arbre de vis par la seule goupille |
| Mouvement | 1 500 tr/min réduits 37,5 fois : 40 tr/min ; 635 N·m nominaux |
| Usure visible | Gouttes d'huile au joint, goupilles de rechange enfilées sur un fil au flanc |
| Son | Un coup de gong net quand la goupille cisaille, puis le moteur qui s'emballe |
| Défaillance | Goupille remplacée par un clou d'acier : c'est la denture qui casse |

La goupille cède à 1,5 fois le couple nominal : 950 N·m au rayon de 60 mm, soit 15,9 kN en double cisaillement. Avec 200 MPa (local) pour le laiton, il faut 7,1 mm de diamètre. Son porteur la remplace à la clé, à plat dos dans la poussière.

### BES-RAMP-FOUI-04 Trains de chenilles

| Champ | Valeur |
|---|---|
| Fonction | Porter et pousser sur un sol mou |
| Matière | Maillons de fonte d'acier, galets à paliers de bronze, barbotins |
| Cotes (mm) | 2 200 au contact × 250 de large par chenille ; barbotin Ø 250 |
| Liaison | Un moteur par côté : vis sans fin 1/40 (rendement 45 %, K-M04), puis z 12/59, module 4, entraxe 142 |
| Mouvement | 7,6 tr/min au barbotin, 0,1 m/s ; virage en freinant un côté |
| Usure visible | Patins polis, axes qui dépassent, cendre tassée dans les galets |
| Son | Claquement sourd de maillons sur la tôle des galeries |
| Défaillance | Chenille déjantée : il tourne en rond dans sa galerie |

Pression au sol : 1,8 t sur 1,1 m², soit 16 kPa, sous la portance d'un lit de cendre (local, 20 kPa). La vis sans fin irréversible le tient à l'arrêt dans une pente.

### BES-RAMP-FOUI-05 Carapace à double paroi

| Champ | Valeur |
|---|---|
| Fonction | Protéger l'esprit et les moteurs de la cendre brûlante |
| Matière | Deux tôles d'acier, lame d'eau, capot d'esprit en laiton |
| Cotes (mm) | Parois 4 et 2 ; lame 20 ; réservoir d'eau 40 L (local) |
| Liaison | Cerclages boulonnés ; trappes à vis carrées sur chaque organe (R-M08) |
| Mouvement | Fixe ; dilatations reprises par des trous oblongs |
| Usure visible | Peinture cloquée par la chaleur, coulées brunes aux purges |
| Son | Bouillonnement sourd dans la lame quand il entre dans la braise |
| Défaillance | Purge bouchée : la soupape crache et il recule à l'aveugle |

La lame porte une soupape et un manomètre (R-M10) et une purge au point bas.

### BES-RAMP-FOUI-06 Queue d'eau et de courant

| Champ | Valeur |
|---|---|
| Fonction | L'alimenter et noyer les braises |
| Matière | Câble double sous cotte de mailles, tuyau d'eau tressé d'acier, vanne d'isolement |
| Cotes (mm) | Câble 2 × 16 mm², 100 m ; tuyau Ø 40 intérieur (local) |
| Liaison | Raccords à vis à l'arrière, presse-étoupe sur la carapace |
| Mouvement | Traîné ; s'enroule sur un tambour tenu par un porteur |
| Usure visible | Cotte polie, épissures ligaturées, flaques noires |
| Son | Frottement de chaîne, sifflement quand l'eau touche la braise |
| Défaillance | Câble rompu sous un éboulement : il lui reste la caisse de secours |

### BES-RAMP-FOUI-07 Clapet et lanternes

| Champ | Valeur |
|---|---|
| Fonction | Rejeter la cendre, éclairer devant, faire signe |
| Matière | Volet de tôle à contrepoids, lanternes de verre sous grille |
| Cotes (mm) | Volet 480 × 420 ; contrepoids 8 kg ; deux lampes de 20 W |
| Liaison | Charnière au sommet de la sortie de vis ; grilles vissées au front |
| Mouvement | Battement à chaque bouffée de cendre ; il peut le claquer à volonté |
| Usure visible | Grilles tordues, verres voilés de suie |
| Son | « Vlan » régulier, sa voix |
| Défaillance | Charnière grippée : la vis force, la goupille saute |

## 6. Expression (R-B05)

Canaux : le **battement du clapet**, le **régime de la vis**, les deux **lanternes** qu'il éclipse, la posture qui s'affaisse sur une chenille.

- **Peur** : vis inversée à plein, il recule, lanternes éteintes.
- **Joie** : un bouchon tombe d'un bloc, il claque le clapet trois fois et laisse la vis tourner à vide.
- **Fatigue** : le câble tiédit, les lampes jaunissent, le clapet reste entrouvert.

## 7. Comportement, langage, vie sociale

Il travaille seul, avec un porteur de tambour qui marche à cinquante pas. Le porteur tire le câble d'un coup pour « viens », deux pour « stop ». Dans la cendre il trouve des écrous, des billes de roulement, des [rats de laiton](../menuaille/rats-de-laiton.md) éteints et, parfois, un Ouvré enfoui par les siens pour échapper à la refonte : les [insolvables](../../societe/factions/insolvables.md) le savent, et laissent une goupille en croix à l'entrée des trémies où il ne faut pas fouiller. Il ne fouille pas là. La Fonderie ignore ce signe.

## 8. Trois individus

- **Gros-Anatole** a un barbotin plus petit que l'autre depuis une réparation de fortune et dérive à gauche. Il a fini par connaître chaque mur par son frottement.
- **La Grise** porte une tête fraiseuse de fer noir, plus lourde que la sienne, récupérée sur un Fouisseur de série III. Elle l'entretient avec une application maniaque et ne la laisse jamais graisser par d'autres.
- **Sept-Goupilles** a cisaillé sept goupilles le même jour sur une masse qu'il refusait de contourner. C'était un coffre de fer contenant des cahiers de cames ; il l'a rebouché sans le signaler.

## 9. Pannes et mort

Goupille cisaillée, chenille déjantée, câble coupé, braise qui noie la lame d'eau. Réparation de fortune : un porteur tend un câble de fortune à la caisse d'un autre Ouvré. Mort, il devient bouchon : il faut un second Fouisseur pour le déterrer, et la Fonderie facture l'intervention au livret du mort.

## 10. Pour la 3D

- Générateurs : vis hélicoïdale (diamètre, pas, spires), maillons de chenille, dents rapportées, tambour de câble.
- Animation : vis à 1,5 s par tour ; clapet déclenché à chaque demi-tour ; poussière volumique pulsée par le clapet.
- Plan idéal : deux lanternes seules dans un nuage de cendre, puis la couronne de dents émerge et le sol tremble.
