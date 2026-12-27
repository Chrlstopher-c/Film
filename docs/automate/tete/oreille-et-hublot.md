# AUT-TETE-OREH · Oreille droite et hublot

## Fonction

Deux organes sur la tempe droite (K-C03). L'oreille n'enregistre pas les sons : elle reconnaît des notes, les seize de la voix des Ouvrés. Le hublot Ø 94 mm montre le balancier du régulateur (K-C05) : on lit sur la tempe du 0417 s'il va bien, et lui ne peut pas le cacher sans fermer un volet.

Cinq questions (R-M01). Source : la voix des autres, la batterie (K-E10) pour les contacts. Transformation : air vibrant, lamelle, grain de charbon, relais. Mouvement : lamelles de quelques micromètres, volet coulissant. Rejet : bourdonnement, chaleur négligeable. Entretien : curage du cor, verre essuyé.

## Principe et calcul

**Cor enroulé.** Pavillon exponentiel, gorge Ø 14, bouche Ø 70, rapport de sections 25. Coupure fc = m·c / 4π, avec m = ln 25 / L. Pour la note grave de 220 Hz, m doit valoir 8,06 m⁻¹, soit L = 400 mm. Quarante centimètres ne tiennent pas droit dans une tempe : le cor fait un tour complet autour du hublot, sur un diamètre de 400 / π = 127 mm. Un cor droit de 150 mm couperait à 586 Hz et le rendrait sourd aux graves.

**Peigne.** Seize lamelles accordées sur la gamme de la [voix](machoire.md), de 220 à 807 Hz, rapport 2^(1/8) entre voisines. Chacune ne répond qu'à sa note. Une parole à 70 dB (local) apporte à la bouche du cor 10⁻⁵ W/m² × 0,00385 m² = 38 nW : assez pour faire frémir une lamelle, pas pour fermer un contact. Au bout, un grain de charbon pose sur une pastille : sa résistance varie au moindre frémissement et module un courant de la batterie, qui fait coller un relais. L'énergie du geste vient de la batterie, pas du son (R-M04).

Courant : 3,6 V, 400 Ω par grain (local), 9 mA ; seize voies, 0,5 W au plus.

Conséquence : il comprend les Ouvrés, mais une plainte de métal ou une fuite ne sont pour lui qu'un fouillis de lamelles. Les graves lourds lui arrivent par la calotte.

**Hublot.** 18 000 alternances à l'heure, soit 2,5 Hz (K-C05). Verre de 5 mm : π × 4,7² × 0,5 cm³ × 2,5 g = 87 g. Surface 69 cm². Face à un foyer ouvert à 10 kW/m² (local), la moitié traversant le verre, il entre 35 W : de quoi déborder la [chemise d'eau](couronne-et-chemise-d-eau.md). D'où le volet.

## Pièces

### AUT-TETE-OREH-01 Cor enroulé

| Champ | Valeur |
|---|---|
| Fonction | Recueillir et concentrer les notes |
| Matière | Laiton 0,5 mm (K-M07), brasé, fil de renfort au bord |
| Cotes (mm) | Longueur développée 400 ; gorge 14 ; bouche 70 ; enroulement Ø 127, un tour |
| Liaison | Trois colliers vissés sous la plaque temporale |
| Mouvement | Aucun ; il oriente la tête pour viser une voix |
| Usure visible | Pavillon cabossé, suie annulaire à l'entrée |
| Son | Ronflement creux de cheminée au repos |
| Défaillance | Scarabée riveur ou escarbille logée dedans : des notes manquent, il fait répéter |

### AUT-TETE-OREH-02 Peigne d'écoute

| Champ | Valeur |
|---|---|
| Fonction | Séparer les seize notes |
| Matière | Lamelles d'acier bleui sur sommier de bronze |
| Cotes (mm) | Sommier 70 × 30 × 8 ; lamelles de 12 à 24 de long, 3 de large |
| Liaison | Sommier sur quatre plots amortisseurs en tresse d'amiante, à la gorge du cor |
| Mouvement | Vibration de 5 µm environ (local) |
| Usure visible | Pastilles d'étain ajoutées en bout pour accorder, traces de lime |
| Son | Chuchotement métallique audible à dix centimètres : il répète ce qu'il entend |
| Défaillance | Lamelle rouillée : une note disparaît de tous les mots |

