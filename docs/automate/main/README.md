# AUT-MAIN : Main droite articulée

## Rôle
La main du bras droit (K-C03) est l'outil d'un chauffeur : cinq doigts larges qui tiennent un manche de pelle, tournent un volant de vanne et pincent une goupille chaude. Chaque doigt est tiré par un câble d'acier Ø 1,2 mm (K-H08) qu'enroule, dans l'avant-bras, un petit moteur à courant continu suivi d'une vis sans fin autobloquante (R-M06). La main sent ce qu'elle tient avec des grains de charbon pour les efforts légers et avec la compression des gaines pour les efforts forts, sans aucun calculateur (R-M07).

## Schéma de fonctionnement
```mermaid
flowchart LR
    BAT["Batterie 24 V (K-E10)"] --> MOT["Six moteurs à courant continu"]
    REL["Relais commandés par les cames"] --> MOT
    MOT --> RED["Étage droit 12/60 puis vis sans fin 1/30"]
    RED --> LIM["Limiteur à friction, 700 N"]
    LIM --> TAM["Tambour Ø 14 mm"]
    TAM --> CAB["Câble Ø 1,2 dans gaine laiton"]
    CAB --> DOI["Doigt : MCP puis PIP, DIP couplée"]
    DOI --> PAT["Patin à grains de charbon"]
    CAB --> PES["Peson de gaine : rondelles-ressorts"]
    PES --> REL
    PAT --> PONT["Pont de résistances et relais sensible"]
    PONT --> REL
    DOI --> RES["Ressorts spiraux : ouverture"]
```

Les quatre idées qui tiennent la main :

| Idée | Conséquence à l'image |
|---|---|
| La jointure est la poulie : quatre réas Ø 32 sur un seul arbre | Le dos de la main ressemble à une rangée de poulies de marine, qui tournent quand elle se ferme |
| Deux ressorts inégaux ordonnent la fermeture | Le doigt épouse la forme de l'objet sans que le régulateur la connaisse |
| La vis sans fin tient sans courant | Une main froide ne lâche pas ; on l'ouvre à la clé de 9 mm |
| La gaine comprimée pèse l'effort | Des index à aiguille montent dans l'avant-bras : un voisin lit la force de la poigne |

Les cinq questions (R-M01) :

| Question | Réponse |
|---|---|
| Source | Batterie nickel-fer 24 V ; environ 2 W en moyenne à 100 fermetures par heure, pointe brève de 210 W les cinq doigts chargés |
| Transformation | Courant, rotation, réduction 150, enroulement de câble |
| Mouvement | Fermeture en 1,6 s, pincement de 140 N poignet droit |
| Rejet | Chaleur des moteurs, ronflement, claquements de butée |
| Entretien | Graissage par l'ouvré à chaque prise de quart, câbles changés au poste |

## Interfaces
| Sens | Ce qui passe | Vers |
|---|---|---|
| Entrée | Courant 24 V, deux barrettes de laiton | [batterie-nickel-fer.md](../energie-embarquee/batterie-nickel-fer.md) |
| Entrée | Contacts de geste et choix de la résistance de consigne | [cahier-de-cames.md](../regulateur/cahier-de-cames.md), [relais-et-commande.md](../regulateur/relais-et-commande.md) |
| Sortie | Contacts : seuils de force, toucher, glissement, brûlure | [relais-et-commande.md](../regulateur/relais-et-commande.md) |
| Mécanique | Flasque à quatre vis, câbles en boucle autour du poignet | [poignet.md](../bras/poignet.md) |
| Secours | Carrés de 9 mm, la même clé que le barillet (K-E14) | [barillet-et-remontage.md](../regulateur/barillet-et-remontage.md) |
| Délestage | Sous 25 % de batterie, moteurs coupés, la main garde sa pose | [trois-cadrans-et-modes-degrades.md](../energie-embarquee/trois-cadrans-et-modes-degrades.md) |
| Entretien | Graisse minérale, câbles, patins | [plan-de-graissage.md](../entretien-et-pannes/plan-de-graissage.md), [trousse-de-l-ouvre.md](../entretien-et-pannes/trousse-de-l-ouvre.md) |

## Assemblages
| Fiche P3 | Contenu | Pièces P4 |
|---|---|---|
| [doigts-et-phalanges.md](doigts-et-phalanges.md) | Phalanges, réas de jointure, couplage, ressorts, pouce | 7 |
| [cables-et-tambours.md](cables-et-tambours.md) | Moteurs, réducteurs, limiteur, tambours, câbles, gaines, peson | 8 |
| [paume-et-chassis.md](paume-et-chassis.md) | Étrier, arbre des jointures, capot, écran, flasque, pivot du pouce | 7 |
| [capteurs-de-toucher.md](capteurs-de-toucher.md) | Boutons à charbon, pont, lame de glissement, bilame, fils perlés | 7 |

## Ce que l'on voit et entend à l'image
- À 10 m : une grosse main à jointures bombées, plus large que l'avant-bras n'est épais, qui se ferme en deux temps, base puis bout.
- À 1 m : les réas de laiton à quatre lumières qui tournent, les spires des ressorts sur les flancs, les gaines annelées qui font une boucle lâche au poignet, la trappe de l'avant-bras et ses aiguilles.
- À 10 cm : la cotte de mailles des patins, les lettres I, M, A, E, P gravées sur les doigts, les perles de porcelaine des fils, la graisse brune dans les gorges.
- Au son : un ronflement qui monte puis se tasse quand le doigt rencontre l'objet, un claquement sec de relais à la consigne, trois petits coups de patins sur la cuisse.

## Règles et constantes appliquées
| Identifiant | Usage dans la main |
|---|---|
| R-M02, R-M03, K-M01, K-M02, K-M03 | Trains droits module 0,5, vis module 1, entraxes 18 et 20 mm, inversion de sens à l'engrènement extérieur |
| K-M04 | 96 % droit, 45 % vis sans fin |
| R-M05, R-M06, R-M07 | Ni vapeur ni huile dans la main ; moteurs, câbles, contacts |
| R-M08, R-M09 | Cassette et capots démontables ; chaque pièce a sa panne visible et audible |
| R-B02 | Isolants en porcelaine, mica et amiante ; aucune matière vivante |
| R-S02 | Plaque de propriété et numéro sur chaque capot |
| K-H05, K-H08 | 100 kg portés en crochet, 140 N de pincement |
| K-E10, K-E11, K-E14 | 24 V, budget des 45 W moteurs, clé de 9 mm |
| K-M05, K-M06, K-M07 | Filets à 55°, têtes fendues ou carrées, rivets, matières |

Les cotes de doigts, de poulies, les résistances, les moteurs et les charges de rupture sont des valeurs de conception (local).
