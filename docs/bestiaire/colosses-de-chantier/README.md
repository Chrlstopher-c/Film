# BES-COL : Colosses de chantier

## Rôle
Les colosses sont les Ouvrés qui déplacent ce que rien d'autre ne déplace : des travées, des terrils, des pieux, des quartiers entiers. Chacun porte sa propre chaufferie et une équipe interne de petits gabarits qui vit dedans, chauffe, graisse, remonte et pointe (K-B08). Ils donnent à la ville son échelle la plus haute (R-B06) : lents, seuls, démesurés.

## La règle de l'écart
Le sol de l'Étage de Cendre repose sur les [Galeries](../../ville/strates/galeries.md), creuses et habitées (K-V02). Un arrêté de voirie (local) interdit à deux colosses de marcher à moins de 200 m l'un de l'autre : leurs appuis s'additionneraient sur la même voûte. Ils ne circulent que sur des voies portantes dallées, admises à 300 kPa (local). Deux colosses ne se rapprochent que si l'un des deux est à l'arrêt, calé, et pour une durée pointée. Ils se connaissent de loin : sémaphores, sifflets, et surtout le sol, qui transmet les pas et les coups. Aucun n'en a jamais touché un autre autrement qu'à travers une charge.

## Schéma de fonctionnement

```mermaid
flowchart LR
    CHARBON["Charbon et eau livrés au pied"] --> FOYER["Foyer et chaudière à 16 bar"]
    FOYER -->|"vapeur"| MOT["Machines : marche et outil"]
    FOYER -->|"injection"| EQUIPE["Équipe interne"]
    FOYER -->|"dynamo de bord, 24 V"| EQUIPE
    EQUIPE -->|"chauffe, graisse, remonte"| FOYER
    REG["Chambre des cames et barillet"] -->|"tringles et timbres"| MOT
    MOT --> CHANTIER["Chantier"]
    FOYER --> REJET["Cendre, fumée, vapeur, chaleur"]
```

## Interfaces

| Sens | Quoi | Vers |
|---|---|---|
| Entrée | charbon par wagonnets, montés au treuil | [arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md) |
| Entrée | eau adoucie, réchauffée contre le gel | [eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Sortie | cendre, 10 % de la masse brûlée (K-N02, K-N03) | [évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) |
| Bord | échange de batteries et injection pour l'équipe | [râtelier](../../energie/poste-de-recharge/ratelier-a-batteries.md), [bras d'injection](../../energie/poste-de-recharge/bras-d-injection.md) |
| Travail | travées, pieux, déblais | [Pont Haut](../../ville/chantiers/chantier-du-pont-haut.md), [huitième cheminée](../../ville/chantiers/chantier-de-la-huitieme-cheminee.md), [démolition](../../ville/chantiers/demolition-d-un-quartier.md) |
| Travail | accrochage et rivetage en hauteur | [bras de poutre](../main-d-oeuvre/bras-de-poutre.md) |
| Ordre | cadences et pointage | [organisation et cadences](../../ville/chantiers/organisation-et-cadences.md) |
| Fin | colosse effondré, devenu lieu | [géants déchus](../greffes-et-chimeres/geants-dechus.md) |

## Assemblages

| Code | Colosse | Taille, masse | Pointe | Locomotion | Équipe | Fiche |
|---|---|---|---|---|---|---|
| BES-COL-GRUE | Grue marcheuse | 88 m, 1 400 t | 250 kW | quatre jambes et maison coulissante | 12 | [grue-marcheuse.md](grue-marcheuse.md) |
| BES-COL-EXCAV | Excavatrice à godets | 64 m de long, 900 t | 400 kW | quatre chenilles | 40 | [excavatrice-a-godets.md](excavatrice-a-godets.md) |
| BES-COL-PONT | Poseur de ponts | 72 m de long, 440 t | 110 kW | sur le tablier qu'il pose | 18 | [poseur-de-ponts.md](poseur-de-ponts.md) |
| BES-COL-PIEU | Marteleur de pieux | 46 m, 310 t | 200 kW | châssis à tiroir | 9 | [marteleur-de-pieux.md](marteleur-de-pieux.md) |
| BES-COL-PORTEUR | Colosse porteur de quartier | 62 m, 3 600 t | 1,7 MW | socle et deux patins | 45 | [colosse-porteur-de-quartier.md](colosse-porteur-de-quartier.md) |

Cinq colosses, cinq manières de marcher : la silhouette et le rythme suffisent à les nommer (R-B03, R-D01).

## Ce qui est commun
- **Chaudière** tarée à 16 bar, avec soupape à 16,5 bar (local), manomètre 0 à 20 bar et purge de fond (R-M10). La même vapeur sert aux injections de l'équipe (K-P01).
- **Charbon** : P × 3 600 / (0,08 × 24 MJ/kg), P étant la puissance mécanique moyenne (rendement de 8 %, local ; houille à 24 MJ/kg).
- **Chambre des cames** : loin du foyer, à chemise d'eau, sous 60 °C (K-T01). Le barillet est remonté à la main par l'équipe à chaque relève. Un colosse dépend de ses habitants pour rester quelqu'un.
- **Dette** : le colosse a un livret, chaque membre d'équipe aussi. La vapeur que l'un donne aux autres est comptée deux fois, au combustible de l'un, à la recharge des autres (R-S01, R-S03).
- **Propriété** : une plaque émaillée de 2 m, « Propriété de la Fonderie », visible depuis la rue (R-S02).

## Ce que l'on voit et entend
- Depuis la Verrière (vue à 3 km, K-V05) : un panache, une silhouette qui ne semble pas bouger, puis qui a bougé.
- À 200 m : le sol tremble avant le bruit ; les burettes tintent sur les étagères.
- À 10 m : des fenêtres éclairées en ambre dans le fer froid (R-V02), une échelle, du linge de cotte de mailles qui sèche contre la chaudière.
- Au son : chaque colosse a sa période. Grue 100 s par jambe, excavatrice un godet toutes les 3 s, marteleur un coup toutes les 2 s, porteur un pas par minute. Voir [rythme et dynamisme](../../image-et-son/son-et-mouvement/rythme-et-dynamisme.md).

## Règles et constantes appliquées
R-B01 à R-B08, R-M01 à R-M10, R-D01 à R-D04, R-S01 à R-S05, R-V01 à R-V04, R-P02, R-P04. K-B02, K-B08, K-H01, K-H02, K-M01 à K-M07, K-N02, K-N03, K-P01, K-T01, K-V02, K-V04.
