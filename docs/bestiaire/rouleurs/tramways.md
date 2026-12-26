# BES-ROUL-TRAM Les tramways à soufflet

## 1. Nom, famille, code

Tramway à soufflet. Famille : [Rouleurs](README.md) (K-B04). Code `BES-ROUL-TRAM`.

## 2. Métier, et pourquoi cette forme

Il transporte quarante Ouvrés à jambes entre les Presses et les Arcades, sur les mêmes lignes toute sa vie. En palier il roule à l'accumulateur ; en forte rampe il saisit le câble qui court sous la chaussée ([tramways à câble](../../ville/transports/tramways-a-cable.md)). Deux caisses courtes prennent les courbes serrées ; la taille en toile les laisse plier ; la cheminée se couche sous les ponts (R-B03). Son plancher est une rangée de balances : connaître le poids sert à régler les freins, et finit par servir à connaître les gens.

## 3. Silhouette

Une chenille en deux caisses, pincée au milieu par un accordéon noir. Une seule lampe frontale, grosse comme une marmite, et une cheminée articulée qui se dresse ou se plie vers l'arrière. Sous le premier essieu, une lame étroite plonge dans la rainure : de profil, on dirait qu'il tient la rue.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Longueur, largeur, hauteur | 14 × 2,2 × 3,6 m, 2,9 cheminée couchée (local) |
| Masse | 22 t à vide, 28 t avec 40 passagers de 150 kg (local) |
| Eau accumulée | 600 kg à 16 bar |
| Travail par charge | 70 kg de vapeur, 2,46 kWh |
| Puissance | 70 kW de pointe au moteur, 72 kW tirés du câble en rampe |
| Vitesse | 4 m/s en palier, 3 m/s au câble (local) |
| Autonomie | 15 min en palier, 3,5 km |
| Recharge | 1 min au terminus |

**Palier.** Roulement 0,007 (local) : 28 000 × 9,81 × 0,007 = 1,9 kN. À 4 m/s, 7,7 kW, soit 8,4 au moteur avec les transmissions. Avec démarrages et fuites, compter 10 kW : 2,46 kWh durent 15 min.

**Accumulateur.** Même fraction que les [Bouillottes](locomotives-sans-foyer.md) : 600 × 0,117 = 70 kg, à 35 Wh le kilogramme (K-E03, K-E04).

**Démarrage.** Accélérer 28 t à 0,5 m/s² demande 16 kN, soit 64 kW à 4 m/s : le moteur donne sa pointe quelques secondes.

**Rampe.** À 8 % : 28 000 × 9,81 × (0,08 + 0,007) = 23,9 kN, soit 72 kW à 3 m/s, près de neuf fois son besoin de palier. Voilà pourquoi il ne monte pas seul. Là où la station de câble est électrique (local), l'appel de courant fait pâlir les lampes de la rue à chaque prise (K-N07).

## 5. Anatomie

### BES-ROUL-TRAM-01 Pince à câble

| Champ | Valeur |
|---|---|
| Fonction | Saisir et lâcher le câble en marche |
| Matière | Lame d'acier, mâchoires de bronze remplaçables, levier forgé |
| Cotes (mm) | Lame 600 × 25 ; mâchoires 250 ; vérin Ø 50 à 80 bar (K-H01), levier 4:1 |
| Liaison | Pivot sur le châssis avant, graisseur accessible par trappe |
| Mouvement | Serrage progressif en 2 s, course 30 |
| Usure | Mâchoires creusées en gouttière, changées tous les 10 jours (local) |
| Son | Grognement de frottement, puis un « clac » quand il mord franchement |
| Défaillance | Brin de câble rompu accroché à la pince : il ne peut plus lâcher et sonne sans arrêt |

Frottement de 0,25 sur deux faces (local) : il faut 48 kN de serrage. Le vérin donne 15,7 kN, le levier 63 kN. Les freins de voie sont serrés par ressorts et écartés par l'huile : une conduite crevée l'arrête au lieu de le lâcher.

### BES-ROUL-TRAM-02 Taille à soufflet

| Champ | Valeur |
|---|---|
| Fonction | Plier entre les caisses et faire passer la vapeur |
| Matière | Toile d'amiante goudronnée sur cerceaux de fer, pivot à rotule, joint tournant à presse-étoupe (R-M05) |
| Cotes (mm) | Ø 1 900, 7 plis ; conduite Ø 50 |
| Liaison | Cerceaux d'extrémité vissés aux caisses |
| Mouvement | ± 25° en courbe, ± 5° en bosse |
| Usure | Plis blanchis, rustines de toile cousues au fil de fer |
| Son | Froissement lourd, sifflet ténu au joint |
| Défaillance | Presse-étoupe desséché : il fume par la taille |

L'accumulateur est dans la caisse arrière, les cylindres sur le bogie avant : au-delà de 2 t, le canon permet que la vapeur vive franchisse une articulation.

### BES-ROUL-TRAM-03 Cheminée basculante

