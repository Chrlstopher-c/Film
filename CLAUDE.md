# Film : règles du projet

Film d'animation 3D ultra réaliste, dystopie steampunk. Titre provisoire : **0417**.
Toute création (image, modèle, texte, son) obéit au canon : `docs/00-canon/`. La liste de tous les sujets du monde est dans `07-atlas-des-sujets.md`, le monde au-delà de la ville dans `08-le-grand-monde.md`. Lire `02-regles.md`, `03-constantes.md`, `09-regles-de-fer.md` et `10-anti-slop.md` avant de produire quoi que ce soit.

## Règles de fond (détail : `docs/00-canon/02-regles.md`)
1. **Aucun humain. Jamais.** Le monde est peuplé de machines vivantes, les Ouvrés. Aucune matière vivante non plus : ni cuir, ni bois, ni papier.
2. **Une diversité folle.** Bras sans corps, colosses de chantier, tramways conscients, portes qui parlent, rats de laiton. Une créature nouvelle à chaque plan, dont le métier se devine à la silhouette.
3. **Steampunk, partout, tout le temps.** Laiton et engrenages en signature, vapeur, charbon, fer.
4. **Tout fonctionne vraiment.** Chaque machine répond à 5 questions : d'où vient l'énergie, comment elle est transformée, quel mouvement elle produit, où va la chaleur perdue, qui l'entretient. Aucun engrenage décoratif.
5. **Le monde déborde.** Trois échelles de détail sur chaque objet, trois plans habités dans chaque cadre, du mouvement partout.
6. **La dystopie est mécanique.** On naît endetté du prix de son propre corps. L'oppression découle de la physique et de la comptabilité.
7. **Tout s'use.** Suie, huile, vert-de-gris, greffes, numéros de série. Rien n'est neuf sans raison.

8. **Logique de fer** (`09-regles-de-fer.md`). Chaque fait a une cause physique, comptable ou décidée par quelqu'un, une conséquence visible et un perdant. Une seule valeur par fait. Personne n'a de passe-droit.
9. **Anti-slop** (`10-anti-slop.md`). Une phrase, un slogan, un nom, une histoire ou un détail 3D qui pourrait appartenir à un autre univers est supprimé. Un slogan contient un ordre, un prix, un délai ou une menace, en neuf mots au plus.

## Règles de travail
- **But final : un jeu.** Tout le monde doit pouvoir être parcouru, vivant, dense, logique. Plan : `docs/production/plan-du-jeu.md`. Décisions : `docs/journal/decisions.md`.
- **Zéro service payant.** Ni Mitte, ni Amplifier, ni aucune API à crédits. Blender et assets CC0 uniquement.
- **Doc avant 3D.** Un objet n'est modélisé que si sa fiche P3 ou P4 existe.
- **Le canon gagne toujours.** Une fiche qui contredit `03-constantes.md` est fausse. Changer une constante = modifier ce fichier d'abord, puis les fiches qui la citent.
- **Prévisualiser vite.** Rendu de contrôle sous la minute ; rendu final en tâche de fond.
- *Assassin's Creed Syndicate* est une référence d'ambiance (Londres industrielle, brouillard, trains, densité de rue). Ne reprendre aucun nom, personnage, lieu ou asset du jeu.
- Vérifier avant de committer : `python3 docs/outils/verifier.py` et `python3 docs/outils/antislop.py`.
