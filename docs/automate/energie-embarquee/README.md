# AUT-NRJ Énergie embarquée

Sous-système du 0417. Constantes : [03-constantes.md](../../00-canon/03-constantes.md). Règles : [02-regles.md](../../00-canon/02-regles.md).

## 1. Rôle

Il porte les réserves qui font tenir le 0417 entre deux postes : de l'eau surchauffée pour la force, une batterie nickel-fer pour le courant, et la lecture du ressort qui fait tourner l'esprit. Il convertit la vapeur en huile sous pression sans qu'aucun tuyau de vapeur ne franchisse une articulation (R-M05), et rend à la batterie une miette de ce que chaque coup de pompe rejette. Il affiche enfin, sur la poitrine et tournées vers l'extérieur, les trois quantités que la [Fonderie](../../00-canon/04-lexique.md) facture.

## 2. Schéma de fonctionnement

```mermaid
flowchart LR
    POSTE["Poste : injection et échange"] -->|"vapeur 16 bar"| ACCU["ACCU : 6,5 kg d'eau surchauffée"]
    POSTE -->|"caisse de 12 kg"| BATT["BATT : 20 éléments, 24 V"]
    ACCU -->|"détendeur, 9 bar absolus"| MULT["MULT : deux pompes à balancier"]
    MULT -->|"huile 80 bar"| MEMBRES["Vérins des membres"]
    MULT -->|"bouffées d'échappement"| DYN["DYN : pot, turbine, génératrice"]
    DYN -->|"30 W au plus"| BATT
    DYN -->|"vapeur détendue"| CHEM["Cheminée de fer"]
    BATT -->|"57 W en moyenne"| FIN["Moteurs fins et organes"]
    CADR["CADR : trois cadrans, levier, clapet de froid"] -->|"économie, tiède, froid"| MULT
    ACCU -.->|"pression"| CADR
    BATT -.->|"ampères-heures"| CADR
    REG["Barillet (AUT-REG)"] -.->|"tours restants"| CADR
```

