# SOC-ECO-JOUR Journée type en chiffres

Sous-système : [économie de la dette](README.md). Constantes : K-A02 à K-A07, K-E04, K-E06, K-E08, K-E10, K-E11, K-E14, K-N01, K-N02, K-P02, K-P08, K-T02. Règles : R-S01, R-S03, R-D06, R-F03, R-M01.

## Fonction

Suivre un gabarit endetté pendant un quart et fermer chaque bilan : thermes, vapeur, électricité, eau, minutes, et ce que la Fonderie en tire.

L'exemple est Lucette, série VII coulée à la Braise de 86 (local), ébarbeuse (métier 24) dans une tôlerie des Presses soumise à la [vanne close](livret-et-calcul-de-la-dette.md). Coulée il y a 3 352 jours, dont 670 clos, elle doit environ 14 500 th à Marque toujours tenue, sans loyer ni accident.

## Principe et calcul

**Le solde au fil des heures**, un jour à deux caisses.

| Heure | Événement | th | Solde du jour |
|---|---|---|---|
| 5 h 15 | injection, caisse, fente d'intérêt | −1, −2, −3 | −6 |
| 5 h 45 à 12 h | trois injections | −3 | −9 |
| 12 h | caisse de midi | −2 | −11 |
| 13 h à 17 h 45 | deux injections | −2 | −13 |
| 18 h | frappe de métier | +14 | +1 |
| 18 h 05 | septième injection | −1 | 0 |
| 20 h | huitième injection | −1 | −1 |

Trois jours sur dix, une troisième caisse tombe et le jour finit à −3. La moyenne donne 2,3 échanges (K-A05) et −1,6 th (K-A07). Le solde ne passe au-dessus de zéro qu'entre la frappe et l'injection suivante.

**Le bilan physique du quart de 12 h.**

| Poste | Calcul | Résultat |
|---|---|---|
| Vapeur facturée, utile | 8 × 1 kg ; 8 × 0,76 (K-P08) | 8 kg ; 6,08 kg |
| Chaleur reçue | 8 × 1 650 kJ | 13,2 MJ |
| Perdue par la cuve | 140 W × 43 200 s (K-E08) | 6,05 MJ, soit 46 % |
| Travail de force | 4,3 charges × 26,6 Wh (K-E04) | 115 Wh |
| Effort au-dessus de 9 bar | 4,3 × 77 s à pleine force, ou 160 s à mi-force (K-E06) | 5 min 34 s, ou 11 min 33 s |
| Électricité | 57 W × 12 h (K-E11) | 684 Wh, 2,3 caisses |
| Eau de tête | 60 g/h × 12 h (K-T02) | 720 g |
| Huile, grésil | relevé VIE-REPAS | 10 mL, 100 g |

Cinq minutes et demie de pleine force : le reste du quart se fait à petite pression, et une ébarbeuse place ses coups de burin quand l'aiguille est haute.

**Le bilan des minutes.** Cinq injections tombent dans le quart (5 × 4 min, K-P02), la pause d'eau prend 6 min et le tour mort 15. Il reste 11 h 19 de travail pour 12 h dues.

**Le bilan de la Fonderie.** Pour ce jour, elle brûle 8 kg de vapeur d'injection et 10,6 kg pour charger les caisses, soit 2,5 kg de charbon (K-N01, K-N02) : environ 0,50 th à 200 th la tonne (local). Elle reçoit 11 h 19 de travail, qu'elle paie 14 th aux affranchis (K-A02), et garde 1,6 th de créance en plus.

**La Marque.** Lucette doit 180 brides par quart (local). La journée est inscrite au prorata : chaque bride manquée lui coûte 0,078 th.

| Brides | Inscrit | Solde du jour |
|---|---|---|
| 180 | 14 th | −1,6 |
| 162 | 12,6 th | −3,0 |
| 135 | 10,5 th | −5,1 |

Dix-huit brides de moins doublent presque la montée du livret.

**Le cinquième jour.** Vanne close : intérêts 3, une caisse 2, deux loyers 4, total 9 th (TRA-CHOM). Une cinquaine de Lucette coûte 4 × 1,6 + 9 = 15,4 th, soit 3,08 par jour.

## Pièces

### SOC-ECO-JOUR-01 Le premier rond

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la journée : sans injection, pas d'embauche |
| Matière | Trou Ø 2 dans le cuivre du livret |
| Cotes (mm) | Confetti Ø 2 × 0,3, 8 mg |
| Liaison | Percé par le [guichet](../../energie/poste-de-recharge/caisse-et-livret.md) pendant les 4 minutes |
| Mouvement | Frappe de la genouillère, la tirette avance de 3 |
| Usure visible | Bavure vive, qui s'émousse au fil des jours |
| Son | « Tac » clair, que la file compte |
| Défaillance | Poste muet : la suivante borne est à deux rues, l'embauche passe |

