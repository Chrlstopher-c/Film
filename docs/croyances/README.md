# CRO : Croyances et mythes

Domaine P1. Code `CRO`. Canon : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [règles de fer](../00-canon/09-regles-de-fer.md).

## Rôle du domaine

Une machine sait trois choses qui la troublent. Son cahier de cames peut être effacé à la meule. Son métal ressert sous un autre numéro. La chaleur qui la fait penser lui est vendue au kilo. Les croyances répondent à la question que ces trois faits posent : quand un Ouvré s'arrête (K-E13), qu'est-ce qui est perdu, et à qui le devait-on ? Aucune ne sait d'où vient le premier corps, et ce domaine ne le dira pas : les Temps Froids restent sans explication ([histoire](../histoire/temps-froids-et-moules-anciens.md)).

Le domaine fournit aux autres des gestes qu'on voit dans la rue, des jours qui changent les horaires, des disputes autour d'un corps arrêté et des clients pour des objets à vil prix : empreintes de fer-blanc, verres noircis, carottes de coulée.

La cause est donc comptable autant que physique. Un culte qui sauve une pièce, une eau ou un tour sauve quelque chose que la compagnie croyait tenir : chaque rite a un perdant, et le plus souvent un Huissier devant la porte.

## Vue d'ensemble

```mermaid
flowchart TD
  Q["Un corps s'arrête : qu'est-ce qui reste ?"]
  Q --> M["Premier Moule : la forme du métal"]
  Q --> C["Chaudière : l'eau et la chaleur rendues"]
  Q --> R["Ressorts : les tours donnés aux autres"]
  Q --> F["Foyer mourant : rien, car tout refroidit"]
  M -->|"veut garder la carotte"| X["La Fonderie réclame tout le métal (R-S02)"]
  C -->|"répare les fuites gratis"| X
  R -->|"échange des tours insaisissables"| X
  F -->|"crie une date"| X
```

## Ce que chacune réclame au mort

| Croyance | Ce qu'elle veut sauver | Geste à la mort | Qui elle gêne | Fidèles (local) |
|---|---|---|---|---|
| [Culte du Premier Moule](culte-du-premier-moule.md) | la forme transmise | garder un talon de métal | la Fonderie, propriétaire du métal | 40 000 à Hautfourneau, plus dans la Casse |
| [Dévots de la Chaudière](devots-de-la-chaudiere.md) | l'eau qui a porté la chaleur | vider la cuve dans le retour | les Huissiers, pressés d'emporter | 150 000 |
| [Foi des Ressorts](foi-des-ressorts.md) | les tours rendus aux autres | desserrer ou remonter, sur consentement | la compagnie, qui veut tout facturer | 35 000, et la plupart des Cantons |
| [Prophètes du Foyer mourant](prophetes-du-foyer-mourant.md) | rien | ne rien garder | les banquiers, les prêteurs, le Compte | 600 crieurs, des milliers de curieux |

Les chiffres se recoupent : un chauffeur peut tâter la conduite au matin et garder une carotte dans sa sangle. La Fonderie n'en reconnaît aucune. Ses Conditions ne parlent que de matériel.

## Fiches

| Code | Fiche | Contenu |
|---|---|---|
| CRO-MOULE | [Culte du Premier Moule](culte-du-premier-moule.md) | lignées, retrait du métal, plaques, talons |
| CRO-CHAUD | [Dévots de la Chaudière](devots-de-la-chaudiere.md) | retour d'eau, fuites, Premier Ballon |
| CRO-RESSORT | [Foi des Ressorts](foi-des-ressorts.md) | tours donnés, Lenteur, consentement |
| CRO-FOYER | [Prophètes du Foyer mourant](prophetes-du-foyer-mourant.md) | suie sur l'étoile, dates manquées, yeux brûlés |
| CRO-MORT | [Rites de mort](rites-de-mort.md) | veillée de trente heures, empreinte, refonte |
| CRO-FETE | [Fêtes du calendrier](fetes-du-calendrier.md) | jours d'une année de 400 jours |
| CRO-SUPER | [Superstitions et hérésies](superstitions-et-heresies.md) | ce qu'on évite, ce que la loi poursuit |

## Vrai, faux, réservé

Chaque fiche dit à côté d'une croyance ce que la physique ou le registre permet d'affirmer (R-F10). Trois questions restent en **réponse réservée**, à reporter au registre quand il existera : l'origine du premier corps ; la nature des lueurs de Creuset ([mystères](../mysteres/les-lueurs-de-creuset.md)) ; ce que sont, pour celui qui les porte, les souvenirs d'un cahier mal effacé.

## Voisins

[Histoire](../histoire/README.md), [cosmos](../cosmos/README.md), [soins](../soins/README.md), [savoirs](../savoirs/README.md), [vie quotidienne](../vie-quotidienne/README.md), [mystères](../mysteres/README.md).

## Sujets à approfondir (P3, P4)

- La chapelle des Galeries du Premier Moule : plan, râtelier de talons, plaques usées.
- La salle d'Écoute des Purgeurs et son râtelier de clés de purge.
- Le registre des tours d'une rue de Clairance, page par page.
- Les vers chiffrés des crieurs du Foyer et le tableau de leurs dates manquées.
- L'empreinte de front : presse à main, feuille, fil, tarif.
- La Veillée sans fin des Cendres comme mission de jeu.
- Les cultes des six autres puissances : colosses impériaux, marées de la Ligue, orage voltarien, miroirs polaires.
- Le Resserrage, plan de foule pour le jeu.
