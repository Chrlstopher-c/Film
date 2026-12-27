# VIL-TRANS-CANAL et VIL-TRANS-MAT : canaux et aéroport

## 1. Fonction

Le canal amène par eau la charge que le rail coûterait trop à traîner : houille, ferraille, pièces brutes, entre le quai de la Gueuse sur la Grise et les ateliers. L'aéroport de Hautfourneau n'a ni piste ni sol : ce sont trois mâts sur la Verrière, où s'accrochent les fuseaux à hydrogène. Celui qui a une cage et une bascule est le [mât de la compagnie](../../voyages/lignes-d-aerostats.md). Les deux sont des péages de la Fonderie. Une [péniche](../../bestiaire/nageurs/peniche-vivante.md) paie 2 th par traversée pour la chaîne, une nef 30 th par heure de mât (local).

## 2. Principe et calculs

**Section.** Canal principal de 14 m sur 2,5 m, banquettes de 1,5 m à 40 cm sous l'eau, écluses de 40 × 8 m, chute de 3 m ([Nageurs](../../bestiaire/nageurs/README.md)). L'eau, tiédie vers 20 °C par les condenseurs, gèle aux rives.

**Éclusée.** 40 × 8 × 3 = 960 m³ descendus à chaque passage, pris à la Grise. Deux vantelles de 0,5 m² : temps de remplissage t = 2 A √h / (C a √(2g)) = 2 × 320 × 1,73 / (0,62 × 1 × 4,43) = **400 s**. Avec manœuvres, un passage dure 20 min, 72 par jour et par écluse, quand il faudrait 32 péniches de 180 t par jour si tout le charbon venait par eau (K-N02).

**Ponts.** La péniche vide dépasse l'eau de 1,9 m, sa timonerie de 1,9 encore : tout pont laisse 4,2 m.

**Mât.** La nef de 60 × 14 m tourne librement autour de la pointe et présente son nez au vent. Par 30 m/s, nez au vent, coefficient 0,07 sur 154 m² : 0,5 × 1,34 × 900 × 154 × 0,07 = **6,5 kN**. Si la tête gèle et qu'elle reste en travers (660 m², coefficient 0,9) : **358 kN**, 55 fois plus, soit 29 MN·m au pied d'un mât de 80 m. Aucun treillis de cette taille ne les tient. Une goupille casse donc à 38 kN et rend la nef au vent.

**Cinq questions (R-M01).** Source : pesanteur de l'eau aux écluses, vapeur aux chaudières de péniche, courant 110 V au mât, vent sur la coque. Transformation : vantelles, crémaillères, tambours. Mouvement : niveau, halage, rotation. Rejet : eau perdue, boue, chaleur, condensats. Entretien : trois éclusiers par écluse ; au mât, des gréeurs attachés par une laisse d'acier.

## 3. Pièces

### VIL-TRANS-CANAL-01 Porte d'écluse busquée
| Champ | Valeur |
|---|---|
| Fonction | Retenir le bief haut |
| Matière | Deux vantaux de tôle rivetée, joint de toile goudronnée, crapaudine de bronze |
| Cotes (mm) | 4 300 × 5 500 chacun ; rivets Ø 20 (K-M06) |
| Liaison | Pivot bas en crapaudine, collier haut scellé dans la pierre |
| Mouvement | 70° en 60 s, par balancier de fer et crémaillère |
| Usure visible | Vert-de-gris au collier, glace en draperie côté aval |
| Son | Long gémissement, choc des deux vantaux qui se ferment en pointe |
| Défaillance | Bloc de glace au seuil : les vantaux ne se joignent pas, l'eau file |

La différence de niveau pousse 942 kN sur la porte, et c'est cette poussée qui la tient fermée : personne ne l'ouvre avant que les eaux soient égales.

