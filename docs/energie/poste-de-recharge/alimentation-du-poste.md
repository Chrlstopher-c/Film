# ENE-POSTE-ALIM Alimentation du poste

Sous-système : [poste de recharge](README.md). Constantes : K-N06, K-N07, K-P04, K-P07, K-P08, K-E03, K-E13, K-E14, K-M01 à K-M06. Règles : R-M01, R-M02, R-M04, R-M09, R-M10.

## Fonction

Le poste mange à deux réseaux : du courant continu à 110 V pour ses caisses et pour lui, de la vapeur à 10 bar pour ses clients. Il doit rendre 16 bar et tenir quand on le coupe.

Cinq questions (R-M01). Source : Veine et ligne. Transformation : détente motrice en compression ; chaleur gardée dans l'eau. Mouvement : deux pistons sur une tige, un vilebrequin, un volant. Rejet : échappement à 4 bar vers le Capillaire, chaleur du tampon. Entretien : graissage quotidien, tampon détartré chaque année de 400 jours.

## Principe et calcul

**Pourquoi pas l'Artère.** Les 8 artères (K-N05) ne passent pas à 77 800 coins de rue (K-P07). Et une source à 16 bar ne remplit jamais tout à fait une cuve jusqu'à 16 bar. La logique est donc : Veine partout, et surpresseur pour la seule moitié haute de la charge.

**Surpresseur.** Vapeur de la Veine des deux côtés. Le piston moteur, Ø 165, reçoit 10 bar pendant la moitié de la course, puis la détend jusqu'à l'échappement à 4 bar. Le piston de compression, Ø 100, course commune 150, double effet, refoule.

- Pression moyenne motrice : 10 × 0,5 × (1 + ln 2) = 8,47 bar, soit 4,47 nets.
- Effort moyen utile : 4,47 bar sur Ø 165 = 9,56 kN, à 85 % : 8,1 kN.
- Charge à 20 bar : (20 − 10) bar sur Ø 100 = 7,85 kN.

La machine cale d'elle-même vers 20 bar. Aucun régulateur : quand le tampon est plein, le cœur s'arrête ; dès qu'un client se sert, il repart.

Un cycle refoule 9,7 g et consomme 16,5 g de motrice, rapport 1,70. Comprimer les 0,46 kg d'un arrêt (0,35 pour le client, 0,11 perdus au tampon) demande 47 cycles à 60 par minute.

**Volant.** La poussée décroît pendant la détente et devient inférieure à la charge. Une roue de 120 dents, module 4, sur le vilebrequin mène un pignon de 30 : a = 4 × 150 / 2 = 300 mm (K-M02). Le volant de 23 kg, Ø 500, tourne à 240 tr/min et passe les fins de course.

**Tampon.** Cuve Ø 600 × 1 500, 424 L, 288 kg d'eau à 212 °C. De 20 à 16,3 bar l'eau libère par détente 288 × (1 − exp(−45,6 / 1 910)) = 6,8 kg de vapeur. À 0,98 kg par arrêt complet (0,76 utiles, 0,08 pour réchauffer la lance, 0,03 de purge, 0,11 de fuite thermique), le poste sert **7 clients sans la Veine**, un peu plus d'une heure. Ensuite, de 16,3 à 10 bar, il ne vend plus que des demi-charges : le client marche, mais sous 9 bar il ne force plus.

Perte du tampon sous 150 mm de laine de laitier : environ 350 W, soit 110 g de vapeur par 10 minutes. Le total de 0,98 kg explique le kilo facturé (K-P08) ; les 20 g restants sont à la Fonderie.

**Contrainte.** σ = 2 MPa × 300 / 8 = 75 MPa, 100 MPa au joint riveté.

**Électricité.** 10 A à 110 V (K-P04) sur câble de 16 mm², 20 m jusqu'au tableau : 0,4 V de chute.

## Pièces

### ENE-POSTE-ALIM-01 Cylindres en tandem

| Champ | Valeur |
|---|---|
| Fonction | Motrice d'un côté, compression de l'autre |
| Matière | Fonte alésée, segments de fonte, tige d'acier au creuset, presse-étoupes de bronze |
| Cotes (mm) | Ø 165 et Ø 100, course 150, tige Ø 32 |
| Liaison | Deux cylindres boulonnés sur un même bâti, horizontaux, dans la fosse |
| Mouvement | Un aller-retour par seconde ; tiroirs menés par excentrique |
| Usure visible | Suintements bruns à la tige, peinture cuite |
| Son | Deux coups inégaux, puis un soupir d'échappement |
| Défaillance | Segment cassé : la machine bat sans monter en pression, tout le quartier l'entend |

### ENE-POSTE-ALIM-02 Vilebrequin, engrenage et volant

| Champ | Valeur |
|---|---|
| Fonction | Lisser l'effort et entraîner le rochet du barillet et le compteur de coups |
| Matière | Manivelle d'acier forgé, roue de fonte, pignon d'acier, volant à jante lourde |
| Cotes (mm) | Manivelle 75 ; roues 480 et 120 primitifs, 120 et 30 dents, m 4 ; volant Ø 500 |
| Liaison | Paliers de bronze graissés à la mèche d'amiante ; volant claveté sur l'arbre du pignon |
| Mouvement | 60 et 240 tr/min, en sens inverses (R-M03) |
| Usure visible | Jante polie à un seul endroit |
| Son | Ronron grave qui survit dix secondes à l'arrêt des pistons |
| Défaillance | Arrêt au point mort : le postier relance le volant d'une chiquenaude de son petit bras |

