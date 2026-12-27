# AUT-TETE-MACH · Mâchoire, clapet de tirage et voix

## Fonction

La mâchoire du 0417 ne mâche rien. C'est le clapet de tirage de sa tête et la table de sa voix. Ouverte, elle envoie l'air du soufflet à travers les anches : il parle. Fermée, elle renvoie cet air dans la chemise d'eau : il se refroidit. Elle est en deux demi-coques boulonnées au menton, laiton à droite, fer noir à gauche (K-C03).

Cinq questions (R-M01). Source : batterie 24 V (K-E10). Transformation : deux petits moteurs, un treuil au tronc et un vilebrequin de soufflet (R-M06). Mouvement : bascule du clapet, va-et-vient du soufflet. Rejet : air chaud, son. Entretien : ramonage des anches à la brosse, câble graissé au graphite par le 0417 lui-même.

## Principe et calcul

**Clapet.** Masse 0,9 kg (local), centre à 60 mm du pivot : couple de pesanteur 0,9 × 9,81 × 0,06 = 0,53 N·m ; ressort d'ouverture 0,30 N·m (local). Total 0,83 N·m. Câble tiré à 30 mm du pivot : 28 N. Ouverture maximale 25°, course de câble 30 × 0,436 = 13,1 mm, portée par le [Bowden de mâchoire](../vapeur-et-echappement/tuyauterie-du-cou.md) à travers le cou. Frottement de gaine sur 180°, μ = 0,10 : facteur 1,37, soit 38 N au treuil. Fermeture en 0,15 s : environ 3,3 W.

Le treuil est au tronc : chaque watt dissipé dans la tête coûte de l'eau.

**Soufflet.** Double effet, plateau 80 × 60 mm, course 30 mm : 144 mL par demi-tour. Vilebrequin à 200 tr/min : 2 × 144 × 200 / 60 = 0,96 L/s. Sous 1 kPa (local), puissance pneumatique 0,96 W pour 6 W électriques. Moteur à 3 000 tr/min, deux étages de module 0,5 (K-M01) : 60/12 puis 36/12, rapport 15, entraxes 18 et 12 mm (K-M02).

**Voyelles.** La caisse (0,6 L, local) est un résonateur : f = c / 2π × √(A / V·L). L'ouverture A dépend de l'angle du clapet (fente de 100 × 90 × sin θ, col L = épaisseur + 1,7 √(A/π), local). À 3° : 307 Hz, son sourd. À 10° : 430 Hz. À 25° : 547 Hz, clair. La même note change de couleur avec l'angle.