### VIL-TRANS-CANAL-02 Vantelle à crémaillère
| Champ | Valeur |
|---|---|
| Fonction | Remplir et vider le sas |
| Matière | Tiroir de fonte, portées de bronze, crémaillère et pignon d'acier |
| Cotes (mm) | Ouverture 1 000 × 500 ; pignon z 12 module 8, roue z 48, pignon de manivelle z 16 module 4 |
| Liaison | Carter sur la passerelle du vantail |
| Mouvement | Manivelle à 60 tours, cliquet |
| Usure visible | Poignée brillante, graisse noire |
| Son | Cliquet, puis le grondement d'eau dans le sas |
| Défaillance | Cliquet rompu : la vantelle retombe, la manivelle tourne et brise un bras |

### VIL-TRANS-CANAL-03 Cabestan de passe
| Champ | Valeur |
|---|---|
| Fonction | Haler la péniche quand elle a dû rendre la chaîne |
| Matière | Tambour vertical de fonte, câble d'acier, petit moteur à vapeur de quai |
| Cotes (mm) | Tambour Ø 600 ; câble Ø 20, 120 m ; traction 30 kN |
| Liaison | Massif à chaque tête d'écluse |
| Mouvement | 0,3 m/s |
| Usure visible | Gorge spiralée, câble hérissé |
| Son | Râle du moteur, câble qui claque sur l'eau |
| Défaillance | Moteur froid : les nageurs poussent à la main et l'écluse passe quatre fois moins |

La chaîne du fond s'arrête à l'écluse ; les coups que les péniches s'y frappent aussi. Un message qui doit passer se redit au cabestan.

### VIL-TRANS-CANAL-04 Pont à dos
| Champ | Valeur |
|---|---|
| Fonction | Faire passer la rue sans arrêter l'eau |
| Matière | Arc d'acier riveté sur culées de brique |
| Cotes (mm) | Portée 18 000 ; 4 200 sous clef au-dessus de l'eau ; rampes à 8 % |
| Liaison | Rotules sur les culées, dilatation libre |
| Mouvement | Flèche infime au passage d'un tramway |
| Usure visible | Traînées de suie au ventre, à la hauteur des cheminées |
| Son | Écho creux des sifflets, gouttes |
| Défaillance | Péniche trop haute de charge : cheminée arrachée, tôle pliée |

Le [brise-glace](../../bestiaire/nageurs/brise-glace.md) casse les rives chaque nuit et se retourne dans un bassin de virement voisin.

### VIL-TRANS-MAT-01 Tour des amarres
| Champ | Valeur |
|---|---|
| Fonction | Tenir le nez d'un fuseau au-dessus des fumées |
| Matière | Treillis d'acier sur quatre montants, fondé à travers les strates |
| Cotes (mm) | Terrasse de base à 150 m du sol, mât de 80 000 ; base carrée 10 000 |
| Liaison | Montants ancrés aux culées des [structures](../architecture/structures-et-passerelles.md) |
| Mouvement | La tête oscille d'un bras par vent fort |
| Usure visible | Givre en lames au vent, peinture écaillée aux nœuds |
| Son | Sifflement des haubans |
| Défaillance | Boulon fatigué : une cornière vibre, puis le gréeur de nuit la remplace à la lanterne |

Sommet à 230 m, sous les cheminées de 240 (K-V03). Trois mâts (local), espacés de 150 m : chaque fuseau balaie un cercle de 65 m.

### VIL-TRANS-MAT-02 Tête tournante chauffée
| Champ | Valeur |
|---|---|
| Fonction | Laisser la nef faire girouette |
| Matière | Couronne à billes de bronze phosphoreux (K-M07), serpentin de cuivre, pot à graisse |
| Cotes (mm) | Couronne Ø 1 200, billes Ø 40 |
| Liaison | Boulonnée en haut du mât ; vapeur à 4 bar amenée par joint tournant |
| Mouvement | Tour complet libre |
| Usure visible | Buée permanente au joint, coulure grasse le long du treillis |
| Son | Grondement de billes à chaque saute de vent |
| Défaillance | Vapeur coupée : la tête gèle en deux heures (local), il faut larguer la nef avant |

