# ENE-POSTE-INJ Bras d'injection

Sous-système : [poste de recharge](README.md). Constantes : K-P01, K-P02, K-P08, K-E01 à K-E03, K-N06, K-M05, K-M07. Règles : R-M01, R-M05, R-M08, R-M09, R-M10, R-V04.

## Fonction

Le bras-lance porte la vapeur du poste jusqu'à la bouche à baïonnette du client, l'y tient contre la pression, dose le débit et se retire sans cracher. Il est le plus long des trois bras du postier et le seul qui puisse blesser.

Cinq questions (R-M01). Source : vapeur de la [Veine puis du tampon](alimentation-du-poste.md) ; moteurs 24 V pour le geste. Transformation : rotation en effort de genou. Mouvement : chariot vertical, genouillère, quart de tour de la bague. Rejet : purges en nuage blanc, eau de condensation. Entretien : le postier, joint de cuivre recuit changé tous les dix jours.

## Principe et calcul

**Passer une articulation.** La vapeur ne franchit un pli que chez les Ouvrés de plus de 2 tonnes, par joints tournants à presse-étoupe (R-M05). Le poste en est un : façade 1 040 kg, tampon et eau 510, râtelier et treize caisses 250, surpresseur 240, bras et divers 280, soit 2,3 t (local). Le bras est donc un tube rigide articulé, sans flexible.

**Tenir.** À 16 bar absolus, sur une portée de joint de 28 mm, la vapeur repousse la lance avec π × 14² × 1,5 = 924 N. Une genouillère multiplie la poussée : F = f / (2 tan θ). Avec 400 N au genou et θ = 5°, F = 2,3 kN, plus qu'il n'en faut pour écraser le joint. Le genou dépasse alors la ligne droite de 1° et bute : il tient sans moteur. Le réseau peut mourir, la lance reste verrouillée. Personne ne reçoit un jet parce qu'une dynamo s'est arrêtée.

**Doser.** Le client arrive à 4 bar et repart à 16 (K-E02, K-E01) avec 0,76 kg de plus (K-E03). L'injection se fait en deux temps :

| Temps | Source | Pression client | Masse | Durée |
|---|---|---|---|---|
| Bas | Veine 10 bar (K-N06) | 4 à 9,4 bar | 0,41 kg | 80 s |
| Haut | Tampon détendu à 16,3 bar | 9,4 à 16 bar | 0,35 kg | 70 s |

Total 150 s (K-P02), soit 5 g/s. Seule la moitié haute doit être comprimée.

À 16,3 bar, un col calibré laisse passer environ 0,525 × 0,8 × 16,3 = 6,8 kg/h par mm². Tant que la pression du client reste sous 58 % de celle de la source, le débit ne dépend que de l'ouverture : 2,7 mm² suffisent. Ensuite il s'effondre : pour le maintenir il faut 4,4 mm² à 14,9 bar et 9 mm² à 16 bar. Le postier ouvre donc son pointeau à mesure que la note monte. Il joue la fin de chaque injection à l'oreille.

Le tube de 10 mm sur 1,6 m ne perd qu'environ 0,02 bar à 5 g/s : la détente a lieu au pointeau et nulle part ailleurs.

## Pièces

### ENE-POSTE-INJ-01 Chariot vertical

| Champ | Valeur |
|---|---|
| Fonction | Mettre l'épaule du bras à la hauteur de la bouche |
| Matière | Platine de fer sur deux colonnes d'acier, vis trapézoïdale, écrou de bronze |
| Cotes (mm) | Colonnes Ø 40 ; course 600 à 1 400 ; vis Ø 24, pas 8 |
| Liaison | Vissé au bâti, côté droit de la borne |
| Mouvement | 100 mm/s |
| Usure visible | Deux bandes polies sur les colonnes, plus larges aux tailles les plus fréquentes |
| Son | Chant ascendant de la vis |
| Défaillance | Écrou usé : le bras s'affaisse de quelques millimètres en cours de charge et le joint fuit |

### ENE-POSTE-INJ-02 Genouillère

| Champ | Valeur |
|---|---|
| Fonction | Avancer la lance, la presser et la verrouiller |
| Matière | Deux bielles en tube de fer, axes d'acier au creuset sur bronze, butée de genou |
| Cotes (mm) | Bielles 420 + 420 ; axe Ø 20 ; dépassement 1° |
| Liaison | Épaule sur le chariot, poignet sur la lance ; vis à filet unique au genou |
| Mouvement | Du plié (60°) au tendu en 3 s |
| Usure visible | Butée matée, entaillée d'un trait de repère |
| Son | Un coup plein et court au passage de la ligne droite |
| Défaillance | Axe ovalisé : le genou n'atteint plus le point mort, la lance recule et siffle |

### ENE-POSTE-INJ-03 Joints tournants

