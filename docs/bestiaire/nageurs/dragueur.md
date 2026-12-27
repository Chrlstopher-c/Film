# Dragueur (BES-NAG-DRAG)

## 1. Nom, famille, code
Dragueur, famille des Nageurs (K-B07), code BES-NAG-DRAG. On dit « un Vaseux ».

## 2. Métier, et pourquoi cette forme
Le fond des canaux se comble de suie, de cendre tombée des quais, de limaille et d'huile lourde. Un canal de 2,5 m (local) qui perd 60 cm arrête les péniches chargées. Le Dragueur aspire ce fond, décante la vase dans son propre ventre et la porte à quai.

Trois contraintes (R-B03). Aspirer demande une tête au fond et une pompe au plus près : d'où un long cou coudé à l'avant. Rester immobile contre la réaction de la fraise demande un appui : d'où deux pieux à l'arrière, sur lesquels il **marche**. Transporter 25 t de boue demande une caisse ouverte au milieu : son dos est un bac.

## 3. Silhouette
Une barge basse et large, fendue en son milieu d'un bac qui fume de vapeur froide. À l'avant, un cou en V renversé plonge dans l'eau ; à l'arrière, deux mâts verticaux plus hauts que tout le reste, jamais au même niveau. Une cheminée courte, coudée vers la poupe.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | 14 m × 4,2 m, creux 1,8 m ; pieux de 6 m |
| Masse | 32 t à vide, 57 t bac plein (18 m³ de vase à 1,4 t/m³, local) |
| Puissance | 45 kW en pointe, 25 kW en moyenne (K-B07) |
| Vitesse | transit 1,5 m/s ; en dragage 15 m à l'heure sur toute la largeur, pour 20 cm de vase (local) |
| Énergie | foyer à charbon, chaudière à 10 bar (local), huile à 80 bar (K-H01) |
| Autonomie | 8 h sur sa soute de 750 kg ; esprit 30 h au barillet (K-E13) |

**Flottaison (R-B08).** Tirant d'eau T = masse / (1 000 × 14 × 4,2 × 0,88) : 0,62 m à vide, 1,11 m chargé. Franc-bord chargé : 0,69 m. La ligne de flottaison est sa jauge : on lit sa charge depuis le quai.

**Carène liquide.** La vase liquide qui court d'un bord à l'autre réduit la stabilité de ρ × L × b³ / (12 × Δ). Bac de 6 × 3 m, déplacement 57 t : perte de 0,33 m sur les 0,63 m de hauteur métacentrique qu'il aurait avec une vase figée (centre de gravité à 1,25 m, local). Il resterait 0,30 m. Une cloison axiale divise la perte par quatre (0,08 m) : il garde 0,55 m et ne chavire pas en tournant.

**Pompe.** Conduite de 200 mm, mélange à 3 m/s, soit 339 m³/h. Sous 3 m/s la vase se dépose (critère de Durand : 1,2 × √(2 × 9,81 × 0,2 × 1,6) = 3,0 m/s, local). Hauteur à vaincre, vidange à quai : 4 m, plus 1 m de frottement, 1,4 m de coudes et 0,5 m de sortie, soit 6,9 m. P = 1 150 × 9,81 × 0,094 × 6,9 / 0,55 = 13 kW.

**Charbon.** À 10 bar, 25,6 kg de vapeur par kWh mécanique (rendement 40 %, K-E04) ; une petite chaudière donne 7 kg de vapeur par kilogramme de charbon (local). Soit 3,7 kg/kWh et, à 25 kW, 91 kg/h : 1,1 t pour douze heures, rechargée une fois. Le condenseur de coque rend au canal environ 350 kW de chaleur (local).

## 5. Anatomie

### BES-NAG-DRAG-01 Tête désagrégeuse
- **Matière et cotes** : couronne d'acier au creuset Ø 700 mm, 6 lames amovibles de 250 × 80 × 16 mm, tenues chacune par deux boulons à tête carrée (K-M05). Grille d'aspiration à barreaux espacés de 90 mm.
- **Mouvement** : 30 tr/min. Réducteur à deux étages de module 8 : 15 et 60 dents (a = 300 mm), puis 18 et 36 dents (a = 216 mm) ; moteur à huile à 240 tr/min, rendement 92 % (K-M04). À 8 kW, couple de sortie 2,5 kN·m, soit 17,7 kN sur la denture de sortie (diamètre 288 mm).
- **Son** : broyage étouffé par l'eau, un choc sec quand la lame rencontre une ferraille.
- **Usure et panne** : lames rongées en croissant, changées chaque dizaine de jours. Une chaîne perdue s'enroule : le clapet de surcharge s'ouvre, la tête s'arrête, il faut relever le cou.

### BES-NAG-DRAG-02 Cou-élinde et pompe
- **Matière et cotes** : deux tronçons de tôle rivetée de 6 mm (rivets de 6 mm au pas de 18, K-M06), longueurs 3,4 et 2,6 m, tuyau intérieur Ø 200 mm. Coude à manchette de toile d'amiante goudronnée. Pompe centrifuge à roue de bronze Ø 620 mm, placée 40 cm sous la flottaison pour rester amorcée.
- **Mouvement** : deux vérins relèvent le cou de −50° à +20° ; aucun tuyau de vapeur ne le traverse, seulement l'huile (R-M05).
- **Son** : gargouillis continu, hoquet quand il aspire de l'air.
- **Usure et panne** : coudes percés par le sable, rapiécés de plaques boulonnées. Pompe désamorcée : le moteur s'emballe et siffle.

