# Gouvernance

## Qui décide
Le producteur a donné carte blanche. Le chef d'atelier choisit les sujets, valide les fiches, tranche les contradictions et ouvre les chantiers suivants. Chaque choix qui engage la suite est noté dans `docs/journal/decisions.md` avec sa raison, pour pouvoir être annulé.

## Valider un sujet
Un sujet du [catalogue](07-atlas-des-sujets.md) est creusé jusqu'à P4 s'il marque au moins 3 points. Sinon il reste en P2, prêt à servir.

| Critère | Point |
|---|---|
| On le voit, l'entend ou le paie dans la rue à Hautfourneau | 1 |
| Il crée un besoin, un conflit ou une peur chez un Ouvré précis | 1 |
| Il devient un lieu, un objet manipulable, un habitant ou une mission du jeu | 1 |
| Il se calcule : au moins une constante le contraint | 1 |
| Aucune fiche existante ne le couvre déjà | 1 |

## Qui fabrique quoi
| Palier | Travaux |
|---|---|
| **Création** (le plus exigeant) | personnages, espèces, créatures, bâtiments, structures, véhicules, colosses, lieux |
| **Rédaction et branchement** | fiches, registre, données, dialogues, affiches, modules du jeu, son, interface, tests |
| **Chef d'atelier** | canon, moteur de rendu, outils partagés, arbitrages, assemblage, contrôle final |

Les travaux partent en parallèle dès qu'ils sont indépendants. Un agent possède ses fichiers : il n'écrit jamais dans ceux d'un autre.

## Fini veut dire
| Livrable | Conditions |
|---|---|
| Fiche | gabarit respecté, `verifier.py` et `antislop.py` sans erreur, cinq questions de fer répondues |
| Modèle | fiche existante, `controle` de l'atelier au vert, planche d'aperçu regardée de près, mouvement conforme à la fiche, individu unique |
| Module de jeu | test automatique qui passe, aucune erreur en console, budget d'image tenu |
| Lieu | parcouru à pied dans le jeu, R-D01 à R-D06 vérifiées sur captures |
| Mission | jouée de bout en bout par le testeur automatique |

## Jamais
Aucun service payant, aucun asset non libre, aucune dépendance non vérifiée. Rien n'est annoncé fini sans preuve : une capture, un test, un chiffre.
