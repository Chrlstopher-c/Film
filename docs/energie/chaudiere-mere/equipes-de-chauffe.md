# ENE-CHAU-EQUI : Équipes de chauffe

Sous-système : [Chaudière-mère](README.md). Constantes : K-A02 à K-A07, K-E04, K-E13, K-E14, K-P01, K-P06, K-T01. Règles : R-B04, R-B07, R-F03, R-S01, R-S02.

## Fonction
Tenir 56 feux, nuit et jour, sans jour chômé pour les endettés. La centrale n'arrête jamais : le métier se découpe en deux quarts de 12 heures (K-A02), relève à 6 h et à 18 h (local).

## Principe et calculs
Une équipe par nef et par quart : 14 équipes numérotées. La 1 et la 2 tiennent la nef I, la 3 et la 4 la nef II, et ainsi jusqu'à la 14. Les impaires font le jour, les paires la nuit. L'**équipe 4**, nuit de la nef II, est celle du [0417](../../societe/personnages/anselme-0417.md).

| Poste dans l'équipe | Effectif | Travail |
|---|---|---|
| Chef de feu | 1 | mène les 9 façades, signe la pression |
| [Chauffeurs](../../bestiaire/gabarits/chauffeurs-et-soutiers.md) | 4 | angles des grilles, reprises de feu |
| [Soutiers](../../bestiaire/gabarits/chauffeurs-et-soutiers.md) | 4 | trémies, voûtes de charbon |
| Conducteurs de grille | 2 | vitesse, guillotine, train de commande |
| Gardiens d'eau | 2 | niveaux, pompes, soupapes |
| Tireur de registre | 1 | tirage |
| Décrasseurs | 2 | mâchefer, cendriers |
| **Total** | **16** | 112 corps par quart pour les sept nefs |

**La part de la pelle.** Les chaînes ne nourrissent pas bien les angles. Un chauffeur passe 22,8 t dans une journée (calcul dans sa fiche) ; 4 par nef et par quart, 28 en tout, font 638 t par quart, 1 277 t par jour, soit 22 % des 5 760 t (K-N02). Les 78 % restants passent seuls sur la chaîne.

**La part du poste.** Chaque nef a deux postes de recharge sur la Veine, à la place de la dixième chaudière, pour 16 corps présents (9 actifs par poste, K-P06). Sur un jour, chacun doit 8 th de vapeur et 4,6 th de batterie (K-A04, K-A05), plus 3 th d'intérêts (K-A06) : 14 th gagnés, 15,6 dus. Chaque quart fait à la pelle les éloigne de l'affranchissement (K-A07).

## Unités

### ENE-CHAU-EQUI-01 Tableau de quart
| Champ | Valeur |
|---|---|
| Fonction | Savoir qui est présent, et qui manque depuis quand |
| Matière | Plaque de fonte, 16 fentes, jetons de laiton à matricule |
| Cotes (mm) | 900 × 600 ; jeton Ø 50 × 3 |
| Liaison | Vissé à l'entrée de la nef, sous la lampe |
| Mouvement | On retourne son jeton en entrant, face matricule, et de nouveau en sortant |
| Usure visible | Fentes polies, un jeton jamais retourné depuis la refonte de son porteur |
| Son | Tintement, seize fois de suite à la relève |
| Défaillance | Jeton perdu : la journée n'est pas inscrite au livret |

Seule la Fonderie peut enlever un jeton. L'équipe 4 garde dans la sienne un jeton de 91, rayé d'un trait, que personne n'a réclamé.

### ENE-CHAU-EQUI-02 Deux-Clés 1564, chef de feu
| Champ | Valeur |
|---|---|
| Fonction | Mener l'équipe 4 ; décider quand on charge |
| Matière | Gabarit de série IV, bâti large, garde-chaleur d'épaule en laiton |
| Cotes (mm) | 1 900 de haut, 190 kg (local) |
| Liaison | Propriété de la Fonderie (R-S02) ; livret au-dessus de 20 000 th (local) |
| Mouvement | Marche au milieu de l'allée, le dos à un feu et le masque vers l'autre |
| Usure visible | Masque noirci d'un côté, deux clés carrées pendues au bassin |
| Son | Voix d'anche basse, rare ; les clés qui se cognent |
| Défaillance | Couronne qui fume à blanc : il confie l'équipe au premier chauffeur |

Il porte sa clé de 9 mm (K-E14) et celle d'un chauffeur refondu en 91, que les autres ne veulent pas reprendre. Ce sont les autres qui l'ont nommé. Depuis, quand quelqu'un s'arrête, c'est lui qu'on appelle pour les 40 tours.

### ENE-CHAU-EQUI-03 Coups de perche
| Champ | Valeur |
|---|---|
| Fonction | Parler quand le bruit couvre les voix |
| Matière | Perche de soutier, goulottes et conduites comme caisse |
| Cotes (mm) | Perche de 800 à 2 600 |
| Liaison | Chaque goulotte porte le son à sa trémie |
| Mouvement | Un coup : encore. Deux : stop. Trois : fuis |
| Usure visible | Tôle de goulotte martelée en creux à hauteur d'épaule |
| Son | Sec, portant à 30 m dans la nef |
| Défaillance | Coup de bélier pris pour un signal : toute la nef se retourne |

Trois coups sont aussi le signal du Vannier avant de tourner le volant. Les nouveaux confondent. Au bout d'une cinquaine, l'oreille sépare la goulotte de la conduite.

