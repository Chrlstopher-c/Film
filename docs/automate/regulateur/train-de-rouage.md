# AUT-REG-ROUAGE : Train de rouage

Sous-système : [Régulateur](README.md).

## Fonction
Le train porte le couple du [barillet](barillet-et-remontage.md) jusqu'à l'[échappement](echappement-et-balancier.md) en multipliant sa vitesse par 3 000. Son troisième arbre tourne à un tour par minute exactement : c'est la référence de temps que consulte le [différentiel de cadence](cahier-de-cames.md) et qui fait tourner les cylindres de la série VII.

## Principe et calculs
Module 0,5 pour les deux premiers engrènements, qui portent le couple ; module 0,3 pour les deux derniers (K-M01). Entraxes selon K-M02. Pignons de 12 dents au moins (K-M03). Tous les arbres sont parallèles à l'axe des tempes : par le hublot droit, on voit les roues de face.

| Engrènement | Roue menante | Pignon mené | Module | Rapport | Vitesse de l'arbre mené | Entraxe |
|---|---|---|---|---|---|---|
| Barillet → A1 | 96 | 12 | 0,5 | 8 | 1,6 tr/h | 27,0 mm |
| A1 → A2 | 90 | 12 | 0,5 | 7,5 | 12 tr/h | 25,5 mm |
| A2 → A3 | 80 | 16 | 0,3 | 5 | 60 tr/h | 14,4 mm |
| A3 → A4 | 120 | 12 | 0,3 | 10 | 600 tr/h | 19,8 mm |

Barillet : 0,2 tr/h, un tour en 5 h, six tours en 30 h (K-E13).
Produit : 8 × 7,5 × 5 × 10 = **3 000**, et 0,2 × 3 000 = **600 tr/h**, soit 10 tr/min. Avec 15 dents et 30 alternances par tour : 600 × 30 = **18 000 alternances/h** (K-C05).

**Sens** (R-M03), vus du hublot droit : barillet horaire, A1 antihoraire, A2 horaire, A3 antihoraire, A4 horaire. Chaque roue n'a qu'un menant et au plus une prise de force : aucun triangle bloqué.

**Puissance.** L'échappement demande 0,97 mW. Quatre engrènements à 96 % (K-M04) : 0,97 / 0,849 = 1,14 mW. Le différentiel prélève 0,03 mW (local). Total **1,17 mW**, soit 127 J en 30 h. Couple moyen au barillet : P / ω = 1,17 · 10⁻³ / 3,49 · 10⁻⁴ = **3,36 N·m**.

**Résistance.** Au couple maximal de 4,75 N·m, l'effort sur la première denture (d = 48) vaut 198 N. Avec un pignon large de 6 mm, la contrainte au pied est σ = F / (b m Y) = 198 / (6 × 0,5 × 0,25) = **264 MPa**, acceptable pour l'acier au creuset. Avec 96 dents de module 0,3 sur 4 mm, elle monterait à 1 100 MPa : voilà les deux modules.

**Le souvenir coûte du temps.** Quand le peigne des cylindres VII est abaissé, le frottement ajoute 0,29 mW (local). La réserve tombe au rythme de 30 × 1,17 / 1,46 = **24 h**. Se souvenir use le ressort.

## Pièces

### AUT-REG-ROUAGE-01 Roue de sortie du barillet
| Champ | Valeur |
|---|---|
| Fonction | Sortir le couple du tambour |
| Matière | Bronze phosphoreux forgé à froid |
| Cotes (mm) | 96 dents, m 0,5, d = 48, extérieur 49, épaisseur 4 |
| Liaison | Six vis fendues sur la joue du tambour, coaxiale |
| Mouvement | 1 tour en 5 h |
| Usure visible | Un seul flanc poli ; trois dents plus mates, refaites à la lime après une casse |
| Son | Craquement unique quand le jeu se rattrape, toutes les quelques minutes |
| Défaillance | Dent arrachée : le ressort lâche jusqu'à la dent suivante, rafale de tics, sursaut de tout le corps |

### AUT-REG-ROUAGE-02 Mobile A1
| Champ | Valeur |
|---|---|
| Fonction | Premier et deuxième engrènements |
| Matière | Pignon taillé dans l'arbre en acier au creuset ; roue en laiton 70/30 à cinq bras |
| Cotes (mm) | Pignon 12 dents m 0,5 (d = 6, large 6) ; roue 90 dents (d = 45, épaisse 2) ; pivots Ø 2 |
| Liaison | Roue rivée sur une portée de l'arbre ; pivots entre platine et pont |
| Mouvement | 1,6 tr/h, antihoraire |
| Usure visible | Huile noircie dans les ailes du pignon |
| Son | Inaudible |
| Défaillance | Rivure desserrée : la roue patine, l'heure se perd sans bruit, gestes de plus en plus tardifs |

