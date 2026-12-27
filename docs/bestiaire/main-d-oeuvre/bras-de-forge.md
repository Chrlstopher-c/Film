# Bras de forge (BES-BRAS-FORGE)

## 1. Nom, famille, code
Bras de forge, famille des Bras (Main-d'œuvre), code BES-BRAS-FORGE.

## 2. Métier, et pourquoi cette forme
Il sort le lingot du four, le présente sur l'enclume, le tourne entre les coups, ou le frappe. Il pend du plafond (R-B03) : le sol reste libre pour le métal chaud et l'eau de trempe, et le poids du marteau tombe dans le sens du travail. Les Bras de forge vont par deux, un **tenant** à tenailles et un **frappeur** à masse, réglés l'un sur l'autre pour la vie.

## 3. Silhouette
Un coude énorme plié en V sous une poutre, comme une équerre suspendue. En bas, des tenailles longues et noires ou un bloc carré de marteau. En haut, au-dessus du toit, une petite caisse de laiton qui fume seule dans le froid : son esprit, logé à part.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | 3,9 m d'épaule à outil (segments 1,6 + 1,4 + 0,9 m) |
| Masse | 1,9 t, sous les 2 t : huile seule dans les axes (R-M05) |
| Charge | lingot de 150 kg au bout des tenailles |
| Puissance | 22 kW en pointe, 6 kW en moyenne (K-B03) |
| Vitesse | azimut 1 rad/s, épaule 0,5 rad/s |
| Énergie | Veine 10 bar, huile à 80 bar (K-H01, K-H02) |
| Autonomie | tant que la Veine est ouverte ; esprit 30 h sans mouvement (K-E13) |

**Cinq axes.** A1 azimut ±150°, A2 épaule −10° à −80°, A3 coude 0 à −110°, A4 poignet ±90°, A5 rotation des tenailles sans butée. Un sixième axe serait inutile : la pièce reste dans le plan du bras, A5 la retourne. Portée horizontale r = L1·cos θ2 + L2·cos(θ2+θ3) + L3·cos(θ2+θ3+θ4). Posture de forge (θ2 = −20°, θ3 = −50°, θ4 = −20°) : r = 1,98 m, descente 2,76 m. Avec l'épaule à 3,6 m du sol, l'enclume est à 0,84 m.

**Couple d'épaule bras tendu.** Bras 420 kg à 0,8 m, avant-bras 260 kg à 2,3 m, poignet 150 kg à 3,45 m, lingot 150 kg à 3,9 m : M = 20,0 kN·m. Deux vérins de 100 mm sur un levier de 0,35 m donnent 44 kN·m : marge 2,2 pour les chocs.

**Alimentation.** 22 kW × 25,6 = 564 kg/h. À 5,15 kg/m³ et 25 m/s (local), il faut un piquage de 40 mm sur la Veine. Rejet : échappement au retour des condensats, chaleur, fracas ; huile et presse-étoupes vus à chaque changement d'équipe par un graisseur (R-M01).

## 5. Anatomie

### BES-BRAS-FORGE-01 Platine de voûte et multiplicateur
- **Matière et cotes** : fonte, plateau de 900 × 900 × 80 mm, 8 boulons de 36 mm à tête carrée (K-M05). Détendeur 9 à 8 bar effectifs, cylindre vapeur Ø 253 mm poussant un piston d'huile Ø 80 mm (rapport des sections 10:1, K-H02).
- **Sécurité** : vanne d'isolement, soupape, manomètre, purge (R-M10).
- **Mouvement et son** : piston alternatif, battement sourd qui s'accélère avec l'effort.
- **Usure et panne** : auréoles blanches de calcaire sous la purge. Joint mort : l'huile devient laiteuse, le bras fléchit lentement.

### BES-BRAS-FORGE-02 Couronne d'azimut
- **Matière et cotes** : couronne d'acier de 112 dents et pignon de 14 dents, module 8 : d = 896 et 112 mm, a = 8 × (14 + 112) / 2 = 504 mm (K-M02).
- **Calcul** : inertie 5 711 kg·m² ; accélérer à 0,5 rad/s² demande 2,86 kN·m, soit 372 N·m au pignon (rendement 96 %, K-M04), fournis par un moteur à huile.
- **Mouvement et son** : ±150°, grondement, un tic net au passage de la dent réparée.
- **Usure et panne** : dents polies du côté de l'enclume, là où le bras passe sa vie. Dent cassée : saccade, lingot lâché.

### BES-BRAS-FORGE-03 Épaule à deux vérins
- **Matière et cotes** : deux flasques d'acier riveté de 25 mm, axe Ø 140 mm dans des paliers de bronze phosphoreux (K-M07), vérins Ø 100 × 420 mm, rivets de 20 mm au pas de 60 (K-M06).
- **Mouvement** : −10° à −80° ; un clapet calibré bloque l'huile si un flexible éclate.
- **Son et usure** : soupir à la descente ; traînées brunes sous les joints.
- **Panne** : clapet grippé, le bras reste levé, figé, pince pleine.

### BES-BRAS-FORGE-04 Outil terminal : tenailles ou masse
- **Matière et cotes** : tenailles d'acier au creuset de 700 mm, serrées par un vérin Ø 63 mm (25 kN) et un levier 4:1 inversé, soit 6 kN aux mors. Masse : bloc de 25 kg à face trempée.
- **Calcul du coup** : à 6 m/s, E = ½ × 25 × 6² = 450 J ; 40 coups par minute font 300 W.
- **Mouvement** : A5 tourne le lingot d'un quart entre deux coups.
- **Son et usure** : tintement clair sur métal chaud, plus aigu à mesure qu'il refroidit ; mors bleuis par la chaleur.
- **Panne** : mors écarté par la dilatation, lingot qui glisse.

### BES-BRAS-FORGE-05 Boîte de toit, régulateur et cahier de cames
- **Raison** : sous la voûte d'une forge, l'air dépasse 75 °C (local), alors qu'un régulateur dérègle au-delà de 60 °C (K-T01). L'esprit est donc logé dehors, dans le froid (K-V04).
- **Matière et cotes** : caisse de laiton 420 × 300 × 260 mm, feutre de laine de laitier, hublot Ø 94 mm, balancier à 2,5 Hz (K-C05).
- **Liaison** : une tringle tournante d'acier Ø 12 mm traverse le toit et porte les ordres ; une seconde remonte le balancement de A1 au barillet.
- **Son et usure** : tic-tac sous la neige, laiton verdi aux gouttières (R-V03).
- **Panne** : givre sur la tringle, le Bras pense avec retard et frappe après l'ordre.

### BES-BRAS-FORGE-06 Volets thermiques et œil de poignet
- **Matière et cotes** : 6 lames de tôle émaillée de 60 × 220 mm le long de l'avant-bras ; lentille Ø 45 mm à mosaïque de sélénium sous verre fumé, près de A4.
- **Mouvement** : petits moteurs à courant continu et câbles (R-M06).
- **Fonction** : les volets protègent les flexibles ; l'œil juge la couleur du métal, rouge vif pour commencer, sombre pour arrêter.
- **Son et panne** : claquement de persienne ; verre crasseux, le Bras forge trop froid et fend ses pièces.

## 6. Expression
- **Volets** : fermés serrés, peur ; battant en désordre, joie ; à demi tombés, fatigue.
- **Purge** : un jet bref est un juron, une longue plainte blanche annonce une douleur de joint.
- **Timbre du coup** : le frappeur parle entre deux frappes par de petits rebonds sur l'enclume.
- **Posture** : replié haut contre la voûte, il se protège ; coude pendant bas, il est épuisé.

La peur fige le poignet, tenailles closes. La joie est une double frappe inutile après le dernier coup. La fatigue retarde la cadence d'un quart de temps.

## 7. Comportement, langage, vie sociale
Le couple tenant et frappeur ne se sert presque pas de la poutre : le métal entre eux suffit, un coup long veut dire « tourne », deux rebonds « assez ». Séparés, ils forgent mal pendant des fournées. Les autres Bras les jugent hautains. La nuit, chacun oscille en sens inverse de l'autre pour que la poutre vibre moins, et celui dont le ressort baisse tape une fois, faiblement : l'autre sort la clé.

## 8. Trois individus
- **Grand-Serrage**, tenant, série VII, forge des Presses. Il a perdu son frappeur à la refonte et garde sa masse accrochée à sa platine ; aucun nouveau partenaire ne la lui fait décrocher.
- **Sixte**, frappeuse, fer noir de série III. Elle frappe toujours un coup de moins que la commande, et ses pièces sont les seules qu'on ne renvoie jamais.
- **La Borgne**, tenante, dont l'œil est une lentille de lanterne posée par les Souffleurs. Elle juge la chaleur au son et prétend voir mieux depuis.

## 9. Pannes et mort
Fuite de presse-étoupe au multiplicateur : toile goudronnée et fil de cuivre serrés autour, en attendant le graisseur. Flexible éclaté : le clapet tient la charge, on isole la vanne (R-M08). Coupure par le Vannier : le bras reste où il est, l'huile le tient des heures puis descend millimètre par millimètre. La mort vient du ressort, pas de la vapeur. La refonte commence par les huit boulons ; le Bras descendu au treuil continue parfois de frapper doucement le plancher.

## 10. Pour la 3D
Générateurs d'engrenages (m 8), de vérins, de rivets et de flexibles ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04). Niveau de détail : dents et rivets réels sur platine et épaule, normales au-delà de 10 m. Cycles : frappe en 1,5 s (montée lente, chute en 0,15 s), quart de tour des tenailles, oscillation de veille de 60° en 6 s. Plan idéal : contre-plongée depuis l'enclume, puis la caméra traverse le toit et découvre les boîtes qui fument dans la neige.
