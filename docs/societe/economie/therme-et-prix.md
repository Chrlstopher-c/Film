# SOC-ECO-THE Therme et prix

Sous-système : [économie de la dette](README.md). Constantes : K-A01 à K-A09, K-E03, K-E04, K-E10, K-N01, K-N02, K-M06, K-M07, K-P07, K-P08. Règles : R-S01, R-S03, R-D06, R-F01, R-F02, R-F12, R-A04, R-A06.

## Fonction

Le therme mesure tout ce qui se paie. Il est gagé sur 1 kg de vapeur au poste (K-A01). La liste ci-dessous est la référence des prix de la rue : les affiches, les plaques de borne et le jeu la lisent (R-F12).

## Principe et calcul

**Ce qu'achète un therme.** Le poste facture 1 kg et en livre 0,76 utiles (K-P08), qui rendent 26,6 Wh de travail (K-E04). Le kilowattheure de force coûte donc 37,6 th. Par la batterie, 300 Wh coûtent 2 th (K-E10, K-A05), soit 6,7 th le kilowattheure, cinq fois et demie moins. La pointe de 600 W (K-E05) ne vient pourtant que de la vapeur.

**Ce qu'il coûte à la Fonderie.** La Chaudière-mère tire 1 800 t de vapeur de 240 t de charbon (K-N01, K-N02), soit 7,5 kg par kilogramme. Au carreau, la houille vaut environ 200 th la tonne (local). Le kilo de vapeur vendu 1 th a brûlé 133 g de charbon, soit 0,027 th : il est revendu trente-sept fois la houille qu'il a coûtée. La Compagnie répond qu'il porte aussi les conduites, l'eau adoucie et 77 800 postiers (K-P07). C'est exact, et aucune affiche ne chiffre la part de chacun.

**Pourquoi on ne se chauffe pas au charbon.** Un seau de 5 kg donnerait, à la Chaudière, 37 kg de vapeur pour 1,5 th. Au détail, la tonne revient à 300 th, contre 200 au carreau : la différence paie portage et braisage. Une coque ou un atelier de compagnie paie au carreau ; seul l'indépendant paie au détail. Un accumulateur ne brûle rien : il reçoit de la vapeur faite ailleurs. Celui qui voudrait la faire chez lui a besoin d'une chaudière, et la détenir vaut saisie au nom de la loi sur le stockage de vapeur. D'où les files au poste et les chaudrons cachés du [marché noir](marche-noir.md).

**Tarif d'atelier.** Prix = 0,5 th de tampon + 1 th par quart d'heure d'ajusteur + pièce (barème de la [fiche des pannes](../../automate/entretien-et-pannes/catalogue-des-pannes.md)). L'heure de l'ajusteur est donc facturée 4 th, alors que sa journée de 12 h lui est inscrite 14 th, soit 1,17 th l'heure. Douze heures de pose facturées 48 th laissent 34 th à la Fonderie. Sans tampon, la rue demande environ la moitié.

## Le barème

La dernière colonne divise le prix par le solde de 1,6 th (K-A07) : des jours de dette. La source nomme la fiche d'origine ; « local » désigne un prix créé ici.

