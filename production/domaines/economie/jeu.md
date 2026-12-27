# Règles jouables : économie

Tout prix du marché se lit sur le tableau des cours et se paie tel quel (R-F12). Règles et prix communs : [README](../README.md). Chiffres marqués d'une source dans `marche.json`, les autres sont (local). Essai : `node essai.mjs`.

## Sans le joueur

1. **Le poids fait le prix.** Chaque réserve repose sur un plateau. Un fil tire une came, la came tourne les chiffres. Réserve pleine : repère. Moitié vide : 1,5 fois. Vide : crochet nu, aucune vente. Double réserve : 0,8 fois, jamais moins. La Fonderie a taillé la came : le prix monte cinq fois plus vite qu'il ne baisse, l'acheteur paie l'écart.
2. **Ce qui arrive.** La péniche verse houille et huile tous les deux jours, le convoi apporte graisse, boulons, laine de laitier, clés et genoux. Les habitants apportent fer et cuivre. L'eau vient par conduite, par la citerne pendant une coupure : son tambour est soudé à 0,1 th le demi-litre.
3. **Ce qui part.** 230 habitants prennent par jour 26 seaux, 115 burettes, 9 pots de graisse, aux deux marchés (5 h à 6 h 45, 17 h 45 à 19 h). Au-dessus de 1,5 fois le repère, un acheteur sur deux repart l'anse vide.
4. **Ce qui dérange.** Gel : la péniche attend deux jours. Vanne fermée : l'huile fige, il en faut moitié plus. Saisie : 60 kg de fer montent sur la bascule, le fer baisse le soir même.

L'injection, la caisse et le barème du Magasin ne bougent jamais.

## Ce que fait le 0417

Le quart s'inscrit au livret : 14 th, moins 15,6 (K-A07), moins 1,1 d'alcôve partagée et de graissage, soit −2,7 par jour. Les jetons vivent dans la poche ; les habitants paient ainsi, la Fonderie jamais. Le Guichet les accepte contre la dette, un pour un.

| Geste | Où | Effet en th |
|---|---|---|
| Porter 100 kg du quai à la halle | péniche ou convoi arrivé | +0,8, et 0,3 de vapeur au livret |
| Vendre du rebut | presse du quai | prix du fer affiché, 0,6 le kilo au repère |
| Acheter | étals, caissière Eudoxie | prix affiché |
| Revendre un seau | étal au seau | deux tiers du prix affiché |
| Se peser | bascule publique | 1 boulon, 0,1 th ; l'aiguille montre ce qui manque au corps |
| Gager | comptoir d'Ambroise, bout du quai | doigt 2, caisse 4, optique 13, avant-bras 30 |
| Porter un colis de Mahaut | étal à double fond, une fois par nuit | +4, un risque sur six |

**Gage.** Dix jours. Intérêt : 0,1 th par jour et par tranche de 5 th. L'avant-bras prend un clou de la roue, la main porte moitié moins. Au onzième jour, il est en vitrine du Magasin au plein barème, avec son matricule.

**Huissier.** À moins de 14 m, plus de 5 th en poche : il prend tout et inscrit 6 th de visite, une fois par jour au plus. Les boulons tenus ne sonnent pas au contrôle.

**Accaparer.** Acheter bas, revendre pendant le gel : le contrepoids monte devant tout le monde et 230 habitants paient la hausse. Quatre seaux au plus dans l'alcôve.

## Ce qui change dans la rue

- Contrepoids hauts, chiffres qui sautent, file devant l'étal, puis anses vides.
- Tas de houille du quai proportionnel à la réserve.
- Braseros éteints si la houille dépasse 2,25 th.
- Roue des gages plus garnie après une coupure ; un corps à un seul bras dans la file.
- Paquets empilés près de la presse, emportés par le convoi.

## Équilibre sur sept jours, 400 tirages

| Vie menée | Poche | Livret | Total | Pire 5 % |
|---|---|---|---|---|
| Quart seul | 0 | −18,9 | −18,9 | −18,9 |
| Quart, portage | 7,7 | −26,5 | −18,9 | −29,7 |
| Quart, portage, rebut | 16,8 | −28,9 | −12,1 | −35,7 |
| Portage, rebut, sans quart | 16,9 | −73,1 | −56,1 | −79,8 |
| Quart, colis | 9,1 | −29,3 | −20,2 | −36,9 |
| Quart, rebut, accaparement | 11,5 | −21,9 | −10,4 | −24,9 |
| Avant-bras gagé, accaparement | 10,1 | −18,9 | −8,8 | −12,6 |

Aucune vie ne rembourse. La houille va de 1,20 à 2,60 th, l'huile de 0,30 à 0,70. La cuve à 180 th reste hors de portée en 21 jours.

## Données et branchement

- `marche.json` : repères, réserves, arrivages, événements.
- État sauvegardé : dix réserves, retards, gages (pièce, jour, clou), seaux cachés.
- Module `vie/marche.ts` : un pas par demi-heure de jeu, sur l'horloge ; écoute `purges`, `vanne_fermee`, `saisie`, `refonte` ; publie `cours` quand un tambour saute.
- Un lieu de type `criee` à la halle y envoie les flâneurs.
- `corps.payer` convient. `corps.gagner` réduit la dette : il faut `corps.crediter`, qui remplit `jetons`.
- Actions : `marche`, `lire_cours`, `payer`, `acheter`, `se_peser`, `vendre_rebut`, `gager`, `marche_noir`.
