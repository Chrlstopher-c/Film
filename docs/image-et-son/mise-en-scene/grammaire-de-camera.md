# ART-CAM-GRAM : Grammaire de caméra

Sous-système : [mise en scène](README.md). Constantes : K-C03, K-C04, K-C05, K-T01, K-V05. Règles : R-V05, R-V02, R-M07, R-D02, R-F05.

## Fonction
Donner à tous les plans la même physique, pour que deux images faites à des fournées d'écart se raccordent. La caméra n'existe pas dans la fiction et ne traverse pourtant rien : ni cloison, ni vitre, ni vapeur sous pression.

## Principe et calculs
Capteur virtuel de 36 × 15,06 mm, image au rapport 2,39, 3 840 × 1 607 points, 24 images par seconde, obturateur à 180° soit 1/48 s (tous locaux).

Largeur cadrée à la distance d : L = 36 / f × d. Taille d'un objet à l'image : p = s / L × 3 840. Anselme (1,84 m, K-C01) à 10 m au 35 mm fait 687 points, 43 % de la hauteur ; à 40 m, limite en Purge (K-V05), 172 points ; à 90 m, limite de la rue hors Purge, 76 points.

Profondeur de champ : hyperfocale H = f² / (N × c) + f, cercle de confusion c = 0,030 mm (local). Au 85 mm à f/2,8 sur 2 m, le net va de 1,96 à 2,05 m. Au 24 mm à f/5,6 sur 6 m, de 2,2 m à l'infini.

## Unités

### ART-CAM-GRAM-01 Boîte à cinq focales
| Focale (mm) | Champ horizontal | Largeur à 5 m | Emploi |
|---|---|---|---|
| 24 | 73,7° | 7,50 m | nef, carrefour, colosse |
| 35 | 54,4° | 5,14 m | plan de travail par défaut |
| 50 | 39,6° | 3,60 m | deux Ouvrés qui se parlent |
| 85 | 23,9° | 2,12 m | demi-visage, couronne, mains de tôle |
| 100 macro | 20,4° | 1,80 m | plomb, poinçon, craie |

Pas de zoom : aucun instrument de la cité n'en a besoin, et le spectateur lirait un geste étranger au lieu. Ouverture de f/2 à f/11. Panoramique : au moins 7 s pour traverser le cadre (local), soit 7,8° par seconde au 35 mm et 3,4° au 85 mm, sinon les montants verticaux saccadent.

### ART-CAM-GRAM-02 Porteurs de caméra
Tout mouvement déclare un support qui pourrait se trouver là. On ne le voit pas ; sa vitesse et son trajet bornent la caméra.

| Porteur | Vitesse | Trajet | Signature |
|---|---|---|---|
| Câble d'[allumeur](../../bestiaire/volants/allumeurs-de-lampes.md) | 0,8 m/s | le long d'une façade | léger balancement |
| Chariot de [Bras de poutre](../../bestiaire/main-d-oeuvre/bras-de-poutre.md) | 0,8 m/s | rail droit de 24 m | deux chocs par éclisse |
| [Tramway](../../bestiaire/rouleurs/tramways.md) | 3 à 4 m/s | la voie | roulement |
| Ballon de [guetteur](../../bestiaire/volants/guetteurs-de-brume.md) | 0,8 m/s | montée ou descente | dérive lente |
| [Laveuse](../../bestiaire/volants/aerostat-vivant.md) en manœuvre | 0,8 m/s | au-dessus des vitrages | roulis lent |
| Trépied scellé | 0 | aucun | scènes de dette et de tribunal |

Accélération au plus 0,8 m/s² : de l'arrêt à 0,8 m/s en une seconde. Une sphère de 150 mm de rayon (local) suit le trajet dans Blender ; si elle touche une géométrie, le plan est refusé.

### ART-CAM-GRAM-03 Hauteurs d'œil
| Sujet | Hauteur (mm) | Effet |
|---|---|---|
| Rat de laiton | 30 | les pignons deviennent des murs |
| [Petite coulée](../../bestiaire/gabarits/petites-coulees.md) | 1 000 | les bouches d'injection sont en face |
| Porteur, tête logée au ventre | 900 | on voit les marches, pas le ciel |
| Anselme | 1 720 | référence des plans de chauffe |
| Charge d'un Bras de poutre | 4 000 et plus | la foule devient des calottes |

