# Bras de poutre (BES-BRAS-POUTRE)

## 1. Nom, famille, code
Bras de poutre, famille des Bras, code BES-BRAS-POUTRE.

## 2. Métier, et pourquoi cette forme
Il déplace les charges au-dessus des têtes d'atelier : tronçons de conduite, plaques de chaudière, roues de tramway. Une grue pivotante ne couvre qu'un cercle ; un chariot qui glisse sur deux rails couvre toute une nef (R-B03). C'est le seul Bras qui voyage, sur 24 m, et il n'en sortira jamais : au bout du rail il y a un butoir qu'il connaît par cœur.

## 3. Silhouette
Un chariot trapu accroché à une poutre, d'où pend un long coude à deux segments. Derrière lui, deux tuyaux articulés se plient et se déplient comme une béquille qui le retient. Au bout, un crochet qui continue de se balancer quand lui s'est arrêté.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | segments de 6 m et 5 m sous un chariot de 2,4 m, rail de 24 m |
| Masse | 9 t |
| Charge (bras tendu) | 3,2 t à 4 m, 2,2 t à 6 m, 1,6 t à 8 m, 1,2 t à 11 m (plaque : 3 t) |
| Puissance | 45 kW en pointe (K-B03) |
| Vitesse | translation 0,8 m/s, levage 0,15 rad/s |
| Énergie | Veine 10 bar, pointe 45 × 25,6 = 1 150 kg/h, conduite de 65 mm |
| Autonomie | liée à la vanne ; esprit 30 h (K-E13) |

**Quatre axes.** X translation (±12 m), A2 azimut sous le chariot (±180°), A3 épaule (−70° à +40°), A4 coude (0 à −130°). Le crochet pend librement : la pesanteur fait le cinquième axe gratuitement. Posture de dépose (θ3 = +10°, θ4 = −60°) : r = 6·cos 10° + 5·cos(−50°) = 9,12 m, hauteur 6·sin 10° + 5·sin(−50°) = −2,79 m sous l'épaule.

**Moment et charge.** Avec 1,2 t à 11 m, plus le segment d'épaule (1,4 t à 3 m) et le coude (0,9 t à 8,5 m) : M = 246 kN·m. Deux vérins de 200 mm à 80 bar sur 0,6 m de levier donnent 302 kN·m, marge 1,23. La table de charge garde cette marge, membres comptés tendus. Comme il dépasse 2 t, la vapeur vive traverse ses joints (R-M05).

## 5. Anatomie

### BES-BRAS-POUTRE-01 Chariot et galets
- **Matière et cotes** : châssis d'acier riveté 2 400 × 1 800 mm, quatre galets porteurs et quatre contre-galets Ø 360 mm.
- **Calcul** : le moment de 246 kN·m, encaissé par deux galets écartés de 1,8 m, fait 137 kN, soit 68 kN par contre-galet.
- **Mouvement et son** : roulement long, deux chocs à chaque éclisse du rail.
- **Usure et panne** : bande miroir sur le rail, suie intacte aux deux bouts. Galet à méplat : battement régulier que tout l'atelier reconnaît.

### BES-BRAS-POUTRE-02 Crémaillère et pignon de translation
- **Matière et cotes** : crémaillère d'acier module 20, pignon de 14 dents (d = 280 mm), réducteur à deux roues de 14 et 70 dents, module 8, a = 8 × (14 + 70) / 2 = 336 mm (K-M02).
- **Calcul** : 12 t chargées, 0,3 m/s² et roulement à 0,01 : F = 4,8 kN, couple au pignon 669 N·m, 139 N·m au moteur à huile. À 0,8 m/s : 55 tr/min, environ 4 kW.
- **Sécurité** : frein à mâchoires serré par ressort, desserré par la pression : sans vapeur, il tient.
- **Usure et son** : graisse noire en bourrelets ; claquement de dents au démarrage.

### BES-BRAS-POUTRE-03 Conduites à genoux
- **Matière et cotes** : deux tubes d'acier de 7 m, Ø 65 mm, ancrés au milieu du rail à 1,5 m en retrait ; trois joints tournants à presse-étoupe tressé d'amiante goudronnée. Portée le long du rail : √(14² − 1,5²) = 13,9 m, pour 12 m utiles.
- **Mouvement** : se replient en ciseau quand le chariot passe sous l'ancrage.
- **Son et usure** : sifflet ténu à chaque pli, stalactites de condensat en hiver.
- **Panne** : presse-étoupe sec, jet blanc ; vanne d'ancrage fermée, Bras arrêté (R-M08, R-M10).

