# AUT-TETE · Tête : deux demi-visages

## Rôle

La tête du 0417 loge son régulateur, voit, entend, parle et se refroidit, dans 9,0 kg (K-C02) coupés par la couture boulonnée (K-C03). La moitié droite, laiton de série VII, identifie : elle voit des formes et entend des notes. La moitié gauche, fer noir de série III, surveille et protège : elle perçoit le mouvement, aspire l'air et se présente la première au foyer.

## Schéma de fonctionnement

```mermaid
flowchart LR
  G["Grille de foyer (joue gauche)"] -->|"air"| S["Soufflet de voix"]
  S --> C{"Mâchoire : clapet de tirage"}
  C -->|"ouverte : anches"| V["Voix"]
  C -->|"fermée : air forcé"| W["Chemise de porcelaine"]
  R["Réservoir 0,5 L"] -->|"pointeau thermostatique"| W
  W -->|"vapeur"| K["Couronne : 5 échappements"]
  OD["Œil droit 19 × 19"] --> REG["Régulateur derrière le hublot"]
  OG["Œil gauche à volet"] --> REG
  P["Peigne d'écoute, 16 lamelles"] --> REG
  W -->|"tient sous 60 °C"| REG
```

L'invention qui tient l'ensemble : parler et se refroidir se disputent le même soufflet. Un 0417 qui parle chauffe. Un 0417 au travail devant la Chaudière-mère serre la mâchoire, et sa couronne fume.

## Interfaces

| Sens | Ce qui passe | Vers quel sous-système |
|---|---|---|
| Entrée | Eau de chemise, huile de nuque, câbles 24 V, câbles sous gaine | [Tuyauterie du cou](../vapeur-et-echappement/tuyauterie-du-cou.md) |
| Sortie | Trop-plein de la réserve de tête | [Condenseur](../vapeur-et-echappement/condenseur-et-retour-d-eau.md) |
| Entrée | Courant de la batterie (lampes, moteurs, contacts) | [Batterie nickel-fer](../energie-embarquee/batterie-nickel-fer.md) |
| Entrée et sortie | Tic de l'ancre, impulsions des lamelles et des gabarits | [Relais et commande](../regulateur/relais-et-commande.md) |
| Sortie | Note ancienne vers les cames non effacées | [Mémoire et double esprit](../regulateur/memoire-et-double-esprit.md) |
| Appui | 9,0 kg portés par la nuque | [Bassin et colonne](../ossature/bassin-et-colonne.md) |
| Couture | Joint fer et laiton, dilatation | [Flasques et boulonnerie](../couture-des-deux-moities/flasques-et-boulonnerie.md) |

## Assemblages P3

| Code | Assemblage | Fiche |
|---|---|---|
| AUT-TETE-OEIL | Œil optique droit, bascule de longue-vue, gabarits de vue | [oeil-optique.md](oeil-optique.md) |
| AUT-TETE-MACH | Mâchoire, soufflet et anches | [machoire.md](machoire.md) |
| AUT-TETE-COUR | Couronne et chemise d'eau | [couronne-et-chemise-d-eau.md](couronne-et-chemise-d-eau.md) |
| AUT-TETE-OREH | Cor enroulé, peigne d'écoute et hublot | [oreille-et-hublot.md](oreille-et-hublot.md) |
| AUT-TETE-CALO | Calotte, plaques et couture de tête | [calotte-et-plaques.md](calotte-et-plaques.md) |
| AUT-TETE-GAUC | Demi-visage gauche de série III | [demi-visage-gauche.md](demi-visage-gauche.md) |

### Budget de masse (local, total K-C02)

| Poste | kg |
|---|---|
| Calotte, arceaux, couture | 2,7 |
| Régulateur ([échappement](../regulateur/echappement-et-balancier.md), barillet, cames) | 1,6 |
| Couronne, chemise, réserve pleine | 1,6 |
| Mâchoire et voix | 1,4 |
| Œil droit et gabarits | 0,8 |
| Demi-visage gauche | 0,6 |
| Cor, peigne, hublot | 0,3 |
| **Total** | **9,0** |

## Ce que l'on voit et entend

La tête n'a aucun trait mobile de visage. Elle s'exprime par cinq canaux (R-B05) :

| Canal | Peur | Joie | Fatigue |
|---|---|---|---|
| Diaphragme droit | Grand ouvert, longue-vue qui claque | Battements brefs | Reste fermé à moitié |
| Volet gauche | Fermé sec | Grand levé | Retombe par à-coups |
| Couronne | Cinq jets | Bouffées en rythme avec la voix | Filet par une seule tulipe |
| Mâchoire | Serrée, soufflet emballé | Claque en mesure | Pend, clapet entrouvert |
| Timbre | Aigu, haché | Deux notes tenues | Bourdon nasal |

On entend le tic à 2,5 Hz (K-C05), le cliquet du tambour de vue cinq fois par seconde, le soufflet, et le « tac » de la couture quand le métal se refroidit.

## Règles et constantes appliquées

- K-C02, K-C03, K-C04, K-C05 : masse, deux moitiés, yeux, hublot.
- K-T01 à K-T04 : 60 °C, évaporation de 60 g/h, cinq échappements, 0,5 L.
- K-E10, K-E11 : 24 V ; les lampes et moteurs de tête sont pris sur les 57 W moyens du corps.
- R-M01, R-M06, R-M07, R-M09, R-M10 ; R-B01, R-B02, R-B05, R-B07 ; R-V03, R-V04.
