# ENE-CHAU-VAN : Salle des vannes

Sous-système : [Chaudière-mère](README.md). Constantes : K-N01, K-N05, K-N06, K-N09, K-M01, K-M04, K-M06. Règles : R-M08, R-M09, R-M10, R-F03, R-S01.

## Fonction
Recevoir la vapeur des 7 nefs, la partager entre les 8 artères, et pouvoir refuser la chaleur à un secteur entier de la ville d'un seul côté d'un volant.

## Principe et calculs
La salle est une galerie circulaire à 12 m au-dessus du sol de la rotonde, autour du Premier Ballon. Au milieu de la galerie court la **couronne**, un tuyau fermé en anneau : les 7 collecteurs de nef y entrent, les 8 artères en sortent, alternés, avec une vanne de sectionnement entre deux branches voisines. En fermant deux vannes voisines on isole une branche et son bout d'anneau ; les quatorze autres continuent, la vapeur passant de l'autre côté.

| Grandeur | Calcul | Résultat |
|---|---|---|
| Débit d'une artère | 1 800 t/h (K-N01) ÷ 8 conduites de 600 (K-N05) | 62,5 kg/s, 225 t/h, environ 27 m/s |
| Entrée d'une nef | 500 kg/s ÷ 7, collecteur Ø 650 | 71 kg/s à 27 m/s |
| Pire flux dans la couronne, un tronçon fermé | somme des entrées et sorties alternées (calculée branche par branche) | 125 kg/s |
| Diamètre de couronne | 900 mm | 24 m/s dans le pire cas |
| Tôle | 1,5 MPa × 900 / (2 × 80 MPa × 0,67) | 12,7, retenu 14 mm |
| Longueur, rayon 24 m | 2 π × 24 | 151 m |
| Gonflement du rayon de 10 à 201 °C | 24 m × 12 × 10⁻⁶ × 191 | 55 mm |

Un anneau alterné permet un tuyau de 900 là où un collecteur droit, nourri par un bout, en aurait demandé un de 1,7 m. L'anneau grandit en chauffant : il repose sur des rouleaux et recule vers le mur.

## Pièces

### ENE-CHAU-VAN-01 Couronne
| Champ | Valeur |
|---|---|
| Fonction | Mêler la vapeur des nefs et la distribuer |
| Matière | Viroles d'acier rivetées, calorifuge de laine de laitier sous tôle de laiton |
| Cotes (mm) | Ø 900, tôle 14, anneau de rayon 24 000 ; rivets Ø 20 au pas de 60 (K-M06) |
| Liaison | 30 sellettes à rouleaux radiaux ; aucune bride fixe au sol |
| Mouvement | Recule de 55 mm à la mise en chauffe |
| Usure visible | Traces polies des rouleaux, calcaire blanc sous les brides |
| Son | Gémissement de métal à la montée en pression, coups de bélier |
| Défaillance | Rouleau grippé : la couronne se cabre et arrache une bride |

