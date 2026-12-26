# SOC-FACT : Classes et factions

## Rôle
Ce sous-système range les Ouvrés selon ce qu'ils peuvent perdre : des dividendes, une platine chaude, un livret ouvert, une lignée, une cache. Cinq groupes en tirent cinq manières de s'organiser, et chacun a besoin d'au moins un des quatre autres. Aucun n'est un camp des bons : l'oppresseur a raison sur un point, l'opprimé a tort sur un autre (R-A03).

## Schéma de fonctionnement

```mermaid
flowchart LR
    ACT["Actionnaires : sept voix"] -->|"lignes de tarif"| POSTE["77 800 postes"]
    POSTE -->|"vapeur au livret"| SYND["Syndicat des Bras"]
    POSTE -->|"vanne fermée au poinçon rouge"| INSO["Insolvables"]
    INSO -->|"recrutement, cache, jetons"| SOUF["Souffleurs"]
    SOUF -->|"vapeur piquée, greffes"| INSO
    SOUF -->|"perte de ligne facturée au quartier"| SYND
    SYND -->|"clés de remontage, relais sur les poutres"| INSO
    CULTE["Culte du Premier Moule"] -->|"parrainage dans toutes les classes"| SYND
    CULTE -->|"demande de lots de refonte séparés"| ACT
    ACT -->|"saisie et refonte"| INSO
```

## Interfaces

| Sens | Ce qui passe | Vers ou depuis |
|---|---|---|
| Entrée | Prix de l'injection, de l'échange, des intérêts (K-A04 à K-A06) | [Livret et calcul de la dette](../economie/livret-et-calcul-de-la-dette.md) |
| Entrée | Vapeur de Veine et d'Artère | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md), [artères](../../energie/reseau-vapeur/arteres.md) |
| Entrée | Saisies et mandats | [Huissier de chaleur](../../bestiaire/ordre-et-police/huissier-de-chaleur.md), [code de la chaleur](../lois-et-propagande/code-de-la-chaleur.md) |
| Sortie | Pertes de réseau réparties entre voisins | [Comptage](../../energie/reseau-vapeur/comptage.md) |
| Sortie | Greffes sans tampon, corps cachés | [Greffes et chimères](../../bestiaire/greffes-et-chimeres/README.md), [atelier clandestin](../../ville/interieurs/atelier-clandestin-des-souffleurs.md) |
| Sortie | Corps et cames envoyés à la presse | [Procédure de refonte](../fonderie/procedure-de-refonte.md) |
| Figures du film | Chauffeur, greffeuse, porcelaine, Bras de poutre | [Anselme 0417](../personnages/anselme-0417.md), [la greffeuse](../personnages/la-greffeuse.md), [l'Actionnaire](../personnages/l-actionnaire-de-porcelaine.md), [le Bras de poutre](../personnages/le-bras-de-poutre.md) |

## Assemblages (P3)

| Code | Faction | Ce qu'elle veut | Qui pèse le plus | Fiche |
|---|---|---|---|---|
| SOC-FACT-SOUF | Les Souffleurs | tenir chauds les déclarés morts | Damase Contretemps, sans titre | [souffleurs.md](souffleurs.md) |
| SOC-FACT-ACT | Les actionnaires | garder le solde négatif et le métal au bilan | Rosine Appoint | [actionnaires.md](actionnaires.md) |
| SOC-FACT-SYND | Le syndicat des Bras | faire payer au patron la chaleur de nuit | Ernestine la Goutte | [syndicat-des-bras.md](syndicat-des-bras.md) |
| SOC-FACT-INSO | Les insolvables | passer le jour 40 | Lucien Trente-Neuf | [insolvables.md](insolvables.md) |
| SOC-FACT-MOULE | Le culte du Premier Moule | que les lignées ne se mêlent plus au bain | Cyprien Surcote | [culte-du-premier-moule.md](culte-du-premier-moule.md) |

Les classes ne recoupent pas les factions. La ville en compte trois par le livret : les affranchis (2 %, K-A02), les endettés, les insolvables. Une faction recrute dans plusieurs : un Bras endetté peut être fidèle au Moule, un fidèle peut devenir insolvable en vingt jours.

## Ce que l'on voit et entend à l'image

- **Souffleurs** : trois points de craie jaune sur une conduite, un nœud à un tour de trop, quatre coups longs et deux brefs.
- **Actionnaires** : une tuile neuve vissée devant témoins, une plaque de tarif sortie de presse, une tringle de 150 m qui grince avant qu'un volant tourne.
- **Syndicat** : des pinces écartées, un seul balancement par heure, les coups qui courent sur la poutre plus vite qu'un Huissier ne marche.
- **Insolvables** : un tablier sur le manomètre, une rangée de goupilles sur un rail de tôle, un corps couché contre une conduite tiède.
- **Culte** : une poche de tôle au côté droit, un compas de bronze, trois coups d'ongle de métal sur une épaule.

Un plan large des Presses peut en montrer trois sans légende : la file devant le poste, la poche de tôle dans la file, les deux coups sur la poutre au-dessus (R-D02, R-B04).

## Règles et constantes appliquées

R-B01, R-B02, R-B03, R-B05, R-B07, R-M01, R-M05, R-M07, R-M08, R-M09, R-M10, R-S01, R-S02, R-S03, R-S05, R-D01 à R-D06, R-F01, R-F02, R-F03, R-F04, R-A02, R-A03, R-A07, R-A11.

K-A01 à K-A09, K-B02, K-B03, K-E01 à K-E09, K-E13, K-E14, K-M01, K-M02, K-M05, K-N02, K-N05, K-N06, K-N08, K-N09, K-P07, K-P08, K-T01, K-V01, K-V04.
