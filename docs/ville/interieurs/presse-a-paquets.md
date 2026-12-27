# VIL-INT-PRESSE : La presse à paquets

Constantes : K-H01, K-N06, K-V04, K-M06, K-A01, K-A07. Règles : R-M01, R-M09, R-M10, R-B03, R-S01, R-F03.

## Fonction
Réduire la ferraille du quartier en blocs que les grues prennent d'une pince. Un sac de rebut en vrac remplit un chaland avant de le charger ; un paquet de 30 kg s'empile. La presse bute le rail des grues, entre le pont et le réverbère, pour que la pince dépose le vrac dans sa trémie et reprenne le paquet sans rouler. La [presse de refonte](../../bestiaire/machines-de-la-coulee/presse-de-refonte.md) travaille aux Presses sur des corps entiers ; celle-ci n'accepte que de la pièce détachée et plombée.

## Principe et calcul
**Multiplicateur.** Vapeur de Veine à 10 bar (K-N06), 9 bar effectifs, sur un piston Ø 560 couché en pied ; il pousse un piston d'huile et d'eau Ø 125. Le rapport des sections vaut 20 : 180 bar au circuit, plus que les 80 bar des membres (K-H01), d'où les tuyaux d'acier cintrés.

**Effort.** Le vérin debout, Ø 500, rend 3,5 MN à 180 bar. Sur la face finale du paquet, 300 × 300, cela fait 39 MPa. Un paquet de laiton fait 300 × 300 × 57 et 30 kg, soit 69 % de la densité du métal plein ; un rebut mêlé sort plus épais. Deux colonnes d'acier Ø 280 reprennent la réaction à 29 MPa.

**Vapeur.** Deux courses pleines du multiplicateur pour serrer, les parois de côté et d'attente : 3,5 kg par paquet. À la cadence d'un paquet toutes les 3 minutes, 70 kg à l'heure. Aux relèves, le quartier n'apporte que de quoi en faire sept par jour (local) : la presse attend beaucoup.

**Cinq questions (R-M01).** Source : Veine. Transformation : multiplicateur, vérins. Mouvement : trois parois, éjection. Rejet : échappement au condenseur de condensats, chaleur, fracas. Entretien : le presseur, qui resserre les presse-garnitures à chaque prise de poste.

## Pièces

### VIL-INT-PRESSE-01 Colonnes et traverse
| Champ | Valeur |
|---|---|
| Fonction | Encaisser 3,5 MN sans ouvrir la chambre |
| Matière | Deux colonnes d'acier au creuset, traverse de fonte en ventre, écrous carrés |
| Cotes (mm) | Colonnes Ø 280, hautes de 6 400 ; entraxe 1 700 ; écrous de 420 |
| Liaison | Traversent le sommier de fonte scellé sur le quai |
| Mouvement | Allongement de moins d'un millimètre par course |
| Usure visible | Graisse figée en anneaux sous la traverse, peinture écaillée aux écrous |
| Son | Un gémissement grave en fin de serrage |
| Défaillance | Écrou desserré : la traverse bat, les paquets sortent en coin |

### VIL-INT-PRESSE-02 Chambre à trois parois
| Champ | Valeur |
|---|---|
| Fonction | Pousser, serrer, puis descendre |
| Matière | Tôle d'usure de 40, rail de bronze, joints racleurs de laiton |
| Cotes (mm) | Chambre de 1 200 × 600 ; paroi 1 course 900, paroi 2 course 300, paroi 3 course 600 |
| Liaison | Coulisses dans le sommier, trois vérins couchés et debout |
| Mouvement | L'une après l'autre, jamais deux à la fois ; une came horlogère ouvre les tiroirs d'eau (R-M07) |
| Usure visible | Sillons profonds dans la tôle, éclats de laiton collés aux angles |
| Son | Craquement de métal qui se plie, puis un choc mat |
| Défaillance | Boulon plus dur que le reste : une paroi cale, la soupape lâche à 200 bar (R-M10) |

