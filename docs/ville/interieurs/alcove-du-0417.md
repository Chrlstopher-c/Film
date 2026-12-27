# VIL-INT-ALC : Alcôve du 0417

Constantes : K-E03, K-E08, K-E13, K-E14, K-C01, K-C04, K-T04, K-A09, K-V04. Règles : R-M01, R-M09, R-D04, R-F01, R-F11.

## Fonction
Empêcher un chauffeur de refroidir entre deux quarts. Impasse du Tirant, niche 14, aux [Presses](../strates/presses.md) (local). Le [0417](../../societe/personnages/anselme-0417.md), de quart de 18 h à 6 h, l'occupe de 7 h à 17 h ; Lucienne, calorifugeuse de jour, de 19 h à 5 h. Chacun paie 1 th des 2 que coûte la place (K-A09). Ils se croisent rarement et se parlent par une tôle.

## Plan coté (mm)

```
ÉLÉVATION (de la rue, volet levé)      COUPE (profil)
 2100 +--------[chatière]-----+        fond                rue
      |  bidon       miroir   |         |#|                 ¦
 1550 | o crochet   crochet o |  fente  |#| dosseret        ¦ volet
 1420 |   +---dosseret----+   |         |#| 840 à 1540      ¦ et rideau
      |   |  500 x 700    |   |         |#|                 ¦
  780 |===== banc d'appui ====|         |#|== banc, saillie 200
    0 +---égouttoir--burette--+         +------ 700 --------+
      |<-------- 800 -------->|
```

Niche de brique : 800 large, 2 100 haut, 700 profond. Le 0417 (1,84 m) se tient debout, face à la rue, la cuve contre la grille. La cheminée de fer culmine vers 1,91 m : il reste 190 mm sous la voûte.

## Chaleur et lumière
- **Dosseret** ([ENE-VAP-VEIN-06](../../energie/reseau-vapeur/veines-et-capillaires.md)) : 0,2 kg/h de vapeur, 131 W ([comptage](../../energie/reseau-vapeur/comptage.md)).
- **Sa propre cuve**, et les cloisons tièdes des niches voisines.
- **Lumière** : le jour gris de l'impasse, ou son réverbère, par les trous du rideau ; la lampe ambre de son œil, 8 W (K-C04) ; la lueur rouge sombre du gauche quand le volet est baissé. Aucune flamme.

**Calcul du volet.** Façade 0,8 × 2,1 = 1,68 m². Fuites par les côtés et le fond : 1,5 W/K (local). Deux sources : le dosseret, 131 W, et la cuve, qui cède d'autant moins que la niche est chaude (K-E08). Rideau de cartes seul, 6 W/m²·K, soit 11,6 W/K en tout : 15 °C dans la niche par −9 °C (K-V04). Volet de toile goudronnée doublé de laine de laitier baissé, 1,5 W/m²·K, soit 4,0 W/K : 52 °C, trop près des 60 °C où son régulateur se dérègle (K-T01). Il le baisse donc à mi-hauteur, 7,8 W/K, **26 °C**. Lucienne, la nuit, le ferme : par −25 °C sa niche tient 39 °C.

## Pièces

### VIL-INT-ALC-01 Banc d'appui
| Champ | Valeur |
|---|---|
| Fonction | Prendre une part du poids sans s'asseoir |
| Matière | Tube d'acier sous manchon de cotte de mailles garni de laine de laitier |
| Cotes (mm) | 760 × 80 × 40, paroi 4 ; dessus à 780 ; saillie 200 |
| Liaison | Trois consoles scellées dans la brique, goupilles |
| Mouvement | Manchon qui roule d'un quart de tour quand il se pose |
| Usure visible | Deux creux : un large à droite (lui), un étroit au milieu (Lucienne) |
| Son | Un tintement mat, puis les vérins de genou qui se détendent |
| Défaillance | Console descellée : le banc pique d'un côté, il glisse |

### VIL-INT-ALC-02 Crochets d'épaules
| Champ | Valeur |
|---|---|
| Fonction | Suspendre le tronc, vérins de cheville au repos |
| Matière | Crochet d'acier forgé gainé de cuivre rouge, sur console de fer plat |
| Cotes (mm) | Crochets Ø 16, bec de 60, à 1 420, écartés de 520 ; consoles 40 × 12, saillie 140 |
| Liaison | Une console par cloison, scellée de 200 ; rien ne traverse la niche |
| Mouvement | Basculent à plat contre le mur quand Lucienne entre |
| Usure visible | Gaine fendue, crochet gauche redressé à froid |
| Son | Deux clics à la mise en charge |
| Défaillance | Console descellée : une épaule porte tout, et grince au matin |

**Calcul.** Chaque crochet reçoit 145 × 9,81 / 2 = 711 N à 60 mm : 42,7 N·m. En Ø 12, contrainte 251 MPa, 503 au choc d'un corps qui lâche : au-delà des 235 de l'acier doux (local), il plie. En Ø 16 : 106 et 212 MPa. Ceux-là tiennent ; les anciens, de 12, pendent à un clou, tordus. La console, 40 de haut, ne travaille qu'à 31 MPa.

