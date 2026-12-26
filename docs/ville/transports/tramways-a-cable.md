# VIL-TRANS-CABLE Les tramways à câble : la voie et sa machine

## 1. Fonction

Un [tramway à soufflet](../../bestiaire/rouleurs/tramways.md) roule seul en palier mais manque de force dans les rampes de 8 % qui montent des [Presses](../strates/presses.md) aux [Arcades](../strates/arcades.md). Une station fixe tire alors pour lui un câble sans fin enterré sous la chaussée, qu'il saisit et lâche avec sa pince. Le gros moteur, son charbon et son eau restent en bas : la rame ne hisse que son propre corps. La Fonderie y tient parce qu'un travailleur des Arcades qui a monté à pied arrive avec une cuve vide.

## 2. Principe et calcul

La section type monte 45 m sur 560 m ; la boucle de câble, poulies de station comprises, mesure 1 250 m (local). Le câble court à 3 m/s.

**Une rame.** 28 t chargée, roulement 0,007 : en montée, 28 000 × 9,81 × (0,08 + 0,007) = **23,9 kN** ; en descente, elle rend au câble 20,1 kN. Les descendantes paient une grande part des montantes.

**Au pire, à la relève.** Trois rames montent, aucune ne descend : 3 × 23,9 + 1,2 kN de galets (frottement 0,03, local) = 73 kN. Puissance au câble 219 kW ; avec deux engrènements (K-M04) et les paliers, **264 kW** à l'arbre de la machine. En moyenne, avec descendantes, environ 49 kW, soit 1,25 t de vapeur par heure sur la Veine à 10 bar (K-N06), à 140 kJ de travail par kilogramme (local).

**Le câble.** Ø 30 mm, 3,3 kg au mètre, rupture 495 kN (0,55 × d²). Le brin mou est tendu à 25 kN ; le brin chargé atteint 25 + 73 + 1,5 (poids propre sur 45 m) = 99 kN. Sécurité 5.

**Faire tenir le câble sur les tambours.** Sans serrage, il glisse. La loi du cabestan borne le rapport des tensions à e^(μθ). Deux tambours en tandem donnent six demi-tours, θ = 18,8 rad. Gorges grasses, μ = 0,1 : rapport admis 6,6 pour 4 demandé. Gorges givrées, μ = 0,07 : **3,7**. La troisième rame fait patiner la station. D'où la règle émaillée à chaque pied de rampe : « GIVRE : DEUX RAMES. LA TROISIÈME ATTEND. »

La course coûte 0,2 th (local). Elle ne couvre pas la vapeur ; le solde est porté au livret de chaque tramway (R-S03), qui passe ainsi pour le débiteur d'un câble qu'il n'a pas demandé.

**Cinq questions (R-M01).** Source : Veine 10 bar ; quelques courtes rampes ont un moteur à 110 V, qui fait pâlir les lampes. Transformation : pistons, engrenages, tambours. Mouvement : translation continue du câble. Rejet : vapeur, chaleur des gorges, bruit sous la rue. Entretien : quatre Ouvrés de station, graissage du câble au passage, ronde des galets chaque nuit.

## 3. Pièces

### VIL-TRANS-CABLE-01 Câble tracteur
| Champ | Valeur |
|---|---|
| Fonction | Porter l'effort de la station jusqu'aux pinces |
| Matière | Six torons d'acier au creuset sur âme d'acier recuit, graisse de goudron |
| Cotes (mm) | Ø 30 ; longueur 1 250 000 ; épissure longue de 30 000 |
| Liaison | Boucle fermée par épissure, sans pièce rapportée |
| Mouvement | 3 m/s, un seul sens ; s'allonge de 2 m sous charge et de 0,7 m avec la température |
| Usure visible | Couronne de fils plats, puis fils dressés comme une brosse |
| Son | Froissement continu, entendu en posant le sabot sur la fente |
| Défaillance | Toron rompu qui s'enroule sur une pince : la rame ne peut plus lâcher |

### VIL-TRANS-CABLE-02 Rainure et fosse
| Champ | Valeur |
|---|---|
| Fonction | Laisser passer la lame de la pince sans avaler la rue |
| Matière | Deux fers en Z, cornières d'écartement, fosse de brique, regards de fonte |
| Cotes (mm) | Fente 30 ; fosse 400 × 600 ; regard tous les 30 m |
| Liaison | Fers boulonnés à des étriers noyés tous les 1,5 m |
| Mouvement | Fixe ; la fente se resserre par grand gel et gonflement du sol |
| Usure visible | Lèvres polies, boue de cendre dans les creux |
| Son | Gargouillis à la fonte, écho métallique sous les pas |
| Défaillance | Fente à 24 mm : la lame de 25 coince et la rame s'arrête net |

La fente a 6 mm de plus que la largeur d'un [scarabée riveur](../../bestiaire/menuaille/scarabees-riveurs.md) : des familles entières de [menuaille](../../bestiaire/menuaille/chaine-alimentaire.md) vivent dans la fosse, et les [rats de laiton](../../bestiaire/menuaille/rats-de-laiton.md) y lèchent la graisse.

