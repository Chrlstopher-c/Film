# BES-ROUL-PORT La porteuse de vapeur

## 1. Nom, famille, code

Porteuse de vapeur. Famille : [Rouleurs](README.md) (K-B04). Code `BES-ROUL-PORT`.

## 2. Métier, et pourquoi cette forme

Un [poste](../../energie/poste-de-recharge/README.md) sert neuf corps actifs (K-P06), qui y font la file, et il ne se déplace pas. Un corps immobile dehors a 2 h 40 avant d'être froid (K-E09). La porteuse va à lui : c'est un poste de recharge sur quatre roues, sans foyer, rempli sous l'Artère au col de recharge. Elle n'emporte que de l'eau très chaude et un bras, si bien que sa silhouette est une cuve et une lance (R-B03). Elle vend au prix de la borne et ajoute le trajet. Sur sa plaque : « 1 TH LE KILO. 0,4 LE DÉPLACEMENT. »

## 3. Silhouette

Une gélule rivée couchée sur quatre roues, le museau plus bas que la croupe. Sur le dos, un bras de cuivre replié en trois, le bec en l'air. Sur le flanc côté rue, un cadran large comme une poêle.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Longueur, largeur, hauteur | 3,4 × 1,5 × 2,3 m (local) |
| Masse | 2,3 t pleine (local) |
| Eau accumulée | 1 000 kg à 20 bar, 212 °C |
| Vapeur à vendre, de 20 à 16,3 bar | 23,6 kg |
| Contenu d'un plein | 22 injections et un tour de quartier |
| Puissance de pointe au moteur | 1,9 kW (local) |
| Vitesse | 1,8 m/s |
| Perte à chaud, à −9 °C | 0,9 kW |
| Recharge au col | 5 min 30 |

**Ce qu'elle peut vendre.** Un client arrive à 4 bar et repart à 16 (K-E01, K-E02). La source doit donc rester au-dessus de 16,3 bar. De 20 à 16,3 bar, l'eau se vaporise d'elle-même : 1 000 × (1 − exp(−45,6 / 1 910)) = 23,6 kg (tables, local, même calcul que le [tampon du poste](../../energie/poste-de-recharge/alimentation-du-poste.md)). Chaque injection livre 0,76 kg utiles et en coûte 1 (K-P08, K-E03) : 22 kg pour 22 clients.

**Le tour.** Roulement 0,025 sur cendre tassée (local) : 2 300 × 9,81 × 0,025 = 564 N, 613 avec les transmissions. La file intérieure fait 377 m : 231 kJ, soit 1,8 kg de vapeur à 35 Wh le kilo (K-E03, K-E04). Avec les 22 clients, 23,8 kg demandés pour 23,6 : le compte du plein est juste, sans rien pour attendre.

**L'attente.** 7,2 m² de cuve sous 100 mm de laine de laitier perdent 0,9 kW, soit 1,7 kg de vapeur à l'heure. Chaque heure loin du col lui retire près de deux clients. Les 22 injections seules durent 55 minutes (K-P02) : en tournée réelle, les deux derniers servis n'ont qu'une charge incomplète.

**Demi-charges.** Sous 16,3 bar elle peut encore servir, jusqu'à 10 bar, des charges partielles. Le client paie ce qui passe et forcera moins longtemps (K-E06). Pendant une coupure de quartier, c'est tout ce qui reste.

