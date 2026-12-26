# ENE-CHAU-FOY : Foyers et grilles

Sous-système : [Chaudière-mère](README.md). Constantes : K-N02, K-N03, K-M01 à K-M05, K-E05, K-T01. Règles : R-M01, R-M02, R-M03, R-M09, R-B03, R-V03.

## Fonction
Brûler 4,3 t de houille à l'heure sous chaque corps de chauffe, sans interruption, et laisser tomber la cendre du bon côté. 240 t/h (K-N02) partagées entre 56 foyers allumés donnent 4,29 t/h.

## Principe et calculs
Le foyer est une **grille à chaîne** : un tapis de barreaux de fonte, sans fin, qui entre chargé de houille froide à l'avant et ressort couvert de mâchefer à l'arrière. La houille s'allume sous une voûte de brique chaude, brûle en avançant et meurt au bout. Personne n'étale, sauf dans les angles.

| Grandeur | Calcul | Résultat |
|---|---|---|
| Surface de grille | 4 286 kg/h ÷ 150 kg/m²/h (local) | 28,6 m², soit 4,8 × 6 m |
| Vitesse de chaîne | 4 286 ÷ (4,8 × 0,12 m de couche × 800 kg/m³, local) | 9,3 m/h, 2,6 mm/s |
| Temps au feu | 6 m ÷ 9,3 m/h | 39 minutes |
| Air | 15 kg par kg de houille (local) | 64 t/h par foyer |
| Feu | 24 000 kJ ÷ (16 kg de gaz × 1,2 kJ/kg.K) (local) | environ 1 250 °C au-dessus du froid |

À 2,6 mm/s, la chaîne paraît immobile. Il faut regarder un barreau marqué pendant une minute pour le voir gagner la longueur d'un doigt et demi.

**Entraînement.** Un moteur à vapeur de nef tourne à 120 tr/min. Il attaque une vis sans fin à un filet sur roue de 40 dents, puis deux engrenages droits 12/84, au module 8 (a = 384 mm) et au module 20 (a = 960 mm) (K-M01, K-M02). Rapport 40 × 7 × 7 = 1 960 : le tambour de Ø 800 fait 0,061 tr/min. Pour traîner environ 20 t de chaîne et de houille avec un frottement de 0,3 (local), il faut 59 kN, soit 24 kN.m au tambour et seulement 151 W utiles. Avec la vis (45 %) et les deux trains (96 %) (K-M04), le moteur fournit 365 W.

Conséquence : **un seul gabarit peut tourner la grille à la main** (600 W de pointe, K-E05). Quand le moteur casse, on se relaie à la manivelle.

## Pièces

### ENE-CHAU-FOY-01 Chaîne à barreaux
| Champ | Valeur |
|---|---|
| Fonction | Porter la houille à travers le feu en laissant passer l'air |
| Matière | Barreaux de fonte, broches d'acier, maillons porteurs d'acier moulé |
| Cotes (mm) | Barreau 200 × 30 × 90, fente d'air 6 ; chaîne 4 800 de large, environ 14 500 développés ; pas des rangs 36 |
| Liaison | Enfilés sur des traverses ; chaque barreau se change sans ouvrir la chaîne |
| Mouvement | 2,6 mm/s ; à l'arrière, les barreaux basculent et se décollent du mâchefer un à un |
| Usure visible | Têtes rongées, barreaux neufs gris clair au milieu des anciens violacés |
| Son | Un « clac » de barreau qui retombe au renvoi, toutes les quatorze secondes |
| Défaillance | Barreau brûlé : la braise passe et tombe en pluie orange dans le cendrier |

Les barreaux ne survivent que parce qu'ils passent la moitié du temps dessous, au frais dans le courant d'air.

### ENE-CHAU-FOY-02 Train de commande
| Champ | Valeur |
|---|---|
| Fonction | Réduire 120 tr/min à un tour en seize minutes |
| Matière | Vis d'acier trempé, roue de bronze, pignons d'acier moulé, carter à trappe |
| Cotes (mm) | Roues de 672 et 1 680 au primitif ; denture 150 de large au dernier étage |
| Liaison | Bâti de fonte boulonné au radier, à gauche de chaque façade |
| Mouvement | Dernière roue presque fixe ; la vis, elle, tourne à vue derrière un regard d'huile |
| Usure visible | Flancs de dents brillants, limaille en boue au fond du carter |
| Son | Ronflement de vis, coup sourd quand une dent prend du jeu |
| Défaillance | Dent cassée au module 20 : la chaîne s'arrête, la houille brûle sur place et cuit la voûte |

La vis sans fin est autobloquante : la chaîne ne recule jamais sous son propre poids. Effort sur la dernière denture : 28 kN, soit environ 45 MPa en flexion (local), large pour de l'acier.

### ENE-CHAU-FOY-03 Manivelle de secours
| Champ | Valeur |
|---|---|
| Fonction | Faire avancer la chaîne sans moteur |
| Matière | Acier forgé, poignée folle de bronze |
| Cotes (mm) | Rayon 400 ; bout carré de 50 enfiché sur l'arbre de vis |
| Liaison | Pendue à deux crochets sur la façade ; l'accouplement du moteur se débroche |
| Mouvement | Pour 2,6 mm/s, il faudrait 120 tr/min ; à la main on en tient 40 et la grille marche au tiers |
| Usure visible | Poignée polie, crochets usés en croissant |
| Son | Cliquet de la roue de retenue, clair au milieu du grondement |
| Défaillance | Laissée enfichée au redémarrage du moteur : elle fauche l'allée |

