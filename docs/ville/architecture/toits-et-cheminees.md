# VIL-ARCHI-TOIT : Toits et cheminées

Sous-système : [architecture](README.md). Constantes : K-V02, K-V04, K-V05, K-M05, K-M06, K-N06, K-A01. Règles : R-M01, R-M09, R-M10, R-V03, R-V04, R-S04.

## Fonction

Les toits gardent la chaleur, évacuent la fumée des foyers de logis et recueillent l'eau. Les conduits sont dimensionnés pour le [Ramoneur annelé](../../bestiaire/rampants/ramoneur-annele.md), qui les gravit par l'intérieur.

Cinq questions (R-M01). Source : la chaleur des foyers et le vent. Transformation : tirage par différence de densité. Mouvement : mitres, clapets, gouttes. Rejet : fumée, suie, eau. Entretien : ramoneurs, couvreurs à harnais, concierges.

## Principe et calcul

**Un bon toit reste blanc.** La neige est un calorifuge gratuit : dix centimètres valent à peu près R = 1 m²·K/W (local). On la retient au lieu de la jeter. Température entre toit et neige, avec 15 °C dedans et −9 dehors (K-V04) :

| Toit | Résistance sous la neige | Température sous la neige | Résultat |
|---|---|---|---|
| 80 mm de laine | 1,78 | −0,4 °C | la neige reste |
| Tôle nue | 0,2 | +11 °C | la neige fond |
| 80 mm de laine, 35 °C dedans (chaudière pirate) | 1,78 | +6,8 °C | un rond fond |

Un cercle noir sur un toit blanc dit : laine volée ou vapeur prise. Les Huissiers lisent les toits depuis les passerelles hautes. Les Souffleurs répandent de la cendre fine pour tout noircir, et doivent recommencer après chaque chute.

**Tirage.** Δp = g H (ρ_dehors − ρ_fumée). Avec H = 12 m, air à −9 °C (1,34 kg/m³) et fumées à 180 °C (0,78) : 66 Pa. Plus il gèle, mieux ça tire, et plus on brûle.

**L'eau de neige ne vaut rien.** Fondre 10 kg de neige à −9 demande 3,5 MJ, soit 1,65 kg de vapeur, 1,65 th (K-A01) pour dix litres. Seuls ceux qui volent leur vapeur ont intérêt à en faire.

## Pièces

### VIL-ARCHI-TOIT-01 Pan de zinc calorifugé

| Champ | Valeur |
|---|---|
| Fonction | Couvrir et isoler, porter la neige |
| Matière | Zinc à joints debout, laine de laitier, voliges de fer plat |
| Cotes (mm) | Pente 40° ; panneaux 600 × 2 400 ; laine 80 ; charge de calcul 100 kg/m² (local) |
| Liaison | Pattes glissantes sous les joints, le zinc se dilate librement |
| Mouvement | Jusqu'à 3 sur un panneau |
| Usure visible | Plaques rapportées d'une autre teinte, coulures de suie |
| Son | Craquements au redoux, pas feutrés sous la neige |
| Défaillance | Joint ouvert : l'eau gèle dans la laine et la tasse |

### VIL-ARCHI-TOIT-02 Garde-neige

| Champ | Valeur |
|---|---|
| Fonction | Retenir la couverture blanche et protéger la rue des glissements |
| Matière | Cornières de fer sur supports de bronze |
| Cotes (mm) | Hauteur 120 ; une ligne tous les 1 000 sur la pente |
| Liaison | Pincées sur les joints debout, sans percer le zinc |
| Mouvement | Aucun |
| Usure visible | Rangs tordus, un support manquant avec une coulée de glace en dessous |
| Son | Choc mou quand un paquet se cale |
| Défaillance | Support arraché : la neige tombe d'un bloc sur la corniche |

### VIL-ARCHI-TOIT-03 Gouttière tiède et descente

| Champ | Valeur |
|---|---|
| Fonction | Conduire l'eau sans la laisser prendre |
| Matière | Gouttière de cuivre doublée d'un retour de condensat Ø 15, descente dans le poteau |
| Cotes (mm) | Demi-ronde 200 ; pente 5 mm par mètre |
| Liaison | Crochets vissés tous les 500, raccord au [poteau-descente](structures-et-passerelles.md) |
| Mouvement | Eau qui goutte, glaçons qui tombent |
| Usure visible | Vert-de-gris, plancher de calcaire au fond |
| Son | Gouttes régulières sur la tôle du dessous |
| Défaillance | Retour bouché : la gouttière devient une barre de glace qui plie ses crochets |

### VIL-ARCHI-TOIT-04 Conduit de fumée

| Champ | Valeur |
|---|---|
| Fonction | Évacuer les fumées d'un foyer de logis |
| Matière | Brique réfractaire cerclée de fer, enduit intérieur |
| Cotes (mm) | Ø intérieur 360 à 520 ; coudes de 15° seulement ; anneau d'accroche en tête |
| Liaison | Dans l'épaisseur du mur, pied à trappe de suie à 600 du sol |
| Mouvement | Fumée qui monte, suie qui tombe à la trappe |
| Usure visible | Intérieur gras et luisant aux coudes, brique fendue cerclée |
| Son | Ronflement du tirage, « tac-tac » des griffes du ramoneur |
| Défaillance | Bouchon de suie : la fumée reflue dans l'alcôve |

