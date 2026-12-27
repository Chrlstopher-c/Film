# VIL-ARCHI-MOB : Mobilier urbain

Sous-système : [architecture](README.md). Constantes : K-E08, K-E09, K-E13, K-E14, K-N06, K-M02, K-M03, K-M06, K-V04, K-V05. Règles : R-M01, R-M02, R-M03, R-M09, R-B02.

## Fonction

Les objets de rue rendent de la chaleur, des minutes ou un chemin à des corps qui en manquent. Les lanternes et horloges sont traitées ailleurs ([éclairage](../../energie/reseau-electrique/eclairage-public.md), [horloges](../../bestiaire/fixes/horloges-publiques.md), [fontaines](../../bestiaire/fixes/fontaines-a-huile.md)).

Cinq questions (R-M01). Source : la Veine, les bras des passants, la cendre des foyers. Transformation : conduction, engrenage, gravité. Mouvement : manivelles, bascules, clapets. Rejet : chaleur perdue, grincement. Entretien : concierges, balayeurs, riveurs.

## Principe et calcul

**Le banc qui rend treize minutes.** Un gabarit immobile à −9 °C perd 173 W (K-E08) et serait froid en 2 h 40 (K-E09). Le dos contre un banc à 35 °C sur 30 % de sa surface, il n'en perd plus que 160 : 2 h 53. Treize minutes, pour ceux qui attendent sans pouvoir payer.

**La manivelle qui tourne à l'envers.** Un barillet se remonte par la marche ; à défaut à la clé carrée de 9 mm, 40 tours (K-E14). Celui qui ne marche pas, demi-corps ou estropié, n'a personne pour tourner la clé. La borne de remontage le fait : un arbre de manivelle porte une roue de 48 dents, qui entraîne un pignon de 12 (module 2 mm, K-M01) au bout duquel est la clé. Entraxe a = 2 × (48 + 12) / 2 = 60 mm (K-M02). Dix tours de manivelle font quarante tours de clé. La clé demande 0,74 N·m ([barillet](../../automate/regulateur/barillet-et-remontage.md)) ; à 96 % (K-M04), cela fait 3,1 N·m à la manivelle, 15 N au bout d'un bras de 200 mm, qu'un demi-corps donne sans peine, et environ 190 J au total. Les deux roues tournant en sens contraire (R-M03), on tourne à gauche pour remonter à droite.

La Fonderie paie ces bornes aux angles où la dette est la plus haute. Un corps arrêté ne rembourse rien.

## Pièces

### VIL-ARCHI-MOB-01 Banc à Veine

| Champ | Valeur |
|---|---|
| Fonction | Asseoir ou adosser un corps contre la chaleur de la conduite |
| Matière | Lames de fonte ajourées sur berceaux, fixées à la Veine calorifugée |
| Cotes (mm) | 1 800 × 450 ; assise à 500 ; dossier 700 ; surface vers 35 °C (local) |
| Liaison | Colliers à vis carrées autour du calorifuge, sans percer |
| Mouvement | La conduite s'allonge ; le collier glisse de quelques millimètres |
| Usure visible | Deux creux brillants aux places des habitués |
| Son | Coups sourds de la Veine au passage d'un bélier |
| Défaillance | Collier rompu : le banc bascule ; en cas de fuite, il brûle |

On dit « tiens la Veine » : le banc est une file.

### VIL-ARCHI-MOB-02 Main courante de brume

| Champ | Valeur |
|---|---|
| Fonction | Guider dans la brume, qui tombe à 40 m en Purge (K-V05), et dire la rue au doigt |
| Matière | Tube de laiton, potelets de fer, bossages frappés |
| Cotes (mm) | Ø 40 à 1 000 du sol ; un code tous les 2 000 |
| Liaison | Potelets scellés tous les 1 600 |
| Mouvement | Fixe ; vibre quand un voisin la frappe |
| Usure visible | Laiton clair d'un côté, gris aux carrefours abandonnés |
| Son | Chuintement de doigts, coup de maillet codé |
| Défaillance | Tronçon volé pour le laiton : remplacé en fer, qui colle aux doigts à −25 °C |

Le code donne la rue en Grille et une flèche vers le poste le plus proche. Les veilleurs la suivent, les Bras sans œil aussi quand on les déplace.

### VIL-ARCHI-MOB-03 Borne de remontage

| Champ | Valeur |
|---|---|
| Fonction | Remonter le barillet d'un corps qui ne marche pas |
| Matière | Fût de fonte, roues de bronze et pignon d'acier sous capot, clé carrée acier |
| Cotes (mm) | Fût 1 100 × 300 ; roues 48 et 12 dents, module 2, angle 14,5° (K-M03) ; clé à 650 |
| Liaison | Scellée sur dalle, arbres sur paliers de bronze, capot à deux vis carrées |
| Mouvement | Manivelle à rayon 200, cliquet anti-retour, compteur de 10 crans |
| Usure visible | Poignée lustrée, gueule de la clé évasée |
| Son | Cliquet, puis une butée nette au dixième tour |
| Défaillance | Dent cassée : la manivelle tourne et la clé hoquette |

Plaque : « TOURNEZ À GAUCHE. DIX TOURS. » Elle ne dit rien de qui n'a plus de bras : un voisin s'en charge, ou personne. Le barillet retrouve ses 30 h de régulation (K-E13).

