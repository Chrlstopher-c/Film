# Pigeons télégraphes (BES-VOL-PIGEON)

## 1. Nom, famille, code
Pigeon télégraphe, famille des Volants, code BES-VOL-PIGEON. La rue dit « un pigeon » ; la Fonderie écrit « porteur de dépêches ».

## 2. Métier, et pourquoi cette forme
Il porte un cylindre gravé d'un relais à l'autre quand le télégraphe sur câble n'arrive pas ou ne doit pas être écouté. Au-dessus des Presses on voit à 200 m (K-V05) : il file droit sur la lampe du relais suivant. Il doit monter contre le vent des rues et ne rien peser : son flanc est une bouteille, son nez un porte-cylindre, et il n'a pas de pattes, seulement un patin et un crochet, car il ne marche jamais. Un ressort seul le tiendrait quelques secondes ; il vole à l'air comprimé (R-B03).

## 3. Silhouette
Un fuseau court, deux ailes longues et raides à trois lattes visibles. Une queue en éventail à cinq lames. Sous le ventre de tôle, la bosse ronde d'un volant gyroscopique, qui le distingue de tout autre petit volant.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | envergure 0,90 m, longueur 0,38 m |
| Masse | 970 g (bouteille 250, air 45, moteur 90, gyroscope 90, ailes 130, coque et queue 150, transmission 80, cames et barillet 65, guidage 50, cylindre 20) |
| Vitesse | 12,7 m/s |
| Puissance | 40 W à l'arbre |
| Énergie | air à 150 bar dans 0,25 L ; barillet pour l'esprit, 30 h (K-E13) |
| Autonomie | 117 s, soit 1,5 km sans vent |

**Portance.** Surface d'aile 0,11 m², coefficient 0,8, air à 1,34 kg/m³ (local) : v = √(2 × 0,97 × 9,81 / (1,34 × 0,11 × 0,8)) = 12,7 m/s.

**Puissance.** Finesse 5 (local) : traînée 0,97 × 9,81 / 5 = 1,9 N, soit 24 W utiles. Rendement du battement 0,6 : 40 W à l'arbre.

**Autonomie.** Détente isotherme idéale : E = p V ln(p/p₀) = 150·10⁵ × 0,00025 × ln 150 = 18,8 kJ. Un petit moteur en rend le quart (local), 4,7 kJ, soit 117 s à 40 W. Les relais sont espacés de 1,1 km : il reste 35 % de marge, et rien contre un vent de face de plus de 3,3 m/s.

## 5. Anatomie

### BES-VOL-PIGEON-01 Bouteille d'air
- **Matière et cotes** : tube d'acier au creuset (K-M07) de 0,5 mm, fretté d'une spire serrée de corde à piano de 0,45 mm, Ø 56 mm × 130 mm, 0,25 L, 250 g ; une paroi massive de même résistance pèserait un tiers de plus ; bouchon de laiton avec manomètre de 14 mm, soupape tarée à 165 bar, vis de purge (R-M10).
- **Mouvement** : aucun ; un détendeur à piston abaisse l'air à 6 bar effectifs.
- **Son** : chuintement qui descend d'un ton à mesure qu'elle se vide.
- **Usure** : anneau poli où le collier du perchoir la saisit.
- **Défaillance** : joint de bouchon fendu, sifflet continu ; il tombe à mi-course.

### BES-VOL-PIGEON-02 Moteur en étoile
- **Matière et cotes** : trois cylindres de bronze, alésage 11 mm, course 10,5 mm, 1 cm³ chacun, admission coupée au tiers ; 2 300 tr/min ; ailettes de cuivre sur le tuyau d'admission pour reprendre un peu de chaleur à l'air.
- **Contrôle** : pression moyenne 3,5 bar × 3 cm³ × 38 tours/s = 40 W.
- **Son** : crépitement de petit marteau à river.
- **Usure** : huile figée en filets blancs autour des lumières d'échappement.
- **Défaillance** : la détente refroidit fort ; par temps humide la glace bouche l'échappement. Il le sent et claque des mâchoires pour la briser, en perdant de l'altitude.

### BES-VOL-PIGEON-03 Train de battement et ailes
- **Matière et cotes** : pignon de 12 dents, roue de 60, module 0,5 (a = 0,5 × 72 / 2 = 18 mm), qui mène une seconde roue de 60 (a = 30 mm). Les deux roues tournent en sens contraires (R-M03) et portent chacune une manivelle : les ailes battent en miroir à 2 300 / 5 = 460 tr/min, 7,7 Hz. Voilure en tôle de laiton de 0,05 mm sur trois lattes d'acier.
- **Mouvement** : débattement de 0,45 m au saumon ; rapport 7,7 × 0,45 / 12,7 = 0,27, celui d'un battement efficace.
- **Son** : claquement métallique doux, reconnaissable à 30 m.
- **Usure** : tôle froissée au bord d'attaque, rustines brasées.
- **Défaillance** : latte cassée, il vole en cercle et rentre se poser n'importe où.

