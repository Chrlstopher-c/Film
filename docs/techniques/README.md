# TEC : Techniques du monde

Code de domaine : `TEC`. Canon de référence : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [grand monde](../00-canon/08-le-grand-monde.md).

## Rôle
Ce domaine fixe ce que l'on sait faire en l'an 94 de la Grande Chauffe, ce que l'on ne sait pas faire et ce que l'on va découvrir. Il sert d'arbitre : une invention qui apparaît dans un récit, une guerre ou un atelier doit tenir dans ces limites, avec une source d'énergie, un rejet et un entretien (R-M01). Chaque découverte en attente est un levier dramatique, parce qu'elle menace le revenu de quelqu'un.

## Vue d'ensemble
Aucune science n'est neutre : chaque nation maîtrise la technique que son énergie impose. Le Bassin transforme la houille, les [Cantons](../nations/cantons-du-ressort.md) règlent des ressorts, l'[Empire de Fonte](../nations/empire-de-fonte.md) coule grand, les [Écluses](../nations/ligue-des-ecluses.md) vendent de la pression, le [Voltar](../nations/voltar.md) manie le courant, le [Verre-Blanc](../nations/verre-blanc.md) la lumière, les [Vents-Libres](../nations/vents-libres.md) le gaz.

```mermaid
flowchart TD
  H["Houille et minerais"] -->|"coke, goudron, huiles"| C["Chimie"]
  H -->|"coke, chaleur"| M["Métallurgie"]
  M -->|"laiton, acier"| HO["Horlogerie et ressorts"]
  M -->|"tubes, cuves"| HY["Hydraulique"]
  M -->|"cuivre, fer doux"| E["Électricité"]
  HO -->|"cames, cartes, précision"| CA["Calcul mécanique"]
  C -->|"bains d'argent, sélénium"| O["Optique et miroirs"]
  C -->|"gaz porteur, toiles"| A["Aérostation et vol"]
  C -->|"huile de houille"| P["Propulsion et air liquide"]
  E -->|"moteurs, électrolyse"| A
  CA -->|"tables de tir et de dette"| P
```

## Les fiches

| Fiche | Objet | Découverte en attente | Qui a à y perdre |
|---|---|---|---|
| [Métallurgie](metallurgie.md) | fontes, aciers, coulée, refonte | acier neuf bon marché | la Fonderie, qui vit de la saisie des corps |
| [Horlogerie et ressorts](horlogerie-et-ressorts.md) | ressorts, échappements, régulateurs | alliage qui ne se dilate pas | les vendeurs d'eau de tête |
| [Hydraulique](hydraulique.md) | huile, joints, eau sous pression | tiroirs légers à 200 bar | les Vanniers |
| [Électricité](electricite.md) | dynamos, câbles, piles, foudre | transformateur | le monopole des chaudières de quartier |
| [Optique et miroirs](optique-et-miroirs.md) | lentilles, miroirs, plaques, éclats | miroirs à facettes, raies des astres | le prieur du Verre-Blanc |
| [Calcul mécanique](calcul-mecanique.md) | machines à différences, cartes de tôle | la machine qui choisit sa carte | tout endetté |
| [Chimie et houille](chimie-et-houille.md) | fours à coke, huiles, goudron | résine isolante, moteur à benzol | la Fonderie, qui coupe l'huile |
| [Aérostation et vol](aerostation-et-vol.md) | gaz porteur, fuseaux, planeurs | vol à moteur sans gaz | les marchands de gaz |
| [Propulsion et air liquide](propulsion-et-air-liquide.md) | air vieilli, chambres, turbine | turbine à aubes étagées | les chauffeurs |

## Repères communs

| Repère | Valeur |
|---|---|
| Ressort d'acier | environ 240 J/kg (local) |
| Batterie nickel-fer | 25 Wh/kg (K-E10) |
| Fuite d'un joint rodé, jeu de 5 µm | environ 30 mL/h (local) |
| Perte à 110 V, 100 kW, 1 km | 56 % (local) |
| Liquéfaction de l'air | 1,6 kWh/kg (local) |
| Un tir du Mortier | environ 22 h de Chaudière-mère (local) |

## Sujets à approfondir (P3 et P4)
- La refonte pas à pas : démontage, tri, pesée, poinçon de la matière.
- Le joint sans matière souple : catalogue des garnitures métalliques et de leurs fuites.
- L'alliage de Vasse : ses trois spiraux et ce qu'il est advenu du troisième.
- La Grande Tisseuse de Vautrin, organe par organe.
- Le transformateur d'Ampholte et le moteur qui ne démarre pas.
- La distillation du schiste, des cuves à la burette.
- La Colonne du Bigorne et le vieillissement de l'air liquide.
- La turbine Sarrat et le conflit avec la guilde de chauffe.