| Champ | Valeur |
|---|---|
| Fonction | Rejeter l'échappement au-dessus des passagers, passer les ponts |
| Matière | Tôle de fer, collier de laiton, contrepoids de fonte |
| Cotes (mm) | Ø 220, haute 900, bascule 80° |
| Liaison | Charnière sur la caisse avant, emboîtement conique |
| Mouvement | Tringle commandée par une came qui connaît la ligne ; 1,5 s |
| Usure | Suie grasse à la bouche, peinture écaillée à la charnière |
| Son | Grincement puis choc mat du contrepoids |
| Défaillance | Came décalée d'un cran : cheminée arrachée sous le pont |

### BES-ROUL-TRAM-04 Plancher à fléaux

| Champ | Valeur |
|---|---|
| Fonction | Peser chaque place |
| Matière | Vingt dalles de tôle larmée sur couteaux d'acier, aiguilles et tringles |
| Cotes (mm) | Dalle 600 × 800, course 8, précision 2 kg (local) |
| Liaison | Sous chaque paire de places, tringlé vers le tambour avant |
| Mouvement | Enfoncement et retour |
| Usure | Bords polis, centre rayé par les semelles de fer |
| Son | Cliquet discret à chaque montée |
| Défaillance | Limaille sous une dalle : il compte un passager fantôme et freine trop tôt |

### BES-ROUL-TRAM-05 Tambour des habitués

| Champ | Valeur |
|---|---|
| Fonction | Mémoriser poids, place, arrêt et humeur de quarante voyageurs (R-M07) |
| Matière | Cylindre de laiton à goupilles, palpeurs d'acier, barillet |
| Cotes (mm) | Ø 200 × 600, 40 pistes, goupilles Ø 2 |
| Liaison | Dans un coffre à hublot derrière la lampe |
| Mouvement | Un pas par arrêt |
| Usure | Trous de goupilles élargis, pistes bouchées puis rouvertes |
| Son | Tic-tac, un roulement quand une piste correspond |
| Défaillance | Saut de piste : il salue un inconnu du nom d'un disparu |

Il n'a que quarante pistes. Pour un nouveau venu, il doit dégoupiller quelqu'un. Il choisit lentement, en général au dépôt, la nuit.

### BES-ROUL-TRAM-06 Cloche et marteau

| Champ | Valeur |
|---|---|
| Fonction | Avertir et parler |
| Matière | Bronze, marteau d'acier à ressort |
| Cotes (mm) | Ø 300 |
| Liaison | Potence sur le toit avant |
| Mouvement | Came à motifs, jusqu'à 6 coups/s |
| Usure | Point de frappe blanc et brillant |
| Son | Clair ; sourd quand le givre la couvre |
| Défaillance | Fêlure : un timbre de casserole que toute la ligne reconnaît |

## 6. Expression

Quatre canaux (R-B05) : **motifs de cloche**, **lampe** à volet et à mèche réglable, **port de cheminée**, **soufflet** qu'il serre ou détend à l'arrêt ; les portes à persiennes s'y ajoutent.

- **Peur** : cloche continue, soufflet raidi, freins de voie abattus.
- **Joie** : cheminée dressée qui hoche, un motif personnel pour un habitué.
- **Fatigue** : lampe jaunie, fumée à la taille, portes qui ferment en deux temps.

## 7. Comportement et vie sociale

Ses habitués ont chacun un motif de cloche, sonné à l'approche de leur arrêt pour réveiller ceux qui dorment debout. Il garde la place la plus proche du joint tiède pour un [porteur](../gabarits/porteurs.md) voûté. La course coûte 0,2 th (local), poinçonnée au livret (R-S01). La Fonderie lui fait lire les matricules aux [veilleurs](../gabarits/veilleurs-de-nuit.md) ; rien ne l'oblige en revanche à dire ce qu'il pèse, et deux passagers cachés sous une même cape lui paraissent très lourds sans qu'il commente.

## 8. Trois individus

- **La Ligne-Sept** : quarante pistes pleines depuis l'an 71, elle n'en a changé aucune. Des Ouvrés refondus gardent leur place vide, et les nouveaux restent debout sans comprendre.
- **Grince-Tôt** : sa caisse arrière vient d'une machine d'une autre ligne et se souvient, par ses tringles, d'arrêts qui n'existent plus. Il freine chaque soir devant un mur.
- **Septime** : il a appris seul à remonter son barillet d'esprit par ses roues, dans les descentes, et ne s'arrête plus au remontoir du dépôt. Il en est si fier qu'il le raconte à coups de cloche à chaque pente.

## 9. Pannes et mort

Câble gelé, joint qui lâche, dalle bloquée, rainure pleine de cendre (le [balayage](rouleaux-et-balayeuses.md) le sauve). La mort vient d'une rupture de frein en rampe. Refondu, son tambour est effacé comme tout cahier de cames ; certains passagers démontent la nuit leur propre goupille avant la presse.

## 10. Pour la 3D

- Générateurs : rivets, ressorts, chaînes, toile à plis ([générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Cycles : marche avec soufflet en courbe, bascule de cheminée (1,5 s), pince, cloche, dalles.
- Plan idéal : un pont bas ; la cheminée se couche, les têtes des passagers suivent le mouvement, la lampe se rallume de l'autre côté.
