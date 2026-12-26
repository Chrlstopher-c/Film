# BES-MEN-ARAI Araignées tireuses de fil

## 1. Nom, famille, code
Araignée tireuse de fil, menuaille (K-B01), code `BES-MEN-ARAI`. Les tuyautiers l'appellent « la sifflette ».

## 2. Métier, et pourquoi cette forme (R-B03)
Les moteurs du fin (R-M06) grillent, et leurs bobinages finissent en pelotes tordues. L'araignée fut moulée pour les sauver : dévider le vieux fil, le passer à la filière pour le redresser et l'affiner, puis le recuire. Tirer du fil demande un appui large, d'où huit pattes à crochet ; un treuil, d'où le cabestan du ventre ; et une force continue qu'aucun ressort de cette taille ne contient. Elle porte donc sur le dos une roue à augets, qu'elle présente aux fuites des brides. Elle travaille en buvant.

## 3. Silhouette
Un corps plat suspendu entre huit pattes coudées plus hautes que lui. Sur le dos, une petite roue dans une écope ouverte, orientée comme un cornet. Devant, une trompe courte d'où sort un fil tendu, et derrière, des festons de cuivre.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | corps 8 cm, envergure des pattes 14 cm (local) |
| Masse | 90 g, dont 20 g de ressort de marche (local) |
| Puissance | 0,46 W à la turbine (K-B01) |
| Vitesse | 3 cm/s en marche, 3,8 m de fil par minute au tirage (local) |
| Énergie | jet de fuite en travail ; ressort 4,8 J emmagasinés, 3,4 J utiles pour se déplacer |
| Autonomie | illimitée sur une fuite, quelques mètres sans |

**La fuite.** Trou de Ø 0,5 sur un capillaire à 4 bar (K-N06). Débit (formule de Napier, local) : 0,525 × 0,196 mm² × 4 = 0,41 kg/h. Jet à environ 450 m/s : ½ × 1,15·10⁻⁴ × 450² = **11,6 W** perdus. La roue en tire 4 %, soit 0,46 W.

**Le train.** Roue à 6 000 tours par minute (local). Trois étages de module 0,3 (K-M01) : 60 sur 12, 56 sur 12, 54 sur 12, soit 5 × 4,67 × 4,5 = **105**. Entraxes 10,8 ; 10,2 ; 9,9 mm (K-M02). Rendement 0,96³ = 88 % (K-M04). Trois prises : le cabestan tourne à l'inverse de la roue (R-M03). Sortie : 0,069 N·m à 57 tours par minute, sur un tambour de Ø 21 : **6,5 N** à 6,3 cm/s.

**La filière.** De Ø 0,25 à Ø 0,20, cuivre, contrainte d'écoulement 300 MPa (local) : F = 300 × 0,0314 mm² × ln(0,25²/0,20²) × 1,5 = **6,3 N**, pour 6,5 disponibles. Le compte est juste : la moindre baisse de pression et elle cale. Le fil sorti, écroui, tient environ 11 N et ne casse pas sous la traction.

**Le recuit.** Le cuivre durci redevient souple après des heures de chaleur. Elle l'enroule sur les brides nues des [artères](../../energie/reseau-vapeur/arteres.md), à 201 °C (K-N06 : 16 bar). La « toile » n'attrape rien : c'est un four étalé.

**Cinq questions (R-M01).** Source : vapeur perdue. Transformation : augets, train, cabestan. Mouvement : traction, marche, pose. Rejet : vapeur détendue, sifflement, éclats d'émail. Entretien : purge d'eau par gravité ; pivots huilés au [moule-nid](./chaine-alimentaire.md).

## 5. Anatomie

### BES-MEN-ARAI-01 Roue à augets et écope
- **Matière et cotes** : roue de laiton Ø 30, 24 augets emboutis ; écope de cuivre à col orientable, lèvre Ø 12.
- **Liaison** : arbre d'acier Ø 3 sur deux paliers de bronze phosphoreux (K-M07).
- **Mouvement** : deux pattes avant tournent l'écope jusqu'au régime le plus haut.
- **Son** : sifflet dont la hauteur monte avec la pression : une araignée aiguë, fuite grave.
- **Usure** : augets creusés par les gouttes, voile de vert-de-gris.
- **Défaillance** : auget arraché : la roue bat, tout le corps tremble.

### BES-MEN-ARAI-02 Filière à six pierres
- **Matière et cotes** : barillet tournant d'acier portant six filières en verre dur, de 0,30 à 0,08.
- **Mouvement** : une bouterolle pointe le bout du fil, la trompe l'enfile ; le barillet avance d'un cran à chaque passe.
- **Son** : crissement continu, cran sec.
- **Usure** : pierre ovalisée, fil plat.
- **Défaillance** : pierre fendue : fil rayé, qui grillera le prochain moteur.

