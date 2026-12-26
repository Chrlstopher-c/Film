# SOC-ECO-NOIR Marché noir

Sous-système : [économie de la dette](README.md). Constantes : K-A01, K-A04, K-A07, K-A09, K-E01, K-E02, K-H09, K-M06, K-V04. Règles : R-M01, R-M08, R-M10, R-S02, R-S03, R-F02, R-A03, R-V04.

## Fonction

Vendre ce que le livret ne verra pas : vapeur sans poinçon, pièces sans tampon, trous rebouchés. Les endettés n'ont pas de jetons (K-A03) : ils paient en burettes, en boulons tenus ou en heures.

## Principe et calcul

**Le chaudron de nuit.** Un seau de 5 kg (1,5 th, K-A09) porte 150 MJ à 30 MJ/kg (local). Une petite chaudière de 37 % en met 55 dans l'eau, et chaque kilo de vapeur à 16 bar en demande 2,75 : **20 kg** par nuit de 10 h. Vendu 0,7 th l'injection, le seau rend 14 th, soit 12,5 th nets. Un chaudron de 120 th (local) est payé en dix nuits.

**Pourquoi on n'achète qu'une injection par jour.** Chaque injection achetée au noir est 1 th que le livret n'inscrit pas. Avec une par jour, le solde passe de −1,6 à −0,6 th (K-A07). Avec deux, la dette baisserait de 0,4 th, et un livret qui baisse attire les peignes le jour même (R-S03). La rue a sa règle : une, jamais deux.

**Pourquoi la Compagnie chasse le chaudron plus que le collier.** La vapeur volée sur une Veine est portée en perte de ligne et répartie entre les livrets du secteur ([comptage](../../energie/reseau-vapeur/comptage.md)) : la Fonderie ne perd rien. La vapeur d'un chaudron ne passe par aucun de ses compteurs : 20 kg par nuit sont 20 th qu'elle ne vendra pas. Elle affiche : « UNE CHAUDIÈRE CACHÉE : LE PALIER SAUTE. » Sur ce point elle a raison. Un réservoir de 20 L d'eau à 201 °C qui s'ouvre libère trois fois l'énergie d'un accumulateur de gabarit (K-E01).

**Les pièces.** Une greffe tamponnée coûte la pièce, 5 th de tampon et la pose. Sans tampon, le marché demande environ la moitié ([barème](therme-et-prix.md)), et le porteur risque la refonte.

## Pièces

### SOC-ECO-NOIR-01 Chaudron de nuit

| Champ | Valeur |
|---|---|
| Fonction | Faire de la vapeur à 16 bar hors compteur |
| Matière | Tôle d'acier rivée, foyer de brique, soupape à levier et poids |
| Cotes (mm) | Corps Ø 300 × 450, paroi 4, rivets Ø 6 (K-M06) ; 40 kg |
| Liaison | Posé sur trois pieds de fonte, raccord à étrier vers le bec |
| Mouvement | Soupape qui se soulève et retombe, aiguille qui monte |
| Usure visible | Cercle de cendre au sol, tôle bleuie au-dessus du foyer |
| Son | Ronflement bas, goutte du purgeur, sifflet de la soupape |
| Défaillance | Niveau d'eau bas : la tôle rougit et s'ouvre |

Cinq questions (R-M01). Source : charbon, 0,5 kg à l'heure. Transformation : foyer de 4,2 kW, eau en vapeur. Mouvement : soupape et jet à l'injection. Rejet : fumée dans le conduit du palier, cendre au seau. Entretien : le vendeur, qui rode le clapet chaque semaine. La paroi travaille à 56 MPa (15 bar effectifs sur Ø 300 et 4 mm), et le manomètre et le purgeur ne sont jamais vendus à part (R-M10).

### SOC-ECO-NOIR-02 Bec d'injection de fortune

| Champ | Valeur |
|---|---|
| Fonction | Relier le chaudron à la bouche d'un accumulateur |
| Matière | Tube d'acier, bague de bronze, étrier à vis |
| Cotes (mm) | Tube Ø 12 × 1 100 ; étrier de 60 ; poignée garnie de laine de laitier |
| Liaison | Étrier serré à la clé sur la bouche, à la place de la [lance du poste](../../energie/poste-de-recharge/bras-d-injection.md) |
| Mouvement | Trois tours de vis, puis robinet ouvert par quarts |
| Usure visible | Filets écrasés, bague rayée, trace de calcaire |
| Son | Sifflement de fuite tant que l'étrier n'est pas à fond |
| Défaillance | Étrier qui glisse : jet brûlant sur la hanche du client |

Aucun verrou à genouillère : le vendeur tient le tube à la main pendant la charge. Avant de desserrer, on purge (R-M10).

### SOC-ECO-NOIR-03 Rond rebrasé

