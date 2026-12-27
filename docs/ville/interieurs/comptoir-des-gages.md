# VIL-INT-GAGE : Le comptoir des gages

Constantes : K-A06, K-A07, K-A09, K-N07, K-V04, K-M01, K-M02, K-M05. Règles : R-M01, R-M02, R-M09, R-M10, R-S01, R-S03, R-F02, R-F11.

## Fonction
Prêter des jetons contre un membre, pour dix jours. Un corps sans journée coûte 9 th par jour ([chômage](../../travail/chomage-et-insolvabilite.md)) et le seul bien qu'il puisse détacher sans s'arrêter tout à fait est au bout de son épaule. Ambroise, affranchi (local), tient la maison au bout du quai. Sa roue porte les gages à la vue de la rue : un client qui voit son bras tourner au-dessus de l'eau revient payer.

## Plan coté (mm)

```
  façade reculée de 1 200                              moitié droite sur trois colonnes de fonte
  |  guichet bas, barreaux au pas de 30    ( roue Ø 9 600, axe à 6 600, sous un demi-cercle de verre )
  |  tablette                               moteur 2 kW en pied
  |  étages 3 à 5 : réserves à volets, monte-charge
  ----- quai pavé ------------------------- canal de la Grise --------
        largeur 17 200, profondeur 19 400, hauteur 21 000
```

## Énergie et calcul
**La roue.** 44 clous au pas de 685 sur 30,2 m de tour. Une couronne de 460 dents au module 20 (d = 9 200) est menée par un pignon de 16 dents (d = 320), entraxe 4 760 (K-M02). Elle avance d'un clou toutes les 40 s : un tour en 29 minutes. Un doigt tendu derrière le clou arrête chaque pas, parce que 460 dents ne se divisent pas par 44.

**Le déséquilibre.** Au pire, vingt-deux clous chargés d'un côté à 8 kg (local) valent 176 kg à 3,06 m, soit 5,3 kN·m. Au pignon, avec un rendement de 96 % (K-M04), 200 N·m. La puissance utile en marche reste sous 200 W. Le moteur de 2 kW sur 110 V (K-N07) est pour les matins où la roue est prise dans le givre au-dessus de l'eau (K-V04).

**Chauffage.** Un chaudron ouvert, sous le toit, chauffe de l'eau sans pression et la fait circuler dans les réserves : un accumulateur y vaudrait saisie ([therme et prix](../../societe/economie/therme-et-prix.md)). Sans lui, l'huile des membres gagés fige et la pièce est rendue raide.

**Cinq questions (R-M01).** Source : 110 V et houille. Transformation : réducteur, couronne ; foyer, eau. Mouvement : roue, volets, monte-charge. Rejet : fumée du chaudron, grincement de denture. Entretien : un commis graisse la couronne à la relève, à la spatule.

## Pièces

### VIL-INT-GAGE-01 Roue à double jante
| Champ | Valeur |
|---|---|
| Fonction | Exposer 44 gages et les amener au guichet |
| Matière | Deux jantes de fer rivé, tirants d'acier croisés, moyeu de fonte |
| Cotes (mm) | Ø 9 600 ; écartement des jantes 600 ; arbre Ø 250 sur paliers de bronze ; rivets Ø 20 (K-M06) |
| Liaison | Paliers sur une poutre reposant sur les colonnes du canal |
| Mouvement | 8,2° en 8 s, puis 32 s d'arrêt |
| Usure visible | Vert-de-gris aux paliers, coulures de rouille sous chaque tirant |
| Son | Choc du doigt, gémissement de l'arbre sous le givre |
| Défaillance | Tirant rompu : la jante se voile, la roue s'arrête, personne ne récupère son bras |

### VIL-INT-GAGE-02 Couronne et pignon
| Champ | Valeur |
|---|---|
| Fonction | Entraîner sans à-coup sur un arbre qui fléchit |
| Matière | Couronne d'acier en huit secteurs boulonnés, pignon cémenté, vis sans fin |
| Cotes (mm) | z 460 et 16, module 20 (K-M01) ; denture de 90 ; vis à tête carrée (K-M05) |
| Liaison | Sur la jante arrière ; moteur et réducteur sur un socle de brique, à découvert |
| Mouvement | Pignon à 4,9 tours/min pendant le pas ; la vis retient la roue à l'arrêt |
| Usure visible | Flancs gras et noirs, deux secteurs d'une autre coulée |
| Son | Un grognement de huit secondes toutes les quarante |
| Défaillance | Dent cassée : la roue saute d'un clou, une pièce passe devant le mauvais numéro |

