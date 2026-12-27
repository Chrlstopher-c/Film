# VIL-INT-TIEDE : La tour tiède

Constantes : K-E08, K-E09, K-E13, K-N06, K-V02, K-V04. Règles : R-M01, R-M09, R-M10, R-S01, R-F02, R-F03, R-F11.

## Fonction
Refroidir l'eau des bains. Les bains voisins envoient 12 m³ à l'heure à 42 °C (local) ; l'eau descend douze gradins de tôle, tiédit l'air, repart à 22 °C. L'ouvrage est devenu un abri : une trentaine d'[insolvables](../../societe/factions/insolvables.md) vivent contre ses parois tièdes, parce qu'un corps laissé à l'arrêt dehors gèle en 2 h 40 (K-E09).

## Plan coté (mm)

```
 face +X : entrée basse, pompe à balancier de 3 000, niches sur trois rangs
 façade : deux montants jumelés à x −2 400 (pylône du rail aérien) ; persiennes tordues
   gouttière haute  ==>  12 gradins de tôle  ==>  bâche basse  ==>  retour aux bains
      fût évasé, 25 200 de haut, cheminée en tête, emprise 8 800 × 12 000
```

## Énergie et calcul
**La chaleur cédée.** 12 000 kg d'eau à l'heure qui perdent 20 K : 279 kW. L'air entre à −9 °C (K-V04) et sort à 20 °C saturé : environ 4,5 kg par seconde. Sur 20 m de fût, l'écart de densité donne 28 Pa, assez pour le tirage sans ventilateur. 210 kg d'eau s'évaporent à l'heure et font le panache ; le reste de la chaleur chauffe l'air.

**La pompe.** Élever 12 m³ à 22 m demande 720 W d'eau ; avec la pompe et la machine, 1,4 kW. Une petite machine sur un Capillaire à 4 bar (K-N06) tourne le volant, son échappement revient au retour de condensats. Les bains paient.

**Ce que les niches gagnent.** La paroi intérieure reste autour de 25 °C. Un corps y perd 140 W au lieu de 173 dehors (K-E08) et met 3 h 20 à geler au lieu de 2 h 40 (K-E09). Un couché froid n'y fend pas ses tubes.

**Cinq questions (R-M01).** Source : eau des bains, Capillaire. Transformation : cascade, air ; machine, balancier. Mouvement : eau, balancier, air. Rejet : panache, glace aux persiennes. Entretien : les occupants, qui cassent la glace.

## Pièces

### VIL-INT-TIEDE-01 Gradins de tôle
| Champ | Valeur |
|---|---|
| Fonction | Étaler l'eau pour qu'elle cède sa chaleur |
| Matière | Tôle galvanisée en douze plateaux percés, bords relevés |
| Cotes (mm) | Plateau de 3 000 × 2 000 ; pas vertical 1 700 ; trous Ø 8 au pas de 40 |
| Liaison | Posés sur la croix de fer du fût, coins boulonnés |
| Mouvement | Eau en nappe puis en pluie d'un plateau au suivant |
| Usure visible | Calcaire blanc en barbes, trous bouchés du côté nord |
| Son | Pluie continue qui ne s'arrête que le jour de la coupure |
| Défaillance | Trous bouchés : l'eau passe par-dessus, inonde une niche |

### VIL-INT-TIEDE-02 Pompe à balancier
| Champ | Valeur |
|---|---|
| Fonction | Monter l'eau de la bâche à la gouttière haute |
| Matière | Balancier de fonte, volant, biellette, corps de pompe de bronze |
| Cotes (mm) | Balancier 3 000 ; volant Ø 1 200 ; cylindre Ø 140 ; tuyau Ø 80 |
| Liaison | Socle de brique au pied, tuyau montant suivi le long du fût |
| Mouvement | Vingt coups par minute |
| Usure visible | Tourillon gras, presse-étoupe qui pleure en glaçon |
| Son | Souffle, puis coup de clapet, une fois toutes les 3 s |
| Défaillance | Clapet collé : la cascade s'arrête, la tour refroidit en une nuit |

### VIL-INT-TIEDE-03 Persiennes et glace
| Champ | Valeur |
|---|---|
| Fonction | Laisser entrer l'air froid au bas du fût |
| Matière | Lames de tôle de récupération, gonds, crochets |
| Cotes (mm) | Lames de 1 200 × 200 ; tordues à la main au gel |
| Liaison | Cadres rivés sur la croix de fer |
| Mouvement | Aucun sauf sous la barre qui casse la glace |
| Usure visible | Bords martelés, rouille sous la barbe de givre |
| Son | Coups de barre à minuit, éclats qui tombent |
| Défaillance | Persiennes prises : l'air manque, l'eau revient chaude aux bains et la compagnie monte voir |

### VIL-INT-TIEDE-04 Trente niches
| Champ | Valeur |
|---|---|
| Fonction | Abriter un corps debout, dos au tiède |
| Matière | Caissons de brique et tôle, volets taillés dans des réclames émaillées |
| Cotes (mm) | 2 100 × 800 × 700 (local), sur trois rangs |
| Liaison | Adossées à la paroi des gradins, échelle et coursive de 800 en saillie |
| Mouvement | On y tourne d'un quart toutes les dix minutes, le dos se réchauffant à tour de rôle |
| Usure visible | Tabliers pendus aux potences, huile au plancher, moitiés de mots sur les volets |
| Son | Volets qui battent, balanciers lents derrière la tôle |
| Défaillance | Paroi fendue : la niche prend l'eau et l'occupant gèle par les jambes |

## Métier et dette
Un occupant ne paie rien en thermes. Il casse la glace des persiennes chaque nuit : c'est son loyer. Lucien Trente-Neuf tient les dates à la [règle](../../societe/factions/insolvables.md) et la ronde de clé (K-E13). La Fonderie a raison sur un point : une tour bouchée par la glace renvoie l'eau trop chaude, et les bains ferment à toute la rue. Les occupants ont tort de croire la compagnie aveugle : le [poste de la Haie](poste-de-la-haie.md) voisin compte qui entre. Le perdant est le trente et unième, qui trouve la potence sans tablier et dort contre le viaduc.

## Ce que l'on voit et entend
Un fût qui s'évase vers le haut, des persiennes tordues bordées de blanc, un panache qui monte vers les Presses (K-V02) et s'aplatit dans le vent. Au pied, le balancier. De loin, des tabliers noirs qui battent contre des volets de couleur.

## Montage, dans l'ordre
1. Bâche et socle de pompe. 2. Croix de fer par tronçons, au treuil. 3. Plateaux de bas en haut. 4. Gouttière, tuyau. 5. Persiennes, niches. 6. Mise en eau lente, purge ouverte (R-M10).

## Pannes et réparation de fortune
Volant désaxé : clavette forgée dans un boulon. Plateau percé : tôle rivée par-dessus. Capillaire coupé : on remplit la bâche à la main, et l'eau stagne, puis gèle.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : plateaux, rivets, volets à fragments de mots. Trente niches différentes par le volet et le tablier. Cycles : pluie, balancier 20 coups par minute, panache vers l'arrière. Entrée sur la face +X, jamais en façade. Ancres : douze assises, interactions `regle`, `remonter`, `glace`.

## Un détail qui raconte
Sur le premier gradin, au bout d'une chaîne, une barre de fer dont la poignée est entourée de tresse d'amiante. Elle n'appartient à personne. Elle est chaque fois reposée à la même place, pointe au sud.
