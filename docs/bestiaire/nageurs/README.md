# Nageurs du canal et des bassins (BES-NAG)

## Rôle
Les Nageurs font vivre l'eau de Hautfourneau : ils creusent le lit, portent le charbon, ouvrent les rives gelées, entretiennent les citernes et récupèrent l'huile perdue. Ils vont de 0,5 à 40 m, de 10 kg à 300 t, et portent leur propre foyer (K-B07). Aucune machine ne flotte sans préparation : chacune répond par une coque, un flotteur ou un caisson, et sa ligne d'eau dit sa charge.

## Schéma de fonctionnement

```mermaid
flowchart LR
  CH["Charbon en seaux"] --> F["Foyer et chaudière"]
  F --> M["Moteur à vapeur et pompe à huile"]
  M --> P["Propulsion et travail"]
  M --> C["Condenseur sous la coque"]
  C --> E["Canal tiède"]
  E --> G["Glace aux rives"]
  G --> B["Brise-glace"]
  P --> D["Dragueur : vase"]
  P --> V["Péniche : charge"]
  P --> T["Plongeur : citerne"]
  P --> Q["Filtreurs : huile"]
  E --> Q
```

Principes communs :

- **Le condenseur est la coque.** La vapeur détendue se condense contre l'eau du canal, qui la réchauffe. L'eau sale n'entre jamais dans la chaudière.
- **Aucune étanchéité parfaite.** Toute coque suinte et a sa pompe de cale ; les corps plongeants se remplissent d'huile en légère surpression.
- **Flotter se calcule.** Tirant d'eau = masse / (1 000 × longueur × largeur × coefficient de coque). La carène liquide se cloisonne.
- **Le feu ne va pas sous l'eau.** Ce qui plonge traîne son énergie dans un flexible.

## Le canal (local)
Canal principal : 14 m de large, 2,5 m de fond, banquettes de 1,5 m à 40 cm aux deux rives, écluses de 40 × 8 m. Eau autour de 20 °C au milieu, gelée en rive dès −9 °C (K-V04). Une chaîne de halage de 8 km repose au fond.

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entre | Charbon pour les foyers | [Arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md) |
| Entre | Eau des citernes | [Eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Sort | Vase, cendre tombée, ferrailles du fond | [Évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md), [Fosse aux ferrailles](../../ville/chantiers/fosse-aux-ferrailles.md) |
| Sort | Charbon transporté | [Canaux et aéroport](../../ville/transports/canaux-et-aeroport.md) |
| Sort | Huile reprise à l'eau | [Marchés d'huile et de charbon](../../ville/vie-de-rue/marches-huile-et-charbon.md) |
| Social | Péages, livrets et déclaration des morts | [Livret](../../societe/economie/livret-et-calcul-de-la-dette.md), [Refonte](../../societe/fonderie/procedure-de-refonte.md) |
| Monde | Aval sur la Grise, Ligue des Écluses | [Le Bassin](../../geographie/le-bassin.md), [Ligue des Écluses](../../nations/ligue-des-ecluses.md) |

## Assemblages

| Espèce | Code | Forme | Longueur | Masse | Pointe |
|---|---|---|---|---|---|
| [Dragueur](dragueur.md) | BES-NAG-DRAG | marche sur deux pieux, bac sur le dos | 14 m | 32 à 57 t | 45 kW |
| [Péniche vivante](peniche-vivante.md) | BES-NAG-PEN | avale une chaîne au fond | 32 m | 55 à 235 t | 20 kW |
| [Brise-glace](brise-glace.md) | BES-NAG-BRIS | lèvre sur un seul flanc, gîte et claque | 11 m | 26 t | 20 kW |
| [Plongeurs de citerne](plongeurs-de-citerne.md) | BES-NAG-PLONG | un être en deux corps, compas à rivets | 1,3 m | 110 + 260 kg | 2 kW |
| [Filtreurs](filtreurs.md) | BES-NAG-FILT | tambour qui roule sur l'eau | 0,9 m | 38 kg | 0,15 kW |

## Ce que l'on voit et entend
Un brouillard bas sur l'eau tiède, des cheminées courtes qui crachent sous les ponts, des chaînes qui sortent et retombent, des pieux qui cognent le fond, des claquements de glace au milieu de la nuit, des bulles régulières dans les citernes, une ligne de petits tambours penchés. Dans l'eau, le son porte loin : la chaîne, les pieux et la tôle sont des voies de parole.

## Règles et constantes appliquées
R-B01, R-B02 ; R-B03 (la forme suit le métier) ; R-B05 (expression par flottaison, gîte, cheminées, bulles, sifflet) ; R-B08 (énergie calculée) ; R-M01, R-M02, R-M05, R-M07, R-M08, R-M10 ; R-S01, R-S02, R-S03 ; R-V03, R-V04 ; K-B07, K-H01, K-E04, K-E13, K-T01, K-N02, K-N04, K-V04, K-A03, K-A06, K-A09, K-M01 à K-M07.