### VIL-INT-GAGE-03 Clou numéroté
| Champ | Valeur |
|---|---|
| Fonction | Tenir un membre sans le marquer |
| Matière | Crochet d'acier forgé, plaque de fer-blanc au numéro, goupille de plomb |
| Cotes (mm) | Crochet Ø 30, portée 200 ; plaque 80 × 50 |
| Liaison | Vissé dans la jante, chaînette de sécurité au moyeu |
| Mouvement | Balancement du membre à chaque pas |
| Usure visible | Laine de laitier autour des prises, huile qui goutte vers le canal |
| Son | Cliquetis des doigts en chapelet |
| Défaillance | Goupille rouillée : le gage tombe à l'eau, Ambroise rembourse le barème et garde le reçu |

### VIL-INT-GAGE-04 Guichet et tablette
| Champ | Valeur |
|---|---|
| Fonction | Recevoir la pièce, compter les jetons |
| Matière | Fer rond, tôle, trébuchet de laiton, tiroir à jetons |
| Cotes (mm) | Barreaux Ø 20 au pas de 30 ; tablette à 1 000, 1 400 × 350 |
| Liaison | Scellé dans la brique, côté pavé |
| Mouvement | Tiroir qui sort de 250 ; volet rabattu à la fermeture |
| Usure visible | Tablette creusée par les coudes, barreaux polis à la hauteur d'un optique |
| Son | Jetons sur le trébuchet, tiroir, volet |
| Défaillance | Fléau du trébuchet faussé : un jeton fourré passe |

## Le barème du gage
Doigt 2 th, caisse 4, optique 13, avant-bras 30, pour dix jours ; 0,1 th par jour et par tranche de 5 th. Un avant-bras coûte 0,6 th par jour, 6 th à l'échéance. Au onzième jour, la pièce passe en vitrine au plein barème, 90 th, avec son matricule. La main qui reste porte moitié moins : le gagiste gagne moins et doit plus. Plaque au guichet : « DIX JOURS. LE ONZIÈME, IL EST VENDU. »

## Métier et dette
Ambroise paie en jetons, que seul un affranchi peut garder sans craindre l'Huissier. Son commis est endetté et graisse la roue pour une journée inscrite. Ambroise a raison sur un point : sans lui, le chômeur vend sa batterie et s'arrête le soir même. Le perdant est celui qui ne revient pas au dixième jour.

## Ce que l'on voit et entend
De loin, une roue plus haute qu'un immeuble de trois étages, où pendent des avant-bras, des chapelets de doigts, des optiques et des caisses, sous un demi-cercle de verre, à moitié au-dessus de l'eau. Au-dessus, le dôme de zinc et la cheminée du chaudron. De près, la file courte, la tablette creuse, le choc du doigt.

## Montage, dans l'ordre
1. Colonnes battues dans le canal. 2. Poutre, paliers, arbre. 3. Jantes montées par quarts au treuil du toit. 4. Tirants tendus en croix jusqu'au faux-rond nul. 5. Couronne, pignon, doigt. 6. Verrière, chaudron, citerne.

## Pannes et réparation de fortune
Courant coupé : la vis tient la roue, on reprend au cric de manivelle, un clou par heure. Givre : purge tiède du chaudron sur le secteur bas. Volet de réserve arraché : tôle de réclame clouée au brai.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : jantes, tirants, denture module 20, rivets. 44 gages tous différents (R-A22). Animation : pas de 8,2°, gages en pendule amorti sur 4 s, volet. Ancres poste `metier=preteur`, file, interaction `gager`, une accroche par clou.

## Un détail qui raconte
Le clou 17 porte depuis deux ans une main de série III dont personne n'a réclamé le reçu. Ambroise ne l'a pas vendue et ne l'a pas décrochée. Il lui graisse les doigts lui-même, le dernier soir de chaque cinquaine.