### BES-MEN-ARAI-03 Cabestan et bobine
- **Matière et cotes** : tambour d'acier poli Ø 21 × 10, trois tours de fil ; bobine de fer-blanc Ø 30 à l'arrière, guide à came qui étale les spires.
- **Mouvement** : traction, puis enroulement avec friction.
- **Son** : chuintement.
- **Usure** : gorge marquée.
- **Défaillance** : spire qui chevauche, casse ; elle renfile, et son corps porte souvent une barbe de bouts rompus.

### BES-MEN-ARAI-04 Huit pattes à crochet
- **Matière et cotes** : trois segments de fil d'acier Ø 2,5, longueur 90, tirés par un tendon unique ; crochet et patin d'amiante.
- **Mouvement** : quatre tiennent la bride pendant que quatre avancent ; en tirage, les huit ancrent, car 6,5 N font sept fois son poids.
- **Son** : tapotement sur la fonte.
- **Usure** : pointes bleuies par la chaleur.
- **Défaillance** : tendon rompu, patte raide qui traîne.

### BES-MEN-ARAI-05 Palpeur de chuintement
- **Matière et cotes** : deux fanions de clinquant 8 × 4 sur tiges de 25 mm.
- **Fonction** : le jet les fait battre ; une came oriente la marche vers celui qui bat le plus.
- **Mouvement et son** : frémissement, petit crépitement.
- **Défaillance** : fanion englué : elle passe à côté de la fuite et erre jusqu'à l'arrêt.

### BES-MEN-ARAI-06 Dévidoir de récupération
- **Matière et cotes** : deux pinces d'acier et un petit carrousel sous la tête.
- **Fonction** : saisir une bobine grillée et la faire tourner pendant que la filière avale son fil.
- **Mouvement** : rotation saccadée.
- **Son** : craquements d'émail qui saute.
- **Défaillance** : nœud : la patte avant s'obstine jusqu'à casser le brin.

## 6. Expression (R-B05)
Note du sifflet, tension et dessin du fil, hauteur du corps sur ses pattes, position des fanions.
- **Peur** : la vapeur coupée d'un coup, elle s'aplatit contre la bride, pattes rassemblées ; un tuyau qui refroidit sent le danger.
- **Joie** : corps haut, sifflet tenu, fil qui sort droit et rose.
- **Fatigue** : sifflet qui chevrote, cabestan qui recule d'un cran, écope qu'elle tourne d'un côté puis de l'autre sans trouver de souffle.

## 7. Comportement, langage, vie sociale
Deux araignées sur la même fuite se disputent le jet en se poussant de l'écope, sans rien savoir l'une de l'autre. Un feston de cuivre frais sur une bride signifie « fuite ici » : le [réparateur de fuites](../rampants/reparateur-de-fuites.md) s'y rend, et l'araignée est délogée avec sa nourriture. La Fonderie s'en sert comme détecteur et ne les détruit pas ; elle confisque le fil. Les [Souffleurs](../../societe/factions/souffleurs.md) percent exprès de petits trous pour en élever, et les couvrent quand passe le Vannier. Cent mètres de fil recuit, 28 g, se vendent 1 th (local) aux rebobineurs, qui l'émaillent à nouveau. Une araignée traite environ 200 m par jour (local), faute de vieux fil, pas de vapeur.

**Reproduction.** Ses filières ne se fabriquent pas au nid : on les retire des mortes. Sans pierre, pas d'araignée neuve, et leur nombre ne monte guère.

## 8. Trois individus
- **La Flûte**, bride 40 de l'artère nord. Elle siffle si juste que les équipes de purge règlent leur heure de passage sur sa note, et qu'un changement de ton a fait évacuer une galerie avant la rupture.
- **Six-Pattes**, sous les Arcades. Privée de deux pattes, elle s'attache avec son propre fil avant de tirer, et laisse derrière elle des ligatures que personne ne lui a apprises.
- **La Rouge**, cave des Souffleurs. Nourrie par un trou percé pour elle, elle a tiré le fil du rebobinage de trois mains, et l'on dit que ceux qui les portent entendent siffler quand ils ferment le poing.

## 9. Pannes et mort
Fuite réparée loin d'une autre ; entartrage des augets ; écrasement par une clé ; chute dans la condensation glacée. À l'arrêt, elle reste agrippée des années, relique de laiton sur sa bride. Réparation de fortune : souffler dans l'écope avec une purge tenue à distance suffit à lui refaire un plein.

## 10. Pour la 3D
Générateurs : engrenages module 0,3, fil par courbe avec couleur d'oxydation liée à l'âge, pattes à cinématique inverse, jet de vapeur à source visible (R-V04). Cycles : orientation de l'écope, tirage continu, pose en feston, fuite coupée. Plan idéal : une bride dans le noir, un fil incandescent d'un reflet de lampe, la roue floue et le sifflet qui monte quand un tramway fait baisser la pression ailleurs.
