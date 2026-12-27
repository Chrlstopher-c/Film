# ART-LUM-VAP : Vapeur animée

Sous-système : [lumière et atmosphère](README.md). Constantes : K-V04, K-E03, K-E06, K-N06, K-T02, K-T03, K-C06. Règles : R-V04, R-M09, R-M10, R-D03, R-F03.

## Fonction
Donner à chaque nuage son orifice, sa masse d'eau, sa vitesse, sa taille finale et sa durée, pour qu'on lise la température de l'air et la pression de la source.

## Principe et calcul
La vapeur sèche est invisible : il reste 5 à 30 mm (local) transparents au ras d'un trou. Le blanc est fait de gouttes condensées, et il disparaît quand elles ont trouvé assez d'air pour s'évaporer.

**Volume final d'une bouffée.** V = m / (ρ × Δq), avec m la masse d'eau émise, ρ la masse de l'air et Δq ce que 1 kg d'air peut encore prendre : (1 − HR) × w_sat(T). Rayon r_f = (3V / 4π)^(1/3).

| Air (température et humidité locales) | Δq (g/kg) | Couronne 0,3 g | Coup de piston 1,6 g | Purge 0,3 kg |
|---|---|---|---|---|
| −25 °C, 80 % | 0,10 | 0,8 m | 1,4 m | 8,0 m |
| −9 °C, 80 % (K-V04) | 0,38 | 0,5 m | 0,9 m | 5,2 m |
| Cendre, −5 °C, 95 % | 0,13 | 0,75 m | 1,3 m | 7,5 m |
| Presses, +4 °C, 70 % | 1,5 | 0,33 m | 0,60 m | 3,3 m |
| Verrière, 22 °C, 40 % | 10 | 0,18 m | 0,32 m | 1,8 m |
| Devant un foyer, 40 °C, 20 % | 39 | 0,12 m | 0,21 m | 1,2 m |

L'air saturé d'en bas garde les nuages : le brouillard s'entretient lui-même.

**Durée.** T = r_f / (0,2 U), U étant le vent (local). Par 2 m/s : 2 s pour une bouffée de piston à −9 °C.

**Loi d'animation.** r(t) = r_f × √(t/T). Eau encore condensée : m(1 − (r/r_f)³). Extinction : β = 1,5 × eau / (ρ_eau × 5 µm × volume). Pour la bouffée de piston : β = 2,5 par mètre à r = 0,35 m (blanc opaque), 0,1 à r = 0,77 m (voile). Le nuage se troue par les bords ; il ne fond pas uniformément.

**Jet.** Vitesse sur l'axe u = 6,2 × u₀ × d / x, d étant le diamètre corrigé de la densité. Le jet se couche quand u rejoint le vent.

## Unités

### ART-LUM-VAP-01 Bouffée d'échappement
| Champ | Valeur |
|---|---|
| Fonction | Dire l'effort : cheminée de fer du 0417 (K-C06) |
| Matière | 1,6 g par coup : un coup par seconde au travail, trois à pleine force, soit 4,75 g par seconde (K-E03, K-E06) |
| Cotes | Orifice Ø 20 ; r_f 0,9 m à −9 °C |
| Liaison | Clapet de [cheminée](../../automate/vapeur-et-echappement/cheminees-dorsales.md) |
| Mouvement | 62 m/s à 20 cm, 12 m/s à 1 m en crête ; couché vers 1 m par 2 m/s de vent ; monte à 0,5 m/s tant qu'il est blanc |
| Usure visible | Givre en collerette, traînée grasse sur le capot |
| Son | Aboiement bref, puis chapeau qui retombe |
| Défaillance | Segment fuyard : souffle continu et gris entre les coups |

Deux bouffées restent visibles derrière lui au travail, six ou sept à pleine force : on compte ses coups de piston dans le dos.

### ART-LUM-VAP-02 Haleine de couronne
| Champ | Valeur |
|---|---|
| Fonction | Dire la chaleur de l'esprit (K-T03) |
| Matière | Au plus 60 g/h (K-T02), en prises d'environ 0,3 g |
| Cotes | Cinq émetteurs sur le [crâne](../../automate/tete/couronne-et-chemise-d-eau.md) ; r_f 0,5 m |
| Liaison | Pointeau de la chemise d'eau |
| Mouvement | Fils lents, 1 à 2 m/s (local), qui s'enroulent derrière la tête |
| Usure visible | Calcaire clair autour d'un seul tube si l'eau est mauvaise |
| Son | Soupir très bas |
| Défaillance | Réservoir sec : plus rien, et c'est le signe le plus grave |

Les cinq fils ne partent jamais ensemble avec la même force : ceux de fer, plus hauts, sortent les premiers du capot d'ombre.