La règle de la nef tient en une affiche émaillée : « MANIVELLE DÉPENDUE ? CRIEZ AVANT D'EMBRAYER. »

### ENE-CHAU-FOY-04 Porte de pignon
| Champ | Valeur |
|---|---|
| Fonction | Laisser le chauffeur servir les angles que la chaîne nourrit mal |
| Matière | Fonte doublée de brique, hublot de mica, contrepoids |
| Cotes (mm) | Ouverture 600 × 450, seuil à 900 du sol ; porte de 90 kg |
| Liaison | Deux par foyer, une sur chaque flanc avant, guidées en coulisses |
| Mouvement | Levée par pédale et chaîne, retombe seule quand on lâche |
| Usure visible | Seuil creusé par les pelles, peinture disparue en halo autour du cadre |
| Son | Grincement à la montée, choc à la chute, souffle du tirage entre les deux |
| Défaillance | Chaîne rompue : la porte reste fermée, l'angle s'éteint et fume noir |

Porte ouverte, à 1,5 m, un corps reçoit près de 12 kW/m² (voir le masque du [chauffeur](../../bestiaire/gabarits/chauffeurs-et-soutiers.md)). La pédale oblige à rester de côté : on ne tient pas la porte levée et la tête devant.

### ENE-CHAU-FOY-05 Voûte d'allumage
| Champ | Valeur |
|---|---|
| Fonction | Renvoyer la chaleur sur la houille froide pour qu'elle prenne |
| Matière | Briques réfractaires en arc, tirants de fer noyés |
| Cotes (mm) | Portée 4 800, flèche 500, épaisseur 230 ; couvre le premier tiers de la chaîne |
| Liaison | Sommiers d'acier refroidis par deux tubes d'eau du corps de chauffe |
| Mouvement | Aucun ; elle gonfle de quelques millimètres à la chauffe |
| Usure visible | Briques vitrifiées, stalactites de laitier sombre |
| Son | Silencieuse, puis un craquement quand on la refroidit trop vite |
| Défaillance | Brique tombée : elle coince la chaîne contre le seuil |

On la monte à la braise et on la chauffe douze jours avant la première houille, comme au premier allumage.

### ENE-CHAU-FOY-06 Trémie et guillotine de couche
| Champ | Valeur |
|---|---|
| Fonction | Garder 8 heures de houille au-dessus du foyer et régler l'épaisseur |
| Matière | Tôle rivetée de 8, rivets Ø 10 au pas de 30 (K-M06), porte-guillotine d'acier |
| Cotes (mm) | 43 m³, 34 t ; guillotine 4 800, réglable de 60 à 200 |
| Liaison | Suspendue à la charpente de nef, goulotte jusqu'à la chaîne |
| Mouvement | La guillotine monte par deux crémaillères à pignon commun, pour rester droite |
| Usure visible | Goulotte polie en miroir à l'intérieur, bosses de coups de masse dehors |
| Son | Coulée de gravier, coups de perche des soutiers |
| Défaillance | Voûte de charbon qui s'arc-boute : la trémie paraît pleine et la grille se vide |

## Montage dans l'ordre
1. Radier et cendrier, puis les deux flasques latéraux. 2. Tambours, puis la chaîne posée à plat et fermée sous le bâti. 3. Train de commande, aligné à la règle. 4. Voûte sur cintre, qu'on retire après la clef. 5. Portes et contrepoids. 6. Trémie et goulotte. 7. Trois jours de chaîne à vide, puis les douze jours de braise.

## Pannes et réparation de fortune
- **Mâchefer collé** au renvoi : on le décolle au ringard par la trappe arrière, chaîne en marche.
- **Voûte de charbon** : le soutier frappe la tôle, puis pique par le haut ; il ne monte jamais dans la trémie, qui avale qui crève la croûte.
- **Barreau fondu** : on glisse un barreau de rechange quand le trou revient à l'avant, au plus 94 minutes après (un tour complet de chaîne). En attendant, on le bouche avec un tas de mâchefer froid.
- **Cendrier plein** : 428 kg de cendre par heure et par foyer (K-N03) ; la fosse de 2 m³ en tient 1,4 t, soit un peu plus de 3 heures avant que la chaîne ne racle son propre tas. C'est là qu'on appelle le [fouisseur](../../bestiaire/rampants/fouisseur-de-cendre.md).

## Pour la 3D
- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : barreau instancié sur une courbe fermée (environ 4 000 visibles), engrenages aux modules 8 et 20, rivets.
- Niveau de détail : barreaux modélisés à moins de 10 m, carte de relief au-delà ; dents réelles sur le train, toujours.
- Animation : chaîne 2,6 mm/s avec bascule au renvoi ; vis 2 tr/s ; porte 0,6 s à la montée, 0,3 s à la chute ; braise en déplacement avec la chaîne, flamme portée vers l'arrière par le tirage.

## Un détail qui raconte
Sur la façade II-4, un barreau neuf sert de repère depuis des années : les chauffeurs de l'équipe IV le marquent d'un trait de craie à chaque début de quart. Il revient toutes les 94 minutes. À son septième retour, il reste une heure de travail. Personne n'a de cadran sur soi. La craie suffit.
