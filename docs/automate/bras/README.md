# AUT-BRAS : Les deux bras

## Rôle
Les bras sont les outils de travail du 0417, et les deux moitiés y parlent deux langues mécaniques. Le droit (14 kg, série VII, an 81) pousse à l'huile et affine à l'électricité. Le gauche (17 kg, série III, an 52) tire avec des chaînes, des câbles et des poids, un geste après l'autre (K-C02, K-C03).

## Schéma de fonctionnement
```mermaid
flowchart LR
    M["Multiplicateur<br/>huile 80 bar"] --> N["Nourrice à tiroirs"]
    N --> E["Épaule droite<br/>azimut, levée, torsion"]
    N --> C["Coude droit<br/>vérin et verrou"]
    B["Batterie 24 V"] --> P["Poignet droit<br/>différentiel à 2 moteurs"]
    C -- "pilote le crabot" --> P
    P --> H["Main droite"]
    A["Adaptateur de couture<br/>arbre carré"] --> X["Boîte à crabots"]
    X --> G1["Épaule gauche<br/>roue et chaîne"]
    X --> G2["Coude gauche<br/>chaîne et contrepoids"]
    X --> G3["Poignet et pince<br/>vis sans fin et câble"]
    R["Régulateur et relais"] --> N
    R --> X
    R --> P
```

## Interfaces
| Sens | Ce qui circule ou s'attache | Vers |
|---|---|---|
| Entrée | Huile 80 bar, retour à la bâche | [Multiplicateur](../energie-embarquee/multiplicateur-hydraulique.md) |
| Entrée | 24 V, moteurs du poignet droit | [Batterie](../energie-embarquee/batterie-nickel-fer.md) |
| Entrée | Arbre carré de 16, 60 N·m, 60 tr/min, bras gauche | [Adaptateurs d'énergie](../couture-des-deux-moities/adaptateurs-d-energie.md) |
| Entrée | Ordres aux quatre tiroirs, à la boîte et aux moteurs | [Relais et commande](../regulateur/relais-et-commande.md) |
| Appui | Ancrage de l'épaule droite | [Ceinture scapulaire](../ossature/epaule-ceinture-scapulaire.md) |
| Sortie | Flasque 40 × 40 et passage de câble | [Paume](../main/paume-et-chassis.md) |
| Sortie | Graissage et contrôles de poste | [Plan de graissage](../entretien-et-pannes/plan-de-graissage.md) |

## Assemblages
| Fiche | Code | Contenu | Pièces P4 |
|---|---|---|---|
| [Épaule](epaule.md) | AUT-BRAS-EPAULE | Rotor à palette, couronne module 2, vérin de levée, crémaillère | 8 |
| [Coude](coude.md) | AUT-BRAS-COUDE | Vérin, manivelle, verrou à coin | 7 |
| [Poignet](poignet.md) | AUT-BRAS-POIGNET | Différentiel conique, moteurs, crabot de charge | 7 |
| [Pistons et tiges](pistons-et-tiges.md) | AUT-BRAS-PISTONS | Pistons, segments, tiges, presse-étoupes, rotules | 7 |
| [Flexibles et conduites](flexibles-et-conduites.md) | AUT-BRAS-CONDUITES | Nourrice, tubes, raccords, soupape, manomètre | 7 |
| [Bras gauche série III](bras-gauche-serie-iii.md) | AUT-BRAS-GAUCHE | Boîte, chaînes, limaçon, pince à trois mors | 8 |

## Deux bras, deux capacités

| | Droit | Gauche |
|---|---|---|
| Coude à 90° | 100 kg (K-H05) | 41 kg |
| Flexion complète | 1 s (K-H06) | 1 s, seule |
| Levée | 0° à 110° en 2,45 s | 0° à 100° en 1,1 s |
| Poignet | flexion et rotation, 8 et 4,7 N·m | rotation sans limite, 40 N·m |
| Prise | cinq doigts, 140 N au pincement (K-H08) | trois mors, 36 kg, tient à froid |
| Sans pression ni courant | coude verrouillé, levée retenue par clapet | rochets, vis irréversible |

Masses du bras droit (local) : épaule 5,0 ; humérus et vérin de coude 3,0 ; avant-bras, cassette de main comprise, 3,1 ; poignet 1,6 ; main 1,3. Masses du gauche (local) : ossature et capotage 5,8 ; roues, chaînes et boîte 3,6 ; poignet et pince 2,6 ; contrepoids 5.

À deux mains, la charge est posée dans la pince puis accompagnée par la droite : le gauche donne l'appui, le droit la force. Le tronc penche à droite sous l'effort, à gauche au repos, du côté le plus lourd.

## Ce que l'on voit et entend à l'image
**À 10 m**, une silhouette asymétrique : à droite, une épaule de laiton compacte avec un ergot qui jaillit derrière le coude plié ; à gauche, une grande roue à rayons au-dessus de l'épaule et un poids qui monte et descend dans le dos. **À 1 m**, tiges claires, manomètre qui bat, chaînes, cliquets, rivets. **À 10 cm**, strie de tige, plombs refaits, auréole d'huile à l'épaule droite, rouille sur les plaques de chaîne à gauche (R-V03).

Sons : à droite, le cliquetis des tiroirs avant le geste, le souffle d'huile, les deux bourdons du poignet, le crachement de soupape sur les arrêts brusques. À gauche, clonk, tic tic tic, raclement du poids, claquement de pince. On doit reconnaître quel bras travaille sans le voir (voir la [signature sonore](../../image-et-son/son-et-mouvement/signature-sonore-du-0417.md)).

Jeu : le droit part en coup de fouet puis ralentit ; le gauche va à vitesse constante et s'arrête entre deux gestes. Quand le gauche agit sans que la boîte ait été commandée par le côté droit, le spectateur comprend que l'ancien esprit est aux commandes.

## Règles et constantes appliquées
- R-M01 et R-M08 : source, transmission, rejet et entretien décrits pour chaque assemblage ; vannes, goupilles, maillons d'attache.
- R-M02 et R-M03 : chaque roue transmet un couple ; entraxes calculés ; aucun triangle bloqué.
- R-M04 : le contrepoids déplace l'effort et n'en crée pas.
- R-M05, R-M06, R-M07 : huile aux membres, électricité pour le poignet, relais et cames pour les ordres.
- R-M09 et R-M10 : défaillances visibles et audibles ; soupape, manomètre et purge sur le circuit d'huile.
- R-B05 : les bras sont un canal d'expression (rythme, soupape, coude qui trahit la peur).
- R-S02 : numéro de série et mention de propriété sur chaque capot.
- Constantes : K-C02, K-C03, K-H01 à K-H09, K-M01 à K-M07, K-E05, K-E10, K-E11, K-V04.
