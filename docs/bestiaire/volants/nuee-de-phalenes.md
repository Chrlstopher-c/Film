# Nuée de phalènes (BES-VOL-PHAL)

## 1. Nom, famille, code
Phalène à chaleur, famille des Volants, code BES-VOL-PHAL. Une nuée compte environ 300 pièces (local). Elle n'est pas consciente, ni seule ni ensemble. À ne pas confondre avec les [phalènes de suie](../menuaille/phalenes-de-suie.md), espèce de la menuaille.

## 2. Métier, et pourquoi cette forme
La ville perd de la chaleur par ses joints, ses murs et ses piquages clandestins. La Fonderie lâche des nuées à la tombée de la nuit ; au matin, là où elles se serrent, elle envoie un vannier. Elles n'ont ni carte ni message : chacune ne sait que tourner vers le plus chaud. Comme un ressort de quelques grammes ne vole presque pas, la forme est tout en voilure mince : elle tombe lentement et se laisse remonter par l'air chaud qu'elle cherche. Deux longues lames à l'avant servent de nez thermique, et des griffes s'accrochent aux parois tièdes (R-B03).

## 3. Silhouette
Quatre ailes en éventail, fines au point de luire par transparence. Deux longues antennes plates et recourbées, plus longues que le corps. Une queue en lame verticale, qui frémit.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | envergure 20 cm, corps 5 cm |
| Masse | 22 g (K-B06 : 20 g au moins) |
| Vitesse | 4,3 m/s en plané, chute de 1,1 m/s |
| Puissance | 0,8 à 1 W en battement |
| Énergie | air chaud de la ville ; ressort pour l'envol |
| Autonomie | 1,5 s de battement, puis le plané |

**Plané.** Voilure 0,022 m², portance 0,8 : v = √(2 × 0,022 × 9,81 / (1,3 × 0,022 × 0,8)) = 4,3 m/s. Finesse 4 (local) : chute 1,1 m/s. Un jet de fuite monte de plusieurs mètres par seconde : elle s'y maintient sans dépenser. La tiédeur d'un mur ne monte qu'à 0,5 m/s : elle s'y pose et grimpe.

**Ressort.** 6 g d'acier à 200 J/kg (local) = 1,2 J. Battement : 0,022 × 9,81 × 3 m/s / 2 / 0,4 = 0,8 W. Soit 1,5 s et 4 à 6 m : un saut, pas un voyage.

**Portée.** Lâchée de 30 m, elle plane environ 120 m avant de devoir trouver de la chaleur.

**Fuite typique.** Un piquage qui perd 5 kg de vapeur par heure relâche près de 3,7 kW, contre 173 W pour le calorifuge d'un gabarit dehors à −9 °C (K-E08). La nuée trouve les deux ; elle préfère la fuite.

## 5. Anatomie

### BES-VOL-PHAL-01 Voilure
- **Matière et cotes** : quatre ailes de laiton battu de 0,02 mm, nervures de fil Ø 0,2 mm, dessous émaillé blanc par bandes, dessus nu.
- **Mouvement** : battement à 12 Hz pendant le saut, puis dièdre fixe en plané ; les deux ailes d'un même côté se chevauchent.
- **Son** : tintement de pointe fine sur du fer-blanc.
- **Usure** : bords dentelés par les chocs, émail écaillé qui devient noir de suie.
- **Défaillance** : nervure décollée, elle tombe en vrille et reste au caniveau.

### BES-VOL-PHAL-02 Antennes à bilame
- **Matière et cotes** : deux lames laiton et fer soudées, 30 × 2 × 0,1 mm, séparées par une cloison de fer-blanc qui cache chacune à la source de l'autre.
- **Calcul** : flèche = 0,75 × (19 − 12)·10⁻⁶ × ΔT × L² / h ; pour ΔT = 10 K : 0,47 mm, portée à 4,7 mm au gouvernail par un levier 1:10.
- **Fonction** : la lame la plus chaude se courbe et incline la queue du côté de la source ; aucune énergie dépensée.
- **Son** : muet.
- **Usure** : suie sur une lame : elle chauffe moins et tire la phalène de travers.
- **Défaillance** : lames tordues, elle tourne autour d'un lampadaire éteint.

### BES-VOL-PHAL-03 Gouvernail et lest
- **Matière et cotes** : lame d'acier de 25 × 20 mm sur deux pointes ; bille de plomb de 1 g coulissant dans un fourreau de cuivre, qui cabre ou pique selon la pente.
- **Fonction** : tenir l'assiette sans organe actif.
- **Son** : un « tic » quand la bille bute.
- **Usure** : pivots ovalisés.
- **Défaillance** : bille collée de graisse, plané en piqué.

