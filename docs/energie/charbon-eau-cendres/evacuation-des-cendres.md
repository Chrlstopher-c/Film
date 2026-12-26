# ENE-FLUX-CENDRE Évacuation des cendres

Sous-système : [charbon, eau et cendres](README.md). Constantes : K-N02, K-N03, K-V02, K-V03, K-G02, K-M01, K-M02, K-M05, K-A03. Règles : R-M02, R-M03, R-M08, R-M09, R-F03, R-F09, R-S01, R-D06.

## 1. Fonction

Sortir de dessous les grilles 576 t de cendre par jour (K-N03), 24 t par heure, sans laisser entrer d'air froid au foyer, puis leur trouver une place. La ville ne l'exporte pas : porter de la cendre hors de la Cuvette brûlerait du charbon pour rien.

## 2. Principe et calcul

| Fraction | Part | Par jour | Destin |
|---|---|---|---|
| Mâchefer et cendre de grille | 80 % (local) | 461 t | éteint, concassé, vendu |
| Cendre volante captée aux [chambres à poussière](../../energie/chaudiere-mere/cheminees-et-tirage.md) | 70 % des 115 t volantes | 81 t | vendue |
| Cendre volante échappée | le reste | 35 t | sept cheminées (K-V03), puis les toits |

La compagnie pèse 576 t à la grille et facture 576 t aux [briqueteries](../../economie-mondiale/matieres-premieres-et-routes.md). Elle en livre 541. Les briquetiers paient 14 000 t de fumée par an (K-G02).

**Extinction.** Refroidir 19 t/h de 800 à 80 °C libère environ 3,8 MW : 6 t/h d'eau partent en vapeur, 3 t/h restent dans la cendre. On prend 9 m³/h d'eau brute au canal, hors de l'appoint traité.

**Le sol monte.** Les briquetiers criblent leur achat et revendent le gros grain à la voirie. L'[Étage de Cendre](../../ville/strates/etage-de-cendre.md) a gagné 1,8 m depuis l'an 0, **1,9 cm par an** en moyenne, par recharges de mâchefer sous les dalles. La voirie ne recharge pas tout à la fois : chaque année, 0,5 km² de rue dallée sur 4 (local) monte de 15 cm. Cela fait 75 000 m³, 97 500 t tassées à 1,3 t/m³, soit 244 t par jour sur un an de 400 jours : un peu moins de la moitié de la cendre vendue. Le reste part en briques, qui reviendront en gravats.

**Les galeries.** Entre cendriers et quai, à −12 m, la cendre passe par des galeries carrées de 1,1 m, où le [Fouisseur](../../bestiaire/rampants/fouisseur-de-cendre.md) tient juste. La fosse sous chaque [grille](../../energie/chaudiere-mere/foyers-et-grilles.md) ne laisse qu'un peu plus de trois heures pour déboucher. À chaque quart de 12 heures, 144 cendriers ratissent, débourrent et chargent ([métiers](../../travail/cinquante-metiers.md)).

## 3. Pièces

### ENE-FLUX-CENDRE-01 Le sas à deux clapets

| Champ | Valeur |
|---|---|
| Fonction | Vider la fosse sous grille sans ouvrir le foyer à l'air |
| Matière | Fonte réfractaire, clapets à contrepoids, joint de tresse d'amiante |
| Cotes (mm) | Deux clapets de 700 × 700 distants de 1 200 ; trémie de 1,5 m³ |
| Liaison | Bride boulonnée sous la fosse à cendre de la grille |
| Mouvement | Une came interdit les deux clapets ouverts ensemble ; un cycle en quelques minutes |
| Usure visible | Contrepoids bleui, coulures vitrifiées aux charnières |
| Son | Deux coups sourds, toujours dans le même ordre |
| Défaillance | Mâchefer pris dans le clapet haut : l'air aspiré siffle et la grille refroidit |

### ENE-FLUX-CENDRE-02 Le bac à raclettes

| Champ | Valeur |
|---|---|
| Fonction | Noyer la cendre et la tirer hors de l'eau |
| Matière | Auge de fer, deux chaînes de fonte d'acier, raclettes boulonnées |
| Cotes (mm) | Auge 1 000 × 800 ; raclettes tous les 600 ; rampe de sortie à 30° |
| Liaison | Sous le sas, joint à eau : le bord du clapet trempe dans le bac |
| Mouvement | 0,1 m/s ; l'égouttage se fait dans la rampe |
| Usure visible | Raclettes usées en biseau, dépôt blanc à la ligne d'eau |
| Son | Grésillement continu, chaîne qui frotte |
| Défaillance | Chaîne rompue : le bac se remplit et le sas ne peut plus s'ouvrir |

### ENE-FLUX-CENDRE-03 Le concasseur à deux cylindres

| Champ | Valeur |
|---|---|
| Fonction | Ramener les blocs vitrifiés à la taille d'un boulon |
| Matière | Cylindres d'acier à dents rapportées, roues de synchronisation sous carter |
| Cotes (mm) | Cylindres Ø 560 à axes écartés de 600, jour de 40 ; deux roues z 75, module 8 (K-M02) |
| Liaison | En tête de rampe ; un palier coulisse contre un ressort |
| Mouvement | 20 tours/min, en sens contraires (R-M03), 0,6 m/s à la prise |
| Usure visible | Dents en dôme, une rangée plus neuve |
| Son | Craquements de porcelaine brisée, gong quand un fer passe |
| Défaillance | Boulon avalé : le ressort cède, le bloc tombe entier, puis le palier revient |