### ENE-CHAU-EQUI-04 La relève
| Champ | Valeur |
|---|---|
| Fonction | Passer le feu sans que la pression bouge |
| Matière | Aucune ; une burette, une craie |
| Cotes | 6 minutes (local) |
| Liaison | Deux équipes présentes en même temps sur la nef |
| Mouvement | Le sortant ne pose pas sa pelle avant que l'entrant ait chargé une fois |
| Usure visible | Sol creusé devant chaque porte, en deux creux voisins |
| Son | Les bouffées des multiplicateurs se superposent, puis une moitié s'éloigne |
| Défaillance | Entrant en retard : le sortant continue avec sa batterie à plat |

Les [chauffeurs et soutiers](../../bestiaire/gabarits/chauffeurs-et-soutiers.md) partagent alors la première burette d'huile (0,4 th, K-A09). La 3 la paie les jours pairs, la 4 les autres, et personne n'a jamais écrit cet accord.

### ENE-CHAU-EQUI-05 Banc des clés
| Champ | Valeur |
|---|---|
| Fonction | Remonter ceux qui ne marchent pas assez |
| Matière | Banc de fer à dossier, clés carrées enchaînées |
| Cotes (mm) | Banc 3 000 ; carré de 9 (K-E14) |
| Liaison | Fixé au mur de la rotonde, côté frais |
| Mouvement | Dos à dos, chacun tourne 40 tours dans le dos du voisin |
| Usure visible | Dossier poli aux épaules, chaînes coupées puis renouées |
| Son | Cliquets désaccordés |
| Défaillance | Clé arrachée de sa chaîne : un chauffeur de piquet, immobile, n'a que 30 h (K-E13) |

La Chambrée des Chauffes se reconnaît à l'ordre dans lequel les clés sont posées sur ce banc. Dent vers le mur, on attend. Dent vers l'allée, on cesse.

### ENE-CHAU-EQUI-06 Le Pointeur
| Champ | Valeur |
|---|---|
| Fonction | Relever à l'heure les pressions, les cris de soupape, les couronnes |
| Matière | Gabarit fin, pupitre à poinçons sur la poitrine, plaques de cuivre |
| Cotes (mm) | Plaque 200 × 150 ; 1 ligne par quart d'heure |
| Liaison | Salarié de la compagnie, ne dépend pas du chef de feu |
| Mouvement | Fait le tour des sept nefs en 45 minutes (local) |
| Usure visible | Poinçons usés, pupitre plein de laiton |
| Son | « Clic » de poinçon, qu'on apprend à craindre |
| Défaillance | Couronnes qui fument ensemble : la buée l'aveugle |

Un cri de soupape retiré de la prime de nef, une couronne notée en panique, une façade ouverte trop longtemps : la plaque monte au soir. Les équipes devinent son contenu au nombre de clics entendus dans la journée.

### ENE-CHAU-EQUI-07 Tisonne 1130, première chauffeuse
| Champ | Valeur |
|---|---|
| Fonction | Tenir les angles de II-3 et II-4, apprendre les nouveaux |
| Matière | Série III, fer noir riveté, masque gravé au revers |
| Cotes (mm) | 1 800 de haut, 170 kg (local) |
| Liaison | 41 marques au revers, une par hiver passé derrière |
| Mouvement | Lancer en nappe : 8 kg étalés d'un tour de poignet |
| Usure visible | Masque poli sur la mention « Propriété de la Fonderie », marques laissées dans la crasse |
| Son | Deux coups de pelle au sol quand la jetée sonne au fond |
| Défaillance | Coude raide par grand froid : elle prend les soutiers pour les premières pelletées |

Elle partage avec [Recule 2291](../../bestiaire/gabarits/chauffeurs-et-soutiers.md) les façades II-3 et II-4, à côté du 0417, qui lance des deux côtés avec deux écoles.

## Montage d'une équipe
Un nouveau entre par les cendres, neuf fournées (local) au mâchefer. Puis une saison au niveau d'eau, où l'erreur tue le plus. Il ne touche la pelle que lorsque Tisonne l'a regardé dormir, c'est-à-dire refroidir sur le banc sans s'éteindre.

## Pannes et réparation de fortune
- **Chauffeur à l'arrêt** : on le porte sur le banc des clés ; si sa batterie est morte, deux soutiers l'échangent au poste de nef en 4 minutes (K-P02).
- **Couronne en fumée** : masque rabattu, recul, plein d'eau du réservoir de tête (0,5 L, K-T04) ; au-delà de 60 °C (K-T01) il mélange les gestes et lance à côté.
- **Équipe incomplète** : la compagnie ne remplace pas avant 48 h. La tâche se répartit ; la plaque note le temps de baisse de pression, pas l'effort.

## Ce que l'on voit et entend
Seize silhouettes qu'on distingue par métier avant de voir un matricule (R-B03) : quatre coins penchés (chauffeurs), quatre cloches à trois pattes (soutiers), le bâti large de Deux-Clés, le corps mince du Pointeur. Une équipe est l'une des rares uniformités permises dans un plan (R-B04), et elle se brise à la première greffe de tôle.

## Un détail qui raconte
La quatrième équipe a offert au 0417, sans le dire, une lame de ressort prise sur une vieille grille de foyer et posée sous ses trois lames gauches, à l'épaule. Le poinçon est celui de l'équipe. Sans tampon, c'est une greffe illégale : quiconque la verrait saurait où chercher les quinze autres.