### BES-NAG-DRAG-03 Bac à décantation et déversoir
- **Matière et cotes** : caisse de 6 × 3 × 1 m en tôle de 8 mm, cloison axiale, fond à quatre clapets de 600 × 900 mm manœuvrés par tringles.
- **Fonction** : la vase tombe, l'eau claire déborde par un seuil. Une plaque de laiton plongeant de 80 mm retient l'huile flottante, qu'un godet récupère : il la cède aux [Filtreurs](filtreurs.md) contre un coup de main à la grille.
- **Mouvement** : à 12 % de vase dans le mélange (local), le bac se remplit en moins d'une demi-heure.
- **Son et usure** : ruissellement au seuil ; fond noir et gras, arêtes brillantes où tombent les ferrailles.
- **Panne** : clapet bloqué par un boulon, le bac se vide de travers, la barge gîte.

### BES-NAG-DRAG-04 Pieux de marche
- **Matière et cotes** : deux tubes d'acier Ø 320 × 6 000 mm, sabots forgés ; guides à rouleaux de bronze phosphoreux (K-M07). Chaque pieu pèse 800 kg et se relève par un treuil à vis sans fin (rendement 45 %, K-M04), qui le tient sans frein.
- **Mouvement** : l'un planté, des câbles de travers attachés au quai font pivoter la barge ; au bout de l'arc il descend l'autre et lève le premier. Chaque pas avance de 0,8 m.
- **Son** : chute lourde dans la vase, succion quand il l'arrache.
- **Usure et panne** : sabot mangé ; pieu tordu s'il dérape sur une dalle.

### BES-NAG-DRAG-05 Chaufferie, roues et condenseur
- **Matière et cotes** : chaudière multitubulaire Ø 1,2 × 2,2 m, soupape, manomètre et purge (R-M10), grille de 1,1 m². Deux roues latérales Ø 1,4 m pour le transit (7,8 kW pour 2,3 kN de résistance). Condenseur à tubes de cuivre plaqués sous la coque : l'eau sale ne touche jamais la chaudière.
- **Mouvement et son** : bielles lentes, roues qui claquent pale après pale.
- **Usure et panne** : coque verdie au droit du condenseur (R-V03). Tube percé : de l'eau huileuse entre dans la chaudière, qui mousse ; il doit éteindre.

### BES-NAG-DRAG-06 Tête haute : esprit, sélénium et trompe
- **Matière et cotes** : cloche de laiton 500 × 380 mm à la poupe, régulateur à 2,5 Hz derrière un hublot Ø 94 mm, sélénium à 19 × 19 points, trompe de cuivre Ø 120 mm à deux anches.
- **Mouvement** : la cloche tourne de ±120° par moteur électrique et câble (R-M06).
- **Sonde** : une tringle graduée ; un coup de trompe par décimètre de fond manquant.
- **Panne** : hublot embué, il travaille à la tringle seule.

## 6. Expression
- **Ligne d'eau** : haute et légère, il est libre ; basse, il est chargé, lourd, peu loquace.
- **Pieux** : les deux levés au repos, comme un salut. Peur : les deux plantés ensemble, il se cloue au fond et refuse de bouger.
- **Trompe et cou** : joie, le cou sort de l'eau et s'égoutte en trois secousses avec deux notes graves. Fatigue : le cou reste posé sur le plat-bord, la pompe tourne à sec par à-coups.
- **Fumée** : blanche et régulière au travail ; noire quand il force et chauffe mal.

## 7. Comportement, langage, vie sociale
Il travaille seul, mais ses pieux parlent au canal entier. Une série de deux coups lents veut dire « je suis planté, contournez-moi ». Les [Péniches vivantes](peniche-vivante.md) lâchent leur chaîne à son approche. Le charbon de travail est à la charge du concessionnaire, au prix du carreau ; le feu de veille, lui, est poinçonné au livret (R-S01). Un feu couvert brûle 4 kg/h, soit 48 kg et 14 th par nuit (seau de 5 kg à 1,5 th, K-A09) : beaucoup le laissent mourir et passent la nuit au barillet. Rallumer prend deux heures.

Tout corps remonté du fond doit être déclaré à la [Fonderie](../../societe/fonderie/procedure-de-refonte.md), qui paie 1 th la prise (local). Certains rendent en secret le cahier de cames aux proches, au risque d'être refondus.

## 8. Trois individus
- **Quatre-Fois**, coque reprise quatre fois au cou, quatre matricules superposés dont un seul lisible. Il drague le même bassin depuis quatorze ans et connaît la position de chaque ancre perdue.
- **La Lessive**, seule à vider son bac par le fond au lieu de le porter à quai, la nuit, pour gagner un voyage. Elle le sait.
- **Pâtureau**, petit Vaseux de série III, soude une clochette à chaque pieu : on l'entend marcher à l'aveugle dans le brouillard. Depuis qu'un quai s'est effondré sur son compagnon, il ne drague plus sous les passerelles.

## 9. Pannes et mort
Pompe bouchée : relever le cou, dévisser la trappe, sortir l'objet à la pince. Chaudière mousseuse : purge, puis eau douce au baril. Barge envasée : un confrère la tire à la remorque pendant que les pieux poussent. Il meurt d'un chavirement, ou d'un hiver sans charbon qui fend sa chaudière.

## 10. Pour la 3D
Générateurs de rivets, de tubes, d'engrenages (module 8) et de vérins ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04). Détail géométrique sur tête, cou et pieux ; rivets en normales au-delà de 10 m. Cycles : pas sur pieux en 12 s, balayage de la tête de ±30° en 8 s, roues à 0,5 tr/s en transit, soupir de la trappe toutes les 20 s. Plan idéal : au ras de l'eau, le cou remonte dans le champ, dégouttant de boue noire, et la flottaison descend pendant que le bac se remplit.