| N° | Article | th | Jours de solde | Source |
|---|---|---|---|---|
| | **Chaleur et abri** | | | |
| 1 | Injection (1 kg facturé) | 1 | 0,6 | K-A04 |
| 2 | Échange de caisse | 2 | 1,2 | K-A05 |
| 3 | Injection sans poinçon, aux Purges | 1,5 | 0,9 | FRO-CON |
| 4 | Injection des Colliers | 0,7 | 0,4 | CRI-BAN-03 |
| 5 | Alcôve chauffée aux Presses, la nuit | 2 | 1,2 | K-A09 |
| 6 | Seau de charbon lavé, 5 kg | 1,5 | 0,9 | K-A09 |
| 7 | Louche d'eau de tête tiède | 0,1 | 0,1 | Étage de Cendre |
| 8 | Couverture de laitier neuve | 45 | 28,1 | VIE-LOGIS-04 |
| 9 | Montée d'ascenseur | 1 | 0,6 | BES-FIX-ASC |
| | **Entretien du corps** | | | |
| 10 | Burette d'huile de 100 mL | 0,4 | 0,2 | K-A09 |
| 11 | Pot de graisse de 250 g | 1 | 0,6 | AUT-ENT-GRAIS |
| 12 | Tampon de réparation | 0,5 | 0,3 | AUT-ENT-PANNE |
| 13 | Quart d'heure d'ajusteur | 1 | 0,6 | AUT-ENT-PANNE |
| 14 | Clé carrée de 9 mm neuve | 2 | 1,2 | local |
| 15 | Rivet Ø 6 posé au coin de rue, sans tampon | 0,3 | 0,2 | local |
| 16 | Soupape rodée, tarée, plombée | 3,5 | 2,2 | AUT-ENT-PANNE |
| 17 | Rivet d'accumulateur vidé et maté | 7,5 | 4,7 | AUT-ENT-PANNE |
| 18 | Soufflet de détendeur | 12,5 | 7,8 | AUT-ENT-PANNE |
| 19 | Élément de batterie | 22,5 | 14,1 | AUT-ENT-PANNE |
| 20 | Paliers de tronc alésés en ligne | 28,5 | 17,8 | AUT-ENT-PANNE |
| | **Pièces au barème des ateliers** | | | |
| 21 | Doigt | 6 | 3,8 | TRA-ACC-06 |
| 22 | Optique | 40 | 25 | TRA-ACC-06 |
| 23 | Avant-bras | 90 | 56,2 | TRA-ACC-06 |
| 24 | Chemise de tête | 140 | 87,5 | TRA-ACC-06 |
| 25 | Accumulateur | 260 | 162,5 | TRA-ACC-06 |
| 26 | Droit de tampon d'une greffe | 5 | 3,1 | POL-IMP-03 |
| 27 | Came de geste gravée | 35 | 21,9 | TRA-APP |
| | **Dette et travail** | | | |
| 28 | Corps de série VII, dette de naissance | 4 200 | 2 625 | K-A08 |
| 29 | Intérêts du corps, par jour | 3 | 1,9 | K-A06 |
| 30 | Journée de 12 h inscrite | 14 | 8,8 | K-A03 |
| 31 | Jour sans journée, abrité | 9 | 5,6 | TRA-CHOM |
| 32 | Corps de postier | 38 000 | 23 750 | ENE-POSTE-POS |
| | **Amendes** | | | |
| 33 | Seuil sous la bague de cendre | 40 | 25 | ENE-FLUX-CENDRE |
| 34 | Plomb de passage rompu | 12 | 7,5 | FRO-DOU-03 |
| | **Visites** | | | |
| 35 | Visite de suspension, par l'agent | 6 | 3,8 | SOC-LOI-CODE-04 |
| 36 | Minute d'arrêt au-delà des quatre | 0,1 | 0,1 | SOC-LOI-CODE-02 |
| | **Rue, courrier, salles** | | | |
| 37 | Tronçon de tube pneumatique | 0,5 | 0,3 | COM-TUB |
| 38 | Place de théâtre aux Arcades | 3 | 1,9 | SPE-THE-06 |
| 39 | Banc à dossier chauffant | 8 | 5 | SPE-THE-06 |
| 40 | Tabouret de lunette, l'heure | 1 | 0,6 | VIE-LOIS-04 |
| 41 | Bague contre l'arrêt | 1,5 | 0,9 | CRO-SUPER |
| | **Sans tampon (voir marché noir)** | | | |
| 42 | Genou de série VII au matricule | 18 | 11,2 | ECM-COR-02 |
| 43 | Le même, matricule limé | 6 | 3,8 | ECM-COR-02 |
| 44 | Spiral de régulateur | 60 | 37,5 | ECM-COR |
| 45 | Batterie d'occasion | 90 | 56,2 | ECM-COR |
| 46 | Rançon d'un enlèvement | 60 | 37,5 | CRI-BAN-01 |
## Pièces

### SOC-ECO-THE-01 Jeton d'un therme

| Champ | Valeur |
|---|---|
| Fonction | Payer comptant : affranchis (2 %, K-A02), étrangers, fraude |
| Matière | Laiton 70/30 (K-M07), frappé à la cheminée |
| Cotes (mm) | Ø 28 × 2,5 ; 13 g ([trieur du guichet](../../energie/poste-de-recharge/caisse-et-livret.md)) |
| Liaison | En rouleau dans un godet de ceinture à couvercle |
| Mouvement | Roule dans la rampe, pèse sur le fléau, tombe au coffre |
| Usure visible | Cheminée effacée au pouce, poinçon de strate encore net |
| Son | « Ting » franc ; fourré au plomb, un coup mat |
| Défaillance | Faux : la frappe passe, la balance refuse, le porteur est signalé |

Un endetté qui en sort un à la buvette attire un huissier : ses 14 th ne lui sont jamais versés (K-A03).

### SOC-ECO-THE-02 Tableau de tarif de borne

