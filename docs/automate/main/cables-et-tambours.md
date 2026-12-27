# AUT-MAIN-CABLES : Câbles, tambours et moteurs de l'avant-bras

## Fonction
Six moteurs à courant continu, réunis dans une cassette sous une trappe de l'avant-bras droit, tirent les cinq doigts et écartent le pouce. La cassette s'ôte d'un bloc par quatre vis (R-M08). Elle contient aussi les pesons qui mesurent l'effort de chaque câble.

## Principe et calcul

**Réducteur.** Étage droit puis vis sans fin ; le rapport total vaut 5 × 30 = 150.

| Engrènement | Module | Dents | Entraxe a (K-M02) | Rendement (K-M04) |
|---|---|---|---|---|
| Pignon et roue droite | 0,5 | 12 et 60 | 0,5 × 72 / 2 = 18 mm | 96 % |
| Vis à un filet (q = 10) et roue | 1 | 1 et 30 | 1 × 40 / 2 = 20 mm | 45 % |

La vis est au module 1 et non 0,5 : la dent de la roue porte environ 260 N à la pince, et un module moitié la romprait (contrainte de Lewis 90 MPa au module 1, plus du triple au module 0,5).

**Autoblocage.** Angle d'hélice λ = atan(1/10) = 5,7°. Frottement acier sur bronze graissé μ = 0,12 (local), pression 14,5° (K-M03) : φ = atan(0,12 / cos 14,5°) = 7,1°. λ < φ, la roue ne peut pas entraîner la vis. Rendement tan λ / tan(λ + φ) = 44 %, conforme à K-M04. Mais près d'un foyer qui vibre, μ peut tomber à 0,05, soit φ = 3° : d'où la rondelle de frein sur l'arbre de vis (CABLES-02).

**Gaine.** Tension au tambour = T × e^(μθ), μ = 0,10 (local), T = 461 N (voir [doigts-et-phalanges.md](doigts-et-phalanges.md)).

- Poignet droit, θ = 2,0 rad : 461 × 1,22 = 563 N
- Poignet fléchi et tourné, θ = 3,1 rad : 461 × 1,36 = 629 N

Rupture du câble 1 000 N (local) : sécurité 1,8, puis 1,6. À consigne égale au tambour, le poignet plié ne donne que 124 N au patin au lieu de 140. Le chauffeur redresse son poignet avant une prise lourde.

**Couple.** Tambour r = 7 mm : C = 563 × 0,007 = 3,94 N·m. Moteur : 3,94 / (150 × 0,96 × 0,45) = 0,061 N·m.

**Moteur** (local) : 24 V, 6 000 tr/min à vide, 0,14 N·m au blocage, constante 0,038 N·m/A, courant à vide 0,15 A. À 0,061 N·m : 3 390 tr/min, 1,74 A, 22 W utiles pour 42 W absorbés.

**Course.** Le câble fait 36,8 mm dans le doigt, s'allonge de T × L / (E × A) = 563 × 420 / (100 000 × 0,565) = 4,2 mm, et le peson cède de 3,0 mm. Total 44 mm = 2π × 7 : **un tour de tambour ferme un doigt**.

**Temps et énergie.** Course libre : 29 mm/s, 1,3 s ; mise en tension : 0,3 s ; total 1,6 s. Un doigt consomme 15 J par fermeture chargée, la main 74 J, soit 0,021 Wh. À 100 fermetures par heure : 2,1 W en moyenne sur les 45 W moteurs (K-E11). Pointe des cinq : 210 W et 8,7 A pendant 0,3 s. Tenir ne coûte rien.

**Protection.** Au blocage, le moteur donnerait 0,14 × 150 × 0,96 × 0,45 = 9,1 N·m au tambour, soit 1 300 N : le câble casserait. Un limiteur à friction patine à 4,9 N·m (700 N).

Les six voies sont gravées I, M, A, E, P (flexion du pouce) et O (opposition).

## Pièces P4

