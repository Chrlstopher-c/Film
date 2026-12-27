# ENE-ELEC-ECL Éclairage public

Sous-système : [réseau électrique](README.md). Constantes : K-N07, K-N09, K-P04, K-V04, K-V05, K-M01, K-M02, K-M05. Règles : R-M01, R-M02, R-M04, R-M09, R-V02, R-V04.

## Fonction

Trois lumières selon la distance : l'arc aux carrefours proches d'une salle, le filament dans les rues jusqu'à 500 m, le gaz plus loin et sur les hautes façades. La Fonderie paie les trois parce qu'un [Œil de rue](../../bestiaire/ordre-et-police/oeil-de-rue.md) ne lit rien dans le noir, et parce qu'un colosse dans le brouillard écrase qui il ne voit pas.

Cinq questions (R-M01). Source : marge des dynamos (K-N09) et gaz des fours à coke. Transformation : courant ou gaz en chaleur incandescente. Mouvement : porte-crayons, treuils de mât, allumeurs. Rejet : chaleur, suie, gaz brûlés, bouts de crayons. Entretien : le porte-charbon à chaque aube, les allumeurs, le souffleur de verre de la Fonderie.

## Principe et calcul

**Budget.** Une salle garde en moyenne 105 kW pour la ville. Répartition type (local) : 40 paires d'arcs à 1,1 kW, soit 44 kW ; 500 filaments de 55 W, soit 27,5 kW ; le reste, 33 kW, aux Fixes, treuils et bornes.

**Arc.** Il demande 45 V à 10 A. Seul sur 110 V, il gaspillerait la moitié : on en met deux en série, avec un rhéostat de 2 Ω qui les stabilise. Perte : 200 W sur 1 100. Près de la salle, à 115 V, la paire tire 12,5 A ; au bout de 500 m, à 105 V, l'arc s'étire et lâche. D'où la limite de 250 m.

**Filament.** 55 W sous 110 V, 0,5 A, 220 Ω à chaud. La lumière varie à peu près comme la tension à la puissance 3,6, la durée de vie comme son inverse à la puissance 13 (local). À 115 V une lampe éclaire 17 % de plus et vit 44 % de moins ; à 105 V elle jaunit et dure presque deux fois plus (R-V02).

**Délestage.** Quand le voltmètre descend sous 108 V, le tableautier ouvre dans cet ordre : filaments des ruelles, arcs sans Œil, treuils d'allumeurs. Jamais les carrefours surveillés. Jamais les postes. Une rue sans Œil est la première dans le noir.

## Pièces

### ENE-ELEC-ECL-01 Régulateur d'arc à deux crémaillères

| Champ | Valeur |
|---|---|
| Fonction | Garder l'écart des crayons et le point lumineux à la même hauteur |
| Matière | Laiton et acier, solénoïdes de cuivre, ventilateur à ailettes |
| Cotes (mm) | Pignons de 24 et 12 dents, module 1, sur un même axe ; frein par roue de 72 et pignon de 12, module 0,5, a = 21 (K-M02) |
| Liaison | Dans un coffre sous la lanterne, crémaillères guidées |
| Mouvement | Le crayon du haut, qui brûle deux fois plus vite, descend de 25 par heure ; celui du bas monte de 12,5 |
| Usure visible | Guides noircis, traces de doigts huilés sur le couvercle |
| Son | Cliquetis bref, puis le bourdonnement revient |
| Défaillance | Crémaillère encrassée : l'arc s'ouvre, s'éteint, se rallume en clignotant |

Deux bobines se disputent le porte-crayon : l'une, en série, écarte pour allumer ; l'autre, en dérivation, rapproche quand la tension aux bornes de l'arc monte.

### ENE-ELEC-ECL-02 Crayons et globe

| Champ | Valeur |
|---|---|
| Fonction | Porter la flamme et la contenir |
| Matière | Baguettes de coke et de brai cuites, globe de verre dépoli armé de fil, cendrier de laiton |
| Cotes (mm) | Haut Ø 16 × 390, bas Ø 11 × 215 ; globe Ø 350 |
| Liaison | Pinces à vis sur les porte-crayons |
| Mouvement | Une nuit d'hiver de 14 h (local) laisse un talon de 40 à chaque crayon |
| Usure visible | Cratère au bout du crayon positif, pointe au négatif, globe voilé de cendre |
| Son | Sifflement et crachotis quand le crayon est humide |
| Défaillance | Globe fêlé : des grains rouges tombent sur les têtes |

Le porte-charbon, qu'on appelle Talon parce qu'il rend chaque talon de crayon compté à la Fonderie, passe à l'aube avec un fourreau dorsal de 160 baguettes, deux pour chacune des 80 lampes. Ses canaux (R-B05) : cliquet de son treuil, inclinaison du fourreau, battement de ses volets de joue quand il lui manque un bout.

### ENE-ELEC-ECL-03 Mât à treuil

