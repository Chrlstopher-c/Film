# BES-ROUL Les Rouleurs

## Rôle

Les Rouleurs sont les Ouvrés qui sont eux-mêmes des véhicules (K-B04) : ils tirent, portent, dament et ramassent, et personne ne les mène. Chacun choisit sa source d'énergie selon son parcours : réservoir d'eau chaude là où le feu est interdit, foyer là où le trajet est long, ressort là où l'on repart sans cesse. Parce qu'on voyage contre leur flanc chaque jour, ils sont les mieux informés de la ville, et les plus tentés de se taire.

## Schéma de fonctionnement

```mermaid
flowchart LR
  A["Artère et bornes de vapeur"] --> B["Bouillottes, tramways, fiacres"]
  H["Houille"] --> F["Chaudières de foyer"]
  H --> D["Foyer du Dameur"]
  D -->|"vapeur prêtée"| G["Glaneuses"]
  B --> M["Cylindres et transmissions"]
  F --> M
  G --> M
  M --> T["Traction et outils"]
  T -->|"freinage et descente"| R["Barillet de fiacre"]
  R --> T
  P["Passagers : poids, habitudes"] --> C["Balances et cahiers de cames"]
  C --> T
```

## Interfaces

| Entre | Sort | Vers |
|---|---|---|
| Vapeur d'Artère et de borne | Kilogrammes facturés au livret | [Réseau de vapeur](../../energie/reseau-vapeur/arteres.md), [caisse du poste](../../energie/poste-de-recharge/caisse-et-livret.md) |
| Charbon | Cendre, mâchefer, houille livrée | [Arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md), [évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) |
| Eau | Eau chaude de bâche, condensats | [Eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Passagers | Trajets, nouvelles, cachettes | [Transports](../../ville/transports/rues-et-regles-de-circulation.md), [lignes de rail aérien](../../ville/transports/lignes-de-rail-aerien.md) |
| Câble tracteur | Traction en rampe | [Tramways à câble](../../ville/transports/tramways-a-cable.md) |
| Limaille ramassée | Métal rendu au moule | [La Fonderie](../../societe/fonderie/hierarchie-et-services.md) |

## Assemblages

| Code | Espèce | Énergie | Masse (local) | Invention |
|---|---|---|---|---|
| BES-ROUL-LOCO | [Locomotives sans foyer](locomotives-sans-foyer.md) | accumulateur de 4 500 kg d'eau | 19 t | aucun feu, une bande de dos offerte aux passagers |
| BES-ROUL-TRAM | [Tramways à soufflet](tramways.md) | accumulateur et câble | 22 t | plancher de balances, quarante habitués en mémoire |
| BES-ROUL-FIAC | [Fiacres à ressort](fiacres-a-ressort.md) | petite bonbonne et barillet | 520 kg | les freinages paient les départs |
| BES-ROUL-VOIR | [Rouleaux et balayeuses](rouleaux-et-balayeuses.md) | foyer, et vapeur prêtée | 9 t et 3,2 t | un couple qui ne peut finir une rue qu'à deux |
| BES-ROUL-MINE | [Convoi minier](convoi-minier.md) | foyer nourri sur la charge | 88 t chargé | un corps en quatre pièces, chaudière penchée |

## Ce que l'on voit et entend

À l'image : cheminées qui se couchent sous les ponts, tambours de ressort qui se tendent au freinage, disques qui tournent en sens contraires, dos adossés à la tôle chaude. Au son : sifflets à plusieurs tons, cloches à motifs, râle de cliquet, dents de crémaillère trois rues au-dessus. La vapeur sort toujours d'un point connu : soupape, joint, bâche saturée (R-V04). Deux rouleurs de même série ne se confondent pas : bosses, caisses dépareillées, matricules refaits (R-B07), chacun poinçonné « Propriété de la Fonderie » (R-S02).

## Relations avec les passagers

Trois usages valent loi de coutume, sans figurer dans aucun code. Le plus froid prend la place la plus chaude. Un rouleur ne dit pas ce que pèsent ses passagers tant qu'on ne le lui demande pas par écrit poinçonné. Qui voyage contre un flanc aide à son graissage.

## Règles et constantes appliquées

- R-B01, R-B03, R-B05, R-B07, R-B08 : forme du métier, expression mécanique, histoire et énergie calculée.
- R-M01 à R-M05 : engrènements à module commun, aucune récupération supérieure à la dépense, vapeur à travers une articulation seulement au-delà de 2 t.
- R-M07, R-M09, R-M10 : mémoire à cames, pannes visibles, soupape, manomètre et purge.
- K-B04 : échelle de la famille. K-E01 à K-E04, K-E08 : principe d'accumulateur. K-M01, K-M02, K-M04, K-M06 : mécanique. K-N02, K-N03, K-P08 : charbon, cendre, facturation.