## 3. Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur à 16 bar, 0,76 kg utiles, 1 kg facturé (K-P08) | [Bras d'injection](../../energie/poste-de-recharge/bras-d-injection.md) |
| Entrée | Batterie chargée, échange de 90 s (K-P02) | [Râtelier à batteries](../../energie/poste-de-recharge/ratelier-a-batteries.md) |
| Entrée | Tours du barillet, lus par un arbre | [Barillet et remontage](../regulateur/barillet-et-remontage.md) |
| Sortie | Huile à 80 bar (K-H01) | [Pistons et tiges](../bras/pistons-et-tiges.md), [flexibles](../bras/flexibles-et-conduites.md) |
| Sortie | Huile et courant vers la moitié série III | [Adaptateurs d'énergie](../couture-des-deux-moities/adaptateurs-d-energie.md) |
| Sortie | Vapeur détendue et purges | [Cheminées dorsales](../vapeur-et-echappement/cheminees-dorsales.md), [soupapes et purges](../vapeur-et-echappement/soupapes-et-purges.md) |
| Sortie | Courant 24 V, contacts de délestage | [Relais et commande](../regulateur/relais-et-commande.md) |
| Portage | Cuve, pompes et loge de batterie | [Cage et berceau dorsal](../ossature/cage-et-berceau-dorsal.md) |

## 4. Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| AUT-NRJ-ACCU | Accumulateur à vapeur | Une bouteille d'eau bouillante dans le dos, qui interdit de se coucher dessus | [accumulateur-vapeur.md](accumulateur-vapeur.md) |
| AUT-NRJ-BATT | Batterie nickel-fer | Un tiroir qui coupe le courant avant de sortir | [batterie-nickel-fer.md](batterie-nickel-fer.md) |
| AUT-NRJ-MULT | Multiplicateur vapeur/huile | Une petite bascule de puits en travers de la poitrine | [multiplicateur-hydraulique.md](multiplicateur-hydraulique.md) |
| AUT-NRJ-DYN | Dynamo d'échappement | Un moulin placé sur l'échappement de la pompe | [dynamo-d-echappement.md](dynamo-d-echappement.md) |
| AUT-NRJ-CADR | Trois cadrans et modes | Un tableau de bord que seuls les autres peuvent lire | [trois-cadrans-et-modes-degrades.md](trois-cadrans-et-modes-degrades.md) |

## 5. Ce que l'on voit et entend

- En travers de la poitrine, derrière le filet des portes, un balancier de 130 mm bat à 0,5 Hz en travail courant, à 1,5 Hz à pleine force, et s'arrête net dès que la charge est tenue. C'est la cadence sonore du 0417 : deux coups inégaux, gauche et droit.
- Chaque inversion lâche une bouffée dans un pot de fer ; derrière, la turbine monte en sifflement et redescend en plainte.
- À l'injection, la cuve cogne comme un marteau sous l'eau, de plus en plus sourdement à mesure qu'elle chauffe.
- Par -9 °C (K-V04) la neige fond sur son dos. Les Ouvrés à l'arrêt se mettent dos à dos.
- Pendant l'échange, de la seconde 14 à la seconde 84 de l'arrêt, l'œil s'éteint et les doigts se figent : 70 s où seul le ressort veille.

## 6. Règles et constantes appliquées

Constantes : K-E01 à K-E15, K-H01 à K-H09, K-C02, K-C06, K-C07, K-M01 à K-M07, K-P01 à K-P08, K-A04 à K-A07, K-V04.

Règles : R-M01, R-M02, R-M03, R-M04, R-M05, R-M06, R-M07, R-M08, R-M09, R-M10, R-V01, R-V03, R-V04, R-S02.

## 7. Bilan énergétique d'une journée de 12 h

### Vapeur

| Poste | Calcul | Résultat |
|---|---|---|
| Énergie stockée par charge | 6,5 kg × (858,5 − 604,7) kJ/kg | 1 650 kJ |
| Acheté dans la journée | 8 injections (K-A04) × 1 650 | 13 198 kJ |
| Perdu à chaud | 140 W (K-E08) × 43 200 s | 6 048 kJ, soit 46 % |
| Restant pour le travail | 13 198 − 6 048 | 7 150 kJ, soit 4,3 charges |
| Travail mécanique | 4,3 × 26,6 Wh (K-E04) | 115 Wh |
| Temps de pleine puissance | 4,3 × 77 s (K-E06), ou 160 s à mi-force | 5 min 34 s, ou 11 min 33 s |

Près d'une injection sur deux ne sert qu'à empêcher la cuve de refroidir. Sur les 8 th de vapeur (K-A04), 3,7 th chauffent l'air. Sans cette perte, le solde de −1,6 th (K-A07) deviendrait +2,1 th : c'est la perte de cuve qui maintient la dette.

Ce compte prend les 140 W de l'atelier à +25 °C (K-E08), ceux d'une chaufferie. Douze heures dehors à −9 °C, à 173 W, coûteraient 7 474 kJ, soit 57 % de la vapeur achetée, et laisseraient 4 min 27 s de pleine force, ou 9 min 15 s à mi-force ; à −25 °C la perte atteint 188 W.

### Électricité

| Poste | Calcul | Résultat |
|---|---|---|
| Consommation | 57 W (K-E11) × 12 h | 684 Wh |
| Rendu par la dynamo | 5 % de 115 Wh (K-E15) | 5,8 Wh, soit 0,8 % |
| Échanges | 684 / 300 Wh (K-E10) | 2,3 (K-A05) |
| Absorbé par les batteries échangées | 2,3 × 460 Wh (K-P05) | 1 058 Wh |
| Prix | 2,3 × 2 th | 4,6 th |

### D'une traite ou en à-coups

Tirée d'une traite, la pleine force (K-H05) dure 77 s : la cuve est alors à 9 bar absolus et le 0417 faiblit. Poser la charge ne rend rien : sans chaleur ajoutée, la pression ne remonte pas. À mi-force, la même réserve dure 160 s (K-E06). La fiche [trois cadrans](trois-cadrans-et-modes-degrades.md) en tire ses modes.
