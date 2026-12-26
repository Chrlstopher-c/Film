# Presse de refonte (BES-COUL-PRES)

[Sous-système](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## 1. Nom, famille, code
Presse de refonte, famille des Fixes (K-B09), code BES-COUL-PRES. Deux en service (local). Son vestibule s'appelle l'Antichambre.

## 2. Métier, et pourquoi cette forme (R-B03)
Elle reçoit des corps froids ou saisis et rend des disques vierges d'un côté, des paquets de métal de l'autre. Un corps ne s'écrase pas tel quel : un accumulateur sous pression éclate, une batterie répand sa potasse, un ressort bandé traverse la tôle. La Presse est donc d'abord une longue table où l'on désarme, puis une chambre. Cette chambre n'a pas de mâchoire : elle se rétrécit par trois parois, l'une après l'autre, parce qu'un paquet serré dans trois directions entre dans un creuset sans se défaire. La [procédure](../../societe/fonderie/procedure-de-refonte.md) exige qu'aucun cahier n'y parvienne.

## 3. Silhouette
Un bloc bas et très long, précédé d'une longue table à rouleaux. Sur la table, deux bras fins, dont l'un tient une clé. Au fond, trois gros cylindres orientés à angle droit, coiffés de leurs purges.

## 4. Fiche chiffrée
Valeurs (local) sauf identifiant.

| Grandeur | Valeur |
|---|---|
| Taille, masse | 14 × 4 × 3,5 m ; 38 t |
| Puissance | 60 kW en pointe au serrage |
| Vitesse | un paquet en 3 min |
| Énergie | Veine 10 bar (K-N06), huile à 9 puis 180 bar ; 24 V pour l'Antichambre |
| Autonomie | illimitée |

**Serrage.** Piston de vapeur Ø 560 sur plongeur d'huile Ø 125 : rapport de surface 20, soit 9 bar effectifs devenant 180 bar. Cylindre Ø 360 : π × 180² × 18 MPa = **1,83 MN**. Sur la face finale de 300 × 300 mm, 20 MPa, assez pour souder à froid les tôles minces entre elles.

**Vapeur.** Courses de 300, 300 et 850 mm, soit 148 L d'huile. L'approche se fait à 9 bar, litre de vapeur pour litre d'huile : 130 L. Seuls les 60 derniers mm de chaque paroi passent à 180 bar : 18 L d'huile, 360 L de vapeur. Total 0,49 m³ à 5,15 kg/m³, **2,5 kg** par paquet, plus de trois charges d'accumulateur (K-E03).

**Paquet.** 30 kg de laiton à 70 % de compacité : 5,1 L, un bloc de 300 × 300 × 57 mm.

**Un métal par paquet.** Plus de 0,3 % de cuivre fend l'acier au forgeage : rien n'entre dans la chambre sans être passé par la [Trieuse](trieuse-de-membres.md).

**Cinq questions (R-M01).** Énergie : Veine et dynamos de district. Transformation : intensificateurs, vérins, moteurs. Mouvement : rouleaux, clé, outils, trois parois. Rejet : vapeur détendue, huile usée en cuve, fracas. Entretien : une équipe de soutiers vide les cuves chaque poste et remplace les joints.

## 5. Anatomie

### BES-COUL-PRES-01 Gouttière de vidange
- **Matière, attache** : table à rouleaux de fonte sur cuves séparées par des cloisons.
- **Cotes** : 5 m × 900 mm ; cuves d'huile, d'eau, d'électrolyte.
- **Mouvement** : on purge l'accumulateur jusqu'à zéro au manomètre (R-M10), on dépose le bouchon, on retire la batterie, on perce le point bas : 1,4 L d'huile brune (K-H09).
- **Son** : sifflement long qui descend, puis goutte à goutte.
- **Usure** : table noire, cloisons rongées côté potasse.
- **Défaillance** : purge bouchée, manomètre à zéro menteur, la cuve saute sous la paroi.

### BES-COUL-PRES-02 Le bras à la clé
- **Matière, attache** : bras à trois axes, clé carrée de 9 mm sur frein à patins.
- **Cotes** : couple de 0,8 N·m ; 40 tours (K-E14) à rebours.
- **Mouvement** : lève le cliquet et accompagne le [barillet](../../automate/regulateur/barillet-et-remontage.md) jusqu'à vide. Les 134 J du ressort passent en chaleur dans les patins (R-M04).
- **Son** : rochet inversé, régulier, puis plus rien. Le balancier s'arrête quelque part au milieu des quarante tours.
- **Usure** : manche poli ; patins changés chaque semaine.
- **Défaillance** : frein lâche, la clé fouette et casse le bras.

Pour un corps froid, le geste est une formalité. Pour un insolvable saisi vivant, c'est lui qui le tue. La Fonderie le range sous la ligne « mise en sécurité ».

### BES-COUL-PRES-03 Banc d'effacement
- **Matière, attache** : tour à deux broches en bout d'Antichambre ; presse à dériver les arbres à cames.
- **Cotes** : cames tournées à Ø 28 ; cylindres confiés à la [Graveuse](graveuse-de-cames.md) pour le rabot.
- **Mouvement** : chaque came est démontée, tournée, comptée, poinçonnée. Un témoin du métier signe la plaque de comptage.
- **Son** : grincement bref, répété vingt-quatre fois.
- **Usure** : mandrins marqués, montagne de rubans de laiton.
- **Défaillance** : compte faux. Une came manque, et quelqu'un, quelque part, gardera un geste.

Tout mécanisme de cahier que ce banc rend à la réserve porte son poinçon. On le lit sur le bras du passeur du 0417, la pièce même qui laisse remonter l'[autre cahier](../../automate/regulateur/memoire-et-double-esprit.md).

### BES-COUL-PRES-04 La chambre à trois parois
- **Matière, attache** : caisson de tôles de 80 mm à plaques d'usure boulonnées.
- **Cotes** : chargement 900 × 600 × 600 ; sortie 300 × 300 × hauteur libre.
- **Mouvement** : couvercle rabattu, puis poussée latérale, puis poussée en bout ; éjection par la dernière paroi.
- **Son** : trois coups sourds séparés par les purges ; les burettes tintent deux rues plus loin.
- **Usure** : plaques rayées, coins matés, un matricule parfois imprimé à l'envers dans l'acier.
- **Défaillance** : morceau dur oublié (axe trempé), plongeur grippé à mi-course.

### BES-COUL-PRES-05 Intensificateurs
- **Matière, attache** : trois cylindres doubles en fonte, tiroirs à main et à came, soupapes tarées à 200 bar.
- **Cotes** : Ø 560 / Ø 125, course 500.
- **Mouvement** : un par paroi, rappel par contre-vapeur.
- **Son** : halètement, puis claquement de soupape en fin de course.
- **Usure** : presse-étoupes suintants, calorifuge de laine de laitier rapiécé.
- **Défaillance** : joint soufflé, brouillard d'huile chaude, la halle évacue.

## 6. Expression (R-B05)
Canaux : **vitesse de la clé**, **hauteur du couvercle**, **ordre de ses purges**, **aiguille d'un grand manomètre** tourné vers la salle. La peur, quand un corps arrive avec un balancier qui bat encore : la clé reste levée, et elle sonne le contrôleur au lieu de commencer. La joie : un corps vide de tout sauf du métal, qu'elle expédie sans s'arrêter. La fatigue : les trois coups se rapprochent parce qu'elle ne finit plus ses purges.

## 7. Comportement, langage, vie sociale
Le [fourgon](../ordre-et-police/fourgon-de-refonte.md) recule contre sa table ; elle répond d'un coup de purge pour « reçu ». Entre deux corps elle ne parle à personne, et les soutiers non plus. Elle tient une règle que le règlement ignore : la clé tourne à un tour toutes les deux secondes, plus lentement qu'au remontage, pour un mort comme pour un saisi. Le bureau a chronométré la perte et ne l'a pas corrigée, parce que les témoins signent plus volontiers.

## 8. Trois individus
- **La Bielle** a cassé en 90 (local) une bielle de sa poussée latérale. La file s'est allongée, des corps sont repartis vers les ateliers sans passer par le banc, dont la Dix-Neuf de la [colonie de bras](../main-d-oeuvre/colonie-de-bras.md). On lui fait porter la faute ; elle n'a rien rectifié.
- **La Seconde**, sa jumelle installée après elle, compte à voix de manomètre : l'aiguille monte d'une graduation par corps traité dans le poste, et elle refuse de la remettre à zéro devant un saisi.
- **Trois-Coups**, la plus vieille, démolie en 88 (local), survit par sa porte d'Antichambre, remontée sur la Bielle, avec ses traits de craie.

## 9. Pannes et mort
Joint soufflé, paroi en travers, tiroir collé. Réparation de fortune : faire revenir la paroi au palan, serrer le presse-étoupe à la masse. Elle meurt par morceaux et finit dans sa jumelle, qui fait le travail comme pour un autre : clé, banc, tri, trois coups.

## 10. Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de rouleaux, rivets, joints. Cycles : clé à 0,5 tr/s ; parois de 48 images chacune, avec recul de 2 mm à la décharge ; volutes à chaque purge (R-V04). **Plan idéal** : plan fixe sur la clé et le hublot, la chambre floue au fond ; les trois coups arrivent hors champ pendant qu'on regarde le balancier ralentir.
