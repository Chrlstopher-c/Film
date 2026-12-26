# Bras soudeur et riveur (BES-BRAS-SOUD)

## 1. Nom, famille, code
Bras soudeur et riveur, famille des Bras, code BES-BRAS-SOUD.

## 2. Métier, et pourquoi cette forme
Il ferme les chaudières, les caissons et les coques. Une couture tourne autour d'un cylindre, monte, passe sous un fond bombé : il faut six axes pour donner à l'outil n'importe quelle position et n'importe quelle inclinaison (R-B03). Un même Bras change de main : une riveuse en C, ou une pince porte-baguette à arc. On le reconnaît au petit four qu'il porte à son pied, car un rivet se pose rouge.

## 3. Silhouette
Une colonne courte, un long poignet à trois renflements, et au bout un grand croissant de fer, ou une aiguille qui crache des étincelles. Sur le flanc, un écran rond qu'il fait tourner devant son œil. À ses pieds, un brasero et une chaîne de godets.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | 3,05 m d'épaule à outil (1,4 + 1,2 + 0,45), colonne de 0,9 m |
| Masse | 650 kg |
| Charge | 100 kg (riveuse de 90 kg) |
| Puissance | 9 kW en pointe (K-B03), dont 7,5 kW pour l'arc |
| Vitesse | 1,2 rad/s aux axes, soudure à 4 mm/s (local) |
| Énergie | Veine 10 bar, huile 80 bar ; 9 kW × 25,6 = 231 kg/h, piquage de 25 mm |

**Six axes.** A1 azimut ±170°, A2 épaule −30° à +110°, A3 coude ±140°, A4 roulis d'avant-bras ±180°, A5 flexion de poignet ±110°, A6 roulis d'outil. Posture sous un ballon (θ2 = 60°, θ3 = −90°, θ5 = −60°, angles A4 et A6 nuls) : r = 1,4·cos 60° + 1,2·cos 30° = 1,74 m ; hauteur 0,9 + 1,21 − 0,60 − 0,45 = 1,06 m.

**Couple d'épaule, bras tendu.** 180 kg à 0,7 m, 130 kg à 2,0 m, 100 kg à 3,05 m : 6,8 kN·m. Un vérin de 100 mm sur 0,22 m donne 13,8 kN·m, marge 2.

**Effort de rivetage.** Rivet de 20 mm à chaud, tête de 32 mm (804 mm²), résistance à chaud 150 MPa, facteur de confinement 3 (local) : F = 362 kN. À 80 bar il faudrait un vérin de 240 mm ; un intensificateur 4:1 au poignet porte l'huile à 320 bar et le vérin tombe à 120 mm. La haute pression ne franchit aucune articulation (R-M05). Couture de 6 m au pas de 60 mm (K-M06) : 101 rivets, un toutes les 8 s, 13 min 30.

## 5. Anatomie

### BES-BRAS-SOUD-01 Socle, four à rivets et godets
- **Matière et cotes** : socle de fonte Ø 800 mm, vanne, manomètre, purge ; four de brique Ø 300 mm soufflé à la vapeur, chaîne de 12 godets d'acier.
- **Fonction** : le rivet sort vers 1 000 °C et doit être écrasé en moins de 15 s (local).
- **Mouvement et son** : cliquetis des godets, souffle du foyer.
- **Usure et panne** : brique vitrifiée, cendre autour. Soufflage bouché : rivets trop froids qui se fendent. Rejet et entretien : cendre vidée à chaque équipe (R-M01).

### BES-BRAS-SOUD-02 Riveuse en C
- **Matière et cotes** : étrier d'acier forgé, gorge de 450 mm, bouterolles trempées, vérin Ø 120 mm, course 40 mm, 452 mL d'huile à 320 bar par coup, soit 1,8 L pris à 80 bar.
- **Principe** : l'effort de 362 kN se referme dans le C ; le bras ne porte que 90 kg. C'est toute la raison de la forme.
- **Mouvement et son** : avance, serrage, maintien 2 s ; un choc mat, sans martèlement, puis le sifflement du retour.
- **Usure et panne** : bouterolle évasée, têtes de travers ; étrier fêlé, le coup sonne faux.

### BES-BRAS-SOUD-03 Poignet à trois axes
- **Matière et cotes** : carter de laiton ; flexion par pignon de 18 et roue de 72, module 2, a = 2 × (18 + 72) / 2 = 90 mm (K-M02) ; roulis d'outil par vis sans fin irréversible, rendement 45 % (K-M04).
- **Calcul** : 90 kg à 0,3 m font 265 N·m ; au pignon, 265 / (4 × 0,96) = 69 N·m.
- **Mouvement** : la vis retient l'outil si la pression tombe.
- **Son, usure, panne** : plainte de la vis ; bronze usé, l'outil prend du jeu et le cordon ondule.

