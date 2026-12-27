# Assembleuse (BES-COUL-ASSEM)

[Sous-système](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## 1. Nom, famille, code
Assembleuse, famille des Fixes (K-B09), code BES-COUL-ASSEM. Douze couronnes alignées dans la halle de montage (local).

## 2. Métier, et pourquoi cette forme (R-B03)
Elle reçoit une grappe de fonderie et rend un Ouvré qui marche : ébarbage, alésage, montage, premier remontage. Tout se mesure depuis les deux logements de hanche. Si l'on déplaçait le corps d'un poste à l'autre, chaque reprise ajouterait son erreur. Le corps est donc serré une seule fois, par le bassin, et c'est l'ouvrière qui tourne autour : une couronne dont les outils regardent vers le centre. L'effort d'un outil se referme dans l'anneau, sans passer par le sol.

## 3. Silhouette
Une grande roue debout, sans moyeu, posée sur quatre galets. Six bras courts pointent vers son vide central. En travers, une broche fixe porte un corps immobile, d'abord incomplet, puis entier.

## 4. Fiche chiffrée
Valeurs (local) sauf identifiant.

| Grandeur | Valeur |
|---|---|
| Taille, masse | Ø 3,8 m hors tout ; couronne 900 kg, bâti 2 t |
| Puissance | 3 kW en pointe à l'alésage et à l'ébarbage |
| Vitesse | 2 tr/min en positionnement |
| Énergie | courant de district 110 V (K-N07) pour les broches, huile à 80 bar (K-H01) venue de la Veine pour les serrages |
| Autonomie | illimitée |
| Durée d'un montage | 2 h ; douze couronnes donnent jusqu'à 144 corps par jour |

**Entraînement.** Denture extérieure de 440 dents, pignon de 20, module 8 (K-M01) : diamètre primitif 3 520 mm, entraxe 8 × (440 + 20) / 2 = 1 840 mm (K-M02).

**Alésage en ligne.** Les deux hanches (logements de 40 mm, voir [bassin](../../automate/ossature/bassin-et-colonne.md)) s'usinent d'une seule barre Ø 30, tenue aux deux bouts par la couronne, portée 400 mm, effort 150 N. Flèche F L³ / (48 E I), avec I = π × 30⁴ / 64 = 39 760 mm⁴ et E = 210 000 MPa : **0,024 mm**. La même barre en porte-à-faux, F L³ / (3 E I), fléchirait de 0,38 mm, seize fois plus. Vitesse de coupe dans le laiton 60 m/min : 477 tr/min.

**Premier remontage.** Clé carrée de 9 mm, 40 tours (K-E14), 0,74 N·m à la main : à un tour par seconde, 40 secondes pour 30 h d'esprit (K-E13).

**Première eau.** L'accumulateur entre vide. La remplir de 6,5 kg d'eau à 201 °C (K-E01) à partir d'eau à 20 °C demanderait **1,86 kg** de vapeur à 16 bar : m × (2 794 − 858) = (6,5 − m) × 775. La Fonderie facture deux injections, 1,52 kg utiles (K-P08) : la cuve sort aux quatre cinquièmes, et le nouveau-né paie sa troisième en sortant. Le livret s'ouvre à 4 200 th (K-A08) plus 2 th d'injections (1 th l'une) avant le premier pas.

**Cinq questions (R-M01).** Énergie : réseau électrique et Veine. Transformation : moteurs à courant continu, vérins. Mouvement : rotation de la couronne, avance radiale des bras. Rejet : copeaux, étincelles, huile de coupe chaude. Entretien : deux ajusteurs à quatre bras, graissage à chaque dixième corps.

## 5. Anatomie

### BES-COUL-ASSEM-01 Couronne et galets
- **Matière, attache** : anneau d'acier en quatre segments boulonnés, chemin de roulement trempé, quatre galets sur bogies.
- **Cotes** : 3 520 au primitif, section 180 × 120 ; galets Ø 320.
- **Mouvement** : un tour dans les deux sens, jamais plus, pour ne pas tordre câbles et flexibles.
- **Son** : roulement de train au ralenti, butée sonnante en fin de tour.
- **Usure** : deux plats brillants sur le chemin, aux angles où elle travaille.
- **Défaillance** : galet grippé, la couronne saute d'un cran et la barre d'alésage marque la pièce.

### BES-COUL-ASSEM-02 Broche de bassin
- **Matière, attache** : arbre d'acier au creuset (K-M07) traversant le vide de la couronne sur ses propres paliers, indépendants de l'anneau.
- **Cotes** : Ø 120 ; deux mors expansibles ; hauteur d'axe 1,3 m.
- **Mouvement** : aucun pendant l'usinage.
- **Son** : soupir d'huile au serrage.
- **Usure** : mors polis ; rainure où des générations de clés ont buté.
- **Défaillance** : serrage qui fuit, le corps pivote, tout le perçage est faux.