### AUT-MAIN-CABLES-01 Moteur de doigt (six)
| Champ | Valeur |
|---|---|
| Fonction | Donner le couple d'une voie, dans les deux sens par inversion du courant |
| Matière | Carcasse laiton, aimants d'acier, induit en cuivre guipé d'amiante, balais de charbon |
| Cotes (mm) | Ø 28 × 45 ; arbre Ø 7, pignon z = 12 taillé en bout ; 180 g |
| Liaison | Bride à deux vis fendues sur la platine ; coupe-circuit à bilame en série (2,5 A pendant 3 s) |
| Mouvement | 3 400 à 5 900 tr/min |
| Usure visible | Poussière noire sous le collecteur, carcasse irisée par la chaleur |
| Son | Ronflement aigu qui baisse d'un ton à la prise |
| Défaillance | Contact de seuil collé : le moteur bloque, dissipe 90 W, le bilame claque, le doigt reste où il est |

### AUT-MAIN-CABLES-02 Vis sans fin, frein et butée à billes
| Champ | Valeur |
|---|---|
| Fonction | Deuxième étage, maintien de la pose, prise de la clé de secours |
| Matière | Vis d'acier au creuset trempé ; rondelle élastique de freinage ; billes d'acier |
| Cotes (mm) | d = 10 ; pas 3,14 ; longueur filetée 20 ; bout carré de 9 ; butée à billes Ø 3 pour 263 N axiaux |
| Liaison | Porte la roue droite z = 60 (d = 30) ; deux paliers bronze |
| Mouvement | 30 tours par tour de tambour |
| Usure visible | Filet poli d'un seul flanc, carré brillant des coups de clé |
| Son | Chuintement gras |
| Défaillance | Frein détendu : sous la vibration, la poigne se desserre par à-coups |

### AUT-MAIN-CABLES-03 Roue à vis et limiteur à friction
| Champ | Valeur |
|---|---|
| Fonction | Entraîner le tambour ; patiner avant que le câble casse |
| Matière | Bronze phosphoreux ; disques d'acier serrés par une rondelle élastique |
| Cotes (mm) | m = 1, z = 30, d = 30, largeur 8 ; réglage à 4,9 N·m, écrou à créneaux |
| Liaison | Folle sur l'arbre du tambour, liée à lui par les seuls disques |
| Mouvement | 23 à 39 tr/min |
| Usure visible | Poudre brune de friction autour de l'écrou |
| Son | Long grognement quand il patine |
| Défaillance | Écrou desserré : le doigt cède sous la charge |

### AUT-MAIN-CABLES-04 Tambour d'un tour
| Champ | Valeur |
|---|---|
| Fonction | Enrouler 44 mm de câble en une seule couche |
| Matière | Bronze phosphoreux, gorge en hélice |
| Cotes (mm) | r = 7 à l'axe du câble ; largeur 8 ; pas de gorge 1,6 ; 1,5 tour taillé |
| Liaison | Claveté sur l'arbre Ø 5 ; boule sertie logée dans une fente ; galet presseur à lame |
| Mouvement | 0 à 360° |
| Usure visible | Gorge dorée, galet taché de graisse |
| Son | Clic du câble qui se recale |
| Défaillance | Galet perdu : le câble saute de gorge et mord sur lui-même, doigt bloqué à mi-course |

### AUT-MAIN-CABLES-05 Câble 7 × 19
| Champ | Valeur |
|---|---|
| Fonction | Traction, du tambour à la médiane |
| Matière | Acier au creuset, 133 fils |
| Cotes (mm) | Ø 1,2 ; section métallique 0,57 mm² ; 420 ; rapport poulie/câble de 12 au tambour à 27 à la MCP |
| Liaison | Embouts sertis aux deux bouts, sans épissure au milieu |
| Mouvement | Coulisse de 44 mm |
| Usure visible | Fils rompus hérissés près du tambour, là où la courbe est la plus serrée |
| Son | Grincement aigu quand un fil accroche |
| Défaillance | Rupture, cinglement contre la tôle ; à changer vers 20 000 fermetures (local) |

