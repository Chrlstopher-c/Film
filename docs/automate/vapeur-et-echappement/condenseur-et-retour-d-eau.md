# Condenseur et retour d'eau (AUT-VAP-COND)

Sous-système : [circuit vapeur](README.md). Règles : R-M01, R-M04, R-M08, R-M09, R-M10, R-V03, R-V04.

## Fonction

Le condenseur reprend une petite part de la vapeur usée et en fait de l'eau distillée, sans calcaire. Elle va d'abord au crâne, dont la chemise évapore 60 g par heure (K-T02), puis, s'il en reste, à l'accumulateur. L'esprit du 0417 est refroidi par ce que ses muscles rejettent : s'il cesse de travailler, sa tête n'est plus remplie.

Cinq questions (R-M01). Source : vapeur du [pot de détente](cheminees-dorsales.md). Transformation : condensation à l'air. Mouvement : deux flotteurs, des clapets, une pompe. Rejet : chaleur par les ailettes, trop-plein au laiton. Entretien : ailettes brossées, clapets rodés chaque saison.

## Principe et calcul

**Pourquoi il est indispensable.** La réserve de tête tient 8 h (K-T04, 0,5 L) et la journée en dure 12 (K-A02). Il manque 4 × 60 = 240 g d'eau par jour de travail. Sans condenseur, il faudrait l'acheter.

**Puissance.** Condenser 60 g/h à 1,3 bar (chaleur latente 2 244 kJ/kg) demande 60 / 3 600 × 2 244 = 37 W. Le peigne offre 24 ailettes de 60 × 35 mm, deux faces : A = 0,10 m². Avec h = 20 W/m²·K et un rendement d'ailette de 0,8 (local), Q = h A η ΔT. Dehors à -9 °C (K-V04), ΔT = 116 K : 187 W, soit 300 g/h. Devant les foyers à 40 °C (local), ΔT = 67 K : 108 W, 173 g/h. La marge couvre la suie et l'eau d'appoint.

**La tête remplie par les coups.** La colonne d'eau entre la bâche et le crâne fait 0,45 m, soit 4,4 kPa (local). Le pot de détente monte à 0,3 bar effectif à chaque coup, soit sept fois plus. Une prise de vapeur pousse sur la bâche, un clapet de pied retient la colonne : chaque coup de piston envoie un peu d'eau vers la tête, sans pompe. Pour 0,72 L en 12 h et environ 2 060 coups (4,3 charges de travail de 160 s à trois coups par seconde, K-E06), il en faut 0,35 g par coup.

**L'esprit sert d'abord.** Le tube de la tête plonge au fond de la bâche ; l'aspiration vers l'accumulateur commence 30 mm plus haut (local). Aucune came, aucun réglage : la hauteur de deux tubes donne la priorité.

**Bilan de l'accumulateur.** Réchauffer 5,74 kg d'eau de 4 à 16 bar demande une injection m = 5,74 × (858,5 − 604,7) / 1 934 = 0,753 kg (table, local), qui reste dans la cuve. Il en est sorti 0,763 kg : le circuit se referme presque. Restent 10 g par charge, soit 80 g par jour, plus la purge quotidienne (200 g, local) : 280 g à remettre.

**Pompe d'appoint.** Plongeur Ø 10, course 8 mm : 628 mm³ par aller-retour du balancier, soit environ 1 030 allers-retours et 0,65 L par jour au plus. Contre 15 bar effectifs, l'effort est de 118 N et le travail de 0,9 J, pris sur le balancier du [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md), dont un aller-retour refoule 400 J d'huile. Aucune énergie n'est créée (R-M04). Quand le robinet d'épreuve haut crache de l'eau, le chauffeur ferme le refoulement ; une décharge à 18 bar (local) renvoie alors l'eau à la bâche.

## Pièces

### AUT-VAP-COND-01 Peigne à ailettes

| Champ | Valeur |
|---|---|
| Fonction | Condense la vapeur au contact de l'air |
| Matière | Deux collecteurs de laiton, ailettes creuses de cuivre embouties et brasées |
| Cotes (mm) | 24 ailettes 60 × 35 × 3, pas 9 ; hauteur totale 220 |
| Liaison | Côté gauche du dos, sur quatre entretoises vissées ; prise Ø 14 au pot |
| Mouvement | Fixe ; givre et buée s'y déplacent |
| Usure visible | Ailettes tordues, vert-de-gris en bas (R-V03) ; au froid, les ailettes chaudes sont noires et mouillées, les autres blanches de givre |
| Son | Crépitement de dilatation après les premiers coups |
| Défaillance | Ailette percée : fil de vapeur blanche, niveau de bâche en baisse |

La limite du givre est un indicateur lisible à un mètre : plus le 0417 peine, plus elle descend le long du peigne.

### AUT-VAP-COND-02 Bâche à condensats

