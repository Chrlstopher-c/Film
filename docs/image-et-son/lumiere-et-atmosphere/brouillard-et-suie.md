# ART-LUM-BROU : Brouillard et suie

Sous-système : [lumière et atmosphère](README.md). Constantes : K-V02, K-V04, K-V05, K-N02, K-N04. Règles : R-V04, R-D05, R-S04, R-F03.

## Fonction
Donner à chaque strate sa densité, sa composition et son comportement, avec les mêmes chiffres pour la vue, les lampes et le jeu.

## Principe et calcul
**D'où il vient.** Le réseau ne récupère que 45 % de ses condensats : 990 m³ d'eau neuve par heure (K-N04) remplacent ce qui part dans l'air et les caniveaux. S'y ajoutent les fumées basses (trempe, braseros, forges) et la retombée des cheminées. Dans un air à −9 °C (K-V04), l'eau se condense sur les grains de suie. Le brouillard est donc une perte comptée, et ceux qui le paient sont ceux qui logent dedans (R-S04).

**Densité.** Loi de Koschmieder : β = 3,912 / V, V étant la visibilité. La part diffusée ω (albédo) vient de l'eau, la part absorbée (1 − ω) de la suie. Masse de suie : β(1 − ω) / 7,5 m²/g. Masse d'eau liquide : W = β_eau × 2ρr / 3, avec des gouttes de rayon r = 5 µm, où β_eau est la diffusion moins celle de la suie (2,5 m²/g). Surfaces massiques, rayon et albédos sont locaux.

| Strate | V | β (1/m) | ω | Suie (mg/m³) | Eau (g/m³) | Transmis à 10 m | à 50 m |
|---|---|---|---|---|---|---|---|
| Galeries | 25 m (local) | 0,156 | 0,65 | 7,3 | 0,28 | 21 % | 0 % |
| Étage de Cendre | 90 m (K-V05) | 0,043 | 0,60 | 2,3 | 0,07 | 65 % | 11 % |
| Étage de Cendre en Purge | 40 m (K-V05) | 0,098 | 0,60 | 5,2 | 0,15 | 38 % | 1 % |
| Presses | 200 m (K-V05) | 0,020 | 0,70 | 0,78 | 0,04 | 82 % | 38 % |
| Arcades | 600 m (local) | 0,0065 | 0,85 | 0,13 | 0,02 | 94 % | 72 % |
| Verrière | 3 km (K-V05) | 0,0013 | 0,90 | 0,017 | 0,004 | 99 % | 94 % |

Un cadre de rue en bas suit une règle simple : à 10 m on perd un tiers du contraste, et en Purge plus de la moitié ; à 40 m il en reste 18 %, 2 % en Purge. Les trois plans (R-D02) tiennent donc dans 30 m : mains et rivets à 2 m, corps à 8 m, lampes et masses à 25 m.

## Unités

### ART-LUM-BROU-01 Profil vertical
| Champ | Valeur |
|---|---|
| Fonction | Faire monter l'image de strate en strate sans saut |
| Matière | Les cinq valeurs de β, liées aux altitudes de K-V02 |
| Cotes | Transition linéaire sur 5 m (local) autour de 0, 25, 70 et 120 m |
| Liaison | Une bouche d'escalier ou un puits mêle les deux densités |
| Mouvement | L'air des Galeries, plus tiède, sort par les soupiraux en nappes qui montent à 0,3 m/s (local) |
| Usure visible | Ligne de suie sur les façades : noire sous 25 m, brune ensuite |
| Son | Les aigus meurent en bas ; on entend les chocs avant de voir |
| Défaillance | Volume uniforme : la ville devient un aquarium, et l'altitude ne dit plus la classe |

### ART-LUM-BROU-02 Voile de suie
| Champ | Valeur |
|---|---|
| Fonction | Absorber : assombrir les lointains, brunir le jour qui descend |
| Matière | Grains gras de carbone et de goudron, sous 1 µm ; cendres de 30 µm près des bennes |
| Cotes | 5 mg/m³ à l'Étage de Cendre |
| Liaison | S'accroche à toute paroi huileuse |
| Mouvement | Les fins ne tombent pas ; les cendres de 30 µm chutent à 6 cm/s et se voient dans les faisceaux |
| Usure visible | 4 g/m² de retombée par jour au sol ([Cendre](../../ville/strates/etage-de-cendre.md)) : traces de semelles nettes dès midi |
| Son | Crissement sous les roues |
| Défaillance | Suie animée en gros flocons : elle lit comme une neige noire et ment sur l'échelle |