La caméra se tient à la hauteur de celui dont c'est la scène. La plongée appartient à qui surveille : Pointeur, [œil de rue](../../bestiaire/ordre-et-police/oeil-de-rue.md).

### ART-CAM-GRAM-04 Roue qui ne doit pas sembler arrêtée
Une roue de z dents qui avance d'une dent exactement par image paraît immobile, ce qui ment sur la machine. L'image se replie à 12 motifs par seconde ([rythme](../son-et-mouvement/rythme-et-dynamisme.md)) ; avec 20 % de marge, limite adoptée : 0,4 dent par image, soit n = 576 / z tours par minute. Pour 12 dents, 48 tr/min ; pour 60 dents, 9,6. Au-delà, trois remèdes dans l'ordre : porter à l'image un repère unique (une dent rapportée en brasure, plus jaune), cadrer le pignon de 12 plutôt que la roue, masquer la denture par son carter. Accélérer ou ralentir la roue en douce est interdit : les rapports sont des constantes de la pièce (R-M02, K-M02).

### ART-CAM-GRAM-05 Grille des deux secondes
Le balancier bat à 2,5 Hz (K-C05) : une période fait 9,6 images, coupe impossible à tenir. Deux secondes font 5 périodes et 48 images exactement. Les durées de plan d'une séquence en sont des multiples, et le tic reste en phase d'une coupe à l'autre. Une coupe tombe sur un événement mécanique : clapet, marteau, verrou. Exception : la chute d'un objet peut couper à l'image près.

### ART-CAM-GRAM-06 Retard du son
À −9 °C (K-V04), le son parcourt 326 m/s. Un choc à 40 m arrive 3 images après sa vue, à 100 m 7 images, à 200 m 15 images. Le montage son pose chaque source à sa distance. Exception : ce qui passe par une conduite de métal est synchrone, ce qui permet à deux nefs de se parler avant que la rue entende.

### ART-CAM-GRAM-07 Volet de souvenir
Seul trucage du film, tiré de la [mémoire double](../../automate/regulateur/memoire-et-double-esprit.md). Le cadre se découpe en 19 colonnes de 202 points (K-C04). Au-dessus de 48 °C, une colonne de souvenir remplace une colonne de présent, puis la suivante : derrière le volet, c'est ailleurs. Le souvenir est monochrome, à 25 % trop vite, et s'entend comme un cliquet de râtelier. Aucun fondu, aucun flou de rêve.

### ART-CAM-GRAM-08 Côté laiton, côté fer
Anselme agit : la caméra privilégie son profil droit, laiton (K-C03). Quand III prend un geste, le plan suivant passe sur son profil gauche, fer noir. Le spectateur comprend qui bouge sans qu'on le dise. La couture reste dans le cadre pour tout plan de face.

### ART-CAM-GRAM-09 Tremblement motivé
Pas de tremblé de main : personne ne tient l'appareil. Un tremblement vient d'un sabot de colosse, d'une presse ou d'une dalle qui bascule. Sur un plancher des [Presses](../../ville/strates/presses.md), il suit la fréquence de la poutre, 5,7 Hz. Amplitude au plus 4 points à l'image.

## Montage d'un plan, dans l'ordre
1. Écrire la grandeur qui bouge (R-A12). 2. Choisir le porteur et le poser dans le décor. 3. Choisir la hauteur, puis la focale. 4. Placer les trois plans de profondeur. 5. Vérifier les roues visibles (576 / z). 6. Aperçu à 960 × 402 sous 60 s (R-P05). 7. Passer la [grille](grille-de-densite.md).

## Pannes et réparation de fortune
- **Roue figée à l'image** : poser la dent brasée, ou resserrer le cadre.
- **Net perdu au 85 mm** : fermer à f/4 ou reculer ; ne pas truquer un flou après coup.
- **Caméra dans une cloison** : changer de porteur plutôt qu'effacer le mur.
- **Panache qui bouche le sujet** : déplacer la purge sur sa conduite, jamais la supprimer si la pression l'exige.

## Pour la 3D
Une caméra Blender par plan, nommée selon le plan, 1 unité pour 1 cm (R-P03). Capteur 36 mm, ajustement horizontal. Trajet en courbe avec contrainte de suivi ; la vitesse est animée sur la courbe, pas sur les clés de position. Flou de mouvement activé, obturateur 0,5.

## Un détail qui raconte
Le trépied scellé sert aux plans du guichet, du livret et du Siège. La caméra n'y bouge jamais, même quand un bras sort du cadre : là, on ne suit personne.