### BES-BRAS-POUTRE-04 Couronne d'azimut et épaule
- **Matière et cotes** : couronne de 98 dents et pignon de 14, module 20 : a = 20 × (14 + 98) / 2 = 1 120 mm, couronne Ø 1 960 mm.
- **Calcul** : inertie chargée 222 600 kg·m² ; à 0,08 rad/s², 17,8 kN·m, soit 2,65 kN·m au pignon.
- **Mouvement et son** : lente rotation, gémissement grave qui descend dans la maçonnerie.
- **Usure et panne** : jeu aux dents : la charge dépasse le but et revient. Le Bras compense par habitude.

### BES-BRAS-POUTRE-05 Flèche à caissons
- **Matière et cotes** : deux caissons de tôle de 8 mm, section 500 × 320 puis 360 × 220 mm, rivets de 10 mm au pas de 30 (K-M06), axe de coude Ø 180 mm sur bronze.
- **Mouvement** : deux Ø 200 à l'épaule, un au coude.
- **Son et usure** : le caisson sonne comme une cloche ; plaques de renfort datées aux endroits déjà fendus.
- **Panne** : fissure partant d'un rivet, repérée au coup clair qui devient fêlé. Un trou percé au bout de la fissure l'arrête.

### BES-BRAS-POUTRE-06 Crochet, peson et marteau de rail
- **Matière et cotes** : crochet forgé de 420 mm sur émerillon, ressort de peson et aiguille sur cadran émaillé Ø 260 mm, marteau de 2 kg articulé sous le chariot.
- **Fonction** : le peson dit la charge à tous, et une came bloque l'épaule au-delà de la table. Le marteau frappe le rail pour parler.
- **Son et panne** : grincement d'émerillon ; ressort fatigué, l'aiguille ment et le Bras croit porter léger.

## 6. Expression
- **Aiguille du peson** : il la fait trembler à vide en secouant le crochet, son équivalent d'un haussement d'épaules.
- **Balancement du crochet** : immobile au repos ; grandes boucles quand il est content.
- **Allure du chariot** : à-coups de colère, glissade silencieuse de tendresse.
- **Purge des genoux** : deux bouffées pour saluer.

La peur le colle contre le butoir, flèche repliée. La joie est une course à vide d'un bout à l'autre. La fatigue fait toucher le crochet au sol.

## 7. Comportement, langage, vie sociale
Le rail est sa voix : il porte ses coups sur toute la nef, et les Bras de poutre servent de facteurs aux Bras fixes, qui les paient d'un remontage à la clé. Ils connaissent tout le monde et n'habitent nulle part. Deux chariots sur un même rail ne peuvent se croiser : l'ordre des places, décidé au serrage, dure toute la vie, et toute querelle se règle parce qu'il le faut. La nuit, ils oscillent en azimut, crochet relevé.

## 8. Trois individus
Le Bras de poutre du film a [sa propre fiche](../../societe/personnages/le-bras-de-poutre.md) ; voici trois autres.
- **Vingt-Quatre**, nef des tramways. Nommé d'après la longueur de son rail, il mesure toute chose en courses et affirme que la ville en fait environ deux cents.
- **Dame Balance**, série VII, aciérie des Presses. Elle truque son peson d'un cran en faveur des porteurs payés au poids, et le sait passible de dévissage.
- **Tirefond**, série III, ancien du [chantier du Pont Haut](../../ville/chantiers/chantier-du-pont-haut.md). On l'a descendu vivant et revissé ici : il est le seul Bras à avoir vu deux plafonds, et les autres ne le croient qu'à moitié.

## 9. Pannes et mort
Galet à méplat, joint sec, dent ébréchée, fissure. Réparation de fortune : cale de bronze limée sous le palier du galet, tresse de toile goudronnée au joint. La pire panne est le frein cassé sous vapeur coupée sur un rail en pente : le chariot file au butoir. Un Bras de poutre meurt rarement de froid ; il meurt d'être oublié en bout de voie, bridé, sans course pour remuer son ressort.

## 10. Pour la 3D
Générateurs : crémaillère et couronne (m 20), caissons rivetés, rail et éclisses, tubes articulés à contraintes. Détail : graisse, cadran lisible et matricule à 1 m (R-D06). Cycles : course avec crochet en pendule (période 2π√(L/g), 4 s pour 4 m de câble), pliage des genoux, oscillation de veille. Plan idéal : travelling latéral le long du rail, la charge au premier plan, les Bras fixes qui frappent leurs messages au fond.