### AUT-TETE-OREH-03 Contacts à grain et relais de note

| Champ | Valeur |
|---|---|
| Fonction | Changer le frémissement en impulsion franche |
| Matière | Grains de charbon de cornue, pastilles de charbon, relais à bobine et contact d'argent |
| Cotes (mm) | Grain Ø 0,6 ; pression réglée par vis de pas 0,35 ; bloc de relais 60 × 24 × 18 |
| Liaison | Une vis par voie ; seize fils vers la [commande](../regulateur/relais-et-commande.md) |
| Mouvement | Armature de relais 0,3 |
| Usure visible | Têtes de vis polies par les réglages, charbon pulvérisé |
| Son | Friture permanente, crépitement sur les notes fortes |
| Défaillance | Grain calciné : contact collé, il entend la même note sans fin |

### AUT-TETE-OREH-04 Verre de hublot

| Champ | Valeur |
|---|---|
| Fonction | Montrer le balancier et barrer la poussière |
| Matière | Verre plan, bords chanfreinés |
| Cotes (mm) | Ø 94 × 5 ; 87 g |
| Liaison | Entre deux cordons d'amiante dans l'anneau |
| Mouvement | Aucun |
| Usure visible | Piqûres d'escarbilles, halo d'essuyage, buée en rentrant au chaud |
| Son | Tic du balancier, amplifié par la caisse de tôle |
| Défaillance | Fêlure en étoile ; la suie entre et la marche se perd |

### AUT-TETE-OREH-05 Anneau de hublot

| Champ | Valeur |
|---|---|
| Fonction | Serrer le verre, donner accès au mouvement |
| Matière | Laiton 70/30, charnière de bronze |
| Cotes (mm) | Ø extérieur 110 ; ouverture 90 ; épaisseur 8 ; huit vis Ø 3 (K-M05) |
| Liaison | Charnière en bas, loquet en haut, vissé à la plaque temporale |
| Mouvement | S'ouvre de 110° pour le réglage du régulateur |
| Usure visible | Fentes de vis mâchées, poinçon de contrôle par saison |
| Son | Grincement, puis le tic devient nu |
| Défaillance | Loquet usé : le hublot bat, poussière dans le rouage |

### AUT-TETE-OREH-06 Volet de foyer

| Champ | Valeur |
|---|---|
| Fonction | Arrêter le rayonnement en laissant une fente de lecture |
| Matière | Tôle de fer noir, fente garnie de mica |
| Cotes (mm) | Disque Ø 112 × 1,2 ; fente 50 × 6 |
| Liaison | Pivot Ø 4 sous l'anneau, ressort à deux positions ; manœuvré à la main |
| Mouvement | Rotation de 100° |
| Usure visible | Bouton brillant, peinture cloquée côté feu |
| Son | Claquement de porte de poêle |
| Défaillance | Pivot dilaté : bloqué ouvert, il doit travailler de profil gauche (R-M09) |

## Montage dans l'ordre

1. Peigne et contacts réglés à l'établi avec seize diapasons de poste.
2. Cor brasé à la gorge, colliers.
3. Anneau, cordons, verre ; serrage en croix.
4. Volet, puis contrôle du balancier sur dix minutes à l'horloge publique.

## Pannes et réparation de fortune

- Note perdue : reposer le grain, un quart de tour de vis.
- Lamelle cassée : taillée dans un ressort de pendule, accordée à l'oreille d'un voisin.
- Verre crevé : disque de tôle percé d'une fente ; on ne voit plus que le milieu de sa course.

## Pour la 3D

- [Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : cor par balayage exponentiel, peigne par loi de longueur, vis (R-P04).
- [Balancier](../regulateur/echappement-et-balancier.md) Ø 56 à 2,5 Hz, amplitude ±250° en marche normale (290° ressort plein, 200° en fin de réserve), jamais interpolé à vitesse réduite ; reflet ambre sur le verre.
- À 10 m : disque lumineux et spirale du cor. À 10 cm : grains et pastilles.

## Un détail qui raconte

Au revers du volet, seize traits à la pointe blanche de tartre, un par note, et deux barrés. Ce sont les notes que le 0417 n'entendait plus l'hiver dernier. Il a préféré deviner pendant quarante jours plutôt que payer un réglage.