| Champ | Valeur |
|---|---|
| Fonction | Tenir la lanterne à 8 m et la descendre pour la garnir |
| Matière | Tube d'acier riveté, câble, poulie de bronze, manivelle à rochet |
| Cotes (mm) | Hauteur 8 000, Ø 180 au pied, 90 en tête ; manivelle 200 |
| Liaison | Scellé sur un socle de fonte dans le pavé ; courant par deux balais sur rails en haut du mât |
| Mouvement | La lanterne descend à 0,2 m/s, se rebranche seule en remontant |
| Usure visible | Peinture frottée à hauteur d'épaule de tous ceux qui s'y adossent |
| Son | Grincement du rochet, claquement sourd de la remise en place |
| Défaillance | Câble givré : la lanterne reste en bas, à hauteur de tête, et brûle à découvert |

La plaque au pied dit : « Mât sous tension. Ne pas s'adosser. » On s'y adosse quand même : il est tiède. Au-delà de 90 m à l'Étage de Cendre, 40 en Purge (K-V05), on ne distingue plus la lanterne, seulement une boule de brouillard blanc.

### ENE-ELEC-ECL-04 Lampe à filament de brai

| Champ | Valeur |
|---|---|
| Fonction | Éclairer les rues, les ateliers, les alcôves |
| Matière | Ampoule de verre vidée à la pompe à mercure, filament de brai cuit, culot de laiton à vis, réflecteur de tôle émaillée |
| Cotes (mm) | Ampoule Ø 70 ; filament plié en épingle de 120 ; abat-jour Ø 300 |
| Liaison | Vissée dans une douille de porcelaine sur potence |
| Mouvement | Aucun ; le filament vibre au passage des tramways |
| Usure visible | Ampoule qui noircit du haut, halo bruni sur le réflecteur |
| Son | Très léger chant à la fin de vie |
| Défaillance | Filament rompu, ou ampoule percée qui siffle avant de s'allumer blanc une seconde |

Une ampoule noircie se rend au poids de son culot. Les salles en remplacent chacune quelques-unes par nuit.

### ENE-ELEC-ECL-05 Lanterne à gaz haute

| Champ | Valeur |
|---|---|
| Fonction | Éclairer les façades des [Presses](../../ville/strates/presses.md), de 25 à 70 m |
| Matière | Cage de laiton, verres minces, bec de stéatite en queue de poisson, robinet à carré, butoir d'acier |
| Cotes (mm) | 280 × 280 × 420 ; trappe latérale 100 × 100 ; conduite montante Ø 50 |
| Liaison | En potence sous le câble sans fin des [allumeurs](../../bestiaire/volants/allumeurs-de-lampes.md), lampes espacées de 12 m |
| Mouvement | Flamme qui couche au vent |
| Usure visible | Suie au chapeau, verre fendu remplacé par une tôle percée |
| Son | Souffle léger, sifflement quand la pression monte |
| Défaillance | Robinet resté ouvert sans flamme : le gaz s'accumule sous la corniche |

Une lampe brûle environ 100 L par heure (local), 500 W de chaleur : moins de lumière qu'un arc, mais un tuyau de fer monte 70 m sans un gramme de cuivre. La tournée de 200 lampes boit 280 m³ par nuit de 14 heures (local).

## Montage dans l'ordre

1. Sceller socles et potences avant les conduits.
2. Dresser le mât, passer câble et rails, essayer le treuil à vide.
3. Régler le régulateur lanterne posée, crayons écartés de 4.
4. Brancher par paires en série sur le même départ, avec coupe-circuit par paire.
5. Allumer au tableau, vérifier que l'ampèremètre tient 10 A sans osciller.

## Pannes et réparation de fortune

- **Une lampe d'arc morte** éteint sa jumelle : on met à sa place un fil de maillechort roulé, qui chauffe rouge toute la nuit.
- **Mât tombé.** Le courant coupé, la lanterne est suspendue à la façade voisine par deux chaînes.
- **Treuil d'allumeurs délesté.** Les allumeurs restent pendus au câble ; les rues en hauteur restent éteintes.

## Pour la 3D

- Générateurs : engrenages, rivets, vis fendues (R-P04).
- Niveau de détail : crayons et cratère à 10 cm, seulement en gros plan ; au loin, sphère lumineuse dans le brouillard.
- Animation : tremblement du régulateur toutes les 20 à 40 s ; extinction en vague suivant l'ordre de délestage ; flamme à gaz bleutée à la base.
- Lumière : [sources de lumière](../../image-et-son/lumiere-et-atmosphere/sources-de-lumiere.md).

## Un détail qui raconte

Les habitants des ruelles savent que la relève a commencé avant d'entendre les sifflets d'atelier : leur lampe baisse, rougit, s'éteint. Ils restent sur le seuil jusqu'à ce que celle du carrefour, qui ne s'éteint jamais, leur dessine le chemin du poste.