### BES-VOL-PHAL-04 Ressort de saut
- **Matière et cotes** : spiral d'acier de 6 g dans un barillet de 18 mm ; pignon de 12 dents contre roue de 60, module 0,3 (K-M01, a = 0,3 × 72 / 2 = 10,8 mm), bielle aux deux ailes.
- **Fonction** : déclenché par la détente d'une antenne ou par un choc, il donne un saut unique pour passer d'un air chaud à un autre.
- **Son** : bourdonnement bref, comme une crécelle minuscule.
- **Usure** : spiral fatigué, saut de plus en plus court.
- **Défaillance** : déclenché à l'arrêt, il se vide contre la paroi.

### BES-VOL-PHAL-05 Griffes de paroi
- **Matière et cotes** : six crochets d'acier de 4 mm, ressort de rappel.
- **Fonction** : s'agripper à une conduite, un joint, un capot ; elle y reste tant que la paroi est tiède, et le ressort des crochets se relâche au froid par une petite lame bilame.
- **Son** : grattement sec.
- **Usure** : pointes émoussées, marques en pointillé sur les conduites des Presses.
- **Défaillance** : griffe coincée dans un rivet, elle cuit sur place et son émail craque.

**Cinq questions (R-M01)** : énergie, la chaleur perdue et un ressort ; transformation, ascendance, bilame, engrenages ; mouvement, plané, virage, saut ; rejet, frottement et bruit, aucun gaz ; entretien, le ramasseur à l'aube, pinceau et remontoir.

## 6. Expression
Canaux : le timbre de la nuée, la couleur montrée (blanc au-dessus, laiton au-dessous), la forme de l'amas, la cadence des sauts.
- **Peur** (un courant froid, une alerte) : la nuée s'éparpille à plat, tous les blancs cachés.
- **Joie** (une fuite forte) : colonne qui tourne, éclairs blancs, chœur de tintements.
- **Fatigue** (l'aube) : les amas collent, immobiles, ne sautent plus.

## 7. Comportement, langage, vie sociale
Aucun langage : une phalène qui a trouvé de la chaleur en attire d'autres parce que leurs ailes la réchauffent un peu et que l'air y monte. L'amas est une carte involontaire. Au petit matin, les ramasseurs (gabarits à trémie) les cueillent au crochet, les rangent sur un tambour à 40 logements et les remontent : 300 pièces × 1,2 J, moins de 400 J pour la nuée. Les [Souffleurs](../../societe/factions/souffleurs.md) posent des leurres, réchauds sans conduite, et les nuées s'y pressent ; le [vannier](../ordre-et-police/vannier.md) coupe alors un quartier qui n'avait rien. Un insolvable caché dans une alcôve froide perd ses 173 W dans les murs : une nuée sur une porte vaut une dénonciation.

## 8. Trois individus
La nuée n'a pas de personnes ; les ramasseurs en ont trois.
- **La Borgne** n'a qu'une antenne et vire toujours à droite. Un ramasseur la relâche chaque soir devant le même mur, où elle tourne en rond sans jamais désigner personne.
- **La Dorée** a perdu tout son émail et luit seule dans la nuée. Les endettés des [Presses](../../ville/strates/presses.md) la prennent pour un signe et déplacent leur poêle avant qu'elle arrive.
- **Numéro 0** ne porte pas de numéro : l'emboutisseuse l'a sauté. Comme elle n'est inscrite nulle part, son ramasseur l'a gardée sur son épaule, et la nuée ne s'est jamais plainte.

## 9. Pannes et mort
Aile pliée, antenne encrassée, ressort cassé, griffes collées. On redresse à la pince fine, on lave les lames à l'huile légère. La phalène n'a pas de mémoire : sa mort est un déchet de 22 g, ramassé avec la cendre et renvoyé à la refonte. Une nuée meurt quand le ramasseur ne vient pas trois matins : les pièces dorment sur les conduites comme une croûte de laiton.

## 10. Pour la 3D
- **Générateurs** : aile paramétrique à nervures, instances par nuée avec variations d'usure (R-B07), engrenages module 0,3.
- **Animations** : agents en nuée pilotés par un champ de température, saut de 1,5 s, plané, pose, ascension en colonne.
- **Rendu** : translucidité, reflets ambrés, blanc qui clignote au virage ; préférer 300 instances et un niveau de détail réduit au-delà de 3 m.
- **Plan idéal** : une ruelle noire ; une seule phalène tombe, puis cent, et toutes se posent sur un mur où rien ne devrait être chaud.
