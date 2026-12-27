# BES-ROUL-PLI La roue de pli

## 1. Nom, famille, code

Roue de pli, courrier du Guichet. Famille : [Rouleurs](README.md) (K-B04). Code `BES-ROUL-PLI`.

## 2. Métier, et pourquoi cette forme

Le [Pli](../../communications/poste-et-colis.md) arrive au casier d'un Postier, et le destinataire paie 0,5 th pour l'ouvrir. La roue fait la navette entre le guichet et ces casiers. Un [coursier](../gabarits/coursiers.md) va à la même allure sur deux jambes, mais sa cuve doit être remplie à chaque 1,7 km. Une seule roue n'a qu'un point au sol et se glisse dans une file de 0,8 m ; un volant lui sert à la fois de réserve et d'aplomb (R-B03). Elle ne peut pas rester longtemps à attendre : sa réserve fuit.

## 3. Silhouette

Une grande roue debout, plus haute qu'un passant assis sur un porteur, flanquée de deux sacoches. Dans l'anneau immobile, une petite tête de laiton et deux bras courts, tandis que la jante tourne autour d'eux. À l'arrêt, elle pivote lentement sur elle-même sans tomber.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Diamètre, largeur avec sacoches | 1,5 m ; 800 mm |
| Masse | 180 kg (local) : volant 40, jante 55, anneau 38, buste et casier 32, sacoches 15 |
| Énergie | volant d'acier, Ø 700, 40 kg, 3 000 tr/min, 34 Wh |
| Puissance | 140 W à pleine allure, 0,7 kW à la relance (local) |
| Vitesse | 4 m/s en ligne, 1 m/s en virage |
| Autonomie | 3,4 km à sec, 3 km avant de vaciller |
| Recharge | relance à la dynamo, près de 3 min (local) |

**Le volant.** Disque plein : I = 40 × 0,35² / 2 = 2,45 kg·m². À 314 rad/s, E = I ω² / 2 = 121 kJ, soit 34 Wh. Son bord file à 110 m/s, d'où la grille.

**La route.** Roulement 0,015 (local) : 26 N ; avec la transmission, 36 N. 121 kJ / 36 N = **3,4 km**. Un tour de quartier par la file intérieure, 377 m, lui prend un neuvième.

**Le rapport.** Chaîne 12 sur 48, puis pignon 12 dans la couronne de 180 : 60. Le volant à 3 000 tr/min donne 50 tr/min à la jante, 3,9 m/s. À 2 000, elle ne fait plus que 2,6 : on entend à son allure ce qui lui reste.

**L'attente.** Paliers et brassage d'air sous la grille coûtent 40 W (local). Vide de route, le volant meurt en 50 min ; chaque minute devant une porte close lui retire 67 m. Chaque arrêt et redémarrage, patinage compris, 80 m.

**Le virage.** Le volant porte un moment cinétique de 770 kg·m²/s. Tourner à 1 m/s sur 3,5 m de rayon exige 220 N·m pour le faire pivoter, plus 40 pour la force centrifuge. Elle les prend à son poids, 180 × 9,81 × 0,75 = 1 324 N·m, en se couchant : **11°**. À 4 m/s il lui faudrait 48° alors que les sacoches raclent vers 45°, et sur givre elle glisserait bien avant. Tous les coins de son circuit tournent du même côté : les éraflures en arc sont sur un seul flanc.

**Debout à l'arrêt.** Penchée de 1°, elle ne tombe pas : son poids la fait tourner sur place à 1,7° par seconde, un tour en trois minutes et demie. Plus le volant ralentit, plus elle tourne vite.

**Le compte.** Corps inscrit 6 000 th (local), 4,3 th d'intérêts par jour (K-A06 au prorata). Cinq tournées, de 6 h à 18 h, cinq relances : la dynamo facture chacune 2 th, le prix d'un échange de caisse (K-A05), pour 34 Wh au lieu de 300. Journée de 14 th (K-A03), sortie de 14,3 : −0,3 th par jour, et davantage si on la fait attendre.

