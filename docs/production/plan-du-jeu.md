# Plan du jeu : Hautfourneau, à pied

## But
Se promener dans tout Hautfourneau, à toute heure, au milieu d'habitants qui vivent vraiment : ils travaillent, se rechargent, s'endettent, tombent en panne. Y jouer l'histoire du 0417. En tirer des séquences de film avec les mêmes modèles.

## Principe
**Une seule source.** La bible décrit, le registre met en données, l'atelier fabrique les pièces, le jeu les fait vivre, le film les cadre. Rien n'est refait deux fois.

```mermaid
flowchart LR
  B[Bible docs/] --> R[Registre jeu/donnees]
  B --> A[Atelier Blender production/]
  A -->|pièces, mouvements, lampes| J[Jeu jeu/]
  R --> J
  J --> S[Séquences]
  A --> S
```

## Choix technique
| Sujet | Choix | Raison |
|---|---|---|
| Moteur | WebGL2 avec three.js, TypeScript | S'ouvre par un lien sur un portable comme sur un téléphone, sans installation ; entièrement testable en usine |
| Pièces | générées par scripts Blender, exportées dans un format compact | Le script reste la source : la même pièce part vers le jeu, le film, ou un autre moteur plus tard |
| Lumière | volumes précalculés (ciel, lampes, forge) lus par les surfaces, les habitants et le brouillard | Réalisme sans carte graphique de course, et le quartier s'éteint pour de vrai quand on ferme une vanne |
| Mouvement | corps rigides articulés, rotors calculés | Une machine n'a pas de peau : chaque pièce tourne autour de son vrai axe |
| Temps propre | chaque habitant a sa cadence, liée à sa charge | Froid, il ralentit ; vide, il s'arrête |

## Étapes, chacune jouable
1. **Vitrine** : voir une pièce sous la lumière du jeu.
2. **Rue** : un premier quartier complet de l'Étage de Cendre aux Presses, habité, avec transports, poste de recharge, ateliers, estaminet, bureau.
3. **Vie** : journée de 24 heures, sirènes, énergie, dette, pannes, coupures.
4. **Récit** : missions, dialogues, séquences de film dans le moteur.
5. **Ville** : autres quartiers et strates, mêmes outils, chargés à la volée.
6. **Monde** : cités étrangères, frontière thermique, Mortier, Scorie.

## Densité visée dans une rue
| Grandeur | Cible |
|---|---|
| Habitants visibles | 60 à 150, dont au moins 5 familles du bestiaire |
| Bâtiments uniques par quartier | 12 ou plus |
| Objets manipulables | un tous les 4 m |
| Mouvements indépendants dans le cadre | 12 ou plus (R-D03) |
| Textes lisibles | un tous les 6 m |

## Budgets techniques
| Pièce | Triangles au plus près | Poids |
|---|---|---|
| Héros | 250 000 | 3 Mo |
| Habitant | 60 000 | 0,9 Mo |
| Menuaille, petit objet | 6 000 | 0,1 Mo |
| Bâtiment | 120 000 | 1,5 Mo |
| Colosse, grande structure | 200 000 | 2 Mo |

Image complète : 4 millions de triangles, 900 appels de dessin, 60 images par seconde sur un portable avec carte graphique, 30 sur téléphone récent en mode léger.
