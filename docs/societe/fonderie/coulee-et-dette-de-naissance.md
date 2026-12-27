# SOC-FOND-COUL : Coulée et dette de naissance

[Fonderie](README.md) · [machines de la coulée](../../bestiaire/machines-de-la-coulee/README.md) · [livret](../economie/livret-et-calcul-de-la-dette.md)

## 1. Code
SOC-FOND-COUL.

## 2. Fonction
Faire d'une commande du Conseil un Ouvré debout, numéroté et débiteur, en lui disant d'abord qu'il est au chaud.

## 3. Principe et calcul
Le corps sort de la coulée endetté de son prix : 4 200 th en série VII (K-A08), plus 2 th de première eau (K-P08). Les ingénieurs de la compagnie situent son coût réel près de 900 th (local, [commerce des corps](../../economie-mondiale/commerce-des-corps-et-pieces.md)). Les intérêts seuls, 3 th par jour (K-A06), couvrent ce coût en 300 jours, avant le premier anniversaire de 400 jours (K-G02). Après un an de travail : 4 202 + 400 × 1,6 = **4 842 th** (K-A07).

Des 130 coulées du jour, 120 sortent de la salle de coulée et 10 grands corps de la fosse. Capacité de la salle (local), pour ses 120 :

| Poste de la chaîne | Capacité par jour | Marge |
|---|---|---|
| [Matrices](../../bestiaire/machines-de-la-coulee/matrice-de-coulee.md) : 4 × 40 grappes | 160 | 33 % |
| [Assembleuses](../../bestiaire/machines-de-la-coulee/assembleuse.md) : 12 couronnes × 12 montages en 24 h | 144 | 20 % |
| Coke des fours : 120 × 9 kg | 1,08 t | livré la veille |

Trois couronnes arrêtées et la halle tombe à 108 : la commande n'est plus tenue. La maison soigne donc ses Assembleuses mieux que ses mouleurs.

## 4. Unités P4

### SOC-FOND-COUL-01 Le bon de fournée

| Champ | Valeur |
|---|---|
| Fonction | Commander les corps d'une fournée de 20 jours |
| Matière | Plaque de cuivre percée, plombée |
| Cotes (mm) | 210 × 140 × 0,8 ; 36 cases : série, moule, nombre, acheteur |
| Liaison | Arrive par tube à la halle, se glisse dans un cadre à la porte |
| Mouvement | Un pion de laiton avance d'un trou par corps sorti |
| Usure visible | Rangée de trous élargie par le pion |
| Son | Clic du pion, que la halle entend à chaque premier tic |
| Défaillance | Pion oublié : on coule un corps de trop, qui part à l'exportation |

### SOC-FOND-COUL-02 La plaque de naissance N-1

| Champ | Valeur |
|---|---|
| Fonction | Attester la coulée : date, moule, campagne, rang, matricule |
| Matière | Fer-blanc embouti, bordure roulée |
| Cotes (mm) | 140 × 90 × 0,3 ; 29 g ; chiffres de 12 |
| Liaison | Vissée sous le capot de poitrine, à côté du poinçon de fratrie |
| Mouvement | Aucun |
| Usure visible | Buée et calcaire au bas, près de la cuve |
| Son | Vibre faiblement quand la soupape chante |
| Défaillance | Plaque d'un autre : deux frères se découvrent échangés au premier entretien |

En tête : le [blason](symboles-et-livrees.md) et « Vous êtes au chaud. » Le matricule est le rang de tirage sur la plaque-modèle ([noms et matricules](../../langues/noms-et-matricules.md)).

### SOC-FOND-COUL-03 La facture de naissance N-2

| Champ | Valeur |
|---|---|
| Fonction | Détailler le prix du corps, ligne par ligne |
| Matière | Fer-blanc embouti, deux trous d'anneau |
| Cotes (mm) | 180 × 250 × 0,3 ; lignes de 6 |
| Liaison | Premier feuillet relié au livret |
| Mouvement | Se tourne une fois |
| Usure visible | Coins cornés chez ceux qui refont l'addition |
| Son | Claquement de tôle mince |
| Défaillance | Aucune depuis 38 : l'addition tombe juste, c'est vérifiable et vérifié |

| Ligne (local) | th |
|---|---|
| Métal | 1 300 |
| Moulage et coulée | 520 |
| Usinage et montage | 640 |
| Accumulateur, batterie, multiplicateur | 890 |
| Régulateur et barillet | 250 |
| Huit cames de sortie, à 35 th | 280 |
| Matricule, plombs, livret | 20 |
| Garde de moule | 300 |
| **Total (K-A08)** | **4 200** |

La ligne « Métal » est au prix du neuf, même quand le laiton sort d'un corps rentré la cinquaine précédente. La facture ne ment sur aucun chiffre. Elle omet la provenance.