**Cinq questions (R-M01).** Source : moteur 110 V de la dynamo. Transformation : volant, chaîne, cônes, couronne. Mouvement : jante, bras. Rejet : chaleur des cônes, sifflement d'air. Entretien : elle graisse ses galets ; la dynamo change les roulements du volant.

## 5. Anatomie

### BES-ROUL-PLI-01 Jante et anneau à galets

| Champ | Valeur |
|---|---|
| Fonction | Rouler autour d'un corps qui reste droit |
| Matière | Jante de fer à bandage d'acier strié, anneau fixe d'acier, douze galets de bronze |
| Cotes (mm) | Jante Ø 1 500 × 90 ; anneau Ø 1 250 ; galets Ø 80 |
| Liaison | Huit galets porteurs, quatre de guidage, sur axes à graisseur (R-M08) |
| Mouvement | Jante à 50 tr/min, galets à près de 900 |
| Usure | Bandage aminci d'un côté, portée des galets miroir, un galet plus neuf |
| Son | Roulement continu, un « toc » par tour quand un galet a un plat |
| Défaillance | Galet grippé : la jante entraîne l'anneau et le buste bascule cul par-dessus tête |

### BES-ROUL-PLI-02 Volant sous grille

| Champ | Valeur |
|---|---|
| Fonction | Garder l'énergie et la tenir debout |
| Matière | Disque d'acier au creuset (K-M07), roulements à billes, grille de laiton |
| Cotes (mm) | Ø 700, 40 kg ; carré de 22 en bout d'axe derrière une roue libre |
| Liaison | Axe en travers, parallèle à celui de la jante, dans l'anneau |
| Mouvement | 3 000 tr/min, même sens que la jante : tourné à l'envers, il la coucherait vers l'extérieur des virages |
| Usure | Grille bosselée, poussière agglutinée en croissant |
| Son | Sifflement grave qui descend avec la réserve |
| Défaillance | Roulement qui chauffe : hurlement, odeur d'huile brûlée, réserve perdue en quelques minutes |

### BES-ROUL-PLI-03 Embrayage à cônes et couronne intérieure

| Champ | Valeur |
|---|---|
| Fonction | Lier, délier et freiner |
| Matière | Chaîne sous carter, deux cônes de fonte et de bronze, pignon d'acier, couronne de fonte |
| Cotes (mm) | Chaîne z 12 et z 48 ; cônes Ø 160 ; pignon z 12 dans couronne z 180, module 4, entraxe 336 |
| Liaison | Couronne boulonnée au voile de la jante ; pignon porté par l'anneau (R-M02) |
| Mouvement | Pignon à 750 tr/min, jante à 50, dans le même sens |
| Usure | Cônes vernis par le patinage, dents de couronne polies sur tout le tour |
| Son | Miaulement au départ, silence en route |
| Défaillance | Cône gras : elle ne démarre plus qu'en se laissant pousser |

### BES-ROUL-PLI-04 Buste et bras courts

| Champ | Valeur |
|---|---|
| Fonction | Voir la route et glisser les plis |
| Matière | Tête de laiton à deux petites optiques, bras à câbles, pinces plates |
| Cotes (mm) | Tête de 180 ; bras de 420 ; pinces de 60 × 3 |
| Liaison | Sur l'anneau fixe ; barillet remonté par un galet (K-E14) |
| Mouvement | Un pli pris et glissé en 2 s, sans que la jante s'arrête de le contourner |
| Usure | Pinces blanchies au bout, col cerclé d'une réparation |
| Son | Cliquetis de pinces, deux coups de timbre devant le poste |
| Défaillance | Câble gelé : la pince reste fermée sur le pli et le Postier doit le lui arracher |

### BES-ROUL-PLI-05 Casier à dix-huit fentes

