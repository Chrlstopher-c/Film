# ENE-ELEC-CAB Câbles et tableaux

Sous-système : [réseau électrique](README.md). Constantes : K-N07, K-P03, K-P04, K-M01, K-M02, K-M05, K-M06, K-V04, K-G02. Règles : R-M01, R-M04, R-M08, R-M09, R-D06.

## Fonction

Conduire 4 350 A d'une salle jusqu'aux portes sans les perdre en route, les répartir, les couper et les compter. Un tuyau qui fuit se voit ; un câble qui fuit se tait, et tout le métier des poseurs consiste à l'enfermer.

Cinq questions (R-M01). Source : le tableau de la salle. Transformation : aucune, sinon en chaleur. Mouvement : couteaux, leviers, aiguilles. Rejet : 21 W par mètre de départ chargé, odeur de bitume. Entretien : le boîtier de regard, chaque saison ; le peseur, tous les 30 jours (local).

## Principe et calcul

**Perte.** Un départ de 500 mm² à 544 A dissipe 2 × ρ × I² / S = 2 × 1,75 × 10⁻⁸ × 544² / 500 × 10⁻⁶, soit 21 W par mètre. Sur 250 m, charge répartie, la perte totale est de 1,7 kW, et la chute de 4,8 V (détail : [README](README.md)).

**Cuivre.** Huit départs doubles de 250 m pèsent 17,8 t par salle, plus de 3 000 t pour les 172 salles. Les barres sont numérotées, pesées à la pose et inscrites à l'actif de la Fonderie.

**Branchement.** 16 mm² sur 20 m à 10 A (K-P04) : 0,4 V de plus. Le poste au bout d'un départ réglementaire reçoit 109,8 V.

## Pièces

### ENE-ELEC-CAB-01 Tube à bitume

| Champ | Valeur |
|---|---|
| Fonction | Loger sous la rue les deux barres d'un départ |
| Matière | Deux barres de cuivre demi-rondes, rondelles de mica et de porcelaine, bitume coulé à chaud, fourreau de fer |
| Cotes (mm) | Barres de 500 mm² ; écart 10 ; fourreau Ø 90 ; longueurs de 6 000 |
| Liaison | Bout à bout dans des boîtes de fonte, sur lit de brique à 600 sous le pavé |
| Mouvement | Se dilate de 3 mm par longueur entre l'arrêt et la pleine charge (local) |
| Usure visible | Larmes noires aux joints, neige qui fond en ligne droite |
| Son | Aucun ; un tube qui grésille est déjà perdu |
| Défaillance | Au-delà de 60 °C (local), le bitume coule, les barres s'affaissent l'une sur l'autre et une langue noire sort entre les pavés |

Le froid rend le bitume cassant, la charge le ramollit. Les poseurs coulent en été.

### ENE-ELEC-CAB-02 Boîte de jonction à mâchoires

| Champ | Valeur |
|---|---|
| Fonction | Raccorder deux longueurs, piquer un branchement, couper un tronçon |
| Matière | Fonte étanche, mâchoires de cuivre, ponts démontables, isolateurs de porcelaine |
| Cotes (mm) | 420 × 260 × 220 ; couvercle à 6 vis à tête carrée (K-M05) ; pont 40 × 8 |
| Liaison | Sous une plaque de regard rivetée au cadre (K-M06) |
| Mouvement | Le pont se tire à la pince isolée, courant coupé |
| Usure visible | Vert-de-gris là où le joint laisse passer l'eau, numéro de salle et de départ frappé |
| Son | Goutte-à-goutte sur le couvercle |
| Défaillance | Vis mal serrée : le contact chauffe, la plaque du trottoir reste sèche et tiède |

### ENE-ELEC-CAB-03 Câble sous plomb

| Champ | Valeur |
|---|---|
| Fonction | Monter du regard au mur, au poste, au Fixe |
| Matière | Âme de cuivre torsadée, rubans de mica, toile d'amiante imprégnée de bitume, gaine de plomb |
| Cotes (mm) | 16 mm², diamètre extérieur 22 ; rayon de courbure minimal 180 |
| Liaison | Agrafé tous les 400 sur les façades, traversée de mur en pipe de porcelaine |
| Mouvement | Aucun ; plié deux fois au même endroit, il se fend |
| Usure visible | Plomb gris mat, entailles rebouchées à l'étain |
| Son | Muet |
| Défaillance | Gaine percée par un clou : l'eau entre, la façade donne des secousses à qui s'y adosse |

### ENE-ELEC-CAB-04 Tableau de marbre

| Champ | Valeur |
|---|---|
| Fonction | Répartir deux dynamos sur huit départs et montrer l'état de la salle |
| Matière | Six dalles de marbre veiné sur charpente de fer, barres de cuivre nu au dos, cadrans émaillés |
| Cotes (mm) | 4 800 × 2 400 ; dalles de 30 ; ampèremètres Ø 250, voltmètre Ø 400 |
| Liaison | Scellé à 800 du mur pour qu'un Ouvré passe derrière, côté barres |
| Mouvement | Aiguilles ; le voltmètre porte un trait rouge à 115 |
| Usure visible | Marbre jauni, traînées d'arcs au-dessus de chaque couteau, chiffres repeints |
| Son | Tic des aiguilles qui butent au démarrage d'une grue |
| Défaillance | Dalle fêlée et humide : elle cesse d'isoler, un picotement court sur les vis |

