# AUT-NRJ-ACCU Accumulateur à vapeur

Sous-système : [énergie embarquée](README.md). Constantes : K-E01 à K-E09, K-C02, K-C06, K-M06, K-M07, K-P08, K-V04. Règles : R-M01, R-M09, R-M10, R-V03, R-S02.

## 2. Fonction

Une cuve verticale dans le dos, à droite de la couture, garde 6,5 kg d'eau à 201 °C sous 16 bar (K-E01). Elle ne contient ni foyer ni combustible : on lui vend de la chaleur au poste, elle la rend en vapeur quand la pression baisse. Source : l'injection. Conversion : détente spontanée de l'eau. Produit : de la vapeur pour le [multiplicateur](multiplicateur-hydraulique.md). Rejet : 140 à 188 W de chaleur selon le froid (K-E08) et le souffle de la soupape. Entretien : le poste, et l'Ouvré lui-même pour la vidange (R-M01).

## 3. Principe et calcul

L'eau à 201 °C sous pression est au bord de l'ébullition. Dès qu'on prélève de la vapeur, la pression tombe et une partie de l'eau bout d'elle-même. La masse vaporisée entre deux pressions vaut :

v = m × (1 − exp(−(h1 − h2) / hfg))

avec h1 = 858,5 kJ/kg à 16 bar, h2 = 604,7 à 4 bar, hfg moyen 2 034 (tables, local). Pour m = 6,5 kg : v = 0,763 kg, soit K-E03. De 16 à 9 bar seulement : 0,369 kg, 48 % de la charge.

L'injection boucle le compte. Au retour du travail il reste 5,74 kg à 4 bar (2 aux 604,7 kJ/kg : 3 471 kJ). On y fait barboter 0,76 kg de vapeur à 16 bar (2 793 kJ/kg : 2 123 kJ). Total 5 594 kJ. Or 6,5 kg saturés à 16 bar contiennent 6,5 × 858,5 = 5 580 kJ. La vapeur achetée se dissout dans l'eau et reconstitue exactement la réserve (K-P08) ; le niveau remonte avec elle.

Volume : π × 80² × 440 = 8,85 L (K-E07). L'eau en occupe 7,53 L, soit 375 mm de hauteur ; il reste 65 mm de ciel de vapeur.

Masse : virole et fonds en tôle de 3 mm, 6,3 kg ; eau 6,5 ; laine, tôle et robinetterie 1,2 (local). Total 14 kg, conforme à K-C02.

Contrainte : à 15 bar effectifs, σ = p × r / t = 1,5 × 80 / 3 = 40 MPa. Avec un joint riveté à deux rangs (rendement 0,7, local), 57 MPa. Cisaillement par rivet : 38 MPa. L'épreuve se fait à 25 bar (local).

Refroidissement : en atelier, 140 W (K-E08) sur 1 650 kJ donnent 3 h 20 (K-E09) avant de passer sous 4 bar ; dehors, 2 h 40 à −9 °C (173 W) et 2 h 25 à −25 °C (188 W). Ensuite le refroidissement ralentit avec l'écart de température : par -9 °C (K-V04) l'eau atteint 0 °C environ 22 h plus tard, par -25 °C environ 15 h (local, constante de temps 7 h 50). Passé ce délai l'eau gèle, d'abord dans les piquages et les tubes : ce sont eux qui ouvrent les coutures. Un Ouvré tombé froid a moins d'une journée pour être retrouvé.

## 4. Pièces

### AUT-NRJ-ACCU-01 Cuve dorsale

| Champ | Valeur |
|---|---|
| Fonction | Contenir l'eau surchauffée |
| Matière | Acier doux, tôle de 3 mm, fonds emboutis bombés |
| Cotes (mm) | Ø intérieur 160 × 440 (K-E07) ; flèche des fonds 30 (local) ; Ø hors isolant 216 |
| Liaison | Six plots, un sabot fixe en bas et une sangle haute sur lame ressort, sur le berceau de la [cage dorsale](../ossature/cage-et-berceau-dorsal.md) |
| Mouvement | Fixe ; dilatation de 1 mm en longueur, la sangle haute est glissante |
| Usure visible | Coulures blanches de calcaire sous les rivets, dôme bruni par les cuissons |
| Son | Ressac sourd quand le 0417 se penche, craquements de tôle en refroidissant |
| Défaillance | Couture qui pleure : filet blanc sifflant, flaque qui fume |