### ART-LUM-VAP-03 Bouche à purge
| Champ | Valeur |
|---|---|
| Fonction | Rejeter le condensat d'une Veine à 10 bar (K-N06) |
| Matière | 2 kg d'eau par coup, dont 0,3 kg en vapeur |
| Cotes | Grille 1 200 × 800 ; r_f 7,5 m en air de Cendre |
| Liaison | Purgeur à flotteur, toutes les quatre minutes (local) |
| Mouvement | Départ vertical vers 2 m/s, chapeau qui s'enroule, arrêt vers 5 m, puis nappe au sol |
| Usure visible | Barreaux polis, liseré de givre |
| Son | Toux, long souffle |
| Défaillance | Flotteur collé : colonne permanente, facturée au quartier |

C'est l'escamotage naturel du décor : un corps disparaît 8 s derrière elle. La coupe de montage peut s'y cacher.

### ART-LUM-VAP-04 Fuite de Veine
| Champ | Valeur |
|---|---|
| Fonction | Montrer une panne (R-M09) et une perte d'argent |
| Matière | Trou de 10 mm : 411 kg/h ([purges et fuites](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md)) |
| Cotes | Jet transparent de 30 mm, puis panache de 40 m par 2 m/s à −9 °C, 15 m par 15 m/s |
| Liaison | Toujours un joint, une rivure ou un piquage identifiable |
| Mouvement | Jet à vitesse du son au trou, turbulent, rabattu ensuite par le vent |
| Usure visible | Calorifuge gorgé et pendant, stalactites sous le vent, sol brun |
| Son | Sifflement continu couvrant la parole à 10 m |
| Défaillance | Collier boulonné trop court : le jet se divise en éventail |

### ART-LUM-VAP-05 Panaches des sept cheminées
| Champ | Valeur |
|---|---|
| Fonction | Repère de la ville et girouette de chaque plan large |
| Matière | Fumées à 200 °C et 4,8 kg d'eau par seconde par cheminée (local) |
| Cotes | Ø 5,2 m à la bouche ; blanc sur 200 m à −9 °C par vent de 3 m/s, 400 m à −25 °C |
| Liaison | [Cheminées](../../energie/chaudiere-mere/cheminees-et-tirage.md) de 240 m (K-V03) |
| Mouvement | Sortie à 9,6 m/s ; montée de 380 m par vent de 3 m/s, 140 m par 8 m/s (formule de Briggs) ; part vers l'est |
| Usure visible | Cœur brun-gris sous le blanc, retombée à l'est |
| Son | Grondement dans le sol |
| Défaillance | Grille en panne : une cheminée fume noir, les six autres restent claires |

Les sept sont parallèles par vent établi et jamais identiques : la charge des foyers change leur débit.

### ART-LUM-VAP-06 Coup de sifflet
| Champ | Valeur |
|---|---|
| Fonction | Rendre visible une relève, de 5 h 15 à 6 h 30 |
| Matière | Environ 10 g par seconde de sifflet (LAN-SIG) |
| Cotes | r_f 1,7 m par seconde de souffle à −9 °C |
| Liaison | Sifflet à tube fermé sur conduite |
| Mouvement | Panache droit qui part avec le son et dure après lui |
| Usure visible | Corps du sifflet verdi, glaçon à la lèvre |
| Son | Le blanc se voit avant qu'on entende : 0,3 s d'écart à 100 m |
| Défaillance | Clapet gelé : un voisin frappe, le coup part en retard et en deux jets |

## Montage
1. Poser l'orifice sur la pièce. 2. Choisir l'air dans le tableau. 3. Caler l'émission sur le cycle mécanique, clapet ou flotteur. 4. Appliquer le vent du plan, commun à tous les nuages. 5. Retirer tout nuage dont on ne montre pas l'origine (R-V04).

## Pannes et réparation de fortune
À l'image, la faute courante est la fumée qui grossit sans pâlir : appliquer la perte d'eau. Dans la ville, une fuite s'aveugle avec un collier et une toile goudronnée, qui tient une nuit et siffle au matin.

## Pour la 3D
Bouffées instanciées : volume à bruit sur une sphère déformée, rayon et densité pilotés par les lois ci-dessus (densité de Cycles = β / 100). Simulation de fluide réservée au gros plan, cuite ([rendu](../../production/pipeline/rendu-et-budgets.md)). Jeu : plans orientés face caméra, mêmes rayons et durées, huit au plus par source (local). Douze mouvements par plan large (R-D03) : deux ou trois peuvent être des nuages, pas davantage.

## Un détail qui raconte
Un Postier a laissé sa purge goutter sous le bras d'injection tout l'hiver. La stalagmite a atteint la hauteur d'un genou de gabarit, et les habitués la contournent sans regarder. Un client nouveau bute dedans : la file sait qu'il n'est pas d'ici.
