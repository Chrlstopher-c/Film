# VIL-INT-COUL : La rotonde de coulée

Constantes : K-A08, K-N06, K-N07, K-M01, K-M04, K-V04. Règles : R-M01, R-M09, R-M10, R-S02, R-V02, R-V04, R-F03, R-F11.

## Fonction
Abriter quatre [Matrices](../../bestiaire/machines-de-la-coulee/matrice-de-coulee.md) et leur donner le métal. Trois coulent, la quatrième est à sa toilette : godet refait, coquilles poteyées. Les rôles tournent chaque jour. Une Matrice fait une grappe en 36 min, 40 par jour : trois donnent les **120 corps** quotidiens. Décalées de douze minutes, elles ne demandent jamais deux poches à la fois.

## Plan coté (mm)

```
             fosse I (12 h)
          .-'''  [M]  '''-.          rotonde Ø 16 000, hauteur 9 000
        /                   \        Matrices au rayon 4 500
 IV [M]|     o  (CHEMINÉE)  o |[M] II  colonne Ø 900 au centre
        |     o  potence   o |        4 creusets à 1 500 de l'axe
        \                   /
          '-..   [M]   ..-'  <- porte des corps 2 400
             fosse III          2 niches de séchage, porte à coke
```

La rotonde est une horloge : la potence n'a qu'à tourner, aucun trajet de métal ne dépasse 8 m, et celui qui lève la tête sait quelle fosse vient.

## Chaleur et lumière
- **Creusets** au coke, au centre, tirés par la colonne.
- **Grappes** : 29 MJ rendus par chacune, 13 kW en moyenne par fosse.
- **Soles à braise** sous les coquilles ouvertes.
- **Lumière** : l'orange du métal et des foyers ; des lampes 110 V (K-N07) hautes sous le lanterneau ; au fond, le bleu du quai de refonte par la porte des corps.

**Calcul de tirage.** 120 corps × 9 kg = 1,08 t de coke par jour, 31 GJ, 364 kW moyens. À 12 kg d'air par kilo : 0,16 kg/s de fumées à 500 °C, 0,36 m³/s. Avec 30 m de conduit par -9 °C (K-V04), la dépression vaut 9,81 × 30 × (1,34 − 0,46) = **259 Pa** et la vitesse 14 m/s : 0,03 m² suffiraient. On fore Ø 400, à registre, parce que l'oxyde de zinc du laiton tapisse tout.

**Calcul d'air.** 40 kW de grappes (trois fosses à 13 kW) à évacuer avec 20 K d'échauffement : 1,7 m³/s, pris par des volets bas, rendus au lanterneau.

## La fosse des grands corps
Dix coulées par jour ne passent pas par les Matrices. Ces corps se coulent en châssis de sable, au sol de la halle voisine de la rotonde. Chacun refroidit trois jours dans sa fosse : trente fosses tournent, dont dix se vident chaque matin.

## Pièces

### VIL-INT-COUL-01 Colonne-cheminée à potence
| Champ | Valeur |
|---|---|
| Fonction | Sortir les fumées et porter la poche autour du cercle |
| Matière | Fonte en trois viroles, conduit réfractaire, bras en treillis riveté à chariot |
| Cotes (mm) | Colonne Ø 900, bras 4 500 ; chariot de 1 500 (creusets) à 4 500 (godets) ; paliers au graphite |
| Liaison | Scellée sur massif de brique ; collier tournant à 3 200 |
| Mouvement | 90° en 8 s, poussée par le mouleur, goupille d'arrêt à chaque fosse |
| Usure visible | Quatre encoches matées, colonne bleuie au-dessus du collier |
| Son | Gémissement du palier chaud, coup de goupille |
| Défaillance | Goupille oubliée : la poche dépasse le godet, métal dans la fosse |

**Calcul.** Poche pleine et bras : inertie 3 040 kg·m² ; pour 0,15 rad/s², 456 N·m, soit 114 N à 4 m plus le frottement. Une poussée suffit, sans moteur à gripper.

### VIL-INT-COUL-02 Poche à couvercle
| Champ | Valeur |
|---|---|
| Fonction | Porter 70 kg de laiton sans les refroidir |
| Matière | Creuset d'argile et graphite dans un étrier d'acier, couvercle de terre |
| Cotes (mm) | Ø 320 × 380 ; levier de versée 900 |
| Liaison | Deux tourillons dans l'étrier, loquet de sûreté |
| Mouvement | Bascule de 0 à 100° en douze secondes |
| Usure visible | Bec chargé de scories, couvercle fêlé cerclé de fil |
| Son | Chuintement gras à la versée |
| Défaillance | Tourillon grippé par l'oxyde : versée à secousses, plis dans la paroi |

**Calcul.** À découvert, le bain rayonne 5,8 kW et perd 0,22 K/s ; sous le couvercle, le quart. Sur 16 s de trajet : 1 K.

