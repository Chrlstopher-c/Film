# PRO : Production

Domaine P1. La chaîne détaillée porte le code PRO-PIPE. Constantes : [03-constantes.md](../00-canon/03-constantes.md). Règles : [02-regles.md](../00-canon/02-regles.md), R-P01 à R-P05.

## Rôle

Le domaine fabrique ce que la bible décrit : un quartier qu'on parcourt à pied, puis des séquences tournées avec les mêmes modèles. Chaque objet a pour source un script, relu par un contrôle avant d'entrer dans le jeu. Fichiers 3D et textures se refont ; la fiche et le script restent.

## Enchaînement

```mermaid
flowchart LR
    FICHE["Fiche P3 ou P4"] --> ATEL["Atelier : script modele.py"]
    PIPE["Pipeline : générateurs, rig, budgets"] --> ATEL
    CONTR["Contrats techniques"] --> ATEL
    CONTR --> JEU["Moteur du jeu"]
    PLAN["Plan du jeu : six étapes"] --> JEU
    ATEL -->|"pièces, cycles, lampes"| JEU
    ATEL -->|"fichier blend"| FILM["Images et séquences"]
    JEU -->|"séquences jouées"| FILM
```

## Dossiers et fiches

| Dossier ou page | Ce qu'on y trouve | Fiches |
|---|---|---|
| [Pipeline](pipeline/README.md) | la chaîne qui mène d'une fiche à un objet animé | [générateurs paramétriques](pipeline/generateurs-parametriques.md), [organisation des fichiers](pipeline/organisation-des-fichiers.md), [rig et animation](pipeline/rig-et-animation.md), [rendu et budgets](pipeline/rendu-et-budgets.md), [plan de construction](pipeline/plan-de-construction.md) |
| [Plan du jeu](plan-du-jeu.md) | le but, les choix techniques, les six étapes jouables | densité d'une rue et budgets |
| [Atelier](atelier.md) | la méthode de celui qui modélise une pièce | boucle de travail, conventions, ancres |
| [Référence de l'atelier](atelier-reference.md) | toutes les fonctions disponibles | page générée par un outil, à ne pas retoucher |
| [Contrats techniques](contrats.md) | les interfaces entre les modules | matières, textures, volumes de lumière, vie, son, panneaux |

## Comment on avance

Une pièce se construit en quatre passes au minimum : silhouette, mécanique, habillage, usure. Le script lance le contrôle, qui liste les erreurs, puis photographie la pièce sous la lumière du jeu. On regarde l'image, on corrige, on recommence. Une pièce livrée n'a aucune erreur.

L'ordre des cinq premiers chantiers est fixé : le 0417 V2, un Bras de forge, un rat de laiton, le poste de recharge, une rue. Chacun laisse au suivant des générateurs éprouvés : les vérins et la marche servent au Bras, les bras à plusieurs axes servent au rat, puis la créature décrite par sa fiche sert au poste.

## Cinq choses à retenir

1. **La fiche d'abord.** Un objet sans fiche P3 ou P4 ne se modélise pas (R-P02). Une cote absente se choisit dans la fiche, marquée (local), avant le script.
2. **Tout sort d'un script.** Une unité vaut 1 cm (R-P03) ; roues, rivets et vérins viennent de fonctions partagées (R-P04). Modéliser à la main est interdit.
3. **Des corps rigides seulement.** Chaque pièce tourne autour d'un axe qu'on peut montrer. Aucune enveloppe ne déforme un maillage : une machine n'a pas de peau.
4. **Le budget refuse.** L'export arrête un habitant à 62 000 triangles et un héros à 260 000. Une image complète vise 4 millions, à 60 images par seconde sur un portable à carte graphique.
5. **Aucun service payant.** Blender et des sources libres de droits (R-P01) ; les sons sont synthétisés. Un aperçu reste sous la minute (R-P05).

## Ce qui reste à faire

La [fiche de rendu](pipeline/rendu-et-budgets.md) note que les niveaux de détail lointains, sans lesquels une rue de 115 habitants ne tient pas sa marge, ne sont pas encore produits par l'atelier. La même fiche chiffre une minute de film calculée par Cycles à environ six jours (local) : les longues séquences se tournent donc dans le moteur du jeu.
