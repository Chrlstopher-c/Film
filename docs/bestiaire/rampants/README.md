# BES-RAMP Rampants : gaines, tuyaux et galeries

Constantes : K-B05, K-E10, K-N03, K-N05, K-N06, K-N07, K-T01. Règles : R-B01 à R-B08, R-D03, R-D06, R-M01, R-M05, R-M09. Famille du bestiaire voisine de la [menuaille](../menuaille/chaine-alimentaire.md) par la taille, des [gabarits](../gabarits/chauffeurs-et-soutiers.md) par la conscience.

## 1. Titre et rôle

Les rampants vivent dans ce que les autres ne voient pas : conduits, cuves, galeries, trémies, tuyaux. Ils entretiennent le réseau qui chauffe la ville, au prix d'une solitude longue et d'une chaleur qui les use. Ils entendent tout, parce que l'acier porte chaque bruit, et c'est à la fois leur langage et leur danger.

## 2. Schéma de fonctionnement

```mermaid
flowchart LR
    POSTE["Poste : caisses nickel-fer"] --> RAM["RAM : conduits de fumée"]
    POSTE --> SCOL["SCOL : calorifuge des artères"]
    POSTE --> INSP["INSP : intérieur des chaudières"]
    POSTE --> FUIT["FUIT : fuites des veines"]
    DYN["Dynamos de district, 110 V"] --> FOUI["FOUI : trémies et galeries de cendre"]
    RAM -->|"suie"| SUIE["Métiers de la suie"]
    FOUI -->|"cendre"| EVAC["Évacuation des cendres"]
    SCOL -->|"vapeur épargnée"| ART["Artères et veines"]
    FUIT -->|"fuite fermée"| ART
    INSP -->|"rivets marqués"| CHAUF["Équipes de chauffe"]
    ART -.->|"coups sur l'acier : langue des conduites"| SCOL
    ART -.->|"coups sur l'acier"| FUIT
```

## 3. Interfaces

| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Caisses de 300 Wh et petits blocs | [Râtelier à batteries](../../energie/poste-de-recharge/ratelier-a-batteries.md), [postier](../../energie/poste-de-recharge/le-postier-vivant.md) |
| Entrée | Courant continu 110 V par câble traîné | [Dynamos de district](../../energie/reseau-electrique/dynamos-de-district.md), [câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Entrée | Ordres de purge et de coupure | [Vannes](../../energie/reseau-vapeur/vannes.md), [Vannier](../ordre-et-police/vannier.md) |
| Sortie | Calorifuge refait, fuites obturées | [Artères](../../energie/reseau-vapeur/arteres.md), [veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md), [purges et fuites](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md) |
| Sortie | Rapport de sonnerie des rivets | [Corps de chauffe](../../energie/chaudiere-mere/corps-de-chauffe.md), [équipes de chauffe](../../energie/chaudiere-mere/equipes-de-chauffe.md) |
| Sortie | Suie et cendre | [Métiers de la suie](../../energie/charbon-eau-cendres/metiers-de-la-suie.md), [évacuation des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) |
| Sortie | Conversations entendues | [Huissier](../ordre-et-police/huissier-de-chaleur.md), [surveillance mécanique](../../societe/lois-et-propagande/surveillance-mecanique.md), [Souffleurs](../../societe/factions/souffleurs.md) |

## 4. Assemblages (P3)

| Code | Espèce | Locomotion | Fiche |
|---|---|---|---|
| BES-RAMP-RAM | Ramoneur annelé, 2,4 m, 63 kg, 130 W | Onde de six anneaux à griffes autobloquantes | [ramoneur-annele.md](ramoneur-annele.md) |
| BES-RAMP-SCOL | Scolopendre de conduite, 6 m, 420 kg, 0,4 à 1,5 kW | Vingt pattes-pinces, arbre à cames | [scolopendre-de-conduite.md](scolopendre-de-conduite.md) |
| BES-RAMP-INSP | Inspecteur de chaudière, 0,45 m, 14 kg, 40 W | Chenilles aimantées | [inspecteur-de-chaudiere.md](inspecteur-de-chaudiere.md) |
| BES-RAMP-FOUI | Fouisseur de cendre, 3,8 m, 1,8 t, 5,5 kW | Chenilles larges et vis transporteuse | [fouisseur-de-cendre.md](fouisseur-de-cendre.md) |
| BES-RAMP-FUIT | Réparateur de fuites, 0,5 m, 18 kg, 20 W | Arpentage à deux colliers | [reparateur-de-fuites.md](reparateur-de-fuites.md) |

Tailles, masses et puissances tiennent dans la fourchette K-B05 (0,3 à 12 m, 4 kg à 3 t, 0,05 à 8 kW). Le Réparateur et l'Inspecteur, sous 0,05 kW en marche, l'atteignent en pointe (60 et 70 W).

**Ce qui les unit.** Aucun ne fait passer de vapeur dans une articulation (R-M05) : tous sont électriques, et la Scolopendre n'a d'huile à 80 bar que pour ouvrir ses pinces. Chacun a une protection de repos qui marche sans courant : griffes autobloquantes, pinces fermées par ressort, aimants permanents, vis sans fin irréversible. Un rampant mort reste là où il est, ce qui est bon pour le réseau et terrible pour le repêcher.

## 5. Ce que l'on voit et entend

- Des sons avant les corps : tac triple du Ramoneur derrière une cloison, ting de l'Inspecteur sous les pieds, roulement de meule de la Scolopendre.
- La **langue des conduites** : coups espacés sur l'acier, que d'autres reprennent au loin. Un plan sur une galerie doit en faire entendre au moins deux voix (R-D03).
- Des détails à 10 cm : matricules poinçonnés par anneau, goupilles de rechange sur un fil, porcelaine fêlée, craie sur les rivets (R-D01, R-D06).
- Deux échelles dans un même cadre : un Réparateur sur un tuyau, une Scolopendre qui passe au-dessus (R-B06).
- Lumière : lanternes sous grille et reflets de laiton dans la suie, contre le bleu froid des galeries non chauffées.

## 6. Règles et constantes appliquées

R-B01 et R-B02 : aucune matière vivante ; isolants en laine de laitier et toile d'amiante goudronnée. R-B03 : chaque forme découle d'un espace étroit et d'un geste. R-B05 : trois canaux d'expression au moins par espèce. R-B08 : masses et puissances calculées, poste de recharge désigné. R-M09 : chaque fiche donne une panne visible et audible.

Constantes : K-B05, K-E10, K-E13, K-H01, K-M01 à K-M06, K-N03, K-N05, K-N06, K-N07, K-T01, K-A01, K-A03, K-A05, K-A08.