### VIL-INT-ALC-03 Volet roulant et rideau
| Champ | Valeur |
|---|---|
| Fonction | Retenir l'air tiède, voir sans ouvrir |
| Matière | Toile d'amiante goudronnée, laine de laitier 30, tringle d'acier ; devant, chaînes de cartes perforées |
| Cotes (mm) | 860 × 2 080 ; rouleau Ø 110 |
| Liaison | Deux pitons sous le linteau, cordon à contrepoids de 3 kg |
| Mouvement | Se déroule en quatre secondes ; le rideau oscille de 20 au vent |
| Usure visible | Pièce rivetée à hauteur de clé, goudron craquelé au pli |
| Son | Froissement lourd, cliquetis de cartes |
| Défaillance | Cordon rompu : le volet reste enroulé, la niche retombe à 15 °C |

### VIL-INT-ALC-04 Fente de clé
| Champ | Valeur |
|---|---|
| Fonction | Laisser passer la clé carrée du voisin jusqu'à la nuque |
| Matière | Fourreau de laiton à clapet |
| Cotes (mm) | 120 × 40, à 1 550, à 200 du fond, cloison droite |
| Liaison | Scellé dans la brique, clapet à charnière |
| Mouvement | Le clapet se soulève, la manivelle tourne de l'autre côté |
| Usure visible | Laiton clair sur la lèvre basse, un trait de craie par service rendu |
| Son | Le cliquet du barillet, compté à voix basse |
| Défaillance | Clapet gelé : le voisin frappe au lieu de tourner |

**Calcul.** Un tour de clé rend 45 min (40 tours pour 30 h, K-E14, K-E13). Dix heures immobile coûtent 13,3 tours : il en demande **14**, à 0,74 N·m ([barillet](../../automate/regulateur/barillet-et-remontage.md)).

### VIL-INT-ALC-05 Égouttoir et burette
| Champ | Valeur |
|---|---|
| Fonction | Rattraper l'huile des joints et la rendre buvable ou vendable |
| Matière | Tôle étamée, entonnoir, burette de 100 mL |
| Cotes (mm) | 780 × 660, pente 3°, rebord 15 |
| Liaison | Posé sur quatre rivets en saillie, tiré par une poignée |
| Mouvement | Immobile ; une goutte par minute côté gauche |
| Usure visible | Deux empreintes de sabots, l'une plus sombre (la série III fuit davantage) |
| Son | « Tic » dans la burette, plus aigu à mesure qu'elle se remplit |
| Défaillance | Entonnoir bouché de suie : flaque qui gèle au seuil |

## Trente accessoires
1. Bidon d'eau de tête de 2 L à robinet, pendu à 1 950 (K-T04).
2. Canule coudée vers la couronne.
3. Miroir à queue Ø 80.
4. Tôle de quart à deux écritures.
5. Pointe à graver au bout d'une chaînette.
6. Clé carrée de 9, au clou.
7. Seau de charbon marqué de deux signes.
8. Panier à granulés de rechange.
9. Pot de graisse graphitée.
10. Clé à chapeau.
11. Burette à pouce.
12. Brosse à ailettes.
13. Baguette d'écoute.
14. Peigne de modules, deux lames manquantes.
15. Couverture de laitier rapiécée aux rivets de 3.
16. Cape à deux toiles cousues au fil de fer.
17. Tablier de rechange de Lucienne.
18. Rivet ramassé à l'Étage de Cendre.
19. Estampe d'étain sans matricule lisible, roulée dans un tube.
20. Bande poinçonnée au clou, inachevée.
21. Clou et marteau qui servent à la poinçonner.
22. Tulipe d'échappement de rechange.
23. Trois bagues de flexible en cuivre.
24. Billets de tube pneumatique aplatis.
25. Feuille de livret périmée, percée.
26. Godet à anse pour le grésil d'une visite.
27. Cadran de manomètre sans aiguille, qui sert d'assiette aux vis.
28. Pince à linge de fer pour sécher les chiffons de mailles.
29. Cale de bronze sous le banc.
30. Sifflet de palier à deux tons.

## Cinq éléments en mouvement
1. L'auget sous le purgeur bascule tous les quarts d'heure (50 g).
2. Le balancier derrière le hublot, 2,5 Hz.
3. Le rideau de cartes, dont les points de lumière glissent sur la couverture.
4. La goutte de l'égouttoir.
5. La manivelle du voisin, quatorze tours, avec une pause à huit.

## Sons
Glouglou du serpentin puis claquement du purgeur ; échappement du balancier ; boulons de couture qui font « tac » pendant deux minutes au retour du froid ; coups de Porte en bas ; le quart des voisins à travers la brique.

## Montage
Sceller les consoles et la barre ; poser le dosseret et son auget, essayer sous vapeur ; percer la chatière vers le conduit ; glisser l'égouttoir ; pendre rouleau, puis rideau.

## Pannes et réparation de fortune
Serpentin entartré : le bas reste froid, on inverse la couverture et on tape la plaque au maillet. Chatière givrée : la buée retombe et gèle sur les crochets, on la débouche à la canne. Conduite coupée en Purge : volet, couverture et le dos d'un voisin.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : brique, rivets, chaînes de cartes, gouttes. Niveau : 10 cm sur le banc et la tôle de quart. Amplitudes : rideau 20 mm, auget 25°. Plan idéal : depuis le palier, volet à demi levé, le visage coupé en deux éclairé par ses deux yeux.

## Un détail qui raconte
Sur la tôle de quart, sous l'écriture de Lucienne, « bidon gelé », une seconde main a gravé « rempli ». Les lettres de gauche penchent à l'envers : elles sont de la série III, et le 0417 ne se souvient pas de les avoir faites.
