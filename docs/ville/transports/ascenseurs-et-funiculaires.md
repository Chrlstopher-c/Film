# VIL-TRANS-ASC Ascenseurs et funiculaires

## 1. Fonction

Du fond des Galeries au sommet de la Verrière il y a 240 m (K-V02), et l'altitude est la classe (R-S04). Cette fiche couvre les machines sans esprit qui les gravissent : funiculaire à eau, chapelet à cages, monte-rouleurs, escaliers. Les ascenseurs qui sont quelqu'un ont [leur fiche](../../bestiaire/fixes/ascenseurs.md). Chaque appareil a un guichet ; qui ne paie pas monte à pied et arrive froid.

## 2. Principe et calcul

**La Goutte.** Entre les [Presses](../strates/presses.md) et les [Arcades](../strates/arcades.md), 45 m, les condensats des radiateurs d'en haut doivent redescendre vers la Chaudière-mère (K-N04). On les fait descendre dans le ventre d'une voiture. Deux cages sont liées par un câble sur une poulie de tête, sur une rampe de 90 m à 30°. La voiture du haut remplit sa caisse, pèse plus que celle du bas, et la hisse.

Pire cas : douze gabarits de 145 kg montent, personne ne descend, soit 1,74 t de déséquilibre. Frottement 0,02 sur 9,3 t en mouvement : 1,8 kN, l'équivalent de 0,37 t d'eau sur la pente. Pour accélérer à 0,2 m/s², encore 0,38 t. Il faut **2,5 t d'eau**. Une conduite de 200 mm à 2 m/s en donne 63 L/s : plein en 40 s. À 1,5 m/s la course dure une minute, et 30 départs par heure avalent 75 m³, près d'un dixième des 810 t/h de condensats récupérés dans la ville (local, d'après K-N01 et K-N04). L'eau paie la montée et retourne à la chaudière au même endroit qu'avant (R-M04).

**Le Chapelet.** Pour un gabarit seul, une chaîne sans fin de cages ouvertes, une tous les 3 m, à 0,3 m/s. On monte en marche. Les descendants équilibrent les cages ; au pire, 15 passagers montent et aucun ne descend : 15 × 145 × 9,81 × 0,3 = 6,4 kW, soit 7,7 kW au moteur à travers deux engrènements (K-M04) et les roues. Débit : 360 par heure et par sens.

**Ce que cela change.** Un porteur chargé s'épuise à 39 m ([porteurs](../../bestiaire/gabarits/porteurs.md)). La Goutte en monte 45 pour 0,3 th (local), mais refuse les charges ; le Chapelet refuse tout corps de plus de 200 kg. Les porteurs restent dans les escaliers, où la Fonderie leur vend l'injection aux paliers.

**Cinq questions (R-M01).** Source : pesanteur de l'eau condensée ; courant 110 V (K-N07) pour le chapelet et le monte-rouleurs. Transformation : câble, chaîne, pignons. Mouvement : translation. Rejet : eau tiède, chaleur des freins. Entretien : un goutteur par funiculaire, qui dose l'eau à la jauge et essaie le parachute chaque matin.

## 3. Pièces

### VIL-TRANS-ASC-01 Voiture de la Goutte
| Champ | Valeur |
|---|---|
| Fonction | Porter douze passagers et son lest d'eau |
| Matière | Châssis en coin d'acier riveté, trois planchers étagés, caisse de tôle galvanisée |
| Cotes (mm) | 5 000 × 2 200 ; caisse 2,6 m³ ; 2,5 t à vide |
| Liaison | Quatre galets sur voie inclinée, deux câbles Ø 24 à l'attelage |
| Mouvement | 1,5 m/s, en sens contraire de sa sœur |
| Usure visible | Coulures de calcaire, marches creusées côté quai |
| Son | Eau qui ballotte, claquement de la vanne |
| Défaillance | Vanne bloquée ouverte : la caisse se vide à quai et rien ne part |

Charge au pire 9,3 t pour les deux ; chaque câble tient seul 316 kN (0,55 × d²), très au-delà des 25 kN de traction.

### VIL-TRANS-ASC-02 Poulie de tête, frein et dent
| Champ | Valeur |
|---|---|
| Fonction | Lier les voitures et régler l'allure |
| Matière | Poulie de fonte à deux gorges, sangle à sabots de bronze, régulateur à boules |
| Cotes (mm) | Poulie Ø 2 000 ; tambour de frein Ø 1 200 |
| Liaison | Arbre dans deux paliers sur massif ; crémaillère module 20 sous chaque voiture pour les pignons de secours |
| Mouvement | 14 tr/min |
| Usure visible | Tambour bleui, poussière jaune |
| Son | Râle qui monte quand la charge est mal dosée |
| Défaillance | Sabots usés : les boules s'écartent et abattent le cliquet, arrêt brutal à mi-pente |

Tout excès d'eau se change en chaleur de frein. Un bon goutteur verse juste ; un mauvais fait fumer la cabane.

### VIL-TRANS-ASC-03 Bâche de pied et vidange
| Champ | Valeur |
|---|---|
| Fonction | Recevoir l'eau arrivée en bas et la rendre au réseau |
| Matière | Cuve d'acier calorifugée, trappe de fond, pompe de relevage à piston |
| Cotes (mm) | 8 m³ ; trappe 500 × 500 |
| Liaison | Raccordée à la conduite de retour, vanne d'isolement et purge |
| Mouvement | La voiture ouvre sa trappe en heurtant un taquet |
| Usure visible | Dépôt blanc, glace en barbe au rebord |
| Son | Chute d'eau de quelques secondes |
| Défaillance | Conduite gelée par −25 °C (K-V04) : la bâche déborde et la voie devient patinoire |

L'eau arrive à 60 °C (local). Des insolvables collent leur dos à la cuve ; le goutteur ne les voit pas tant qu'ils partent avant la première relève.

### VIL-TRANS-ASC-04 Cage de chapelet
| Champ | Valeur |
|---|---|
| Fonction | Prendre un gabarit en marche |
| Matière | Cotte de mailles d'acier sur cadre de fer, sans porte, plancher à charnière |
| Cotes (mm) | 800 × 800 × 2 600 ; 90 kg |
| Liaison | Deux tourillons sur deux chaînes à maillons de 200 ; roues de tête à 16 dents |
| Mouvement | Reste droite en passant la tête et le pied |
| Usure visible | Plancher poli par les pas pressés, montant droit lustré par les mains |
| Son | Cliquet d'anti-recul, régulier |
| Défaillance | Cage qui se coince de travers au retournement : la chaîne s'arrête sur sa goupille de sécurité |

La plaque dit : « 200 KG. UN SEUL. SAUTE OU ATTENDS. »

### VIL-TRANS-ASC-05 Monte-rouleurs
| Champ | Valeur |
|---|---|
| Fonction | Hisser tramways, fiacres et dameurs de l'Étage de Cendre aux Presses, 25 m |
| Matière | Plateau de poutres d'acier, contrepoids de fonte, deux crémaillères |
| Cotes (mm) | 16 000 × 3 500 ; 30 t utiles ; contrepoids 21 t (plateau 6 t plus demi-charge) |
| Liaison | Pignons z 14 module 20 sur les crémaillères, arbre commun sous le plateau |
| Mouvement | 0,1 m/s, plus de 4 minutes par montée |
| Usure visible | Graisse noire sur les montants, plateau marqué de ceintures de roues |
| Son | Choc de dent tous les 0,63 s |
| Défaillance | Charge trop à gauche : un pignon force, l'arbre se tord, le plateau reste en biais |

Déséquilibre maximal 15 t, soit 14,7 kW utiles et 18 kW au moteur. Il sert aussi la [voirie](../../bestiaire/rouleurs/rouleaux-et-balayeuses.md), qui paie la montée en balayant le quai.

### VIL-TRANS-ASC-06 Escalier à paliers de poste
| Champ | Valeur |
|---|---|
| Fonction | Laisser monter à pied, et vendre la vapeur en chemin |
| Matière | Limons de fer, marches de tôle larmée, garde-corps de tubes |
| Cotes (mm) | Marche 180 de haut, 300 de profondeur, 1 800 de large ([STRU-08](../architecture/structures-et-passerelles.md)) ; palier tous les 12 m de dénivelé dans les Presses (local) |
| Liaison | Rivé aux façades et aux piles |
| Mouvement | Aucun |
| Usure visible | Deux ornières dans les marches, à l'écartement d'une paire de sabots |
| Son | Martèlement, soufflets à bout de course |
| Défaillance | Marche percée de rouille : une plaque de tôle posée dessus, qui glisse |

Le [palier à poste](../strates/presses.md) interrompt les 250 marches des Presses. Un porteur peut en sauter deux, pas trois : à 39 m ses cuves sont vides, et un palier occupé l'oblige à attendre debout.

### VIL-TRANS-ASC-07 Parachute à mâchoires
| Champ | Valeur |
|---|---|
| Fonction | Arrêter une cage si le câble ou la chaîne lâche |
| Matière | Mâchoires d'acier denté, ressort à lames, câblette de déclenchement |
| Cotes (mm) | Mâchoires 120 ; course 15 ; déclenchement à 2 m/s (local) |
| Liaison | Sous chaque voiture et sous le plateau |
| Mouvement | La câblette tendue tient les mâchoires ouvertes ; molle, elles mordent |
| Usure visible | Morsures datées à la craie sur la voie |
| Son | Un coup de canon puis un long crissement |
| Défaillance | Ressort fatigué : les mâchoires glissent sur la graisse |

## 4. Montage, dans l'ordre

1. Ancrer la rampe ou les montants sur les structures des strates.
2. Poser voies et crémaillères au niveau à eau.
3. Monter poulie, frein et régulateur, sans câble, et vérifier la chute des boules à la main.
4. Passer les câbles, voitures calées au milieu.
5. Raccorder conduite haute, bâche de pied, vannes.
6. Essai à pleine charge de gueuses, câblette coupée exprès : le parachute doit mordre.

## 5. Pannes et réparation de fortune

Condensats taris parce que le [Vannier](../../bestiaire/ordre-et-police/vannier.md) a coupé le quartier d'en haut : des porteurs montent des seaux de neige, payés au seau, et la Goutte fait deux voyages par heure. Câble effiloché : on retire une voiture et l'autre roule seule sur treuil à main. Chaîne de chapelet rompue : un maillon boulonné, puis service à demi-charge. Frein gelé : une lampe à huile sous le tambour, surveillée, jamais laissée.

## 6. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : chaîne, crémaillère, marches répétées avec trois variantes d'usure (R-P04).
- Une seule courbe pilote les deux voitures de la Goutte ; niveau d'eau visible à une glace de jauge sur chaque flanc.
- Chapelet : cycle bouclé de 10 s par cage, passagers décalés (R-D03).
- Plan : deux voitures se croisent, l'une dégoulinante et vide, l'autre sèche et bondée.

## 7. Un détail qui raconte

Au guichet haut de la Goutte, un tarif émaillé dit 0,3 th la montée et rien pour la descente. En dessous, à la pointe : « descendre 0,1 quand l'eau manque ». Personne ne l'a effacé depuis la Grève des Chauffes de 91 (local), parce que personne ne sait si le Vannier recommencera.
