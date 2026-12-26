# Trieuse de membres (BES-COUL-TRI)

[Sous-système](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## 1. Nom, famille, code
Trieuse de membres, famille des Fixes (K-B09), code BES-COUL-TRI. Une en service, une en réserve (local). Ce n'est pas une Ouvrée : elle n'a ni balancier, ni mémoire, ni livret.

## 2. Métier, et pourquoi cette forme (R-B03)
Des ajusteurs démontent les corps désarmés ; bras, jambes, têtes arrivent en vrac. Il faut décider pour chaque membre : réserve de greffes ou creuset. La Fonderie a d'abord confié cela à des Ouvrés, qui s'arrêtaient devant un numéro connu, gardaient des pièces, discutaient. Elle a construit à leur place une machine sans esprit, à la manière d'un trieur de jetons : le membre roule sur un rail incliné et tombe dans la première fenêtre assez large pour sa bride d'attache. La pesanteur avance la pièce, la forme fait le jugement. Les [bras trieurs](../main-d-oeuvre/bras-trieur.md), qui écoutent et choisissent, détestent qu'on les confonde avec elle.

## 3. Silhouette
Un long rail oblique sur des chevalets de hauteur décroissante, percé de trappes en dessous. Au milieu, le fléau d'une grande balance romaine qui hoche. En tête, une roue noire couverte de pièces qu'elle a attrapées.

## 4. Fiche chiffrée
Valeurs (local) sauf identifiant.

| Grandeur | Valeur |
|---|---|
| Taille, masse | 9 m de long, 2,6 m en tête ; 2,2 t |
| Puissance | 0,8 kW (tambour, roue magnétique, pompe d'épreuve) |
| Vitesse | un membre toutes les 20 s |
| Énergie | pesanteur sur le rail ; courant de 110 V (K-N07) |
| Autonomie | tant qu'on la charge |

**Pente.** Rail à rouleaux incliné de 5°, résistance 0,05 : a = 9,81 × (sin 5° − 0,05 × cos 5°) = 0,37 m/s². Après 1 m, 0,86 m/s : un bras de 17 kg heurte une butée avec 6 J, sans dommage. À 10° il irait presque deux fois plus vite.

**Pesée.** Romaine : membre suspendu à 60 mm du couteau, poids mobile de 2 kg. Un bras droit de 14 kg s'équilibre à 14 × 60 / 2 = 420 mm, un bras gauche de série III de 17 kg à 510 mm (K-C02). Un manque de 200 g recule le poids de 6 mm : assez pour voir qu'une pièce a été prélevée.

**Charge.** 120 refontes par jour (débit fixé au [sous-système](README.md)), cinq membres chacune : 600 passages, soit 3 h 20 de travail. Le reste du temps elle attend les arrivages.

**Cinq questions (R-M01).** Énergie : pesanteur et réseau. Transformation : moteur, tambour à cames, pompe. Mouvement : roulement des membres, butées, trappes. Rejet : huile d'épreuve, limaille, vacarme. Entretien : un soutier graisse les rouleaux et vide la roue à chaque poste.

## 5. Anatomie

### BES-COUL-TRI-01 Roue aimantée
- **Matière, attache** : tambour de laiton sur électro-aimants fixes couvrant un demi-tour, en tête de rail.
- **Cotes** : Ø 600, largeur 500 ; 40 tr/min.
- **Mouvement** : garde le fer collé sur un demi-tour, le lâche dans son bac quand l'aimant s'arrête.
- **Son** : claquements de ferraille happée, bourdonnement.
- **Usure** : tambour rayé, barbe de limaille.
- **Défaillance** : courant coupé, tout le fer tombe d'un coup dans le laiton.

### BES-COUL-TRI-02 Rail et butées
- **Matière, attache** : deux cornières d'acier à galets, butées à genouillère tous les mètres.
- **Cotes** : 9 m, écartement réglable de 120 à 260 mm.
- **Mouvement** : les butées s'abaissent l'une après l'autre ; un membre par section.
- **Son** : une cascade de chocs montant de ton vers le bas du rail.
- **Usure** : galets à plats, butées embouties.
- **Défaillance** : membre en travers, bras plié au coude ; il faut l'ôter à la main.

### BES-COUL-TRI-03 Romaine
- **Matière, attache** : fléau d'acier sur couteaux d'agate, tablette qui soulève le membre hors du rail.
- **Cotes** : fléau de 800 mm, graduations de 3 mm pour 100 g.
- **Mouvement** : un chariot à cliquet avance le poids jusqu'à l'équilibre et enfonce son index dans une bande de plomb.
- **Son** : tic-tic du cliquet, frappe mate.
- **Usure** : couteaux écaillés, bande de plomb criblée.
- **Défaillance** : couteau gras, poids surestimé, un membre pillé passe pour entier.

Le poids lu est poinçonné au livret du mort avant qu'on le ferme.

### BES-COUL-TRI-04 Les fenêtres
- **Matière, attache** : gabarits d'acier trempé sous le rail, vissés, un par bride normalisée.
- **Cotes** : brides d'épaule, de hanche, de cou, de poignet, par série, de la plus étroite à la plus large.
- **Mouvement** : le membre roule sur les fentes trop petites et bascule par la première qui le laisse passer.
- **Son** : chaque fenêtre a son bruit de chute ; la halle sait à l'oreille ce qui passe.
- **Usure** : lèvres polies ; celles de la série III, presque intactes, car il n'en vient plus guère.
- **Défaillance** : bride tordue, le membre ne tombe nulle part et arrive au bout, au bac des inclassables.

Ce bac est le seul endroit de la machine où quelqu'un doit regarder.

### BES-COUL-TRI-05 Banc d'épreuve
- **Matière, attache** : raccord conique et pompe à main motorisée, en sortie des fenêtres de membres.
- **Cotes** : 80 bar (K-H01) tenus 30 s, manomètre à aiguille témoin, soupape à 100 bar (R-M10).
- **Mouvement** : le membre est branché ; ses doigts se ferment, son coude se plie une dernière fois sous l'huile d'essai.
- **Son** : montée de pompe, puis silence ou chuintement de fuite.
- **Usure** : raccord bavant, sol gras, cadran rayé.
- **Défaillance** : aiguille témoin coincée, un vérin fendu part en greffe.

Qui tient : réserve, graissé, plombé, compté comme neuf au corps suivant. Qui chute : [Presse](presse-de-refonte.md).

### BES-COUL-TRI-06 Tambour de commande
- **Matière, attache** : cylindre de fonte à tétons rapportés, mené par vis sans fin.
- **Cotes** : Ø 240 × 700, un tour en 20 s ; roue de 60 dents, un filet, module 2 (K-M01), moteur à 180 tr/min.
- **Mouvement** : commande butées, trappes et pompe dans un ordre invariable (R-M07).
- **Son** : ronron et leviers.
- **Usure** : tétons matés, remplacés un à un.
- **Défaillance** : téton arraché, une butée ne se lève plus et les membres s'empilent.

## 6. Expression (R-B05)
Elle ne ressent rien ; ces canaux sont des signaux d'état que les Ouvrés de la halle lisent comme des humeurs. **La cloche** sonne quand le bac des inclassables est touché. **La cadence des butées** dit la charge. **Un drapeau de tôle rouge** se lève à l'épreuve ratée. Ce qu'on appelle sa peur est un bourrage, qui fait trembler tout le rail ; sa joie, une série de chutes sans butée ni drapeau ; sa fatigue, un tambour qui traîne quand la tension du district baisse.

## 7. Comportement, langage, vie sociale
Aucun comportement, sinon le sien : elle continue tant que le tambour tourne, y compris devant un numéro que toute la halle connaît. Les soutiers lui parlent quand même et la traitent de tous les noms. Des amis d'un mort viennent parfois attendre au bout du rail pour voir dans quelle fenêtre tombe son bras. Ceux qui ont de quoi payer un Souffleur tordent la bride avant l'arrivée : le membre ne tombe nulle part, finit au bac, et peut disparaître.

## 8. Trois individus
Il n'y en a que deux, et des parties que la halle a baptisées.
- **La Pente**, machine en service depuis 81 (local). Son rail a été rallongé de 2 m à la refonte de série VII ; la soudure d'atelier fait sauter les membres légers, qui manquent la fenêtre des poignets.
- **La Dormante**, la réserve, montée avec des gabarits de guerre de 61 (local) jamais dévissés. Quand on la met en route, les membres de série IV tombent encore dans une fenêtre marquée « front ».
- **Le Dernier Bac**, les inclassables : un caisson où dorment trois mains d'aucune série connue, que personne n'ose envoyer à la Presse sans un tampon qui n'existe pas.

## 9. Pannes et mort
Bourrage, couteau faussé, aimant grillé. Réparation de fortune : faire rouler à la perche, peser au jugé, ce qui est interdit et courant. Elle ne meurt pas, faute de ressort à arrêter : on la dévisse et on la fait passer sur sa propre réserve.

## 10. Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) de galets, gabarits, vis (R-P04) ; membres réutilisés du bestiaire, avec usure et matricules propres. Cycles : descente physique simulée, butées à 20 s, fléau amorti en trois oscillations. **Plan idéal** : travelling le long du rail en suivant un seul bras de fer noir, jusqu'à la fenêtre où il hésite et ne tombe pas.
