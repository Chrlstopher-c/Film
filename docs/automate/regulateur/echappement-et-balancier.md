# AUT-REG-ECHAP : Échappement et balancier

Sous-système : [Régulateur](README.md).

## Fonction
Le balancier découpe le temps du 0417 : 18 000 alternances par heure (K-C05). L'échappement lui rend, à chaque alternance, l'énergie perdue dans l'air et les pivots, et ne laisse avancer le [train](train-de-rouage.md) que d'un demi-pas de dent. Tout ce qui dans la tête doit arriver à l'heure prend son heure ici.

## Principe et calculs
Une oscillation vaut deux alternances : 18 000 / 2 / 3 600 = **2,5 Hz**, période 0,40 s, cinq tics par seconde.

| Grandeur | Formule | Résultat |
|---|---|---|
| Inertie (m = 4 g, rayon de giration 24 mm, local) | I = m r² | 2,30 · 10⁻⁶ kg·m² |
| Raideur du spiral | κ = I (2πf)² | 5,68 · 10⁻⁴ N·m/rad |
| Énergie à 250° d'amplitude (local) | E = κ θ² / 2 | 5,41 mJ |
| Perte par oscillation, Q = 250 (local) | ΔE = 2π E / Q | 136 µJ |
| Puissance au balancier | ΔE × f | 0,34 mW |
| À la roue d'échappement, rendement 35 % (local) | 0,34 / 0,35 | 0,97 mW |
| Couple sur la roue à 10 tr/min | P / ω | 0,93 mN·m |

La roue a 15 dents. Chaque dent passe par les deux palettes, une oscillation entière : 15 × 2 = **30 alternances par tour**, 18 000 / 30 = 600 tr/h. À chaque tic la roue avance de 12°, soit la moitié des 24° d'une dent.

**Amplitude et cadence.** Le couple du ressort varie du simple au double. La cadence ne change presque pas, l'amplitude si : de l'ordre de 290° ressort plein, 200° en fin de course (θ croît comme la racine du couple). Un mécanicien lit la réserve au hublot sans ouvrir.

**Chaleur.** Avec une jante pleine en laiton et un spiral d'acier, la marche varierait de ½ (−2,04 · 10⁻⁴ − 3,8 · 10⁻⁵) × 86 400 = **−10,5 s par jour et par degré**, soit 7 minutes par jour entre 20 et 60 °C. La jante est donc bimétallique et coupée : acier dedans, laiton dehors. En chauffant, les deux bras se referment, l'inertie baisse et compense le spiral qui mollit. Au-delà de 60 °C (K-T01), le bout des bras, déjà déplacé d'environ 1,3 mm (local), approche le coq, la compensation n'est plus linéaire, l'huile quitte les pivots : la marche s'emballe puis accroche. C'est le dérèglement de l'esprit.

**La dernière minute.** Quand le ressort bute, le balancier garde son élan : environ (2Q / ω) × ln(204/30) = **61 s** avant de passer sous 30° (local), trop peu pour l'ancre. Un coup de clé dans ce délai sauve le 0417. Passé ce délai, il est mort au sens de Hautfourneau.

## Pièces

### AUT-REG-ECHAP-01 Balancier compensé
| Champ | Valeur |
|---|---|
| Fonction | Fixer la période de 0,40 s |
| Matière | Jante laiton 70/30 brasée sur acier au creuset (K-M07), deux bras, coupés |
| Cotes (mm) | Ø 56 ; jante 1,2 × 3 ; rayon de giration 24 ; 12 vis de masse Ø 2 |
| Liaison | Moyeu chassé sur un axe Ø 2 à pivots Ø 0,4, goupillé |
| Mouvement | ±250° nominal, 1,9 m/s à la jante |
| Usure visible | Fentes des vis mâchées, chaque postier a son tournevis |
| Son | Un froissement d'air, audible à 10 cm |
| Défaillance | Pivot cassé sur un choc : la jante tombe contre le coq, silence immédiat |

### AUT-REG-ECHAP-02 Spiral à courbe relevée
| Champ | Valeur |
|---|---|
| Fonction | Ramener le balancier, imposer κ |
| Matière | Acier au creuset bleui |
| Cotes (mm) | 13 spires, Ø ext. 20, lame 0,08 × 0,5 (local), dernière spire relevée |
| Liaison | Virole sur l'axe, piton pincé au coq par vis fendue (K-M05) |
| Mouvement | S'ouvre et se ferme concentriquement |
| Usure visible | Bleu viré au paille sur la spire externe, trace d'une surchauffe ancienne |
| Son | Muet ; un tintement si deux spires se collent |
| Défaillance | Spires collées par l'huile : le spiral se raidit, les tics doublent de vitesse, l'Ouvré s'agite |

