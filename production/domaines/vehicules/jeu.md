# Véhicules : ce que la rue fait et ce que le joueur en tire

Échelle : une journée dure 48 minutes réelles, donc une heure du quartier en dure 2. Les vitesses sont en secondes réelles. Les chiffres sans constante sont (local).

## Qui passe, quand

| Véhicule | Voie | Heures | Largeur, vitesse |
|---|---|---|---|
| Porteuse de vapeur | file intérieure | 5 h 30, 17 h 30, et sur appel | 1,5 m, 1,8 m/s |
| Triporteur | file intérieure | toutes les 4 h, de 5 h à 22 h | 1,1 m, 2,5 m/s |
| Roue de pli | file intérieure | toutes les 3 h, de 6 h à 20 h | 0,8 m, 4 m/s |
| Citerne | file intérieure | 8 h, 15 h | 1,5 m, 1,5 m/s |
| Chèvre à vapeur | file intérieure | 8 h à 17 h | 1,9 m, 1 m/s |
| Colmateuse | file intérieure | à chaque fuite | 1,5 m, 5 m/s |
| Dameur, derrière la balayeuse | file extérieure | deux tours, 22 h à 5 h | 1,9 m, 1 m/s |
| Porte-corps | file extérieure | 5 h 10 | 1,4 m, 0,6 m/s |
| Draisine | voie est du tramway | 2 h à 4 h | 1,5 m, 3 m/s |
| Berline | voie est, puis ouest | 10 h 40, 17 h 20 | 1,5 m, 1,2 m/s |

## Sept règles

**1. Une file ne double pas.** La rue fait 6 m : derrière la chèvre, tout le monde roule à 1 m/s. La colmateuse sonne et attend comme les autres. Le joueur debout sur la voie arrête la file.

**2. Les postes vivent de ce qu'on leur porte.** Le triporteur part de la dynamo avec huit caisses à 300 Wh. À chaque poste, il échange les plus vides. Vanne de la dynamo fermée, il reste à quai et la roue de pli se couche sur sa béquille : les râteliers s'éteignent un par un. Le joueur peut porter une caisse de 12 kg de la cage au râtelier : 0,1 th la caisse, et la file avance.

**3. Un corps arrêté lance une course.** Il reste 3 h 20, soit 6 min 40 réelles. Un voisin peut venir ; la porteuse, elle, ne vient que si quelqu'un paie : 1 th le kilo, 0,4 de déplacement. Sinon le corps gèle, et le fourgon l'emporte au poids. L'appel se passe au timbre d'un poste. La porteuse coincée derrière un rouleur peut arriver trop tard : les 0,4 th restent dus.

**4. La fuite passe avant le froid.** Un trou de 10 mm dans l'Artère perd 658 kg par heure, donc 658 th. Sous 5 mm, le réparateur suffit ; au-delà, la colmateuse sort de la remise en 10 s et passe devant un corps arrêté sans ralentir. Tenir le collier pendant qu'elle serre rapporte 2 th. Desserrer un collier l'attire où l'on veut : 40 th d'amende si un œil de rue voit la main, et la perte s'inscrit aux livrets de la rue.

**5. La berline arrête la rue.** Elle freine à 0,086 m/s² : toute présence à moins de 10 m la bloque, et les rames s'empilent derrière. Au bout de 10 s, 40 th. À 17 h 20, elle roule devant le fourgon sur la même voie : 30 s de blocage donnent un quart d'heure à un corps qui tiédit.

**6. La chèvre lève si quatre cales portent.** Elle refuse de deux coups de sifflet tant qu'il en manque une. Poser les quatre : 0,5 th. Pendant la levée, 2 minutes, la file des Cornues est fermée.

**7. Un corps refondu est remplacé.** Le lendemain d'une refonte, à 5 h 10, un nouveau coulé marche sur le porte-corps, puis occupe l'alcôve libérée avec 4 202 th au livret.

## Ce qui change à l'écran

- Le manomètre de la porteuse descend d'un cran par injection ; vide, elle se range sous le col et le surpresseur bat 5 min 30 du quartier.
- Les berceaux de la remise se vident le matin et se remplissent à 22 h : on lit l'heure sur la façade.
- La cendre garde roues et pas toute la journée. Après le dameur, elle est lisse, avec une empreinte tous les 4,7 m.
- Une fuite blanchit la rue sur 20 m. Collier posé, il reste une langue de glace jusqu'au matin.
- La carcasse du quai perd une pièce par jour.

## Données à prévoir

- **`trafic.ts`** : gabarits des dix véhicules, horaire par mobile (heure du quartier, fréquence), appel vers une abscisse. File intérieure à z = ±26,9 au lieu de ±26,1, une fois les quatre réverbères déplacés.
- **`Vie`** : état des rouleurs (vapeur, batterie, volant), sauvegardé. Échange de caisses par le triporteur dans `postes[i].caisses`, sans créer d'énergie. Appel de la porteuse dans `organiserSecours`, au motif `secours`.
- **Fuites** : la liste de `ecosysteme.json`, avec un diamètre en plus.
- **Événements** : `fuite_vapeur`, `appel_porteuse`, `barrage`, `levee`, `coulee`. Le type `fuite` désigne déjà un habitant qui fuit l'huissier.
- **Motifs** : `amende` et `perte` dans `dette.ts`. Un endetté ne touche rien : ses gains réduisent sa dette.
- **Actions** : `caisse`, `appeler`, `collier`, `barrer`, `caler`, `eau`, `demonter`.
- **Marques au sol** : une texture de traces par rue, effacée derrière le cylindre.

## Ordre de fabrication

Triporteur, porteuse, dameur, colmateuse, chèvre, remise et col d'abord : ils portent les règles 1 à 4 et 6. Berline et porte-corps ensuite, puis le reste.
