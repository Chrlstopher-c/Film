# Organisations et pouvoirs : règles jouables

Sept organisations se partagent quatre rues. Chacune a un lieu, un signe lisible à 20 m, une tâche visible et une façon de compter. Règles, prix et horaires communs : [README](../README.md). « (local) » : valeur réglée pour le jeu.

## Ce qui arrive sans le joueur
| Heure | Lieu | À l'image |
|---|---|---|
| 4 h 30 à 6 h | Fosse aux numéros | Les sans-numéro se rangent, la chaire lit les manomètres, six volets tombent (local) : six corps partent travailler, les autres remontent les gradins |
| 7 h | Maison de la grille | L'élévateur brasse les billes, la rue écoute l'averse |
| 8 h et 20 h | Poste d'Ordre | La Haie balaie la rue des Rivets jusqu'à la Gueuse et revient (120 m, deux minutes) ; on se range dans les portes, les rouleurs attendent derrière elle, elle arrête un passant tous les 40 m |
| 18 h à minuit, une fois par cinquaine | Loge des Bras | La pince s'ouvre, la forge se tait, la nef voisine continue |
| 20 h, le même jour | Modelerie | Trois regards allumés, hampe dehors, une douzaine de fidèles à froid |
| 22 h | Tour tiède | Lucien avance les goupilles, puis tourne des clés |
| Nuit de coupure | Soufflerie | La balle monte : le collier est ouvert |

## La confiance est une marque
Chaque organisation accroche au corps du 0417 de 0 à 3 marques : écrou, poche, plastron, goupille, point de craie, dent. L'Ordre fait l'inverse : il découpe des encoches dans une fiche.

**Personne ne sait sans témoin.** Un acte compte si un habitant affilié le voit à moins de 14 m. Il marche alors jusqu'au lieu de son organisation, et la marque change à son arrivée. On peut le suivre, le devancer, ou agir quand la rue est vide. Pour l'Ordre, la nouvelle part par tube : l'encoche tombe le lendemain à 6 h.

## Services, prix, risques
| Qui | Ce qu'on fait | Ce qu'on reçoit | Ce que cela coûte |
|---|---|---|---|
| Bras | Porter une clé de la loge à la forge, 45 m, puis 40 tours | Un écrou, un barillet remonté. À trois écrous, la poutre frappe 150 s avant l'Huissier | Rien au livret ; une encoche si la Haie voit la clé |
| Premier Moule | Se laisser mesurer, cuve sous 20 % | Une poche ; la ligne du cahier sur le fer de gauche | Le froid ; 5 th si la poche est saisie |
| Fonderie | Déposer un pochoir à l'agence | Une ligne fausse corrigée | Trois heures de file, donc une injection, 1 th |
| Insolvables | Céder son rang à la fosse | Une goupille ; une niche gratuite, sans Capillaire | Le jour sans journée, 9 th |
| Souffleurs | Monter une balle de 80 kg à l'Artère, la nuit | Un point de craie ; 62 % d'une charge, aucune ligne au livret du joueur | Deux encoches si l'on est vu |
| Ordre | Montrer un collier | 20 th inscrits, plastron à la poitrine | Les points de craie et la goupille tombent |
| Commune | Porter la dent du délégué au sceau | Le plan de coupure lu un jour d'avance | Une dent perdue retarde le traité |

**Dix encoches** font tomber un volet rouge à la tour-lanterne. La Haie se referme sur le 0417, le peigne reste 9,6 s, puis l'Huissier facture sa visite : 6 th, une seule fois par jour même s'il trouve aussi des jetons. La fiche repart de cinq. Une journée inscrite referme une encoche (local).

**Les trois points se confondent.** Craie des Souffleurs et salut du Moule valent chacun une encoche au contrôle.

**Un plastron fait taire la poutre.** Tant qu'il est vissé, les Bras cessent de frapper à l'entrée du joueur. Deux vis suffisent à l'ôter.

## Le collier, le compte complet
Une nuit de collier vole 243 kg, chauffe quarante corps et inscrit 0,24 th de « perte de ligne » sur chacun des mille livrets du secteur, joueur compris. Le dénoncer supprime la ligne. Le lendemain la balle reste au sol cinq jours, la scie coupe la selle dans un nuage, et l'habitant le plus avancé sur la règle passe sur la liste de l'Huissier. Se taire coûte à tous, parler coûte à un seul.

## Ce qui change dans la rue
- Rang cédé : un habitant nommé quitte la tour, prend une pelle, revient le soir ; sa goupille retourne au premier trou.
- Trente niches pleines : le tablier disparaît de la potence, un corps dort dehors contre le viaduc.
- Demi-nuit brisée par une clé non portée : un Bras de la forge s'arrête à la trentième heure, pince basse.
- Collier dénoncé : craie effacée, trace claire sur l'Artère.
- La Haie en ligne : six volets d'un mur à l'autre, la file de rouleurs arrêtée derrière, jamais sur les voies de tramway ni de convoi.

## Données nécessaires
`jeu/donnees/organisations.json` : par organisation `{id, lieu, signe, marque, heures, affilies, services:[{action, gain, cout, encoches}]}`. Affiliés tirés une fois avec la graine de la Vie : douze fidèles, trois Souffleurs, tous les sans-numéro.

Module `jeu/src/recit/organisations.module.ts` : il écoute `vie.abonner` et le bus `agir`, paie par `corps.payer` et `corps.gagner`, recharge par `corps.recharger(.62, 'collier')`, source nouvelle qui n'écrit rien au livret (`'secours'` y inscrit la vapeur), range l'état dans `recit.drapeaux` sous `org.*`. Céder son rang règle `travail` pour un jour, met `joursSansJournee` à 0 et retire l'habitant de `listeSaisie`.

À ajouter ailleurs : le motif `perte` dans `dette.ts` ; un compteur `joursSansInjection`, car la simulation saisit après 30 jours sans journée alors que la règle compte 40 jours sans injection ; un lieu `criee` à la fosse et un lieu `atelier` à la loge, à la soufflerie et à l'agence ; les panneaux de façade de chaque local.
