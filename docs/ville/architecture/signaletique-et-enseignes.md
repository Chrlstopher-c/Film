# VIL-ARCHI-SIGN : Signalétique et enseignes

Sous-système : [architecture](README.md). Constantes : K-V05, K-E06, K-M05, K-M06, K-A01, K-N07. Règles : R-D06, R-S02, R-M01, R-V03.

## Fonction

La signalétique dit où l'on est, ce qu'on y vend, ce qu'on risque et combien de chemin reste avant de manquer. Elle se lit à l'œil, de loin, dans le brouillard, et parfois sous les doigts.

Cinq questions (R-M01). Source : la lumière des lampes et la chaleur des foyers. Transformation : réflexion sur émail, courant d'air chaud sur les palettes. Mouvement : moulinets, plaques retournées. Rejet : aucun, hors usure. Entretien : le peintre émailleur, le concierge, le commerçant qui paie.

## Principe et calcul

**La portée.** Dans une visibilité V, le contraste d'une lettre blanche sur bleu chute comme exp(−3,9 d/V). Avec un contraste de départ de 0,8 et un seuil de 0,05 (local), la lecture s'arrête à 0,71 V : 64 m dans la rue ordinaire, 28 m en Purge (K-V05). Une lettre se lit à environ 300 fois sa hauteur (local). Les plaques de rue portent des lettres de 100 mm, lisibles à 30 m : 95 mm suffisaient en Purge, et plus gros se paierait pour les seuls jours clairs.

**Deux écritures.** Les enseignes publiques sont en lettres pleines émaillées. Les matricules et les noms qui engagent sont en Grille à huit, rivets Ø 6 sur les portes, Ø 20 sur les façades (K-M06), cellule de 80 × 200 mm (LAN-ECR).

**Le prix du mot.** Chaque lettre emboutie se paie (R-A04) : 0,05 th (local). Une affiche de 40 lettres coûte 2 th, une nuit d'alcôve. On écrit court.

**Le temps de la vapeur.** Un gabarit marche à 5 km/h : 90 m prennent 65 s. Les bornes de distance comptent en mètres et en minutes, parce qu'un accumulateur à pleine force ne dure que 160 s cumulées, dont 77 d'une traite (K-E06), et qu'un client presque vide les lit comme une sentence.

## Pièces

### VIL-ARCHI-SIGN-01 Plaque de rue émaillée

| Champ | Valeur |
|---|---|
| Fonction | Nommer la rue et le numéro de district |
| Matière | Tôle emboutie, émail bleu, lettres blanches |
| Cotes (mm) | 900 × 250 × 2 ; lettres de 100 ; à 2 800 du sol |
| Liaison | Quatre vis à tête fendue (K-M05) avec rondelles de plomb |
| Mouvement | Fixe |
| Usure visible | Émail éclaté aux vis, rouille en coulure, éclats de choc à hauteur de bât |
| Son | Tintement sous un coup |
| Défaillance | Nom sous la rouille : le passant compte les portes |

Plaque : « RUE DES CHANDELIERS DE FER. 3e. » La plaque dit où l'on est, rien d'autre.

### VIL-ARCHI-SIGN-02 Nom de quartier en rivets

| Champ | Valeur |
|---|---|
| Fonction | Nommer un îlot pour ceux des passerelles et des aérostats |
| Matière | Rivets de fer Ø 20 sur parement, tête chauffée par l'intérieur |
| Cotes (mm) | Cellules 80 × 200, avance 120 ; ligne à 7 000 du sol |
| Liaison | Posés au marteau avec la façade |
| Mouvement | Fixe ; la neige fond sur les têtes et les dégage |
| Usure visible | Têtes plus claires, une manquante fait changer la lettre |
| Son | Aucun |
| Défaillance | Rivet sauté : un U devient un S, et l'on rit |

Les Souffleurs y déplacent six rivets pendant une réparation. L'Huissier voit une façade ; l'insolvable lit FUIS.

### VIL-ARCHI-SIGN-03 Enseigne à pièce morte

| Champ | Valeur |
|---|---|
| Fonction | Dire le métier par un objet qu'on reconnaît en ombre |
| Matière | Organe réformé d'un Ouvré : pince de forge, mâchoire de riveur, cadran de poitrine, roue d'atelier |
| Cotes (mm) | 400 à 1 200 ; potence à 3 000 |
| Liaison | Chaîne à maillons brasés sur une potence, plaque de location vissée |
| Mouvement | Oscille au vent |
| Usure visible | Numéro de série encore lisible, huile ancienne sous les joints |
| Son | Cliquetis de chaîne, tic d'une articulation |
| Défaillance | Maillon rompu : la pièce tombe, et son propriétaire paie la tête qu'elle a cabossée |

La pièce est « Propriété de la Fonderie » (R-S02) : le commerçant ne l'a pas achetée, il la loue 0,1 th par jour (local), sans quoi elle repart au creuset. Il préfère une pièce reconnaissable à une enseigne peinte : on la voit à 30 m et elle sent l'huile. Les voisins reconnaissent le numéro et savent à qui elle servait.

