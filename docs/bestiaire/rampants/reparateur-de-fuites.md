# BES-RAMP-FUIT Réparateur de fuites

Sous-système : [rampants](README.md). Constantes : K-B05, K-M01, K-M02, K-M05, K-N06, K-T01, K-E13, K-A04. Règles : R-B03, R-B05, R-B08, R-M02, R-M09.

## 1. Nom, famille, code

Réparateur de fuites, famille des rampants, code BES-RAMP-FUIT. On dit « le collier ». Son matricule est gravé à l'intérieur de sa mâchoire, là où seul un tuyau peut le lire.

## 2. Métier, et pourquoi cette forme

Une [veine](../../energie/reseau-vapeur/veines-et-capillaires.md) qui perce coûte des thermes à chaque seconde. Couper le quartier est l'affaire du [Vannier](../ordre-et-police/vannier.md) et laisse 200 Ouvrés (local) à froid. Il faut fermer la fuite sous pression. Le Réparateur n'apporte pas de collier de réparation : il en est un. Il arpente le tuyau avec deux colliers reliés par une colonne, place son arrière sur le trou, serre et attend le soudeur. Sa présence est la réparation (R-B03). Elle peut durer des jours.

## 3. Silhouette

Deux bagues épaisses enfilées sur un tuyau, reliées par une colonne en V renversé. Au-dessus, sur un long cou de porcelaine, une petite tête ronde à couronne de lamelles. En ombre : un anneau, un col, un anneau, et une tête qui se tient à distance du tuyau comme d'un poêle.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 0,5 m de long ; prend des tuyaux de Ø 100 à 200 (local) |
| Masse | 18 kg |
| Puissance | 20 W en marche, pointe 60 W au serrage (K-B05) |
| Vitesse | 30 mm/s |
| Énergie | petit bloc nickel-fer de 1,5 kg, 24 V, 37 Wh ; barillet de 30 h (K-E13, modèle réduit, local) |
| Autonomie | 1 h 50 de marche ; 25 h serré et immobile |

**Calcul (R-B08).** Monter un tube vertical : 18 × 9,81 × 0,03 = 5 W utiles ; avec colliers et vis, 20 W électriques : 37 Wh donnent 1 h 50. Immobile, seuls les capteurs et lampes consomment 1,5 W : 25 h. Le bloc se recharge en 7 h au râtelier d'un [poste](../../energie/poste-de-recharge/ratelier-a-batteries.md), sur une pince dédiée (local), et coûte 0,25 th (local) ; des [petites coulées](../gabarits/petites-coulees.md) le montent aux colliers en poste.

## 5. Anatomie

### BES-RAMP-FUIT-01 Collier d'obturation

| Champ | Valeur |
|---|---|
| Fonction | Obturer un trou jusqu'à 40 mm sous pression |
| Matière | Deux demi-coques d'acier de 5 mm, charnière, tampon de toile d'amiante graphitée |
| Cotes (mm) | Largeur 120 ; tampon 100 × 120 × 12 (local) |
| Liaison | Charnière rivetée (rivets Ø 6), deux vis de serrage à l'opposé |
| Mouvement | S'ouvre de 70°, se ferme, puis pivote autour du tuyau sur ses galets jusqu'au trou |
| Usure visible | Tampon bruni en ovale, traces de jets sur la coque |
| Son | Un claquement de fermoir, puis le sifflet de la fuite qui monte d'un ton |
| Défaillance | Tampon mal centré : un filet de vapeur fuit par le bord et use le métal |

Une veine tient 10 bar absolus (K-N06), soit 9 bar effectifs : sur le tampon de 0,012 m², 10,8 kN tentent de l'écarter. Deux vis à 10,8 kN chacune donnent 21,6 kN, un coefficient de 2. La coque, 5 × 120 mm, ne travaille qu'à 18 MPa.

### BES-RAMP-FUIT-02 Vis de serrage irréversible

| Champ | Valeur |
|---|---|
| Fonction | Serrer fort et rester serré sans courant |
| Matière | Vis d'acier au creuset, tête carrée, roue de bronze phosphoreux, vis sans fin |
| Cotes (mm) | Ø 12, filetage 55° (K-M05), pas 1,75 ; roue z 30, module 2, d = 60 ; vis sans fin à 1 filet ; deux trains z 12/48 module 1 |
| Liaison | Un moteur par vis, sous capot vissé ; les deux vis serrent l'une après l'autre |
| Mouvement | Moteur 3 000 tr/min, vis 6,25 tr/min ; 10 mm de course en 55 s par vis |
| Usure visible | Filets brillants, tête marquée par la clé |
| Son | Grincement lent qui devient un cri à la fin du serrage |
| Défaillance | Moteur grillé : une clé carrée serre à la main, coudée dans la vapeur |

Couple à la vis : environ 0,2 × 10,8 kN × 0,012 = 26 N·m. La vis sans fin, à 45 % (K-M04), demande 0,13 N·m au moteur, soit 60 W électriques. Elle ne peut pas être entraînée par la charge : le collier reste serré même mort. Pendant les 110 s que durent les deux serrages, la vapeur frappe la coque à pleine force. C'est le moment qu'il redoute.

### BES-RAMP-FUIT-03 Collier de marche

| Champ | Valeur |
|---|---|
| Fonction | S'accrocher pendant que l'autre collier avance |
| Matière | Deux demi-anneaux de laiton, galets de bronze, ressort à spirale |
| Cotes (mm) | Largeur 60 ; serrage 600 N (local) |
| Liaison | Même charnière que le précédent ; petite came qui l'ouvre |
| Mouvement | Ouvre et ferme en 1,5 s |
| Usure visible | Galets aplatis, cannelures de rouille transportées du tuyau |
| Son | « Clac » léger, plus aigu que le collier d'obturation |
| Défaillance | Ressort détendu : il glisse sur les montées et descend en tourbillon |

