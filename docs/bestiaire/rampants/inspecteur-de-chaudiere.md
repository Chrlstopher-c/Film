# BES-RAMP-INSP Inspecteur de chaudière

Sous-système : [rampants](README.md). Constantes : K-B05, K-E10, K-M06, K-T01, K-N06, K-A03. Règles : R-B03, R-B05, R-B08, R-M06, R-M09.

## 1. Nom, famille, code

Inspecteur de chaudière, famille des rampants, code BES-RAMP-INSP. Surnom : « le tape-rivet ». Il porte au dos une plaque « Ne pas sceller sans compter » : tradition née d'un Inspecteur oublié dans un corps de chauffe refermé.

## 2. Métier, et pourquoi cette forme

Il entre dans les [corps de chauffe](../../energie/chaudiere-mere/corps-de-chauffe.md) vidés pendant les purges et cherche, au son, le rivet desserré et la tôle amincie. L'entrée est un trou de visite ovale de 400 × 300 (local) : il doit être plat. Les parois sont des cylindres d'acier, plafond compris : il se tient par des chenilles aimantées, sans rien serrer. Et l'oreille et le marteau sont ses deux seuls organes importants. Le reste n'est qu'un porteur pour eux (R-B03).

## 3. Silhouette

Une galette ovale entre deux chenilles larges, un cornet évasé pointé vers la paroi à l'avant. Un bras court lève et abat un petit marteau. Un câble part de la queue et file vers l'ouverture : de loin, on dirait qu'on le tient en laisse, et c'est vrai.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 0,45 m de long, 0,28 de large, 0,16 de haut |
| Masse | 14 kg |
| Puissance | 40 W en moyenne, pointe 70 W (K-B05) |
| Vitesse | 50 mm/s |
| Énergie | 24 V par câble depuis une caisse standard (K-E10) posée au trou de visite |
| Autonomie | 5 h à 60 W ; barillet pour l'esprit |

**Calcul (R-B08).** Monter à la verticale : 14 × 9,81 × 0,05 = 7 W. Décoller les patins aimantés : moins de 1 W. Avec moteurs, marteau et lampe, 40 W de moyenne. Le câble de 30 m a deux conducteurs de cuivre de 1,5 mm² : résistance 0,70 Ω, soit 1,75 V perdus à 2,5 A, 7 %. Une caisse de 300 Wh couvre cinq heures, plus qu'une purge.

## 5. Anatomie

### BES-RAMP-INSP-01 Châssis plat

| Champ | Valeur |
|---|---|
| Fonction | Porter les organes et passer le trou de visite |
| Matière | Coque de laiton 70/30 embouti, châssis d'acier, vis fendues |
| Cotes (mm) | 450 × 280 × 160 ; tôle 1,5 ; arêtes rayon 25 (local) |
| Liaison | Les chenilles se vissent sur les flancs ; capot à quatre quarts de tour |
| Mouvement | Fixe ; l'avant se soulève de 30° sur un essieu décalé |
| Usure visible | Dessous rayé par les croûtes de tartre, dos bosselé par les chutes |
| Son | Résonne sourdement quand il cogne une cloison |
| Défaillance | Capot mal verrouillé : il accroche le trou de visite à la sortie |

### BES-RAMP-INSP-02 Chenille aimantée

| Champ | Valeur |
|---|---|
| Fonction | Coller à l'acier, au mur comme au plafond |
| Matière | Maillons de bronze, patins d'acier au cobalt aimanté (local), barbotins d'acier |
| Cotes (mm) | Deux chenilles de 40 de large ; patins 20 × 30 ; 5 patins au contact par côté |
| Liaison | Barbotin moteur à l'arrière, roue de renvoi tendue par un ressort |
| Mouvement | Déroulement continu ; chaque patin se décolle en basculant sur la roue |
| Usure visible | Paillettes de fer collées en brosse aux patins, à essuyer à chaque sortie |
| Son | Chapelet de « clic » métalliques, un par patin |
| Défaillance | Aimant désaimanté par un choc ou une chauffe : un « clic » manque dans la série |

