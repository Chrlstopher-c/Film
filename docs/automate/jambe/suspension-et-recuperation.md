# AUT-JAMBE-SUSPENSION : Chocs, freinage, maintien et récupération

## 2. Fonction
La suspension reçoit les talons, arrête le genou droit avant qu'il ne cogne, empêche un 0417 immobile de s'affaisser, et tient le compte, joule par joule, de ce que la marche rend.

## 3. Principe et calculs
**Choc du talon droit.** Vitesse verticale 0,3 m/s (local), course 8 mm : E = ½ × 145 × 0,3² + 145 × 9,81 × 0,008 = 17,9 J. Pour un ressort linéaire, F = 2E / x = 4,5 kN, trois fois le poids. Huit rondelles élastiques Ø 50 en série (1,05 mm chacune sous 4,8 kN, local) donnent 8,4 mm.

**Freinage du genou.** Jambe et sabot : inertie 0,54 kg·m² (local) autour du genou, lancés à 300°/s : 7,4 J à éteindre sur les 15 derniers degrés. Couple 28 N·m, force 630 N au levier de 45 mm. L'huile passe par un trou : Δp = F / A = 7,8 bar sur 804 mm². Vitesse au trou v = √(2Δp / ρ) = 42 m/s (ρ = 880, local) ; débit 189 mL/s ; section Q / (0,6 v), soit un orifice de Ø 3,1 mm. La chaleur reste dans l'huile (R-M01, rejet) et s'évacue par le corps de laiton.

**Affaissement à l'arrêt.** Robinet fermé, le genou droit cède d'environ 0,8° par minute (voir [genou](genou.md)) : 24° en une demi-heure. Le crochet de station arrête cela. À froid, sans pression, la gauche reste debout sur son point mort ; la droite, crochet ouvert, descend lentement. Un 0417 mort penche à droite.

**Bilan de récupération par foulée.**

| Poste | Reçu (J) | Rendu (J) |
|---|---|---|
| Lames droites | 15,5 | 13,2 |
| Boudin gauche | 14,1 | 8,5 |
| Boîte à ressort du genou gauche | 9,9 | au plus 9,9, vers la même jambe |
| Remontage | 0,012 | 0,0094 au barillet |
| Talons et orifice | environ 30 | 0, tout en chaleur |

Aucune ligne ne rend plus qu'elle ne reçoit (R-M04). Les deux chevilles épargnent 22 J par foulée ; sans elles il faudrait ajouter près d'un quart aux 92 J d'huile.

## 4. Pièces

### AUT-JAMBE-SUSPENSION-01 Pile de talon droite

| Champ | Valeur |
|---|---|
| Fonction | Étaler le choc du posé |
| Matière | Acier à ressort, goupille centrale, coupelle de bronze |
| Cotes (mm) | 8 rondelles 50 × 25,4 × 2, hauteur libre 27 (local) |
| Liaison | Logée dans le talon du sabot, couvercle à deux vis fendues |
| Mouvement | 8 de course à chaque pas droit |
| Usure | Cercles brillants sur les portées, graisse grise expulsée |
| Son | Le corps du CLAC : un coup sec et court |
| Défaillance | Rondelle rompue : bruit de vaisselle, choc qui remonte au hublot |

### AUT-JAMBE-SUSPENSION-02 Matelas de talon gauche

| Champ | Valeur |
|---|---|
| Fonction | Même rôle, procédé ancien |
| Matière | Cotte de mailles d'acier roulée et pressée dans un godet de fer |
| Cotes (mm) | Ø 70, épaisseur 25, écrasement 5 |
| Liaison | Sertie sous une plaque rivetée |
| Mouvement | Se tasse ; amortit par frottement des anneaux, sans rien rendre |
| Usure | Anneaux aplatis, poudre de rouille au bord |
| Son | Bruit étouffé de chaîne sous le CLONK |
| Défaillance | Tassement définitif : la jambe gauche raccourcit de 4 et la boiterie s'aggrave |

### AUT-JAMBE-SUSPENSION-03 Orifice de fin de course

