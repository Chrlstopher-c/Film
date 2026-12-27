# SOC-LOI : Lois, surveillance et propagande

Sous-système de la société. Code `SOC-LOI`.

## Rôle

La Fonderie, qui signe « la Compagnie », gouverne sans titre : ses lois sont des conditions de vente, sa police un recouvrement, sa morale des plaques vissées. Ce sous-système fixe le texte que l'on oppose à un Ouvré, les murs qui le lui répètent, les instruments qui le prennent en défaut et les gestes publics qui en découlent. Ce qui fait tenir l'ensemble est simple : la vanne est unique et un corps coupé a 2 h 40 dans la rue (K-E09).

## Schéma

```mermaid
flowchart LR
  C["Conseil : une ligne de tarif"] --> R["Réglettes aux 77 800 postes"]
  R --> P["Poste : injection et livret"]
  P --> B["Bordereau du postier"]
  P --> L["Livret lu au Compte"]
  B --> F["Fiche à encoches"]
  L --> F
  F --> T["Tamis à aiguille"]
  T --> S["Bureau des Soifs : six calculateurs"]
  S --> M["Mandat : huissier, vannier, peloton"]
  R --> A["Plaques émaillées"]
  A --> G["Rituels publics"]
  G --> P
```

## Interfaces

| Sens | Objet | Vers |
|---|---|---|
| Entre | Décisions de tarif | [Gouverner Hautfourneau](../../politique/gouverner-hautfourneau.md) |
| Entre | Trous de livret, compteurs | [Caisse et livret](../../energie/poste-de-recharge/caisse-et-livret.md), [postier](../../energie/poste-de-recharge/le-postier-vivant.md) |
| Entre | Jetons et bobines | [Œil de rue](../../bestiaire/ordre-et-police/oeil-de-rue.md), [portes](../../bestiaire/fixes/portes-et-concierges.md) |
| Sort | Motifs de saisie | [Machines de l'ordre](../../bestiaire/ordre-et-police/README.md) |
| Sort | Constats et barèmes | [Peines](../../crime-et-justice/peines.md), [tribunaux](../../crime-et-justice/tribunaux.md) |
| Entre et sort | Résistance, faux poinçons, fiches brouillées | [Souffleurs](../factions/souffleurs.md) |
| Sort | Plaques et murs | [Presse de fer-blanc](../../communications/presse-de-fer-blanc.md), [censure](../../communications/censure-et-codes.md) |

## Assemblages

| Code | Fiche | Contenu |
|---|---|---|
| SOC-LOI-CODE | [Code de la chaleur](code-de-la-chaleur.md) | 30 articles rédigés, panneau à réglettes |
| SOC-LOI-AFF | [Affiches émaillées et slogans](affiches-emaillees-et-slogans.md) | La plaque et vingt textes avec image et lieu |
| SOC-LOI-SURV | [Surveillance mécanique](surveillance-mecanique.md) | Livret, bordereau, fiche à encoches, tamis, tambours |
| SOC-LOI-RIT | [Rituels publics](rituels-publics.md) | Sept gestes à heure fixe |

## Ce que l'on voit et entend

Des murs où les plaques se vissent les unes sur les autres. Une réglette qui grince à l'aube, puis la voix d'un postier. Des files qui se défont quand elles atteignent neuf. Des capots levés en rang le 3, fumant dans le bleu. Trois coups dans un tuyau et des toiles jetées sur des dos. Aux Arcades, la chute en éventail des fiches et le clac d'un volet rouge, loin de tout corps.

## Règles et constantes appliquées

- R-S01 à R-S05 : tout est en thermes, le corps est à la Fonderie, la dette monte, l'altitude trie.
- R-M07 : aucune information à distance autrement que par tube, plaque, rythme ou corps.
- R-D06 : chaque texte visible est écrit, avec sa matière et sa taille.
- R-B01 et R-B02 : plaques de tôle et d'émail, fiches de tôle étamée, aucun support vivant.
- K-E09, K-A04 à K-A08, K-P02, K-P06, K-P07, K-N09.

## La contradiction

La Compagnie affirme qu'un prix n'est pas une loi et que personne n'est obligé d'acheter. Sur le second point, elle ment par omission : qui refuse d'acheter est froid en 2 h 40 dehors. Sur la sécurité, elle a souvent raison, et la rue a tort de traiter toute soupape bridée comme une liberté.