| Champ | Valeur |
|---|---|
| Fonction | Afficher le prix légal au-dessus du guichet |
| Matière | Tôle de fer émaillée, chiffres à crochets |
| Cotes (mm) | 600 × 400 ; chiffres de 90 |
| Liaison | 4 rivets Ø 6 (K-M06) sur la façade de fonte |
| Mouvement | Les chiffres se décrochent quand un arrêté les change |
| Usure visible | Crochet du « 1 » soudé par la rouille, émail jauni autour |
| Son | Cliquetis de tôle quand la soupape du poste décharge |
| Défaillance | Chiffre volé : le postier repeint à la main, on conteste |

Texte du tableau : « UN KILO : UN THERME. LIVRET EN MAIN. » La plaque dit « un kilo » et tait les 0,24 kg perdus en purge et en réchauffage de la lance (R-A06), que l'article 5 du [Code de la chaleur](../lois-et-propagande/code-de-la-chaleur.md) laisse à la charge du corps. La lance est froide à chaque client, et c'est le client qui la réchauffe.

### SOC-ECO-THE-03 Mesure plombée de burette

| Champ | Valeur |
|---|---|
| Fonction | Fixer le volume vendu 0,4 th (K-A09) |
| Matière | Gobelet de fer-blanc à fond serti, plomb au bord |
| Cotes (mm) | Intérieur Ø 50 × 51, soit 100 mL |
| Liaison | Chaînette au comptoir de l'huilier |
| Mouvement | Plongé, rasé à la lame, vidé dans la burette du client |
| Usure visible | Fond repoussé à la bille : 10 mm volent 20 mL |
| Son | Glouglou bref, puis choc sur le comptoir |
| Défaillance | Plomb refondu : la mesure est fausse et passe pour juste |

### SOC-ECO-THE-04 Seau plombé

| Champ | Valeur |
|---|---|
| Fonction | Vendre 5 kg de charbon à manger pour 1,5 th (K-A09) |
| Matière | Tôle rivée, anse de fer, pastille de plomb |
| Cotes (mm) | Ø 200 × 200, soit environ 6 L de grains |
| Liaison | Anse enfilée dans une chaîne d'étal, rendue contre le seau vide |
| Mouvement | Porté à l'anse, renversé au palier |
| Usure visible | Bord aplati, marques des locataires grattées l'une sur l'autre |
| Son | Grésil qui glisse, anse qui claque |
| Défaillance | Grains mouillés : le poids y est, le charbon non |

Retourné devant une porte, le seau vide est un signal de grève interdit depuis 91. La Fonderie les ramasse, et le propriétaire en rachète un plein pour ravoir une anse.

### SOC-ECO-THE-05 Fiche de loyer d'alcôve

| Champ | Valeur |
|---|---|
| Fonction | Compter les nuits dues à 2 th (K-A09) |
| Matière | Tôle émaillée, trous à fiches de laiton |
| Cotes (mm) | 120 × 80 ; 20 trous, un par jour de fournée |
| Liaison | Vissée au montant de la niche, à hauteur d'épaule |
| Mouvement | Une fiche enfoncée à chaque nuit comptée |
| Usure visible | Trous ovales, fiche manquante remplacée par un clou |
| Son | Déclic de la fiche dans son logement |
| Défaillance | Fiche ajoutée en trop : la nuit est payée deux fois |

Le logeur confronte la fiche à l'auget de condensat ([comptage](../../energie/reseau-vapeur/comptage.md)), qui bat 40 fois par nuit.

Une buvette fait aussi crédit à la craie, hors livret : c'est la seule dette de la ville qui s'efface.

## Montage dans l'ordre

1. La Compagnie décide un tarif et l'emboutit sur tôle ([affiches](../lois-et-propagande/affiches-emaillees-et-slogans.md)).
2. La plaque part par tube vers les chambres de vannes, puis aux postes.
3. Le postier décroche l'ancien chiffre, accroche le neuf, fait sonner sa cloche.
4. La salle du Compte refait ses cartes avant la clôture du jour 20.

## Pannes et réparation de fortune

- **Chiffre volé** : on affiche le précédent majoré, gravé à la craie.
- **Prix de l'injection contesté** : le client lit son manomètre de poitrine ([accumulateur](../../automate/energie-embarquee/accumulateur-vapeur.md)) devant témoins ; le postier ne peut pas rendre.

## Pour la 3D

- Générateurs : tôle émaillée à texte embouti réel (R-D06), jetons à usure graduée, mesure et seau tournés.
- Détail : poinçon de strate et crochets lisibles à 10 cm ; tableau lisible à 10 m.
- Animation : chiffre décroché en 1 s, gobelet rasé en 0,5 s, ardoise qui oscille sur son clou.

## Un détail qui raconte

Sous « UN KILO », sur la façade d'un poste des Presses, quelqu'un a rayé « 0,76 » à la pointe. Le postier repeint l'émail à chaque fournée. Le nombre reparaît au matin, à la même hauteur, avec le même sept barré.