### BES-VOL-PIGEON-04 Gyroscope de cap
- **Matière et cotes** : volant de bronze Ø 45 mm, 60 g, à 9 000 tr/min, dans deux anneaux sur pivots de 1 mm ; lancé par un jet d'air au départ, entretenu par l'échappement du moteur.
- **Fonction** : il garde la direction et pousse la lame centrale de la queue. La came de cap, réglée au perchoir, ajoute la correction du vent lu à la girouette. Sans elle, un vent de travers de 3 m/s le déporterait de 260 m ; avec, l'erreur tombe à quelques dizaines de mètres.
- **Son** : sifflement aigu, continu jusqu'à l'atterrissage.
- **Usure** : pivots piqués, huilés à la pointe toutes les cinquante courses (local).
- **Défaillance** : un choc au départ fait précesser le volant ; le pigeon part, sûr de lui, dans le mauvais quartier.

### BES-VOL-PIGEON-05 Yeux de sélénium et compte-distance
- **Matière et cotes** : deux pastilles de sélénium de 6 mm derrière des verres ambre, un élément nickel-fer de 30 g, une palette à bobine ; au nez, une hélice de 40 mm qui entraîne une came de distance.
- **Mouvement** : à 950 m parcourus, soit à 150 m du relais, la came enclenche le guidage ; la pastille la plus éclairée tire la palette de son côté. À 1,1 km, elle cale les ailes en V et le pigeon plane dans l'entonnoir de mailles du relais.
- **Son** : un « tac » sec à l'enclenchement.
- **Usure** : verres rayés par le grésil.
- **Défaillance** : il prend une fenêtre de forge pour la lampe du relais.

### BES-VOL-PIGEON-06 Mors porte-cylindre
- **Matière et cotes** : deux mors d'acier ; cylindre de cuivre Ø 12 × 45 mm, gravé en creux, scellé au plomb.
- **Mouvement** : le relais tire le cylindre, les mors claquent à vide.
- **Son** : clic double.
- **Usure** : mors polis, restes de cire bitumineuse.
- **Défaillance** : ressort de mors mou, la dépêche tombe dans la brume. Les [Souffleurs](../../societe/factions/souffleurs.md) paient 2 th (local) le cylindre ramassé.

**Cinq questions (R-M01)** : énergie, l'air comprimé par le courant du perchoir ; transformation, pistons puis engrenages ; mouvement, battement ; rejet, air glacé, givre et bruit ; entretien, le perchoir, à la burette et à la clé.

## 6. Expression
Canaux : la queue en éventail, le sifflet de purge, la cadence des ailes, le givre sur les flancs.
- **Peur** : queue fermée en lame, battements courts, sifflet en rafales.
- **Joie** : à l'arrivée, l'éventail s'ouvre et se referme trois fois, les mors claquent.
- **Fatigue** : ailes qui traînent, chuintement grave, givre qu'il ne secoue plus.

## 7. Comportement, langage, vie sociale
Il a un petit cahier : il se souvient des perchoirs, des vents, de qui le purge doucement. Il ne lit pas ce qu'il porte. Entre eux, les pigeons parlent au perchoir par coups de mors et par sifflets, surtout du temps qu'il fait et des lampes mortes. Le perchoir remplit une bouteille en 90 s avec un compresseur à deux étages : environ 40 kJ (11 Wh) et 440 W. Une dépêche privée coûte 1 th par bond (local), inscrite au livret de l'expéditeur.

## 8. Trois individus
- **Douze-Bis.** Refondu puis recoulé avec un numéro déjà porté, il reçoit encore les dépêches de l'autre. Il les livre à l'ancienne adresse, où un porteur arrêté depuis deux ans ne répond pas.
- **La Givrée.** Son échappement gèle plus que celui des autres, et elle a appris à se poser sur les purges tièdes du Capillaire pour dégeler. Elle arrive toujours en retard et toujours entière.
- **Trois-Coups.** Il claque trois fois des mors avant de lâcher un ordre d'[huissier](../ordre-et-police/huissier-de-chaleur.md), une seule fois pour tout le reste. Les Presses l'ont compris avant la Fonderie et vident les alcôves quand elles l'entendent.

## 9. Pannes et mort
Givre, latte cassée, gyroscope déréglé, filet crevé. Réparation de fortune : rustine d'étain brasée à la bougie de brai, latte remplacée par un rayon de roue. La bouteille ne se répare jamais : fêlée, on la perce avant de la jeter. Le pigeon meurt quand son barillet s'arrête, perdu dans une gouttière plus de 30 h (K-E13) sans clé. À la saison des Purges (K-V01), les toits en rendent des dizaines, mors serrés sur des dépêches périmées.

## 10. Pour la 3D
- **Générateurs** : engrenages module 0,5, rivets Ø 3 mm (K-M06), lattes et tôle paramétriques, usure selon l'individu (R-B07).
- **Animations** : battement à 7 Hz avec flou de mouvement, lancer au perchoir, planer et capture, purge, mort en gouttière (une aile ouverte).
- **Niveaux de détail** : 10 m, silhouette et bosse ; 1 m, manivelles ; 10 cm, manomètre et numéro frappé.
- **Plan idéal** : travelling au ras d'un toit des Presses ; le pigeon sort de la brume, lampe ambre en face, cale ses ailes, et le filet de mailles se referme dans un tintement.