### VIL-ARCHI-SIGN-04 Moulinet de chaleur

| Champ | Valeur |
|---|---|
| Fonction | Dire que la boutique est chaude et ouverte |
| Matière | Roue à palettes de fer-blanc sur pivot, disque peint rouge et noir |
| Cotes (mm) | Ø 300 ; placé au-dessus d'un évent de 150 |
| Liaison | Axe sur deux paliers de bronze dans un col de tôle |
| Mouvement | 20 à 60 tr/min tant que le foyer tire |
| Usure visible | Palettes noircies d'un côté |
| Son | Frôlement continu |
| Défaillance | Palette pliée : le disque bat et clignote |

Un moulinet arrêté dit que le foyer est éteint : on ne pousse pas la porte.

### VIL-ARCHI-SIGN-05 Cadre d'affiche emboutie

| Champ | Valeur |
|---|---|
| Fonction | Tenir une affiche changeable de la compagnie ou d'un marchand |
| Matière | Fer-blanc embouti, cadre de fonte à gorge |
| Cotes (mm) | 600 × 800 ; feuille de 0,5 ; bas à 1 300 |
| Liaison | Glisse par le haut, verrou à carré de 9 |
| Mouvement | Changée au début de chaque fournée |
| Usure visible | Anciennes couches qui dépassent, mot gratté, coup de crochet |
| Son | Claquement de tôle au vent |
| Défaillance | Gorge tordue : deux affiches se lisent à la fois |

Texte d'affiche courant : « FROID ? 1 TH. » Un prix, un besoin. Le reste relève des [affiches et slogans](../../societe/lois-et-propagande/affiches-emaillees-et-slogans.md).

### VIL-ARCHI-SIGN-06 Plaque de charge

| Champ | Valeur |
|---|---|
| Fonction | Interdire un poids au-delà duquel le plancher ou l'ancrage cède |
| Matière | Laiton épais, chiffres repoussés et émaillés en rouge |
| Cotes (mm) | 300 × 150 × 3 ; chiffres de 80 ; à hauteur de hublot, 1 500 |
| Liaison | Deux rivets Ø 6, scellé d'un plomb |
| Mouvement | Fixe |
| Usure visible | Plomb refait, date de la dernière épreuve en petit |
| Son | Aucun |
| Défaillance | Plaque arrachée : amende au concierge et passage fermé |

Plaque : « 600 KG SUR CE PLANCHER. PAS 601. » Elle existe depuis la passerelle de la Cloche ([structures](structures-et-passerelles.md)).

### VIL-ARCHI-SIGN-07 Borne de distance au poste

| Champ | Valeur |
|---|---|
| Fonction | Indiquer le poste le plus proche |
| Matière | Flèche de tôle émaillée crème, chiffres noirs, lampe de veille |
| Cotes (mm) | 450 × 200 ; à 2 400 ; lampe de 15 W (K-N07) |
| Liaison | Sur potence, tournée à la main après chaque fermeture de poste |
| Mouvement | Plaque à deux faces, retournée quand le poste est éteint |
| Usure visible | Ancien chiffre qui transparaît sous la peinture |
| Son | Claquement au retournement |
| Défaillance | Lampe morte : dans le brouillard, la flèche disparaît |

Texte : « POSTE 90 M. UNE MINUTE. » Au dos : « FERMÉ. SUIVANT 210 M. » On y lit la distance qu'un corps vide ne fera pas.

## Montage dans l'ordre

1. Poser les potences et les gorges avec la façade.
2. Visser les plaques sur rondelles de plomb.
3. Accrocher enseignes et moulinets, essayer la rotation au foyer allumé.
4. Riveter les noms en Grille avant de fermer le parement.
5. Sceller les plaques de charge après épreuve.

## Pannes et réparation de fortune

- **Émail parti.** Lettres repeintes au minium par le concierge, orthographe comprise.
- **Flèche fausse.** Un passant la tourne ; les suivants perdent des minutes.
- **Enseigne volée.** La pièce repart au marché noir et le loyer continue.
- **Lampe grillée.** Godet de brai à mèche d'amiante derrière le verre.

## Pour la 3D

- `panneau(id, ...)` de l'atelier pour chaque texte, lu dans `jeu/donnees/panneaux.json` : aucun texte dans une texture. `plaque`, `rectangle`, `vis`, `rivets`, `lampe_ampoule` (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- Matières : email_bleu, email_blanc, peinture_creme, peinture_rouge, fer_blanc, laiton_mat.
- Détail : à 10 m, silhouette de la pièce morte ; à 1 m, chaîne et cadre ; à 10 cm, éclats et numéro. Au moins un texte lisible tous les 6 m.
- Animation : moulinet à vitesse liée au foyer, enseigne en balancement de 8° désynchronisé, flèche retournée en 0,4 s.

## Un détail qui raconte

L'enseigne d'un ajusteur des Presses est une petite pince à quatre doigts, numéro encore net. Le matin, un Ouvré à la main droite à trois doigts s'arrête devant et la regarde un long moment. Il ne dit rien et passe à sa file.