| Champ | Valeur |
|---|---|
| Fonction | Freiner la jambe avant la butée |
| Matière | Pastille de bronze percée, pointeau d'acier, clapet à bille |
| Cotes (mm) | Trou 3,1 ; bille 6 ; pointeau au pas de 0,5 |
| Liaison | Vissée dans le fond du vérin droit ; le piston masque le grand passage sur les 15 derniers degrés |
| Mouvement | La bille laisse l'huile libre au retour |
| Usure | Bord du trou arrondi : freinage qui faiblit de mois en mois |
| Son | Sifflement montant à l'image 37 |
| Défaillance | Trou bouché : genou bloqué avant d'être tendu ; trou élargi : cognement |

### AUT-JAMBE-SUSPENSION-04 Matelas de butée gauche

| Champ | Valeur |
|---|---|
| Fonction | Recevoir la jambe qui revient sur son point mort |
| Matière | Tresse de fil d'acier sur enclume de fer |
| Cotes (mm) | 30 × 30 × 12 |
| Liaison | Boulonné au longeron de cuisse, cales de réglage |
| Mouvement | Écrasement 2 ; fixe l'hyperextension à 2° |
| Usure | Tresse qui s'effiloche, brins hérissés |
| Son | « Poc » à l'image 22 |
| Défaillance | Tresse perdue : la jambe passe à 6°, le genou semble casser à l'envers |

### AUT-JAMBE-SUSPENSION-05 Crochet de station

| Champ | Valeur |
|---|---|
| Fonction | Tenir le genou droit tendu sans compter sur le robinet |
| Matière | Crochet d'acier, gâche de bronze |
| Cotes (mm) | Crochet à 60 de l'axe, prend 1,5 kN pour 90 N·m |
| Liaison | Axe sur la cuisse, ressort, tirette à anneau sur le flanc |
| Mouvement | Armé à la main, saute dès que le robinet se rouvre |
| Usure | Anneau poli par le geste, gâche matée |
| Son | Clic franc, celui d'un chauffeur qui compte rester |
| Défaillance | Ressort mort : le crochet bat contre la jambe en marchant |

### AUT-JAMBE-SUSPENSION-06 Réservoir de compensation

| Champ | Valeur |
|---|---|
| Fonction | Absorber la différence de volume des vérins à tige en dérivation |
| Matière | Tube de laiton, piston à ressort, voyant de verre |
| Cotes (mm) | Ø 50 × 100, 0,15 L pris sur les 1,4 L (K-H09), soupape de retour, purge (R-M10) |
| Liaison | Derrière le bassin, deux colliers ; tuyaux de cuivre avec vannes d'isolement |
| Mouvement | Piston qui respire de 8 à chaque foulée |
| Usure | Voyant bruni, coulure sous la purge |
| Son | Gargouillis quand l'air est entré |
| Défaillance | Niveau bas : la hanche aspire de l'air, les pas deviennent saccadés |

## 5. Montage dans l'ordre
1. Empiler les rondelles par la goupille, fermer le talon.
2. Sertir le matelas gauche, peser le 0417 sur chaque sabot et caler les longueurs.
3. Visser l'orifice, régler le pointeau jambe pendante : arrêt sans choc.
4. Poser les matelas de butée et le crochet.
5. Remplir le réservoir, purger point haut, contrôler au voyant.

## 6. Pannes et réparation de fortune
- Orifice bouché : souffler à l'envers, passer un fil de cuivre sans élargir.
- Matelas gauche tassé : glisser une plaque de fer de 4 sous le godet.
- Crochet cassé : une goupille passée dans les deux longerons, à ôter avant de repartir, sinon elle se cisaille.

## 7. Pour la 3D
Rondelles, mailles et tresse par les [générateurs](../../production/pipeline/generateurs-parametriques.md). Animer 8 mm d'écrasement au talon droit et 5 au gauche, sur deux images. Aucune vapeur sur les jambes (R-V04, R-M05). Voir le [plan de graissage](../entretien-et-pannes/plan-de-graissage.md) et le [catalogue des pannes](../entretien-et-pannes/catalogue-des-pannes.md).

## 8. Un détail qui raconte
L'anneau de la tirette est le seul laiton brillant de toute la cuisse. À chaque halte, avant de poser sa pelle, le 0417 le tire sans regarder. Les jours où il oublie, ses voisins de chauffe le voient pencher et le lui disent.
