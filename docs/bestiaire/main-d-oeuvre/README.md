# La Main-d'œuvre : le peuple des Bras (BES-BRAS)

## Rôle
Les Bras sont des Ouvrés sans corps, sans jambes et sans tête, boulonnés à demeure là où le travail arrive à eux, et alimentés par la Veine à 10 bar (K-B03, K-N06). Ils forgent, hissent, soudent, rivent et trient ce que la cité fabrique et casse. Aucun d'eux ne peut partir : leur vie sociale, leur langue et leurs révoltes se construisent entre voisins de poutre.

## Schéma de fonctionnement

```mermaid
flowchart LR
  V["Veine 10 bar abs"] --> VI["Vanne d'isolement et manomètre"]
  VI --> D["Détendeur à 8 bar effectifs"]
  D --> M["Multiplicateur 10:1, dans la platine"]
  M --> H["Huile à 80 bar vers les axes"]
  E["Réseau continu 110 V"] --> F["Moteurs fins : pinces, œil, volets"]
  H --> A["Mouvement des axes"]
  A --> R["Remontoir à rochet"]
  R --> B["Barillet et cahier de cames"]
  B --> H
  D --> X["Échappement vers le retour des condensats"]
```

Trois principes communs :

- **La vapeur reste à la platine.** Sous 2 tonnes, seuls l'huile et des câbles traversent les articulations. Au-delà, la vapeur vive passe par des joints tournants à presse-étoupe (R-M05).
- **La force vient du réseau, l'esprit vient du ressort.** Un Bras n'a ni accumulateur ni grosse batterie. Il a un barillet (K-E13), remonté par son propre mouvement ou par la clé carrée de 9 mm, 40 tours (K-E14).
- **Un travail coûte de la vapeur.** À 10 bar, échappement à 1,3 bar et rendement de 40 % (K-E04), 1 kg de vapeur donne 39 Wh mécaniques, soit 25,6 kg/h par kW. Calcul : titre après détente 0,883 ; chute d'enthalpie 2 777 − 2 426 = 351 kJ/kg ; × 0,40 = 140 kJ/kg.

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entre | Vapeur de Veine | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Entre | Ouverture ou coupure par le Vannier | [Vannes](../../energie/reseau-vapeur/vannes.md) |
| Entre | Courant continu 110 V (K-N07) | [Câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Sort | Kilogrammes relevés au compteur de platine | [Comptage](../../energie/reseau-vapeur/comptage.md) |
| Sort | Purges, fuites, condensats | [Purges, fuites et dilatation](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md) |
| Sort | Pièces triées bonnes à refondre | [Fosse aux ferrailles](../../ville/chantiers/fosse-aux-ferrailles.md) |
| Social | Grèves, caisse commune, clés | [Syndicat des Bras](../../societe/factions/syndicat-des-bras.md) |
| Récit | Le Bras de poutre du film | [Le Bras de poutre](../../societe/personnages/le-bras-de-poutre.md) |

## Assemblages

| Espèce | Code | Axes | Portée | Charge | Masse | Pointe |
|---|---|---|---|---|---|---|
| [Bras de forge](bras-de-forge.md) | BES-BRAS-FORGE | 5 | 3,9 m | 150 kg | 1,9 t | 22 kW |
| [Bras de poutre](bras-de-poutre.md) | BES-BRAS-POUTRE | 4, dont le rail | 11 m | 3 t à 4 m, 1,2 t à 11 m | 9 t | 45 kW |
| [Bras soudeur et riveur](bras-soudeur-et-riveur.md) | BES-BRAS-SOUD | 6 | 3,05 m | 100 kg | 650 kg | 9 kW |
| [Bras trieur](bras-trieur.md) | BES-BRAS-TRI | 4 | 1,3 m | 8 kg | 90 kg | 0,9 kW |
| [Colonie de bras](colonie-de-bras.md) | BES-BRAS-COLO | 40 × 5 | 2,4 m | 15 kg | 40 × 180 kg | 60 kW |

## Ce que l'on voit et entend

Des plafonds qui travaillent. Des platines de fonte boulonnées à la maçonnerie, des manomètres qui tremblent, des flexibles bruns, des volets de laiton qui s'ouvrent sur la chaleur. Sous tout cela, un fond continu de coups sur les poutres : ce n'est pas du bruit, c'est une conversation.

### Le parler de poutre
Sans bouche, un Bras parle avec la structure qui le porte. Le son court dans l'acier à 5 100 m/s environ (local) mais chaque joint riveté l'étouffe : un message lointain est **relayé**, chaque voisin le refrappe, avec son timbre. Trois timbres de base (local) : le **mat** (plat de la pince, « oui, fait »), le **clair** (pointe, « attention »), le **roulé** (doigts en rafale, « je ris » ou « je n'en crois rien »). La durée du silence entre deux coups porte le sens : court pour un nom, long pour une question. Un Bras signe chaque phrase de deux coups qui sont son nom. Les Bras refrappent aussi les fautes : la rumeur se déforme d'un bout de l'atelier à l'autre.

Les gestes complètent les coups quand le marteau-pilon couvre tout : pince ouverte tournée vers le sol (salut, « je n'ai rien contre toi »), pince fermée frappée contre sa propre platine (serment), poignet qui tourne à vide (« le temps passe, la dette aussi »).

### La culture
On ne naît pas quelque part, on y est **vissé**. Un Bras compte son âge à partir de son serrage, garde souvent le premier écrou de sa platine, et appelle « famille » les Bras qu'il peut toucher. Ceux qu'il entend sans les toucher sont des **voisins** ; au-delà, des « bruits ». L'insulte la plus dure est « dévissé ». Faute de visage, on se reconnaît à la cadence.

### Le rapport à l'immobilité
Un Bras ne peut pas marcher pour remonter son ressort (K-E14). Il le remonte en balançant son premier axe : un rochet entraîne une roue de 96 dents sur un pignon de 12 (module 2, a = 2 × (96 + 12) / 2 = 108 mm, K-M02). Un balancement de 60° fait tourner la roue d'un sixième de tour, donc l'arbre de remontage de 8/6 = 1,33 tour : exactement ce qu'il faut par heure pour compenser 40 tours en 30 heures (K-E13, K-E14). La nuit, dans les ateliers éteints, tous les Bras oscillent une fois par heure. Un Bras immobile plus de 30 heures s'arrête, donc meurt, sauf si un voisin le remonte à la clé. **Remonter son voisin** est le geste d'amour le plus grave qui existe.

Être arrêté n'est donc jamais un repos. Une grève de Bras n'est pas l'immobilité : c'est la « main ouverte », pinces écartées, aucun outil saisi, et ce seul balancement horaire. La Fonderie répond en confisquant les clés et en bridant les premiers axes.

La chaleur de repos se paie aussi. Une platine tenue chaude perd environ 600 W (local), soit 1,07 kg de vapeur par heure et 13 kg en douze heures de nuit. Dans les ateliers de Hautfourneau, la vapeur du travail est à la charge du patron, celle du repos est poinçonnée sur le livret du Bras (local) : près de 13 th, pour une journée inscrite à 14 th (K-A03).

## Règles et constantes appliquées
R-B01, R-B02 (ni corps emprunté ni matière vivante) ; R-B03 (la forme suit le métier) ; R-B05 (au moins 3 canaux d'expression) ; R-B08 (même physique, piquage calculé) ; R-M01 à R-M10 ; R-S02 (chaque platine porte série et « Propriété de la Fonderie ») ; K-B03, K-N06, K-N07, K-H01, K-H02, K-E13, K-E14, K-M01 à K-M07.
