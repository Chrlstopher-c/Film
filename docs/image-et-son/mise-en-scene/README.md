# ART-CAM : Caméra, densité et scènes clés

## Rôle
Ce sous-système décide d'où l'on regarde Hautfourneau, ce que le cadre doit contenir et dans quel ordre le film montre le monde. Aucun Ouvré ne tient la caméra : elle est virtuelle, mais elle obéit à une masse, une optique et un support qui pourraient exister dans la cité. Une image passe en rendu final après la grille de densité, jamais avant.

## Schéma de fonctionnement
```mermaid
flowchart LR
  REC["Séquences du récit"] --> SC["Scènes clés : grandeur qui bouge"]
  GR["Grammaire : focales, supports, raccords"] --> SC
  GR --> OUV["Ouverture de 90 s"]
  SC --> PREV["Aperçu de moins de 60 s"]
  OUV --> PREV
  PREV --> GRIL["Grille de densité"]
  GRIL -->|"un critère manque"| PREV
  GRIL -->|"tout passe"| FIN["Rendu final en tâche de fond"]
```

## Interfaces

| Sens | Ce qui passe | Depuis ou vers |
|---|---|---|
| Entrée | 48 séquences, objets qui portent l'action | [Trois actes](../../recits/les-trois-actes-en-sequences.md), [objets et motifs](../../recits/objets-et-motifs.md) |
| Entrée | Allures, priorités, compositions de foule | [Foules et comportements](../../ville/vie-de-rue/foules-et-comportements.md) |
| Entrée | Lampes, brouillard, vapeur | [Sources de lumière](../lumiere-et-atmosphere/sources-de-lumiere.md), [brouillard et suie](../lumiere-et-atmosphere/brouillard-et-suie.md), [vapeur animée](../lumiere-et-atmosphere/vapeur-animee.md) |
| Entrée | Cycles et signatures sonores | [Cycles mécaniques](../son-et-mouvement/bibliotheque-de-cycles-mecaniques.md), [signature du 0417](../son-et-mouvement/signature-sonore-du-0417.md) |
| Sortie | Liste de plans, focales, trajets de caméra | [Rig et animation](../../production/pipeline/rig-et-animation.md) |
| Sortie | Budgets de cadre et critères de refus | [Rendu et budgets](../../production/pipeline/rendu-et-budgets.md) |

## Assemblages P3

| Code | Assemblage | Ce qu'il fixe | Fiche |
|---|---|---|---|
| ART-CAM-GRAM | Grammaire de caméra | focales, supports, hauteurs, obturation, raccords | [grammaire-de-camera.md](grammaire-de-camera.md) |
| ART-CAM-GRIL | Grille de densité | contrôle avant rendu | [grille-de-densite.md](grille-de-densite.md) |
| ART-CAM-SCEN | Dix scènes clés | les images dont dépend le film | [scenes-cles.md](scenes-cles.md) |
| ART-CAM-OUV | Séquence d'ouverture | 90 s, 16 plans | [sequence-d-ouverture.md](sequence-d-ouverture.md) |

## Ce que l'on voit et entend
Des cadres à trois profondeurs, pris à la hauteur de celui dont c'est la scène. La caméra avance comme un chariot sur son rail ou une poulie sur son câble, et s'arrête quand son support s'arrêterait. Le montage tombe sur une grille de 2 s calée sur le balancier. On entend le monde avec son retard réel, et un volet de souvenir qui balaie l'image quand la tête du 0417 passe 48 °C.

## Règles et constantes appliquées
- R-D01 à R-D06 : densité ; R-B04 et R-B06 : diversité et échelles.
- R-V01, R-V02, R-V04, R-V05 : laiton, chaud contre froid, vapeur sourcée, optique plausible.
- R-B01, R-B02, R-B05 : ni visage emprunté ni matière vivante dans un cadre.
- R-P02, R-P03, R-P05 : fiche avant modèle, 1 unité pour 1 cm, aperçu sous 60 s.
- R-A12, R-A19, R-A22, R-F05 : chaque scène déplace une grandeur, chaque tuyau va quelque part.
- K-C05, K-T01, K-T04, K-V02, K-V05 : balancier, chaleur de tête, strates, visibilité.