### ENE-CHAU-VAN-02 Règle de dilatation
| Champ | Valeur |
|---|---|
| Fonction | Montrer que la couronne bouge librement |
| Matière | Aiguille d'acier sur renvoi à levier, secteur d'émail gradué |
| Cotes (mm) | Secteur de 600 ; amplification 8 (local) : 55 mm de tuyau font 440 à l'aiguille |
| Liaison | Tringle soudée à la virole nord, pivot sur le mur |
| Mouvement | Monte en douze jours à la première chauffe, puis oscille de 3 mm (24 à l'aiguille) toutes les 9 minutes (local) |
| Usure visible | Émail jauni, trait de craie du Vannier sur la position du soir |
| Son | Tic de pivot |
| Défaillance | Tringle cassée : l'aiguille reste au zéro et tout le monde s'inquiète |

Le règlement dit que l'aiguille ne bouge que si la pression bouge. La pression ne bouge pas. Trois Pointeurs ont noté l'oscillation ; aucun ne l'a expliquée (voir [le doute](README.md)).

### ENE-CHAU-VAN-03 Départ d'artère
| Champ | Valeur |
|---|---|
| Fonction | Présenter à un seul Vannier la vanne d'une artère, et l'empêcher d'y toucher sans ordre |
| Matière | Passerelle de caillebotis, massif de brique, goupille d'acier plombée, plaque émaillée |
| Cotes (mm) | Plateau 2 400 × 1 800 (local) ; goupille Ø 16 ; chiffre romain de 400, I à VIII depuis le nord |
| Liaison | Huit départs en étoile autour de la couronne ; la goupille traverse la jante et l'arcade |
| Mouvement | La tige sort par le haut : 620 mm, et sa longueur dit l'ouverture de l'autre bout de la salle |
| Usure visible | Plombs superposés au fil de la goupille, caillebotis luisant à l'aplomb du volant |
| Son | Trois coups sur la conduite, puis le cliquet du train, tour après tour |
| Défaillance | Goupille faussée dans son œil : l'ordre affiché arrive et le volant ne part pas |

La mécanique est celle de la [vanne à coin d'artère](../reseau-vapeur/vannes.md) (ENE-VAP-VAN-01 à 03) : train 12/72 au volant, 312 tours, plus de dix minutes à la cadence imposée. **Un seul Vannier peut donc priver un secteur**, et il a dix minutes pour changer d'avis. Au-dessus de sa tête passent les fourreaux des [tringles](../reseau-vapeur/vannes.md) qui montent du bâti de la Gérante vers les strates hautes. Quand ils ronflent, personne dans la salle n'a touché à rien.

### ENE-CHAU-VAN-04 Sectionnement de couronne
| Champ | Valeur |
|---|---|
| Fonction | Isoler un tronçon de l'anneau pour changer une bride sans éteindre |
| Matière | Coin d'acier moulé, sièges de bronze, vis et roue à vis sans fin |
| Cotes (mm) | Passage 900 ; course 900 ; vis Ø 110 au pas de 16 ; roue de 40 dents au module 8 (K-M01) ; volant Ø 800 |
| Liaison | 15 vannes, une entre deux branches voisines, portées chacune par un massif à rouleaux |
| Mouvement | 56 tours de vis, soit 2 250 tours de volant |
| Usure visible | Tige graissée sous fourreau, compteur à chiffres sur l'arbre |
| Son | Ronron de la vis sans fin pendant plus d'une heure |
| Défaillance | Coin laissé fermé après la Purge : la vapeur fait le tour et un côté de l'anneau chauffe davantage |

Fermée d'un seul côté sous 15 bar, elle porte 954 kN. Avec 0,25 au siège, la vis tire 240 kN et demande environ 2 700 N.m, ramenés à 150 N.m au volant par la vis sans fin (45 %, K-M04). À un demi-tour par seconde, **75 minutes**. La lenteur est voulue : on isole à la Purge, pas dans la colère.

### ENE-CHAU-VAN-05 Mur des cadrans
| Champ | Valeur |
|---|---|
| Fonction | Montrer d'un coup d'œil toute la centrale |
| Matière | Manomètres à tube courbe, boîtiers de laiton, étiquettes émaillées |
| Cotes (mm) | 78 cadrans Ø 250 : 63 chaudières, 7 nefs, 8 artères ; panneau de 12 000 × 2 500 |
| Liaison | Chaque cadran relié par un tube de cuivre de 6 qui court au plafond |
| Mouvement | Aiguilles presque immobiles ; celle d'une chaudière qu'on rallume grimpe à vue |
| Usure visible | Verres essuyés en rond, un cadran vide à l'emplacement d'une visite |
| Son | Silence ; le Pointeur tape du doigt sur un verre douteux |
| Défaillance | Tube bouché : l'aiguille reste à 16 quand la chaudière est à 4 |

Les compteurs de débit de chaque artère sont sur le mur d'en face ([comptage](../reseau-vapeur/comptage.md)) : c'est là que la Fonderie facture.

### ENE-CHAU-VAN-06 Les Trois Volants
| Champ | Valeur |
|---|---|
| Fonction | Autrefois, couper la conduite maîtresse à trois ; aujourd'hui, rien |
| Matière | Fonte, serrures de bronze, plomb |
| Cotes (mm) | Trois volants Ø 900 en triangle sur un même moignon de conduite |
| Liaison | Sur la première sortie du Premier Ballon, bridée d'un disque plein depuis longtemps |
| Mouvement | L'un tourne encore, à vide |
| Usure visible | Deux serrures obturées au plomb, la troisième polie par les mains |
| Son | Le volant libre siffle un peu quand le tirage change |
| Défaillance | Il n'y en a plus |

C'est le Serment de l'an 0 : aucun délégué ne coupait seul. Il fut suspendu « pour la durée de la guerre » en 24, et jamais rétabli. Les visiteurs de la Fonderie passent devant sans regarder.

## Montage dans l'ordre
Rouleaux, couronne rivetée par quarts, épreuve à froid, vannes de sectionnement, puis les collecteurs de nef et les artères, chauffés ensemble : une branche raccordée à froid sur un anneau chaud s'arrache.

## Pannes et réparation de fortune
- **Bride qui crache** : on ferme les deux sectionnements voisins, 75 minutes chacun ; la branche isolée se tait, la vapeur des autres fait le tour, on change le joint encore tiède sous bâche d'amiante.
- **Coup de bélier** : de l'eau dans un point bas. Les [purgeurs](../reseau-vapeur/purges-fuites-et-dilatation.md) se manœuvrent avant tout volant maître, jamais après.
- **Cadran faux** : on compare au cadran voisin et on tape. Si les deux mentent, l'équipe de nef crie la pression depuis la chaudière.

## Qui s'y tient
Le [Vannier](../../bestiaire/ordre-et-police/vannier.md) de quart, un second gardien depuis 91, un Pointeur. Derrière une baie vitrée à 18 m (local), l'ancienne salle des cadrans où la Fonderie loge les délégués de la Commune : ils voient les volants et n'ont plus le droit d'y descendre. Chaque coupure est affichée la veille, sur tôle : heure, volant, durée. La grande horloge de la salle n'a pas de sonnerie ; la sonnerie, ce sont les trois coups.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de tuyau courbe riveté, brides, volants à six bras, cadrans instanciés avec aiguille indépendante. Animation : couronne immobile à l'écran sauf plan de chauffe (55 mm), aiguille de règle qui parcourt 24 mm sur 9 minutes, tige d'artère qui sort de 12 mm par six tours de volant. Plan idéal : depuis la baie haute, l'anneau entier, un seul Vannier, huit tiges de longueurs égales sauf une.

## Un détail qui raconte
Le volant de l'artère IV a un rayon neuf, plus clair. Les chauffeurs le montrent comme celui où [Mathurine](../../histoire/annees-81-a-94.md) a laissé sa main en 91, sans tourner. Le registre d'atelier (local) dit autre chose : une fente dans la fonte, rayon changé en 93. Le Vannier de nuit n'y pose quand même jamais la main.
