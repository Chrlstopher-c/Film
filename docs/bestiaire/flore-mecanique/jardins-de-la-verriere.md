# BES-FLO-JARD Jardins de la Verrière

Sous-système : [flore mécanique](README.md). Constantes : K-A01, K-A04, K-B09, K-M01, K-M02, K-M03, K-M04, K-N06, K-V02, K-V04. Règles : R-B02, R-B03, R-B05, R-B08, R-F02, R-M01, R-M02, R-M09.

## 1. Nom, famille, code

Jardin de la Verrière, flore mécanique, code BES-FLO-JARD. Sur les baux, « parterre thermométrique ». Aux Presses, « la montre des propriétaires ». Aucun esprit : un assemblage fixe (K-B09), numéroté comme un meuble.

## 2. Métier, et pourquoi cette forme

Les corps de porcelaine de la [noblesse](../noblesse-de-la-verriere/actionnaires-de-porcelaine.md) fendent au froid : une armature de laiton qui perd 40 K autour d'une coque de 400 mm ouvre 0,23 mm pour 0,2 mm de jeu (local, voir [fragilité](../noblesse-de-la-verriere/README.md)). Partant d'un salon à 24 °C, le seuil est vers −16 °C ; par une nuit à −25 °C (K-V04), Capillaire coupé, une verrière perd 8 K par heure (local). Le parterre, lui, se ferme à 17 °C, quand l'air commence à descendre, et laisse environ quatre heures pour se replier vers une pièce chauffée (R-F02). La forme découle de cela : de larges lames dorées, visibles de tout un salon, qu'une bande de métal replie sans vapeur ni clé, et qu'un simple coup d'œil suffit à compter. Ensuite, garder ses lames ouvertes prouve qu'on paie (R-B03).

En 91, pendant la grève des Chauffes, les parterres se sont refermés au quatrième jour (local), quinze jours avant la première fêlure. La compagnie affiche depuis à la porte des salons : « Parterre fermé : au fumoir. Supplément 3 th. »

## 3. Silhouette

Un bac rectangulaire sur quatre pieds courbes, d'où montent des tiges de hauteurs inégales portant chacune une rosace de six lames. Au milieu, une lampe basse sous un dôme de verre, que les rosaces semblent suivre. Fermé, le parterre devient une rangée de fuseaux dressés, noirs d'un côté par contre-jour.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | Bac 2 000 × 1 000 × 450 mm ; tiges de 200 à 900 (local) |
| Masse | 620 kg, dont 480 kg de sable (local) |
| Puissance | 150 W de chaleur ; mécanique inférieure à 1 mW hors ressort |
| Vitesse | Ouverture de 61° en 20 min ; bac à un tour par semaine |
| Énergie | Vapeur du Capillaire (K-N06) sous le sable ; barillet de 8 jours |
| Autonomie | Ouvert tant que l'air dépasse 17 °C |

**Calcul (R-B08).** Le bac maintient son sable à 30 °C sous un salon à 24 °C. Perte par le dessus : h × A × ΔT = 10 × 2 × 6 = 120 W (h local), 150 W avec les flancs. Vapeur condensée : 150 × 86 400 / 2 133 000 = **6,1 kg par jour**, soit 6 th (K-A01). Un Ouvré endetté s'injecte pour 8 th de vapeur par jour (K-A04).

**Cinq questions (R-M01).** Source : vapeur à 4 bar et ressort. Transformation : chaleur en courbure, ressort en rotation. Mouvement : lames et bac. Rejet : chaleur dans le salon, condensat renvoyé au retour. Entretien : [serviteur silencieux](../noblesse-de-la-verriere/serviteurs-silencieux.md), chiffon et clé, chaque septième jour.

## 5. Anatomie

### BES-FLO-JARD-01 Spirale à deux métaux

| Champ | Valeur |
|---|---|
| Fonction | Lire la température et fournir le couple d'ouverture |
| Matière | Bande laiton 70/30 brasée sur acier, deux épaisseurs égales |
| Cotes (mm) | Longueur 1 200 enroulée en Ø 40, largeur 20, épaisseur 0,5 |
| Liaison | Bout intérieur goupillé à la tige, bout extérieur à un secteur denté |
| Mouvement | Tourne de 10° entre 24 et 17 °C |
| Usure visible | Teinte paille irisée, spires qui se sont touchées |
| Son | Un tic quand le secteur prend son jeu |
| Défaillance | Spire faussée au nettoyage : la rosace ferme à 21 °C et affole le salon |

La courbure vaut 1,5 × Δα × ΔT / h, avec Δα = 19 − 12 = 7 millionièmes par kelvin. Pour 7 K : angle = 1,5 × 7×10⁻⁶ × 7 / 0,5 × 1 200 = 0,176 rad, soit 10°. Le couple disponible est d'environ 5 N·mm.

### BES-FLO-JARD-02 Multiplicateur à secteur

| Champ | Valeur |
|---|---|
| Fonction | Transformer 10° en 60° de lame |
| Matière | Secteur et pignon de laiton, pivots d'acier sur pierre de verre |
| Cotes (mm) | Secteur z 72, pignon z 12, module 0,5 (K-M01, K-M03) ; entraxe 21 (K-M02) |
| Liaison | Sous la rosace, entre deux platines vissées |
| Mouvement | Rapport 6, rendement 96 % (K-M04) : 61° |
| Usure visible | Vert aux pivots où l'huile a séché |
| Son | Petit grincement après une nuit froide |
| Défaillance | Grain de suie dans la denture : lame arrêtée à mi-course |

### BES-FLO-JARD-03 Rosace à contrepoids

