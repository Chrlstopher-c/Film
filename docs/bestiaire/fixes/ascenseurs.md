# BES-FIX-ASC Ascenseurs

Sous-système : [Fixes](README.md). Constantes : K-B09, K-N06, K-E13, K-C01, K-M02, K-M04, K-M06, K-V02, K-A01, K-A07. Règles : R-B03, R-B05, R-B08, R-M01, R-M02, R-M05, R-M09, R-M10, R-S04.

Les bennes et funiculaires sans esprit sont traités dans [ascenseurs et funiculaires](../../ville/transports/ascenseurs-et-funiculaires.md). Cette fiche ne décrit que ceux qui sont quelqu'un.

## 1. Nom, famille, code

Ascenseur jumeau, famille des Fixes, code BES-FIX-ASC. La rue dit « les Deux » et donne un prénom à chaque cage. Un seul matricule pour les deux, poinçonné sur la grande poulie : « ASC-VI-0116, Propriété de la Fonderie ».

## 2. Métier, et pourquoi cette forme

Monter de l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md) aux [Presses](../../ville/strates/presses.md), 36 m de course (K-V02), et redescendre. Hisser une cage seule gaspille la force à soulever la cage elle-même. Les Deux sont donc **un seul être à deux corps**, pendus aux deux bouts des mêmes câbles : quand l'un monte, l'autre descend, leurs tôles s'annulent, et la machine ne paie que la différence de charge (R-B03). L'esprit n'est dans aucune des cages : il est en haut, à la machinerie, entre ses deux moitiés. Ils ne se voient que deux secondes par voyage.

## 3. Silhouette

Deux puits jumeaux à claire-voie collés à un pignon d'immeuble, coiffés d'une cabane ventrue où tourne une poulie plus large que les puits. Une cage haute et une cage basse, toujours à l'opposé. Un panache blanc sort de la cabane à chaque départ.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 40 m de haut, deux puits de 1,9 × 1,9 m |
| Masse | cages 420 kg chacune, machinerie 2,8 t (local) |
| Charge | 6 gabarits de série VII, 870 kg (K-C01) |
| Vitesse | 1 m/s, 36 s par voyage |
| Puissance de pointe | 10,5 kW à la vapeur |
| Énergie | Veine 10 bar (K-N06), barillet (K-E13) |

**Pire cas (R-B08).** Six montent, la cage opposée est vide : P = 870 × 9,81 × 1 = 8,5 kW utiles. À travers deux engrènements droits (0,96², K-M04) et la poulie (0,9, local) : **10,3 kW**. La machine en donne 10,5.

