# ART-SON-SIGN : Signature sonore du 0417

Sous-système : [Son et mouvement](README.md).

## Fonction
Faire reconnaître le 0417 sans le voir, et dire son état : réserve, charge, froid, et laquelle des deux moitiés agit.

## Principe et calculs
**Une bande par organe.** Sous 100 Hz, les chocs de la pompe et du pot. De 150 à 600 Hz, le sabot gauche. De 220 à 807 Hz, la voix. De 1 à 3 kHz, le talon droit et le clapet de fer. Au-dessus, le tic et le sifflet, qui le couvre : en détresse, on n'entend plus son esprit.

**Le tic.** Le balancier fait 2,5 Hz (K-C05) : cinq tics par seconde, un toutes les 4,8 images, 9 600 échantillons à 48 kHz. Le son se pose à l'échantillon près ; l'image arrondit sur 0, 5, 10, 14, 19, puis 24.

**La portée.** Une source petite perd 20 log r. Avec une marge de masquage de 6 dB (local) :

| Son | Niveau à 1 m (local) | Fond | Portée |
|---|---|---|---|
| Tic | 32 dB | Verrière, 30 dB | 2,5 m |
| Tic | 32 dB | alcôve la nuit, 30 dB (local) | 2,5 m |
| Talon droit | 88 dB | Cendre de jour, 80 dB | 5 m |
| Talon droit | 88 dB | Cendre de nuit, 55 dB (local) | 89 m |

La nuit, le pas dépasse les 40 m de vue (K-V05). De jour, il disparaît dans la foule à cinq mètres.

**Le tic ne se monte jamais à la main.** Pour le faire entendre, on enlève le monde, avec une cause : purge finie, porte fermée, nuit, tête posée contre une tôle qui le conduit.

## Pièces

