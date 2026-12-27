# VIL-TRANS Transports et circulation

## Rôle

Ce sous-système fournit les voies, les câbles, les cages, l'eau et les mâts sur lesquels se déplacent les corps et les charges de Hautfourneau. Les véhicules conscients sont décrits chez les [Rouleurs](../../bestiaire/rouleurs/README.md), les [Nageurs](../../bestiaire/nageurs/README.md) et les [Volants](../../bestiaire/volants/README.md) : ici, on construit ce qui les porte et ce qui les départage. Un gabarit est froid après 16 km (K-G01) et un porteur chargé s'arrête après 39 m de montée (local) : chaque trajet est d'abord un achat de vapeur, puis un choix de voie.

## Schéma de fonctionnement

```mermaid
flowchart TD
  V["Vapeur de Veine et courant 110 V"] --> ST["Treuils de station et moteurs de cages"]
  C["Condensats des strates hautes"] --> GO["Funiculaire à eau"]
  P["Postes et trompes d'injection"] --> RL["Rail aérien et rails des Galeries"]
  ST --> CA["Câble sous la rue"]
  ST --> AS["Chapelets et monte-rouleurs"]
  CA --> RU["Rues : couloirs, priorités, signaux"]
  RL --> RU
  AS --> RU
  GO --> RU
  GR["Eau de la Grise"] --> CN["Canal, écluses, ponts à dos"]
  CN --> RU
  MT["Mâts d'amarrage de la Verrière"] --> RU
  GO -->|"eau vidée en bas"| CH["Retour vers la Chaudière-mère"]
```

## Interfaces

| Entre | Sort | Vers ou depuis |
|---|---|---|
| Vapeur à 10 bar (K-N06) | Traction du câble, levage | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Courant 110 V (K-N07) | Chapelets, lampes de carrefour, ascenseur de mât | [Câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Condensats | Eau du funiculaire, rendue au retour | [Eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Cendre damée | Chaussée | [Évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md), [voirie](../../bestiaire/rouleurs/rouleaux-et-balayeuses.md) |
| Charbon | Péniches, convois à crémaillère | [Arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md) |
| Travées et piles | Viaducs du rail aérien | [Poseur de ponts](../../bestiaire/colosses-de-chantier/poseur-de-ponts.md), [Pont Haut](../chantiers/chantier-du-pont-haut.md) |
| Signaux de brume | Arrêt ou voie libre | [Guetteurs de brume](../../bestiaire/volants/guetteurs-de-brume.md) |
| Courses vendues | Thermes aux livrets (K-A01) | [Livret et dette](../../societe/economie/livret-et-calcul-de-la-dette.md) |

## Assemblages

| Code | Fiche | Invention |
|---|---|---|
| VIL-TRANS-RAIL | [Lignes de rail aérien](lignes-de-rail-aerien.md) | chaque gare est au sommet d'une bosse qui freine et relance |
| VIL-TRANS-CABLE | [Tramways à câble](tramways-a-cable.md) | par givre, une rame de moins en montée |
| VIL-TRANS-ASC | [Ascenseurs et funiculaires](ascenseurs-et-funiculaires.md) | l'eau condensée qui doit descendre hisse ceux qui montent |
| VIL-TRANS-RUE | [Rues et règles de circulation](rues-et-regles-de-circulation.md) | qui s'arrête le plus court cède |
| VIL-TRANS-CANAL, VIL-TRANS-MAT | [Canaux et aéroport](canaux-et-aeroport.md) | on n'embarque sur une nef qu'en laissant son poids |
| VIL-TRANS-REM | [Remise des rouleurs](remise-des-rouleurs.md) | faute de sol, on pend les dormeurs à une noria |
| VIL-TRANS-COL | [Col de recharge](col-de-recharge.md) | il compte ses coups de piston, pas la pression livrée |

## Gabarits de voie

Toutes les valeurs sont (local). Un projet de façade ou de pont qui mord sur ces enveloppes est refusé.

| Voie | Écartement | Enveloppe l × h | Pente maximale | Qui passe |
|---|---|---|---|---|
| Rail de ligne et des Galeries | 1 000 mm | 2,1 × 2,4 m | 30 ‰ | [Bouillottes](../../bestiaire/rouleurs/locomotives-sans-foyer.md) et voitures |
| Voie de rue à rainure | 1 200 mm | 2,4 × 3,2 m sous pont | 8 % | [tramways à soufflet](../../bestiaire/rouleurs/tramways.md) |
| Voie minière à crémaillère | 1 500 mm | 2,6 × 3,5 m | 12 % | [convoi minier](../../bestiaire/rouleurs/convoi-minier.md) |
| Canal principal | 14 m de large | 4,2 m sous pont | nulle entre écluses | [péniches](../../bestiaire/nageurs/peniche-vivante.md) |

## Ce que l'on voit et entend

Des viaducs ondulés passent au-dessus des toits de l'Étage de Cendre : la rame descend de sa gare sans un coup de piston. Sous les pieds, le câble court dans une fente de 30 mm avec un froissement continu et des galets qui tictaquent tous les 10 m. Aux carrefours, un bras de tôle tombe et un gong sonne avant que la machine soit visible, surtout en Purge, quand on ne voit qu'à 40 m (K-V05). Le long des murs tièdes, une file lente aux manomètres bas. Sur le canal, des portes d'écluse qui gémissent ; tout en haut, un fuseau gris qui tourne autour de son mât.

## Règles et constantes appliquées

- R-B01, R-B02 : aucune matière vivante dans les voies, les garnitures ou les attaches.
- R-M01 à R-M04 : cinq questions par fiche, engrènements de même module, aucune descente ne rend plus qu'elle n'a reçu.
- R-M07 : signaux par tringles, poids et timbres.
- R-M09, R-M10 : chaque assemblage a sa panne visible ; toute capacité a soupape, manomètre et purge.
- R-S01, R-S04 : chaque course se paie, et monter coûte.
- K-V02, K-V04, K-V05, K-G01, K-N06, K-N07, K-M01 à K-M07, K-A01.