| Champ | Valeur |
|---|---|
| Fonction | Recueille l'eau, la pousse vers la tête, sert la pompe |
| Matière | Laiton 70/30 étamé à l'intérieur, fonds emboutis |
| Cotes (mm) | Ø 60 × 110, 0,3 L ; tubes plongeurs Ø 6 ; trop-plein à 100 ; bouchon de purge 1/8 de pouce |
| Liaison | Vissée sous le peigne ; trop-plein vers la [cheminée de laiton](cheminees-dorsales.md) (mise à l'air à travers un orifice de 1 mm) |
| Mouvement | Fixe ; l'eau y danse à chaque pas |
| Usure visible | Glace de niveau embuée, repère rouge frappé à 30 |
| Son | Gargouillis, puis un « ploc » par coup |
| Défaillance | Fuite au fond : la tête chauffe dans la journée, vers la limite de 60 °C (K-T01) |

L'orifice de 1 mm laisse sortir l'air sans vider la pression d'une bouffée.

### AUT-VAP-COND-03 Clapet de pied et flotteur de tête

| Champ | Valeur |
|---|---|
| Fonction | Retient la colonne d'eau et arrête la montée quand le crâne est plein |
| Matière | Bille de porcelaine, siège de bronze ; flotteur de cuivre mince |
| Cotes (mm) | Bille Ø 7 ; siège Ø 5 ; flotteur Ø 22 ; levée 2 |
| Liaison | Clapet au pied du tube de cuivre ; flotteur à l'arrivée dans le [réservoir de tête](../tete/couronne-et-chemise-d-eau.md) |
| Mouvement | La bille saute à chaque coup ; le flotteur ferme au plein |
| Usure visible | Bille rayée, siège cerné de brun |
| Son | Tintement de porcelaine, très net à l'arrêt |
| Défaillance | Bille coincée ouverte : la colonne redescend, la tête n'est plus servie |

### AUT-VAP-COND-04 Pompe d'appoint

| Champ | Valeur |
|---|---|
| Fonction | Remet l'eau perdue dans l'accumulateur |
| Matière | Corps de bronze phosphoreux, plongeur d'acier au creuset, garniture de tresse graphitée |
| Cotes (mm) | Plongeur Ø 10, course 8 ; billes Ø 6 ; levier qui ramène à 8 la course de 50 d'un plongeur du multiplicateur (local) |
| Liaison | Deux vis sur le bâti du multiplicateur ; refoulement cuivre Ø 4 |
| Mouvement | Un refoulement à chaque aller-retour du balancier |
| Usure visible | Plongeur poli, perle d'eau sur la garniture |
| Son | « Tic » mouillé, un coup de tiroir sur deux |
| Défaillance | Garniture sèche : la pompe aspire l'air et claque à vide |

Un robinet à clé coupe le refoulement pour le démontage (R-M08).

### AUT-VAP-COND-05 Double retenue et décharge

| Champ | Valeur |
|---|---|
| Fonction | Empêche les 16 bar de l'accumulateur de refluer vers la bâche |
| Matière | Deux clapets à bille d'acier en série, décharge à ressort, corps de laiton |
| Cotes (mm) | Billes Ø 5 ; décharge tarée à 18 bar (local) ; corps 60 × 24 × 24 |
| Liaison | Vissé au raccord bas de l'[accumulateur](../energie-embarquee/accumulateur-vapeur.md) |
| Mouvement | S'ouvre au coup de pompe |
| Usure visible | Calamine aux filets, plomb du tarage |
| Son | Deux claquements rapprochés |
| Défaillance | Les deux billes marquées : eau bouillante dans la bâche, ébullition brutale, le laiton crache un jet |

### AUT-VAP-COND-06 Burette de secours

| Champ | Valeur |
|---|---|
| Fonction | Remplir à la main le réservoir de tête quand le corps est froid et ne condense rien |
| Matière | Fer-blanc embouti, bec long en laiton |
| Cotes (mm) | 0,25 L ; bec 90 ; bouchon à chaînette |
| Liaison | Pendue à un crochet sur la hanche droite |
| Mouvement | Versée par la main droite |
| Usure visible | Bosses, fond rouillé, niveau gratté à la pointe |
| Son | Glouglou clair dans le métal vide |
| Défaillance | Remplie d'eau de rue : calcaire sur la chemise de tête en une semaine |

L'eau distillée s'achète ; l'eau de rue est gratuite et ruine lentement la chemise. Les insolvables choisissent vite.

## Montage dans l'ordre

1. Visser le peigne (COND-01) sur ses entretoises ; l'essayer plongé dans un baquet, à l'air comprimé.
2. Suspendre la bâche (COND-02), brancher le trop-plein.
3. Poser le clapet de pied (COND-03) puis le cuivre vers la tête.
4. Monter la pompe et son levier (COND-04), puis la double retenue (COND-05), bille par bille.
5. Remplir la bâche, donner vingt coups à vide, vérifier l'arrivée au crâne.

## Pannes et réparation de fortune

Une ailette percée s'écrase à la pince et se sertit : on perd un vingt-quatrième de surface. Un clapet qui fuit se nettoie au fil de cuivre ; une bille fendue se remplace par une perle de porcelaine. Si tout manque, le chauffeur applique un linge de mailles trempé sur son front et travaille au quart de sa force, la couronne (K-T03) fumant à peine.

## Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) pour le réseau d'ailettes et la boulonnerie (R-P04). Matériau du peigne piloté par un paramètre unique « front de givre » de 0 à 1. Animation : « ploc » d'eau dans la glace de niveau, bille du clapet 2 mm, levier de pompe 50 mm en entrée et 8 en sortie. Gouttes sous la bâche seulement après un effort.

## Un détail qui raconte

L'ailette la plus basse est polie comme un miroir sur un coin. La nuit, à l'alcôve, le 0417 y passe le doigt avant que le givre ne prenne : tant qu'elle reste tiède, il lui reste de la vapeur.