### VIL-INT-COUL-03 Cuvettes des creusets
| Champ | Valeur |
|---|---|
| Fonction | Fondre quatre charges décalées |
| Matière | Brique réfractaire, grilles de fonte, couvercles à contrepoids |
| Cotes (mm) | Quatre puits Ø 500 × 700, à fleur de sol |
| Liaison | Carneaux vers le pied de la colonne |
| Mouvement | Couvercles levés au pédalier, volutes orange |
| Usure visible | Brique vitrifiée, gouttes de laiton soudées aux margelles |
| Son | Ronflement de tirage, grésil du coke |
| Défaillance | Carneau bouché : fumée dans la rotonde, on coule à l'aveugle |

### VIL-INT-COUL-04 Fosse sèche
| Champ | Valeur |
|---|---|
| Fonction | Recevoir le basculement et tout débordement |
| Matière | Sable sec sur brique, cornière de rive |
| Cotes (mm) | 2 600 × 1 800 × 900 par fosse |
| Liaison | Murs de refend de 1 800 entre fosses |
| Mouvement | Le sable fume où tombe une goutte |
| Usure visible | Galettes de laiton ratissées, sable noirci |
| Son | Un crépitement, puis le râteau |
| Défaillance | Eau de décochage infiltrée : projection de métal, fosse fermée |

L'eau évaporée des coquilles part vers la rigole du côté extérieur ; la pente va toujours du centre au mur.

### VIL-INT-COUL-05 Guérite du compte
| Champ | Valeur |
|---|---|
| Fonction | Sortir les caractères et inscrire chaque matricule au registre de coulée |
| Matière | Tôle, vitre de mica, casiers de caractères d'acier, registre en feuilles de fer-blanc |
| Cotes (mm) | 1 200 × 900 × 2 300 ; casiers de dix |
| Liaison | Adossée à la porte des corps ; tiroir passe-plat vers la rotonde |
| Mouvement | Le tiroir sort un composteur, revient avec le précédent |
| Usure visible | Casier du zéro creusé, registre des doubles rayé à la pointe |
| Son | Tintement des chiffres, coup sec du poinçon |
| Défaillance | Chiffre posé à l'envers : deux corps pour un livret |

Le livret ne s'ouvre qu'à l'[Assembleuse](../../bestiaire/machines-de-la-coulee/assembleuse.md), à 4 200 th (K-A08). Une pièce manquée au décochage n'endette donc aucun nouveau-né : la Fonderie la retient au mouleur, 12 th (local).

## Trente accessoires
1. Pinces à creuset.
2. Écumoire.
3. Ringards.
4. Lingotière pour le reste de poche.
5. Jets sciés en tas.
6. Sacs de coke.
7. Silice en caisson de tôle.
8. Pot de bitume à noyaux.
9. Seau de lait de graphite et goupillon.
10. Broches sur râtelier.
11. Vibreur de décochage.
12. Râteau à sable.
13. Palan à main des grappes.
14. Chariot à grappes vers l'[Assembleuse](../../bestiaire/machines-de-la-coulee/assembleuse.md).
15. Crochets en S.
16. Cloche de douze minutes.
17. Cadran à quatre volets, un par fosse.
18. Pyromètre à verre fumé.
19. Braise d'amorçage en godet.
20. Tabliers de mailles aux patères.
21. Burettes de graphite.
22. Balance à pièces.
23. Gabarit de plan de joint.
24. Brosses à évents.
25. Bac à caractères usés.
26. Coin à décoincer.
27. Couverture d'amiante pour le métal répandu.
28. Burette partagée des mouleurs.
29. Trémie à rebut.
30. Tôle : « FOSSE SÈCHE. RIEN DE MOUILLÉ NE PASSE LA LIGNE. »

## Cinq éléments en mouvement
1. La potence.
2. La Matrice qui se redresse, 90° en 8 s.
3. Les couvercles de creusets.
4. La vapeur du décochage qui monte en colonne vers le lanterneau.
5. Le mouleur à quatre bras, Cyprien, qui graisse d'une paire et pousse de l'autre.

## Sons
Cloche, goupille, versée, sifflement des évents qui s'éteint quand l'empreinte est pleine, double claquement des genouillères, puis tout le monde recule d'un pas.

## Montage
Couler le massif, dresser la colonne ; maçonner carneaux et creusets ; poser les chevalets des Matrices et régler chaque goupille poche vide ; remplir les fosses de sable étuvé.

## Pannes et réparation de fortune
Palier de potence grippé : graphite en poudre soufflé à la canne. Couvercle fendu : plaque de tôle et terre. Courant coupé : on coule à la lueur des creusets, et la guérite note les matricules à la craie, source des doubles.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : brique en couronne, rivets, coulures. Simulation de métal limitée à la versée ; vapeur motivée par fosse (R-V04). Plan idéal : en plongée depuis le lanterneau, le cadran de quatre fosses, une seule orange.

## Un détail qui raconte
La cloche sonne toutes les douze minutes, jour et nuit. Cyprien, hors de la halle, s'arrête douze minutes après un coup de marteau entendu dans la rue, et attend le second. Il n'a aucune came pour cela.
