# BES-CHI-RUELLE : Chimères de ruelle

[Greffes et chimères](README.md). Constantes : K-B02, K-E01 à K-E10, K-E13, K-M01, K-M02, K-M05, K-M06, K-N06, K-V04. Règles : R-B03, R-B05, R-B07, R-B08, R-M01, R-M02, R-M09, R-M10.

## 1. Nom, famille, code
Chimère de ruelle, famille des greffes et parias, gabarit (K-B02), code `BES-CHI-RUELLE`. La rue dit « un Caniveau », parce qu'on les voit toujours un pied dedans.

## 2. Métier, et pourquoi cette forme
Les rigoles de l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md), profondes de 120 mm (local), emportent l'eau des purges. À −9 °C (K-V04) elle gèle, monte et entre dans les alcôves. Aucun service de la Fonderie n'est payé pour casser cette glace. Les Caniveaux le font, contre un seau de charbon (1,5 th, K-A09) ou une nuit au chaud.

Presque tous ont été déclarés morts par l'ordre des 40 jours (92, local) : aucune borne ne les servira. Les [Souffleurs](../../societe/factions/souffleurs.md), faute de paire, les ont montés sur des jambes dépareillées, et ont gardé l'écart. La longue de 120 mm marche au fond de la rigole, la courte sur le trottoir, et le bassin reste de niveau (R-B03). Longue jambe toujours côté caniveau : pour revenir, il traverse et déglace l'autre rive.

## 3. Silhouette
Un torse court sur deux jambes de longueurs différentes, parfaitement droit tant qu'il suit le bord de la rue. Du côté de la rigole, un bras trop long finit en crochet et une lanterne pend à hauteur de genou. Sur ses flancs, des morceaux de grandes lettres blanches sur émail bleu.

## 4. Fiche chiffrée
| Grandeur | Valeur (local, dans la plage K-B02) |
|---|---|
| Taille, masse | 1,70 m sur le trottoir ; 105 kg |
| Puissance de pointe | 500 W |
| Vitesse | 0,6 m/s en déglaçant |
| Énergie | accumulateur récupéré (K-E01), batterie (K-E10), barillet (K-E13) |

**La vapeur volée porte moins.** Le collier de prise se pose sur une Veine à 10 bar (K-N06), pas sur un injecteur à 16 bar. L'eau de la cuve monte à 180 °C au lieu de 201. La détente jusqu'à 4 bar libère : vapeur = 6,5 × (1 − e^(−Δh / L)), avec Δh = 762,8 − 604,7 = 158 kJ/kg et L = 2 074 kJ/kg (tables, local), soit **0,48 kg au lieu de 0,76** (K-E03). Une charge piquée vaut 63 % d'une charge de poste, environ 1 030 kJ tirés de la cuve.

**La rue plate coûte 5,6 fois la rigole.** Dans la rigole, marche pendulaire : 0,013 × m × g = 13 J/m. Sur sol plat, le bassin penche de atan(120 / 320) = 21° et le centre de masse monte et retombe de 60 mm à chaque foulée de 1 m (local) : 105 × 9,81 × 0,06 = 62 J/m de plus, soit 75 J/m. La cuve paie 17,2 fois le travail (K-E01 contre K-E04) et perd 173 W à −9 °C (K-E08).

| Terrain | Pris à la cuve à 0,6 m/s | Autonomie | Distance |
|---|---|---|---|
| Rigole | 138 + 173 = 311 W | 55 min | 2 km |
| Chaussée plate | 776 + 173 = 949 W | 18 min | 650 m |

Il ne monte pas aux Arcades : les boulevards n'y ont pas de rigole ouverte (local).

**Cinq questions (R-M01).** Source : piquage, batterie des Souffleurs. Transformation : huile, moteurs, poids du corps sur le ciseau. Mouvement : marche et crochet. Rejet : bouffées, tartre. Entretien : lui-même, à la burette ; la marche remonte le barillet (K-E14).

## 5. Anatomie