Le rochet, sur le carré du barillet, donne une dent d'une roue de 60 par cycle. Environ 280 cycles par heure de service font près de 5 tours de carré quand 1,3 suffit (K-E14 : 40 tours pour 30 h) ; une bride glissante absorbe le reste.

### ENE-POSTE-ALIM-03 Tampon

| Champ | Valeur |
|---|---|
| Fonction | Stocker la vapeur comprimée et couvrir les coupures |
| Matière | Tôle d'acier rivetée, fonds bombés, laine de laitier, chemise de tôle goudronnée |
| Cotes (mm) | Ø 600 × 1 500 ; tôle 8 ; rivets Ø 10, pas 30, deux rangs (K-M06) ; isolant 150 |
| Liaison | Debout dans une fosse de brique sous le socle, sur trois pattes |
| Mouvement | Aucun ; l'eau ronfle quand le surpresseur y souffle |
| Usure visible | Calcaire aux rivets, trappe de visite rouillée dans le trottoir |
| Son | Ébullition lointaine sous les pieds du client |
| Défaillance | Couture ouverte : la dalle fume, puis se soulève |

Soupape à 22 bar, manomètre au guichet, purge de boues en fond (R-M10).

### ENE-POSTE-ALIM-04 Détendeur du temps haut

| Champ | Valeur |
|---|---|
| Fonction | Ramener 20 bar à 16,3 bar pour la lance |
| Matière | Corps de bronze, piston de laiton, ressort d'acier, vis plombée |
| Cotes (mm) | Corps Ø 90 × 150 ; siège Ø 12 |
| Liaison | Entre tampon et inverseur, vanne d'isolement de chaque côté |
| Mouvement | Course 3, frémissante pendant le débit |
| Usure visible | Plomb refait, trace de pince |
| Son | Grondement étouffé |
| Défaillance | Ressort fatigué : livraison à 15,5 bar, chaque client repart avec moins qu'il n'a payé |

Cette dernière panne ne se voit pas au guichet. Certains postiers la connaissent.

### ENE-POSTE-ALIM-05 Coupe-ligne et tableau

| Champ | Valeur |
|---|---|
| Fonction | Isoler le poste et empêcher les caisses de se vider dans le réseau |
| Matière | Couteaux de cuivre sur ardoise, électro-aimant, fusibles de plomb, ampèremètres |
| Cotes (mm) | Tableau 300 × 400 ; fusible 16 A ; quatre cadrans Ø 70 |
| Liaison | Câble sous gaine de plomb depuis le [tableau de rue](../reseau-electrique/cables-et-tableaux.md) |
| Mouvement | L'aimant lâche le couteau dès que la tension tombe sous 95 V |
| Usure visible | Ardoise blanchie, traces d'arcs |
| Son | Claquement sec, puis quatre aiguilles à zéro |
| Défaillance | Couteau collé : les caisses alimentent le lampadaire voisin toute la nuit |

### ENE-POSTE-ALIM-06 Départ du Capillaire

| Champ | Valeur |
|---|---|
| Fonction | Rendre la motrice détendue au quartier et à la voix du postier |
| Matière | Tube de cuivre, clapet de retenue, purgeur à flotteur |
| Cotes (mm) | Ø 40 ; serpentin de 6 m sous la dalle |
| Liaison | De l'échappement au réseau 4 bar, avec prise pour les anches |
| Mouvement | Flotteur qui lâche l'eau par à-coups |
| Usure visible | Trottoir sec en plein hiver, mousses de condensation au regard |
| Son | Petit « clac » du purgeur |
| Défaillance | Purgeur bloqué : coups de bélier dans toute la rue |

## Montage dans l'ordre

1. Éprouver le tampon à 30 bar à froid, le descendre, l'isoler.
2. Poser le bâti du surpresseur, aligner tige et manivelle, puis l'engrenage et le volant.
3. Raccorder Veine, tampon, détendeur, Capillaire, chacun avec sa vanne (R-M08).
4. Tirer le câble, monter le coupe-ligne.
5. Première chauffe : une heure de coups à vide, purges ouvertes.

## Pannes et réparation de fortune

- **Veine coupée.** Le [vannier](../reseau-vapeur/vannes.md) ferme un quartier : 7 charges complètes, puis des demi-charges. Le postier choisit qui passe.
- **Barillet sans remontage.** Surpresseur muet, le postier a 30 h (K-E13). Les clients le remontent à la clé de 9 mm, chacun quelques tours.
- **Ligne coupée.** Il donne les caisses les plus avancées : à mi-charge en moyenne, le stock assure quelques heures.
- **Gel du tube de purge.** Une braise dans la fosse.

## Pour la 3D

- Générateurs : engrenages, rivets, tuyauterie (R-P04).
- Niveau de détail : la fosse se voit par une grille de trottoir ; volant et tiges en pleine lumière orange.
- Animation : un paramètre d'angle pilote manivelle, pistons, roue et volant au rapport 4 ; arrêt en 10 s ; fumée seulement aux purges (R-V04).
- Son : [bibliothèque de cycles](../../image-et-son/son-et-mouvement/bibliotheque-de-cycles-mecaniques.md).

## Un détail qui raconte

Dans la rue, on compte les coups après chaque client. Quarante-sept, c'est honnête. Quand le poste en bat soixante au milieu de la nuit, sans personne à la borne, les voisins ferment leurs volets : quelqu'un se sert par en dessous, et ils préfèrent ne pas savoir qui.