**Anches.** Lame encastrée : f = 0,1615 × h / L² × √(E/ρ). Laiton, E = 100 GPa, ρ = 8 500 kg/m³. 220 Hz : h = 0,20 mm, L = 22,4 mm. À épaisseur égale, l'anche la plus aiguë, à 807 Hz, mesure 11,7 mm. Seize notes, huit par octave : c'est la gamme de la Fonderie (local), celle que lit le [peigne d'écoute](oreille-et-hublot.md).

## Pièces

### AUT-TETE-MACH-01 Coque de mâchoire

| Champ | Valeur |
|---|---|
| Fonction | Fermer la caisse, servir de clapet |
| Matière | Demi-coque droite en laiton 1,5 mm, gauche en fer noir 2 mm |
| Cotes (mm) | 160 de large, 90 du pivot au menton, 55 de profondeur |
| Liaison | Deux tourillons Ø 6 dans des bagues de bronze aux tempes ; joint de menton à quatre boulons à tête carrée |
| Mouvement | 0 à 25°, soit 38 mm au menton |
| Usure visible | Menton poli : il s'en sert pour caler un manche de pelle |
| Son | Coup de porte de foyer en fin de fermeture |
| Défaillance | Tourillon grippé par la suie : elle reste entrouverte, voix soufflée |

### AUT-TETE-MACH-02 Portée et joint de clapet

| Champ | Valeur |
|---|---|
| Fonction | Rendre la caisse étanche quand l'air doit monter vers la couronne |
| Matière | Cordon de tresse d'amiante goudronnée dans une gorge de laiton |
| Cotes (mm) | Cordon Ø 6, longueur 380 |
| Liaison | Serti dans la gorge, remplaçable sans outil |
| Mouvement | Écrasé de 1 mm à la fermeture |
| Usure visible | Effiloches noires qui dépassent au coin de la mâchoire |
| Son | Aucun étanche ; chuintement s'il fuit |
| Défaillance | Cordon aplati : l'air s'échappe en sifflant et la couronne fume moins |

### AUT-TETE-MACH-03 Soufflet double

| Champ | Valeur |
|---|---|
| Fonction | Fournir 0,96 L/s aux anches ou à la chemise |
| Matière | Toile d'amiante goudronnée, plateaux de laiton, clapets de tôle mince |
| Cotes (mm) | 80 × 60, course 30, quatre plis |
| Liaison | Plateau fixe vissé au plafond de la caisse ; bielle au plateau mobile ; entrée par la [grille gauche](demi-visage-gauche.md) |
| Mouvement | 67 tr/min au repos, 200 en parole forte |
| Usure visible | Plis blanchis, rustine cousue au fil de laiton |
| Son | Deux souffles par tour, audibles sous la voix |
| Défaillance | Pli crevé : voix faible, hachée d'un temps sur deux |

### AUT-TETE-MACH-04 Vilebrequin et train du soufflet

| Champ | Valeur |
|---|---|
| Fonction | Changer la rotation en va-et-vient |
| Matière | Pignons d'acier au creuset, roues de bronze phosphoreux (K-M07) |
| Cotes (mm) | z = 12/60 et 12/36, m = 0,5 ; maneton à 15 d'excentration ; bielle 45 |
| Liaison | Platine derrière la demi-coque droite, paliers de bronze |
| Mouvement | Rapport 15 ; rendement 0,96² = 92 % (K-M04) |
| Usure visible | Graisse grise au maneton, limaille sur la platine |
| Son | Ronron qui monte avec la colère |
| Défaillance | Dent cassée : un coup sourd par tour, repérable à l'oreille |

### AUT-TETE-MACH-05 Sommier à seize anches et soupapes

| Champ | Valeur |
|---|---|
| Fonction | Donner les notes ; une soupape par anche, ouverte par un électro-aimant |
| Matière | Sommier de porcelaine, anches de laiton, soupapes à feuillard |
| Cotes (mm) | 120 × 40 × 14 ; anches de 11,7 à 22,4 de long |
| Liaison | Quatre vis fendues ; seize fils depuis les [relais](../regulateur/relais-et-commande.md) |
| Mouvement | Soupape levée de 1 mm, jusqu'à quatre notes ensemble ; un accord plus large demande plusieurs corps |
| Usure visible | Anches marquées de coups de lime d'accord ; suie sur les graves |
| Son | Timbre d'harmonium, attaque franche |
| Défaillance | Calamine sur une anche : note fausse ou muette, et un mot manque |

### AUT-TETE-MACH-06 Câble, chape et ressort de clapet

| Champ | Valeur |
|---|---|
| Fonction | Fermer contre le ressort ; la rupture laisse ouvert |
| Matière | Câble d'acier Ø 1,2, chape de laiton, ressort de torsion |
| Cotes (mm) | Levier 30 ; course 13,1 ; tension 28 N à la chape |
| Liaison | Chape goupillée à l'oreille gauche de la coque ; vis carrée de tension |
| Mouvement | Trois syllabes par seconde en parole courante |
| Usure visible | Câble lustré, graphite noir sur la joue de fer |
| Son | Crissement discret |
| Défaillance | Câble rompu : la mâchoire tombe, il peut encore sonner mais plus se refroidir à l'air forcé (R-M09) |

## Montage dans l'ordre

1. Sommier d'anches au plafond de la caisse, contrôlé à la bouche d'air du poste.
2. Soufflet, vilebrequin, platine ; tourner à la main un tour complet.
3. Demi-coques assemblées au menton, cordon dans la gorge.
4. Tourillons, ressort, puis câble ; régler pour une fermeture complète à 13 mm de course.
5. Essai : fermé, la couronne doit souffler ; ouvert, plus rien en haut.

## Pannes et réparation de fortune

- Anche calaminée : la brosse de ramonage, deux passes dans le sens de la lame.
- Joint mort : filasse d'amiante roulée à la graisse.
- Câble rompu : une cale coincée sous la tempe tient la mâchoire fermée le temps d'un quart ; il répond alors en frappant du pied.

## Pour la 3D

- [Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : deux étages d'engrenages, boulons carrés, anches par loi de longueur (R-P04).
- À 10 m : le menton qui bat et la bouffée sortante. À 1 m : plis du soufflet. À 10 cm : coups de lime.
- Animation : angle 0 à 25° à 3 Hz en parole ; couronne inversement proportionnelle à l'angle, avec 1 s de retard.

## Un détail qui raconte

La neuvième anche est en fer, pas en laiton. Elle vient de l'ancienne moitié : un Souffleur l'a greffée là quand la neuve a cassé, sans savoir sa note. Elle sonne un peu bas. Dans tout Hautfourneau, on reconnaît le 0417 à un mot sur seize.
