# AUT-JAMBE : Jambes et marche

## Rôle
Les deux jambes du 0417 portent 145 kg (K-C01), le font marcher à 0,61 m/s et remontent, par le genou droit, le barillet qui tient ses réflexes (K-E14). La droite, série VII, pèse 11 kg et pousse, freine et verrouille à l'huile ; la gauche, série III, pèse 13 kg et tient par une bielle passée au point mort sur un ressort (K-C02, K-C03). Elles n'ont pas le même balancement, donc le 0417 boite, et ce boitement se lit en ombre chinoise à 10 m.

## Schéma de fonctionnement

```mermaid
flowchart LR
    MULT["Multiplicateur du tronc, 80 bar"] -->|"huile"| DIST["Distributeurs au bassin"]
    CAME["Came de marche, un tour par foulée"] -->|"tringles et câbles gainés"| DIST
    DIST -->|"relance Ø 16, force Ø 32"| HD["Hanche droite"]
    DIST -->|"simple effet Ø 32"| HG["Hanche gauche"]
    DIST -->|"robinet d'appui"| GD["Genou droit à vérin"]
    HG --> GG["Genou gauche à bielle et ressort"]
    GD -->|"crémaillère et arbre dans la cuisse"| RED["Réducteur 512 pour 1 au bassin"]
    RED -->|"flexible Ø 4 vers la nuque"| BAR["Barillet"]
    GD --> PD["Sabot droit à lame"]
    GG --> PG["Sabot gauche à boudin"]
    PD -->|"CLAC"| CAME
```

## Ce qui fait la différence entre les deux

| | Droite, série VII | Gauche, série III |
|---|---|---|
| Hanche | vérin double effet et piston de relance | vérin simple effet, retour par la pesanteur |
| Genou | vérin Ø 32 (alésage de K-H03), robinet | bielle, ressort, point mort, butée |
| Flexion possible | 0 à 110° | 0 à 70° |
| Cheville | 7 lames, rend 13 J | ressort à boudin, rend 8,5 J |
| Sabot | 270 × 110 mm, 6 crampons vissés | 290 × 130 mm, 8 crampons rivetés |
| Balancement | 15 images | 18 images |
| Sans pression | le genou s'affaisse d'environ 1° par minute | le genou reste verrouillé |

## Cotes et masses (local, sauf totaux K-C02)
Axe de hanche à 945 mm du sol, cuisse 430 mm, jambe 420 mm, axe de cheville à 95 mm.

| Poste | Droite (kg) | Gauche (kg) |
|---|---|---|
| Hanche | 2,6 | 3,2 |
| Longeron de cuisse | 1,0 | 1,6 |
| Genou (réducteur compris à droite) | 2,6 | 2,4 |
| Longeron de jambe | 1,2 | 1,6 |
| Cheville | 1,4 | 1,8 |
| Sabot et crampons | 1,2 | 1,8 |
| Tringles, huile, divers | 1,0 | 0,6 |
| **Total** | **11,0** | **13,0** |

## Interfaces

| Sens | Quoi | Sous-système |
|---|---|---|
| Entrée | huile à 80 bar (K-H01), multiplicateur 10:1 (K-H02) | [multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) |
| Entrée | tirages de la came de marche | [cahier de cames](../regulateur/cahier-de-cames.md), [relais et commande](../regulateur/relais-et-commande.md) |
| Appui | tourillons de hanche dans le bassin | [bassin et colonne](../ossature/bassin-et-colonne.md), [paliers](../ossature/roulements-et-paliers.md) |
| Sortie | flexible Ø 4 vers la nuque, environ 6 tours de clé par heure de marche | [barillet](../regulateur/barillet-et-remontage.md) |
| Sortie | raccords dépareillés entre les deux séries | [adaptateurs](../couture-des-deux-moities/adaptateurs-d-energie.md), [désaccords](../couture-des-deux-moities/desaccords-mecaniques.md) |
| Sortie | rythme des deux talons | [signature sonore](../../image-et-son/son-et-mouvement/signature-sonore-du-0417.md) |

## Assemblages

| Assemblage | Contenu | Fiche |
|---|---|---|
| HANCHE | tourillons creux, vérins, butée de bassin | [hanche.md](hanche.md) |
| GENOU | vérin, crémaillère, réducteur ; bielle gauche | [genou.md](genou.md) |
| CHEVILLE | lames, boudin, sabots, crampons | [cheville-et-pied.md](cheville-et-pied.md) |
| SUSPENSION | chocs, freinage, maintien, bilan de récupération | [suspension-et-recuperation.md](suspension-et-recuperation.md) |
| CYCLE | 40 images de marche boiteuse | [cycle-de-marche.md](cycle-de-marche.md) |

## Ce que l'on voit et entend
- À 10 m : le côté laiton plie haut et pose net ; le côté fer fauche vers l'extérieur, dépasse, recule et retombe.
- À 1 m : la crémaillère qui monte et descend à nu au genou droit ; à gauche, la boîte à ressort et la bielle qui bascule.
- À 10 cm : matricules, « Propriété de la Fonderie » (R-S02), rivets remplacés, huile brune au raccord.
- Au son : CLAC, long, CLONK, court. 22 images puis 18.

## Règles et constantes appliquées
K-C01, K-C02, K-C03, K-C05, K-H01, K-H02, K-H03, K-H09, K-E04, K-E13, K-E14, K-M01 à K-M07. R-M01 (huile ou ressort en entrée ; mouvement ; bruit et chaleur rejetés ; graisseurs et purges), R-M02, R-M03, R-M04, R-M05 (aucune vapeur sous le bassin), R-M07, R-M08, R-M09, R-M10, R-B07, R-V03, R-P02, R-P04.
