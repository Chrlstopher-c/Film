# BES-ORD-OEIL Œil de rue

Sous-système : [machines de l'ordre](README.md). Constantes : K-B09, K-V04, K-V05, K-N07, K-M01, K-M02. Règles : R-B02, R-B05, R-B08, R-M03, R-M07, R-S02.

## 1. Nom, famille, code

Œil de rue, fixe de surveillance, code BES-ORD-OEIL. On dit « le Miroir ». Il est scellé à une façade, endetté comme les autres, et ne la quitte qu'à la refonte.

## 2. Métier, et pourquoi cette forme

Il doit trouver, la nuit et dans le brouillard, les corps qui se chauffent hors du compte : piquages clandestins, injections à la sauvette, réunions d'Ouvrés tièdes. La lumière montre des silhouettes à 90 m (K-V05) sans dire lesquelles sont tièdes, et une image demanderait une plaque à révéler. Il regarde donc la chaleur : un miroir creux ramasse le rayonnement et le concentre sur une lame qui se courbe en chauffant. Sa forme en découle : une coupe large au bout d'un col, qui doit rester froide pour ne pas se voir elle-même.

## 3. Silhouette

Une potence sort d'un mur au premier étage et porte une coupe de métal inclinée vers la rue. Sous la coupe, une petite boîte à cadran. La coupe tourne d'un cran, s'arrête, tourne d'un autre cran, jamais dans l'ordre qu'on attend.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 0,9 m de saillie, coupe Ø 300 (K-B09) |
| Masse | 35 kg |
| Puissance | 2 W en moyenne, moteur de remontage sur le réseau 110 V (K-N07) |
| Vitesse | un arrêt toutes les 6 s, sur ±70° |
| Portée | environ 15 m pour un gabarit à vapeur |
| Autonomie | illimitée tant que le réseau tient ; barillet de 30 h sinon |

**Calcul (R-B08).** Un capot couvert de suie (émissivité 0,9, local) à −2 °C dans de l'air à −9 °C (K-V04) émet environ 27 W/m² de plus que le fond ; une cheminée à 120 °C, 970 W/m². Pour 0,8 m² de capot et 0,05 m² de cheminée, à 10 m, le miroir de 0,071 m² capte 16 mW. Lame de 20 × 4 × 0,05 en laiton et acier : capacité 0,015 J/K, pertes 1,6 mW/K, constante de temps 9 s. Pendant un arrêt de 6 s elle gagne 3,9 K et fléchit de 0,16 mm ; le levier à 15 donne 2,5 mm à l'aiguille. Le seuil est à 1 mm, atteint jusqu'à 15 m.

**La conséquence.** Un Ouvré sans vapeur, immobile, à la température de l'air, n'existe pas pour l'Œil. Un capot de laiton poli émet neuf fois moins qu'un capot noir de suie : la mesure voit mieux les chauffeurs que les affranchis. Pour lui échapper, il faut se laisser refroidir. Un [Huissier](huissier-de-chaleur.md), qui n'a pas de vapeur, passe sous lui sans déclencher.

## 5. Anatomie

### BES-ORD-OEIL-01 Miroir creux

| Champ | Valeur |
|---|---|
| Fonction | Ramasser le rayonnement et le concentrer |
| Matière | Cuivre argenté repoussé, bord roulé, grille de fil |
| Cotes (mm) | Ø 300, foyer à 140 |
| Liaison | Trois bras d'acier à vis de réglage sur la tête du col |
| Mouvement | Fixe dans la coupe |
| Usure visible | Argent jauni, essuyé au centre seulement ; givre au bord |
| Son | Tintement sous le grésil |
| Défaillance | Buée ou suie : l'Œil devient aveugle jusqu'au passage d'un essuyeur |

### BES-ORD-OEIL-02 Double lame et aiguille

| Champ | Valeur |
|---|---|
| Fonction | Traduire la chaleur en mouvement, sans confondre avec le temps qu'il fait |
| Matière | Deux lames bilames identiques laiton-acier, noircies ; palonnier, aiguille d'acier bleui |
| Cotes (mm) | 20 × 4 × 0,05 chacune ; aiguille 60 |
| Liaison | Une lame au foyer, l'autre à l'ombre du même bâti |
| Mouvement | L'aiguille ne bouge que sur la différence entre les deux |
| Usure visible | Noir de fumée écaillé, repères au burin |
| Son | Aucun |
| Défaillance | Lame d'ombre éclairée par un reflet : il ignore tout, ou signale la Scorie |

Le redoux et le gel chauffent les deux lames de même : seul le rayonnement du miroir compte.

### BES-ORD-OEIL-03 Cames à 37 et 41 dents

| Champ | Valeur |
|---|---|
| Fonction | Choisir la direction du regard de façon qu'on ne puisse pas l'apprendre |
| Matière | Deux roues de laiton à came, pignon d'acier, palonnier |
| Cotes (mm) | Pignon 12, roues 37 et 41 dents, module 0,5 ; entraxes 12,25 et 13,25 (K-M02) |
| Liaison | Un pignon mène les deux roues (R-M03) ; la somme des cames va au col |
| Mouvement | Une dent par cran de 6 s |
| Usure visible | Rampes polies inégalement |
| Son | Échappement net, puis un glissement |
| Défaillance | Une came grippée : il balaie un cycle court que les voisins apprennent en un soir |

La suite des positions ne revient qu'au bout de 37 × 41 = 1 517 crans, soit 2 h 32. Les [petites coulées](../gabarits/petites-coulees.md) la récitent sans faute et la vendent contre une burette.

### BES-ORD-OEIL-04 Col pivotant

| Champ | Valeur |
|---|---|
| Fonction | Porter la coupe à l'écart du mur et l'orienter |
| Matière | Tube de fer, pivot de bronze, secteur denté, contrepoids de fonte |
| Cotes (mm) | Saillie 900 ; secteur module 1, rayon 112, 100 dents sur 160° |
| Liaison | Platine à quatre boulons carrés scellés dans la brique |
| Mouvement | ±70° en lacet, sans à-coup entre deux arrêts |
| Usure visible | Coulures de rouille sous la platine, affiches collées au mortier autour |
| Son | Grincement quand le graisseur est en retard |
| Défaillance | Boulon sorti : la coupe pend et regarde le trottoir |

### BES-ORD-OEIL-05 Volet

| Champ | Valeur |
|---|---|
| Fonction | Protéger le miroir ; et, pour lui, se détourner |
| Matière | Deux demi-disques de tôle de laiton |
| Cotes (mm) | Ø 310 |
| Liaison | Axe au bord de la coupe, ressort d'ouverture, levier à came |
| Mouvement | Se ferme en une seconde |
| Usure visible | Bords qui ne joignent plus, lumière dans la fente |
| Son | Double claquement |
| Défaillance | Ressort mort : il reste fermé, et il est soupçonné |

Sa seule liberté est là. Il peut fermer le volet ; mais chaque fermeture envoie un jeton marqué « fermé ».

### BES-ORD-OEIL-06 Horloge poinçonneuse

| Champ | Valeur |
|---|---|
| Fonction | Frapper sur un jeton l'heure et le secteur vus |
| Matière | Mouvement à échappement, trois roues à poinçons, plaque au numéro fixe |
| Cotes (mm) | Jeton Ø 30 × 12, laiton, 80 g |
| Liaison | Sous la coupe, détente lâchée par l'aiguille au seuil |
| Mouvement | Un coup de poinçon, puis le jeton bascule |
| Usure visible | Poinçons émoussés, jetons mal frappés rejetés |
| Son | « Tac » que les voisins entendent à travers le mur |
| Défaillance | Heure retardée : le jeton accuse le mauvais occupant |

### BES-ORD-OEIL-07 Bouche à jeton

| Champ | Valeur |
|---|---|
| Fonction | Envoyer le jeton à l'Étude sans moteur ni fil |
| Matière | Tube de laiton, clapet à contrepoids, joint graphité |
| Cotes (mm) | Ø 32 intérieur ; lignes de 400 m |
| Liaison | Tube collecteur sous les façades, aspiré depuis l'Étude |
| Mouvement | Le clapet s'ouvre, le jeton est avalé |
| Usure visible | Bouche polie, rustines de soudure aux coudes |
| Son | Un « plop », puis un sifflement qui s'éloigne |
| Défaillance | Tube percé par le gel : le jeton reste, l'aspiration hurle |

La dépression de 0,05 bar (local) pousse le jeton de 4 N, cinq fois son poids : à 8 m/s, il arrive en 50 secondes. À l'arrivée, un godet et une clochette (R-M07).

## 6. Expression (R-B05)

Canaux : le **volet**, la **cadence des crans**, l'**inclinaison** de la coupe, le **timbre** du poinçon.

- **Peur** : la coupe se relève vers le ciel et le volet se ferme à demi.
- **Joie** : par une nuit claire, il suit la Scorie un cran de plus que prévu.
- **Fatigue** : les crans s'allongent ; le graisseur n'est pas passé.

## 7. Comportement, langage, vie sociale

Il connaît sa rue par la chaleur : tel mur tiède signale un poêle, telle fenêtre froide un départ. Il n'a pas de voix ; il échange avec la [porte-concierge](../fixes/portes-et-concierges.md) de l'immeuble en claquant son volet. Les jetons arrivent à la [surveillance mécanique](../../societe/lois-et-propagande/surveillance-mecanique.md) et deviennent des mandats. Les Souffleurs glissent devant lui des capes de toile d'amiante : la toile extérieure reste froide.

## 8. Trois individus

- **Le Miroir de la rue des Cornues** ferme son volet chaque nuit à l'heure d'une voisine qui pique. Il envoie un jeton « fermé » à chaque fois, et l'Étude croit à un ressort usé.
- **Vieille Lunette** a une came faussée et ne regarde plus qu'à droite. Toute la rue vit du côté gauche.
- **Quinze-Cinquante**, à sa demande, a été tourné vers une cheminée de fontaine à huile. Ses jetons sont tous justes et tous inutiles.

## 9. Pannes et mort

Givre sur le miroir, tube gelé, réseau coupé : alors son barillet le porte 30 h, puis il s'arrête la coupe ouverte. Un coup de pierre bosse le miroir et déplace le foyer ; il voit encore, mais flou. Mort, on dévisse ses quatre boulons ; le rectangle propre sur la brique reste des années, et personne n'ose s'y chauffer.

## 10. Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : roues module 0,5, vis, rivets (R-P04). Cycles : cran avec léger rebond, volet, aiguille, jeton dans le tube. Plan idéal : subjectif impossible, montrer l'aiguille en gros plan tandis que, hors champ, une porte s'ouvre ; l'aiguille monte, le poinçon tombe.
