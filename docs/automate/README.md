# AUT : le 0417

Domaine P1. [Constantes](../00-canon/03-constantes.md) · [Règles](../00-canon/02-regles.md) · [Nomenclature](../00-canon/05-nomenclature.md)

## Rôle

Le domaine démonte le 0417 pièce par pièce : ce qui le porte, ce qui le pousse, ce qui le commande et ce qui l'use. Ouvré de 145 kg (K-C01), il est fait d'une moitié droite neuve de série VII et d'un flanc gauche de série III promis à la refonte, boulonnés l'un à l'autre. Une pièce se modélise ou s'anime d'après sa fiche, avec sa source, son mouvement, son rejet et la main qui l'entretient.

## Enchaînement des sous-systèmes

```mermaid
flowchart TD
    POSTE["Poste de recharge"] -->|"vapeur 16 bar et batterie"| NRJ["Énergie embarquée"]
    NRJ -->|"vapeur détendue"| VAP["Vapeur et échappement"]
    VAP -->|"coups de pompe, huile à 80 bar"| MEMB["Bras, main, jambes, colonne"]
    NRJ -->|"24 V"| REG["Régulateur"]
    NRJ -->|"24 V"| TETE["Tête"]
    TETE -->|"ce qu'il voit et entend"| REG
    REG -->|"courant et tringles"| MEMB
    REG -->|"câbles"| TETE
    VAP -->|"eau distillée"| TETE
    MEMB -->|"marche : ressort remonté"| REG
    OSS["Ossature"] -->|"porte tout"| MEMB
    COUT["Couture"] -->|"arbre carré et 12 V"| MEMB
    ENT["Entretien et pannes"] -->|"graisse, outils, tarifs"| MEMB
```

## Sous-systèmes et fiches

| Sous-système | Fiches |
|---|---|
| [Ossature](ossature/README.md) | [bassin et colonne](ossature/bassin-et-colonne.md), [cage et berceau dorsal](ossature/cage-et-berceau-dorsal.md), [ceinture d'épaules](ossature/epaule-ceinture-scapulaire.md), [roulements](ossature/roulements-et-paliers.md) |
| [Énergie embarquée](energie-embarquee/README.md) | [accumulateur](energie-embarquee/accumulateur-vapeur.md), [batterie](energie-embarquee/batterie-nickel-fer.md), [multiplicateur](energie-embarquee/multiplicateur-hydraulique.md), [dynamo](energie-embarquee/dynamo-d-echappement.md), [cadrans et modes](energie-embarquee/trois-cadrans-et-modes-degrades.md) |
| [Vapeur et échappement](vapeur-et-echappement/README.md) | [distribution](vapeur-et-echappement/distribution-et-tiroirs.md), [cheminées](vapeur-et-echappement/cheminees-dorsales.md), [condenseur](vapeur-et-echappement/condenseur-et-retour-d-eau.md), [soupapes et purges](vapeur-et-echappement/soupapes-et-purges.md), [tuyauterie du cou](vapeur-et-echappement/tuyauterie-du-cou.md) |
| [Bras](bras/README.md) | [épaule](bras/epaule.md), [coude](bras/coude.md), [poignet](bras/poignet.md), [pistons](bras/pistons-et-tiges.md), [flexibles](bras/flexibles-et-conduites.md), [bras gauche de série III](bras/bras-gauche-serie-iii.md) |
| [Main](main/README.md) | [doigts](main/doigts-et-phalanges.md), [câbles et tambours](main/cables-et-tambours.md), [paume](main/paume-et-chassis.md), [capteurs de toucher](main/capteurs-de-toucher.md) |
| [Jambe](jambe/README.md) | [hanche](jambe/hanche.md), [genou](jambe/genou.md), [cheville et pied](jambe/cheville-et-pied.md), [suspension](jambe/suspension-et-recuperation.md), [cycle de marche](jambe/cycle-de-marche.md) |
| [Capotage](capotage/README.md) | tôles démontables, aucune fiche P3 pour l'instant |
| [Tête](tete/README.md) | [œil](tete/oeil-optique.md), [mâchoire](tete/machoire.md), [couronne et chemise d'eau](tete/couronne-et-chemise-d-eau.md), [oreille et hublot](tete/oreille-et-hublot.md), [calotte](tete/calotte-et-plaques.md), [demi-visage gauche](tete/demi-visage-gauche.md) |
| [Régulateur](regulateur/README.md) | [échappement et balancier](regulateur/echappement-et-balancier.md), [train de rouage](regulateur/train-de-rouage.md), [barillet](regulateur/barillet-et-remontage.md), [cames](regulateur/cahier-de-cames.md), [relais](regulateur/relais-et-commande.md), [mémoire](regulateur/memoire-et-double-esprit.md) |
| [Couture des deux moitiés](couture-des-deux-moities/README.md) | [flasques et boulonnerie](couture-des-deux-moities/flasques-et-boulonnerie.md), [adaptateurs](couture-des-deux-moities/adaptateurs-d-energie.md), [désaccords](couture-des-deux-moities/desaccords-mecaniques.md), [cicatrices](couture-des-deux-moities/cicatrices-et-reprises.md) |
| [Entretien et pannes](entretien-et-pannes/README.md) | [graissage](entretien-et-pannes/plan-de-graissage.md), [trousse](entretien-et-pannes/trousse-de-l-ouvre.md), [pannes](entretien-et-pannes/catalogue-des-pannes.md), [usure](entretien-et-pannes/usure-visible.md) |

L'audit de la première version 3D est à part : [écarts de la V1](ecarts-v1.md).

## Cinq choses à retenir

1. **La force est brève.** La pleine puissance dure 77 s, de 16 à 9 bar ; à mi-force, 160 s (K-E06). Se reposer ne rend pas la pression. Sous 4 bar ses membres s'arrêtent (K-E02).
2. **L'esprit boit ce que le corps condense.** La réserve de tête tient 8 h (K-T04) pour une journée de 12 h. Sans travail, pas d'eau nouvelle, et la tête chauffe vers 60 °C (K-T01).
3. **Trois réserves, trois manques.** Sans vapeur, les membres lâchent et l'esprit continue. Sans batterie, les gestes cessent et le balancier bat encore. Sans ressort, il meurt.
4. **La couture se voit et s'entend.** Vingt-deux vis joignent deux normes de perçage qui ne tombent face à face que tous les 90 mm. Le bras ancien n'a aucune huile : un moteur à dents lui envoie un arbre tournant.
5. **On ne se soigne pas seul.** Sur 41 points de graissage, 28 exigent un voisin. La main droite n'atteint ni son bras ni son dos.
