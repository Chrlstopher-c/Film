# BES-COL-GRUE : Grue marcheuse

## 1. Nom, famille, code
Grue marcheuse, famille des colosses de chantier, code BES-COL-GRUE.

## 2. Métier, et pourquoi cette forme
Elle lève jusqu'à 60 t à 20 m de son axe (local) et les pose là où aucun rail ne va. Une grue fixe se démonte en trois semaines pour avancer d'un pâté de maisons ; celle-ci y va seule. Il lui faut quatre jambes pour qu'il en reste trois au sol quand l'une se lève, et un contrepoids mobile pour rester au-dessus de ces trois-là. Le contrepoids le moins cher est ce qu'elle doit de toute façon emporter : chaudière, charbon, eau et logement de l'équipe. La maison est le contrepoids, et la maison se déplace (R-B03).

## 3. Silhouette
Quatre pylônes en treillis, écartés comme les pieds d'un tabouret, portent un cadre carré à 30 m du sol. Sous le cadre pend une maison de tôle à cheminée, jamais au milieu. Au-dessus, un mât et une flèche montent à 88 m, haubans tendus, lanterne au bout.

## 4. Fiche chiffrée
| Grandeur | Valeur (local, dans les bornes de K-B08) |
|---|---|
| Hauteur, emprise | 88 m ; carré de 24 m entre pieds |
| Masse | 1 400 t, dont 420 t de maison coulissante et 45 t par jambe |
| Puissance | 250 kW installés, 90 kW en moyenne |
| Vitesse | 6 m toutes les 460 s, soit 47 m/h |
| Autonomie | soute de 3 t : 21 h |

**Équilibre sur trois pieds.** Une jambe levée, le bord du triangle d'appui est la diagonale qui passe par le centre. Il faut placer le centre de masse à 2 m de ce bord : la maison recule de 2 × 1 400 / 420 = **6,7 m** vers le pied opposé. En charge, 60 t à 20 m exigent 2,9 m de recul ; elle ne marche jamais en charge. Jambe levée, les deux pieds de la diagonale portent alors 44 % du poids chacun, soit 6,06 MN sur 25 m² : **242 kPa**, contre 137 kPa au repos sur quatre.

**Vent.** Pression 0,5 × 1,3 × v² × 1,6, sur 600 m² à 40 m de haut. À 20 m/s : 10 MN·m, contre 27,5 MN·m de rappel (13,7 MN × 2 m), marge 2,75. À 30 m/s : 22,5 MN·m, marge 1,2. Au-delà de 20 m/s elle ne marche plus.

**Levage.** 60 t sur 6 brins, rendement de mouflage 0,92 : 107 kN par brin. Câble d'acier Ø 36, rupture 713 kN (0,55 × d²), sécurité 6,7. Crochet à 0,25 m/s : 147 kW utiles, 174 kW au moteur (K-M04, 96 % par engrènement).

**Charbon.** 90 kW × 3 600 / (0,08 × 29 MJ/kg) = **140 kg/h**, 14 kg de cendre (K-N03), environ 540 L d'eau d'appoint avec un condenseur qui en rend 45 %.

Rejet : fumée, vapeur d'échappement, cendre par trémie. Entretien : son équipe de 12, à chaque relève (R-M01).

## 5. Anatomie

### BES-COL-GRUE-01 La maison coulissante
| Champ | Valeur |
|---|---|
| Fonction | Contrepoids, chaufferie, logement |
| Matière | Tôle d'acier rivetée (K-M06, Ø 20), 100 mm de laine de laitier, hublots de verre cerclés de laiton |
| Cotes (mm) | 9 000 × 9 000 × 7 500, trois niveaux |
| Liaison | Deux chariots croisés sous le cadre, galets Ø 600, comme une table à deux axes |
| Mouvement | ±5 m sur chaque axe, 0,17 m/s en diagonale |
| Usure | Chemins de roulement polis au centre, rouillés aux bouts |
| Son | Grondement de galets, vaisselle d'émail qui glisse |
| Défaillance | Galet grippé : la maison se met en crabe, la marche est interdite, l'équipe loge de travers |

