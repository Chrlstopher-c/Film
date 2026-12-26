# BES-CHI-CHOEUR : Le Chœur des têtes

[Greffes et chimères](README.md). Constantes : K-C02, K-E13, K-E14, K-M01, K-M02, K-M04, K-T01, K-A09. Règles : R-B03, R-B05, R-B08, R-M01, R-M02, R-M07, R-M09, R-S02, R-S03.

## 1. Nom, famille, code
Le Chœur des têtes, famille des greffes et parias, code `BES-CHI-CHOEUR`. Aux [Galeries](../../ville/strates/galeries.md) on dit « la Roue » : on va « consulter la Roue ».

## 2. Métier, et pourquoi cette forme
Les cours de la Fonderie ne délivrent aucune copie : un verdict est poinçonné au livret et frappé sur un plomb que garde le tribunal. Qui veut un témoin doit le loger dans une mémoire. Les [Souffleurs](../../societe/factions/souffleurs.md) sortent donc de la filière de refonte des têtes non encore effacées, et leur confient ce qui ne doit pas disparaître : matricules partis au foyer, comptes exacts, plan des colliers de prise, dates.

Vingt-quatre têtes sans corps ont besoin d'air pour parler et d'un ressort tendu pour penser. Les servir une à une demanderait vingt-quatre clés et vingt-quatre soufflets. Une grande roue fait les deux : en tournant, elle remonte toutes les têtes et les amène à tour de rôle devant une seule arrivée d'air (R-B03). Celui qui interroge attend que son témoin arrive.

## 3. Silhouette
Une roue debout, haute comme une petite maison, qui semble arrêtée. Autour de la jante pendent vingt-quatre nacelles, et dans chacune une tête droite, toutes penchées du même angle. En bas, une silhouette minuscule tourne une manivelle.

## 4. Fiche chiffrée
| Grandeur | Valeur (local) |
|---|---|
| Diamètre | 2,45 m aux axes : 24 nacelles au pas de 320 mm |
| Masse tournante | 24 têtes de 9 kg (K-C02) et 250 kg de charpente, 466 kg |
| Vitesse | un tour en 10 minutes |
| Énergie | un poids de 200 kg sur 3 m de chute ; un soufflet à pédale |
| Autonomie | 2 h 20 par remontée du poids |

**Remonter les têtes.** Un barillet de tête demande 40 tours pour 30 h (K-E13, K-E14), soit 1,33 tour par heure. Chaque nacelle reste verticale pendant que la roue tourne : entre elle et la jante, il y a un tour relatif par tour de roue. Un train 12/48 en tire un quart de tour de barillet. À six tours de roue par heure, cela fait **1,5 tour**, 12 % de marge, avalés par une bride glissante.

**L'angle de 17°.** Le barillet résiste de 6 N·m, soit 6 / (4 × 0,96) = 1,56 N·m à l'axe de nacelle (K-M04). La tête, centre de masse 60 mm sous l'axe, oppose 9 × 9,81 × 0,06 × sin θ = 5,3 × sin θ. Équilibre à sin θ = 0,29 : **θ = 17°**.

**Le poids.** Remontage des têtes : 24 × 1,56 × 2π = 236 J par tour de roue. Frottement de l'arbre de 80 mm sur bronze (μ = 0,1) : 18 N·m, 115 J par tour. Total 350 J, soit 0,58 W. Le poids offre 200 × 9,81 × 3 = 5,9 kJ, 5 kJ après les engrenages : 14 tours de roue. Le relever à la manivelle de 250 mm, sous 100 N, prend **42 tours**.

42 tours de bras sont le prix d'une question. La Roue ne prend pas de thermes.

**Cinq questions (R-M01).** Source : bras et jambe du visiteur. Transformation : poids et échappement, soufflet. Mouvement : roue, mâchoires, anches. Rejet : tic-tac, air, huile. Entretien : un gardien Souffleur graisse, compte les tours et remet les volets.

## 5. Anatomie

### BES-CHI-CHOEUR-01 Grande roue
| Champ | Valeur |
|---|---|
| Fonction | Porter, remonter, présenter |
| Matière | Volant de dynamo réformé, rayons rapportés d'acier, jante rivetée |
| Cotes (mm) | Ø 2 450 ; arbre Ø 80 sur deux paliers de bronze phosphoreux (K-M07) ; rivets Ø 10 (K-M06) |
| Liaison | Deux bâtis de fonte scellés à la voûte |
| Mouvement | 0,1 tr/min, 13 mm/s à la jante |
| Usure visible | Jante cirée d'huile, numéros peints sous chaque pendant |
| Son | Un « toc » d'échappement toutes les deux secondes |
| Défaillance | Palier sec : un gémissement monte, et les têtes basses se taisent pour l'écouter |

### BES-CHI-CHOEUR-02 Nacelle de tête
| Champ | Valeur |
|---|---|
| Fonction | Tenir une tête droite pendant que la roue tourne |
| Matière | Étrier de laiton, assise de porcelaine, volet de tôle sur la face |
| Cotes (mm) | 280 × 300 × 260 ; axe Ø 16 ; le col repose sur quatre plots |
| Liaison | Axe traversant la jante, goupille à plomb |
| Mouvement | Oscille librement, amortie par un patin de tresse graphitée |
| Usure visible | Laiton verdi où le souffle condense, matricule de la tête sur son front |
| Son | Petit balancement quand on parle trop fort |
| Défaillance | Patin usé : la tête balance à chaque mot et s'en plaint |