C'est le seul tuyau de la ville qu'un Vannier ne peut fermer sans condamner un équipage.

### VIL-TRANS-MAT-03 Goupille de largage
| Champ | Valeur |
|---|---|
| Fonction | Céder avant le mât |
| Matière | Goupille d'acier calibrée, chape, bague de bronze |
| Cotes (mm) | Ø 9, double cisaillement, 300 MPa de rupture (local) : 38 kN |
| Liaison | Entre la griffe de nez et la tête |
| Mouvement | Aucun, jusqu'à la rupture |
| Usure visible | Marques de poinçon de l'étalonneur ; une goupille dépareillée sans poinçon se voit |
| Son | Détonation brève et claire |
| Défaillance | Goupille remplacée par un boulon de fortune : le mât plie à sa place |

### VIL-TRANS-MAT-04 Cage de mât et citerne de pesée
| Champ | Valeur |
|---|---|
| Fonction | Hisser passagers éteints et colis, compenser leur poids |
| Matière | Cage à contrepoids dans le treillis, citerne de cuivre, balance à fléau |
| Cotes (mm) | Cage 1 000 × 1 000 ; citerne 2 m³ |
| Liaison | Câbles sur tambour au pied, tuyau souple vers la nef à quai |
| Mouvement | 0,8 m/s ; 100 s de montée |
| Usure visible | Balance graissée, poinçons de poids à la craie |
| Son | Vanne ouverte, eau qui siffle |
| Défaillance | Eau gelée dans le tuyau : on ne charge rien |

Une nef ne porte aucune surcharge. Pour un gabarit de 145 kg, accumulateur vidé, le clan lâche 145 L d'eau puis lui facture les 117 m³ de gaz qui le porteront. La plaque au pied dit : « MONTE 145 KG ? LAISSE 145 LITRES. »

## 4. Montage, dans l'ordre

1. Creuser le bief, maçonner les banquettes, poser la chaîne au fond.
2. Couler les seuils et crapaudines, monter les vantaux à la grue de halage, régler le busc.
3. Poser vantelles, cabestans, ponts.
4. Pour un mât : fonder dans les culées, monter les tronçons par treuil, installer couronne, serpentin, goupille poinçonnée.
5. Essai : remplir le sas trois fois ; amarrer une caisse lestée et tourner la tête à la main.

## 5. Pannes et réparation de fortune

Vantail percé : plaque rivée dans le sas vide. Chaîne rompue en amont : halage au cabestan, le trafic tombe au quart, le quai de la Gueuse s'encombre et l'injection monte avant la fin de la fournée. Couronne de tête grippée : braseros suspendus, jamais près des ballonnets, puis largage. Cage de mât en panne : échelle à crans de 80 m, où un gabarit fait halte à mi-hauteur.

## 6. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : treillis, rivets, engrenages m 4 et 8, chaîne et câbles simulés.
- Cycles : vantaux (60 s), sas (400 s, accéléré au montage), girouette lente, goupille en ralenti.
- Plan d'eau : reflet de lanternes, vapeur qui lèche les portes ; plan de mât : le fuseau traverse tout le cadre, un gabarit à la laisse donne l'échelle.

## 7. Un détail qui raconte

Les trois [Laveuses de Verrière](../../bestiaire/volants/aerostat-vivant.md) s'amarrent le jour, une par mât. Quand une nef des clans arrive, celle du grand mât doit sortir et flotter en plein soleil pâle, ses brosses sous les yeux des salons. Sur la rambarde du troisième mât, une lanterne sourde a laissé trois ronds de suie au même endroit. Les [huissiers](../../bestiaire/ordre-et-police/huissier-de-chaleur.md) ont repeint la rambarde deux fois.