### AUT-NRJ-ACCU-02 Couture rivetée

| Champ | Valeur |
|---|---|
| Fonction | Fermer la virole et tenir les fonds |
| Matière | Rivets d'acier doux, mastic de cuivre et graphite maté au burin |
| Cotes (mm) | Ø 6 (K-M06), pas 18, deux rangs en quinconce, recouvrement 30 (local) |
| Liaison | Rivets posés à chaud, lèvre de tôle matée sur tout le pourtour |
| Mouvement | Aucun ; travaille en cisaillement à chaque cycle |
| Usure visible | Têtes numérotées au poinçon, certaines plus neuves et plus claires |
| Son | Un « ping » isolé quand une tête se desserre |
| Défaillance | Rivet cisaillé, jet horizontal à hauteur de ceinture |

### AUT-NRJ-ACCU-03 Col de prise dorsal

| Champ | Valeur |
|---|---|
| Fonction | Prendre la vapeur sans avaler d'eau, debout comme penché en avant |
| Matière | Tube de cuivre coudé, chicane de laiton 70/30 (K-M07) |
| Cotes (mm) | Tube Ø 14 ; bouche à 70 de l'axe, côté dos, à 10 sous le fond haut (local) |
| Liaison | Brasé sur une bride du fond haut, vers le détendeur |
| Mouvement | Aucun ; c'est le corps qui bouge autour du niveau |
| Usure visible | Bride entourée d'un halo de tartre |
| Son | Un gargouillis puis des coups secs quand l'eau passe |
| Défaillance | Couché sur le dos, la bouche est noyée : l'eau part dans les pompes, qui cognent |

Debout ou à plat ventre, la bouche reste dans le ciel de vapeur. Sur le dos, non. Un Ouvré à accumulateur dort debout, adossé, ou à plat ventre : jamais sur le dos.

### AUT-NRJ-ACCU-04 Crépine d'injection

| Champ | Valeur |
|---|---|
| Fonction | Disperser la vapeur du poste au fond de l'eau pour qu'elle s'y condense |
| Matière | Couronne de tube de cuivre percé, clapet à bille d'acier |
| Cotes (mm) | Couronne Ø 110, 40 trous Ø 2 ; clapet Ø 12 ; bouche d'injection Ø 24 (local) |
| Liaison | Traverse le fond bas ; bouche à baïonnette tournée vers l'arrière |
| Mouvement | Bille levée de 3 mm pendant les 150 s d'injection (K-P02) |
| Usure visible | Lèvres de la bouche polies, anneau blanc de tartre, graisse noire |
| Son | Martèlement des bulles qui s'effondrent, violent à froid, puis étouffé |
| Défaillance | Bille mal assise : la bouche fume et crache après le départ du poste |

À 5 g/s, la vapeur sort des 40 trous à environ 5 m/s. Le postier entend à l'oreille que la cuve est pleine : les coups cessent.

### AUT-NRJ-ACCU-05 Manteau de laine de laitier

| Champ | Valeur |
|---|---|
| Fonction | Limiter la perte à 140 W en atelier (K-E08) |
| Matière | Laine de laitier sous deux coquilles de tôle, joint de toile d'amiante goudronnée |
| Cotes (mm) | Épaisseur 25 (K-E08) ; coquilles de 0,8 (local) |
| Liaison | Deux demi-coquilles sur charnières, trois sauterelles de laiton |
| Mouvement | S'ouvre pour l'inspection (R-M08) |
| Usure visible | Peinture cloquée en haut, tôle polie où l'on s'adosse, fibres grises aux joints |
| Son | La coquille sonne creux au choc |
| Défaillance | Laine trempée ou tassée : dos brûlant, neige fondue sur une seule bande, réserve vidée en moitié moins de temps |

### AUT-NRJ-ACCU-06 Soupape de cuivre