### BES-BRAS-SOUD-04 Pince à arc et dynamo de pied
- **Matière et cotes** : pince de cuivre à manchon de porcelaine, baguette de fer de 4 mm ; dynamo à courant continu 30 V, 150 A, entraînée par sa propre petite machine dans le socle.
- **Calcul** : 4,5 kW à l'arc ; à 60 % (local), 7,5 kW mécaniques, 192 kg de vapeur par heure. Puiser sur le 110 V (K-N07) par résistance gaspillerait les trois quarts.
- **Liaison** : deux câbles gros comme le poignet, pendus à un col de cygne.
- **Son et usure** : grésillement gras, porcelaine noircie, perles de métal figées sur tout ce qui l'entoure.
- **Panne** : arc collé, baguette rouge sur toute sa longueur.

### BES-BRAS-SOUD-05 Œil et écran tournant
- **Matière et cotes** : lentille Ø 45 mm à mosaïque de sélénium 19 × 19 points (K-C04) ; disque de verre fumé Ø 180 mm et disque de verre clair sur un même bras à came.
- **Fonction** : le verre noir bascule devant l'œil à l'instant où l'arc jaillit ; le bras soude presque aveugle, en suivant le bord éclairé.
- **Mouvement et son** : moteur à courant continu (R-M06), claquement sec juste avant chaque arc.
- **Usure et panne** : picots de métal sur le verre ; écran bloqué, mosaïque brûlée, points morts dans la vue.

### BES-BRAS-SOUD-06 Palpeur de couture
- **Matière et cotes** : roulette d'acier Ø 30 mm sur tige à ressort, 60 mm devant l'outil.
- **Fonction** : elle suit le joint et déplace le tiroir d'huile du poignet : le Bras corrige sans réfléchir, par came et tiroir (R-M07).
- **Son et panne** : chuintement ; tige tordue, le cordon part à côté et il faut tout buriner.

## 6. Expression
- **Écran** : relevé haut, curiosité ; rabattu sans arc, il boude ou refuse de voir.
- **Arc** : de brefs éclairs sans souder sont des appels, lisibles d'un bout à l'autre du chantier quand les coups se perdent.
- **Riveuse** : ouverte et fermée à vide deux fois, assentiment.
- **Four** : il force le soufflage quand il s'emporte, jet d'escarbilles.

La peur serre la riveuse sur la pièce, seule chose à tenir. La joie est un cordon signé d'une boucle. La fatigue espace les rivets et il en laisse refroidir.

## 7. Comportement, langage, vie sociale
Ils travaillent par deux de part et d'autre d'une tôle, sans se voir : tout passe par la coque, et le choc du rivet sert de point final. Leur politesse veut qu'on attende le coup de l'autre avant de répondre. Ils collectionnent les bouterolles usées. Des [scarabées riveurs](../menuaille/scarabees-riveurs.md) glanent leurs chutes ; les Bras les chassent mal, et certains leur laissent les têtes ratées.

## 8. Trois individus
- **Point-Fin**, chaudronnerie des Presses. Son cordon est si régulier qu'on le donne en modèle ; il le gâche exprès d'un grain tous les mètres pour qu'on sache que c'est lui.
- **Rougette**, série VII. Elle a continué à river une cuve alors que son voisin d'en face s'était tu, et depuis elle tape son nom avant chaque rivet pour entendre une réponse.
- **Quatre-Fois**, coque de dragueur au bassin. Quatre reprises à l'épaule, quatre plaques de matricule superposées, toutes limées sauf celle du dessous.

## 9. Pannes et mort
Flexible de 80 bar crevé : brouillard d'huile que l'arc enflamme ; une vanne à boisseau au pied coupe tout (R-M08). Joint d'intensificateur : la bouche n'écrase plus qu'à moitié, on double le temps de maintien en attendant le joint neuf. Sa mort la plus fréquente : la coque est finie, l'atelier déménage, personne ne paie son dévissage, et la vanne est fermée.

## 10. Pour la 3D
Générateurs : rivets (K-M06), poignet à engrenages, flexibles, coutures paramétriques qui se garnissent au passage de l'outil ; arc en lumière ponctuelle instable avec ombres dures. Cycles : rivetage de 8 s, soudure avec écran, chaîne de godets synchronisée. Plan idéal : intérieur obscur d'un ballon de chaudière, seuls des rivets rouges traversent les trous, un choc après l'autre.
