# VIL-INT : Intérieurs

## Rôle
Cinq pièces où la ville se passe à couvert : un logis, un atelier interdit, un bureau de saisie, une halle de naissance, une buvette. Chacune répond à un besoin de machine (garder sa chaleur, changer une pièce, payer, être coulé, boire) et sa forme vient de là. Aucune n'a de lit, de table à manger ni de fenêtre à regarder : un corps qui ne dort pas et ne s'assied qu'à demi demande autre chose. Le [quartier des Trois-Marteaux](../quartier-des-trois-marteaux.md) y ajoute treize lieux et grandes machines, listés plus bas.

## Ce qui remplace le mobilier d'un logis

| Besoin | Cause | Objet |
|---|---|---|
| Dos au chaud | la cuve perd 140 à 188 W selon le froid (K-E08) | dosseret à vapeur |
| Poids ôté des vérins | 145 kg pour le 0417 (K-C01) | banc d'appui et crochets d'épaules |
| Huile rattrapée | les joints fuient | tôle égouttoir et burette |
| Buée évacuée | chemise de tête évaporative (K-T02) | chatière haute |
| Ressort remonté | 30 h de marche (K-E13) | fente de clé vers le voisin |
| Voir son propre dos | on ne se tourne pas la tête à 180° | miroir à queue |

## Schéma de fonctionnement

```mermaid
flowchart LR
    VAP["Veines et capillaires : vapeur"] --> ALC["Alcôve du 0417"]
    VAP --> TAV["Aux Sept Cheminées"]
    VAP -->|"collier de prise"| ATEL["Cabine des Souffleurs"]
    ELEC["Réseau 110 V"] --> ETUD["Étude des huissiers"]
    VAP --> COUL["Rotonde de coulée"]
    ETUD -->|"saisie"| ALC
    ETUD -->|"corps saisis, via la refonte"| COUL
    COUL -->|"matricules neufs"| ETUD
    ATEL -->|"greffe sans poinçon"| TAV
    TAV -->|"ardoises et rumeurs"| ATEL
    ALC -->|"quart fini"| TAV
```

## Interfaces

| Entre | Depuis ou vers |
|---|---|
| Vapeur de chauffage et de prise | [veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md), [comptage](../../energie/reseau-vapeur/comptage.md), [vannes](../../energie/reseau-vapeur/vannes.md) |
| Courant de district | [câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Saisies, mandats, livrets | [huissier de chaleur](../../bestiaire/ordre-et-police/huissier-de-chaleur.md), [livret](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Coulée | [matrice](../../bestiaire/machines-de-la-coulee/matrice-de-coulee.md), [coulée et dette](../../societe/fonderie/coulee-et-dette-de-naissance.md) |
| Greffes | [Souffleurs](../../societe/factions/souffleurs.md), [greffeuse](../../societe/personnages/la-greffeuse.md) |
| Strates | [Galeries](../strates/galeries.md), [Étage de Cendre](../strates/etage-de-cendre.md), [Presses](../strates/presses.md) |

## Assemblages P3

| Code | Lieu | Strate | Idée de forme | Fiche |
|---|---|---|---|---|
| VIL-INT-ALC | Alcôve du 0417 | Presses | une niche où l'on se tient debout, dos au serpentin | [alcôve](alcove-du-0417.md) |
| VIL-INT-ATEL | Cabine des Souffleurs | Galeries | une salle qui tourne pour cacher sa porte | [atelier](atelier-clandestin-des-souffleurs.md) |
| VIL-INT-ETUD | Étude des huissiers | Presses | on chauffe les registres, pas les débiteurs | [bureau](bureau-de-l-huissier.md) |
| VIL-INT-COUL | Rotonde de coulée | Presses | une horloge de fosses autour d'une cheminée | [salle de coulée](salle-de-coulee.md) |
| VIL-INT-TAV | Aux Sept Cheminées | Étage de Cendre | une salle chauffée par ses clients | [taverne](taverne-a-huile.md) |

## Lieux du quartier

| Code | Lieu | Ce qu'on y fait | Fiche |
|---|---|---|---|
| VIL-INT-HALLE | Halle au Seau | acheter houille, huile et pièces sous toit | [halle](halle-au-seau.md) |
| VIL-INT-COURS | Tableau des cours | lire un prix tiré par le poids des réserves | [tableau](tableau-des-cours.md) |
| VIL-INT-BASC | Bascule publique | peser un convoi ou un corps | [bascule](bascule-publique.md) |
| VIL-INT-GAGE | Comptoir des gages | prêter des jetons contre un membre | [comptoir](comptoir-des-gages.md) |
| VIL-INT-PRESSE | Presse à paquets | serrer le rebut du quai | [presse](presse-a-paquets.md) |
| VIL-INT-LOGE | Loge des Bras | cisailler, voter à coups de poutre | [loge](loge-des-bras.md) |
| VIL-INT-MODEL | Modelerie du Premier Moule | tracer des modèles, mesurer des lignées | [modelerie](modelerie-du-premier-moule.md) |
| VIL-INT-AGEN | Agence des Matricules | classer un casier, déposer un pochoir | [agence](agence-des-matricules.md) |
| VIL-INT-FOSSE | Fosse aux numéros | choisir qui travaille | [fosse](fosse-aux-numeros.md) |
| VIL-INT-TIEDE | Tour tiède | refroidir l'eau des bains, abriter des insolvables | [tour](tour-tiede.md) |
| VIL-INT-SOUFL | Soufflerie de laitier | filer la laine des conduites, cacher une prise | [soufflerie](soufflerie-de-laitier.md) |
| VIL-INT-HAIE | Poste de la Haie | loger le peloton, compter les entrées | [poste](poste-de-la-haie.md) |
| VIL-INT-GRIL | Maison de la grille | voter à la bille | [maison](maison-de-la-grille.md) |

## Ce que l'on voit et entend à l'image
- Cinq lumières distinctes (R-V02) : points orange à travers des cartes percées ; une seule lampe promenée par des miroirs ; un blanc froid au-dessus d'un guichet ; l'orange du laiton versé ; une plaque rougie sous une goutte.
- Cinq fonds sonores : un auget qui bascule au quart d'heure ; une couronne dentée qu'on tourne à la manivelle ; des jetons qui tombent d'un tube ; quatre creusets et un coup de cloche toutes les douze minutes ; des burettes qui s'entrechoquent.
- Chaque lieu a sa zone de repos (R-D05) : la brique nue de l'alcôve, le puits noir autour de la cabine, le banc vide de l'Étude, la fosse éteinte, le fond de la buvette.

## Règles et constantes appliquées
R-B01, R-B02, R-M01, R-M02, R-M05, R-M08, R-M09, R-M10, R-D01 à R-D06, R-S01 à R-S05, R-V02, R-V04, R-F01, R-F03, R-F11 ; K-E01 à K-E03, K-E08, K-E13, K-E14, K-T01, K-T02, K-T04, K-C01, K-C04, K-M01 à K-M06, K-N06, K-N07, K-P03 à K-P05, K-A01, K-A07, K-A09, K-V02, K-V04.