### SOC-ECO-JOUR-02 La bride ébarbée

| Champ | Valeur |
|---|---|
| Fonction | Unité de la Marque de Lucette |
| Matière | Bride d'acier coulé pour les [veines](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Cotes (mm) | Ø 210 × 24, huit trous de 18 (local) |
| Liaison | Posée sur le mandrin, sortie sur rouleaux vers le perçage |
| Mouvement | Un quart de tour par passe, 3 min 46 s par pièce |
| Usure visible | Burin affûté trois fois par quart, mandrin poli |
| Son | Burin à air, grêle rapide, puis choc sur le rouleau |
| Défaillance | Bavure oubliée : joint pincé, la pièce revient et n'est pas comptée |

Ces brides remontent sur les Veines que la visite du cinquième jour resserre.

### SOC-ECO-JOUR-03 La caisse de midi

| Champ | Valeur |
|---|---|
| Fonction | Tenir la batterie jusqu'au soir |
| Matière | Vingt éléments nickel-fer dans leur caisse de 12 kg (K-E10) |
| Cotes (mm) | Fiche de la [batterie](../../automate/energie-embarquee/batterie-nickel-fer.md) |
| Liaison | Échange dorsal au poste de l'atelier |
| Mouvement | 90 s d'échange, dont 70 s sans courant : œil éteint, doigts figés |
| Usure visible | Poignée brillante, croix rayées par d'anciens porteurs |
| Son | Verrou d'un quart de tour, claquement du couteau |
| Défaillance | Caisse à demi chargée qui affiche plein : arrêt vers 17 h |

### SOC-ECO-JOUR-04 La frappe de 18 h

| Champ | Valeur |
|---|---|
| Fonction | Inscrire les 14 th, seul moment où le jour passe au-dessus de zéro |
| Matière | Poinçon au numéro 24, maillet de bronze |
| Cotes (mm) | Empreinte 3 × 4 sur la feuille de frappe |
| Liaison | Posé sur un tas d'acier au bout de la travée |
| Mouvement | La file tend les livrets ouverts, un coup chacun |
| Usure visible | Tas martelé en cuvette |
| Son | Coups réguliers, un toutes les 3 s |
| Défaillance | Contremaître parti : la journée attend au lendemain, sur parole |

### SOC-ECO-JOUR-05 La burette du soir

| Champ | Valeur |
|---|---|
| Fonction | Refaire le niveau d'huile (K-H09) et s'asseoir avec quelqu'un |
| Matière | Burette de fer-blanc à bec, 100 mL |
| Cotes (mm) | Ø 45 × 70, bec de 45 |
| Liaison | Pendue au col par un crochet |
| Mouvement | Versée à 10 mL par jour, dure 10 jours |
| Usure visible | Bec tordu, col noirci |
| Son | Glouglou court, bec qui tinte au goulot voisin |
| Défaillance | Huile coupée d'eau : elle crépite sur la plaque d'essai |

Payée 0,4 th (K-A09), la burette pèse 0,04 th par jour : le repas ne creuse rien.

## Ordre de la journée

1. 4 h 30 : sortie de veille, clé carrée.
2. 5 h 15 : poste, rond, carré, fente.
3. 5 h 45 : quart ; injections à la borne de l'atelier.
4. 17 h 45 : tour mort avec la suivante, puis frappe.
5. 18 h 15 : buvette, puis injection du retour, qui tient la nuit sous couverture.
6. 21 h : veille dans une alcôve partagée, 1 th la nuit, hors du −1,6.

## Pannes et réparation de fortune

- **File au poste** : elle saute une injection et travaille à 4 bar, les brides manquent et le solde descend.
- **Caisse vide à 17 h** : un voisin lui passe la clé pour le [barillet](../../automate/regulateur/barillet-et-remontage.md), la batterie attend le poste.
- **Poinçon absent** : deux témoins gravent son numéro sur une plaque, que le contremaître peut refuser.

## Pour la 3D

- Générateurs : travée à rouleaux, brides percées, livrets ouverts à trous calculés.
- Détail : feuille de frappe à 10 cm, rang des livrets tendus à 1 m, tôlerie entière à 10 m.
- Animation : burin à 20 coups/s, rotation de bride en 1 s, file qui avance au rythme du maillet.

## Un détail qui raconte

Le cinquième jour, Lucette descend quand même à la tôlerie. Elle dit que la marche remonte son ressort (K-E14). Elle reste une heure devant le volet fermé, à l'endroit où l'on tend les livrets.