### AUT-MAIN-CABLES-06 Gaine de laiton en deux états
| Champ | Valeur |
|---|---|
| Fonction | Guider le câble et porter la réaction en compression, ce qui rend la prise indépendante de la longueur du trajet |
| Matière | Tube laiton dans l'avant-bras et la paume ; spirale de laiton écroui à spires jointives au poignet |
| Cotes (mm) | Ø 4,5 extérieur, 1,6 intérieur ; boucle de rayon minimal 25 |
| Liaison | Embouts brasés ; butée avant sur la paume, butée arrière flottante sur le peson |
| Mouvement | La boucle se tord avec le poignet (±90°) sans déplacer le câble |
| Usure visible | Spires écartées à l'extérieur de la boucle, vert-de-gris aux brasures |
| Son | Froissement de ressort à chaque rotation |
| Défaillance | Spirale écrasée : câble coincé, limiteur qui grogne |

### AUT-MAIN-CABLES-07 Peson de gaine
| Champ | Valeur |
|---|---|
| Fonction | Lire la tension sans couper le câble : la gaine pousse avec la même force que le câble tire |
| Matière | Seize rondelles-ressorts en opposition, fourreau laiton à fenêtre |
| Cotes (mm) | Rondelles 12,5 × 6,2 × 0,7 ; 3,0 de course à 563 N ; levier d'aiguille × 8 |
| Liaison | Entre la butée arrière de gaine et la platine ; trois lames de contact réglables |
| Mouvement | Sur la voie I, contacts à 1,0, 2,1 et 3,0 mm : 200, 400 et 563 N au tambour, soit environ 45, 95 et 140 N au patin |
| Usure visible | Graduations usées là où l'aiguille revient toujours |
| Son | Tic de chaque contact |
| Défaillance | Rondelle fendue : l'aiguille saute, le doigt serre trop peu |

### AUT-MAIN-CABLES-08 Platine et trappe de cassette
| Champ | Valeur |
|---|---|
| Fonction | Porter six voies sur deux faces, trois par trois, et les montrer |
| Matière | Fer noirci ; trappe laiton, verre de mica sur les aiguilles |
| Cotes (mm) | 140 × 100 × 75 ; 1,9 kg complète (local) |
| Liaison | Quatre vis Ø 5 à tête carrée sur le bâti d'avant-bras ; deux barrettes 24 V |
| Mouvement | Fixe ; six aiguilles montent derrière le mica |
| Usure visible | Mica jauni, suie aux angles, plaque de propriété (R-S02) |
| Son | La tôle résonne et amplifie les moteurs |
| Défaillance | Trappe voilée : la cendre entre et se mêle à la graisse |

## Montage dans l'ordre
1. Visser moteurs et paliers sur la platine, poser vis, butées et freins.
2. Monter roues, limiteurs et tambours ; régler chaque limiteur au levier pesé.
3. Empiler les rondelles, enfiler gaine puis câble, loger la boule au tambour.
4. Accrocher l'embout au doigt, tendre à 20 N, caler l'aiguille à zéro.
5. Régler les trois contacts sous des poids étalons, graisser, fermer.

## Pannes et réparation de fortune
- Câble rompu : un câble de rechange roulé dans la trousse se pose en dix minutes ; sans lui, on raboute par deux manchons et le doigt perd la fin de sa course.
- Moteur mort : passer le moteur de l'auriculaire à la voie de l'index, ils sont identiques.
- Batterie vide, main fermée : la clé carrée de 9 mm (celle de K-E14). Cinq tours ôtent la force, trente ouvrent le doigt.

## Pour la 3D
Générateurs d'engrenages, de vis, de tambour et de gaine spiralée ([generateurs-parametriques.md](../../production/pipeline/generateurs-parametriques.md), R-P04). Animer par fermeture : tambour 360°, vis 30 tours, pignon 150 tours (flou permis), aiguille 0 à 24 mm. La roue droite tourne à l'inverse du pignon (R-M03).

## Un détail qui raconte
Sur la fenêtre du médius, un trait de peinture blanche marque le deuxième contact. L'équipe de quart y a appris à lire le 0417 : un [outil se tient à 40 N](capteurs-de-toucher.md) ; quand l'aiguille passe le trait, 95 N, il est en colère.
