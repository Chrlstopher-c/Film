# VIE : Vie quotidienne (P1)

Code de domaine : `VIE`. Canon : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [lexique](../00-canon/04-lexique.md), [règles de fer](../00-canon/09-regles-de-fer.md).

## Rôle du domaine

Ce domaine dit comment un Ouvré traverse vingt-quatre heures, où il loge, ce qu'il avale, avec qui il veille et ce qu'il fait quand personne ne paie. Il sert au film et au jeu à donner des gestes : une clé dans un dos, une goutte sur une plaque, un jeton à une tringle. Sa cause est double. Physique : un corps perd de la chaleur, de l'huile et du ressort, qu'il travaille ou non. Comptable : la journée inscrite à 14 th ne couvre pas la vapeur, la caisse et les intérêts (K-A07). Ce qui reste vient des voisins, et aucun Huissier ne peut saisir un tour de clé.

## Vue d'ensemble

```mermaid
flowchart TD
  C["Un corps : chaleur, huile, ressort, eau de tête"] --> J["Une journée : douze heures dues, douze heures à tenir"]
  J --> L["Logis : des watts retenus par nuit"]
  J --> R["Repas : huile et granulés"]
  J --> V["Veille : une caisse épargnée"]
  V --> A["Arrêt volontaire : la clé qu'on ne tourne plus"]
  L --> B["Voisins et couples : dos à dos et promesses de clé"]
  B --> F["Fratries de moule : pièces compatibles"]
  F --> O["Vieillesse : jeux ouverts et godets"]
  J --> S["Loisirs : le temps mort rempli"]
```

## Fiches

| Code | Fiche | Contenu |
|---|---|---|
| VIE-JOUR | [Une journée ordinaire](une-journee-ordinaire.md) | La journée d'une émailleuse, heure par heure, et son solde |
| VIE-LOGIS | [Logis et voisinage](logis-et-voisinage.md) | Alcôves à deux quarts, chambrées, Veines, règles de palier |
| VIE-REPAS | [Huiles, charbons et repas](huiles-charbons-et-repas.md) | Ce qu'on boit et mange, et pourquoi |
| VIE-REPOS | [Repos et arrêt volontaire](repos-et-arret-volontaire.md) | La veille, la garde, la tôle des trois demandes |
| VIE-LIEN | [Amitié et couples](amitie-et-couples.md) | Promesses de clé, dos à dos, vis échangée |
| VIE-FRAT | [Lignées et fratries de moule](lignees-et-fratries-de-moule.md) | Le moule comme parenté, tiroirs de pièces |
| VIE-VIEIL | [Vieillesse](vieillesse.md) | L'usure, le rhabillage, le terme signé |
| VIE-LOIS | [Loisirs du jour chômé](loisirs-du-jour-chome.md) | Jour Sans Bruit et temps mort des endettés |

## Les chiffres à retenir (calculs locaux sauf constante citée)

| Sujet | Valeur |
|---|---|
| Solde d'une journée travaillée | −1,6 th (K-A07) |
| Nuit de 12 h dehors à −9 °C | 3,7 charges de vapeur ; en alcôve couverte, environ 1 |
| Alcôve aux Presses | 2 th la nuit (K-A09), souvent partagée entre deux quarts |
| Veille de 8 h | 1,2 caisse épargnée, 2,4 th |
| Dos à dos | près d'un therme par nuit et par personne |
| Repas | environ 0,05 th par jour |
| Vieux corps à 175 W de perte | le livret monte de 3,4 th par jour au lieu de 1,6 |

## Fils communs

Trois personnages traversent les fiches : Clémence, émailleuse de l'Allume ; Ursin, porteur, son voisin ; Zélie, chauffeuse de la Couve, qui partage son alcôve. Perpétue, dite Cinq-Godets, porte la vieillesse et la fratrie.

## Voisins

[Travail et guildes](../travail/README.md) pour les douze heures ; [soins](../soins/README.md) pour les pannes du corps ; [croyances](../croyances/README.md) pour les rites ; [arts et spectacles](../arts-et-spectacles/README.md) pour les jeux organisés ; [savoirs](../savoirs/README.md) pour les écoles.

## Sujets à approfondir (P3, P4)

- La tôle de quart d'une alcôve, neuf ans de traits, et ce que chaque signe veut dire.
- Le panier à granulés : grille, trappe, lecture du bloc noir.
- La couverture de laine de laitier : coupe, rivets, réparation, prix.
- La règle des trois demandes : témoins, garde, recours.
- Le registre des moules de la Fonderie et les fratries qu'il ignore.
- La mouture du charbon à manger et son commerce.
- Les heures de la Verrière : service domestique et jour des affranchis.
