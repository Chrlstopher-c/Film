# ECL : Écologie mécanique

Domaine P1. Code `ECL`. Canon : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [grand monde](../00-canon/08-le-grand-monde.md).

## Rôle

L'écologie mécanique suit ce que la société des Ouvrés laisse échapper : métal usé, chaleur perdue, suie, eau, machines sans maître. Ces fuites nourrissent des engins sans conscience qui se remontent au gel, aux trains ou aux marées, que certains chassent et d'autres élèvent. Le domaine dit où ils vivent, ce qui les fait marcher, qui les assemble et pourquoi certains ont disparu (R-B02 : rien n'y est vivant au sens d'une matière qui pousse).

Trois définitions valent pour toutes les fiches. **Sauvage** : ni livret, ni poste, ni conscience, et une énergie prise au milieu sans facture. **Espèce** : des engins sortis du même moule ou de la même came de montage. **Reproduction** : aucune machine sauvage n'en engendre une autre ; un [moule-nid](../bestiaire/menuaille/chaine-alimentaire.md), une matrice oubliée ou un nicheur l'assemble. Quand l'assembleur casse, l'espèce est condamnée (R-F07).

## Vue d'ensemble

```mermaid
flowchart TD
    V["Ville : usure, chaleur, suie, eau"] --> M["Milieux : couronne tiède, Traînée, Grise"]
    A["Ailleurs : glace, marées, filoirs, feux de veine"] --> M
    M --> S["Machines sauvages"]
    S -->|"métal et pièces"| N["Moules-nids et matrices oubliées"]
    N -->|"engins neufs"| S
    S -->|"saisons et vents"| G["Migrations"]
    N -->|"assembleur brisé ou énergie tarie"| X["Extinctions"]
    V -->|"suie et soufre"| P["Pollution"]
    P --> M
    S -->|"laiton trié, boulons, houille"| E["Marché, bandes, Fonderie"]
    E -->|"usure"| V
```

## Fiches

| Fiche | Code | Question |
|---|---|---|
| [Milieux et biomes](milieux-et-biomes.md) | ECL-MIL | Où un engin sans poste peut-il se remonter ? |
| [Machines sauvages](machines-sauvages.md) | ECL-SAUV | Qui vit dehors, et de quoi ? |
| [Cycles du métal et de la chaleur](cycles-du-metal-et-de-la-chaleur.md) | ECL-CYC | Où partent le métal, l'eau et la chaleur ? |
| [Pollution et suie](pollution-et-suie.md) | ECL-SUIE | Que dépose la Chaudière-mère, et sur qui ? |
| [Saisons et migrations](saisons-et-migrations.md) | ECL-SAIS | Que déplacent le gel, la Lame et la débâcle ? |
| [Extinctions](extinctions.md) | ECL-EXT | Qu'est-ce qui ne sera plus jamais assemblé ? |
| [Créatures des nations étrangères](creatures-des-nations-etrangeres.md) | ECL-ETR | Quelle faune pousse chaque énergie ? |

La petite faune de la ville est tenue par le [bestiaire](../bestiaire/menuaille/README.md) : rats de laiton, scarabées riveurs, phalènes de suie, araignées, puces de came. Ce domaine les cite sans les redéfinir.

## Ce qui tient le domaine

L'énergie disponible hors des postes est minuscule. Un kilogramme de ressort ne rend qu'environ 168 J utiles (local, voir [menuaille](../bestiaire/menuaille/README.md)). D'où des corps légers, lents, qui attendent beaucoup, et des rassemblements là où la société gaspille le plus. Une file d'engins sauvages sur un mur désigne presque toujours une fuite, et quelqu'un finit par la facturer.

## Sujets à approfondir

- Relevés de terrain de la couronne des Dormeuses, secteur par secteur.
- Les matrices oubliées : inventaire, came usée, propriétaire légal.
- La chasse au Percepteur et le cours du boulon tenu.
- Le bilan complet du métal de Hautfourneau, coulées et refontes comprises.
- La neige noire : carottes, datation, ce que la Fonderie fait détruire.
- Une rame d'Entêtés sur la Casse quand le stock de guerre sera vide.
- Les fiches P3 du Gélivier et de la Fourchette pour la modélisation.