| Champ | Valeur |
|---|---|
| Fonction | Retirer une injection du livret |
| Matière | Confetti de cuivre, brasure d'argent et de laiton |
| Cotes (mm) | Disque Ø 2 × 0,3, 8 mg |
| Liaison | Brasé à la lampe sur la feuille, poli au brunissoir |
| Mouvement | Aucun |
| Usure visible | Anneau plus clair à la lampe rasante |
| Son | Muet ; le peigne passe sans s'accrocher s'il est bien fait |
| Défaillance | Disque trop épais : une bosse que le doigt de porcelaine sent |

Les confettis viennent du godet des postes, d'où manquent toujours quelques grammes. Tarif : 0,3 th le rond. On ne rebouche que les ronds et les carrés, jamais les fentes : au jour 20, la carte du Compte en attend vingt exactement.

### SOC-ECO-NOIR-04 Genou au matricule limé

| Champ | Valeur |
|---|---|
| Fonction | Remplacer une articulation sans passer par l'atelier |
| Matière | Genou de série VII, laiton et acier, matricule meulé puis brûlé |
| Cotes (mm) | Celles de la série ; on contrôle à la jauge |
| Liaison | Quatre boulons à têtes carrées (K-M05), démontable (R-M08) |
| Mouvement | Flexion à huile de 80 bar (K-H01) |
| Usure visible | Facette plate à la place du numéro, huile d'une autre teinte |
| Son | Un clic sec aux deux premières heures, le temps du rodage |
| Défaillance | Flexible d'origine abîmé : il perd ses 1,4 L (K-H09) en marchant |

Genou au numéro : 18 th ; limé : 6 th (cote de Treize-Treuils, ECM-COR). La [greffeuse](../personnages/la-greffeuse.md) pose les deux, et fait payer le second moins cher à la pose parce qu'il lui coûte plus de risque.

### SOC-ECO-NOIR-05 Étal à double fond

| Champ | Valeur |
|---|---|
| Fonction | Vendre burettes devant, pièces dessous |
| Matière | Tréteaux de fonte, plateau de tôle à coulisse, plaque d'essai sur braise |
| Cotes (mm) | 1 400 × 600 ; caisson de 120 sous le plateau |
| Liaison | Coulisse retenue par une goupille glissée dans un pied |
| Mouvement | Le plateau s'écarte de 400 mm quand la goupille sort |
| Usure visible | Glissière polie, pied avant rayé par la goupille |
| Son | Raclement de tôle, puis le couvercle qui retombe |
| Défaillance | Coulisse grippée de givre : le client repart sans sa pièce |

Mahaut le tient au [marché d'huile et de charbon](../../ville/vie-de-rue/marches-huile-et-charbon.md). On l'appelle Double-Fond depuis qu'un soir de Purge son plateau s'est ouvert seul et a lâché onze spiraux devant une borne. Elle a dit les avoir trouvés, puis a réclamé le douzième au postier.

### SOC-ECO-NOIR-06 Tringle de prix

| Champ | Valeur |
|---|---|
| Fonction | Négocier sans prononcer un chiffre |
| Matière | Tringle de fer, bouchon de burette en bronze |
| Cotes (mm) | Ø 16 × 800, pendue à 1 200 du sol |
| Liaison | Deux crochets au montant de l'étal |
| Mouvement | Coups frappés au bouchon |
| Usure visible | Deux zones brillantes, haute pour le vendeur, basse pour le client |
| Son | Un long par therme, un bref par dixième |
| Défaillance | Coup mal entendu : la vente se fait au prix le plus haut |

Les coups du [vannier](../../bestiaire/ordre-et-police/vannier.md) sont exclus du code : les imiter fait accourir tout le quartier.

## Ordre d'une vente de nuit

1. Le client accroche une burette vide à l'étal : il veut de la vapeur.
2. Mahaut frappe le lieu et le prix sur la tringle.
3. Au palier désigné, le chaudron est allumé depuis deux heures.
4. Le client paie avant la vis, en boulons ou en clés prêtées.
5. Purge du bec, dévissage, seau de cendre vidé dans la neige.

## Pannes et réparation de fortune

- **Soupape collée** : on tire le levier avec une chaîne, de derrière le mur.
- **Niveau perdu** : on éteint à la cendre, jamais à l'eau sur la tôle rouge.
- **Rond qui se décolle** : le porteur le maintient d'un doigt jusqu'au lendemain et le fait rebraser. S'il est peigné avant, il est pris.

Les [Souffleurs](../factions/souffleurs.md) donnent de la vapeur à ceux qu'ils cachent et la refusent à qui veut la revendre.

## Pour la 3D

- Générateurs : chaudron rivé, tube à étrier, étal à coulisse, livret à disques brasés.
- Détail : anneau clair du rebrasage à 10 cm ; cercle de cendre à 10 m dans la neige (K-V04).
- Animation : poids de soupape qui tressaute à 3 Hz, purge en filet de vapeur, plateau qui glisse de 400 mm.

## Un détail qui raconte

Mahaut ne loue jamais un chaudron à qui loge seul. Il faut un voisin derrière la cloison, assez près pour entendre la soupape et assez endetté pour ne rien dire. Elle demande son matricule et frappe deux fois sur son mur avant d'allumer.
