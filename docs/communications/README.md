# COM : Communications et presse

Domaine P1. Code `COM`. Canon : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [grand monde](../00-canon/08-le-grand-monde.md).

## Rôle
Ce domaine dit comment une phrase passe d'un corps à un autre, en combien de temps, à quel prix et sous quels yeux. Rien ne voyage sans support : il faut un tube, un fil, une lampe, une tôle, une conduite frappée ou un porteur, et chacun de ces supports a un propriétaire. Une nouvelle arrive donc toujours avec un retard et une facture, et les personnages ne savent que ce que ce trajet leur a apporté (R-F06).

## Vue d'ensemble

```mermaid
flowchart TD
  E["Ouvré qui veut dire quelque chose"]
  E --> T["Tube à air comprimé : la ville, 1 km en 75 s"]
  E --> F["Télégraphe sur fil : le continent, en minutes"]
  E --> L["Lampes et bras : les hauteurs et les forts"]
  E --> P["Pli et colis : un corps les porte"]
  E --> R["Coups sur la conduite : la rue, gratuit"]
  F --> PR["Presse de fer-blanc : la tôle du matin"]
  T --> C["Contrôle des plis aux Arcades"]
  F --> C
  P --> C
  R -->|"échappe au contrôle, se déforme"| E
  PR --> E
  C -->|"cachet VU ou rebut"| E
```

## Les canaux comparés

| Canal | Vitesse | Ville traversée (8 km, local) | Prix d'un envoi (local) | Qui le tient | Se lit par un tiers |
|---|---|---|---|---|---|
| Coups de poutre relayés | 8 s par relais de 150 m | environ 7 min | rien | personne | tout le voisinage |
| Tube à air | 13 m/s | environ 22 min avec 3 gares | 0,5 th et plus | la Fonderie | à chaque gare |
| Télégraphe | relais de 30 ms | minutes | 0,1 th le mot en ville | la Fonderie | double sur bande |
| Lampes en chaîne | 9 s par fort | hauteurs seulement | non vendu au public | la Fonderie et les forts | qui lève une lunette |
| Coursier | 4 m/s | environ 50 min avec 4 injections | 1 à 2 th | guildes et Fonderie | par pesée et plomb |
| Pigeon télégraphe | 12,7 m/s par bonds de 1,1 km | environ 17 min | 1 th par bond | relais | au perchoir |

Les grandes distances comptent en jours. La capitale des Cantons est à 42 h de train et à quelques minutes de fil. La Ligne Froide ne se franchit par aucun câble. Aucun câble ne traverse les océans : sans isolant souple, une gaine de plomb bourrée de mica se fend à la pose. Vers le Voltar, une nouvelle prend trente-cinq jours de cargo ou quelques jours d'aérostat.

## Fiches

| Code | Fiche | Contenu |
|---|---|---|
| COM-TUB | [Tubes pneumatiques](tubes-pneumatiques.md) | cartouches, soufflantes, gares, priorités |
| COM-TEL | [Télégraphe et câbles](telegraphe-et-cables.md) | Cinq-Crans, fil nu, relais, Nuit des fils |
| COM-SEM | [Sémaphores et lumière](semaphores-et-lumiere.md) | bras, lampes, chaînes de forts, miroirs |
| COM-PRE | [Presse de fer-blanc](presse-de-fer-blanc.md) | Le Relevé, la Goupille, almanachs |
| COM-RUM | [Rumeur et chocs de poutre](rumeur-et-chocs-de-poutre.md) | relais, déformation, signatures frappées |
| COM-POS | [Poste et colis](poste-et-colis.md) | casiers de Postier, adresses au matricule, rebut |
| COM-CEN | [Censure et codes](censure-et-codes.md) | contrôle des plis, chiffrements, silences |

## Lois du domaine

1. Qui porte le message peut le lire, sauf s'il est chiffré, et un chiffre se paie en temps.
2. Le message rapide appartient à celui qui possède le support. Le message gratuit se déforme.
3. Aucun courant ni aucun air ne traverse une [frontière thermique](../geographie/README.md) sans postes pour entretenir la ligne (K-G01). La lumière la traverse.

## Voisins
[Langues et signaux](../langues/signaux-de-vapeur-et-de-lumiere.md) (la grammaire des signes), [censure du savoir](../savoirs/censure.md), [pigeons télégraphes](../bestiaire/volants/pigeons-telegraphes.md), [orgues et crieurs](../bestiaire/fixes/orgues-et-crieurs.md), [espions](../frontieres/espions.md), [propagande étrangère](../politique/propagande-etrangere.md).

## Sujets à approfondir
- Le plan des lignes de tube par strate, gare par gare, avec les Lignes Mortes.
- La table complète du Cinq-Crans et les abréviations des relayeurs.
- L'atelier de la Goupille : presse à main, cachettes, réseau de vente.
- Le Relais de Pierre-Sourde et ce que la Ligue y lit depuis 31.
- La ligne optique de la station Haute-Forge et ce qu'on lit d'en bas.
- Les messages des Vents-Libres : mâts, lanternes, sacs de ciel.
- Le Carnet de Lunule : intervalles de Creuset et tentatives de réponse.
- Le registre des rythmes signés, quartier par quartier.
