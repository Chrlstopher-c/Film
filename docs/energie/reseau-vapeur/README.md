# ENE-VAP Réseau de vapeur

## Rôle

Le réseau porte la vapeur de la [Chaudière-mère](../chaudiere-mere/salle-des-vannes.md) jusqu'aux dynamos, aux postes, aux Bras et aux alcôves, puis ramène une partie de l'eau. Il la détend deux fois en chemin, de sorte que chaque étage de la ville reçoit une pression qu'on peut lui retirer. Il la compte, et ce compte finit au livret.

## Schéma de fonctionnement

```mermaid
flowchart TD
    CH["Chaudière-mère, 1 800 t/h à 16 bar"] --> SV["Salle des vannes"]
    SV --> ART["8 Artères de 600 mm"]
    ART --> DET1["Détendeurs 16 vers 10 bar"]
    DET1 --> VEI["Veines en mailles, 10 bar"]
    VEI -->|"860 t/h"| DYN["Dynamos de district"]
    VEI -->|"470 t/h"| POST["Postes de recharge"]
    VEI --> BRAS["Bras, ateliers, Fixes"]
    VEI --> DET2["Détendeurs 10 vers 4 bar"]
    DET2 --> CAP["Capillaires en antennes, 4 bar"]
    POST -->|"échappement"| CAP
    BRAS -->|"échappement"| CAP
    CAP --> ALC["Alcôves, anches, fontaines"]
    ART --> PUR["Purgeurs et bâches"]
    DYN --> PUR
    VEI --> PUR
    ALC --> PUR
    PUR -->|"45 % de condensats"| EAU["Traitement de l'eau, puis chaudière"]
    ART --> CPT["Compteurs"]
    VEI --> CPT
    ALC --> CPT
    CPT --> LIV["Livrets et factures"]
```

Le bilan tient dans les trois emplois de K-N09 : 860 t/h aux dynamos, 470 aux injections, 470 à l'industrie et au chauffage. Le même kilo sert souvent deux fois : ce qui a poussé un piston de [poste](../poste-de-recharge/alimentation-du-poste.md) ou de Bras ressort vers 4 bar et chauffe encore des murs. Sur les 990 m³/h d'appoint (K-N04), chaque condensat perdu est une eau à pomper et à adoucir de nouveau.

## Interfaces

| Sens | Quoi | Sous-système |
|---|---|---|
| Entrée | Vapeur à 16 bar, 201 °C (K-N01) | [Salle des vannes](../chaudiere-mere/salle-des-vannes.md) |
| Sortie | Vapeur aux génératrices (K-N07) | [Dynamos de district](../reseau-electrique/dynamos-de-district.md) |
| Sortie | Vapeur à 10 bar (K-N06) | [Alimentation du poste](../poste-de-recharge/alimentation-du-poste.md), [Main-d'œuvre](../../bestiaire/main-d-oeuvre/README.md) |
| Sortie | Chaleur à 4 bar | [Alcôves](../../ville/interieurs/alcove-du-0417.md), [Fixes](../../bestiaire/fixes/README.md) |
| Sortie | Condensats | [Eau et adoucissement](../charbon-eau-cendres/eau-et-adoucissement.md) |
| Sortie | Kilogrammes comptés, au therme (K-A01) | [Livret et calcul de la dette](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Entrée | Ordres de coupure, serrures | [Vannier](../../bestiaire/ordre-et-police/vannier.md) |
| Entrée | Calorifuge refait, fuites bouchées | [Scolopendre](../../bestiaire/rampants/scolopendre-de-conduite.md), [Réparateur de fuites](../../bestiaire/rampants/reparateur-de-fuites.md) |
| Perte subie | Colliers de prise pirates | [Bandes](../../crime-et-justice/bandes.md), [Souffleurs](../../societe/factions/souffleurs.md) |

## Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| ENE-VAP-ART | Artères | Huit conduites dont les brides restent nues exprès | [arteres.md](arteres.md) |
| ENE-VAP-VEIN | Veines et capillaires | Des boucles pour les clients qui paient, des impasses pour ceux qui dorment | [veines-et-capillaires.md](veines-et-capillaires.md) |
| ENE-VAP-VAN | Vannes | Un tas d'acier rivé près de chaque volant pour recevoir les trois coups | [vannes.md](vannes.md) |
| ENE-VAP-PFD | Purges, fuites et dilatation | Des arches de tuyau par-dessus les rues | [purges-fuites-et-dilatation.md](purges-fuites-et-dilatation.md) |
| ENE-VAP-CPT | Comptage | On facture l'eau que le client a refroidie | [comptage.md](comptage.md) |

## Ce que l'on voit et entend

- Des arches calorifugées de 11 m au-dessus des rues, un pot de purge à leur pied, des étals serrés dessous parce qu'il y fait tiède.
- Des suspentes qui penchent toutes du même côté, et qui changent de côté quand la conduite refroidit.
- Le « clac, souffle » des purgeurs, à des cadences différentes d'un tronçon à l'autre.
- Trois coups dans l'acier, puis un quartier qui rapproche ses cuves.
- La nuit, dans les alcôves, un basculement d'auget tous les quarts d'heure.

## Règles et constantes appliquées

Constantes : K-N01, K-N04 à K-N09, K-A01, K-A04, K-A07, K-A09, K-P07, K-P08, K-E03, K-E08, K-E13, K-M01 à K-M07, K-B03, K-V02, K-V04.

Règles : R-M01, R-M02, R-M03, R-M05, R-M08, R-M09, R-M10, R-B01, R-B02, R-S01, R-S03, R-V03, R-V04, R-F02, R-F03.