### ENE-FLUX-CENDRE-04 La goulotte de retour

| Champ | Valeur |
|---|---|
| Fonction | Charger la cendre dans les bennes qui redescendent à vide |
| Matière | Tube carré d'acier, manche en cotte de mailles, registre à levier |
| Cotes (mm) | 500 × 500 ; manche de 2 000 |
| Liaison | Silo à cendre au niveau des cendriers, à −12 m, au-dessus d'une halte de la rampe |
| Mouvement | La manche descend dans la benne, 18 t en moins d'une minute |
| Usure visible | Mailles grises raidies, quais sous la goulotte enterrés |
| Son | Chute molle, puis le levier qui claque |
| Défaillance | Cendre trop mouillée qui colle et tombe d'un bloc : essieu faussé |

Le [convoi à crémaillère](../../bestiaire/rouleurs/convoi-minier.md) redescend à vide trente fois par jour. Il s'arrête à la halte et emporte les 541 t jusqu'aux fosses, où les briquetiers attendent : aucun rouleur de plus, aucune noria pour monter, mais une houille qui arrive salie de cendre.

### ENE-FLUX-CENDRE-05 La borne de niveau

| Champ | Valeur |
|---|---|
| Fonction | Fixer la hauteur légale de la rue |
| Matière | Poteau de fonte vissé à un pieu, bagues de laiton |
| Cotes (mm) | Ø 150 ; une bague tous les 150, douze depuis l'an 0 |
| Liaison | Scellée aux carrefours ; la bague est boulonnée en saison des Purges, avant la recharge |
| Mouvement | Aucun ; la rue monte le long d'elle |
| Usure visible | Bagues basses disparues sous les dalles, bague haute neuve |
| Son | Coups de clé le jour de la pose |
| Défaillance | Borne penchée par un affaissement : un quartier paie pour une rue qui n'a pas monté |

### ENE-FLUX-CENDRE-06 Le seuil à vis

| Champ | Valeur |
|---|---|
| Fonction | Relever l'entrée d'une porte avec la rue |
| Matière | Dalle de fonte striée sur deux vis d'acier à filet de 55° (K-M05) |
| Cotes (mm) | Dalle 1 100 × 400 ; vis Ø 40, pas 15 |
| Liaison | Écrous de bronze scellés dans les jambages |
| Mouvement | **Dix tours de clé à chaque recharge**, tous les huit ans environ ; le linteau, lui, ne bouge pas |
| Usure visible | Filets découverts comptant les recharges, dalle creusée au milieu |
| Son | Gémissement des deux vis qu'on tourne à tour de rôle |
| Défaillance | Vis grippée par la cendre : l'eau de fonte entre chez l'habitant |

Après deux recharges, une porte de 2,0 m n'en fait plus que 1,7. Les grands corps baissent la tête, puis déménagent ou paient la réfection du linteau, 40 th (local).

## 4. Montage

1. Percer la galerie, pente vers le puisard.
2. Poser le bac, mettre en eau, puis accrocher le sas.
3. Caler le concasseur, roues calées dent contre creux.
4. Accrocher le silo et sa goulotte au-dessus de la halte, vanne d'isolement en tête (R-M08).
5. Sceller la borne avant de dresser la moindre porte du carrefour.

## 5. Pannes et réparation de fortune

- **Sas bloqué** : ringard par la porte de visite, clapet bas fermé et cadenassé.
- **Chaîne rompue** : maillon de secours à goupilles ; en attendant, on pelle au tombereau.
- **Galerie bouchée** : le Fouisseur ; s'il est loin, un cendrier encordé, qui creuse couché.
- **Manche crevée** : ligature de fil de fer et tôle roulée, le temps d'une rotation.

## 6. Pour la 3D

- Générateurs : chaîne à raclettes, cylindres dentés, vis et écrous, bagues de borne (R-P04).
- Détail : bornes et seuils décalés le long d'une rue à 100 m ; clapets et raclettes à 3 m ; bagues poinçonnées à 10 cm.
- Animation : vapeur au bac seulement, bouffée grise à la goulotte, roues du concasseur opposées.
- Plan idéal : un grand chauffeur plié sous un linteau, une petite coulée passant droit.

## 7. Un détail qui raconte

L'arrêté est embouti sur tôle à chaque carrefour : « SEUIL SOUS LA BAGUE : AMENDE 40 TH. » L'amende va au livret ([dette](../../societe/economie/livret-et-calcul-de-la-dette.md)). À l'Étage de Cendre, on juge une porte à ses filets découverts, et un voisin qui laisse les siens briller neufs vient d'arriver ou vient de payer. Une vieille Ouvrée n'a pas tourné sa vis depuis quatre recharges : sa porte est à 0,6 m sous la rue, on y descend trois marches de tuiles, et les [Huissiers](../../bestiaire/ordre-et-police/huissier-de-chaleur.md), trop raides pour les marches, n'entrent pas.
