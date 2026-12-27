# BES-GAB-COUR Coursiers

## 1. Nom, famille, code
Gabarit (K-B02), métier de vitesse, code `COUR`. La rue les nomme « les Sauts ».

## 2. Métier, et pourquoi cette forme (R-B03)
Les [pigeons télégraphes](../volants/pigeons-telegraphes.md) portent les messages courts. Le coursier porte ce qui pèse, se scelle ou ne doit pas voler : une came gravée, une goupille sur mesure, un livret poinçonné, une pièce que quelqu'un attend pour se remettre debout. La vitesse se paie en masse : tout ce qui n'aide pas à courir a été retiré. Il n'a **qu'un bras**, l'autre épaule reçoit le tambour à plis qui l'équilibre. Ses jambes rendent l'énergie de chaque foulée, parce qu'une jambe à vérins seuls brûlerait trois fois plus.

## 3. Silhouette
Deux longues jambes à trois segments repliés en Z, un torse minuscule, un bras unique, et derrière une tige lestée qui fouette à chaque virage. Vu de face, on dirait un compas qui court. Il ne marche pas : il repart ou il s'affaisse.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille, masse | 2,05 m, 68 kg (local) |
| Puissance de pointe | 700 W (local) |
| Vitesse | 4 m/s de croisière, 6 en pointe (local) |
| Énergie | accumulateur de 3 kg, batterie de 150 Wh (6 kg), barillet K-E13 |
| Membres, yeux | 1 bras, 2 jambes, 1 balancier de queue ; 3 yeux |

**La foulée.** 2,4 appuis par seconde, contact de 0,22 s. Effort de pointe F = m g × (π/2) × (0,417/0,22) = **1 985 N**, trois fois son poids. Lames comprimées de 80 mm : k = 24,8 kN/m, énergie stockée ½ F x = **79 J**. Elles rendent 70 % (local) : il ne paie que 24 J par appui, **57 W**. Sans ressort : 190 W. Soit 95 W mécaniques à la cuve après un rendement de 0,6 (local).

**La cuve.** Au prorata de K-E01 à K-E04 : 3 kg d'eau, 762 kJ stockés, 12,3 Wh de travail. Isolée à 15 mm seulement (local), elle perd 139 W à +25 °C, 172 W à −9 °C. Autonomie = 762 000 / (95 × 17,2 + 172) = 422 s : **7 minutes, 1,7 km**. Il court donc d'un [poste](../../energie/poste-de-recharge/bras-d-injection.md) à l'autre, et les postes sont à chaque coin de rue (K-P07).

**La facture.** Trois heures de course et douze heures chaudes (local) dans la rue à −9 °C consomment 26,9 MJ, soit l'équivalent de **16,3 injections standard**, contre 8 pour un autre (K-A04). Au tarif d'1 th par charge standard : solde journalier 14 − 16,3 − 4,6 − 3 = **−9,9 th**, six fois le trou ordinaire (K-A07). Ceux qui vont le plus vite doivent le plus. La Fonderie le sait et les emploie elle-même.

**Freinage.** Sol sec, coefficient 0,5 : 1,6 m à 4 m/s. Givre, 0,15 : **5,4 m**. En virage de 5 m de rayon, il se penche de atan(4² / (5 × 9,81)) = 18°.

**Cinq questions (R-M01).** Vapeur à 16 bar au poste ; huile et ressorts ; course ; bouffées courtes et lames tièdes ; lui-même, lames contrôlées chaque soir à la loupe.

## 5. Anatomie
### BES-GAB-COUR-01 Lames de jarret
- **Matière, attache** : faisceau de cinq lames d'acier à ressort, rivées (Ø 6) au tibia, tirées par le talon.
- **Cotes** : 520 × 45 × 4 pour la maîtresse, lames courtes dégressives.
- **Mouvement** : fléchit de 80, se détend en 0,1 s.
- **Son** : « tchak » à l'appui, chant aigu en relevant.
- **Usure** : graphite noir entre les lames, bords bleuis.
- **Défaillance** : lame fêlée ; la jambe rend moins, il boite en zigzag. Une maîtresse rompue le jette à terre.

### BES-GAB-COUR-02 Balancier de queue
- **Matière, attache** : tube de cuivre mince articulé au bassin, boule de fonte au bout.
- **Cotes** : 900 de long, boule Ø 100, 3,5 kg.
- **Mouvement** : part à l'opposé avant le virage ; au freinage, se dresse.
- **Son** : sifflement de fouet.
- **Usure** : boule bosselée de tous les poteaux du quartier.
- **Défaillance** : axe grippé, les virages s'élargissent et il heurte les étals.