### ART-SON-SIGN-01 Le tic-tac
| Champ | Valeur |
|---|---|
| Fonction | Dire que le 0417 existe |
| Source | [Ancre et roue d'échappement](../../automate/regulateur/echappement-et-balancier.md) : agate sur acier, caisse de tôle, hublot de verre Ø 94 |
| Rythme | 5 par seconde, deux timbres, tac plus grave |
| Prise | Deux impacts synthétisés de 8 ms (local) dans un résonateur de tôle |
| Usure | Ressort bas : cadence égale, timbre plus mou, amplitude de 290° à 200° |
| Défaillance | Dent ébréchée : un tic creux toutes les 6 s. À la mort, le ressort bute, le balancier continue seul près d'une minute, puis rien |

### ART-SON-SIGN-02 Le claquement double
| Champ | Valeur |
|---|---|
| Fonction | Signaler l'attention et l'effort de l'esprit |
| Source | Doigt de laiton du différentiel entre deux contacts, fenêtre de ±0,1° |
| Rythme | Environ 2 par seconde, irrégulier ; hésite quand la charge monte |
| Prise | Deux lames de laiton, écart de 30 ms (local) |
| Usure | Contact piqué : grésillement après le second coup |
| Défaillance | Doigt collé : le moteur de cahier file, les gestes se précipitent |

### ART-SON-SIGN-03 Le talon droit, CLAC
| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la foulée |
| Source | Sabot de laiton et d'acier 270 × 110 mm, 6 crampons vissés, rondelles de choc |
| Rythme | Image 1 sur 40 ; 18 images après le gauche |
| Niveau et spectre | 88 dB, autour de 2 kHz (local), queue de 60 ms |
| Prise | Plaque d'acier frappée sur pavé, doublée d'un tic de détente |
| Usure | Lames comme neuves ou mates : le givre ajoute un crissement |
| Défaillance | Rondelle rompue : bruit de vaisselle à chaque posé |

### ART-SON-SIGN-04 Le sabot gauche, CLONK
| Champ | Valeur |
|---|---|
| Fonction | Fermer la foulée, peser |
| Source | Fer noir 290 × 130 mm, 8 crampons rivetés, ressort à boudin |
| Rythme | Image 23 ; 22 images après le droit |
| Niveau et spectre | 86 dB, autour de 400 Hz (local), queue de 180 ms |
| Prise | Bloc de fer lâché sur dalle, chaîne étouffée dessous |
| Usure | Un « poc » le précède à l'image 22 quand la butée du genou porte |
| Défaillance | Galette éclatée : un claquement de vis suit chaque pas |

### ART-SON-SIGN-05 La pompe et le clapet de fer
| Champ | Valeur |
|---|---|
| Fonction | Compter le travail |
| Source | [Pistons jumeaux de 80 mm](../../automate/energie-embarquee/multiplicateur-hydraulique.md), balancier à butées de laiton, clapet de cheminée |
| Rythme | À pleine puissance, trois coups par seconde ; rien à l'arrêt ; « clac, clac-clac » au travail, les deux butées étant inégales |
| Niveau et spectre | Choc mat, puis « tchouf » et clapet à 1,5 kHz (local) |
| Prise | Fût de tôle frappé, jet d'air sec, couvercle de fonte |
| Usure | Suie dans la cheminée : les coups ralentissent et s'assourdissent |
| Défaillance | Membre en butée : sifflement étranglé de la soupape d'huile à 95 bar |

La fiche de distribution compte environ un coup par seconde pour le même débit ; à arbitrer. Le son suit ici la géométrie de la pompe.

### ART-SON-SIGN-06 La voix
| Champ | Valeur |
|---|---|
| Fonction | Parler, se trahir |
| Source | [Seize anches de laiton](../../automate/tete/machoire.md), 14 à 22,4 mm, caisse de 0,6 L, soufflet double |
| Rythme | Trois syllabes par seconde ; deux souffles par tour de vilebrequin, audibles dessous |
| Niveau et spectre | 220 à 807 Hz ; voyelle donnée par l'angle du clapet, 307 à 547 Hz |
| Prise | Synthèse d'anche libre dans un résonateur, consonnes au claquement de clapet |
| Usure | Suie sur les graves : notes basses voilées |
| Défaillance | Anche morte : le même son manque à tous les mots. Un bourdon à 251 Hz (local), qu'aucune voix neuve n'émet, ne touche que le [tympan gauche](../../automate/tete/demi-visage-gauche.md) |

### ART-SON-SIGN-07 Le sifflet de cuivre
| Champ | Valeur |
|---|---|
| Fonction | Crier la surpression, que le 0417 le veuille ou non |
| Source | [Tube fermé de 40 mm](../../automate/vapeur-et-echappement/cheminees-dorsales.md) après la soupape, conduit Ø 8 |
| Rythme | Tenu tant que la soupape est levée ; précédé d'un chuchotement |
| Niveau et spectre | 3 000 Hz (f = 480 / 0,16), perce la chaufferie |
| Prise | Sifflet de métal soufflé à l'air comprimé |
| Usure | Calcaire dans le tube : note plus haute et sale |
| Défaillance | Tube bouché : la soupape hurle sans note, personne ne l'identifie |

### ART-SON-SIGN-08 Le silence de froid
| Champ | Valeur |
|---|---|
| Fonction | Dire la panne de vapeur plus fort qu'un cri |
| Source | Clapet de froid de la plaque de poitrine, pompes, tôle qui refroidit |
| Rythme | Un coup lourd, puis plus de pompe ni de clapet ; « ping » isolés ; le tic continue |
| Niveau et spectre | Le mélange perd tout ce qui est sous 1 kHz |
| Prise | Un choc de fonte, des craquements de tôle espacés au hasard |
| Usure | Plus le quartier est froid (K-V04), plus les craquements se serrent |
| Défaillance | Clapet coincé ouvert : les pompes hoquettent sur de l'eau, coups mouillés |

## Montage du mélange
1. Poser le fond de la [strate](ambiances-par-strate.md).
2. Poser talons et pompe sur les images d'animation.
3. Ajouter les bras : à droite cliquetis de tiroirs, puis 0,3 s de silence, puis souffle d'huile ; à gauche clonk, cliquet, raclement du contrepoids.
4. Placer la voix au-dessus des bruits de marche.
5. Laisser le tic où la portée le met, sans le remonter.

## Pannes et réparation de fortune
- Pas confondu avec un porteur : rétablir l'écart 22 puis 18, avant de toucher au niveau.
- Voix noyée sous les Presses : la faire répéter à l'image, comme le ferait un Ouvré.
- Tic métronomique : ajouter l'irrégularité de 4 ms (local) due aux chocs de marche.

## Pour la 3D
- Un repère nommé par choc : talon D image 1, talon G image 23, clapet 2 images après le tiroir.
- Animer le balancier en sinus à 2,5 Hz avec flou ; son et roue d'échappement partagent le même repère.
- Détail : chaque son de près a sa pièce visible, hublot, sabot, cheminée.

## Un détail qui raconte
La foulée vaut 8,33 tics. Si le talon droit tombe une fois sur un tic, il y retombe toutes les trois foulées. Le gauche, lui, n'y tombe alors jamais : au plus près, il le manque de 17 ms. Le seul organe de série III qui se cale sur le balancier de série VII est un défaut, le brin de chaîne détendu qui cogne à 5 Hz au repos.