### BES-CHI-RUELLE-01 Jambe de rigole à sabot-ciseau
| Champ | Valeur |
|---|---|
| Fonction | Rattraper la profondeur et fendre la glace |
| Matière | Jambe de porteur prolongée d'un fourreau d'acier ; semelle à arête trempée |
| Cotes (mm) | Fourreau 120 utile ; arête 40 × 3 ; goupille Ø 10 |
| Liaison | Vérin de cheville d'origine, fourreau vissé à têtes fendues (K-M05) |
| Mouvement | Le corps tombe sur l'arête à chaque pas : 105 kg sur 120 mm², 8,6 MPa, le double au choc (local) |
| Usure visible | Arête affûtée par la glace, fourreau rayé de gravier |
| Son | Craquement sec, puis raclement |
| Défaillance | Goupille cisaillée : la jambe rentre de 120 mm d'un coup et le corps verse dans la rue |

### BES-CHI-RUELLE-02 Bassin à deux peignes
| Champ | Valeur |
|---|---|
| Fonction | Recevoir une hanche de série III d'un côté, VII de l'autre |
| Matière | Plat d'acier découpé dans un capot de trieuse |
| Cotes (mm) | 360 × 120 × 8 ; trous Ø 9 au pas de 22,5 à gauche, Ø 10,5 au pas de 30 à droite |
| Liaison | Quatre vis sur les trous communs, tous les 90 ; rivets Ø 6 au pas de 18 (K-M06) |
| Mouvement | Fixe, sert de gabarit au montage suivant |
| Usure visible | Perçages inutilisés pleins de suie, marque de l'ancien capot à l'envers |
| Son | Craque quand le froid serre les deux métaux |
| Défaillance | Fissure d'un trou à l'autre ; on la borne par un trou rond percé au bout |

### BES-CHI-RUELLE-03 Poignet à arbre double
| Champ | Valeur |
|---|---|
| Fonction | Visser un avant-bras de [Bras trieur](../main-d-oeuvre/bras-trieur.md) sur une épaule de porteur |
| Matière | Roues d'acier, arbre commun sur coussinets de bronze, crochet forgé |
| Cotes (mm) | Entrée module 2, z 14/42, a = 56 ; sortie module 1, z 20/40, a = 30 (K-M02) ; crochet 220 |
| Liaison | Carter boulonné à la bride d'épaule |
| Mouvement | Rapport 6 : 8 N·m donnent 44 N·m au crochet (rendement 0,96² , K-M04) |
| Usure visible | Graisse noire au joint, crochet poli à l'intérieur |
| Son | Deux chants superposés, un grave et un aigu |
| Défaillance | Dent cassée au petit module : le crochet saute d'un cran sous la charge |

Les deux pièces d'origine n'ont pas le même module. On ne les engrène jamais l'une dans l'autre : deux roues sur le même arbre font le pont (R-M02).

### BES-CHI-RUELLE-04 Capotage de réclames
| Champ | Valeur |
|---|---|
| Fonction | Fermer le torse et garder la chaleur |
| Matière | Affiches de tôle émaillée recoupées, sur laine de laitier |
| Cotes (mm) | Pans de 200 à 450, tôle 0,8, isolant 20 |
| Liaison | Vis et rondelles de porcelaine sur les nervures du torse |
| Mouvement | Les pans bas battent un peu à la marche |
| Usure visible | Émail éclaté aux angles, auréoles de rouille ; on lit « VOTRE CORPS EST CONT », « LE 3 » |
| Son | Tintement de pans |
| Défaillance | Pan arraché : la cuve nue perd plus vite que ses 173 W |

### BES-CHI-RUELLE-05 Lanterne de genou
| Champ | Valeur |
|---|---|
| Fonction | Voir la glace noire en lumière rasante, appeler |
| Matière | Lampe à filament, verre épais, volet de laiton |
| Cotes (mm) | 70 × 90 ; lampe 2 W (local), 250 au-dessus du sol |
| Liaison | Patte sur la jambe longue, fil sous tresse |
| Mouvement | Volet mené par une came du [cahier](../../automate/regulateur/cahier-de-cames.md) |
| Usure visible | Verre dépoli par les éclats |
| Son | Claquement du volet |
| Défaillance | Fil usé à la cheville : la lampe clignote à chaque pas |