### AUT-REG-ECHAP-03 Roue d'échappement
| Champ | Valeur |
|---|---|
| Fonction | Donner l'impulsion, avancer le train d'un demi-pas |
| Matière | Acier au creuset trempé ; profil propre à l'échappement, hors modules d'engrenage |
| Cotes (mm) | 15 dents en massue, Ø 14, épaisseur 0,4 (local) |
| Liaison | Chassée sur l'arbre 4 avec son pignon de 12 dents |
| Mouvement | 10 tr/min, par sauts de 12° |
| Usure visible | Talons des dents polis miroir |
| Son | Le tic sec |
| Défaillance | Dent ébréchée : un tic sur 30 sonne creux, toutes les 6 s, puis accrochage |

### AUT-REG-ECHAP-04 Ancre et palettes
| Champ | Valeur |
|---|---|
| Fonction | Bloquer, libérer, pousser |
| Matière | Ancre d'acier ; palettes d'agate serties au brunissoir, sans colle |
| Cotes (mm) | Longueur 16 ; palettes 1,5 × 0,6 ; levée 52° au balancier (local) |
| Liaison | Sur tige Ø 0,8, pivots en bronze phosphoreux ; deux goupilles limitent sa course |
| Mouvement | Bascule d'environ 10° |
| Usure visible | Cran brillant sur la palette de sortie |
| Son | Le second timbre du tic-tac, plus grave |
| Défaillance | Palette desserrée par un choc : la roue file, le doigt du différentiel s'affole, gestes précipités |

### AUT-REG-ECHAP-05 Coq et pare-chute
| Champ | Valeur |
|---|---|
| Fonction | Porter le pivot côté hublot et l'amortir pendant les chocs de la marche |
| Matière | Coq en laiton ; pare-chute à lame d'acier sous chaque pivot, pierre d'agate |
| Cotes (mm) | Coq 34 × 12 × 2,5 ; lame 0,25 ; débattement 0,15 |
| Liaison | Deux vis fendues M2 et deux pieds de centrage sur la platine |
| Mouvement | La lame cède puis revient |
| Usure visible | Numéro de série et « Propriété de la Fonderie » (R-S02), lisibles à travers le hublot |
| Son | Un « ting » à chaque coup sur la tête |
| Défaillance | Lame cassée : le choc suivant brise le pivot |

### AUT-REG-ECHAP-06 Raquette et vis de marche
| Champ | Valeur |
|---|---|
| Fonction | Allonger ou raccourcir la partie libre du spiral pour régler la marche |
| Matière | Acier bleui, vis micrométrique en laiton |
| Cotes (mm) | Raquette 18 ; vis au pas de 0,35 ; cadran gravé « R » et « A » |
| Liaison | Serrée à frottement sur le coq |
| Mouvement | ±15°, corrige jusqu'à 3 min par jour (local) |
| Usure visible | Rayures autour du repère : réglée cent fois |
| Son | Muet |
| Défaillance | Raquette folle : la marche saute à chaque secousse |

## Montage
1. Chasser les pierres de la platine et du coq, poser les pare-chutes.
2. Poser la roue d'échappement et son pont, puis l'ancre ; vérifier que l'ancre tombe d'un côté et de l'autre.
3. Équilibrer le balancier à blanc sur deux lames d'agate, vis par vis.
4. Poser le spiral, puis le coq ; régler le repère pour que l'ancre soit au milieu au repos.
5. Une goutte d'huile minérale fine sur les palettes et chaque pierre.
6. Remonter de 2 tours, comparer à une [horloge publique](../../bestiaire/fixes/horloges-publiques.md) pendant une heure.

## Pannes et réparation de fortune
- Huile figée par le gel (K-V04) : amplitude courte, départ difficile. Tête contre une conduite capillaire dix minutes.
- Spiral collé : bain de pétrole, séchage à l'air chaud.
- Pivot cassé sans horloger : aucune réparation tenable. Les [Souffleurs](../../societe/factions/souffleurs.md) gardent des balanciers prélevés avant la refonte.

## Pour la 3D
- Générateurs : roue et ancre par profil paramétrique, spiral à pas constant avec spire relevée ([générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Détail : à 10 cm, angles polis des palettes, coupures de la jante, gravure du coq.
- Animation : sinusoïde à 2,5 Hz, amplitude pilotée par la réserve ; à 24 images/s, 9,6 images par période, flou de mouvement obligatoire sur les vis. Roue : saut de 12° toutes les 0,2 s.

## Un détail qui raconte
La 7e vis de la jante est en fer noir. Une vis de laiton avait été perdue au montage des deux moitiés ; l'assembleur l'a remplacée par une vis prise sur le balancier retiré de la série III, puis l'a limée jusqu'au même poids. Il reste de l'autre horloge ce dixième de gramme, qui passe cinq fois par seconde devant le hublot.
