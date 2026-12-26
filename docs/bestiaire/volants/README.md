# Volants (BES-VOL)

## Rôle
Les volants sont les seuls Ouvrés qui passent au-dessus de la foule : ils portent les messages, allument les hautes lampes, lavent la Verrière, écoutent dans le brouillard et trouvent les fuites de chaleur. Le vol coûte cher (K-B06) : chacun triche à sa façon avec le poids, par le gaz, par le câble, par l'air chaud ou par la brièveté. Aucun n'est libre longtemps, et la Fonderie sait où chacun doit revenir se remplir.

## Schéma de fonctionnement

```mermaid
flowchart TD
  RES["Réseau continu 110 V"] --> COMP["Compresseurs des perchoirs"]
  RES --> TR["Treuils et câbles sans fin"]
  RES --> MAT["Mât d'amarrage de la Verrière"]
  COMP --> PIG["Pigeons télégraphes : air à 150 bar"]
  TR --> ALL["Allumeurs de lampes : gaz porteur et câble"]
  TR --> GUE["Guetteurs de brume : ballon captif"]
  MAT --> AER["Laveuses de Verrière : hydrogène et batteries"]
  FUI["Chaleur perdue de la ville"] --> PHA["Nuées de phalènes : air ascendant"]
  PIG --> MSG["Cylindres gravés vers les relais"]
  ALL --> LUM["Lumière au gaz là où le courant manque"]
  GUE --> ALR["Cloche et lampe vers rails et rues"]
  PHA --> DEL["Amas visibles sur les fuites"]
```

### Comment voler avec presque rien

| Ruse | Qui | Ce qu'elle permet | Ce qu'elle interdit |
|---|---|---|---|
| Voler peu de temps | pigeon | 1,5 km d'une traite | stationner |
| Annuler son poids (1,24 kg par m³, à −9 °C, K-V04) | allumeur, guetteur, laveuse | rester immobile sans dépenser | remonter un vent fort |
| Se faire tirer par la ville | allumeur, guetteur | travailler toute la nuit | quitter son câble |
| Tomber moins vite que l'air chaud ne monte | phalène | durer sans ressort | choisir sa route |

La petitesse se paie : un ressort de quelques grammes donne une à deux secondes de battement, et un petit ballon porte surtout sa propre enveloppe.

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entre | Courant 110 V (K-N07) pour compresseurs et treuils | [Dynamos de district](../../energie/reseau-electrique/dynamos-de-district.md) |
| Entre | Gaz d'éclairage des fours à coke | [Éclairage public](../../energie/reseau-electrique/eclairage-public.md) |
| Sort | Signaux de brume | [Lignes de rail aérien](../../ville/transports/lignes-de-rail-aerien.md), [tramways à câble](../../ville/transports/tramways-a-cable.md) |
| Sort | Fuites et piquages désignés | [Vannier](../ordre-et-police/vannier.md), [Souffleurs](../../societe/factions/souffleurs.md) |
| Sort | Verre propre et déneigé | [Verrière](../../ville/strates/verriere.md) |
| Relais | Messages qui descendent sous la brume | [Coursiers](../gabarits/coursiers.md) |

## Assemblages

| Espèce | Code | Taille | Masse | Énergie | Autonomie réelle |
|---|---|---|---|---|---|
| [Pigeons télégraphes](pigeons-telegraphes.md) | BES-VOL-PIGEON | env. 0,9 m | 970 g | air comprimé, ressort pour l'esprit | 117 s de vol |
| [Allumeurs de lampes](allumeurs-de-lampes.md) | BES-VOL-ALLUM | 2,2 × 1,6 m | 3,6 kg | hydrogène, câble, ressort | 24 lampes par armage, 90 s hors câble |
| [Laveuses de Verrière](aerostat-vivant.md) | BES-VOL-AEROSTAT | 60 × 14 m | 7,7 t | hydrogène, nickel-fer | 5 h à 3 kW |
| [Guetteurs de brume](guetteurs-de-brume.md) | BES-VOL-GUET | 4 × 2,4 m | 12 kg en l'air | hydrogène, treuil | tant que le courant dure |
| [Nuée de phalènes](nuee-de-phalenes.md) | BES-VOL-PHAL | env. 20 cm, par 300 | 22 g pièce | air chaud, ressort | 1,5 s de battement |

## Ce que l'on voit et entend
Dans les basses strates, on entend les volants avant de les voir : claquement sec sous la brume, tintement d'une nuée contre une conduite, sifflet d'un pigeon givré. Plus haut, des fuseaux de toile sombre, des fils tendus entre façades où glissent des lanternes ventrues, et l'ombre d'une laveuse qui traverse cinq terrasses. Chaque échelle de R-B06 est présente, de la phalène au fuseau de 60 m.

## Règles et constantes appliquées
R-B01, R-B02 ; R-B03 (la forme suit le métier) ; R-B05 (trois canaux d'expression au moins) ; R-B08 (même physique, chaque vol est calculé et chaque recharge existe) ; R-M04 (le gaz porte mais ne propulse pas, le câble est payé par la dynamo) ; R-M07 ; R-M09 ; R-M10 (soupape, manomètre et purge sur toute capacité) ; R-S02 ; R-V04 ; K-B06, K-V02, K-V04, K-V05, K-N07, K-E13.