### BES-CHI-RUELLE-06 Bouche de collier
| Champ | Valeur |
|---|---|
| Fonction | Recevoir la vapeur piquée |
| Matière | Siège de laiton, clapet, soupape, manomètre 0 à 20 bar (K-C07), purge (R-M10) |
| Cotes (mm) | Ø 24, à gauche de la poitrine |
| Liaison | Vissée sur la cuve ; son filet ne prend pas sur une lance de poste |
| Mouvement | Clapet à ressort |
| Usure visible | Croûte de tartre blanche : la vapeur des Veines n'est pas purgée |
| Son | Sifflement d'une minute, très couvert |
| Défaillance | Soupape entartrée : elle colle, et la cuve monte sans rien dire (R-M09) |

## 6. Expression (R-B05)
Canaux : volet de lanterne, coups du crochet sur la conduite, purge, inclinaison du torse.
- **Peur** : les deux pieds posés au même niveau, le corps penché de 21°, lanterne fermée. Il fait le tas de ferraille.
- **Joie** : sur une longue plaque lisse, il se laisse glisser sur le ciseau, bras écarté, et la lanterne grande ouverte.
- **Fatigue** : le sabot long ne se soulève plus et trace dans la glace un sillon continu.

## 7. Comportement, langage, vie sociale
Quatre coups longs, deux brefs, annoncent qu'un des leurs part à la refonte ([signaux](../../langues/signaux-de-vapeur-et-de-lumiere.md)), et les autres accourent. Une rigole finie reçoit à la craie de soufre trois points en triangle, que la Fonderie efface à la meule. Sur la chaussée, leur boiterie les désigne. Chacun garde donc dans son seau une **galoche de 120**, à sangles de maille, pour la courte jambe. Quand un [Huissier](../ordre-et-police/huissier-de-chaleur.md) tourne le coin, il lui faut 40 secondes pour la chausser ; ensuite il marche droit et ne peut plus descendre dans la rigole.

## 8. Trois individus
- **La Réclame** porte au flanc gauche un tarif entier, « INJECTION 1 TH », et des passants froids lui demandent la vapeur à ce prix. Déclarée morte en 92, elle a été refusée par sa propre [porte](../fixes/portes-et-concierges.md), qui la pesait 6 kg de moins ; elle déglace encore ce seuil-là en premier.
- **Ourlet** allonge sa grande jambe d'un plat de fer chaque fois qu'un repavage creuse ses rues, et en est à cinq ourlets soudés. Il veut garder le même niveau de bassin qu'à sa sortie d'atelier, et vérifie avec un écrou pendu à un fil.
- **Crachin** a une couture de cuve qui fuit et mouille le trottoir derrière lui, de sorte qu'il regèle ce qu'on vient de lui payer. Il lui faut trois rivets de 6 à chaud ; il met de côté un seau sur quatre pour la riveteuse.

## 9. Pannes et mort
Soupape entartrée, glace dans le fourreau, dent cassée au poignet. Réparation de fortune : un clou à la place de la goupille, qui ne cassera plus et fera casser autre chose. Un Caniveau meurt le plus souvent debout, soudé à sa rigole par la glace. Les voisins versent des cendres chaudes ; si le barillet répond encore à la clé, on le ramène. Sinon les Souffleurs démontent la tête avant le passage du [fourgon](../ordre-et-police/fourgon-de-refonte.md). La meule du trieur, sur un corps pareil, lit cinq provenances en une minute.

## 10. Pour la 3D
- **Générateurs** : rivets, perçages à deux pas, roues m 1 et m 2, plaques émaillées à lettrage réel (R-D06, [générateurs](../../production/pipeline/generateurs-parametriques.md)).
- **Cycles** ([rig](../../production/pipeline/rig-et-animation.md)) : marche en rigole, bassin horizontal ; marche à plat, roulis de 21° ; pose de la galoche ; glissade. Varier à chaque individu la jambe longue, le bras et le capotage (R-A22).
- **Plan idéal** : travelling dans l'axe de la ruelle, à 40 cm du sol. On croit voir un corps normal ; un soupirail interrompt la rigole et le torse bascule.