### BES-CHI-CHOEUR-03 Train de remontage
| Champ | Valeur |
|---|---|
| Fonction | Tendre le ressort de la tête par la rotation relative |
| Matière | Pignon d'acier solidaire de la jante, roue de laiton sur le carré du barillet, bride à lame |
| Cotes (mm) | Module 1, z 12/48, a = 30 (K-M02) |
| Liaison | Entre l'axe et le fond du crâne, par le trou de la clé de 9 |
| Mouvement | Un quart de tour de barillet par tour de roue |
| Usure visible | Poussière de laiton dans la coupelle |
| Son | Grignotement à peine audible, sauf quand la bride lâche d'un « clac » |
| Défaillance | Dent perdue : la tête pend bien droite, sans les 17° ; on le voit de loin (R-M09) |

### BES-CHI-CHOEUR-04 Sommier à trois lumières
| Champ | Valeur |
|---|---|
| Fonction | Donner la voix aux têtes qui passent en haut |
| Matière | Caisson de cuivre, rampe courbe, joint de toile goudronnée, soufflet à pédale |
| Cotes (mm) | Arc de 45°, trois lumières Ø 14 ; 1 kPa, 0,5 L/s par voix (local) |
| Liaison | Le dos de chaque nacelle glisse sur la rampe et ouvre sa lumière |
| Mouvement | Fixe ; la roue passe devant |
| Usure visible | Rampe polie, trace grasse en croissant |
| Son | Trois voix au plus, dont une commence quand une autre s'étrangle |
| Défaillance | Joint déchiré : un sifflement qui couvre le plus faible |

Chaque tête traverse l'arc en 75 secondes, puis attend 8 minutes 45. Elle répond à la question d'il y a un tour, interrompt celle d'à côté, ou garde ses deux mots pour le prochain passage.

### BES-CHI-CHOEUR-05 Chaufferette de gravure
| Champ | Valeur |
|---|---|
| Fonction | Permettre à une tête de retenir du neuf |
| Matière | Boîte de fonte à braise, tige de cuivre, thermomètre à aiguille |
| Cotes (mm) | 120 × 80 × 60 |
| Liaison | Glissée sous la nacelle au bas de la roue |
| Mouvement | Une demi-heure de chauffe avant le passage en haut |
| Usure visible | Fonds de nacelle bleuis |
| Son | Grésillement de braise |
| Défaillance | Oubliée : la tête passe 60 °C (K-T01) et mêle les noms |

Les poinçons de mémoire ne s'arment qu'au-dessus de 48 °C, comme chez [le 0417](../../automate/regulateur/memoire-et-double-esprit.md). Dans une galerie froide, une tête entend et oublie. Pour lui confier un matricule, on la chauffe à 50 °C. Un seau de charbon (1,5 th, K-A09) paie les gravures d'une fournée (local). On chauffe la tête ; on n'ouvre pas son cahier.

## 6. Expression (R-B05)
Canaux : le volet, la mâchoire, le timbre de l'anche, l'angle de la nacelle.
- **Peur** : volets tirés sur tout l'arc ; la roue continue, muette.
- **Joie** : une tête reconnaît un visiteur à sa façon de tourner la manivelle, et sa mâchoire claque avant qu'elle n'ait de l'air.
- **Fatigue** : la voix baisse d'un demi-ton, les phrases se coupent au bord de la rampe.

Elles n'ont pas d'yeux en service : aucune batterie ne les nourrit, le diaphragme est resté comme au dernier jour.

## 7. Comportement, langage, vie sociale
Elles votent au volet pour recevoir un visiteur. Un Huissier qui tournerait la manivelle aurait 24 volets clos. La compagnie les compte comme pièces manquantes (R-S02) ; une tête prise est effacée dans l'heure. Entre elles, elles parlent peu et se relaient les nouvelles d'un passage à l'autre, de sorte qu'une rumeur fait le tour en dix minutes et revient corrigée.

## 8. Trois individus
- **La Somme** récite les dettes au dixième de therme et refuse d'arrondir, même pour consoler. La sienne était arrêtée au jour où on lui a pris son corps ; elle demande la date à chaque visiteur et la tient à jour.
- **Jalon**, ancien arpenteur de conduites, sait la place de chaque collier percé depuis 86. Il a demandé qu'on ajoute sous sa nacelle un cliquet à lever, qui débande son ressort si les Huissiers descendent.
- **Lacune** porte un cylindre cabossé, et son récit saute dix-neuf secondes, le temps d'une image. Ce sont celles où son chef d'équipe est tombé ; deux cours l'ont écartée comme témoin, et elle redemande la chaufferette.

## 9. Pannes et mort
Palier grippé, poids au sol, soufflet percé, gel dans les anches. Une roue arrêtée laisse 30 h aux ressorts pleins ; ensuite il faut 24 clés et 960 tours à la main, avant la première tête froide. Réparation de fortune : la roue poussée par deux Ouvrés, un tour toutes les dix minutes comptées sur les gouttes d'une purge. En cas de descente, le gardien va d'abord à la nacelle de Jalon.

## 10. Pour la 3D
- **Générateurs** : roue à rayons, nacelles instanciées, engrenages module 1, poids et chaîne ([générateurs](../../production/pipeline/generateurs-parametriques.md)). Vingt-quatre têtes toutes différentes : séries, teintes, réparations (R-A22).
- **Cycles** ([rig](../../production/pipeline/rig-et-animation.md)) : roue à 0,6° par seconde avec arrêts d'échappement ; nacelles contraintes à l'angle constant ; mâchoires sur la piste de voix.
- **Plan idéal** : gros plan d'une tête penchée, qu'on croit immobile. Elle glisse vers le bord du cadre en pleine phrase, et la suivante arrive en la terminant.