| Champ | Valeur |
|---|---|
| Fonction | Tenir une tournée en ordre |
| Matière | Tôle de laiton, numéros émaillés, clapets |
| Cotes (mm) | 18 fentes de 70 × 24 pour des plis de 100 × 60 roulés dans leur étui |
| Liaison | Sous le buste, dans l'anneau |
| Mouvement | Chaque clapet retombe quand la fente est vide |
| Usure | Numéros repeints, la fente 7 élargie |
| Son | Tintement d'étui qui tombe |
| Défaillance | Clapet perdu : un pli saute au premier pavé |

Dix-huit, comme les inscrits d'un poste (K-P06) : une tournée remplit le casier d'un Postier.

### BES-ROUL-PLI-06 Sacoches et béquille

| Champ | Valeur |
|---|---|
| Fonction | Porter les plis de réserve, se coucher sans casser |
| Matière | Sacoches de mailles sur cadre de fer, béquille d'acier à patin |
| Cotes (mm) | Sacoches de 400 × 300 ; béquille de 600 |
| Liaison | Sur l'anneau, de part et d'autre |
| Mouvement | La béquille sort quand la came sent le volant sous 600 tr/min |
| Usure | Un flanc raclé en arcs jusqu'au métal, l'autre presque intact |
| Son | Raclement bref au coin, choc du patin |
| Défaillance | Béquille faussée : elle tombe sur la couronne et casse une dent |

## 6. Expression

Quatre canaux (R-B05) : **précession** (lente, vive, affolée), **sifflement** du volant, **tête** qui se penche dans l'anneau, **timbre**.

- **Peur** : devant un corps sur la voie, elle couche la jante d'un bord à l'autre et freine aux cônes.
- **Joie** : relance faite, elle part d'un miaulement et passe la première file debout sans pencher.
- **Fatigue** : sous 1 000 tr/min elle décrit des ronds de plus en plus larges, puis cherche un mur et sa béquille.

## 7. Comportement, langage, vie sociale

Toutes les trois heures, de 6 h à 20 h, elle part de derrière le guichet, sur la file intérieure. Elle est la plus rapide de la rue et ne peut doubler personne : derrière la [chèvre](chevre-a-vapeur.md), elle roule à 1 m/s et perd sa réserve en patience. Elle ne dit rien aux passants. Un coup de timbre : un pli pour ce poste. Deux : un pli qu'on a ouvert en route. Un voisin qui lui donne un tour de manivelle, à 300 W pendant une minute, lui rend 500 m ; il demande en retour à lire un numéro de fente.

## 8. Trois individus

- **Toupie** : elle attend ses relances sans béquille et tourne si fort à la fin qu'on s'écarte. Elle dit que se coucher devant la dynamo est ce qui donne l'idée de l'y laisser.
- **Fente-de-Trop** : sous la dix-huitième fente, elle en a percé une autre, pour les plis sans plomb. Le jour où l'Huissier la comptera, elle paiera chacun au prix d'une contrebande.
- **La Rayée** : on lui a changé le sens de tournée pendant une fournée de travaux. Elle porte des arcs sur les deux flancs et les montre comme une ancienneté.

## 9. Pannes et mort

Roulement du volant, galet à plat, cône gras, chute sur givre. Couchée volant mort, elle attend qu'on la relève et qu'on la porte : 180 kg, deux porteurs (K-H05). À la refonte, le volant passe tel quel à la suivante ; la tête est rabotée.

## 10. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : couronne intérieure, galets, chaîne (R-P04). 45 000 triangles au plus.
- Cycles : repos (précession lente) ; marche (avance = 1, jante, galets, volant) ; travail (glisse un pli, 2 s) ; froid (couchée sur béquille) ; parle.
- Ancres : prise_volant, prise des plis, interaction action='relancer'.
- Ce qu'on voit et entend : le volant flou derrière la grille, la tête immobile dans la jante qui tourne, le sifflement qui descend.
- Plan idéal : au ras du coin de rue, la roue se couche de 11°, la sacoche frôle le pavé, puis elle se redresse et file.