Chaque patin, à 0,5 T sur 600 mm², tient F = B² A / (2 µ0) = 60 N. Dix patins : 597 N pour 137 N de poids, soit une marge de 4,3 au plafond. Au mur, la friction à 0,4 (local) donne 239 N, marge 1,7. Une couche de tartre de 1 mm divise la force par deux environ (local). Au-delà de 2 mm il tombe du plafond. Son métier consiste justement à trouver le tartre, et il le découvre parfois de la pire façon.

### BES-RAMP-INSP-03 Marteau à came

| Champ | Valeur |
|---|---|
| Fonction | Frapper un rivet, toujours avec la même force |
| Matière | Tête d'acier trempé, manche à lame-ressort, came en escargot |
| Cotes (mm) | Tête 40 g, Ø 18 ; manche 120 ; énergie 0,15 J (local) |
| Liaison | Axe devant le cornet, petit moteur à courant continu (R-M06) |
| Mouvement | La came arme le ressort puis le lâche ; 3 coups par seconde en régime, un seul sur un doute |
| Usure visible | Tête aplatie en facette, came polie sur la rampe |
| Son | « Ting » clair sur rivet sain, « toc » mat sur rivet lâche |
| Défaillance | Ressort cassé : le marteau tombe mollement et tout sonne faux |

La force constante est la condition de la mesure : on ne compare que des coups identiques.

### BES-RAMP-INSP-04 Cornet et peigne de lames

| Champ | Valeur |
|---|---|
| Fonction | Entendre la réponse du rivet et la traduire en mouvement |
| Matière | Cornet de laiton, boîte à neuf lames d'acier accordées, aiguilles d'émail |
| Cotes (mm) | Cornet Ø 70 ; lames épaisses de 0,5, longues de 28,6 (500 Hz) à 10,1 (4 000 Hz) |
| Liaison | Sous le capot avant ; les lames sont visibles par un verre de 90 × 30 |
| Mouvement | Chaque lame vibre seulement à sa fréquence ; son aiguille tremble et reste un instant |
| Usure visible | Verre rayé, lames bleuies au revenu |
| Son | Un accord ténu, à peine audible, répété après le coup |
| Défaillance | Suie ou eau dans la boîte : les lames aiguës restent muettes et tout lui paraît fêlé |

Fréquence d'une lame encastrée : f = 0,1615 × h / L² × √(E/ρ), avec √(E/ρ) = 5 048 m/s pour l'acier. Un rivet sain fait vibrer les lames aiguës longtemps ; un rivet fêlé les laisse immobiles et excite les basses, brièvement. La signature d'un rivet tient donc dans neuf aiguilles.

### BES-RAMP-INSP-05 Laisse et tambour

| Champ | Valeur |
|---|---|
| Fonction | Alimenter, et ramener le corps s'il tombe froid |
| Matière | Deux conducteurs de cuivre gainés de toile d'amiante, âme d'acier |
| Cotes (mm) | 30 m ; Ø 9 ; tambour Ø 200 à cliquet (local) |
| Liaison | Cosses vissées à la caisse ; mousqueton d'acier à la queue de l'Inspecteur |
| Mouvement | Se déroule en suivant la marche ; rappel à la manivelle |
| Usure visible | Gaine rapiécée de fil, marques à la peinture tous les 5 m |
| Son | Frottement de corde sur le bord du trou de visite |
| Défaillance | Gaine percée, court-circuit ; étincelle bleue et noir complet |

### BES-RAMP-INSP-06 Chambre d'esprit mouillée

