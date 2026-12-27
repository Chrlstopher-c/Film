# VIL-INT-ATEL : La cabine des Souffleurs

Constantes : K-M01, K-M02, K-M03, K-M04, K-M05, K-E01, K-E03, K-N06, K-C04. Règles : R-M01, R-M02, R-M05, R-M09, R-M10, R-F02, R-F11.

## Fonction
Changer des pièces sans poinçon et remplir des cuves sans livret, puis disparaître. L'atelier occupe la cabine d'une ancienne grue de halage, engloutie avec son quai de la Grise quand la ville a bâti par-dessus, aux [Galeries](../strates/galeries.md). La cabine repose toujours sur sa couronne pivotante, dans un puits de brique à une seule ouverture. Un quart de tour, et sa porte donne sur le mur : l'[Huissier](../../bestiaire/ordre-et-police/huissier-de-chaleur.md) qui descend trouve une maçonnerie au bout du boyau et, derrière, rien qu'il puisse entendre.

## Plan coté (mm)

```
VUE DE DESSUS                       COUPE
        puits Ø 3400               cheminée dans l'axe, presse-étoupe
      .-''''''''''''-.                     ||
    /   cabine Ø 3000  \           +-------||-------+  poutre et palan
   |   [filetages]      |          |  miroirs  o    |  2600
   |  lampe   (x) corps |= porte   |          corps |
   |  [nourrice]  treuil|  800     +===couronne=====+
    \                  /           ooo galets ooo  Ø 2400
      '-..........-'                  vapeur dans l'axe
```

Intérieur Ø 2 800, hauteur 2 600, plancher de 6 m² en tôle larmée. Le corps à opérer pend **sur l'axe** : quand la salle tourne, il ne se déplace pas, et la greffeuse ne perd ni son alignement ni ses vis.

## Chaleur et lumière
- **Vapeur volée** : un collier de prise sur une Veine à 10 bar (K-N06) alimente la nourrice et un serpentin sous le plancher. Ce que le quartier ne paie pas au compteur, il le paie en « perte de ligne ».
- **Bac d'huile chaude** pour dégripper, sur le même serpentin.
- **Lumière** : deux caisses nickel-fer en parallèle, quatre lampes de 8 W comme celle d'un œil (K-C04), 32 W pendant 18 h. Des miroirs sur bras à rotules portent cette lumière dans les logements de vis. Une lampe de plus coûterait une caisse de plus.

**Calcul de rotation (R-M02).** Cabine chargée 6 t (local) sur galets, roulement 0,012 : F = 706 N à 1,2 m, soit 848 N·m. Couronne dentée de 280 dents, pignon de 14 (au-dessus des 12 de K-M03), module 8 : a = 8 × (280 + 14) / 2 = **1 176 mm** (K-M01, K-M02). Rapport 20, rendement 0,96 : 44 N·m au pignon, 126 N sur une manivelle de 350. Un quart de tour de salle vaut cinq tours de manivelle : **huit secondes**. Le pas d'un Huissier s'entend de bien plus loin.

## Pièces

### VIL-INT-ATEL-01 Couronne de fuite
| Champ | Valeur |
|---|---|
| Fonction | Tourner la porte contre la brique |
| Matière | Couronne de fonte, pignon d'acier, galets à flasques, paliers de bronze |
| Cotes (mm) | d = 2 240 et 112 ; galets Ø 120, 40 pièces |
| Liaison | Couronne scellée au fond du puits ; pignon et manivelle portés par le plancher : on tourne de l'intérieur |
| Mouvement | 90° en 8 s, butée à boudin de fer |
| Usure visible | Un quart de denture poli, les trois autres gris de graisse figée |
| Son | Grondement de meule sous les pieds, choc de butée |
| Défaillance | Galet grippé : la porte s'arrête à mi-course, visible du boyau |

### VIL-INT-ATEL-02 Palan à vis
| Champ | Valeur |
|---|---|
| Fonction | Soulever un corps pour que ses articulations pendent libres |
| Matière | Treuil de halage d'origine, chaîne calibrée, trois sangles de mailles |
| Cotes (mm) | Tambour Ø 200 ; vis à un filet, roue de 40 dents module 4, a = 100 ; charge 200 kg |
| Liaison | Sur la poutre de flèche sciée à ras de la cabine |
| Mouvement | Lent : un tour de manivelle lève 16 mm |
| Usure visible | Vieille plaque de tonnage, maillons neufs au milieu |
| Son | Couinement régulier de la vis |
| Défaillance | Sangle entaillée : le corps tourne et heurte le mur des filetages |

**Calcul.** 196 N·m au tambour, vis à 45 % (K-M04) : 10,9 N·m à la manivelle, 44 N à 250 mm. La vis est irréversible : si l'on fuit en pleine greffe, le corps reste où il est.

### VIL-INT-ATEL-03 Mur des filetages
| Champ | Valeur |
|---|---|
| Fonction | Trouver une pièce qui se visse sur ce corps-là |
| Matière | Crochets de fer, bandes peintes, lisses d'acier |
| Cotes (mm) | 2 200 × 1 900 sur la courbe ; crochets au pas de 110 |
| Liaison | Rivets Ø 10 sur la paroi (K-M06) |
| Mouvement | Les membres pendus oscillent quand la salle s'arrête |
| Usure visible | Matricules limés, un trait de peinture par filet 55° (K-M05) : série III, VII, bâtard |
| Son | Entrechoquement de bras creux à chaque butée |
| Défaillance | Pièce mal classée : filet foiré, deux nuits perdues à retarauder |

