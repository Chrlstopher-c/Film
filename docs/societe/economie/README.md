# SOC-ECO Économie de la dette

Domaine : société. Constantes : K-A01 à K-A09. Règles : R-S01, R-S02, R-S03.

## Rôle

L'économie de la dette convertit chaque geste d'un Ouvré en thermes, gagés sur 1 kg de vapeur au poste (K-A01). Elle inscrit au livret de cuivre ce que le corps consomme et la journée qu'il rend sans la toucher. Elle tient les endettés par un solde de −1,6 th par jour travaillé (K-A07) sur une dette de naissance de 4 200 th (K-A08).

## Schéma de fonctionnement

```mermaid
flowchart LR
    CHAU["Chaudière : 1 kg vendu, 133 g de charbon brûlés"] --> POSTE["Poste : vapeur et caisses"]
    COUL["Coulée : dette de naissance 4 200 th"] --> LIV["Livret de cuivre"]
    POSTE -->|"ronds et carrés"| LIV
    OUVRE["Ouvré endetté"] -->|"douze heures de travail"| FOND["La Fonderie"]
    ATEL["Atelier : poinçon de métier"] -->|"14 th jamais versés"| LIV
    FOND -->|"3 th d'intérêt, barèmes, amendes"| LIV
    LIV -->|"clôture au jour 20"| COMPTE["Salle du Compte : peignes et cartes"]
    COMPTE -->|"plus de journée"| SAISIE["Saisie puis refonte"]
    SAISIE -->|"métal rendu"| COUL
    NOIR["Marché noir : chaudrons, pièces"] -.->|"sans trace"| OUVRE
```

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur facturée au kilo, compteurs de poste | [Caisse et livret](../../energie/poste-de-recharge/caisse-et-livret.md), [comptage](../../energie/reseau-vapeur/comptage.md) |
| Entrée | Dette de naissance, corps neufs | [Coulée et dette](../fonderie/coulee-et-dette-de-naissance.md) |
| Entrée | Tarifs d'atelier | [Catalogue des pannes](../../automate/entretien-et-pannes/catalogue-des-pannes.md) |
| Sortie | Insolvables, soldes | [Procédure de refonte](../fonderie/procedure-de-refonte.md), [insolvables](../factions/insolvables.md), [Huissier](../personnages/l-huissier.md) |
| Sortie | Prix affichés | [Affiches et slogans](../lois-et-propagande/affiches-emaillees-et-slogans.md), [marchés](../../ville/vie-de-rue/marches-huile-et-charbon.md) |
| Fraude | Vapeur, pièces, trous | [Souffleurs](../factions/souffleurs.md), [greffeuse](../personnages/la-greffeuse.md), [atelier clandestin](../../ville/interieurs/atelier-clandestin-des-souffleurs.md) |

## Assemblages (P3)

| Code | Assemblage | Idée | Fiche |
|---|---|---|---|
| SOC-ECO-THE | Therme et prix | Quarante-six prix, chacun traduit en jours de dette | [therme-et-prix.md](therme-et-prix.md) |
| SOC-ECO-LIV | Livret et calcul | Trois peignes à aiguilles additionnent sans compter | [livret-et-calcul-de-la-dette.md](livret-et-calcul-de-la-dette.md) |
| SOC-ECO-JOUR | Journée type | Cinq minutes et demie de pleine force pour douze heures | [journee-type-en-chiffres.md](journee-type-en-chiffres.md) |
| SOC-ECO-NOIR | Marché noir | Une injection sans trace par jour, jamais deux | [marche-noir.md](marche-noir.md) |

## Faits à respecter

- Un atelier des Presses soumis à la visite ferme un jour sur cinq (ordonnance de 85, local) : ce jour coûte environ 9 th.
- Sur dix ans, quatre jours travaillés et un clos mènent de 4 200 à 16 520 th ; cinq sur cinq, à 10 600 th.
- La Fonderie refond sur la Marque tenue, jamais sur l'âge : sous 50 %, un corps neuf se paie en moins d'un an.

## Ce que l'on voit et entend

- Des files où chacun tient son livret ouvert, puis le maillet de 18 h, un coup toutes les trois secondes.
- Des tableaux de tôle émaillée à chiffres à crochets sur chaque borne.
- La salle du Compte : trois claquements décalés, des chaînes de cartes.
- La nuit, un cercle de cendre dans la neige et le sifflet faible d'une soupape derrière une cloison.

## Règles et constantes appliquées

Constantes : K-A01 à K-A09, K-E01, K-E02, K-E03, K-E04, K-E05, K-E06, K-E08, K-E10, K-E11, K-E14, K-G02, K-H01, K-H09, K-M01, K-M02, K-M05, K-M06, K-M07, K-N01, K-N02, K-P02, K-P07, K-P08, K-T02, K-V04.

Règles : R-S01, R-S02, R-S03, R-B01, R-B02, R-D06, R-F01, R-F02, R-F03, R-F12, R-A03, R-A04, R-A06, R-M01, R-M02, R-M08, R-M10, R-V04.