### BES-COUL-ASSEM-03 Meules et scie d'ébarbage
- **Matière, attache** : scie circulaire et deux meules de grès sur coulisses radiales.
- **Cotes** : scie Ø 300 ; meules Ø 250 à 2 800 tr/min.
- **Mouvement** : elles coupent jets et évents, puis suivent le plan de joint.
- **Son** : hurlement sur le laiton, aigu puis étouffé.
- **Usure** : meules qui rapetissent ; une meule neuve se voit à sa taille.
- **Défaillance** : passe trop profonde, paroi amincie. Les 25 kg de jets repartent au creuset : chaque corps laisse au suivant le tiers de ce qui fut versé pour lui.

### BES-COUL-ASSEM-04 Gabarits de perçage et foreuses
- **Matière, attache** : tôles d'acier de 12 mm percées de canons de bronze, présentées par deux bras ; foreuses sur deux autres.
- **Cotes** : un jeu par série et par région du corps ; canons au dixième de mm.
- **Mouvement** : le gabarit se pose, la foreuse descend dans le canon.
- **Son** : grincement régulier, copeaux en ressorts.
- **Usure** : canons ovalisés, gabarits numérotés à la craie.
- **Défaillance** : gabarit d'une autre série. Elle perce, constate, décale toute la rangée.

Elle ne trace jamais, puisque le gabarit porte la cote. Un corps de sa halle n'a sur lui aucun trait de pointe.

### BES-COUL-ASSEM-05 Bras visseurs et riveurs
- **Matière, attache** : deux bras à coulisse, tête à fente et tête carrée (K-M05), bouterolle.
- **Cotes** : rivets Ø 3 à 10 (K-M06) ; vis de couture serrées à un couple réglé par masselotte à déclic.
- **Mouvement** : du centre du corps vers les bords.
- **Son** : déclic du couple atteint, rafales de rivetage.
- **Usure** : mâchoires de clé arrondies, remplacées chaque cinquaine.
- **Défaillance** : déclic collé, vis cassée dans son trou, une demi-heure perdue à l'extraire.

### BES-COUL-ASSEM-06 Bras de la clé et du pinceau
- **Matière, attache** : bras le plus fin, clé carrée de 9 mm et pinceau de fils de laiton.
- **Cotes** : pignon de 12 et roue de 80 sur le [barillet](../../automate/regulateur/barillet-et-remontage.md).
- **Mouvement** : 40 tours, arrêt, puis une chiquenaude du pinceau sur le balancier pour lancer l'échappement.
- **Son** : cliquetis de rochet, silence, premier tic.
- **Usure** : clé brillante, pinceau aux fils tordus.
- **Défaillance** : arrêtage mal calé, le ressort casse au quarantième tour : mort avant d'avoir bougé, métal au creuset, dette annulée faute d'avoir été poinçonnée.

## 6. Expression (R-B05)
Canaux : **vitesse de la couronne**, **posture des six bras**, **timbre d'une lame d'acier** qu'elle pince pour appeler, **soupape de serrage**. La peur, quand un corps tremble sur la broche : les six bras se replient à plat contre l'anneau. La joie : au premier tic, elle fait un quart de tour que le montage ne demande pas, pour que le nouveau voie la halle à l'endroit. La fatigue : les bras reviennent au repos l'un après l'autre au lieu d'ensemble.

## 7. Comportement, langage, vie sociale
Elle obéit au gabarit et au contrôle. Ce que ni l'un ni l'autre ne regarde, elle le laisse : un ancien axe est bouché sans être limé, un vieux matricule survit sous un collet ([cage du 0417](../../automate/ossature/cage-et-berceau-dorsal.md)). Elle n'efface que sur ordre. Les douze se parlent à la lame sonnante, d'une couronne à la suivante, pour s'emprunter une pièce de la réserve avant que le bureau ne la compte. Au réveil du nouveau, elle ne dit rien : la première voix qu'il entend est celle du contrôleur qui lit son matricule.

## 8. Trois individus
- **La Sept** a monté en 81 un flanc de fer de série III sur une moitié neuve de VII, avec des gabarits qui ne convenaient à aucun des deux. Restent trois trous orphelins sur la [couture](../../automate/couture-des-deux-moities/cicatrices-et-reprises.md), et elle demande encore à voir les corps à deux moules quand il en passe.
- **La Neuve**, installée en 93 pour la série IX (local), a des canons sans ovale et un mépris audible pour les pièces de réserve, qu'elle retourne deux fois avant de les accepter.
- **Quart-en-Trop**, à qui un galet faussé fait dépasser chaque position puis revenir. Ses corps naissent avec des vis serrées en deux fois, et tiennent mieux que les autres.

## 9. Pannes et mort
Galet grippé, flexible crevé, broche voilée. Réparation de fortune : tourner la couronne au palan, caler la broche avec des clinquants de laiton. Elle meurt quand son anneau se fend ; les segments sains font les autres, et son cahier passe à l'[Antichambre](presse-de-refonte.md).

## 10. Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de couronne dentée, vis, rivets, copeaux. Cycles : rotation à 2 tr/min (720 images par tour à 24 images/s), bras indépendants, balancier à 2,5 Hz (K-C05). **Plan idéal** : dans l'axe de la couronne, les autres en enfilade derrière ; les bras s'écartent, le corps reste, on coupe le son jusqu'au premier tic.
