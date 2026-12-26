# CRI : Crime et justice

Domaine P1. Code `CRI`. Canon : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [lexique](../00-canon/04-lexique.md).

## Rôle

Un Ouvré est un corps, qui appartient à la Fonderie (R-S02), et un [cahier de cames](../automate/regulateur/cahier-de-cames.md), pile de cames et de cylindres gravés qui contient gestes, caractère et mémoire. Le crime et la justice naissent de cet écart : le métal a un prix et un propriétaire, la personne tient dans environ 500 g de laiton (local) que l'on peut dévisser. Ce domaine dit ce qui est interdit, qui juge, qui cherche, qui enferme, et de quoi chacun a peur.

## Vue d'ensemble

Trois actes dominent tous les autres. La rue et la loi ne les rangent pas dans le même ordre.

| Acte | Durée (local) | Réversible | Rang dans la rue | Rang à la Fonderie |
|---|---|---|---|---|
| Vol de cahier | 90 s | oui, tant que la pile existe | troisième | vol de pièces, au poids |
| Copie | environ 17 h 30 | non : il y a deux « moi » | deuxième | contrefaçon, puis évasion de gage si la copie s'installe ailleurs |
| Effacement | environ 9 min au banc | non | le pire | légal quand la Fonderie le fait (refonte) |

La conséquence tient tout le domaine : le pire crime de la rue est un service quotidien de la compagnie.

```mermaid
flowchart TD
  F["Faim de chaleur et dette qui monte (R-S03)"] --> B["Bandes : chaleur, clés, houille, pièces"]
  F --> X["Faussaires et voleurs de cames : plombs, cartes, copies"]
  B --> E["Enquêteurs : huile, tic, poinçons, scellés"]
  X --> E
  E --> T["Cours : Guichet, Plombs, Siège de Refonte"]
  T --> P["Peines sur le corps : goulet, rabot, veille, voyage, Ligne"]
  P --> V["Prisons tièdes dans les Galeries"]
  P --> R["Refonte : cahier effacé, métal rendu au gage"]
  R -->|"corps neufs endettés"| F
```

## Fiches

| Fiche | Code | Question |
|---|---|---|
| [Tribunaux](tribunaux.md) | CRI-TRIB | Qui juge, avec quelles preuves, à quel tarif ? |
| [Prisons tièdes](prisons-tiedes.md) | CRI-PRIS | Comment enferme-t-on un corps qui n'a qu'à refroidir ? |
| [Bandes](bandes.md) | CRI-BAN | Qui vit du froid des autres ? |
| [Faussaires et voleurs de cames](faussaires-et-voleurs-de-cames.md) | CRI-FAUX | Comment vole-t-on, copie-t-on, efface-t-on une personne ? |
| [Enquêteurs](enqueteurs.md) | CRI-ENQ | Que lit-on dans une goutte d'huile ? |
| [Peines](peines.md) | CRI-PEI | Que retirer à qui ne pourra jamais payer ? |
| [Affaires célèbres](affaires-celebres.md) | CRI-AFF | Quels procès la ville se raconte-t-elle ? |

## Trois principes

1. **La preuve est une matière.** Ni image instantanée ni voix conservée de loin : on lit des gouttes d'huile, des poinçons de livret, des plombs, des sillons de cylindre.
2. **La peine est thermique.** Une amende ne change rien à une dette qui ne baisse pas ; on punit donc la vapeur, la batterie, le temps, les gestes.
3. **La victime n'est pas partie.** Devant la loi, abîmer un Ouvré abîme un gage. Ses proches réclament sur les conduites.

Voisins : [politique](../politique/README.md), [travail](../travail/README.md), [frontières](../frontieres/README.md), [savoirs : mémoire et copie](../savoirs/memoire-et-copie.md), [histoire des années 81 à 94](../histoire/annees-81-a-94.md), [Grande Casse](../nations/grande-casse.md).

## Sujets à approfondir

- Le banc d'effacement de la Fonderie, pièce par pièce, et ce qui survit au rabot.
- Le tour à doubler : palpeur, fraise, relevé des tensions, erreurs de copie.
- La jurisprudence des doublures : laquelle des deux est la personne ?
- La salle de lecture des cylindres : la mosaïque de 361 volets.
- Le plan des Tièdes du Retour et la tournée du remonteur.
- Le code frappé des détenus, de râtelier à râtelier.
- La guerre entre Colliers et Souffleurs autour d'une Artère.
- Le droit étranger : serments de la Casse, arbitrage des Cantons, extraditions.
