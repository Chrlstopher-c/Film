# Règles anti-slop

Le slop, c'est ce qui pourrait appartenir à n'importe quel autre univers : phrase jolie et vide, slogan interchangeable, rouage collé, quête de remplissage. Il se reconnaît parce qu'il ne coûte rien à personne. Contrôle automatique : `docs/outils/antislop.py`. Le reste se juge avec les cinq tests.

## Les cinq tests
| Test | Question | Si oui |
|---|---|---|
| **Substitution** | La phrase tient-elle encore dans un autre univers en changeant les noms propres ? | Supprimer |
| **Contraire** | Personne ne soutiendrait l'inverse ? | Supprimer : elle ne dit rien |
| **Retrait** | Si je l'enlève, personne ne s'en aperçoit ? | Enlever |
| **Mesure** | Impossible à dessiner, chiffrer, entendre ou contredire ? | Remplacer par un fait |
| **Déjà-vu** | Est-ce la première idée qui vient à tout le monde ? | La jeter, prendre la troisième |

## A : raisons
- **R-A01** Un « parce que » est physique, comptable, ou la décision d'un Ouvré nommé. Interdits comme cause : la tradition ancestrale, l'équilibre, l'harmonie, la nature des choses, « depuis toujours ».
- **R-A02** Une institution existe parce qu'elle a réglé un problème précis un jour précis. Elle continue souvent après la disparition du problème : c'est là qu'elle devient intéressante.
- **R-A03** L'oppresseur a un argument solide, et il a raison sur un point. L'opprimé a tort sur un point.

## A : slogans, affiches, plaques
- **R-A04** Un slogan est payé à la lettre emboutie par quelqu'un qui veut obtenir quelque chose, et lu en trois secondes par quelqu'un de pressé. Neuf mots au plus. Il contient un ordre, un prix, un délai, un seuil ou une menace.
- **R-A05** Interdits : les trios d'abstractions (« Travail, Honneur, Vapeur »), l'avenir, l'âme, le rêve, « ensemble », le jeu de mots que seul le spectateur comprend.
- **R-A06** Le mensonge officiel est dans ce qu'il omet, jamais dans l'exagération.

| Slop | Correct | Pourquoi |
|---|---|---|
| Ensemble, forgeons demain | FROID ? 1 TH. | Un prix, un besoin, aucune promesse |
| La Fonderie veille sur vous | Votre corps est contrôlé le 3 | Une date : la menace est dans l'agenda |
| L'acier est notre âme | Une bielle rendue, 40 th déduits | Vrai, utile, atroce |
| Travail, Ordre, Vapeur | 600 kg sur ce plancher. Pas 601. | Écrit après un accident |

## A : noms
- **R-A07** Un surnom est donné par les autres pour un fait précis qu'on peut raconter en une phrase. Un matricule est donné par la Fonderie. On ne se nomme pas soi-même.
- **R-A08** Interdits : les noms-étiquettes (Rouageon, Vaporius, Ferraillo, tout « Steam » et tout « Cog »), le latin de fantaisie, le « X de la Y » en série. Un nom composé à trait d'union sur cinq au plus.
- **R-A09** Deux personnages d'une même scène n'ont ni la même initiale ni la même cadence.

## A : histoires
- **R-A10** Interdits : l'élu, la prophétie qui se réalise telle quelle, le mal ancien, le savant fou, l'amnésie commode, le traître au rire gras, la révélation expliquée par un monologue, la révolte qui réussit parce qu'elle est juste.
- **R-A11** Une histoire part d'une contrainte technique ou d'une ligne de compte, jamais d'un thème. Le thème apparaît tout seul.
- **R-A12** Chaque scène fait bouger une grandeur lisible : pression, dette, charge, confiance, distance au poste. Sinon elle est coupée.
- **R-A13** Un personnage veut une chose qu'on peut photographier. Il échoue à cause de ce qu'il est, pas d'un contretemps.
- **R-A14** Dans un dialogue, personne n'explique ce que l'autre sait déjà, personne ne nomme son émotion, personne n'énonce la morale. On parle d'un joint, et on comprend le reste.
- **R-A15** Une victoire coûte quelque chose qui ne revient pas.

## A : écriture
- **R-A16** Interdits de style : « ce n'est pas X, c'est Y » en série, les listes de trois adjectifs, l'aphorisme en fin de paragraphe, « un véritable », « au cœur de », « plus qu'un simple », « ballet mécanique », « symphonie », « témoin de », « entre ombre et lumière », « dans un monde où ».
- **R-A17** Une image par page au plus, et tirée du monde : on ne compare rien à un cœur, à une danse, à une forêt.
- **R-A18** Pas de faux chiffres ronds hors des normes, pas de précision inventée. Un chiffre se calcule ou porte la mention « (local) ».

## A : images, modèles, plans
- **R-A19 Test du doigt.** On suit chaque tuyau du doigt : il part de quelque part et arrive quelque part. Même chose pour chaque câble, chaîne et tringle.
- **R-A20 Test du mécanicien.** Chaque boulon serre deux pièces, chaque capot s'ouvre, chaque lampe a son fil, chaque cheminée a son feu, chaque roue son axe.
- **R-A21** Interdits : rouage ou rivet sans fonction, détails semés au hasard, symétrie parfaite sur un objet qui a servi, répétition visible à moins de 10 m, objet qui flotte ou s'enfonce, faux texte, halo sur tout, brouillard qui cache un vide.
- **R-A22** Deux exemplaires voisins diffèrent par au moins trois choses : usure, numéro, réparation, réglage, charge.

## A : jeu
- **R-A23** Une mission est un travail, avec un commanditaire, un salaire, un risque et une conséquence dans la rue. Interdits : ramasser dix objets, suivre un point lumineux, revenir dire que c'est fait pour rien.
- **R-A24** On agit sur le monde par ses poignées : volants, leviers, trappes, guichets. Pas de barre d'expérience, pas de couleur de rareté. On progresse par ses greffes, sa dette, ce qu'on sait des conduites et qui vous fait confiance.
- **R-A25** Un passant a une destination, une charge et une raison d'être pressé. S'il n'a rien à dire, il ne dit rien.
