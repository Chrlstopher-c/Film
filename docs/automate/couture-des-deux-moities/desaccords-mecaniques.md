# AUT-COUT-DESA : Désaccords mécaniques

[Couture](README.md) · [constantes](../../00-canon/03-constantes.md) · [règles](../../00-canon/02-regles.md)

## Fonction

Deux moitiés bien boulonnées ne bougent pas encore ensemble. La droite est raide, vive et gourmande en huile ; la gauche est molle au départ, régulière et lente à s'engager. Cet assemblage regroupe les pièces ajoutées après coup pour qu'elles se supportent, et les réglages qui se perdent en quelques jours.

**Cinq questions (R-M01).** Source : les tringles du régulateur, le poids et l'huile perdue. Transformation : retard par laminage, frottement. Mouvement : attentes, glissements. Rejet : chaleur infime, suintements, bruit. Entretien : par le 0417, au réveil et après chaque grosse charge.

## Principe et calculs

### Une pompe pour deux
Le moteur du bras ancien boit 63 mL/s sur les 75 disponibles (voir [adaptateurs](adaptateurs-d-energie.md)). Une flexion du coude droit, 72 mL (K-H07), qui prend 1 s seule (K-H06), en prend alors 72 / 12 = 6 s. Quand la gauche travaille, la droite s'englue. Le coude droit reste verrouillé et tient sa charge, mais n'avance plus.

### Le jeu
Au renversement de sens, la série III consomme d'abord son mou, rapporté au coude (local) : crabot 1,3°, chaîne du coude 1,5 mm à 73 mm de rayon (1,2°), relais d'épaule 1,5 mm à 24,5 mm, réduit par 12/36 (1,2°). Total 3,7°, soit 23 mm à 360 mm, au bec de la pince. À droite, l'huile se comprime seulement : 72 mL × 80 / 14 000 bar = 0,41 mL, 0,5 mm de tige, 0,5° au coude, 3 mm au bout. Une caisse tenue à deux descend donc de travers à chaque hésitation.

Les épaules ajoutent 2 mm d'écart sous 100 kg, leurs ressorts n'ayant pas la même raideur (voir [ceinture](../ossature/epaule-ceinture-scapulaire.md)).

### Le brin qui bat la mesure
Une chaîne molle est une corde : f = √(T / μ) / 2L. Brin de 400 mm, 0,6 kg/m (local) : elle résonne à 5 Hz pour T = 0,6 × (2 × 0,4 × 5)² = 9,6 N. Or le balancier donne 18 000 alternances à l'heure (K-C05), cinq par seconde. Au repos, quand la tension tombe près de 10 N, le brin lâche du coude gauche frémit avec le tic-tac et cogne son capot. Retendu, il se tait ; la première chose que les deux moitiés font en mesure est un défaut.