L'anneau de tête sert au sauvetage : un Ramoneur en panne ne se repêche que par le haut, au crochet.

### VIL-ARCHI-TOIT-05 Souche à mitre girouette

| Champ | Valeur |
|---|---|
| Fonction | Tirer quel que soit le vent |
| Matière | Tôle, pivot d'acier sur grain de bronze, queue de tôle |
| Cotes (mm) | Souche 600 × 600 ; mitre Ø 500 ; queue 700 |
| Liaison | Emboîtée sur le conduit, goupille démontable |
| Mouvement | Pivote sur 360°, la bouche toujours sous le vent |
| Usure visible | Tôle brunie, peinture cloquée, givre d'un seul côté |
| Son | Grincement long, très reconnaissable |
| Défaillance | Pivot gelé face au vent : refoulement et fumée par les portes |

### VIL-ARCHI-TOIT-06 Évent de soupape à sifflet

| Champ | Valeur |
|---|---|
| Fonction | Rejeter en haut la vapeur d'une soupape de logis et avertir (R-M10) |
| Matière | Tube de cuivre, bec à anche, chapeau |
| Cotes (mm) | Ø 40 ; sortie à 600 au-dessus du faîtage ; anche accordée vers 600 Hz (local) |
| Liaison | Soupape réglée à 4,5 bar sur la chaudière de logis |
| Mouvement | Jet bref, chapeau qui saute |
| Usure visible | Halo de glace autour, coulures blanches |
| Son | Sifflet à deux temps |
| Défaillance | Tartre sur la soupape : silence, et la pression monte |

Un sifflet la nuit fait lever les voisins : ils comptent le temps avant qu'il s'arrête.

### VIL-ARCHI-TOIT-07 Lanterneau armé

| Champ | Valeur |
|---|---|
| Fonction | Éclairer les ateliers par le haut |
| Matière | Verre épais à fil métallique, cadre de fer, essuyeur à raclette de mailles |
| Cotes (mm) | 1 200 × 1 800 ; verre 12 |
| Liaison | Vis carrées sur chevêtre, bavette de bitume |
| Mouvement | Raclette actionnée par chaîne depuis l'intérieur |
| Usure visible | Bande claire là où passe la raclette, suie ailleurs |
| Son | Couinement de la chaîne |
| Défaillance | Panneau fêlé mastiqué, une goutte tombe sur un établi |

### VIL-ARCHI-TOIT-08 Rail de visite

| Champ | Valeur |
|---|---|
| Fonction | Retenir les couvreurs et ramoneurs sur la pente |
| Matière | Rail de fer en T, chariot à galets, mousqueton d'acier |
| Cotes (mm) | Sur le faîtage, supports tous les 1 200 ; charge d'essai 600 kg (local) |
| Liaison | Boulonné aux pannes à travers le zinc, collerettes de plomb |
| Mouvement | Le chariot suit le corps |
| Usure visible | Gorge polie, rouille ailleurs |
| Son | Roulement clair |
| Défaillance | Butée manquante : chariot qui sort du bout |

## Montage dans l'ordre

1. Poser les pannes sur les poutres, monter les conduits avant le zinc.
2. Dérouler la laine, poser le zinc de bas en haut.
3. Pincer les garde-neige, accrocher les gouttières, raccorder les descentes.
4. Coiffer les souches, vérifier que la mitre tourne au doigt.
5. Poser le rail de visite et l'essayer à la charge.

## Pannes et réparation de fortune

- **Fuite au zinc.** Pièce de fer-blanc d'affiche soudée à l'étain, lettres en dessous.
- **Mitre perdue.** Seau à charbon renversé sur deux cales.
- **Conduit fendu.** Bande d'amiante bitumée et fil de fer ; le prochain tirage la brûle.
- **Gouttière prise.** Une pelle de braise ; le maillet va plus vite et casse un crochet sur deux.

## Pour la 3D

- `demarrer(nom, 'batiment')` ; `balayage` pour joints debout, gouttières et rails, `cheminee` pour les souches, `conduite` pour évents, `rivets_ligne` (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Matières : zinc, cuivre, brique, refractaire, tole, verre.
- Détail : à 10 m, rangées de mitres et blanc continu avec ses ronds noirs ; à 1 m, joints et supports ; à 10 cm, givre et vis. Moins de 4 000 triangles par pan de 2,4 m (local).
- Animation : mitres qui pivotent avec un retard d'une seconde sur le vent, glaçon qui tombe, fumée couchée, sifflet avec jet de 1 s (R-V04).
- Au-delà de 90 m à l'Étage de Cendre, 40 m en Purge (K-V05), les toits se réduisent à des silhouettes de mitres.

## Un détail qui raconte

Depuis l'hiver, un toit des Presses porte un rond noir large comme une porte P3, juste au-dessus de l'alcôve d'une vieille chauffeuse. Sa voisine jette chaque matin une pelle de neige dessus, avant le passage de l'Huissier.