| Champ | Valeur |
|---|---|
| Fonction | Rendre l'état lisible de loin |
| Matière | Six lames de laiton repoussé, envers d'émail bleu sombre, endroit doré |
| Cotes (mm) | Lame 110 × 45 × 0,4 ; rosace Ø 90 à 250 (local) |
| Liaison | Charnières sur une bague ; six tringles vers le pignon par un coulisseau |
| Mouvement | Les six ensemble, de couchées à dressées |
| Usure visible | Dorure usée au bord que le chiffon frotte toujours |
| Son | Cliquetis léger des six tringles |
| Défaillance | Contrepoids perdu : la lame pend ouverte et ment |

Chaque lame est équilibrée par une goutte de plomb derrière la charnière. La spirale ne vainc que le frottement : 6 × 0,1 N·mm, multipliés par 6 et divisés par 0,96, soit 3,8 N·mm sur 5 disponibles. La marge est faible, et le serviteur le sait.

### BES-FLO-JARD-04 Lit de sable chauffé

| Champ | Valeur |
|---|---|
| Fonction | Tenir les spirales au chaud malgré les vitres froides |
| Matière | Sable de fonderie lavé, serpentin de cuivre, cuve de tôle doublée de laine de laitier |
| Cotes (mm) | Serpentin Ø 10, six passes ; sable épais de 150 |
| Liaison | Raccord à vis sur le Capillaire, vanne d'isolement à volant, purgeur (R-M10) |
| Mouvement | Aucun ; l'air chaud monte entre les tiges |
| Usure visible | Halo vert au raccord, sable tassé sous la lampe |
| Son | Gargouillis quand le purgeur passe |
| Défaillance | Serpentin percé : vapeur à travers le sable, le parterre fume et se ferme |

### BES-FLO-JARD-05 Goutteur de rosée

| Champ | Valeur |
|---|---|
| Fonction | Faire briller les lames et montrer que le retour fonctionne |
| Matière | Capillaire de verre, pointeau d'acier, coupelle de porcelaine |
| Cotes (mm) | Tube Ø 1 intérieur ; une goutte de 0,05 mL |
| Liaison | Piqué sur le condensat du serpentin |
| Mouvement | Une goutte toutes les 4 s, soit 1 L par jour |
| Usure visible | Traînée blanche de sel sur la lame la plus proche |
| Son | Un tintement clair dans la coupelle |
| Défaillance | Pointeau bouché : silence, puis lames ternies |

### BES-FLO-JARD-06 Barillet de tour

| Champ | Valeur |
|---|---|
| Fonction | Présenter chaque rosace à la lampe et aux visiteurs |
| Matière | Barillet de ressort d'acier, échappement à ancre, couronne de bronze |
| Cotes (mm) | Pignon z 16, couronne z 112, module 2 ; entraxe 128 (K-M02) |
| Liaison | Axe vertical sous le bac, carré de remontage de 9 mm |
| Mouvement | Pignon à un tour par jour, bac à un tour en 7 jours |
| Usure visible | Carré arrondi, rayures autour du trou de clé |
| Son | Un tic toutes les deux secondes, le soir seulement audible |
| Défaillance | Non remonté : la face cachée reste cachée et les invités s'en aperçoivent |

## 6. Expression (R-B05)

Canaux : angle des lames, cadence des gouttes, face dorée ou bleue. La peur : les lames se referment toutes en un quart d'heure, l'envers bleu vers le salon. La joie : or partout, gouttes régulières. La fatigue : une lame qui reste en retrait, la goutte qui hésite, le grincement du secteur.

## 7. Comportement, langage, vie sociale

Le parterre ne veut rien et ne parle à personne ; il se loue 9 th par jour (local), vapeur comprise : 3 th de marge à la compagnie. Elle soutient que sans lui un salon découvrirait le froid à la première fêlure, et elle a raison. Le locataire croit que la montre protège tous les corps de la pièce : elle ne protège que les siens, les serviteurs de métal ne fendant pas. Les laveurs de vitres préviennent les Presses, qui savent ainsi quand le haut a froid. À la [Verrière](../../ville/strates/verriere.md), un parterre fermé annonce une coupure.

## 8. Trois individus

- **La Dépense** appartient à un salon qui chauffe son sable à 34 °C pour que ses lames restent ouvertes plus longtemps que chez le voisin. La compagnie lui compte 4 th de vapeur en plus chaque jour, et sa montre retarde d'un quart d'heure (local) sur le froid.
- **Le Quatrième Jour** est resté fermé depuis 91, sa spirale faussée par le gel. Son propriétaire refuse qu'on le redresse et facture la visite à ses invités.
- **La Borgne** a une rosace sans contrepoids, qui reste toujours ouverte. Un serviteur l'a signalée trois fois ; la lame manque dans les comptes du verrier depuis six ans (local).

## 9. Pannes et mort

Fuite au raccord, pointeau bouché, clé oubliée, spirale faussée. Réparation de fortune : une cale de laiton coincée pour tenir les lames ouvertes avant une réception. C'est le seul mensonge qu'un parterre sache faire, puni de 40 th (local). Mort : à la résiliation du bail, les lames sont pesées, le laiton fondu, le sable tamisé et revendu à la coulée.

## 10. Pour la 3D

- Générateurs ([paramétriques](../../production/pipeline/generateurs-parametriques.md)) : lame repoussée, spirale à deux couches, secteur et pignon, tige avec bagues.
- Animation : un paramètre unique « température » de 24 à 17 °C pilote toutes les lames avec un retard propre de 0 à 90 s par tige ; goutte toutes les 4 s ; bac fixe à l'échelle d'un plan.
- Plan idéal : gros plan d'une rosace qui se referme pendant que la conversation continue hors champ, puis recul sur une vitre où la buée gèle (K-V04).