| Champ | Valeur |
|---|---|
| Fonction | Tenir le régulateur sous 60 °C (K-T01) dans une cuve encore tiède |
| Matière | Boîte de laiton, 10 mm de laine de laitier, réservoir et mèche de fil d'acier |
| Cotes (mm) | 120 × 90 × 70 ; réserve 0,25 L (local) |
| Liaison | Sous le dos, évent à clapet sur le dessus |
| Mouvement | Évaporation lente, buée intermittente à l'évent |
| Usure visible | Cernes de calcaire autour de l'évent |
| Son | Petit sifflement quand il force |
| Défaillance | Cuve humide : l'eau ne s'évapore plus, l'esprit chauffe et compte de travers |

Entré à 80 °C, il reçoit environ 19 W à travers l'isolant et en fabrique 15 : à 34 W, il évapore 52 g/h, soit 4 h 45 de réserve. La Fonderie l'envoie avant que la cuve soit à 60 °C, pour gagner une heure de chauffe.

### BES-RAMP-INSP-07 Poinçon

| Champ | Valeur |
|---|---|
| Fonction | Marquer le rivet condamné |
| Matière | Pointe d'acier sur ressort, craie de chaux en porte-mine |
| Cotes (mm) | Pointe Ø 6 ; craie Ø 10 × 60 |
| Liaison | Sous le menton du cornet |
| Mouvement | Un coup, puis un trait en arc |
| Usure visible | Craie raccourcie, poussière blanche sur la coque |
| Son | Crissement bref |
| Défaillance | Craie mouillée : la marque s'efface avant que le riveur vienne |

## 6. Expression (R-B05)

Canaux : les **neuf aiguilles**, qui trahissent ce qu'il entend ; le **marteau**, qui parle en coups ; l'**inclinaison de l'avant** ; l'évent de vapeur.

- **Peur** : le marteau levé ne retombe pas, les chenilles reculent d'un patin, toutes les aiguilles à zéro.
- **Joie** : sur une chaudière saine, il frappe une mesure de trois notes et les aiguilles dansent.
- **Fatigue** : les coups s'espacent, il oublie de relever le cornet et traîne sur la tôle.

## 7. Comportement, langage, vie sociale

Une cuve de 1,6 m par 6 m porte environ 1 070 rivets au pas de 60 (K-M06, Ø 20) : 36 minutes. Les [équipes de chauffe](../../energie/chaudiere-mere/equipes-de-chauffe.md) attendent son rapport pour rallumer, et le bousculent. Il répond en frappant : une fois pour « sain », trois fois pour « sortez ». Ses conclusions sont les seules que les chauffeurs croient. La Fonderie, quand elle refuse de réparer, lui fait passer les cames à la graveuse pour qu'il entende moins fin.

## 8. Trois individus

- **Do-Dièse** a une neuvième lame fendue et n'entend plus rien au-dessus de 3 100 Hz. Il frappe deux fois chaque rivet et reste le plus lent et le plus exact du quartier.
- **Félix-le-Fêlé** a refusé de signer un corps de chaudière que la Fonderie voulait rallumer. Il a perdu son câble neuf, travaille avec un vieux, raccordé en six endroits, et frappe tout ce qu'il rencontre, y compris les Huissiers.
- **Petit-Nacre** est resté huit mois dans un corps scellé, barillet remonté par sa marche sur les parois. Il en est sorti avec une carte de chaque rivet en mémoire et une peur des portes qu'on ferme.

## 9. Pannes et mort

Chute du plafond sur tartre, câble sectionné par une trappe refermée, chambre d'esprit sèche. Réparation de fortune : un patin de plus limé dans une vieille grille de foyer. Mort, il se retrouve à la laisse : on tire, les aimants résistent, on tire à trois. Si la cuve est rallumée sans lui, on l'apprend au premier coup de tambour, quand on remonte une cosse fondue.

## 10. Pour la 3D

- Générateurs : chenille à patins instanciés, peigne de lames paramétré par longueur, câble suivant une courbe à gravité.
- Animation : marteau à 3 Hz, aiguilles en oscillation amortie, chenilles à 50 mm/s.
- Plan idéal : intérieur noir et courbe d'une chaudière, son unique lampe au plafond, la tête en bas, les rangées de rivets fuyant comme une constellation.