### VIL-ARCHI-MOB-04 Chasse-roue

| Champ | Valeur |
|---|---|
| Fonction | Écarter roues et chariots des pieds de façade |
| Matière | Cône de fonte à flancs lisses |
| Cotes (mm) | Base Ø 400, hauteur 500, pente à 55° |
| Liaison | Tige scellée dans le trottoir |
| Mouvement | Aucun : la roue monte, puis retombe dans la chaussée |
| Usure visible | Stries horizontales brillantes à 300 du sol |
| Son | Raclement long et choc |
| Défaillance | Cassé net au ras : le rouleur suivant touche le poteau |

Un [fiacre à ressort](../../bestiaire/rouleurs/fiacres-a-ressort.md) chargé, 670 kg à 3 m/s, porte 3 kJ : la pente le renvoie sans l'arrêter. Aucune borne n'arrête un tramway, qui a ses rails.

### VIL-ARCHI-MOB-05 Abri d'arrêt

| Champ | Valeur |
|---|---|
| Fonction | Couper le vent aux attentes de [tramway](../transports/tramways-a-cable.md) |
| Matière | Poteaux de tube, vitres armées, toit de zinc, serpentin de Capillaire |
| Cotes (mm) | 3 000 × 1 200 × 2 700 ; ouvert au nord sur 900 |
| Liaison | Quatre pieds boulonnés, raccord au Capillaire par la corniche |
| Mouvement | Volet à lames réglé à la tringle |
| Usure visible | Vitres rayées à hauteur de cheminées dorsales, givre aux angles |
| Son | Le serpentin claque, les lames battent |
| Défaillance | Serpentin purgé : l'abri n'est plus qu'un courant d'air couvert |

### VIL-ARCHI-MOB-06 Coffre à cendre de verglas

| Champ | Valeur |
|---|---|
| Fonction | Fournir de quoi ne pas glisser |
| Matière | Coffre de tôle, couvercle à contrepoids, pelle attachée à chaîne |
| Cotes (mm) | 700 × 500 × 600 ; pelle de 300 |
| Liaison | Vis au sol, chaîne rivée au flanc |
| Mouvement | Couvercle à 80°, retombe doucement |
| Usure visible | Peinture disparue au bord, pelle pliée |
| Son | Raclement de pelle, claquement sourd |
| Défaillance | Coffre vide après la tournée : un passant tombe et ne se relève pas seul |

La cendre vient de la [chaîne des cendres](../../energie/charbon-eau-cendres/evacuation-des-cendres.md) et la pelle porte un numéro : les vols de pelle se facturent.

### VIL-ARCHI-MOB-07 Grille de caniveau tiède

| Champ | Valeur |
|---|---|
| Fonction | Emporter eaux et condensats sans geler |
| Matière | Barreaux de fonte, retour de condensat dessous |
| Cotes (mm) | 600 × 300 × 40 ; barreaux Ø 20, vide de 15 |
| Liaison | Posée dans une feuillure, soulevable au crochet |
| Mouvement | Fixe ; la buée monte par bouffées |
| Usure visible | Bords arrondis, limaille collée |
| Son | Ruissellement, tintement sous un talon |
| Défaillance | Grille bouchée de cendre : flaque gelée et chute |

Le vide de 15 mm retient les pieds des petits corps et laisse tomber la limaille, que les [rats de laiton](../../bestiaire/menuaille/rats-de-laiton.md) viennent chercher la nuit.

## Montage dans l'ordre

1. Tirer le Capillaire et le retour avant de refermer le sol.
2. Poser grilles, puis bornes et chasse-roues sur dalle.
3. Monter les potelets et la main courante, frapper les codes à l'alignement.
4. Accrocher bancs et abris, ouvrir la vapeur, purger.
5. Essayer la borne avec un barillet témoin, remplir les coffres.

## Pannes et réparation de fortune

- **Manivelle perdue.** Une clé de 9 mm portée au cou, tournée à la main.
- **Banc brûlant.** Une plaque d'amiante sous le dos.
- **Main courante coupée.** Fil de fer tendu avec un nœud par rue.
- **Abri crevé.** Tôle d'affiche rivée à la place de la vitre.

## Pour la 3D

- `demarrer(nom, 'objet')` ; `tour` pour fûts et chasse-roues, `roue` et `engrener` de meca pour la borne (module 2, 48 et 12 dents, sens inverses), `conduite`, `grille_barreaux`, `cadran` pour le compteur (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Matières : fonte, laiton_mat, fer_noir, tole, cendre.
- Détail : à 10 m, bancs et abris animés de buée ; à 10 cm, bossages de la main courante et dents sous le capot ouvert. Moins de 6 000 triangles par objet (contrat petit objet).
- Animation : manivelle à 1 tr/s, roue à 4 tr/s sens inverse, cliquet, couvercle à contrepoids, buée des grilles toutes les 8 à 20 s.
- Accroches : `assise` aux bancs, `interaction` et `poignee` à la borne et au coffre, `chemin` le long de la main courante, `file` aux abris.

## Un détail qui raconte

La borne de la rue des Chandeliers de Fer porte, sous la plaque, une entaille par jour au burin : quelqu'un y vient à l'aube et tourne dix tours pour un voisin qui n'a plus de jambes. Les entailles s'arrêtent il y a onze jours. Le coffre à cendre voisin est resté plein.