### VIL-INT-PRESSE-03 Multiplicateur couché
| Champ | Valeur |
|---|---|
| Fonction | Changer 9 bar de vapeur en 180 bar d'huile |
| Matière | Cylindre de fonte, piston à segments, presse-étoupe graphité, tuyaux d'acier sans soudure |
| Cotes (mm) | Vapeur Ø 560, huile Ø 125, course 1 000 ; tuyau Ø 40, paroi 6 |
| Liaison | Sommier commun ; volant d'arrêt Ø 500 sur la vanne d'admission |
| Mouvement | Deux à trois courses par paquet |
| Usure visible | Buée au presse-étoupe, stalactites sous les raccords par −9 °C (K-V04) |
| Son | Souffle long, puis le claquement du tiroir |
| Défaillance | Eau gelée dans le tuyau : la paroi ne part pas, on chauffe à la lampe |

### VIL-INT-PRESSE-04 Trémie, glissière et plateau
| Champ | Valeur |
|---|---|
| Fonction | Charger, sortir et peser |
| Matière | Tôle rivée penchée, rouleaux de fonte, plateau de pesée, cadran |
| Cotes (mm) | Trémie 1 400 × 1 200, penchée à gauche ; rouleaux Ø 90 ; plateau 1 000 × 1 000 ; cadran Ø 600 |
| Liaison | Rivets Ø 10 (K-M06) sur cornières |
| Mouvement | Le bras trieur écarte les corps étrangers ; le paquet file sur les rouleaux |
| Usure visible | Lèvre de trémie rabattue, rouleaux brillants au milieu |
| Son | Grêle de ferraille, roulement, choc contre la butée |
| Défaillance | Rouleau grippé : le paquet s'arrête à mi-glissière et le suivant le percute |

Le [bras trieur](../../bestiaire/main-d-oeuvre/bras-trieur.md) de service écarte laiton, fer et tout ce qui porte un matricule, qui part à part.

## Métier et dette
Le presseur est un endetté en concession. Il achète le rebut en jetons au plateau, fer 0,6 th le kilo, cuivre au tableau, et revend le paquet de fer à 0,75 th le kilo au convoi (local). Un paquet de fer lui laisse 4,5 th, moins 3,5 th de vapeur (K-A01) inscrits à son livret : sept paquets font 7 th, la moitié de ses charges ordinaires. Sa dette monte comme celle des autres (K-A07). La Fonderie a raison sur un point : le vrac non plombé cache des pièces volées. Le perdant est le vendeur, pesé sur le plateau de l'acheteur.

## Ce que l'on voit et entend
Deux colonnes de six mètres, une traverse bombée, une trémie penchée, des glaçons sous les tuyaux, les paquets alignés par tas de laiton et de fer. On entend le craquement, le souffle, le choc du paquet contre la butée ; puis le silence, long.

## Montage, dans l'ordre
1. Sommier scellé. 2. Colonnes et traverse. 3. Chambre et parois. 4. Multiplicateur, tuyaux essayés à 250 bar à l'eau froide. 5. Vanne de Veine, soupape, manomètre, purge (R-M10). 6. Trémie, glissière, plateau taré.

## Pannes et réparation de fortune
Raccord qui fuit : collier à deux coquilles et tresse, à la pression nulle seulement. Came cassée : parois commandées à la main par trois leviers, deux fois plus lent. Veine coupée : la presse reste serrée sur son paquet, on l'ouvre à la pompe à bras.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : rivets, tuyaux cintrés suivis de la vanne à l'échappement, rouleaux. Paquets à faces écrasées toutes différentes. Cycles : pressage de 3 min ramené à 12 s pour la caméra, attente. Ancres poste `metier=presseur`, interaction `vendre_rebut`, prise_vapeur, file.

## Un détail qui raconte
Une dent de pignon dépasse d'un paquet de fer empilé contre le pont. Elle porte encore le poinçon d'un atelier de compagnie. Personne ne l'a ôtée : la sortir demanderait de rouvrir le paquet, et ouvrir un paquet plombé coûte 12 th (local).
