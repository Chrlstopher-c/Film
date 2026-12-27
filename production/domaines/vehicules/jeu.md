# Véhicules : ce que la rue fait et ce que le joueur en tire

Règles, prix et horaires communs : [README](../README.md). Une journée dure 48 minutes réelles, donc une heure du quartier en dure 2. Les vitesses sont en secondes réelles. Les chiffres sans constante sont (local).

## Qui passe, quand

| Véhicule | Voie | Heures | Largeur, vitesse |
|---|---|---|---|
| Porteuse de vapeur | file intérieure | 5 h 30, 17 h 30, et sur appel | 1,5 m, 1,8 m/s |
| Triporteur | file intérieure | toutes les 4 h, de 5 h à 22 h | 1,1 m, 2,5 m/s |
| Roue de pli | file intérieure | toutes les 3 h, de 6 h à 20 h | 0,8 m, 4 m/s |
| Citerne | file intérieure | 9 h, 15 h, et pendant une coupure | 1,5 m, 1,5 m/s |
| Chèvre à vapeur | file intérieure | un chantier entre 9 h et 17 h | 1,7 m, 1 m/s |
| Colmateuse | file intérieure | à chaque trou de l'Artère | 1,5 m, 5 m/s |
| Dameur, derrière la balayeuse | file extérieure | deux tours, 22 h à 5 h | 1,9 m, 1 m/s |
| Porte-corps | file extérieure | 5 h 10, lendemain de refonte | 1,4 m, 0,6 m/s |
| Draisine | voie est du tramway | 2 h à 4 h | 1,5 m, 3 m/s |
| Berline | voie est, puis ouest | 10 h 40, 16 h 30 | 1,5 m, 1,2 m/s |

## Sept règles

**1. Une file ne double pas.** La rue fait 6 m : derrière la chèvre, tout le monde roule à 1 m/s. La colmateuse sonne et attend comme les autres. Le joueur debout sur la voie arrête la file. La Haie aussi, quand elle balaie la rue des Rivets.

**2. Les postes vivent de ce qu'on leur porte.** Le triporteur part de la dynamo avec huit caisses à 300 Wh. À chaque poste, il échange les plus vides. Vanne de la dynamo fermée, il reste à quai et la roue de pli se couche sur sa béquille : les râteliers s'éteignent un par un. Le joueur peut porter une caisse de 12 kg de la cage au râtelier : 0,1 th inscrit, et la file avance.

**3. Un corps arrêté lance une course.** Dehors, il lui reste 2 h 40 (K-E09), soit 5 min 20 réelles. Un voisin peut venir ; la porteuse, elle, ne vient que si quelqu'un paie : 1 th le kilo, 0,4 de déplacement. Sinon le corps gèle, et le fourgon l'emporte au poids. L'appel se passe au timbre d'un poste. La porteuse coincée derrière un rouleur peut arriver trop tard : les 0,4 th restent dus.

**4. La fuite passe avant le froid.** Un trou de 10 mm dans l'Artère perd 658 kg par heure : 0,66 th sur chacun des mille livrets du secteur. La colmateuse sort de la remise en 10 s et passe devant un corps arrêté sans ralentir. Tenir le collier pendant qu'elle serre : 2 th inscrits. Desserrer un collier l'attire où l'on veut, 40 th d'amende si la main est vue. Les petits tuyaux ne sont pas pour elle : voir le remède par tuyau dans les règles communes.

**5. La berline arrête la rue.** Elle freine à 0,086 m/s² : toute présence à moins de 10 m la bloque, et les rames s'empilent derrière. Au bout de 10 s, 40 th. Partie à 16 h 30, elle roule devant le fourgon de 16 h 42 sur la même voie : 30 s de blocage donnent un quart d'heure à un corps qui tiédit.

**6. La chèvre lève si quatre cales portent.** Elle refuse de deux coups de sifflet tant qu'il en manque une. Poser les quatre : 0,5 th inscrit. Pendant la levée, 2 minutes réelles, la file intérieure des Cornues est fermée : c'est le moment où une caisse, un pli ou la colmateuse n'arrivent pas.

**7. Un corps refondu est remplacé.** Le lendemain d'une refonte, à 5 h 10, un nouveau coulé marche sur le porte-corps, puis occupe l'alcôve libérée avec 4 202 th au livret.

## Ce qui change à l'écran

- Le manomètre de la porteuse descend d'un cran par injection ; vide, elle se range sous le col et le surpresseur bat 5 min 30 du quartier.
- Les berceaux de la remise se vident le matin et se remplissent à 22 h : on lit l'heure sur la façade.
- La cendre garde roues et pas toute la journée. Après le dameur, elle est lisse, avec une empreinte tous les 4,7 m.
- Un trou de l'Artère blanchit la rue sur 20 m. Collier posé, il reste une langue de glace jusqu'au matin.
- Pendant une coupure, la citerne vend l'eau de tête à ses robinets, au prix de la halle.
- La carcasse du quai perd une pièce par jour.

## Données à prévoir

- **`trafic.ts`** : gabarits des dix véhicules, horaire par mobile, appel vers une abscisse, axes de files du README.
- **`Vie`** : état des rouleurs (vapeur, batterie, volant), sauvegardé. Échange de caisses dans `postes[i].caisses`, sans créer d'énergie. Appel de la porteuse dans `organiserSecours`, au motif `secours`.
- **Actions** : `injection`, `caisse`, `appeler`, `collier`, `barrer`, `caler`, `eau`, `livret`, `relancer`, `demonter`, `pomper`.
- **Marques au sol** : une texture de traces par rue, effacée derrière le cylindre.