**Ce que coûte un passager.** Hisser seul 145 kg sur 36 m : 51 kJ, soit 62 kJ à la machine. À 140 kJ de travail par kilogramme de vapeur détendue depuis 10 bar (calcul de la [Main-d'œuvre](../main-d-oeuvre/README.md)), cela fait **0,44 kg**, donc 0,44 th (K-A01). La montée se vend 1 th (local), près des deux tiers du déficit quotidien d'un endetté (K-A07). D'où les [porteurs](../gabarits/porteurs.md) dans les escaliers.

**Descendre ne coûte rien.** Un passager lourd qui descend hisse un léger qui monte. La descente est gratuite, et les Deux la sollicitent ouvertement : « Personne pour le bas ? Il y a quelqu'un à remonter. »

**Cinq questions (R-M01).** Source : Veine 10 bar. Transformation : cylindres, pignons, poulie. Mouvement : translation opposée. Rejet : vapeur, condensats, chaleur du frein. Entretien : un liftier logé dans la cabane graisse les guides chaque matin, essaie le parachute à chaque fournée.

## 5. Anatomie

### BES-FIX-ASC-01 Cage

| Champ | Valeur |
|---|---|
| Fonction | Porter les passagers et parler avec eux |
| Matière | Cornières de fer rivées, parois en cotte de mailles d'acier, plancher de tôle striée, porte en accordéon |
| Cotes (mm) | 1 600 × 1 600 × 2 600 ; rivets Ø 10 au pas de 30 (K-M06) |
| Liaison | Étrier suspendu aux deux câbles, quatre galets sur guides |
| Mouvement | 36 m en 36 s |
| Usure visible | Mailles lustrées à hauteur de coude, plancher creusé au seuil |
| Son | Ferraillement, choc des galets aux éclisses, grille qui claque |
| Défaillance | Galet bloqué : la cage frotte et s'arrête entre deux paliers |

### BES-FIX-ASC-02 Plancher peseur

| Champ | Valeur |
|---|---|
| Fonction | Peser la charge avant de partir |
| Matière | Quatre ressorts à lames d'acier, tringle, aiguille sur cadran d'émail |
| Cotes (mm) | Lames 500 × 60 × 8 ; flèche 15 à pleine charge |
| Liaison | Entre le plancher et l'étrier ; une seconde tringle monte l'ordre au tiroir par une chaînette |
| Mouvement | S'affaisse avec la charge |
| Usure visible | Cadran dont le verre est rayé par ceux qui contestent |
| Son | Grincement qui descend d'un ton à chaque entrant |
| Défaillance | Lame cassée : la cage croit toujours porter six passagers et refuse le septième qui n'est que le deuxième |

Au-delà de 870 kg, la grille reste ouverte. Les Deux désignent alors le dernier entré, à voix haute.

### BES-FIX-ASC-03 Poulie et câbles

| Champ | Valeur |
|---|---|
| Fonction | Lier les deux corps |
| Matière | Poulie de fonte à deux gorges, câbles d'acier au creuset toronnés |
| Cotes (mm) | Poulie Ø 1 200 ; deux câbles Ø 14, 100 kN de rupture chacun (local) |
| Liaison | Sur l'arbre lent, deux paliers de bronze sur poutre de fer |
| Mouvement | 16 tr/min, réversible |
| Usure visible | Gorges polies à vif, fils rompus qui hérissent le câble |
| Son | Chuintement, et le frisson que chaque pas transmet d'une cage à l'autre |
| Défaillance | Toron rompu : claquement périodique à chaque tour de poulie |

Tension totale au pire : (420 + 870) × 9,81 = 12,7 kN pour 200 kN de rupture, soit une marge de 15.

### BES-FIX-ASC-04 Machine à deux cylindres et réducteur

| Champ | Valeur |
|---|---|
| Fonction | Fournir la différence de force |
| Matière | Cylindres de fonte à tourillons, pistons à segments, pignons d'acier |
| Cotes (mm) | Alésage 145, course 120, double effet, pression moyenne 5 bar effectifs ; z 12/48 puis 14/35, module 8, entraxes 240 et 196 (K-M02) |
| Liaison | Sur le plancher de la cabane ; manivelles calées à 90° |
| Mouvement | 159 tr/min à la manivelle, rapport 4 × 2,5 = 10 |
| Usure visible | Buée grasse, presse-étoupe qui pleure, cales de tôle sous un bâti fatigué |
| Son | Quatre souffles par tour, accélérés au départ |
| Défaillance | Tiroir collé : départ à secousses, ou pas de départ |

La vapeur reste à la cabane : elle ne descend jamais dans les puits (R-M05). La conduite porte vanne d'isolement, manomètre, soupape tarée et purge (R-M10).

### BES-FIX-ASC-05 Frein à sangle

| Champ | Valeur |
|---|---|
| Fonction | Retenir les cages à l'arrêt et à la coupure |
| Matière | Sangle d'acier garnie de sabots de bronze, contrepoids, piston de desserrage |
| Cotes (mm) | Tambour Ø 600 × 160 sur l'arbre lent, contre la poulie |
| Liaison | Le contrepoids serre ; seule la vapeur desserre |
| Mouvement | Course de 40 |
| Usure visible | Tambour bleui, poudre jaune au sol |
| Son | Soupir au desserrage, râle à l'arrêt |
| Défaillance | Sabots usés : la cage lourde glisse lentement vers le bas, portes ouvertes |

Sans vapeur, le frein tombe : les Deux se figent où ils sont.

### BES-FIX-ASC-06 Parachute à cliquets

| Champ | Valeur |
|---|---|
| Fonction | Arrêter une cage si les câbles lâchent |
| Matière | Deux mâchoires d'acier denté, régulateur à boules, câblette |
| Cotes (mm) | Guides en fer de 60 × 12 ; déclenchement à 1,4 m/s (local) |
| Liaison | Sous chaque étrier ; le régulateur est en haut de puits |
| Mouvement | Les boules s'écartent, tirent la câblette, les mâchoires mordent |
| Usure visible | Morsures anciennes sur les guides, datées à la craie |
| Son | Un claquement, puis un hurlement de dix centimètres |
| Défaillance | Mâchoires givrées : elles mordent trop tard |

## 6. Expression (R-B05)

Quatre canaux : la **grille** (vive ou traînante), la **lampe** de cage, l'**aiguille** du peseur, la **douceur du départ**, que l'esprit règle sur le tiroir.

- **Peur** : départs rampants, les deux lampes qui tremblent ensemble, arrêt à chaque craquement pour écouter le câble.
- **Joie** : deux cages pleines et équilibrées ; la machine se tait presque, et ils glissent en disant la même phrase à des étages opposés.
- **Fatigue** : quand la Veine faiblit, ils annoncent qu'ils ne prendront que quatre, puis deux.

## 7. Comportement, langage, vie sociale

Une conversation avec les Deux dure 36 secondes ; qui revient le lendemain reçoit la suite de la phrase. Chaque cage n'entend que ses passagers : elles ne mettent leurs nouvelles en commun qu'à vide, la nuit, et se disputent sur ce qu'elles ont compris. Au croisement, elles ont 2 secondes à portée de voix, soit six syllabes (local) : « Elle pèse moins qu'hier. » « Il n'a pas payé. »

Leur mémoire est verticale : qui monte plus souvent, qui descendait chaque soir et a cessé. L'[Huissier](../ordre-et-police/huissier-de-chaleur.md) le leur demande, car un endetté qui paie soudain la montée se remarque (R-S04).

Leur ennui est celui de la répétition. Ils s'inventent des étages qui n'existent pas, et annoncent « la [Verrière](../../ville/strates/verriere.md) » aux nouveaux venus.

## 8. Trois individus

- **Hortense et Basile**, les Deux du quai aux Cendres, qu'un liftier a nommés d'après ses deux prédécesseurs, ne se sont pas parlé au croisement depuis onze ans. La querelle porte sur un passager que Basile aurait laissé sortir entre deux paliers.
- **Les Inégaux** ont une cage d'origine et une cage de remplacement plus lourde de 60 kg (R-B07). Ils réclament pour la légère un lest qu'on leur facture, et en attendant ils montent mal le matin.
- **La Seule de la rue Haute** a perdu sa seconde cage et marche avec un bloc de fonte en contrepoids. Elle continue de dire une phrase au milieu du puits et laisse 2 secondes de silence pour la réponse.

## 9. Pannes et mort

Pannes : toron rompu, sabots usés, tiroir collé, Veine coupée (R-M09). Réparation de fortune : des [porteurs](../gabarits/porteurs.md) montent dans la cage basse pour ramener l'autre à un palier, frein soulevé au levier. Mort : esprit arrêté à la cabane, 30 h après la coupure, faute de clé (K-E13). Un autre régulateur relancera les cages sans connaître la suite des phrases.

## 10. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : module de puits répété par mètre, cotte de mailles, câble toronné, pignons module 8.
- [Animation](../../production/pipeline/rig-et-animation.md) : une seule courbe de position pilote les deux cages en sens contraire ; poulie et pignons liés par rapport ; lampes en retard de 6 images au démarrage.
- Plan idéal : caméra embarquée dans la cage montante, brouillard qui s'éclaircit, l'autre cage surgit, 48 images bord à bord, le temps de six syllabes.