### BES-GAB-COUR-03 Crampons à vis sans fin
- **Matière, attache** : trois griffes d'acier trempé sous chaque sabot, axe commun.
- **Cotes** : griffes de 25 ; vis à un filet et roue de 30 dents module 0,5 (d = 15).
- **Mouvement** : 3 000 tr/min réduits à 100 ; sortie au quart de tour en 0,15 s. Irréversible : la griffe tient sans courant (rendement 45 %, K-M04).
- **Son** : « grric » à l'approche du givre.
- **Usure** : pointes émoussées, limées tous les deux jours.
- **Défaillance** : griffe bloquée dehors sur grille : accroche et culbute.

### BES-GAB-COUR-04 Tambour à plis
- **Matière, attache** : barillet de tôle émaillée à six alvéoles, à l'épaule sans bras.
- **Cotes** : Ø 220 × 300, 3,6 kg à vide, alvéole de 2 kg au plus.
- **Mouvement** : un sixième de tour présente une alvéole à la main unique ; chaque porte a sa serrure à lames.
- **Son** : cliquet de coffre.
- **Usure** : peinture des matricules de clients grattée et repeinte.
- **Défaillance** : serrure gelée ; le pli arrive mais ne sort pas, et le livreur est retenu avec.

### BES-GAB-COUR-05 Tête à trois vues
- **Matière, attache** : casque de laiton profilé, sur col court.
- **Cotes** : 190 × 160 × 180.
- **Mouvement** : un œil fixé à l'horizon, un baissé vers les trois mètres devant les sabots, un troisième au bout d'une tige, derrière, qui surveille le balancier et les poursuivants.
- **Son** : trompe à anche, deux notes, avant chaque croisement.
- **Usure** : flancs piqués de gravillons, hublot protégé d'un treillis.
- **Défaillance** : œil bas encrassé, il rate une marche.

### BES-GAB-COUR-06 Bras unique
- **Matière, attache** : ossature d'acier creux, câbles, main à trois doigts.
- **Cotes** : 680 au total, 2,8 kg.
- **Mouvement** : balance à l'opposé de la jambe gauche ; tient, sonne, tend.
- **Son** : quasi nul.
- **Usure** : doigts polis par les heurtoirs.
- **Défaillance** : câble gelé, main fermée sur le pli, qu'il faut prendre de force.

## 6. Expression (R-B05)
Canaux : **queue**, **trompe**, **posture** (hauteur du torse sur les lames), **cadence**. La peur : il s'accroupit à bloc, lames armées, queue raide, prêt à bondir sans savoir où. La joie : un petit saut sur place à la livraison, les lames chantent, la trompe donne les deux notes à l'envers. La fatigue : les appuis s'allongent, le « tchak » devient « chak », la cuve baissant, il ne lui reste qu'un pas traînant, genoux raides, vers le prochain poste.

## 7. Comportement, langage, vie sociale
Ils ne s'arrêtent pas pour parler : ils échangent trois mots au poste, pendant les 4 minutes (K-P02), et connaissent les [fixes](../fixes/portes-et-concierges.md) à la voix. Leurs signaux de trompe disent « je passe à gauche », « poste plein », « huissier en vue ». Ils vendent ce qu'ils voient ; on les paie pour ne pas regarder. Les [foules](../../ville/vie-de-rue/foules-et-comportements.md) s'ouvrent sur eux sans lever la tête. Au repos ils se couchent sur le flanc, jambes pliées, le tambour contre le mur : ils ne tiennent pas debout immobiles plus d'une minute sans dépenser.

## 8. Trois individus
- **Sifflet 6640** porte la trompe d'un huissier mort et les gens s'écartent plus vite qu'il ne voudrait. Il a essayé de la changer, puis il a remarqué le temps gagné.
- **Trois-Rues** a une dette si haute qu'il ne s'injecte plus qu'à demi-charge et s'arrête entre deux postes, chaque soir un peu plus tôt. Il a tracé à la craie sur les murs les endroits où il est tombé, pour qu'on l'y trouve.
- **La Boiteuse**, coursière à la lame gauche dépareillée, plus raide d'un quart, court en rebond inégal qu'aucun poursuivant n'arrive à anticiper. Elle refuse la lame neuve que le quartier s'est cotisé pour lui offrir.

## 9. Pannes et mort
Lame rompue en pleine course, chute à 4 m/s ; givre ; cuve froide entre deux postes, où le corps reste accroupi et le tambour scellé attend. La loi interdit d'ouvrir le tambour d'un coursier froid ; on attend le [huissier](../ordre-et-police/huissier-de-chaleur.md), qui prend le tambour, puis le reste (R-S02).

## 10. Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de lames, rivets, câbles ; lames animées par os de flexion, jamais par étirement. Cycles à 24 i/s : course en 10 images par appui et 20 par foulée, balancier en opposition avec 2 images d'avance avant virage, chute de 30 images. **Plan idéal** : travelling latéral à hauteur de lames dans les [Arcades](../../ville/strates/arcades.md), les passants flous au premier plan, les jambes nettes, chaque « tchak » soulevant un éclat de givre.
