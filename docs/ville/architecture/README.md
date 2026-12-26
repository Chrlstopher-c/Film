# VIL-ARCHI : Architecture et kit de construction modulaire

## Rôle

Le kit bâtit les rues de Hautfourneau avec un nombre réduit de pièces boulonnées, que l'on démonte pour les refondre, les déplacer ou les réparer (R-M08). Il répond à trois contraintes physiques : garder la chaleur par −9 °C (K-V04), porter des corps de 60 à 400 kg (K-B02) et des rouleurs de plusieurs tonnes, laisser voir et atteindre chaque conduite. Il sert à la fois la fiction, l'[atelier Blender](../../production/pipeline/generateurs-parametriques.md) et le jeu.

## Schéma de fonctionnement

```mermaid
flowchart TD
    VAP["Capillaire 4 bar et Veine 10 bar"] --> COR["Corniche porte-conduites"]
    ELEC["Courant continu 110 V"] --> COR
    COR --> MOD["Modules de façade calorifugés"]
    STRU["Poteaux, poutres, passerelles"] --> MOD
    MOD --> PORTES["Portes de 5 tailles"]
    TOIT["Toits qui gardent la neige"] --> MOD
    COR -->|"condensats"| POT["Poteaux creux, descentes tièdes"]
    TOIT -->|"eau de fonte"| POT
    POT --> RET["Retour vers l'eau de chaudière"]
    SIGN["Signalétique"] --> MOD
    MOB["Mobilier de rue"] --> COR
```

## Règles du kit

### La trame

Une unité de 30 cm, égale au pas de deux rangées de rivets : 30 mm pour le Ø 10, 60 mm pour le Ø 20 (K-M06). Toute cote de module en est un multiple.

| Grandeur | Cote |
|---|---|
| Travée courante | 240 cm (demi-travée 120, double 480) |
| Niveau | 360 cm, dont 320 libres sous poutre |
| Épaisseur de façade | 30 cm, gaine et parements compris |
| Porte | 5 classes, P1 à P5 ([façades](facades-modulaires.md)) |

### Origine et accroches

L'origine d'un module est au milieu de sa face extérieure, au sol (z = 0), l'avant vers −Y. Un module de largeur l se chaîne à x = ±l/2. Les conduites entrent et sortent toujours aux mêmes cotes : deux modules posés bout à bout se raccordent sans retouche.

| Accroche (genre) | Position (x, y, z en cm) | Sert à |
|---|---|---|
| raccord vapeur | ±l/2, −12, 320 | Capillaire Ø 40, collier tous les 120 |
| raccord courant | ±l/2, −8, 345 | câble 110 V sur isolateurs de porcelaine |
| gaine verticale | +l/2−15, −10, 0 et 360 | descente de poste, tube à cartouches, montée de gaz |
| descente condensats | −l/2, 0, 0 et 360 | poteau creux entre deux modules |
| porte | axe de la baie, sol | classe, largeur, hauteur : le jeu trie les corps |
| panneau | face avant | texte lu dans les données, jamais peint dans une texture |
| file, assise, poignee, chemin, interaction | selon le module | habitants et joueur |

### Variantes

Chaque module s'écrit avec quatre paramètres : **S** (structure : brique, fonte, tôle), **U** (usure de 0 à 1), **R** (liste de réparations : pièce rapportée, rivet remplacé par vis carrée, tôle d'une autre teinte), **N** (numéro de série). Deux voisins diffèrent par au moins trois de ces choses (R-A22).

| Strate (K-V02) | Matières dominantes | Signe propre |
|---|---|---|
| [Galeries](../strates/galeries.md) | brique, fonte | voûtes, suintements, pas de toit |
| [Étage de Cendre](../strates/etage-de-cendre.md) | tôle rapiécée, fonte | cendre sur les bords, portes souvent remplacées |
| [Presses](../strates/presses.md) | brique, poteaux de fer | rails de Bras sous les planchers |
| [Arcades](../strates/arcades.md) | pierre, brique vernissée, verre | passages couverts, doubles portes |
| [Verrière](../strates/verriere.md) | verre, laiton poli, porcelaine | seuils amortis, aucun choc |

Fichiers : `production/pieces/architecture/<nom>/`, noms sans accent (`porte_p3`, `mur_plein`, `passerelle_480`).

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entrée | Vapeur à 4 et 10 bar (K-N06) | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Entrée | Courant continu 110 V (K-N07) | [Câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Sortie | Condensats | [Eau et adoucissement](../../energie/charbon-eau-cendres/eau-et-adoucissement.md) |
| Sortie | Conduits de fumée | [Ramoneur annelé](../../bestiaire/rampants/ramoneur-annele.md) |
| Sortie | Façades qui sont des habitants | [Portes et concierges](../../bestiaire/fixes/portes-et-concierges.md) |
| Sortie | Raccord des bornes | [Façade et borne](../../energie/poste-de-recharge/facade-et-borne.md) |
| Sortie | Îlots déboulonnables | [Colosse porteur de quartier](../../bestiaire/colosses-de-chantier/colosse-porteur-de-quartier.md) |
| Entrée | Profilés et rivets refondus | [Fosse aux ferrailles](../chantiers/fosse-aux-ferrailles.md) |

## Assemblages (P3)

| Code | Assemblage | Idée de forme | Fiche |
|---|---|---|---|
| VIL-ARCHI-STRU | Structures et passerelles | Les poteaux sont des tuyaux d'eau tiède | [structures-et-passerelles.md](structures-et-passerelles.md) |
| VIL-ARCHI-FAC | Façades modulaires | La taille d'une porte est un prix de chaleur | [facades-modulaires.md](facades-modulaires.md) |
| VIL-ARCHI-TOIT | Toits et cheminées | Un bon toit reste blanc | [toits-et-cheminees.md](toits-et-cheminees.md) |
| VIL-ARCHI-SIGN | Signalétique et enseignes | La rue se lit à 28 m, ou sous les doigts | [signaletique-et-enseignes.md](signaletique-et-enseignes.md) |
| VIL-ARCHI-MOB | Mobilier urbain | Chaque objet de rue rend une minute à quelqu'un | [mobilier-urbain.md](mobilier-urbain.md) |

## Ce que l'on voit et entend

Une façade se lit en trois bandes : le soubassement épais à hauteur de choc, le mur calorifugé percé de portes inégales, la corniche chargée de conduites avec leurs colliers, leurs vannes et leurs purges. Au-dessus, des toits blancs et des mitres qui tournent. On entend les tôles de passerelle sonner plus grave sous les corps lourds, les portes à contrepoids retomber, les condensats descendre dans les poteaux. Un plan large montre au moins 12 mouvements (R-D03) : mitres, volets, moulinets, clapets, flotteurs, portes, aiguilles de peson.

## Règles et constantes appliquées

R-B01 à R-B08, R-M01 à R-M10, R-D01 à R-D06, R-S02, R-S04, R-V01, R-V03, R-V04. K-B02, K-B04, K-H01, K-M01 à K-M06, K-N06, K-N07, K-V02, K-V04, K-V05, K-E09, K-E13, K-E14, K-A01.
