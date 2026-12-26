# BES-ORD Machines de l'ordre

## Rôle
Elles font exécuter la dette : voir, contrôler, saisir, couper, emporter. Aucune ne porte d'arme, car un corps abîmé perd de sa valeur à la refonte et la Fonderie en est propriétaire (R-S02). Leur force est de toucher ce qui fait vivre : la vanne, la caisse, la conduite.

## Fonctionnement

```mermaid
flowchart LR
  L["Livrets et plan de coupure"] --> E["Étude des huissiers"]
  O["Œil de rue : chaleur hors compte"] -->|"jeton par tube"| E
  E -->|"bande des mandats"| P["Peloton : contrôle et anneau"]
  E -->|"ordre de saisie"| H["Huissier : vanne de nuque et batterie"]
  P -->|"lanterne à éclipses"| H
  V["Vannier : coupe le quartier"] -->|"la cible refroidit"| H
  H --> F["Fourgon : pèse et emporte"]
  F --> R["Presse de refonte"]
```

Aucun message ne passe par les ondes : des jetons dans des tubes, des rubans poinçonnés, des lanternes, des coups sur les conduites (R-M07).

## Interfaces

| Sens | Flux | Vers ou depuis |
|---|---|---|
| Entre | Lois et motifs de saisie | [Code de la chaleur](../../societe/lois-et-propagande/code-de-la-chaleur.md) |
| Entre | Dettes et injections manquantes | [Livret et calcul de la dette](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Entre | Coups de surpresseur en trop | [Caisse et livret du poste](../../energie/poste-de-recharge/caisse-et-livret.md) |
| Entre et sort | Ouverture et coupure des quartiers | [Vannes](../../energie/reseau-vapeur/vannes.md) |
| Entre et sort | Jetons et mandats | [Surveillance mécanique](../../societe/lois-et-propagande/surveillance-mecanique.md), [bureau de l'huissier](../../ville/interieurs/bureau-de-l-huissier.md) |
| Sort | Corps, pièces, métal | [Procédure de refonte](../../societe/fonderie/procedure-de-refonte.md), [presse](../machines-de-la-coulee/presse-de-refonte.md) |
| Sort | Peur, évasions, piquages | [Insolvables](../../societe/factions/insolvables.md), [Souffleurs](../../societe/factions/souffleurs.md) |

## Assemblages

| Code | Assemblage | Masse | Geste |
|---|---|---|---|
| BES-ORD-HUIS | [Huissier de chaleur](huissier-de-chaleur.md) | 165 kg | ferme la nuque, prend la caisse |
| BES-ORD-VANN | [Vannier](vannier.md) | 340 kg | coupe un quartier |
| BES-ORD-PELO | [Peloton de surveillance](peloton-de-surveillance.md) | 6 × 210 kg | barre, lit, isole |
| BES-ORD-FOUR | [Fourgon de refonte](fourgon-de-refonte.md) | 9 t | avale et pèse |
| BES-ORD-OEIL | [Œil de rue](oeil-de-rue.md) | 35 kg | sent la chaleur |

Chaque recharge passe par un [poste](../../energie/poste-de-recharge/README.md), sauf le Vannier, qui se sert sur la Veine, le Fourgon, qui brûle son charbon, et l'Œil, sur le réseau.

## Ce que l'on voit et entend

La terreur est calme : personne ne court, personne ne crie un ordre. Chaque machine a son annonce, et les habitants les lisent à l'oreille.

| Machine | On entend | On voit d'abord |
|---|---|---|
| Huissier | rien, puis le « toc » de la béquille | un vide dans la vapeur |
| Vannier | un carillon de clés, puis trois coups | un tambour plus haut que la tête |
| Peloton | un battement dans le pavé, six claquements | des volets alignés |
| Fourgon | une ritournelle à une note manquante | des flancs qui fument |
| Œil | un échappement, un « tac » | une coupe qui change de cran |

La couleur suit l'énergie (R-V02) : le Fourgon est ambré et chaud, l'Huissier et l'Œil sont bleu-gris. Les affiches sont en tôle émaillée (R-D06) : « LIVRET À JOUR, NUQUE OUVERTE. »

## Règles et constantes appliquées

- **R-B01, R-B02** : rien que du métal, du verre, de la brique, de la toile d'amiante goudronnée et de la laine de laitier.
- **R-B03, R-B05** : la forme vient du geste ; chacune a au moins trois canaux d'expression.
- **R-B04** : le peloton est l'exception d'uniformité.
- **R-B08** : puissance, énergie et recharge calculées par fiche (K-B02, K-B04, K-B09).
- **R-M08, R-M10** : saisie par vannes d'isolement, plombs et soupapes.
- **R-S01, R-S02, R-S03** : frais en thermes, propriété de la compagnie, dette qui ne s'éteint pas.
- Énergie et durées : K-E09, K-E10, K-E13, K-N06, K-P02, K-V05.

## Trois lois du sous-système

1. **Saisir sans casser.** Aucune machine de l'ordre ne frappe un corps.
2. **Prévenir, puis faire.** Le plan de coupure est affiché, le livret est lu à voix haute : la cruauté est légale et ponctuelle.
3. **Aucune n'est libre.** Toutes ont un livret, une dette et un numéro. Elles se font saisir à leur tour, par leurs pareilles.