### BES-RAMP-FUIT-04 Colonne d'arpentage

| Champ | Valeur |
|---|---|
| Fonction | Écarter et rapprocher les deux colliers |
| Matière | Deux tubes d'acier coulissants, vis et écrou de bronze, cardans aux extrémités |
| Cotes (mm) | Course 150 ; vis Ø 12, pas 6 à trois filets (local) |
| Liaison | Cardan à chaque collier, pour passer les coudes |
| Mouvement | Un cycle de 5 s : serrer A, ouvrir B, allonger, serrer B, ouvrir A, raccourcir |
| Usure visible | Tige polie sur la course, soufflet de toile d'amiante déchiré |
| Son | Vis qui chante en montant, repos, vis qui chante en descendant |
| Défaillance | Écrou usé : la colonne pend et il reste sur place |

Aux brides, plus larges que lui, il ouvre un collier en grand, enjambe en tendant la colonne et le referme de l'autre côté.

### BES-RAMP-FUIT-05 Cou de porcelaine

| Champ | Valeur |
|---|---|
| Fonction | Tenir l'esprit loin de la chaleur |
| Matière | Trois colonnettes de porcelaine, tête de laiton à hublot |
| Cotes (mm) | Colonnettes Ø 16 × 120 ; tête Ø 100 |
| Liaison | Vissées sur le collier arrière par douilles à ressort |
| Mouvement | Incline de 30° par deux câbles fins |
| Usure visible | Émail fêlé en toile, une colonnette parfois remplacée par un tube |
| Son | Le tintement d'un bol quand on la heurte |
| Défaillance | Porcelaine brisée : la tête tombe sur le tuyau et s'emballe |

Le tuyau est à 180 °C. Avec trois colonnettes d'acier Ø 10, la tête atteindrait 76 °C, au-delà des 60 °C (K-T01) ; avec la porcelaine (λ 1,5 contre 50), elle reste à 39 °C dans une galerie à 35 °C. La porcelaine est ici de l'ingénierie, pas une coquetterie.

### BES-RAMP-FUIT-06 Couronne de bilames et aiguille

| Champ | Valeur |
|---|---|
| Fonction | Trouver la fuite et dire l'état du serrage |
| Matière | Douze lames bilames, aiguille sur cadran d'émail, ressort de rappel |
| Cotes (mm) | Lames 50 × 5 × 0,3 ; cadran Ø 40, gradué de 0 à 25 kN (local) |
| Liaison | Autour de la tête, aiguille au front |
| Mouvement | Les lames se courbent vers la chaleur : la tête suit la plus pliée |
| Usure visible | Lames ternies, deux plus claires neuves |
| Son | Un frémissement métallique quand le jet les touche |
| Défaillance | Lames encrassées de suie : il cherche au bruit, et cherche longtemps |

## 6. Expression (R-B05)

Canaux : la **tête** qui se penche, les **bilames** qu'il ne commande pas et qui disent ce qu'il ressent de chaleur, l'**aiguille** de serrage, le cliquet des vis.

- **Peur** : au premier jet, toutes les lamelles se rabattent, la tête recule au bout du cou.
- **Joie** : la fuite se tait, il fait battre les deux câbles et tinter doucement la porcelaine.
- **Fatigue** : l'aiguille descend d'un cran, il la remonte, il n'y arrive plus aussi vite.

## 7. Comportement, langage, vie sociale

Une fois serré, il bavarde en cliquets avec les voisins. Les passants s'arrêtent, se chauffent contre lui, lui demandent des nouvelles. Si le soudeur tarde, il devient le collier du carrefour, avec un surnom et des petites dettes d'huile envers ceux qui l'ont tenu au courant. Le [Code de la chaleur](../../societe/lois-et-propagande/code-de-la-chaleur.md) compte la vapeur qu'il a sauvée et la porte au crédit de la Fonderie. Sa journée de 14 th reste inscrite (K-A04).

## 8. Trois individus

- **Bonne-Prise** tient depuis quarante-sept jours la même veine des Arcades, parce que la Fonderie ne veut pas couper le quartier pour souder. Le carrefour lui apporte son bloc à tour de rôle et personne ne sait plus dire qui doit quoi.
- **Ursule** porte un tampon cousu dans une ancienne bâche de fête, rouge fané. Elle ne s'en défera qu'à la refonte.
- **Le Resté** est un collier mort, rouillé sur une conduite de l'Étage de Cendre, la tête penchée. Les passants lui touchent la porcelaine pour la chance, et la veine, derrière lui, n'a jamais fui.

## 9. Pannes et mort

Jet trop fort, tuyau corrodé sous le collier, moteur grillé, bloc à plat en route. Réparation de fortune : clé carrée et tampon découpé dans une vieille toile. Mort sur place, il reste serré grâce à sa vis irréversible : ce n'est pas un défaut, c'est pourquoi la Fonderie le laisse là. Sa [refonte](../../societe/fonderie/procedure-de-refonte.md) attend la coupure du quartier.

## 10. Pour la 3D

- Générateurs : colliers paramétrés par diamètre de tuyau, vis à filetage 55°, lamelles en éventail.
- Animation : cycle d'arpentage de 5 s ; serrage de 110 s compressible en montage ; bilames pilotées par un champ de chaleur.
- Plan idéal : gros plan sur la tête de porcelaine dans un nuage sifflant, puis le silence d'un coup, et l'aiguille qui se cale.