### VIL-TRANS-CABLE-03 Galets porteurs et de courbe
| Champ | Valeur |
|---|---|
| Fonction | Tenir le câble à hauteur de pince |
| Matière | Galets de fonte à bandage de bronze, axes d'acier, godets de graisse |
| Cotes (mm) | Ø 300 en ligne droite, pas de 10 000 ; Ø 600 inclinés en courbe |
| Liaison | Paliers vissés sur le fond de fosse |
| Mouvement | 190 tr/min pour les petits |
| Usure visible | Gorge creusée jusqu'à couper le bandage |
| Son | Un tic à chaque galet ; un galet sec chante |
| Défaillance | Palier grippé : la gorge arrêtée se scie, puis scie le câble |

Entre deux galets, à 25 kN, le câble ne fléchit que de 16 mm.

### VIL-TRANS-CABLE-04 Treuil de station
| Champ | Valeur |
|---|---|
| Fonction | Mouvoir le câble |
| Matière | Machine à deux cylindres, pignon et roue d'acier, deux tambours à gorges de fonte |
| Cotes (mm) | Module 20 : z 16 et z 84, entraxe 1 000 (K-M02), denture large de 200 ; tambours Ø 2 500 |
| Liaison | Bâti boulonné sur un massif de 40 t (local) |
| Mouvement | Machine à 120 tr/min, tambours à 22,9 tr/min |
| Usure visible | Gorges marquées au pas des torons, dents brillantes, huile en éventail |
| Son | Quatre échappements par tour, grondement qui monte à la relève |
| Défaillance | Dent cassée sur la grande roue : à-coups que toutes les rames ressentent |

À 91 kN·m sur la roue de 1 680 mm, la denture porte 109 kN, 88 MPa (facteur de forme 0,31, local). La chaudière a soupape, manomètre et purge (R-M10).

### VIL-TRANS-CABLE-05 Chariot tendeur
| Champ | Valeur |
|---|---|
| Fonction | Garder 25 kN au brin mou quels que soient l'allongement et le gel |
| Matière | Chariot à quatre roues, poulie de fonte, chaîne, gueuses empilées |
| Cotes (mm) | Poulie Ø 2 500 ; course 6 000 ; contrepoids 5,1 t |
| Liaison | Roule sur deux rails en fosse ; la chaîne descend dans un puits de 4 m |
| Mouvement | Lent va-et-vient ; à-coups au démarrage d'une rame |
| Usure visible | Craie sur le mur : le repère du chariot, relevé chaque relève |
| Son | Chaîne qui grince, choc sourd en butée |
| Défaillance | Chariot au bout de course : câble mou, patinage ; il faut recouper et refaire l'épissure |

### VIL-TRANS-CABLE-06 Lâcher de croisement
| Champ | Valeur |
|---|---|
| Fonction | Faire passer deux lignes au même carrefour |
| Matière | Poulies de déviation, rampe de fer qui relève la lame, timbre à pédale |
| Cotes (mm) | Câble inférieur passant 300 sous l'autre ; zone sans traction de 6 000 |
| Liaison | Dans la fosse, à l'angle des deux voies |
| Mouvement | La ligne du dessus lâche, roule sur son élan, ressaisit |
| Usure visible | Rampe entaillée par les lames distraites |
| Son | Deux coups de timbre, silence, claquement de la reprise de câble |
| Défaillance | Lame non relevée : elle tranche le câble d'en dessous |

À 3 m/s en palier, une rame franchit plus de 60 m sur son élan : 6 suffisent, sauf arrêt forcé par un passant. Plaque au sol : « LÂCHE ICI. SIX MÈTRES. NE T'ARRÊTE PAS. »

## 4. Montage, dans l'ordre

1. Ouvrir la rue, poser les étriers, maçonner la fosse et ses purges d'eau.
2. Boulonner les fers de la rainure au gabarit : fente de 30, contrôlée à la cale.
3. Sceller les galets, aligner au cordeau.
4. Monter machine, tambours, chariot et contrepoids.
5. Tirer le câble par une cordelle d'acier, faire l'épissure à quatre épisseurs.
6. Tourner une heure à vide, puis avec une rame lestée et une pince neuve.

## 5. Pannes et réparation de fortune

Fil dressé : coupé à la pince et rabattu dans le toron, marqué à la peinture blanche. Galet mort : une bobine de fer sur un boulon de 20 tient la nuit. Gorges givrées : un jet de purge de la machine sur les tambours, et deux rames seulement. Station sans vapeur, coupée par un [Vannier](../../bestiaire/ordre-et-police/vannier.md) : les freins de voie tiennent les rames en pente, les passagers descendent et les porteurs montent leurs ballots à pied. Rainure pleine : la [Glaneuse](../../bestiaire/rouleurs/rouleaux-et-balayeuses.md) passe avec un crochet plat.

## 6. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : câble toronné, galets instanciés, engrenages module 20, rainure extrudée.
- Coupe de rue obligatoire : chaussée, fente, lame, mâchoires, câble, galet.
- Animation : texture du toron défilant à 3 m/s ; chariot qui recule de 30 cm à chaque prise ; rameaux de buée aux regards.
- Plan : au fond de la fosse, la lame arrive dans un trait de lumière, un scarabée se plaque contre la brique.

## 7. Un détail qui raconte

Sur le mur du puits de contrepoids, les traits de craie de la station du pied des Arcades remontent à l'an 81 (local). Chaque hiver, le repère du grand froid est un peu plus bas que le précédent. L'équipe dit que le câble s'étire. L'épisseur, qui l'a raccourci trois fois, n'ajoute rien et regarde le thermomètre.