### ART-LUM-BROU-03 Goutte surfondue et givre
| Champ | Valeur |
|---|---|
| Fonction | Diffuser : blanchir les halos, givrer ce qui est froid |
| Matière | Eau liquide sous 0 °C, qui gèle au contact |
| Cotes | Diamètre 10 µm ; chute à 3 mm/s |
| Liaison | Se prend sur le métal plus froid que 0 °C, côté au vent |
| Mouvement | Portée par le moindre courant, elle contourne les corps chauds |
| Usure visible | Givre blanc au vent, verglas clair autour des purges ; aucun givre à moins de 30 cm d'une conduite |
| Son | Craquement à l'ouverture d'une articulation givrée |
| Défaillance | Corps sans givre après une nuit dehors : il est chaud, et un Œil de rue le remarque |

Le givre est le thermomètre du cadre (R-V03). Sur le 0417, le flanc proche de l'accumulateur reste nu ; la main, les pointes des cheminées froides et la calotte à l'arrêt blanchissent.

### ART-LUM-BROU-04 Auréole de lampe
| Champ | Valeur |
|---|---|
| Fonction | Dire la densité de l'air autour d'une source |
| Matière | Lumière diffusée vers l'avant par les gouttes |
| Cotes | Premier anneau sombre à 3,8° de la source (diffraction, 1,22 λ/d), soit 1,3 m de rayon à 20 m |
| Liaison | Une par source vue à travers au moins 5 m de brouillard |
| Mouvement | Se resserre ou s'élargit quand des gouttes plus grosses passent, près d'une purge |
| Usure visible | Sans objet ; un globe sale donne un halo asymétrique |
| Son | Aucun |
| Défaillance | Halo de même taille sur toute lampe, à toute distance : interdit (R-A21) |

L'anneau extérieur est à peine teinté de roux. À la Verrière, pas d'auréole : la lampe est un point net.

### ART-LUM-BROU-05 Film de suie sur les verres
| Champ | Valeur |
|---|---|
| Fonction | Faire vieillir chaque source dans la nuit |
| Matière | Pellicule fine cuite sur le verre chaud, 0,2 g/m² par nuit (local) |
| Cotes | Absorption 1 m²/g (local) : transmission e^(−0,2), soit 82 % à l'aube |
| Liaison | Plus épaisse sous le vent et en haut du globe |
| Mouvement | Les [phalènes de suie](../../bestiaire/menuaille/phalenes-de-suie.md) y ouvrent des arcs propres |
| Usure visible | Lampe brossée claire à côté d'une lampe brune : deux voisines diffèrent (R-A22) |
| Son | Frottement de franges d'acier |
| Défaillance | Trois nuits sans essuyage : 55 %, la rue paraît délestée |

## Montage
1. Placer le volume de strate, homogène. 2. Ajouter les nappes locales (purges, caniveaux, soupiraux), chacune attachée à son orifice (R-V04). 3. Régler les lointains avec des silhouettes modélisées : le brouillard atténue un décor, il n'en remplace aucun (R-A21). 4. Vérifier qu'environ un cinquième du cadre reste calme (R-D05).

## Pannes et réparation de fortune
Le défaut courant est le gris laiteux : ω trop haut en bas, remonter la part de suie. Des noirs bouchés à 5 m signalent une densité posée en centimètres sans la diviser par 100. Dans le monde, contre un verre givré, un Ouvré colle la burette tiède à la lanterne ; contre un œil voilé, un chiffon de mailles fines, qui raye à la longue.

## Pour la 3D
- Cycles : volume Principled, densité = β / 100 (1 unité = 1 cm, R-P03), soit 0,00098 à l'Étage de Cendre ; couleur = ω en gris ; anisotropie 0,75 (local).
- Rebonds volumiques : 0 en prévisualisation (R-P05), 2 au rendu final.
- Jeu : β et ω par boîte de strate, lus par le brouillard et les lampes des volumes cuits ; une seule table pour film et jeu (R-F12).
- Bruit de densité : ±25 % sur des cellules de 3 à 8 m (local), dérivant à la vitesse du vent.
- Détail à 10 cm : gouttes perlées sur le laiton tiède, aiguilles de givre sur le fer.

## Un détail qui raconte
Sur un pignon de l'Étage de Cendre, un rectangle propre de 40 cm sur 60 reste visible sous la suie : une affiche émaillée y a été dévissée. Les passants datent le retrait à la teinte du rectangle contre celle du mur, et deux d'entre eux se disputent sur un jour : l'un dit six, l'autre sept, et un loyer dépend de la réponse.