| Champ | Valeur |
|---|---|
| Fonction | Faire passer la vapeur à l'épaule, au genou et au poignet |
| Matière | Boîtes de bronze, tresse d'amiante au graphite, fouloir de laiton à deux écrous carrés |
| Cotes (mm) | Portée Ø 16 ; tresse 5 × 5, quatre anneaux |
| Liaison | Coaxiaux aux axes de la genouillère |
| Mouvement | Rotation de 0 à 120° |
| Usure visible | Halo gris de graphite, goutte brune sous le fouloir |
| Son | Chuintement si le fouloir est lâche |
| Défaillance | Tresse cuite : jet de vapeur au genou ; on resserre d'un quart de tour (R-M08) |

### ENE-POSTE-INJ-04 Lance à baïonnette

| Champ | Valeur |
|---|---|
| Fonction | Saisir la bouche du client et faire étanchéité |
| Matière | Bague d'acier à deux rainures en J, joint en anneau de cuivre recuit, cône de laiton 70/30 (K-M07) |
| Cotes (mm) | Bouche cliente Ø 24, ergots Ø 6 ; cône 60° ; rotation 60° ; ressort de 120 N |
| Liaison | Cardan à ressorts au bout du poignet, qui rattrape ± 15 mm et 8° |
| Mouvement | La cloche trouve la bouche, la bague tourne, le genou presse |
| Usure visible | Rainures brillantes, anneau marqué d'une empreinte par client |
| Son | Trois clics : ergots, rotation, butée |
| Défaillance | Ergot du client usé : la bague glisse ; le postier la tient fermée avec son petit bras et le fait savoir à la rue |

### ENE-POSTE-INJ-05 Pointeau et inverseur

| Champ | Valeur |
|---|---|
| Fonction | Choisir la source et doser le débit |
| Matière | Corps de bronze, aiguille d'acier, volant de laiton, tiroir à deux voies |
| Cotes (mm) | Siège Ø 6 ; course 5 ; volant Ø 70 ; bascule 90° |
| Liaison | Au pied du bras, avant le joint d'épaule ; manœuvré du guichet |
| Mouvement | Un quart de tour pour passer du bas au haut, puis ouverture progressive |
| Usure visible | Volant usé sur un seul secteur, là où le doigt du postier revient |
| Son | Note grave au temps bas, note aiguë qui monte au temps haut |
| Défaillance | Aiguille rayée : la fuite continue après fermeture, le compteur facture tout seul |

Un clapet à bille en amont empêche la vapeur du client de retourner dans la Veine si on inverse trop tôt.

### ENE-POSTE-INJ-06 Purgeur, soupape et aiguille d'effort

| Champ | Valeur |
|---|---|
| Fonction | Chasser l'eau avant l'envoi, vider la lance après, protéger et mesurer (R-M10) |
| Matière | Robinet de laiton, soupape à ressort, manomètre à cadran émaillé, gobelet de cuivre |
| Cotes (mm) | Purge Ø 4 ; soupape tarée à 17 bar ; cadran Ø 80 ; gobelet 0,5 L |
| Liaison | Au poignet ; le tube de purge descend au gobelet |
| Mouvement | Ouverture de 2 s avant, 2 s après ([rituel](rituel-des-quatre-minutes.md)) |
| Usure visible | Vert-de-gris sous la purge, stalactite chaque matin |
| Son | Crachement sec, puis souffle net |
| Défaillance | Purge bouchée : un coup d'eau frappe la bouche du client, qui le sent jusqu'au cou |

Les 30 g de purge sont de l'eau distillée : le postier les verse dans les éléments de ses caisses.

## Montage dans l'ordre

1. Dresser les colonnes, poser le chariot et sa vis.
2. Assembler bielles et joints tournants à blanc, puis garnir les tresses.
3. Monter le cardan et la lance ; régler la butée de genou à la cale.
4. Raccorder pointeau, clapet, vanne d'isolement et manomètre.
5. Éprouver à 25 bar à l'eau froide, lance fermée par un bouchon d'essai.
6. Présenter à un gabarit témoin, régler le tambour de hauteur.

## Pannes et réparation de fortune

- **Joint écrasé.** Une rondelle découpée dans une vieille feuille de cuivre de livret, recuite au foyer : les trous doivent rester hors de la portée.
- **Genou mort.** Pousser à la main et caler avec une clavette ; le client garde le maillet.
- **Coupure de courant, lance engagée.** Le client passe le bras en arrière et tire la poignée rouge qui casse le genou. Le postier ferme le pointeau avant, toujours.
- **Gel du tube.** Chauffer au temps bas, purge ouverte.

## Pour la 3D

- Générateurs : tubes, brides et écrous carrés (R-P04) ; armature à deux os avec contrainte de dépassement.
- Niveau de détail : empreintes de l'anneau et gouttes à 10 cm ; genouillère lisible en ombre à 10 m.
- Animation : approche 3 s, micro-recherche de 0,8 s à deux oscillations, rotation 60° en 0,4 s, coup de genou en 0,15 s avec vibration du cardan ; vapeur aux seules purges et fuites (R-V04).

## Un détail qui raconte

Sur la bielle haute, un trait de craie est refait chaque matin : la hauteur exacte d'une bouche située à 62 cm, celle d'une petite coulée qui n'a pas encore d'accumulateur assez grand pour qu'on le remplisse. La craie est là pour le jour où elle en aura un.