**Dette.** Le col lui facture le plein au barème du poste : 23 kg utiles, 30 th (local, d'après K-P08). Vingt-deux clients en rapportent 22. Sous vingt déplacements payés à 0,4 th par plein, elle perd de l'argent à chaque tour, avant les 3 th d'intérêts du jour (K-A06). Les corps qui refroidissent sont sa marge. La rue l'a compris et la regarde ralentir devant les alcôves sans lanterne.

**Cinq questions (R-M01).** Source : l'Artère, par le col. Transformation : détente dans deux cylindres et un multiplicateur d'huile. Mouvement : essieu arrière, lance. Rejet : purge en nuage, chaleur de la cuve, eau de condensation. Entretien : le remiseur pour les tresses, elle pour sa purge, matin et soir.

## 5. Anatomie

### BES-ROUL-PORT-01 Cuve à museau bas

| Champ | Valeur |
|---|---|
| Fonction | Garder 1 000 kg d'eau sous pression |
| Matière | Viroles d'acier rivées, fonds bombés, laine de laitier, chemise de tôle |
| Cotes (mm) | Ø 900 × 2 100, tôle 12 ; rivets Ø 20 au pas de 60 (K-M06) ; calorifuge 100 |
| Liaison | Deux berceaux sur le châssis, inclinaison de 4° vers l'avant, berceau arrière glissant |
| Mouvement | Fixe ; l'eau ballotte au freinage |
| Usure | Laine crevée au flanc, à hauteur de dos ; coulures de tartre sous les trous de visite |
| Son | Grondement d'eau à chaque arrêt, tic de tôle qui refroidit |
| Défaillance | Couture qui pleure : filet sifflant sous le ventre, clients qui reculent |

Contrainte : 19 bar effectifs × 900 / (2 × 12) = 71 MPa, 102 au joint rivé à 70 % (local). La pente met la prise de vapeur, à l'arrière et en haut, loin de l'eau qui se rue vers l'avant quand elle freine, et fait descendre les boues à la purge du museau (R-M10). Là où la laine a crevé, il reste 25 mm : la tôle y est à 34 °C, sous les 60 °C qui dérèglent une tête (K-T01). On s'y adosse, et la perte monte d'un quart de kilo à l'heure.

### BES-ROUL-PORT-02 Lance à trois rotules

| Champ | Valeur |
|---|---|
| Fonction | Porter la vapeur jusqu'à la bouche du client |
| Matière | Tube de cuivre, rotules de bronze à presse-étoupe, tête à baïonnette d'acier |
| Cotes (mm) | Trois segments de 1 400 ; tube Ø 18, paroi 2 ; portée 4 000 ; bouche Ø 24, ergots Ø 6 |
| Liaison | Pied de lance sur le dôme arrière, vanne d'isolement dessous (R-M08) ; repos en Z sur deux fourches |
| Mouvement | Se déplie en 6 s par trois vérins d'huile, puis la bague tourne de 60° |
| Usure | Gorges brunes aux rotules, cône de laiton marqué par les ergots |
| Son | Trois clics de baïonnette, chuintement d'une tresse lâche |
| Défaillance | Tresse cuite : jet à la rotule du milieu, à hauteur de tête |

La vapeur ne franchit une articulation que chez les Ouvrés de plus de 2 t (R-M05) : elle en pèse 2,3 pleine. À 16 bar, la bouche repousse la lance avec 924 N ; les deux ergots les tiennent à 16 MPa de cisaillement. L'huile des vérins vient d'un multiplicateur 10:1 alimenté à 8 bar effectifs (K-H02, K-H01).

### BES-ROUL-PORT-03 Train moteur arrière

| Champ | Valeur |
|---|---|
| Fonction | Rouler et démarrer en charge |
| Matière | Deux cylindres de fonte, tiroirs de bronze, bielles et manivelles d'acier |
| Cotes (mm) | Alésage 60, course 100 ; pignon z 20 et roue z 60, module 4, entraxe 160 (K-M01, K-M02) ; roues Ø 800 |
| Liaison | Cylindres sous la croupe, roue dentée calée sur l'essieu arrière, train à découvert (R-M02) |
| Mouvement | Vilebrequin à 129 tours/min, essieu à 43, en sens inverse (R-M03) |
| Usure | Dents polies, graisse noire chargée de cendre |
| Son | Quatre échappements courts par tour, claquement d'une bielle au coussinet lâche |
| Défaillance | Dent cassée : elle avance par à-coups et arrête toute la file derrière elle |

Démarrer à 0,15 m/s² exige environ 960 N. À 8 bar effectifs, les cylindres en donnent 970 à la jante.

### BES-ROUL-PORT-04 Manomètre et soupapes

| Champ | Valeur |
|---|---|
| Fonction | Dire au passant ce qui reste, protéger la cuve (R-M10) |
| Matière | Cadran émaillé sous verre, tube de Bourdon, deux soupapes de laiton à ressort |
| Cotes (mm) | Cadran Ø 250, 22 entailles entre 16,3 et 20 bar ; soupapes tarées à 21 bar (local) |
| Liaison | Cadran vissé au flanc côté rue ; soupapes sur le dôme |
| Mouvement | L'aiguille descend d'une entaille par injection |
| Usure | Verre rayé au niveau de la dernière entaille, où les clients posent le doigt |
| Son | Chuchotement de soupape au sortir du col |
| Défaillance | Aiguille collée : elle promet des injections qu'elle n'a plus |

### BES-ROUL-PORT-05 Pointeau et purge

| Champ | Valeur |
|---|---|
| Fonction | Doser le débit et chasser l'eau de la lance |
| Matière | Corps de bronze, aiguille d'acier, volant de laiton, robinet à gobelet de cuivre |
| Cotes (mm) | Siège Ø 6, course 5, volant Ø 70 ; purge Ø 4 |
| Liaison | Au pied de lance, manœuvré par la porteuse au bout d'un câble |
| Mouvement | Ouverture progressive pendant les 150 s de l'injection (K-P02) ; purge 2 s avant, 2 s après |
| Usure | Vert-de-gris sous la purge, langue de glace sur la roue |
| Son | Note qui monte à mesure qu'elle ouvre |
| Défaillance | Aiguille rayée : la fuite continue lance repliée et le compte tourne pour elle |

### BES-ROUL-PORT-06 Tringle de rang

| Champ | Valeur |
|---|---|
| Fonction | Tenir quatre places d'attente sans dispute |
| Matière | Tringle de fer, quatre jetons de laiton coulissants, plaque emboutie |
| Cotes (mm) | Tringle 600 ; jetons Ø 40 ; plaque 400 × 120 |
| Liaison | Vissée le long du flanc, au-dessus de la laine crevée |
| Mouvement | Chaque client servi, les jetons avancent d'un cran sous la main |
| Usure | Jeton de tête doré, les trois autres noirs |
| Son | Glissement, butée |
| Défaillance | Jeton perdu : le quatrième jure qu'il était troisième |

## 6. Expression

Quatre canaux (R-B05) : **soupape** qu'elle tape par coups brefs, **museau** qu'elle baisse ou relève sur ses ressorts, **bec** de la lance qui pivote en l'air, **aiguille** qu'elle ne commande pas et que tout le monde lit.

- **Peur** : lance serrée sur le dos, purge ouverte, elle s'entoure de blanc.
- **Joie** : le plein juste fait, deux coups de soupape et le bec qui hoche.
- **Fatigue** : museau presque au sol, aiguille au bas des entailles, elle file vers le col sans regarder les bras levés.

## 7. Comportement et vie sociale

Elle sort à 5 h 30 et à 17 h 30, et sur appel au timbre d'un poste. Elle parle par coups de soupape, qu'on compte comme les coups d'un tuyau. Arrêtée pour un client, elle ferme la file, et 22 clients font 55 minutes d'arrêt cumulé : le [triporteur](triporteur.md) et la [citerne](citerne.md) attendent derrière. Vide, elle se range sous le col, dont le surpresseur bat 330 fois pour lui rendre ses 23 kg. Un corps froid qui n'a pas de payeur ne la fait pas venir. Appelée trop tard, coincée derrière plus lent qu'elle, elle facture quand même les 0,4 th.

## 8. Trois individus

- **Vingt-Trois** : un soir sans vent, elle a servi vingt-trois clients sans quitter le col. Le quartier lui en demande autant chaque jour et la traite de menteuse à vingt-deux.
- **La Perche** : sa lance porte un segment de 40 cm de plus, récupéré sur un poste démonté, et atteint les coursives. Elle ne se replie plus à fond et a décapité deux lanternes.
- **Tardive** : arrivée après le fourgon pour un voisin d'alcôve, elle a réclamé ses 0,4 th à la [Porte](../fixes/portes-et-concierges.md) qui l'avait appelée. La Porte paie depuis, et ne l'appelle plus.

## 9. Pannes et mort

Tresse de rotule cuite, aiguille collée, gel du gobelet de purge. Restée deux jours sans col, elle tombe sous 4 bar et ne bouge plus : on la tire. Une cuve ouverte à 212 °C ébouillante la rue entière, d'où les épreuves à froid à 30 bar (local). À la [refonte](../machines-de-la-coulee/presse-de-refonte.md), la lance est sauvée la première, puis remontée sur une autre cuve.

## 10. Pour la 3D

- Générateurs : rivets, tubes et brides, engrenages module 4 ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04). 65 000 triangles au plus.
- Cycles : repos (soupape, purge), marche (avance = 1, roues en rotor, bielles), travail (la lance se déplie en 6 s et s'emboîte), parle (coups de soupape), froid.
- Ancres : prise_vapeur, file rangs 0 à 3, interaction action='injection', regard.
- Plan idéal : aube, de trois quarts avant ; quatre dos contre la laine crevée, l'aiguille qui perd une entaille, la lance qui revient se plier.