### BES-COL-GRUE-02 La hanche à chariot et le pignon de marche
| Champ | Valeur |
|---|---|
| Fonction | Avancer une jambe levée ; haler le corps sur les jambes posées |
| Matière | Crémaillère d'acier au manganèse, pignon au creuset, coussinets de bronze (K-M07) |
| Cotes (mm) | Module 20, pignon 14 dents, d = 280 ; course 6 000, largeur 150 |
| Liaison | Une hanche par angle du cadre, boulons à tête carrée (K-M05) |
| Mouvement | Les quatre pignons tirent le corps : 275 kN, soit 69 kN et 102 MPa par dent |
| Usure | Flancs brillants, graisse noire en bourrelets |
| Son | Claquement lent, dent après dent |
| Défaillance | Dent cassée : un choc par tour, et la jambe s'arrête toujours au même endroit |

### BES-COL-GRUE-03 La jambe télescopique et son sabot
| Champ | Valeur |
|---|---|
| Fonction | Porter, se lever de 1,5 m, épouser le sol |
| Matière | Treillis d'acier, fût coulissant, sabot de fonte articulé sur rotule de bronze |
| Cotes (mm) | Jambe 30 000 ; vérin Ø 320 à 80 bar (K-H01), 643 kN pour 441 kN de jambe ; sabot 5 000 × 5 000 |
| Liaison | Suspendue à la hanche, presse-étoupes aux passages de vapeur (R-M05) |
| Mouvement | Levée 15 s, translation 30 s, pose 15 s |
| Usure | Arêtes du sabot écrasées, suintement brun au presse-étoupe |
| Son | Soupir long à la levée, choc mat qu'on sent à 200 m |
| Défaillance | Fuite au vérin : la jambe retombe lentement ; une cale en coin la retient |

### BES-COL-GRUE-04 Le treuil à deux pignons
| Champ | Valeur |
|---|---|
| Fonction | Enrouler le câble de charge |
| Matière | Tambour et roues d'acier coulé, pignons au creuset |
| Cotes (mm) | Tambour Ø 2 000. Étage 1 : m 8, 20/66, a = 344, largeur 200. Étage 2 : m 20, 16/52, a = 680, largeur 200 |
| Liaison | Pignon moteur à 800 de l'axe du tambour ; deux renvois symétriques, à 290 de part et d'autre, deux pignons sur la même grande roue |
| Mouvement | Rapport 10,7 : 150 tr/min donnent 14 tr/min au tambour |
| Usure | 147 MPa au premier étage : ses dents se changent tous les hivers |
| Son | Ronflement double, légèrement désaccordé |
| Défaillance | Clavette d'un renvoi cisaillée : un seul pignon porte tout, le treuil hurle |

### BES-COL-GRUE-05 Les haubans et le peson
| Champ | Valeur |
|---|---|
| Fonction | Tenir la flèche, dire combien elle porte |
| Matière | Câbles d'acier, ridoirs, ressort à lames, aiguille sur cadran émaillé |
| Cotes (mm) | 8 haubans Ø 44 ; cadran Ø 1 800, lisible depuis la rue |
| Liaison | De la tête de mât aux angles du cadre ; peson en tête de mât |
| Mouvement | Aiguille de 0 à 80 t ; au-delà de 60 une came coupe l'admission du treuil |
| Usure | Torons rouillés sous les colliers, émail fendu par le gel |
| Son | Les haubans chantent au vent, plus aigu quand ils chargent |
| Défaillance | Toron rompu : un coup de fouet, une gerbe de fils hérissés |