### VIL-INT-ATEL-04 Nourrice d'injection
| Champ | Valeur |
|---|---|
| Fonction | Recharger un insolvable et chauffer la salle |
| Matière | Collecteur de fonte, manomètre, soupape plombée d'un plomb copié, joint tournant à presse-étoupe sur l'axe |
| Cotes (mm) | Corps Ø 90 × 400 ; bouche Ø 24, lance de 800 |
| Liaison | Raccord au plancher, sur l'axe de rotation (R-M05 pour le joint) |
| Mouvement | Le presse-étoupe tourne avec la salle ; la soupape tremble |
| Usure visible | Tartre blanc au joint, trois aiguilles de manomètre de rechange |
| Son | Coup sec à l'ouverture, ronflement de cuve qui se remplit |
| Défaillance | Joint soufflé : brouillard, les miroirs s'aveuglent |

**Calcul.** La Veine est à 10 bar, le poste à 16. De 4 à 10 bar, l'eau de la cuve (K-E01) reprend 158 kJ/kg au lieu de 254 : **0,47 kg** de vapeur au lieu de 0,76 (K-E03). On repart d'ici avec 62 % de charge, mais à 10 bar : il reste environ 13 s de pleine force avant les 9 bar (K-E06), le reste en gestes lents. Les clients des Souffleurs se reconnaissent à ce qu'ils s'essoufflent tôt.

### VIL-INT-ATEL-05 Bras à miroirs
| Champ | Valeur |
|---|---|
| Fonction | Porter la lumière là où la tête de la greffeuse ne passe pas |
| Matière | Trois tiges de laiton à rotules, miroirs d'étain poli |
| Cotes (mm) | Portée 900 ; miroirs Ø 140, 90, 40 |
| Liaison | Colliers sur la poutre |
| Mouvement | Poussés du bout d'une pince, ils gardent leur pose |
| Usure visible | Petit miroir piqué, rotule rafistolée au fil |
| Son | Grincement bref de rotule |
| Défaillance | Rotule molle : la lumière descend pendant le serrage |

## Trente accessoires
1. Peigne à deux perçages (pas 22,5 et 30).
2. Jeu de tarauds.
3. Boîte de rondelles triées.
4. Seaux de vis par moule.
5. Étau d'établi à mors de cuivre.
6. Lime à matricules.
7. Poinçon copié.
8. Lampe à souder à huile de houille.
9. Baguettes de brasure.
10. Bac à huile chaude.
11. Chalumeau et poire à soufflet.
12. Burettes de trois huiles.
13. Flexibles lovés et bouchés.
14. Bouchons filetés d'isolement.
15. Romaine qui pèse le corps avant et après.
16. Tôle de masses par matricule.
17. Craie de soufre.
18. Godet à grésil du client.
19. Clés carrées en trousseau.
20. Arrache-goupille.
21. Compas d'épaisseur.
22. Loupe d'horloger montée sur collier.
23. Balancier de rechange sous cloche de verre.
24. Brosse à limaille aimantée.
25. Toile goudronnée pour masquer le hublot.
26. Cordon de la trappe de puits.
27. Cornet d'écoute scellé vers le boyau.
28. Calotte vide qui sert de cuvette.
29. Sabot-semelle de compensation, trois hauteurs.
30. Tôle interdisant de toucher au cahier d'un vivant : « UN CAHIER TOUCHÉ : PLUS DE PORTE. JAMAIS. »

## Cinq éléments en mouvement
1. La salle elle-même, avec le puits de brique qui défile dans l'embrasure.
2. Le corps pendu, qui tourne de quelques degrés sur sa chaîne.
3. Les membres au mur, en pendules désaccordés.
4. L'aiguille de la nourrice.
5. La manivelle d'Alphonse Cinq-Tours, portier, qui doit son nom à la manœuvre et n'en fait pas d'autre.

## Sons
Vapeur étouffée sous des chiffons ; vis de palan ; lime sur laiton ; au cornet, des pas qu'on compte à voix basse ; puis le grondement de la couronne, et le silence exigé de tous, patient compris, qui ferme son volet de diaphragme.

## Montage
Dégripper la couronne, remplacer les galets ; poser le joint tournant avant de piquer la Veine ; éprouver à froid, puis sous 10 bar ; accrocher les miroirs ; classer le stock.

## Pannes et réparation de fortune
Collier de prise fuyard : ligature de fil et mastic, sinon la conduite condense et le Vannier entend. Batteries à plat : on opère à la lueur d'un œil. Couronne bloquée porte ouverte : on tire la toile goudronnée, peinte en joints de brique.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : engrenage module 8, chaîne, membres instanciés avec trois différences chacun. Animation : salle entière sur un pivot, objets suspendus simulés. Plan idéal : caméra fixe dans le boyau ; la porte éclairée glisse et la brique la remplace.

## Un détail qui raconte
Au plancher, une flèche à la peinture marque « porte ». Une deuxième, grattée, indique l'ancienne butée : une nuit, on a tourné dans le mauvais sens et un client a attendu trois heures face à l'ouverture, seul, une jambe en moins.
