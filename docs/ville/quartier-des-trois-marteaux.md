# VIL-QTM : quartier des Trois-Marteaux, plan de masse

Premier quartier construit en entier pour le jeu. Constantes : K-V02, K-V05, K-B02, K-P01, K-N05. Règles : R-D01 à R-D03, R-F01, R-F11, R-M08.
Repère du jeu, en mètres : **x vers l'est, z vers le sud, y vers le haut**, origine au centre du carrefour.

## Pourquoi il est là
La Nef II brûle 34 t de houille à l'heure. Une chaussée lourde de 16 m la relie au canal de la Grise, d'où monte le charbon. La rue des Chandeliers de Fer, plus ancienne, coupait déjà cet axe : le croisement tua une file de porteurs en 69, d'où la règle de la Nouée ([rues](transports/rues-et-regles-de-circulation.md)). Tout ce qui vit de la chauffe s'est installé autour : le magasin qui vend les pièces usées à l'ouvrage, la cantine de fin de quart, le guichet qui retient les intérêts, le greffeur. Perdant : le passant à pied, pris entre les convois et les façades.

## Voies (niveau 0)
| Voie | Emprise | Largeur | Usage |
|---|---|---|---|
| Rue des Chandeliers de Fer | z de −4,8 à 4,8 ; x de −72 à 72 | 9,6 | tramway à deux voies (axes z = ±1,3), trottoirs de 1,9 |
| Chaussée de la Gueuse | x de −8 à 8 ; z de −52,8 à 52,8 | 16 | convois, colosses, porteurs |
| Rue des Rivets | z de −30,6 à −24,6 | 6 | ateliers, livraisons |
| Rue des Cornues | z de 24,6 à 30,6 | 6 | logis, arrière des entrepôts |
| Rue du Gel, rue du Puisard | x de −72 à −66 et de 66 à 72 | 6 | ferment les boucles à l'ouest et à l'est |
| Venelles | x de −34,4 à −32 et de 32 à 34,4 | 2,4 | gabarits en file |
| Quai de la Grise | z de 48 à 59,8 | 11,8 | déchargement ; canal de 59,8 à 75, eau à y = −1,6 |

Les deux bouts de la rue des Chandeliers passent sous le viaduc du rail aérien (x = ±75), qui ferme la vue.

## Îlots (niveau 0)
Chaque bâtiment a son origine au milieu de sa façade, au sol. « Regarde » donne le côté de la façade principale.

| Pièce | Centre x, façade z | Largeur × profondeur × hauteur | Regarde |
|---|---|---|---|
| `magasin_pieces` | −20 ; −4,8 | 24 × 19,8 × 21,6 | sud |
| `taverne` | −41,6 ; −4,8 | 14,4 × 19,8 × 14,4 | sud |
| `depot_tram` | −57,4 ; −4,8 | 17,2 × 19,8 × 16,8 | sud |
| `forge` | 20 ; −4,8 | 24 × 19,8 × 16,8 | sud |
| `dynamo` | 44 ; −4,8 | 19,2 × 19,8 × 18 | sud |
| `bains` | 59,8 ; −4,8 | 12,4 × 19,8 × 14,4 | sud |
| `guichet` | −20 ; 4,8 | 24 × 19,8 × 21,6 | nord |
| `greffeur` | −41,6 ; 4,8 | 14,4 × 19,8 × 14,4 | nord |
| `immeuble_a` | −57,4 ; 4,8 | 17,2 × 19,8 × 21,6 | nord |
| `montee` | 20 ; 4,8 | 24 × 19,8 × 25,2 | nord |
| `poste_vannes` | 41,6 ; 4,8 | 14,4 × 19,8 × 14,4 | nord |
| `immeuble_b` | 57,4 ; 4,8 | 17,2 × 19,8 × 21,6 | nord |
| `ecole_cames` | −17,6 ; −30,6 | 19,2 × 19,4 × 18 | sud |
| `immeuble_c` | −36,9 ; −30,6 et 56,3 ; −30,6 | 19,4 × 19,4 × 21,6 | sud |
| `depot_charbon` | −56,3 ; −30,6 | 19,4 × 19,4 × 14,4 | sud |
| `coulerie` | 20 ; −30,6 | 24 × 19,4 × 21,6 | sud |
| `immeuble_a` (2) | 39,3 ; −30,6 | 14,6 utile | sud |
| `entrepot_quai` | −22,4 et 22,4, −51,2 et 51,2 ; 48 | 28,8 × 17,4 × 18 | sud |
| `nef_coque` | 0 ; −52,8 | 32 × 48 × 45 | sud |
| `chaudiere` | le long de la nef, x = ±7 | 6,2 × 9 × 14 | vers l'allée |

## Niveau des Presses (y = 25,2)
Le toit des îlots bas porte le premier plancher. Les rues restent ouvertes sur le ciel : ce sont des fentes, traversées de passerelles, de câbles et de conduites. Le carrefour forme un puits de 28 × 24 m.

| Pièce | Place | Rôle |
|---|---|---|
| `belvedere` | îlot nord-est, x de 8 à 66, z de −28 à −4,8 | place haute, garde-corps sur le puits, vue sur les sept cheminées |
| `presses_alcoves` | x de 14 à 38, z de −46 à −30 | impasse du Tirant : murs de niches, dont la 14 ([alcôve](interieurs/alcove-du-0417.md)) |
| `presses_atelier` | x de 42 à 66, z de −46 à −30, et îlot sud-ouest | ateliers à Bras |
| `presses_logis` | îlots nord-ouest et sud-est | logis de contremaîtres |
| `gare_aerienne` | îlot nord-ouest, x de −40 à −14 | quai du rail aérien |

On y monte par `montee` (quatorze volées, un ascenseur vivant). Au loin : `cheminee_mere` de 240 m, silhouettes de quartiers, dôme de la Verrière.

## Où se tient qui
| Lieu | Habitants |
|---|---|
| Carrefour | Crieur au nord-ouest, horloge vivante au sud-est, fontaine à huile, œil de rue sur le magasin |
| Poste de Mathurine, celui d'Anselme | mur ouest du guichet, à l'angle de la venelle, façade nord |
| Forge | deux Bras de forge, un ajusteur |
| Taverne | Eulalie, neuf habitués |
| Venelle sud-ouest | Octavie, après 21 h |
| Nef II | équipe 4 : Anselme, Tisonne, deux chauffeurs |
| Quai | péniche vivante, Bras de poutre, porteurs |

## Lumière
Le jour tombe par les fentes : à midi, 4 % du ciel atteint les pavés (local). Le reste vient des lampes à 110 V de la dynamo du quartier, des foyers et des vitres. Quand le poste de vannes ferme l'Artère, la dynamo s'arrête, et le quartier n'a plus que ses braises.
