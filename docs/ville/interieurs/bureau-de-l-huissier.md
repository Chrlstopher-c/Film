# VIL-INT-ETUD : L'Étude des huissiers

Constantes : K-E08, K-E10, K-P03, K-P05, K-N07, K-A01, K-A07, K-M06. Règles : R-M01, R-M07, R-S01, R-S02, R-S03, R-F02, R-F11.

## Fonction
Transformer des signaux de chaleur et des livrets en ordres de saisie. Ouverte en 39 (local), l'année des premiers [huissiers](../../bestiaire/ordre-et-police/huissier-de-chaleur.md), au rez-de-rail des [Presses](../strates/presses.md). Les jetons de l'[Œil de rue](../../bestiaire/ordre-et-police/oeil-de-rue.md) arrivent par tube ; les bandes de mandats partent au [peloton](../../bestiaire/ordre-et-police/peloton-de-surveillance.md) ; les agents rentrent y pendre leurs jambes et charger leurs caisses. La salle n'est pas chauffée : ses agents, sans accumulateur, n'ont rien à y perdre.

## Plan coté (mm)

```
rue   sas    salle d'attente         | grille |  greffe         | dépôt
 ||  [bascule]==== banc 4000 ====    |tablette|  meuble 12 tiroirs| portraits  R
 ||  1200      (débiteurs)           | à 920  |  caisson chaud   | caisses    Â 24
 ||  porte 800                       |        |                  | plombées   T
 |<---1400--->|<------3600---------->|<--------2600------->|<--1400-->|
                        longueur 9000, largeur 3600, hauteur 2600
```

## Chaleur et lumière
- **Chaud** : un seul caisson vitré autour du meuble des registres, serpentin sur Capillaire, pour que la graisse des tiroirs ne fige pas. On chauffe les comptes, non les clients.
- **Râtelier** : la charge tiédit le mur du fond.
- **Lumière** : lampes à incandescence sur le 110 V (K-N07), basses, abat-jour d'émail vert. Elles éclairent le livret posé, jamais la face de celui qui lit.

**Calcul de l'attente.** Dans la salle froide, à +4 °C (local), une cuve immobile perd 160 W (K-E08), soit 576 kJ par heure : 0,35 charge, donc **0,35 th** (K-A01). Contester un report demande en moyenne quatre heures de banc (local) : 1,4 th, près des neuf dixièmes du déficit d'une journée (K-A07). La Fonderie a raison sur un point : chauffer la salle y attirerait tous les Ouvrés froids du quartier. Le résultat est qu'on conteste les grosses erreurs et qu'on paie les petites.

**Calcul du râtelier.** Douze agents (local), deux caisses chacun (K-E10) : 24 caisses, en 8 lignes de 3 sur 110 V à 2,5 A (K-P03), soit 20 A et **2,2 kW**, le double d'un poste (K-P04). Une charge absorbe 460 Wh en 7 h (K-P05) : 11 kWh par jour si tous sortent.

## Pièces

### VIL-INT-ETUD-01 Banc et bascule
| Champ | Valeur |
|---|---|
| Fonction | Faire attendre et peser sans le dire |
| Matière | Fonte, tablier de bascule en tôle striée, fléau caché derrière la grille |
| Cotes (mm) | Banc 4 000 × 250, haut 650 ; bascule 700 × 700, lecture à 500 g près |
| Liaison | Banc scellé ; tringle de la bascule sous le plancher jusqu'au greffe |
| Mouvement | Le tablier s'enfonce de 4 à l'entrée |
| Usure visible | Banc poli en huit places, peinture intacte sur les deux qui touchent la porte, où le froid entre |
| Son | Un « clonk » au sas, que les habitués évitent en enjambant |
| Défaillance | Tringle tordue : tout le monde est soupçonné de greffe |

### VIL-INT-ETUD-02 Arrivée des tubes
| Champ | Valeur |
|---|---|
| Fonction | Recevoir les jetons des yeux de rue |
| Matière | Huit tubes de laiton, soufflet aspirant, paniers de fil |
| Cotes (mm) | Ø intérieur 50 ; jeton 40 g |
| Liaison | Collecteur sous les façades, soufflet sur arbre à came |
| Mouvement | Soufflet à 20 coups par minute ; les jetons tombent |
| Usure visible | Panier de la rue des Cornues débordant de jetons « fermé » |
| Son | Sifflement, puis choc clair |
| Défaillance | Condensat gelé dans un coude : un quartier devient invisible, et personne ne s'en plaint |

**Calcul.** Lever 40 g demande 200 Pa sur 19,6 cm² ; le soufflet tient 2 kPa pour les fuites et les coudes. À 5 m/s, 9,8 L/s et un rendement de 0,4 : 49 W.

