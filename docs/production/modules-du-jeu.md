# Modules du jeu

Le coeur (`jeu/src/noyau/jeu.ts`) charge le quartier, tient le temps, la caméra et la boucle. Tout le reste est un **module** : un fichier `jeu/src/<dossier>/<nom>.module.ts`, découvert tout seul, qui exporte `default { nom, ordre, installer(jeu) }` et rend `{ nom, avancer(dt) }`.

## Règles communes
1. Un module n'écrit que ses propres fichiers. Il parle aux autres par `jeu.services` (contrat : `jeu/src/noyau/services.ts`) et par `jeu.bus` (messages : `jeu/src/noyau/bus.ts`). Un service absent vaut `undefined` : le module continue sans lui.
2. Le coeur, `rendu/` (sauf fichiers nouveaux confiés), `monde/chargeur.ts`, `vie/` et `son/` existants sont en lecture seule. Un manque se signale dans le compte rendu.
3. Pas d'allocation à chaque image dans les boucles chaudes : vecteurs réutilisés, tableaux typés. Budget d'un module : 1 ms par image sur un portable moyen, 0,3 ms quand rien ne se passe près du joueur.
4. `dt` vaut 0 en pause. Toute vitesse dépend de `dt`.
5. Rien au réseau hors des fichiers du dossier `public/`. Pas de `localStorage` sans `try`. Pas d'`alert`. Aucune dépendance nouvelle.
6. Textes visibles : règles de fer et anti-slop du canon. Aucun humain, aucune matière vivante, aucun mot interdit (`python3 docs/outils/antislop.py <fichier>`).
7. TypeScript strict : `npx tsc --noEmit` sans erreur sur ses fichiers.

## Essayer
`cd jeu && MODULES=<ton module>[,<autres>] JEU_TMP=<scratchpad>/<ton module> TAILLE=256 node outils/filmer.mjs <sortie.jpg> '<vue json>' ...`
Compter 25 à 60 s, plus l’attente si deux essais tournent déjà. Une vue : `{"nom","l":640,"h":360,"pos":[x,y,z],"cible":[x,y,z],"fov","heure","avance":secondes simulées,"images":4,"joueur":[x,y,z,cap°],"js":"code évalué dans la page avant l'image ; sa valeur est affichée","sans":true}`. `window.jeu` donne accès à tout (`jeu.avancer(.05)` avance d'un pas sans dessiner). Les lignes de console qui commencent par `>` sont affichées. Beaucoup de pièces sont encore des volumes de secours : elles seront remplacées toutes seules.
La machine est partagée : un seul essai à la fois, jamais en boucle automatique.

## Repères utiles
Mètres, y vers le haut, x vers l'est, z vers le sud, cap 0 = sud, 90 = est. Plan : `docs/ville/quartier-des-trois-marteaux.md` ; données : `jeu/donnees/quartier.json` (écrit par `jeu/outils/plan.ts`). Une journée dure 48 minutes réelles (`jeu.allure`). `jeu.jour.heure` : heure du monde. `jeu.jour.courant = 0` coupe la dynamo : tout s'éteint sauf les foyers. `jeu.jour.purge` de 0 à 1 épaissit le brouillard.

## Les modules
| Fichier | Service | Rôle |
|---|---|---|
| `rendu/particules.module.ts` | `particules` | vapeur, fumée, étincelles, gouttes, braises, cendre qui tombe |
| `monde/pancartes.module.ts` | `pancartes` | affiches et plaques lisibles, éclairées par le monde |
| `monde/foule.module.ts` | `vie`, `foule` | les 230 habitants simulés deviennent des machines visibles |
| `monde/trafic.module.ts` | `trafic` | tramways, convois, rame aérienne, péniche |
| `interface/ihm.module.ts` | `ihm` | jauges, dialogues, documents, menus, tactile |
| `joueur/corps.module.ts` | `corps`, `interactions` | énergie et dette du 0417, viser et agir |
| `son/sonorisation.module.ts` | `son` | branche la banque de sons sur le monde |
| `recit/recit.module.ts` | `recit` | l'histoire jouable en dix chapitres |
| `recit/sequences.module.ts` | `sequences` | séquences de film dans le moteur |

## L'histoire jouable
Source : `docs/recits/arc-du-film.md` et `docs/recits/les-trois-actes-en-sequences.md` (les numéros de temps sont ceux de ce document). Tout se passe dans le quartier ; l'audience du Siège se tient dans la salle des guichets, vidée pour l'occasion.

| Ch. | Titre | Lieu | Ce que fait le joueur | Temps |
|---|---|---|---|---|
| 1 | Le quart | Nef II, façade 3, 5 h 40 | pelleter en rythme (viser, attendre la porte, lancer) ; le bras gauche se lève seul ; sirène de 6 h | 1 à 4 |
| 2 | Soixante-deux | poste de Mathurine | se recharger, lire deux livrets, rencontrer la petite | 5 à 8 |
| 3 | Cent quatre-vingts thermes | Magasin des Pièces, Guichet | voir la cuve, demander l'avance, repartir avec une fente ; trois façons de gagner s'ouvrent | 9, 10 |
| 4 | Ce que ça rapporte | quai, Nef II, venelle | porter des charges, tenir deux façades, écouter Octavie ; la taverne pour souffler | 11 à 16 |
| 5 | Six heures | tout le quartier, 2 h du matin | la vanne se ferme, le quartier s'éteint ; de brasero en brasero, rejoindre la petite et la tenir au chaud | 17 à 20 |
| 6 | L'autre | alcôve 14, puis la Nef de l'an 81 | boucher l'échappement ; rejouer le quart de III-6158, un quart trop vite | 21 à 26 |
| 7 | Le fer | atelier du greffeur, forge | dévisser la calotte avec Tisonne, lire « III » sous « VII », compter 56 kg | 27 à 33 |
| 8 | Le toc | Nef II | l'Huissier ; sa béquille ; la convocation | 34, 35 |
| 9 | Le Siège | Guichet | répondre, écouter Tisonne, choisir : la meule ou la restitution | 36 à 42 |
| 10 | La lance | Magasin, poste de Mathurine | acheter la cuve, marcher plus lentement qu'avant, voir la lance descendre à 62 cm | 43 à 48 |

Entre les chapitres, le quartier reste libre. Refuser, attendre ou se tromper a un prix en thermes ou en heures, jamais un écran d'échec : la dette est la seule punition.
