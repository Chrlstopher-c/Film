# VIL-CHAN : Les grands chantiers

## Rôle
Hautfourneau n'a plus un pouce de sol libre : pour y poser quelque chose, on enlève d'abord autre chose. Les grands chantiers construisent ce qui augmente le débit de la [Chaudière-mère](../../energie/chaudiere-mere/cheminees-et-tirage.md), rasent ce qui gêne et trient le métal rendu. Colosses, Bras, gabarits et menuaille y tiennent chacun une place qu'aucun autre ne peut prendre.

## Schéma de fonctionnement

```mermaid
flowchart LR
    DEC["Décision de tarif et plaque de veille"] --> DEMO["Démolition des Neuf-Marches"]
    DEMO -->|"métal trié au démontage"| FOSSE["Fosse aux ferrailles"]
    DEMO -->|"terrain libre pour le carneau"| CHEM["Huitième cheminée"]
    FOSSE -->|"lots de 30 t"| FONTE["Creuset de refonte"]
    FONTE -->|"profilés et rivets"| PONT["Pont Haut"]
    PONT -->|"charbon de plus : 823 t par jour"| CHEM
    ORGA["Organisation et cadences"] --> DEMO
    ORGA --> CHEM
    ORGA --> PONT
    ORGA --> FOSSE
```

La boucle se ferme sur la compagnie : le métal saisi aux habitants rasés devient le pont qui porte le charbon qui sera vendu aux mêmes habitants (R-F03, R-S01).

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entrée | Colosses et leurs équipes | [grue marcheuse](../../bestiaire/colosses-de-chantier/grue-marcheuse.md), [poseur de ponts](../../bestiaire/colosses-de-chantier/poseur-de-ponts.md), [marteleur](../../bestiaire/colosses-de-chantier/marteleur-de-pieux.md), [excavatrice](../../bestiaire/colosses-de-chantier/excavatrice-a-godets.md), [porteur de quartier](../../bestiaire/colosses-de-chantier/colosse-porteur-de-quartier.md) |
| Entrée | Vapeur de Veine à 10 bar (K-N06), vannes de quartier | [veines](../../energie/reseau-vapeur/veines-et-capillaires.md), [vannes](../../energie/reseau-vapeur/vannes.md) |
| Entrée | Courant continu 110 V (K-N07) | [câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Entrée | Cadences, quarts, constats | [cadences](../../travail/cadences-et-horaires.md), [accidents](../../travail/accidents-du-travail.md) |
| Sortie | Voie ferrée haute | [lignes de rail aérien](../transports/lignes-de-rail-aerien.md), [arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md) |
| Sortie | Métal pour la refonte | [presse de refonte](../../bestiaire/machines-de-la-coulee/presse-de-refonte.md) |
| Sortie | Cendre, poussière, eaux | [évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) |
| Sortie | Familles sans alcôve, dettes de démontage | [étage de Cendre](../strates/etage-de-cendre.md) |

## Assemblages

| Code | Chantier | Grandeur à l'image | État en 94 | Fiche |
|---|---|---|---|---|
| VIL-CHAN-PONT | Le Pont Haut, viaduc charbonnier | tablier à 62 m, 60 travées | 38 travées posées | [chantier-du-pont-haut.md](chantier-du-pont-haut.md) |
| VIL-CHAN-CHEM | La Huitième, cheminée de 240 m | fût à 148 m | monte de 1,5 m par jour, hors gel | [chantier-de-la-huitieme-cheminee.md](chantier-de-la-huitieme-cheminee.md) |
| VIL-CHAN-DEMO | Démolition des Neuf-Marches | 12 000 m² à vider | 40 jours prévus | [demolition-d-un-quartier.md](demolition-d-un-quartier.md) |
| VIL-CHAN-FOSSE | La Fosse aux ferrailles | 90 × 40 × 12 m | ouverte nuit et jour | [fosse-aux-ferrailles.md](fosse-aux-ferrailles.md) |
| VIL-CHAN-ORGA | Organisation et cadences | planche de phasage, signaux, consignation | commune aux quatre | [organisation-et-cadences.md](organisation-et-cadences.md) |

Valeurs (local), calculées dans chaque fiche.

## Ce que l'on voit et entend
Le chantier se repère de loin par ses hauteurs : un nez de poutre avancé au-dessus des toits, un anneau de braseros au sommet d'un fût, un panache de poussière brune. De près, trois bruits se superposent sans s'accorder : le coup du marteleur toutes les 2 s, le rivetage d'un Bras toutes les 8 s, la crécelle des porteurs dans les escaliers. Quand le sifflet de relève part (TRA-CAD-01), les gestes s'arrêtent par vagues et les files aux râteliers s'allument. Au premier plan, toujours, quelqu'un porte quelque chose de trop lourd (R-D02, R-S05).

## Règles et constantes appliquées
R-B01 à R-B08, R-M01 à R-M10, R-D01 à R-D06, R-F02, R-F03, R-F11, R-S01 à R-S05, R-V03, R-V04. K-A01, K-A07, K-A09, K-E06, K-E13, K-E14, K-H01, K-N01, K-N02, K-N06, K-N07, K-P01, K-P02, K-P06, K-V02, K-V03, K-V04, K-V05, K-B02, K-B03, K-B08, K-M01 à K-M07, K-T01.