### Attendre
La boîte à crabots met 0,3 s à s'engager ; le tiroir droit répond aussitôt. Un retardeur d'huile sur la tringle du coude droit lui impose les mêmes 0,3 s : piston Ø 12, effort 0,5 N (la tringle n'en donne que 1), course 2, fuite par un capillaire de 12 mm long et 1,3 mm de diamètre, pour une huile à 0,03 Pa·s (local). À −9 °C (K-V04), viscosité prise dix fois plus forte, le retard passe à 3 s. Les matins d'hiver, la main neuve attend l'ancienne pendant trois secondes entières.

## Ce qui s'entend et ce qui coule

| Signe | Cause | Que faire |
|---|---|---|
| Miaulement, puis droite au ralenti | débit partagé | rien, c'est la loi |
| Deux chocs au lieu d'un à la prise | retardeur vide ou grippé | remplir au compte-gouttes |
| Battement à 5 Hz au repos | brin détendu | tendre à 5 mm de flèche |
| Raclement dans le dos quand il se penche | moitiés désalignées | pions et vis de couture |
| Froissement derrière l'oreille | fléaux en dispute | peigne à vérifier |
| Flaque sous le pied gauche | raccord de hanche | ligaturer, compléter la bâche |

**Fuites.** La série III n'a ni gorge, ni joint, ni bouchon de purge : toute huile qui lui arrive y reste ou tombe. Une goutte toutes les 30 s au raccord de hanche, 0,05 mL, sur 12 h, font 72 mL, soit 5 % du 1,4 L (K-H09). En burettes de 100 mL à 0,4 th (K-A09) : 0,29 th par jour. Le solde de −1,6 th (K-A07) devient −1,9. Le désaccord est payant.

## Pièces

### AUT-COUT-DESA-01 Retardeur d'accord

| Champ | Valeur |
|---|---|
| Fonction | Faire partir le coude droit en même temps que le gauche |
| Matière | Corps de bronze, piston d'acier rodé, clapet à bille, bouchon de laiton |
| Cotes (mm) | 40 × Ø 18 ; piston Ø 12 ; course 2 ; capillaire Ø 1,3 |
| Liaison | Sur la tringle de la voie 14, coude droit (local), des [relais](../regulateur/relais-et-commande.md) ; deux colliers au caisson droit |
| Mouvement | Lent à l'aller, libre au retour par le clapet |
| Usure visible | Vis de purge marquée d'un trait rouge, halo gras |
| Son | Aucun ; on n'entend que le silence avant le geste |
| Défaillance | Vide : la droite part seule, la charge pivote et échappe à la pince |

### AUT-COUT-DESA-02 Lisse de rainure

| Champ | Valeur |
|---|---|
| Fonction | Recevoir le frottement de la chaîne de colonne quand les moitiés se décalent |
| Matière | Bronze phosphoreux (K-M07), sacrifié avant le fer et l'acier |
| Cotes (mm) | Deux plats 300 × 8 × 3 ; rainure ramenée de 40 à 34 au droit des lisses |
| Liaison | Vis fendues Ø 4 sur les deux rives, numérotées |
| Mouvement | Fixe ; la [chaîne](../ossature/bassin-et-colonne.md) l'effleure au-delà de 1,5 de décalage |
| Usure visible | La lisse gauche porte un sillon, la droite est presque neuve |
| Son | Sifflement rêche à chaque redressement du dos |
| Défaillance | Lisse percée : la chaîne marque la rive, limaille dans la couronne |

### AUT-COUT-DESA-03 Peigne de fenêtre

| Champ | Valeur |
|---|---|
| Fonction | Guider les 24 fléaux qui traversent la couture et pèsent VII contre III |
| Matière | Porcelaine émaillée en deux demi-peignes |
| Cotes (mm) | Fenêtre 40 × 20 ; dents de 0,6 entre fléaux de 1 (38 occupés sur 40) |
| Liaison | Un demi-peigne par rive, serré par deux vis ; jeu absorbé entre les deux |
| Mouvement | Fixe |
| Usure visible | Encoches creusées aux voies 17 et 23, poussière de fer |
| Son | Froissement quand une moitié pousse et que l'autre refuse |
| Défaillance | Dent cassée : deux fléaux se chevauchent, la mâchoire commande la main |

### AUT-COUT-DESA-04 Lèchefrite

| Champ | Valeur |
|---|---|
| Fonction | Recueillir l'huile du joint de moteur et du tiroir avant qu'elle gagne le côté ancien |
| Matière | Tôle de cuivre pliée, bouchon à tête carrée |
| Cotes (mm) | 110 × 50 × 12 ; contenance 40 mL (local) ; pente 5° vers la droite |
| Liaison | Deux pattes sous le moteur à dents |
| Mouvement | L'huile y ballotte à chaque pas gauche |
| Usure visible | Vert-de-gris au pli, fond noir de suie et de limaille |
| Son | Goutte sonnante quand elle est vide, muette ensuite |
| Défaillance | Pleine et non vidée : débordement au premier buste penché, traînée sur la batterie |

Son contenu retourne à la [bâche](../energie-embarquee/multiplicateur-hydraulique.md) à travers un tamis : le 0417 ne jette rien.

### AUT-COUT-DESA-05 Aiguille de dévers

| Champ | Valeur |
|---|---|
| Fonction | Montrer de combien le tronc penche, pour régler à vide |
| Matière | Tige d'acier, lentille de plomb, secteur émaillé |
| Cotes (mm) | Tige 120 ; secteur ± 10°, un trait par degré |
| Liaison | Pendue sous la platine de sommet, dans la rainure |
| Mouvement | Pendule libre, freiné par une palette dans une coupelle d'huile |
| Usure visible | Émail rayé d'un côté ; second trait zéro gravé à la main, 2° à gauche |
| Son | Tintement si la coupelle est sèche |
| Défaillance | Tige tordue : il règle ses épaules sur un faux aplomb |

Le zéro d'origine suppose un corps symétrique. Le second est le sien.

## Montage et réglage dans l'ordre

1. Debout, à vide, aiguille sur le second zéro.
2. Tendre les chaînes gauches à 5 mm de flèche, puis lever et reposer deux fois.
3. Remplir le retardeur, commander les deux coudes : entre l'ordre et le départ, un tic et demi de balancier (0,3 s), des deux côtés.
4. Vérifier les traits de craie des vis, vider la lèchefrite, compléter la bâche.
5. Saisir une barre de 1 m à deux mains et la poser : les deux bouts doivent toucher ensemble.

## Pannes et réparation de fortune

- **Retardeur à sec** : huile de burette, bouchon retourné d'un quart.
- **Lisse percée** : la retourner bout pour bout.
- **Dent de peigne cassée** : lame d'émail taillée, tenue au bitume.

## Pour la 3D

Deux horloges d'animation : la droite part en 2 images avec dépassement amorti, la gauche marque 7 images d'arrêt, puis avance à vitesse constante et parcourt 23 mm de mou avant de porter. Le brin lâche oscille à 5 Hz, amplitude 2 mm, calé sur le [balancier](../regulateur/echappement-et-balancier.md). Goutte à la hanche toutes les 30 s. [Générateurs](../../production/pipeline/generateurs-parametriques.md) pour peigne, vis et chaînes (R-P04).

## Un détail qui raconte

La vis du retardeur est frappée d'un numéro de corps qui n'est pas 0417. La pièce vient d'un autre Ouvré, qui avait lui aussi un côté à attendre.
