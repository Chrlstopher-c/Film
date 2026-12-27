# AUT-REG : Régulateur, cahier de cames et esprit

## Rôle
Le régulateur est la tête pensante du 0417 : un ressort lui donne le temps, la batterie donne la force à ses cames, et la différence entre les deux se lit sur un doigt de laiton qui claque entre deux contacts. Il contient deux cahiers de cames : celui de la série VII, à droite, en laiton, et celui de la série III, à gauche, en fer noir, jamais effacé. Le balancier se voit par le hublot temporal droit (K-C05) ; quand il s'arrête, le 0417 est mort.

## Schéma de fonctionnement

```mermaid
flowchart LR
  B["Barillet de nuque<br/>6 tours, 30 h"] --> T["Train de rouage<br/>rapport 3000"]
  T --> E["Échappement 15 dents<br/>balancier 2,5 Hz"]
  T -->|"1 tr/min : le temps"| D["Différentiel de cadence"]
  BAT["Batterie 24 V"] -->|"la force"| M["Moteur de cahier"]
  M --> C7["Cahier VII<br/>24 cames"]
  C7 -->|"1 tr/min par vis sans fin"| D
  D -->|"ferme ou coupe"| M
  C7 -.->|"passeur, au chaud seulement"| C3["Cahier III<br/>18 cames"]
  C7 --> F["Fléaux : 24 voies<br/>VII pèse 2, III pèse 1"]
  C3 --> F
  F --> S["Relais et tiroirs pilotes"]
  MEM["Cylindres de mémoire"] --> C7
  MEM --> C3
```

**Trois réserves, trois manques.** Sans vapeur, les membres faiblissent et le régulateur continue. Batterie presque vide, le moteur de cahier cale le premier : le 0417 entend son tic, peut encore relire ses propres cylindres avec le reste de courant, et ne bouge plus. Sans ressort, le différentiel n'a plus de référence, il coupe le moteur, et les deux cahiers se taisent.

**Cinq questions (R-M01).** Source : barillet de 134 J et batterie (K-E10). Transformation : train horloger ; moteur, vis, cames. Mouvement : balancier, cames, tringles, contacts. Rejet : environ 3,5 W (local) versés dans la chemise d'eau (K-T02), un tic à cinq coups par seconde, le cliquetis des fléaux. Entretien : un voisin huile les pivots à chaque saison, à l'huile fine ([plan de graissage](../entretien-et-pannes/plan-de-graissage.md)) ; l'Ouvré remonte son ressort à la clé quand il n'a pas assez marché.

## Interfaces

| Sens | Ce qui passe | Sous-système |
|---|---|---|
| Entrée | Flexible de marche Ø 4 vers la nuque, 0,9 tour de barillet (6 tours de clé) par heure de marche | [Genou](../jambe/genou.md), [tuyauterie et passages du cou](../vapeur-et-echappement/tuyauterie-du-cou.md) |
| Entrée | 24 V : moteur de cahier 2,5 W, relais 1 W (local), sur les 12 W d'organes (K-E11) | [Batterie nickel-fer](../energie-embarquee/batterie-nickel-fer.md) |
| Entrée | 19 fils de colonnes de l'œil, six voies de toucher | [Œil optique](../tete/oeil-optique.md), [capteurs de toucher](../main/capteurs-de-toucher.md) |
| Sortie | Courant des moteurs fins | [Câbles et tambours](../main/cables-et-tambours.md), [mâchoire](../tete/machoire.md) |
| Sortie | Tiroirs pilotes et tringles des membres | [Pistons et tiges](../bras/pistons-et-tiges.md), [cycle de marche](../jambe/cycle-de-marche.md) |
| Sortie | Une tringle d'origine série III vers la main gauche | [Bras gauche série III](../bras/bras-gauche-serie-iii.md) |
| Sortie | Angle de réserve du barillet | [Trois cadrans](../energie-embarquee/trois-cadrans-et-modes-degrades.md) |
| Échange | Chaleur vers l'eau | [Couronne et chemise d'eau](../tete/couronne-et-chemise-d-eau.md) |
| Vue | Balancier et passeur | [Oreille et hublot](../tete/oreille-et-hublot.md) |

## Assemblages P3

| Code | Assemblage | Fiche |
|---|---|---|
| AUT-REG-ECHAP | Échappement et balancier | [echappement-et-balancier.md](echappement-et-balancier.md) |
| AUT-REG-ROUAGE | Train de rouage | [train-de-rouage.md](train-de-rouage.md) |
| AUT-REG-BARIL | Barillet et remontage | [barillet-et-remontage.md](barillet-et-remontage.md) |
| AUT-REG-CAMES | Cahier de cames | [cahier-de-cames.md](cahier-de-cames.md) |
| AUT-REG-RELAIS | Relais et commande | [relais-et-commande.md](relais-et-commande.md) |
| AUT-REG-MEM | Mémoire et double esprit | [memoire-et-double-esprit.md](memoire-et-double-esprit.md) |

Le bloc complet pèse 4,4 kg (local) sur les 9 kg de la tête (K-C02).

## Ce que l'on voit et entend à l'image
- Dans le hublot Ø 94 mm : le balancier Ø 56, ample de 290° ressort plein, de 200° en fin de réserve, à cadence égale.
- Le doigt du différentiel, qui claque environ deux fois par seconde et hésite davantage quand la charge monte.
- Au-dessus de 50 °C, un grattement, puis une petite roue qui entre en prise derrière le balancier : l'autre arrive. La couronne fume déjà (K-T03).
- Un volet de souvenir qui balaie le regard en 19 secondes.
- À la mort : le ressort bute net, le balancier continue seul près d'une minute, puis rien.

## Règles et constantes appliquées
- K-C05 : 18 000 alternances/h, 24 cames, hublot. K-C03 : laiton à droite, fer noir à gauche.
- K-E13, K-E14 : 30 h, marche ou clé de 9 mm en 40 tours.
- K-T01 à K-T04 : 60 °C au plus, eau pour 8 h.
- K-M01 à K-M07 : modules 0,3 et 0,5, entraxes, rendements, filetages, matières.
- R-M02, R-M03, R-M04, R-M06, R-M07, R-M08, R-M09 ; R-B01, R-B02 (isolants en émail vitrifié, porcelaine, mica et amiante) ; R-S02 ; R-D04.