### BES-COL-GRUE-06 Le fil à plomb
| Champ | Valeur |
|---|---|
| Fonction | Sens de l'équilibre : commander la maison |
| Matière | Masse de fonte, fil d'acier, baignoire d'huile, quatre palpeurs de laiton |
| Cotes (mm) | Pendule de 12 000, masse 200 kg, dans une gaine au centre du cadre |
| Liaison | Tringles vers les tiroirs des deux chariots (R-M07) |
| Mouvement | Un palpeur touché corrige la maison ; deux à la fois sifflent l'alarme |
| Usure | Pointes des palpeurs émoussées, huile laiteuse par la condensation |
| Son | Un tintement clair, que l'équipe entend même en dormant |
| Défaillance | Huile figée à −25 °C (K-V04) : le pendule répond trop tard |

## 6. Expression
Trois canaux et plus (R-B05) : la **place de la maison**, le **débit de la cheminée**, l'**inclinaison de la flèche**, la corne à deux tons et la lanterne.
- **Peur** : maison au centre exact, quatre sabots pressés, flèche couchée à 30°, cheminée muette.
- **Joie** : à vide, elle balance la maison d'un centimètre en mesure avec un marteleur lointain.
- **Fatigue** : la flèche descend de quelques degrés, la lanterne reste allumée après l'aube, les levées durent 20 s au lieu de 15.

## 7. Comportement, langage, vie sociale
Avant chaque pas, la maison part à l'opposé de la jambe qui va se lever : les riverains le savent et dégagent ce côté. Elle parle par la corne, lente, et par la flèche, qu'elle pointe au lieu de nommer. L'équipe l'appelle par son nom à travers les tubes acoustiques ; elle répond en cognant une conduite. Elle n'aime pas qu'on lui ajoute des riveteurs sur le treillis sans prévenir : leur poids fausse son plomb. Les [bras de poutre](../main-d-oeuvre/bras-de-poutre.md) la préviennent d'un coup de marteau par riveteur monté.

## 8. Trois individus
- **Aplomb**, série III, coulée en 52. Elle a perdu une jambe d'origine en 66 et marche avec une jambe plus courte de 40 cm, rattrapée par une semelle de rails empilés ; elle refuse qu'on la remplace.
- **Girouette**, série VII. Elle tourne toujours sa flèche vers le quartier où vit son ancien chef de chauffe, mis au froid pour dette ; le contremaître a fait poser une butée, qu'elle plie un peu chaque semaine.
- **Quatre-Moins-Un**. Son équipe l'a surnommée ainsi après une nuit passée trois pieds au sol, le quatrième au-dessus d'une alcôve occupée, à attendre qu'on évacue. Il lui en est resté une rotule faussée et le respect de tout l'Étage de Cendre.

## 9. Pannes et mort
La panne la plus grave est la chute de pression jambe levée : les clapets gardent l'huile, l'équipe a une heure de fuite lente pour rallumer ou caler. Un sabot qui crève une voûte de galerie se remplace par des tapis de rails et un treuil d'arrachement. Une grue meurt couchée : on ne la relève pas. La [presse de refonte](../machines-de-la-coulee/presse-de-refonte.md) n'en prend que des tronçons, le reste devient un lieu, avec des alcôves dans les jambes. Ses cames sont effacées sur place, devant l'équipe, qui doit signer.

## 10. Pour la 3D
- **Générateurs** : treillis, rivets, câbles à torons, crémaillère module 20 ([générateurs](../../production/pipeline/generateurs-parametriques.md), R-P04). Détail fin sur les sabots, hanches et fenêtres seulement.
- **Cycles** ([rig](../../production/pipeline/rig-et-animation.md)) : pas complet de 460 s, à accélérer au montage sans jamais l'animer plus vite ; levage ; balancement des câbles.
- **Plan idéal** : contre-plongée depuis une alcôve. La maison glisse lentement au-dessus, sa lumière ambre traverse le cadre, puis le sabot opposé quitte le sol derrière la fenêtre.