On choisit le marbre parce qu'il ne brûle pas et se perce juste. Le tableautier se tient devant, sur une grille isolée, et lit huit aiguilles sans tourner la tête : son col pivote moins qu'il n'en faudrait, alors il a trois lentilles sur une réglette (R-B05 : lentille relevée, soufflet de poitrine, pas sur la grille).

### ENE-ELEC-CAB-05 Interrupteur à couteaux et soufflage

| Champ | Valeur |
|---|---|
| Fonction | Ouvrir un départ en charge sans que l'arc s'installe |
| Matière | Lames et pinces de cuivre, poignée de porcelaine, ressort d'acier, bobine de soufflage, cheminée de mica |
| Cotes (mm) | Lames 400 × 60 × 10 ; course 180 ; bobine de 4 spires en barre |
| Liaison | Boulonné à travers le marbre sur les barres |
| Mouvement | Une lame d'arrachement reste en prise, puis claque sous son ressort quand la lame principale est partie |
| Usure visible | Pointes rongées en dents de scie, cheminée noircie |
| Son | Claquement, puis un souffle bref |
| Défaillance | Ressort mou : l'arc s'étire avec la lame et lèche la main |

Le courant continu ne passe jamais par zéro, l'arc ne s'éteint donc pas seul. La bobine, traversée par le courant qu'on coupe, crée un champ qui pousse la flamme vers le haut, dans la cheminée, jusqu'à ce qu'elle se rompe.

### ENE-ELEC-CAB-06 Compteur à zinc

| Champ | Valeur |
|---|---|
| Fonction | Garder la trace du courant pris par un abonné |
| Matière | Deux plaques de zinc dans un bocal de sulfate, dérivation de maillechort, lampe veilleuse à filament |
| Cotes (mm) | Plaques 60 × 90 × 3 ; boîte 300 × 200 ; un millième du courant passe dans le bocal |
| Liaison | En série à l'entrée, sous porte plombée |
| Mouvement | Le zinc quitte une plaque et s'accroche à l'autre |
| Usure visible | Plaque amincie, cristaux gris, plomb de la porte |
| Son | Aucun |
| Défaillance | Bocal gelé ou fêlé : un bilame allume d'ordinaire la veilleuse avant le gel |

Un ampère-heure dépose 1,22 g ; au millième, un poste moyen de 874 W dépose 7 g en 30 jours. Le peseur, qu'on appelle Lime depuis qu'il a pris un Souffleur à limer une plaque, emporte les zincs numérotés dans un casier à fentes, pèse au vingtième de gramme et frappe la différence sur la feuille de cuivre de l'abonné. La Fonderie ne facture pas le courant au poste : elle compare. Un poste qui a consommé plus que ses échanges poinçonnés ne l'expliquent reçoit une visite ([comptage](../reseau-vapeur/comptage.md), [livret](../../societe/economie/livret-et-calcul-de-la-dette.md)).

## Montage dans l'ordre

1. Ouvrir la tranchée, poser le lit de brique et les fourreaux.
2. Boulonner les barres dans les boîtes, éprouver l'isolement à la magnéto avant de couler.
3. Remplir les boîtes de bitume, visser, sceller les plaques de regard.
4. Dresser le tableau, barres au dos, couteaux ouverts.
5. Fermer départ par départ, en partant du plus court.

## Pannes et réparation de fortune

- **Boîte noyée.** La pomper, la sécher au brasero, recouler. En attendant, un pont de tôle isolé sur porcelaine alimente le tronçon depuis le départ voisin.
- **Tube fondu.** Un câble volant sur consoles de porcelaine longe la façade des cinquaines durant ; les petites coulées apprennent à passer dessous.
- **Piquage.** Les [Souffleurs](../../societe/factions/souffleurs.md) mordent la barre par la boîte avec des pinces à dents et un fil enterré dans la neige ; la neige fond et les montre.

## Pour la 3D

- Générateurs : tuyauterie pour fourreaux, rivets et vis (R-P04), câbles en courbes avec rayon minimal respecté.
- Niveau de détail : numéros frappés et plombs à 10 cm ; dalles, cadrans et couteaux à 1 m.
- Animation : aiguilles avec dépassement et retour ; lame d'arrachement en 0,05 s ; arc qui monte dans la cheminée en trois images.

## Un détail qui raconte

Le registre donne 250 m au départ 6. Le chercheur de terre, à pas comptés, en trouve 420, et le poste du bout reçoit moins que les 108 V de sa fin de charge. Certaines nuits, le tableautier monte son champ de deux plots pour que ce postier remplisse ses caisses. Devant la salle, les filaments blanchissent et claquent. Il les remplace et écrit « verre défectueux ».