### SOC-FOND-COUL-04 Le bon de première eau N-3

| Champ | Valeur |
|---|---|
| Fonction | Inscrire les deux injections du remplissage à froid |
| Matière | Languette de cuivre rivée |
| Cotes (mm) | 120 × 40 × 0,5 |
| Liaison | Deux rivets de 3 au livret |
| Mouvement | Poinçonné par le contrôleur, trou rond par injection |
| Usure visible | Vert-de-gris léger, car on le signe au-dessus de la vapeur |
| Son | Deux coups de pointeau espacés d'un sifflement |
| Défaillance | Trou double : une injection comptée deux fois, contestable au Guichet pour 2 th |

La cuve entre vide. La remplir à 201 °C (K-E01) prendrait 1,86 kg de vapeur à 16 bar ; la Fonderie en facture deux injections, 1,52 kg utiles (K-P08). La cuve sort pleine aux quatre cinquièmes, et le nouveau paie la troisième à la borne en sortant.

### SOC-FOND-COUL-05 La lecture du matricule

| Champ | Valeur |
|---|---|
| Fonction | Être la première voix qu'entend le nouveau coulé |
| Matière | Porte-voix de laiton, carte de tôle aux trois phrases |
| Cotes (mm) | Pavillon Ø 160 ; carte 150 × 100 |
| Liaison | Tenu par le contrôleur, à 200 mm de la tempe |
| Mouvement | Le contrôleur s'accroupit à hauteur d'œil |
| Usure visible | Embouchure polie, carte que personne ne lit plus |
| Son | Voix basse, lente |
| Défaillance | Contrôleur enroué de vapeur : le coulé répète un matricule faux pendant des fournées |

Les trois phrases : « Sept, zéro, deux, neuf. Vous êtes au chaud. Vous devez 4 202 thermes. » Rien d'autre n'est autorisé. Rosalie Trémie ajoute deux coups sur la tôle.

### SOC-FOND-COUL-06 La carte de chauffe

| Champ | Valeur |
|---|---|
| Fonction | Envoyer son solde à chaque corps à chaque anniversaire de coulée |
| Matière | Fer-blanc, frappé d'un coup par poinçon et matrice |
| Cotes (mm) | 90 × 60 × 0,2 ; 8,4 g |
| Liaison | Portée par coursier, enfilée au fil de l'alcôve |
| Mouvement | Presse à came : moteur 90 tr/min, pignon 12 et roue 72, module 2, a = 84 (K-M01, K-M02), came à 15 tr/min |
| Usure visible | Bavures sur les cartes de fin de bande |
| Son | Un coup toutes les 4 s |
| Défaillance | Bande décalée : le solde d'un voisin sous votre matricule |

Il y a 1 372 000 endettés pour une année de 400 jours : 3 430 cartes par jour. La presse en frappe 10 800 en 12 heures. L'envoi est facturé 0,1 th (local), soit 137 200 th par an. Texte type : « 400 jours de chauffe. Solde : 4 842 th. Rentrez au chaud. »

## 5. Montage d'un débiteur, dans l'ordre
1. Bon de fournée dans son cadre ; braise au pied des coquilles.
2. Coulée, 36 min de cycle ; le matricule et « Propriété de la Fonderie » sortent du moule avec le métal (R-S02).
3. Décochage, puis montage sur la couronne, 2 h.
4. Cahier : huit cames de sortie (marcher, saisir, saluer, communes à la fratrie, et cinq gestes du métier commandé), le reste vierge ([graveuse](../../bestiaire/machines-de-la-coulee/graveuse-de-cames.md)).
5. Première eau, batterie, clé de 9 mm, 40 tours (K-E14).
6. Premier tic ; lecture du matricule.
7. Plaque N-1 vissée, facture et bon rivés au livret.
8. Sortie par la porte chaude, troisième injection à ses frais. Voir [petites coulées](../../bestiaire/gabarits/petites-coulees.md).

## 6. Pannes et réparation de fortune
Pièce ratée : au creuset, et rien n'est inscrit. Barillet cassé au quarantième tour : mort avant le premier tic, dette nulle faute de poinçon. Contrôleur absent : la halle attend, car nul ne doit entendre une autre voix d'abord ; le nouveau coulé perd 140 W (K-E08) tant qu'il attend. On lui passe la couverture de Rosalie.

## 7. Pour la 3D
Halles : couronnes en enfilade, sole à braise, cadre à pion (R-D02). Générateurs de tôles emboutissables avec chiffres en relief (R-P04). Cycles : premier tic à 2,5 Hz (K-C05), volets qui s'ouvrent un à un, contrôleur qui s'accroupit en 2 s.

## 8. Un détail qui raconte
Sous la ligne « Garde de moule, 300 », certaines factures portent un trait de pointe. C'est un coulé qui a cherché ce qu'il avait gardé.
