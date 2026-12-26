# Règles de fer : la logique du monde

Elles s'appliquent à tout : fiche, réplique, affiche, modèle 3D, mission, son. Une création qui en viole une est corrigée ou jetée, même si elle est belle.

## F : cohérence
- **R-F01 Une vérité par fait.** Un chiffre, une date, un nom, un prix ne vit qu'à un seul endroit : une constante `K-`, ou une ligne du registre (`docs/registre/`). Partout ailleurs on le cite. Deux valeurs différentes pour le même fait : la plus ancienne du canon gagne.
- **R-F02 Parce que, donc, sauf que.** Tout fait du monde a une cause physique, comptable ou décidée par quelqu'un de nommé ; une conséquence visible à l'image ; et un perdant. S'il manque un des trois, le fait n'est pas fini.
- **R-F03 Bilan fermé.** Énergie, masse, eau, argent, temps : ce qui sort est entré quelque part. Une usine a une matière première, un déchet et un client. Un budget a un payeur. Une foule a un endroit où dormir.
- **R-F04 Personne n'a de passe-droit.** Le héros a froid à la même minute que les autres. Une exception à la physique ou à la dette n'existe que si le texte dit qui la paie, combien, et jusqu'à quand.
- **R-F05 L'espace et le temps tiennent.** Un trajet respecte les vitesses du bestiaire et la frontière thermique (K-G01). Personne n'est à deux endroits le même jour. Un âge se recalcule depuis la coulée.
- **R-F06 Chacun sait ce qu'il a pu apprendre.** Une information a un porteur, un trajet et un délai. Un personnage qui sait sans avoir vu, lu ou entendu est une erreur.
- **R-F07 Ce qui casse reste cassé.** Jusqu'à ce que quelqu'un le répare, avec une pièce qu'il a dû trouver. Une mort est définitive. Une scène laisse une trace dans la suivante.
- **R-F08 Le hasard ne sauve pas.** Une coïncidence peut créer un problème, jamais le résoudre.
- **R-F09 Le lendemain.** Une invention, une loi, une catastrophe change la journée des gens dès le lendemain. Si la vie quotidienne reste la même, l'événement est décoratif.
- **R-F10 Le mensonge est étiqueté.** Propagande, croyance et rumeur ont le droit d'être fausses, à condition que la fiche dise le vrai à côté, ou écrive « réponse réservée » et la consigne au registre.
- **R-F11 L'usage ordonne.** Avant de dessiner un lieu ou un objet : qui s'en sert, combien de fois par jour, par où il arrive, où il pose les mains, qui nettoie. La forme vient après.
- **R-F12 La doc et le jeu disent la même chose.** Un prix lu sur une affiche est celui qu'on paie. Une vanne décrite se tourne. Le jeu lit les données du registre, il ne les recopie pas.

## Questions de contrôle
À poser à toute création avant de la livrer. Une réponse vague vaut un non.

1. D'où vient ce qui le fait marcher, et où part ce qu'il rejette ?
2. Qui l'a payé, qui l'entretient, qui voudrait le voir disparaître ?
3. Qu'est-ce qui serait différent dans la rue s'il n'existait pas ?
4. Quel chiffre du canon le contraint ?
5. Avec quelle fiche existante pourrait-il se contredire ? L'ai-je ouverte ?

## Changer une règle ou une constante
1. Modifier le canon d'abord. 2. Relancer `docs/outils/calculs.py`. 3. Chercher les fiches qui citent l'identifiant et les corriger. 4. Mettre à jour les données du jeu. 5. Noter la décision et sa raison dans `docs/journal/decisions.md`.
