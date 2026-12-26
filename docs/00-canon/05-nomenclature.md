# Nomenclature et profondeurs

## Les profondeurs
| Niveau | Contenu | Question à laquelle il répond |
|---|---|---|
| P0 | Canon (`00-canon/`) | Quelles sont les lois ? |
| P1 | Domaine (`README.md` du dossier de domaine) | À quoi sert ce pan du monde ? |
| P2 | Sous-système (`README.md` du dossier) | Comment ça marche, avec quelles interfaces ? |
| P3 | Assemblage (un fichier `.md`) | Comment c'est construit et monté ? |
| P4 | Composant (section `### ` codée dans la fiche P3) | Quelle pièce exacte : cote, matière, usure, son ? |

P4 est le plancher : la vis, la dent, le joint, l'affiche, la goupille.

## Codes
`<DOMAINE>-<SOUS-SYSTÈME>-<ASSEMBLAGE>-<PIÈCE>`, par exemple `AUT-BRAS-COUDE-03`.
Domaines : `AUT` le 0417, `BES` bestiaire, `ENE` énergie de la cité, `VIL` ville, `SOC` société, `ART` image et son, `PRO` production. Les domaines du grand monde ont un code de trois lettres donné dans leur page P1.

## Fiche P2 (README du sous-système), dans cet ordre
1. Titre et code. 2. Rôle en trois phrases. 3. Schéma de fonctionnement (diagramme Mermaid). 4. Interfaces : ce qui entre, ce qui sort, vers quel autre sous-système (lien). 5. Tableau des assemblages P3 (lien). 6. Ce que l'on voit et entend à l'image. 7. Règles et constantes appliquées.

## Fiche P3 (assemblage)
1. Titre et code. 2. Fonction. 3. Principe, avec le calcul s'il y en a un. 4. Pièces P4, chacune en `### CODE Nom` avec un tableau : fonction, matière, cotes (mm), liaison (à quoi c'est fixé, comment), mouvement, usure visible, son, défaillance. 5. Montage dans l'ordre. 6. Pannes et réparation de fortune. 7. Pour la 3D : générateur à utiliser, niveau de détail, amplitude d'animation. 8. Un détail qui raconte.

Les domaines SOC, ART et PRO remplacent « pièces » par leur plus petite unité : individu, loi, tarif, affiche, matière, plan de caméra, cycle d'animation.

## Fiche P3 du bestiaire (une espèce)
1. Nom, famille, code. 2. Métier, et pourquoi cette forme (R-B03). 3. Silhouette en trois phrases, lisible en ombre chinoise. 4. Fiche chiffrée : taille, masse, puissance, vitesse, énergie, autonomie, avec le calcul (R-B08). 5. Anatomie : au moins 5 organes P4 en `### BES-<FAMILLE>-<ESPECE>-01 Nom` (matière, cotes, mouvement, son, usure). 6. Expression : ses 3 canaux ou plus (R-B05), et à quoi ressemblent sa peur, sa joie, sa fatigue. 7. Comportement, langage, vie sociale. 8. Trois individus uniques, nommés, avec leur histoire en deux phrases. 9. Pannes et mort. 10. Pour la 3D : générateurs, cycles d'animation, plan idéal pour la montrer.
