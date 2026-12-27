# BES-ROUL Les Rouleurs

## Rôle

Les Rouleurs sont les Ouvrés qui sont eux-mêmes des véhicules (K-B04) : ils tirent, portent, dament et ramassent, et personne ne les mène. Chacun choisit sa source d'énergie selon son parcours : réservoir d'eau chaude là où le feu est interdit, foyer là où le trajet est long ou le départ sans préavis, ressort là où l'on repart sans cesse, volant là où l'on n'a qu'un point au sol, caisses de batterie là où la marchandise est le courant ou le silence imposé, jambes des passagers là où la marchandise sait marcher. Seule la draisine n'a pas d'esprit à elle : deux demi-corps la pompent. Parce qu'on voyage contre leur flanc chaque jour, ils sont les mieux informés de la ville, et les plus tentés de se taire.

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
| Porteuse et citerne | Vapeur au corps arrêté, eau adoucie aux robinets | [Poste de recharge](../../energie/poste-de-recharge/README.md), [eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Triporteur | Caisses pleines aux râteliers, vides à la dynamo | [Râtelier](../../energie/poste-de-recharge/ratelier-a-batteries.md), [dynamos](../../energie/reseau-electrique/dynamos-de-district.md) |
| Roue de pli et berline | Plis aux casiers des postes, dame-pendule au guichet | [Poste et colis](../../communications/poste-et-colis.md), [dames-pendules](../noblesse-de-la-verriere/dames-pendules.md) |
| Chèvre et porte-corps | Charges levées sur les chantiers, corps neufs livrés | [Organisation des chantiers](../../ville/chantiers/organisation-et-cadences.md), [coulée](../../societe/fonderie/coulee-et-dette-de-naissance.md) |
| Tous, au repos ou au plein | Nuits payées, pleins facturés | [Remise](../../ville/transports/remise-des-rouleurs.md), [col de recharge](../../ville/transports/col-de-recharge.md) |
| Colmateuse et draisine | Colliers sur l'Artère, galets usés signalés | [Artères](../../energie/reseau-vapeur/arteres.md), [tramways à câble](../../ville/transports/tramways-a-cable.md) |

## Assemblages

| Code | Espèce | Énergie | Masse (local) | Invention |
|---|---|---|---|---|
| BES-ROUL-LOCO | [Locomotives sans foyer](locomotives-sans-foyer.md) | accumulateur de 4 500 kg d'eau | 19 t | aucun feu, une bande de dos offerte aux passagers |
| BES-ROUL-TRAM | [Tramways à soufflet](tramways.md) | accumulateur et câble | 22 t | plancher de balances, quarante habitués en mémoire |
| BES-ROUL-FIAC | [Fiacres à ressort](fiacres-a-ressort.md) | petite bonbonne et barillet | 520 kg | les freinages paient les départs |
| BES-ROUL-VOIR | [Rouleaux et balayeuses](rouleaux-et-balayeuses.md) | foyer, et vapeur prêtée | 9 t et 3,2 t | un couple qui ne peut finir une rue qu'à deux |
| BES-ROUL-MINE | [Convoi minier](convoi-minier.md) | foyer nourri sur la charge | 88 t chargé | un corps en quatre pièces, chaudière penchée |
| BES-ROUL-PORT | [Porteuse de vapeur](porteuse-de-vapeur.md) | accumulateur de 1 000 kg d'eau à 20 bar | 2,3 t | un poste sur roues, lance repliée en trois |
| BES-ROUL-CITE | [Citerne](citerne.md) | accumulateur de 400 kg d'eau | 5,3 t pleine | trois cuves de trois chaudières mortes |
| BES-ROUL-TRIP | [Triporteur](triporteur.md) | deux caisses de batterie | 320 kg chargé | la cage basse, la tête en voltmètre |
| BES-ROUL-DRAI | [Draisine](draisine.md) | les bras de deux demi-corps | 620 kg | un doigt dans la fente du câble |
| BES-ROUL-COLM | [Colmateuse](colmateuse.md) | chaudière toujours allumée | 3,2 t | vingt-quatre colliers et une échelle à mains |
| BES-ROUL-BERL | [Berline de la Verrière](berline.md) | six caisses de batterie | 1,4 t | cabine pendue qui freine moteurs allumés |
| BES-ROUL-CHEV | [Chèvre à vapeur](chevre-a-vapeur.md) | foyer, soute en contrepoids | 14 t | elle lève moins à mesure qu'elle brûle |
| BES-ROUL-PCOR | [Porte-corps](porte-corps.md) | la marche de six passagers | 620 kg à vide | le nouveau coulé paie son transport |
| BES-ROUL-PLI | [Roue de pli](roue-de-pli.md) | volant de 40 kg | 180 kg | une roue qui tient debout en tournant sur place |

## Ce que l'on voit et entend

À l'image : cheminées qui se couchent sous les ponts, tambours de ressort qui se tendent au freinage, disques qui tournent en sens contraires, dos adossés à la tôle chaude. Au son : sifflets à plusieurs tons, cloches à motifs, râle de cliquet, dents de crémaillère trois rues au-dessus. La vapeur sort toujours d'un point connu : soupape, joint, purge, bâche saturée (R-V04). Dans la rue, une cloche qui accélère annonce la colmateuse, un carillon de caisses le triporteur, « gauche, droite » le porte-corps, deux coups de sifflet la chèvre qui refuse. La berline, elle, n'annonce rien. Deux rouleurs de même série ne se confondent pas : bosses, caisses dépareillées, matricules refaits (R-B07), chacun poinçonné « Propriété de la Fonderie » (R-S02).

## Relations avec les passagers

Trois usages valent loi de coutume, sans figurer dans aucun code. Le plus froid prend la place la plus chaude. Un rouleur ne dit pas ce que pèsent ses passagers tant qu'on ne le lui demande pas par écrit poinçonné. Qui voyage contre un flanc aide à son graissage.

## Règles et constantes appliquées

- R-B01, R-B03, R-B05, R-B07, R-B08 : forme du métier, expression mécanique, histoire et énergie calculée.
- R-M01 à R-M05 : engrènements à module commun, aucune récupération supérieure à la dépense, vapeur à travers une articulation seulement au-delà de 2 t.
- R-M07, R-M09, R-M10 : mémoire à cames, pannes visibles, soupape, manomètre et purge.
- K-B04 : échelle de la famille. K-E01 à K-E04, K-E08 : principe d'accumulateur. K-M01, K-M02, K-M04, K-M06 : mécanique. K-N02, K-N03, K-P08 : charbon, cendre, facturation.
