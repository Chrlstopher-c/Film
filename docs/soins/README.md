# SOI : Soins et maladies (P1)

## Rôle du domaine

Le domaine **SOI** dit comment un Ouvré tombe en panne avec le temps, qui le répare, à quel prix, et ce qui se passe quand personne ne veut plus payer. Une « maladie » est ici un défaut physique qui a une cause : métal fatigué, deux métaux mouillés l'un contre l'autre, huile devenue vernis, grain de limaille, spiral aimanté. Le soin est d'abord un acte de comptable : depuis le [rachat de 38](../histoire/rachat-de-la-ville.md), chaque corps réparé est un bien de la Fonderie remis en service (R-S02), et chaque réparation s'inscrit au livret.

## Vue d'ensemble

```mermaid
flowchart TD
    C["Causes : chaleur, eau, limaille, charge répétée, courant"] --> P["Pannes d'un corps"]
    C --> E["Épidémies : une même source, beaucoup de corps"]
    P --> R["Troubles du régulateur"]
    PR["Prévention et remèdes de rue"] -->|"retardent ou aggravent"| P
    P --> D["Dispensaire : 0,5 th de tampon, 1 th le quart d'heure"]
    E --> D
    R --> D
    DEP["Dépendances : pièces faites à un régime anormal"] --> P
    D -->|"billet de journée"| T["Retour au travail"]
    D -->|"billet d'arrêt"| H["Hospices tièdes"]
    D -->|"billet au fer"| F["Refonte"]
    H -->|"gestes transmis, dernier tour"| F
```

## Fiches

| Code | Fiche | Contenu | Cause principale |
|---|---|---|---|
| SOI-MEC | [Mécaniciens et dispensaires](mecaniciens-et-dispensaires.md) | examen, barème, billet de dispensaire | la propriété des corps |
| SOI-ROU | [Rouille et corrosion](rouille-et-corrosion.md) | couple galvanique, laiton rose, fente des fours | l'eau et deux métaux |
| SOI-EPI | [Épidémies](epidemies.md) | vernis, bâche commune, tartre, gravure, coulée | une source partagée |
| SOI-REG | [Troubles du régulateur](troubles-du-regulateur.md) | chaleur, aimantation, spires collées, came en rond | un balancier à 60 °C près |
| SOI-DEP | [Dépendances](dependances.md) | surpression, ressort décroisé, huile claire, cylindres d'emprunt | l'adaptation des pièces |
| SOI-HOS | [Hospices et ateliers de fin](hospices-et-ateliers-de-fin.md) | chambres du retour, ronde de clé, dernier tour | un débiteur vivant compte à l'actif |
| SOI-PREV | [Prévention et remèdes populaires](prevention-et-remedes-populaires.md) | contrôle du 3, gestes de rue, fioles | 1,5 th la visite |

## Les quatre chiffres à retenir

| Sujet | Valeur |
|---|---|
| Une visite d'un quart d'heure sans pièce | 1,5 th (local), presque un jour de solde (−1,6 th, K-A07) |
| Seuil de dérèglement de l'esprit | 60 °C au régulateur (K-T01) |
| Articulation de fer laissée sans graisse | grippée en environ 250 jours (local) |
| Temps sans injection avant d'être déclaré mort | 40 jours (ordre de 92, local) |

## Liens avec les autres domaines

Les pannes pièce par pièce sont au [catalogue des pannes](../automate/entretien-et-pannes/catalogue-des-pannes.md), le graissage au [plan de graissage](../automate/entretien-et-pannes/plan-de-graissage.md). Les blessures de poste sont aux [accidents du travail](../travail/accidents-du-travail.md), les mutilés de guerre aux [vétérans](../guerre/veterans-et-mutiles.md). La mort, ses rites et le repos temporaire relèvent des [rites de mort](../croyances/rites-de-mort.md) et du [repos et arrêt volontaire](../vie-quotidienne/repos-et-arret-volontaire.md).

## Sujets à approfondir (P3, P4)

- L'établi de dispensaire, meuble par meuble, et l'ordre d'ouverture d'un torse.
- Le billet de dispensaire : poinçons, faux billets, trafic autour de la case « au fer ».
- L'atlas des corrosions par strate, des Galeries à la Verrière.
- La crise du Vernis de 90, jour par jour, et le plomb posé sur Maîtresse Cornue.
- La roue à désaimanter de Clairance et sa copie ratée des Galeries.
- L'Hospice du Retour comme lieu du jeu : plan, râteliers, tournées.
- La séance d'atelier de fin : graveuse, famille de moule, dernier cylindre.
- Les corps étrangers devant un dispensaire du Bassin : soufflets à eau, cloches monobloc, colonnes de porcelaine.