| Champ | Valeur |
|---|---|
| Fonction | Évacuer avant la rupture quand le 0417 travaille trop près d'un foyer (R-M10) |
| Matière | Corps et clapet de bronze, ressort d'acier au creuset ([soupapes et purges](../vapeur-et-echappement/soupapes-et-purges.md)) |
| Cotes (mm) | Siège Ø 3, collerette Ø 5, levée 0,75 ; ouverture à 17 bar absolus, ressort taré à 11,3 N (local) |
| Liaison | Vissée sur le fond haut, débouche dans la cheminée de cuivre (K-C06), capot plombé |
| Mouvement | Clapet qui frémit avant de lever |
| Usure visible | Vert-de-gris au pied de la cheminée, plomb poinçonné |
| Son | Chuchotement, puis cri franc |
| Défaillance | Entartrée et collée : l'aiguille dépasse le rouge sans aucun bruit |

### AUT-NRJ-ACCU-07 Robinet de vidange

| Champ | Valeur |
|---|---|
| Fonction | Chasser les boues ; vider la cuve avant le gel |
| Matière | Robinet à boisseau de bronze, la purge de fond des [soupapes et purges](../vapeur-et-echappement/soupapes-et-purges.md) |
| Cotes (mm) | Passage Ø 4 ; clé carrée de 9 (K-E14) |
| Liaison | Au point bas, bec coudé dirigé derrière le talon droit |
| Mouvement | Quart de tour |
| Usure visible | Bec blanchi, traînée brune au talon droit |
| Son | Détonation brève puis rugissement |
| Défaillance | Grippé par le tartre : on ne peut plus sauver un corps du gel |

### AUT-NRJ-ACCU-08 Détendeur

| Champ | Valeur |
|---|---|
| Fonction | Livrer aux pompes 9 bar absolus, soit les 8 bar effectifs de K-H02, ou 5 en économie |
| Matière | Corps de bronze, soufflet de tôle de laiton ondulée, ressort d'acier |
| Cotes (mm) | Corps Ø 60 × 90 ; siège Ø 10 ; soufflet Ø 40 à 6 ondes (local) |
| Liaison | Entre le col de prise et le tiroir des pompes, deux brides et une vanne d'isolement |
| Mouvement | Soufflet, course 2 mm ; vis de tarage déplacée par le levier d'économie |
| Usure visible | Vis plombée dont le plomb porte des traces de lime |
| Son | Feulement continu sous charge |
| Défaillance | Soufflet fendu : la cuve arrive entière sur les pompes, l'huile voudrait monter à 150 bar et la soupape d'huile, tarée à 95, hurle |

## 5. Montage dans l'ordre

1. Riveter et mater la virole, poser la crépine avant de fermer le fond haut.
2. Éprouver à l'eau froide, 25 bar, avec un manomètre témoin.
3. Visser soupape, col de prise, robinet de vidange ; plomber la soupape.
4. Poser sur les plots, sangler, raccorder le détendeur et la prise du manomètre avec sa vanne.
5. Garnir de laine, fermer les coquilles.
6. Première chauffe lente : injecter par à-coups en purgeant l'air au pointeau du détendeur.

## 6. Pannes et réparation de fortune

- **Couture qui pleure.** Vider, mater la lèvre au burin. En route : une bande de toile d'amiante serrée par un collier, qui tient quelques heures.
- **Soupape collée.** Tourner le clapet de sa tige carrée pour casser le tartre, sans toucher au ressort plombé.
- **Coups d'eau dans les pompes.** Se redresser, ouvrir les purgeurs, attendre.
- **Arrêt prolongé par grand froid.** Vidanger entièrement. On perd la charge (1 th) mais pas la cuve.

Voir le [catalogue des pannes](../entretien-et-pannes/catalogue-des-pannes.md).

## 7. Pour la 3D

- Générateurs : rivets et tubes paramétriques ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04).
- Niveau de détail : rivets numérotés, tartre et plombs à 10 cm ; coquilles à 1 m ; bosse dorsale à 10 m.
- Animation : coquilles fixes ; vibration de la soupape 0,5 mm à 12 Hz ; détendeur 2 mm ; condensation et neige fondante sur la tôle ; panache seulement à la soupape et à la bouche (R-V04).

## 8. Un détail qui raconte

Sur la coquille gauche, à 90 cm du sol, un disque de la largeur d'une petite coulée est poli jusqu'au métal clair. Chaque soir, au poste, quelqu'un de très petit vient s'adosser au 0417 et se chauffe à ses frais. Il n'a jamais fait un pas de côté. Cette chaleur est comptée dans sa perte de cuve (K-E08).
