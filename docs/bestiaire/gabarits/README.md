# BES-GAB Gabarits communs : les travailleurs à jambes

Sous-système du [Bestiaire](../../00-canon/04-lexique.md), famille K-B02 : 1,2 à 2,4 m, 60 à 400 kg, 0,2 à 1,5 kW.

## 1. Rôle
Ce sont les silhouettes de la rue : ceux qui montent, portent, servent le feu, réparent, courent et gardent la nuit. Ils partagent la même architecture (accumulateur, batterie, barillet) mais chaque métier la déforme : le nombre de bras, de jambes et d'yeux suit la tâche (R-B03). À l'écran, ils donnent l'échelle entre la [menuaille](../menuaille/rats-de-laiton.md) et les [colosses](../colosses-de-chantier/grue-marcheuse.md).

## 2. Schéma de fonctionnement
```mermaid
flowchart LR
    POSTE["Poste : injection et échange"] --> CUVE["Accumulateur dorsal"]
    POSTE --> BATT["Batterie 24 V"]
    CUVE --> MULT["Multiplicateur : huile 80 bar"]
    MULT --> MEMBRES["Jambes et bras"]
    BATT --> FIN["Moteurs fins et optiques"]
    BARIL["Barillet"] --> ESPRIT["Régulateur et cahier de cames"]
    ESPRIT --> MEMBRES
    ESPRIT --> FIN
    MEMBRES --> METIER["Chauffe, portage, ajustage, course, veille, apprentissage"]
    METIER --> LIVRET["Dette au livret"]
    LIVRET --> POSTE
```

## 3. Interfaces
| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur à 16 bar (K-P01, K-P08) | [Bras d'injection](../../energie/poste-de-recharge/bras-d-injection.md) |
| Entrée | Batterie chargée | [Râtelier](../../energie/poste-de-recharge/ratelier-a-batteries.md) |
| Entrée | Corps et cahier neufs | [Assembleuse](../machines-de-la-coulee/assembleuse.md), [graveuse](../machines-de-la-coulee/graveuse-de-cames.md) |
| Entrée | Charbon | [Arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md) |
| Sortie | Feu entretenu | [Chaudière-mère](../../energie/chaudiere-mere/foyers-et-grilles.md) |
| Sortie | Charges montées, plis livrés | [Strates](../../ville/strates/presses.md), [circulation](../../ville/transports/rues-et-regles-de-circulation.md) |
| Sortie | Injections et dettes poinçonnées | [Livret](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Sortie | Corps froids | [Procédure de refonte](../../societe/fonderie/procedure-de-refonte.md) |
| Modèle commun | Organes partagés avec le héros | [Accumulateur](../../automate/energie-embarquee/accumulateur-vapeur.md), [cahier de cames](../../automate/regulateur/cahier-de-cames.md) |

## 4. Assemblages (P3)
| Code | Espèce | Idée de forme | Fiche |
|---|---|---|---|
| BES-GAB-CHAUF, BES-GAB-SOUT | Chauffeurs et soutiers | Blindé devant et ailetté derrière ; trois pieds-raquettes | [chauffeurs-et-soutiers.md](chauffeurs-et-soutiers.md) |
| BES-GAB-PORT | Porteurs | La tête dans le ventre, le dos à la charge | [porteurs.md](porteurs.md) |
| BES-GAB-AJUS | Ajusteurs à quatre bras | L'établi est leur poitrine | [ajusteurs-a-quatre-bras.md](ajusteurs-a-quatre-bras.md) |
| BES-GAB-COUR | Coursiers | Un seul bras, des jambes à lames | [coursiers.md](coursiers.md) |
| BES-GAB-VEIL | Veilleurs de nuit | Pas d'yeux, un four au ventre | [veilleurs-de-nuit.md](veilleurs-de-nuit.md) |
| BES-GAB-COUL | Petites coulées | Corps et esprit mal appariés | [petites-coulees.md](petites-coulees.md) |

**Repères de silhouette** (un plan large n'en répète pas plus de trois identiques, R-B04) :

| Espèce | Jambes | Bras | Yeux | Trait en ombre |
|---|---|---|---|---|
| Chauffeur | 2 | 2 | 2 | grand masque plat penché |
| Soutier | 3 | 2 | 0 à 2 | cloche et perche |
| Porteur | 2 et béquille | 2 | 3 | tour de ballots sans tête |
| Ajusteur | 3 | 4 | 5 optiques | torse carré, compas repliés |
| Coursier | 2 | 1 | 3 | Z des jambes et queue |
| Veilleur | 2 | 2 | 0 | falot sur échasses |
| Petite coulée | 2 | 2 à 3 | 1 à 4 | trop grand ou trop gros du crâne |

## 5. Ce que l'on voit et entend
Le matin, à l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md) : le « tchak » des coursiers, la crécelle des porteurs dans les escaliers, le cliquet des veilleurs qui finissent leur ronde, les bouffées dos à dos des chauffeurs en attente. Chaque espèce a sa fréquence : le coursier à 2,4 appuis par seconde, le porteur à un toutes les deux secondes, l'ajusteur au « tic » isolé. Un plan large réunit au moins douze mouvements (R-D03) avec deux de ces silhouettes et trois autres familles.

Au premier plan, une chauffeuse astique son masque ; au plan médian, un porteur fait la queue à un poste ; au fond, des falots s'éteignent. La vapeur vient toujours d'une purge, d'une couronne ou d'une cheminée désignée (R-V04).

## 6. Règles et constantes appliquées
**Convention de calcul commune (local).** Le travail mécanique coûte à la cuve 17,2 fois sa valeur (1 650 kJ stockés pour 95,8 kJ de travail, K-E01 à K-E04). La marche pendulaire est comptée à 0,012 à 0,015 × m g d, la course à ressorts à part. La perte à l'arrêt par cuve standard est celle de K-E08 : 140 W en atelier à +25 °C, 173 W à −9 °C, 188 W à −25 °C.

**Conséquence dramatique.** Plus un métier bouge, plus vite il doit s'arrêter : le coursier tous les 1,7 km, le porteur tous les 39 m de montée, le chauffeur toutes les 35 minutes de pelle. Les files aux postes sont la première image de la dette.

Constantes : K-B02, K-E01 à K-E14, K-H01, K-H05, K-H07, K-T01 à K-T04, K-C02, K-C04, K-C05, K-M01 à K-M07, K-P01, K-P02, K-P07, K-P08, K-A02 à K-A09, K-V02, K-V04, K-V05, K-G02.

Règles : R-M01, R-M02, R-M04, R-M05, R-M06, R-M07, R-M08, R-M09, R-M10, R-B01 à R-B07, R-B08, R-D02, R-D03, R-S02, R-V01, R-V02, R-V03, R-V04, R-P04.
