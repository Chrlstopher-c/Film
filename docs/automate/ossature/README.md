# AUT-OSS : Ossature et articulations du tronc

[Canon](../../00-canon/03-constantes.md) · [Règles](../../00-canon/02-regles.md) · [Nomenclature](../../00-canon/05-nomenclature.md)

## Rôle

L'ossature du 0417 est faite de deux demi-châssis, laiton et acier de série VII à droite, fer noir de série III à gauche, boulonnés par 22 vis de couture (local, K-C03). Elle pèse 26 kg (K-C02) et porte le berceau dorsal, les deux bras, la tête et la charge levée, puis rend le tout aux hanches. Elle se plie par quatre axes qui tournent ensemble, pivote sur une couronne à billes et laisse ses épaules s'affaisser sous le poids.

## Schéma de fonctionnement

```mermaid
flowchart TB
  HANCHE["Hanches (AUT-JAMBE)"]
  BASSIN["Deux demi-bassins (BASS-01 et 02)"]
  COUR["Couronne de virage (ROUL-01)"]
  TOUR["Tourelle, deux vérins et moufle (BASS-03 et 07)"]
  COL["Colonne à quatre axes couplés (BASS-04 à 06)"]
  THOR["Caisson et berceau dorsal (CAGE)"]
  EPAU["Deux épaules suspendues (EPAU)"]
  BRAS["Bras (AUT-BRAS)"]
  NRJ["Accumulateur, batterie, multiplicateur (AUT-NRJ)"]
  BASSIN -->|"charge du tronc"| HANCHE
  COUR -->|"rotation de 35 degrés par côté"| BASSIN
  TOUR --> COUR
  COL --> TOUR
  TOUR -->|"chaîne Galle, 5,9 kN"| THOR
  THOR --> COL
  THOR -->|"loge et cale"| NRJ
  EPAU -->|"ressorts"| THOR
  BRAS -->|"charge à la main"| EPAU
  NRJ -->|"huile 80 bar"| TOUR
```

## Interfaces

| Sens | Ce qui passe | Lien |
|---|---|---|
| Entrée | Huile à 80 bar (K-H01), 126 mL par flexion du dos | [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) |
| Entrée | Ordre d'ouverture des vérins de dos | [cahier de cames](../regulateur/cahier-de-cames.md) |
| Entrée | Effort des bras sur les platines, vis de 8 mm | [épaule](../bras/epaule.md) |
| Sortie | Charge du tronc aux logements de hanche | [hanche](../jambe/hanche.md) |
| Sortie | Appuis de l'accumulateur et de la batterie | [accumulateur](../energie-embarquee/accumulateur-vapeur.md), [batterie](../energie-embarquee/batterie-nickel-fer.md) |
| Sortie | Platine des trois cheminées (K-C06) | [cheminées dorsales](../vapeur-et-echappement/cheminees-dorsales.md) |
| Passage | Flexible de remontage et flexibles d'huile par le centre de la couronne | [barillet](../regulateur/barillet-et-remontage.md) |
| Couture | Vis, alésage en ligne, désaccords entre séries | [flasques et boulonnerie](../couture-des-deux-moities/flasques-et-boulonnerie.md), [désaccords](../couture-des-deux-moities/desaccords-mecaniques.md) |

Aucune vapeur vive ne franchit la colonne ni la couronne (R-M05) : accumulateur et multiplicateur sont tous deux au-dessus, sur le même solide.

## Assemblages P3

| Code | Assemblage | Masse | Fiche |
|---|---|---|---|
| BASS | Demi-bassins, tourelle, colonne, chaîne et vérins | 11,0 kg | [bassin et colonne](bassin-et-colonne.md) |
| CAGE | Caisson, berceau dorsal, portes à cerces | 8,5 kg | [cage et berceau dorsal](cage-et-berceau-dorsal.md) |
| EPAU | Consoles suspendues et platines de bras | 4,5 kg | [épaules](epaule-ceinture-scapulaire.md) |
| ROUL | Couronne, axes, coussinets, graisseurs | 2,0 kg | [roulements et paliers](roulements-et-paliers.md) |

Total : 11,0 + 8,5 + 4,5 + 2,0 = 26,0 kg (K-C02). Par appartenance : demi-châssis droit 9,0 kg, demi-châssis gauche 10,3 kg, pièces communes 6,7 kg.

Équilibre latéral : le bras gauche (17 kg) et la jambe gauche (13 kg) pèsent plus que leurs vis-à-vis. Avec l'accumulateur à droite et la batterie à gauche, le centre de masse reste 5 mm à gauche du plan de couture (local).

## Ce que l'on voit et entend à l'image

- À 10 m : un dos haut, fendu de haut en bas par une rainure de 40 mm, avec un réservoir d'un côté, un coffre de l'autre, et une épaule plus basse que l'autre dès qu'il porte.
- À 1 m : dans la rainure, une chaîne plate court sur cinq croissants empilés. Quand le dos se plie, les quatre étages tournent du même angle, comme les lames d'un mètre pliant.
- À 10 cm : les roues de douze dents dont trois seulement sont taillées et une seule polie, le bouchon de bronze au milieu d'une vertèbre de fer, la réglette des épaules graduée en kilogrammes.
- Son : la chaîne qui claque maillon après maillon sur les croissants, les rondelles qui sonnent à droite, les lames qui grincent à gauche, la couronne qui roule quand il pelle.

## Règles et constantes appliquées

- **Constantes** : K-C01, K-C02, K-C03, K-C06, K-C07, K-E01, K-E05, K-E07, K-E08, K-E10, K-H01, K-H03, K-H05, K-H07, K-M01 à K-M07, K-V04.
- **Règles** : R-M01 (cinq questions dans chaque fiche), R-M02 (les seules roues dentées couplent la colonne), R-M03, R-M04 (le rappel de rotation rend moins qu'il ne reçoit), R-M05, R-M08, R-M09, R-B03 (dos de chauffeur : lever et pelleter), R-B05 (les épaules disent le poids), R-B07, R-V01, R-V03, R-S02, R-D06.
- Toute valeur absente du canon est marquée (local).

Retour : [fiche du 0417](../../societe/personnages/anselme-0417.md).