### AUT-REG-ROUAGE-03 Mobile A2
| Champ | Valeur |
|---|---|
| Fonction | Passage du module 0,5 au module 0,3 |
| Matière | Pignon acier, roue laiton |
| Cotes (mm) | Pignon 12 dents m 0,5 (d = 6) ; roue 80 dents m 0,3 (d = 24, épaisse 1,2) ; pivots Ø 1,2 |
| Liaison | Même arbre, deux étages décalés de 3 mm |
| Mouvement | 12 tr/h, horaire |
| Usure visible | Anneau brun sur la platine sous le pignon |
| Son | Inaudible |
| Défaillance | Pivot grippé : arrêt complet avec un ressort plein, mort apparente réparable |

### AUT-REG-ROUAGE-04 Mobile A3, roue de l'heure
| Champ | Valeur |
|---|---|
| Fonction | Donner le temps : un tour par minute |
| Matière | Arbre acier, roue laiton, pignons rapportés |
| Cotes (mm) | Pignon 16 dents m 0,3 (d = 4,8) ; roue 120 dents (d = 36) ; pignon conique 30 dents m 0,3 vers le différentiel ; pignon 12 dents vers une roue de 25 des cylindres (a = 5,55) |
| Liaison | Pont propre en laiton, côté hublot |
| Mouvement | 1 tr/min, antihoraire ; cylindres à 12/25 = 0,48 tr/min |
| Usure visible | Un trait rouge d'émail sur un bras : on vérifie le 0417 en le chronométrant |
| Son | Léger ronronnement de la prise conique |
| Défaillance | Conique débrayée : le différentiel ne voit plus passer le temps et coupe le moteur ; éveillé, immobile |

### AUT-REG-ROUAGE-05 Arbre A4 d'échappement
| Champ | Valeur |
|---|---|
| Fonction | Mener la roue d'échappement |
| Matière | Acier au creuset trempé, revenu paille |
| Cotes (mm) | Pignon 12 dents m 0,3 (d = 3,6, large 2,5) ; pivots Ø 0,6 |
| Liaison | Pierres d'agate serties dans la platine et un pont |
| Mouvement | 600 tr/h, horaire, par sauts |
| Usure visible | Pivots rayés si l'huile contient de la cendre |
| Son | Couvert par l'échappement |
| Défaillance | Aile de pignon cassée : arrêt une fois sur 12, au même point |

### AUT-REG-ROUAGE-06 Cage à platines
| Champ | Valeur |
|---|---|
| Fonction | Tenir les cinq entraxes à 0,02 près |
| Matière | Laiton 70/30, piliers d'acier ; paliers en bronze phosphoreux |
| Cotes (mm) | Deux platines 120 × 90 × 3, quatre piliers Ø 6 × 18 |
| Liaison | Trois silentblocs de laine de laitier en boîtier sur la flasque de crâne |
| Mouvement | Fixe |
| Usure visible | Trous de vis refaits au taraud, grain d'étirage, poinçon de série |
| Son | Résonne : la cage est la caisse du tic |
| Défaillance | Platine voilée par un coup : un entraxe serre, arrêt par temps froid seulement |

## Montage
1. Chasser les paliers, contrôler au calibre les entraxes 27,0 ; 25,5 ; 14,4 ; 19,8.
2. Poser barillet, A1, A2, A3, A4 sur la platine arrière, dans cet ordre.
3. Présenter la platine avant, engager les pivots un à un à la brucelle, serrer les piliers.
4. Vérifier à la pince qu'un effort sur le tambour fait filer A4 librement, ancre absente.
5. Huiler les pivots, jamais les dentures de module 0,3.

## Pannes et réparation de fortune
- Cendre dans les dents : soufflet, puis brosse de fils de laiton.
- Dent de roue cassée : une goupille d'acier plantée et limée au profil tient quelques semaines.
- Arrêt inexpliqué : faire jouer chaque arbre ; celui qui n'a plus de jeu est le coupable.

## Pour la 3D
- Générateur d'engrenages partagé (R-P04) avec m, z, épaisseur, nombre de bras ; angle 14,5° (K-M03).
- Animation : un seul paramètre, l'angle de A4 ; les autres s'en déduisent par ÷10, ÷50, ÷375, ÷3 000 avec signes alternés. À l'image, seuls A4 et A3 bougent visiblement ; A1 et le barillet sont immobiles à l'échelle d'un plan.
- Détail à 10 cm : traits de fraise, huile aux pivots, poinçons.

## Un détail qui raconte
Le pont de A3 porte deux poinçons superposés : « VII » frappé droit, et dessous un « III » meulé qui reparaît en lumière rasante. La pièce a servi avant. La Fonderie l'a comptée neuve dans la dette de naissance (K-A08).
