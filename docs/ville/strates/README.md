# VIL-STRATE : Les cinq strates de Hautfourneau

## Rôle
Les strates rangent 1,4 million d'Ouvrés (K-V01) sur 240 m de hauteur, des anciennes mines du Grand Banc aux toits de verre (K-V02). La chaleur, la fumée et les comptes montent ; l'eau, la cendre et les corps froids descendent. L'adresse d'un Ouvré dit ce qu'il paie pour ne pas refroidir et à quelle distance il voit (R-S04, K-V05).

## Schéma de fonctionnement

```mermaid
flowchart TD
  VER["Verrière, 120 à 180 m : verre chauffé, aucun feu dans les corps"]
  ARC["Arcades, 70 à 120 m : comptes, change, ambassades"]
  PRE["Presses, 25 à 70 m : ateliers et alcôves"]
  CEN["Étage de Cendre, 0 à 25 m : rue, rail, cendre"]
  GAL["Galeries, −60 à 0 m : retour d'eau, exhaure, clandestins"]
  CHAU["Chaudière-mère, sept cheminées de 240 m"]
  CHAU -->|"Artères à 16 bar"| CEN
  CEN -->|"Veines à 10 bar"| PRE
  PRE -->|"Capillaires à 4 bar"| ARC
  ARC -->|"Capillaires à 4 bar"| VER
  VER -->|"tarifs et coupures"| ARC
  CEN -->|"cendre, condensats, eau d'infiltration"| GAL
  GAL -->|"810 t/h d'eau tiède"| CHAU
```

## Les cinq en un tableau

| Strate | Cote (K-V02) | Vue | Température courante | Fond sonore | Ouvrés (local) |
|---|---|---|---|---|---|
| Galeries | −60 à 0 m | 25 m (local) | +5 à +20 °C (local) | un coup de pompe toutes les 15 s | 170 000 |
| Étage de Cendre | 0 à 25 m | 90 m, 40 en Purge (K-V05) | −5 °C (local) | timbres de carrefour, purges | 420 000 |
| Presses | 25 à 70 m | 200 m (K-V05) | +4 °C (local) | frappes et poinçons | 610 000 |
| Arcades | 70 à 120 m | 600 m (local) | +10 °C (local) | tubes, tampons, sirène météo | 188 000 |
| Verrière | 120 à 180 m | 3 km (K-V05) | 22 °C (local) | porcelaine et balanciers | 12 000 |

Ces effectifs font le total de 1,4 million et servent de référence aux autres fiches (R-F01). Ils comptent les corps là où ils logent : la moitié active (K-N08) se déplace.

## Les Six Vagues, strate par strate
Les sifflets de relève passent de 5 h 15 à 6 h 30. Répartition locale : 5 h 15 Galeries, 5 h 30 Étage de Cendre, 5 h 45 et 6 h 00 Presses, 6 h 15 Arcades, 6 h 30 Verrière. Le soir suit le même ordre à partir de 17 h 15 (local). Les Presses ont deux voix parce que leurs files ne passent pas en un quart d'heure.

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur, coupures de quartier | [Artères](../../energie/reseau-vapeur/arteres.md), [veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md), [vannes](../../energie/reseau-vapeur/vannes.md) |
| Entrée | Courant continu 110 V (K-N07) | [Câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Entrée | Charbon, eau d'appoint | [Arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md), [eau](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Sortie | Cendre et mâchefer | [Évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) |
| Liaison | Cages, bennes, escaliers | [Ascenseurs et funiculaires](../transports/ascenseurs-et-funiculaires.md), [ascenseurs jumeaux](../../bestiaire/fixes/ascenseurs.md) |
| Bâti | Pièces modulaires | [Structures et passerelles](../architecture/structures-et-passerelles.md), [façades](../architecture/facades-modulaires.md), [toits](../architecture/toits-et-cheminees.md) |
| Vie | Métiers, foules, étals | [Petits métiers](../vie-de-rue/petits-metiers.md), [foules](../vie-de-rue/foules-et-comportements.md) |

## Assemblages

| Code | Fiche | Problème que la strate résout |
|---|---|---|
| VIL-STRATE-GAL | [Galeries](galeries.md) | tenir un sol qui dégèle et le garder sec |
| VIL-STRATE-CEN | [Étage de Cendre](etage-de-cendre.md) | porter la ville et s'y diriger sans voir |
| VIL-STRATE-PRE | [Presses](presses.md) | faire frapper des ateliers sur des planchers |
| VIL-STRATE-ARC | [Arcades](arcades.md) | dégager de grandes salles et trier qui monte |
| VIL-STRATE-VER | [Verrière](verriere.md) | garder 22 °C sous du verre à −9 °C |

## Ce que l'on voit et entend
Une montée en cage traverse les cinq en quelques plans : la lampe en panier, puis le point ambre dans le brouillard, la façade entière avec ses Bras, l'arc et son Foyer pâle, enfin le verre. Le son suit : les chocs s'espacent, s'aiguisent, disparaissent. La couleur va de l'ambre serré au bleu clair, et l'ambre qui reste en haut sort de foyers cachés (R-V02). Les [sept cheminées](../../energie/chaudiere-mere/cheminees-et-tirage.md) (K-V03) traversent toutes les strates : c'est le repère commun d'un plan à l'autre.

## Règles et constantes appliquées
K-V01 à K-V05, K-N01, K-N04, K-N06, K-N07, K-N08. R-S04 (altitude), R-B04 (cinq familles dans un plan large), R-D02 (trois plans habités), R-D05 (zones de repos : le brouillard en bas, le ciel en haut), R-F03 (bilan fermé).
