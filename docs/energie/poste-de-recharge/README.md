# ENE-POSTE Poste de recharge et postiers

Domaine : énergie de la cité. Constantes : [03-constantes.md](../../00-canon/03-constantes.md). Règles : [02-regles.md](../../00-canon/02-regles.md).

## Rôle

Le poste remplace en quatre minutes la batterie d'un Ouvré et refait la réserve d'eau surchauffée de son accumulateur (K-P01, K-P02). Ce n'est pas un appareil tenu par un préposé : le poste est lui-même un Ouvré fixe, le **postier**, avec une conscience, une voix, trois bras et une dette. Il y en a 77 800 (K-P07), un à chaque coin de rue, et chacun connaît ses dix-huit inscrits de dos (K-P06).

## Schéma de fonctionnement

```mermaid
flowchart LR
    VEINE["Veine 10 bar"] -->|"temps bas : 0,41 kg"| LANCE["Bras-lance à genouillère"]
    VEINE -->|"motrice"| SURP["Surpresseur à volant"]
    VEINE -->|"à comprimer"| SURP
    SURP -->|"jusqu'à 20 bar"| TAMP["Tampon enterré : 288 kg d'eau"]
    TAMP -->|"détendeur 16,3 bar : 0,35 kg"| LANCE
    SURP -->|"échappement 4 bar"| CAP["Capillaire du quartier, anches du postier"]
    SURP -->|"rochet"| BAR["Barillet du postier"]
    DYN["Ligne 110 V"] --> RAT["Râtelier en noria : 12 caisses"]
    DYN --> SIEN["Treizième caisse : celle du postier"]
    SIEN --> BRAS["Moteurs des bras, œil"]
    LANCE -->|"injection 16 bar"| CLIENT["Ouvré client, de dos"]
    RAT <-->|"échange"| CLIENT
    CLIENT -->|"livret, jetons"| GUICHET["Guichet : poinçonneuse et compteur"]
```

## Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur à 10 bar (K-N06) | [Veines et capillaires](../reseau-vapeur/veines-et-capillaires.md), [vannes](../reseau-vapeur/vannes.md) |
| Entrée | Courant continu 110 V, 10 A (K-N07, K-P04) | [Câbles et tableaux](../reseau-electrique/cables-et-tableaux.md) |
| Sortie | Vapeur 16 bar, 0,76 kg utiles (K-P08) | [Accumulateur](../../automate/energie-embarquee/accumulateur-vapeur.md) |
| Échange | Caisse de 12 kg, 300 Wh (K-E10) | [Batterie nickel-fer](../../automate/energie-embarquee/batterie-nickel-fer.md) |
| Sortie | Échappement à 4 bar, chaleur de trottoir | [Veines et capillaires](../reseau-vapeur/veines-et-capillaires.md) |
| Sortie | Kilos facturés, trous au livret | [Comptage](../reseau-vapeur/comptage.md), [livret et dette](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Lien | Une postière nommée, à l'Étage de Cendre | [Mathurine, le postier](../../societe/personnages/le-postier.md) |

## Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| ENE-POSTE-FAC | Façade et borne | On se gare à reculons dans une niche de fonte | [facade-et-borne.md](facade-et-borne.md) |
| ENE-POSTE-RAT | Râtelier à batteries | Une noria qui monte la caisse à la hauteur du client | [ratelier-a-batteries.md](ratelier-a-batteries.md) |
| ENE-POSTE-INJ | Bras d'injection | Un genou qui se verrouille en dépassant la ligne droite | [bras-d-injection.md](bras-d-injection.md) |
| ENE-POSTE-CAI | Caisse et livret | La dette est faite de trous, qu'on ne sait pas reboucher proprement | [caisse-et-livret.md](caisse-et-livret.md) |
| ENE-POSTE-ALIM | Alimentation du poste | Un cœur à volant sous le trottoir, qui s'endort quand il est plein | [alimentation-du-poste.md](alimentation-du-poste.md) |
| ENE-POSTE-RIT | Rituel des quatre minutes | Une came qui fait un tour en 240 secondes | [rituel-des-quatre-minutes.md](rituel-des-quatre-minutes.md) |
| ENE-POSTE-POS | Le postier vivant | Un mur qui regarde dans un miroir | [le-postier-vivant.md](le-postier-vivant.md) |

## Une heure d'un poste chargé

| Flux | Calcul | Résultat |
|---|---|---|
| Clients | 9 actifs × 8 injections / 12 h (K-A04, K-P06) | 6 arrêts, dont 1,7 avec échange |
| Vapeur vendue | 6 × 1 kg (K-P08) | 6 kg, soit 6 th |
| Vapeur motrice rendue au Capillaire | 6 × 0,46 kg comprimés × 1,70 | 4,7 kg (local) |
| Courant du râtelier | 12 caisses × 510 Wh / 7 h | 0,87 kW moyens, 1,1 kW en pointe (K-P04) |
| Occupation de la borne | 6 × 4 min | 24 minutes |

Dans toute la ville, les injections tirent 458 t/h, ce qui recoupe les 470 t/h de K-N09. Les échappements des surpresseurs rendent environ 370 t/h au chauffage (local) : les trottoirs sont tièdes parce que les clients paient.

## Ce que l'on voit et entend

- Une façade de fonte et de laiton de 2,6 m, un Ouvré adossé dedans, tourné vers la rue, les yeux éteints.
- Au-dessus de lui, un miroir au bout d'un col de cygne : le postier s'y penche.
- Les deux notes de l'injection, grave puis aiguë, et les coups sourds dans la cuve qui s'espacent.
- Après chaque client, sous le trottoir, 47 coups réguliers, puis le silence.
- Un anneau de cendre autour de la borne, contre le verglas des purges.

## Règles et constantes appliquées

Constantes : K-P01 à K-P08, K-E01 à K-E15, K-A01 à K-A09, K-M01 à K-M07, K-N06 à K-N09, K-V04, K-C05, K-G05.

Règles : R-M01 à R-M10, R-B01, R-B02, R-B05, R-B07, R-D03, R-D06, R-S01, R-S02, R-S03, R-V01, R-V04.