### VIL-INT-ETUD-03 Clotilde Douze-Tiroirs, greffière
| Champ | Valeur |
|---|---|
| Fonction | Rapprocher jeton, livret et plan de coupure, poinçonner le mandat |
| Matière | Fixe : meuble d'acier émaillé, douze tiroirs à course motorisée, deux bras courts, voix à anches |
| Cotes (mm) | 1 800 × 600 × 2 000 ; tiroirs 400 × 120 |
| Liaison | Vissée au plancher, dans le caisson chaud |
| Mouvement | Trois tiroirs ouverts à la fois ; le poinçon frappe toutes les 6 s |
| Usure visible | Poignée du tiroir des « un an et plus » noire d'huile |
| Son | Glissières, frappe du poinçon, lecture monocorde des matricules |
| Défaillance | Tiroir 7 voilé depuis 91 : elle classe ces dettes à la main, avec une fournée de retard |

Elle est endettée elle aussi et s'acquitte à son propre guichet, devant elle-même.

### VIL-INT-ETUD-04 Râtelier à jambes
| Champ | Valeur |
|---|---|
| Fonction | Recevoir les agents de nuit et recharger leurs caisses |
| Matière | Barre d'acier à encoches, 24 alvéoles à lames, rhéostats |
| Cotes (mm) | 3 000 × 500 × 2 100 ; alvéoles 340 × 150 × 240 |
| Liaison | Sur le mur du fond, évent vers la rue pour l'hydrogène |
| Mouvement | Aiguilles d'ampèremètre ; l'agent se pose sur sa béquille, jambes pliées |
| Usure visible | Trois ronds au sol par place, sels blancs sur les lames |
| Son | Pétillement, « toc » de béquille |
| Défaillance | Évent bouché : arc, couvercle soufflé, noms repeints |

Voir le [râtelier des postes](../../energie/poste-de-recharge/ratelier-a-batteries.md), dont il reprend le montage.

### VIL-INT-ETUD-05 Mur des portraits
| Champ | Valeur |
|---|---|
| Fonction | Garder l'image unique de chaque insolvable |
| Matière | Plaques de cuivre argenté dans des glissières de fer |
| Cotes (mm) | Plaque 80 × 100 × 0,5 ; casiers de 50 plaques |
| Liaison | Onze rangs sur les deux cloisons du dépôt |
| Mouvement | Une échelle roulante sur rail |
| Usure visible | Argent jauni ; emplacements vides marqués d'un jeton de sortie |
| Son | Tintement fin quand un tramway passe au-dessus |
| Défaillance | Humidité : la plaque noircit, et la loi tient l'insolvable pour non identifié |

## Trente accessoires
1. Pupitre à livret, pente de 15°.
2. Poinçon de frais à molettes.
3. Presse à plomber.
4. Fil de plomb en bobine.
5. Bande de mandats en rouleau.
6. Perforatrice à levier.
7. Plan de coupure sur tôle à volets.
8. Carillon de relève.
9. Loupe de contrôle des coins.
10. Étalon de profondeur en cuivre.
11. Balance à feuilles de livret.
12. Tableau des 24 alvéoles.
13. Boîte des empreintes de vanne, six carrés.
14. Patins sourds de rechange.
15. Burette d'huile à pivots.
16. Entonnoir à confettis de livret.
17. Caisses saisies, étiquetées, sur étagère.
18. Clés de remontage confisquées, en grappe.
19. Cape saisie, encore marquée d'une vis d'ami.
20. Cloche à balanciers prélevés.
21. Plaques d'iode et boîte à développer.
22. Chiffons de mailles.
23. Numéros d'attente en fer-blanc.
24. Cuvette de vidange de contrôle.
25. Manomètre à main pour vérifier une cuve.
26. Cadran horaire unique, au-dessus du greffe.
27. Grille de guichet à tiroir de 220 × 60.
28. Cornet de parole à clapet.
29. Sémaphore miniature vers le peloton.
30. Tôle : « REPORT NON CONTESTÉ SOUS TROIS JOURS : DÛ. »

## Cinq éléments en mouvement
1. Le soufflet des tubes.
2. Les tiroirs de Clotilde.
3. La bande de mandats qui descend en plis dans un panier.
4. Les vingt-quatre aiguilles.
5. La file : un pas tous les quarts d'heure, et celui qui part parce que son manomètre baisse.

## Sons
Jetons, poinçon, matricules lus, pétillement des caisses, frottement des patins. Aucun sifflet : rien ici ne marche à la vapeur sauf le serpentin, et il se tait.

## Montage
Poser la bascule et sa tringle avant le plancher ; raccorder les tubes ; dresser le caisson autour du meuble ; câbler le râtelier et percer l'évent.

## Pannes et réparation de fortune
Soufflet crevé : un coursier relève les yeux à pied. Courant coupé : on poinçonne à la main, les agents restent pendus, les saisies du matin sautent ; le quartier l'apprend avant l'Étude.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : tiroirs, plaques, glissières. Lumière froide partout, ambre dans le seul caisson (R-V02). Plan idéal : du banc, à hauteur de débiteur, le givre sur la grille au premier plan, Clotilde tiède derrière la vitre.

## Un détail qui raconte
Une place du banc porte 0,2 mm de moins de peinture que les autres, côté porte du greffe. Un vieux porteur y revient chaque jour de chôme depuis deux ans pour un report faux de 1 th. Il repart toujours avant son tour : après trois heures, il a déjà perdu plus que ce qu'il réclame.
