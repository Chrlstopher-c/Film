# VIL-RUE : Vie de rue, petits métiers et densité

Domaine : ville. Constantes : K-A01, K-A07, K-A09, K-E09, K-P02, K-P06, K-V04, K-V05. Règles : R-S05, R-B04, R-D02, R-D03, R-A25, R-F02, R-F11.

## Rôle

Ce sous-système peuple la chaussée entre deux strates : qui y gagne de quoi tenir, ce qu'on y achète, comment les corps s'évitent, ce qu'on y fête et ce qu'on y pose. Il fournit aux plans de rue du film leurs silhouettes et au jeu ses poignées : un seau à soulever, une clé à tourner, un étal où verser une goutte. Sa cause est un trou dans les comptes : la journée d'un endetté creuse le livret de 1,6 th (K-A07), et ce qui manque se trouve sur le trottoir, payé en burettes, en boulons tenus et en tours de clé.

## Schéma de fonctionnement

```mermaid
flowchart LR
  L["Livret : solde de -1,6 th par jour"] --> B["Besoin : chaleur, huile, réparation, repère"]
  B --> M["Petits métiers"]
  CH["Houille et huile de la Fonderie, huile reprise au canal"] --> MA["Étals d'huile et de charbon"]
  MA --> M
  M -->|"burettes, boulons tenus, tours de clé"| MA
  RE["Relèves de 5 h 45 et 17 h 45"] --> F["Foule"]
  F --> MA
  F --> M
  CAL["Calendrier et soirs sans quart"] --> FE["Fêtes et jeux"]
  FE --> F
  MA --> ACC["Accessoires posés et portés"]
  M --> ACC
  HU["Huissiers et pelotons"] -->|"saisie, arrêt, poinçon"| F
```

## Interfaces

| Sens | Quoi | Lié à |
|---|---|---|
| Entrée | Rues, paliers, bouches à purge, halles | [Strates](../strates/README.md), [architecture](../architecture/mobilier-urbain.md) |
| Entrée | Houille des chalands, huile reprise à l'eau | [Arrivée du charbon](../../energie/charbon-eau-cendres/arrivee-du-charbon.md), [filtreurs](../../bestiaire/nageurs/filtreurs.md) |
| Entrée | Familles d'Ouvrés qui marchent, roulent, rampent | [Bestiaire, gabarits](../../bestiaire/gabarits/README.md), [rouleurs](../../bestiaire/rouleurs/README.md), [fixes](../../bestiaire/fixes/README.md) |
| Sortie | Services payés hors livret | [Travail](../../travail/cinquante-metiers.md), [vie quotidienne](../../vie-quotidienne/README.md) |
| Sortie | Pièces sans tampon, boulons | [Marché noir](../../societe/economie/marche-noir.md) |
| Sortie | Ambiances et cycles de foule | [Ambiances par strate](../../image-et-son/son-et-mouvement/ambiances-par-strate.md), [grille de densité](../../image-et-son/mise-en-scene/grille-de-densite.md) |

## Assemblages

| Code | Fiche | Contenu |
|---|---|---|
| VIL-RUE-MET | [Petits métiers](petits-metiers.md) | 22 métiers sans numéro de poinçon, leurs outils et leurs prix |
| VIL-RUE-MAR | [Marchés d'huile et de charbon](marches-huile-et-charbon.md) | Halle au Seau, rang des huiliers, mesures, fraudes |
| VIL-RUE-FOU | [Foules et comportements](foules-et-comportements.md) | Allures, priorités, files, arrêts, niveaux de détail |
| VIL-RUE-FET | [Fêtes et jeux de rue](fetes-et-jeux.md) | Jeux de trottoir, rites de quartier, mise en rue du calendrier |
| VIL-RUE-ACC | [Accessoires de rue](accessoires-de-rue.md) | 40 objets posés ou portés |

## Ce que l'on voit et entend à l'image

À la relève, la rue change en dix minutes : les volets des étals se lèvent, les braseros rougissent, les files des postes se forment, les couronnes fument. On entend le glissement des seaux, le crépitement d'une goutte sur la fonte, les clés de 9 mm qui cliquettent dans les dos, la cloche d'un meneur dans la brume. À l'Étage de Cendre, où l'œil porte à 90 m et à 40 en Purge (K-V05), la densité se lit d'abord par les lampes. Entre les relèves, la chaussée se vide et ne reste que ce qui ne peut pas partir : les Fixes, les étals cadenassés, un corps qui attend un tour de clé.

## Règles et constantes appliquées

- R-S05 : chaque silhouette de la rue a un métier, une charge ou une course.
- R-B04 : un plan large de rue réunit au moins 5 familles, jamais plus de 3 silhouettes identiques hors peloton et équipe.
- R-D02 et R-D03 : trois plans habités, douze mouvements indépendants.
- R-A25 : chaque agent de foule porte une destination, une charge et une raison d'être pressé.
- R-F02 : un métier de rue a une cause (un manque), une image et un perdant.
- K-E09 : un corps immobile dehors a 2 h 40 devant lui par −9 °C ; la rue est organisée autour de ce délai.

## Arbitrages pris ici (locaux)

- Monnaie de trottoir : le **boulon tenu** vaut 0,1 th, quatre font une burette. Le jeton de laiton reste aux affranchis et aux étrangers ([monnaies](../../economie-mondiale/monnaies-et-changes.md)).
- Deux seaux de 5 kg à 1,5 th (K-A09) : le seau de grille (lavé, à manger) et le seau de braise (à brûler).
