# Domaines du quartier : liste finale et règles communes

Quatre domaines, 56 pièces : [véhicules](vehicules/jeu.md), [organisations](organisations/jeu.md), [écosystème](ecosysteme/jeu.md), [économie](economie/jeu.md). Aucune pièce n'est modélisée, aucune règle n'est codée.
Essai : `node production/domaines/verifier.mjs` (noms, fiches, emprises, voies, passages de 1,2 m). `--tout` liste les défauts déjà présents dans `quartier.json`. `--rouler`, avec `node --experimental-strip-types`, fait passer une journée de trafic : les 25 trajets du jour aboutissent.

## Règles communes

**1. Deux bourses.** La Fonderie inscrit au livret, elle ne donne jamais de jeton. La rue paie en jetons. Un achat prend d'abord les jetons, puis le livret. Au-delà de 5 th de jetons, l'Huissier les entend.

**2. Pas de témoin, pas de suite.** Un geste compte si quelqu'un le voit à moins de 14 m, sans mur entre les deux. Œil de rue, Huissier ou Haie : amende ou encoche. Affilié d'une organisation : il marche jusqu'à son local, et la marque sur le corps change à son arrivée. On peut le suivre, le devancer, ou attendre que la rue soit vide.

**3. Une liste de fuites, un remède par tuyau.** Lierre (Capillaire) : le joueur serre le collier en 20 s. Veine : le réparateur, qui se fait collier. Artère : la colmateuse, et elle seule. La scolopendre refait la laine, jamais un jet. Le collier des Souffleurs est une fuite cachée : la Fonderie le scie.

**4. Un kilo perdu vaut un therme, et il a toujours un payeur.** La vapeur partie devient une ligne « perte » partagée entre les mille livrets du secteur (local). La croûte, elle, se facture au mur : 60 th le millimètre, entre ses cinq abonnés. Se taire coûte à tous, signaler coûte à quelques-uns.

**5. La rue est une file.** Personne ne double. Le joueur, la berline, la chèvre et la Haie peuvent chacun la fermer. Ce qui attend derrière arrive en retard : caisse, pli, porteuse, colmateuse, fourgon.

**6. Un corps arrêté a un délai.** 2 h 40 dehors à −9 °C, 3 h 20 dans un atelier à +25 °C (K-E09). Puis il gèle, puis le fourgon passe, puis un nouveau coulé prend l'alcôve.

**7. La vanne éteint dans l'ordre.** Lampes, postes, alcôves. Restent la porteuse, les braseros, les lanternes de seuil, les cuves pleines. La citerne vend l'eau, la balle des Souffleurs monte, les phalènes et les dormeurs vont vers la dernière rue chaude, l'huile renchérit.

**8. Tout compteur est un objet.** Contrepoids, aiguille, goupille, encoche, écrou, cadran. Aucune jauge d'organisation, aucune icône. Un seul endroit pour se peser : la bascule publique. L'agence classe des casiers, la modelerie mesure une plaque.

## Prix communs, en thermes

| Chose | Prix | Bourse | Source |
|---|---|---|---|
| Injection, échange de caisse | 1 ; 2 | livret ou jetons | K-A04, K-A05 |
| Porteuse, déplacement en plus du kilo | 0,4 | livret ou jetons | local |
| Nuit de rouleur ; alcôve | 4 ; 2 | livret | local ; K-A09 |
| Seau de 5 kg ; burette de 100 mL ; eau, un demi-litre | 1,5 ; 0,4 ; 0,1 au repère | jetons, puis livret | K-A09, arbitrages 2 et 8, `marche.json` |
| Fer ; laiton trié, le kilo | 0,6 au repère ; 2 | jetons reçus | POL-IMP-06 ; local |
| Seau de sel ; dix boulettes de noir | 0,2 ; 0,2 | jetons reçus | fiches des mousses et des phalènes |
| Portage de 100 kg | 0,8 | jetons reçus | local |
| Colis de Mahaut | 4 | jetons reçus | local |
| Caisse posée au râtelier ; quatre cales ; collier tenu | 0,1 ; 0,5 ; 2 | inscrit | local |
| Fuite signalée ; collier dénoncé | 0,2 ; 20 | inscrit | local |
| Visite de l'Huissier, une par jour au plus | 6 | livret | SOC-LOI-CODE-04 |
| Métal trouvé ; poche saisie | 3 ; 5 | livret | fiches |
| Berline bloquée 10 s ; collier desserré | 40 ; 40 | livret | local |
| Croûte grattée | 600 | livret | fiche des mousses |

## Une journée

| Heure | Ce qui passe |
|---|---|
| 2 h à 4 h | draisine ; étal de Mahaut ouvert depuis 22 h |
| 4 h 30 à 6 h 45 | fosse aux numéros, purges à 5 h, porte-corps à 5 h 10, porteuse à 5 h 30, premier marché |
| 7 h à 9 h | billes de la Commune à 7 h, Haie rue des Rivets à 8 h, chèvre et citerne à partir de 9 h |
| 10 h 40 | berline |
| 16 h 30 | berline au retour ; fourgon à 16 h 42, derrière elle sur la même voie |
| 17 h 30 à 19 h | porteuse, second marché, lâcher des phalènes à 18 h |
| 18 h à minuit | demi-nuit des Bras et mesure du Moule, une fois par cinquaine ; Haie à 20 h |
| 22 h à 5 h | dameur ; Lucien avance les goupilles ; la remise est pleine |

## Accord des voies

- Files de `trafic.ts` : `circuit(67.3, 27, 1)` à l'intérieur, `circuit(69.3, 28.7, -1)` à l'extérieur. Largeur admise : 1,7 m et 1,9 m. Les valeurs actuelles font toucher réverbères et postes. Pour un départ mobile, `sens` est le sens de cette fonction, ou le `dir` de la voie de tramway.
- Noms : la rue du Gel est à l'ouest (x = −69), la rue du Puisard à l'est (x = 69), comme au [plan de masse](../../docs/ville/quartier-des-trois-marteaux.md). `plan.ts` et les zones de `trafic.ts` disent l'inverse et sont à corriger.
- Deux lots se prennent entiers : `maison_de_la_grille`, `modelerie_premier_moule`, `soufflerie_de_laitier` ; `poste_de_la_haie`, `tour_tiede`.

## Ordre de fabrication

Une pièce ne part à l'atelier que si sa fiche P3 ou P4 existe. Manquent au moins : neuf rouleurs sur dix (le dameur a la sienne), la remise, le col.

| Rang | Pièce | Pr. | Lot | Domaine | Où on la voit | Avec |
|---|---|---|---|---|---|---|
| 1 | `halle_au_seau` | 1 | bâtiment | économie | sud-ouest du carrefour lourd, face à la chaussée | avec tableau_des_cours |
| 2 | `tableau_des_cours` | 1 | structure | économie | pignon de la halle, à 60 m du départ du joueur | dans la baie de la halle |
| 3 | `lierre_montant` | 1 | structure | écosystème | quatre venelles, chaussée, rue des Cornues | se raccorde à lierre_courant |
| 4 | `lierre_courant` | 1 | structure | écosystème | mêmes murs, au-dessus des têtes | les murs porteurs restent sans fenêtre basse |
| 5 | `triporteur` | 1 | créature | véhicules | file intérieure, à chaque poste | huit caisses masquables |
| 6 | `porteuse_de_vapeur` | 1 | créature | véhicules | file intérieure, col, postes | avec col_de_recharge |
| 7 | `loge_des_bras` | 1 | bâtiment | organisations | rue des Rivets, poutre au-dessus de la rue | remplace immeuble_a (40,6) |
| 8 | `pince_ouverte` | 1 | objet | organisations | bout de la poutre, et façade des Presses | avec loge_des_bras |
| 9 | `remise_rouleurs` | 1 | bâtiment | véhicules | rue du Puisard, noria de berceaux | remplace immeuble_c (72 ; 19,8) |
| 10 | `poste_de_la_haie` | 1 | bâtiment | organisations | fond de la rue des Rivets, tour-lanterne | lot indivisible avec tour_tiede |
| 11 | `tour_tiede` | 1 | bâtiment | organisations | rue du Puisard, panache visible des Presses | lot indivisible avec poste_de_la_haie |
| 12 | `haie_membre` | 1 | créature | organisations | six stalles, puis toute la rue à 8 h et 20 h | une pièce, six exemplaires |
| 13 | `agence_matricules` | 1 | bâtiment | organisations | angle Rivets et Puisard, tour ronde | remplace immeuble_b (57,8) |
| 14 | `modelerie_premier_moule` | 1 | bâtiment | organisations | fond de la rue des Cornues, trois regards allumés | lot de trois, à prendre entier |
| 15 | `soufflerie_de_laitier` | 1 | bâtiment | organisations | rue du Gel, balle au bout de la potence | même lot de trois |
| 16 | `maison_de_la_grille` | 1 | bâtiment | organisations | rue du Gel, trémie sur le toit | même lot de trois |
| 17 | `bascule_publique` | 1 | structure | économie | chaussée, sous le convoi | variante exacte de sol_chaussee |
| 18 | `comptoir_des_gages` | 1 | bâtiment | économie | bout est du quai, roue de 9,6 m au-dessus de l'eau | remplace immeuble_b (72 ; 56,8) |
| 19 | `fosse_aux_numeros` | 1 | bâtiment | organisations | quai ouest, trois arcs ouverts sur le canal | remplace entrepot_quai (−51,2) |
| 20 | `colmateuse` | 1 | créature | véhicules | sort de la remise à chaque trou de l'Artère | ses colliers servent la règle 3 |
| 21 | `dameur` | 1 | créature | véhicules | file extérieure, la nuit | derrière balayeuse |
| 22 | `chevre_a_vapeur` | 1 | créature | véhicules | échafaudage des Cornues | 1,7 m de large, pas plus |
| 23 | `col_de_recharge` | 1 | structure | véhicules | sous l'Artère, au coin des Rivets | le portique de artere_600 lui laisse z = −24,2 |
| 24 | `mousse_de_condensation` | 1 | objet | écosystème | cinq joints du lierre | échelle 0,55 à 1,55 |
| 25 | `phalene_a_chaleur` | 1 | créature | écosystème | en amas sur chaque fuite | vingt-quatre à l'écran |
| 26 | `lanterne_du_seuil` | 1 | objet | organisations | agence, Guichet, coulerie | seule lumière quand la dynamo s'arrête |
| 27 | `etal_au_seau` | 1 | objet | économie | quatre places de la halle | les quatre autres reprennent etal_huile et etal_pieces |
| 28 | `caissiere_aux_tubes` | 1 | créature | économie | centre de la halle | huit tubes vers les étals |
| 29 | `arbre_a_soupapes` | 1 | structure | écosystème | trois places des Presses | panache vu du puits |
| 30 | `filtreur` | 1 | créature | écosystème | deux bancs du canal | origine à la flottaison |
| 31 | `hampe_trois_points` | 1 | objet | organisations | devant la modelerie, les soirs de mesure | se porte à deux mains |
| 32 | `lucien_trente_neuf` | 1 | créature | organisations | passage de la tour tiède | avec regle_des_quarante |
| 33 | `tablier_manometre` | 1 | objet | organisations | potence de la tour, et sur les corps | deux emplois |
| 34 | `insignes_de_corps` | 1 | objet | organisations | sur tous les gabarits et le 0417 | sans placement : se porte |
| 35 | `collier_a_vis` | 1 | objet | organisations | sous l'Artère, près des Cornues | avec soufflerie_de_laitier |
| 36 | `moule_nid` | 1 | structure | écosystème | derrière l'Artère, deux exemplaires | la selle au rayon de l'Artère |
| 37 | `pince_nez` | 1 | créature | écosystème | au pied des nids | 12 cm |
| 38 | `regle_des_quarante` | 1 | objet | organisations | mur caché de la tour tiède | goupilles déplacées par le jeu |
| 39 | `berline` | 2 | créature | véhicules | voies du tramway, 10 h 40 et 16 h 30 | reprend le buste de dame_pendule |
| 40 | `porte_corps` | 2 | créature | véhicules | rue des Rivets, 5 h 10 | passagers : ouvre_serie_vii |
| 41 | `roue_de_pli` | 2 | créature | véhicules | file intérieure, toutes les 3 h | la plus rapide de la rue |
| 42 | `citerne` | 2 | créature | véhicules | file intérieure, bains, coupures | trois cuves debout |
| 43 | `scolopendre_de_conduite` | 2 | créature | écosystème | Artère, moitié sud | calorifuge seulement |
| 44 | `presse_a_paquets` | 2 | structure | économie | quai, entre pont et grue | bute le rail des grues |
| 45 | `guichetier_a_tiroirs` | 2 | créature | organisations | niche de façade de l'agence | avec agence_matricules |
| 46 | `ernestine_la_goutte` | 2 | créature | organisations | plafond de la loge | à côté de deux bras_de_forge existants |
| 47 | `cyprien_surcote` | 2 | créature | organisations | modelerie | seule |
| 48 | `plaque_sans_visage` | 2 | objet | organisations | fosse de la modelerie | seule |
| 49 | `goutteuse` | 2 | créature | écosystème | sous trois fuites | seule |
| 50 | `nichoir_de_laiton` | 2 | objet | écosystème | quatre murs de lierre | reçoit la pièce phalene |
| 51 | `etal_double_fond` | 2 | objet | économie | fond de la halle, 22 h à 4 h | replié le jour |
| 52 | `draisine` | 3 | créature | véhicules | voie du tramway, 2 h à 4 h | reprend demi_corps |
| 53 | `damase_contretemps` | 3 | créature | organisations | soufflerie | seule |
| 54 | `carcasse_rouleur` | 3 | objet | véhicules | quai est | six lots masquables |
| 55 | `champignons_de_cendre` | 3 | structure | écosystème | fond de la Nef II, deux colonies | la fiche les met surtout aux Galeries |
| 56 | `sceau_des_trente_et_un` | 3 | objet | organisations | maison de la grille | seule |

## Ce qui a été retiré ou refait

| Pièce | Décision | Raison |
|---|---|---|
| `volet_de_barrage` | retirée | même volet noir que celui du flanc de `haie_membre`, et la pile murale serrait la file de la chèvre |
| `gelivier`, `roue_de_debacle` | retirées | aucune règle ne s'en servait ; 9 et 18 cm, au sol ou sur l'eau noire |
| `champignons_de_cendre` | deux au lieu de quatre | la Nef II est pelée à chaque quart, seul le fond en garde |
| `comptoir_des_gages` | roue de 9,6 m au lieu d'une chaîne verticale | la remise, dans la même rue, montre déjà une noria ; le guichet est repassé du côté du pavé |
| `agence_matricules` | tour ronde à tambour au lieu d'une tour carrée à nacelles ; plus de pesée | trop proche du comptoir ; une seule bascule |
| `citerne` | trois cuves debout | même ombre que la porteuse de vapeur |
| `etal_au_seau` | quatre au lieu de huit | étals existants d'huile et de pièces entre eux |
| `lierre` et fuite de la halle | passés rue des Cornues, x de −61,8 à −55,8 | ils couvraient le tableau des cours |

## Déjà faux dans `quartier.json`

À reprendre dans `plan.ts`, hors de ce dossier : caisses et fûts en x = 7,2, z de 27,5 à 29,6, au milieu des deux files ; `tas_charbon` (−46,4 ; −29,6), 95 cm dans la file extérieure ; `chariot` (15 ; −25,5), 8 cm dans la file intérieure ; `poste_commun` (−65,8 ; −8), 15 cm dans la même file ; `tas_membres` (−9,6 ; −23,2), `brasero` (−36 ; −23,4) et (34 ; 31,4), pris dans des murs ; `immeuble_c` (−72 ; −19,8) et (−72 ; −38,28), 92 cm l'un dans l'autre.

Trois caisses de fer étaient déjà prises dans l'entrepôt remplacé et le restent dans nos pièces. L'essai les range parmi les défauts anciens, il ne les bloque pas. À déplacer avec la pose : (−53,31 ; 47,55), de 89 cm dans le pilier de `fosse_aux_numeros` ; (−27,49 ; 47,64) et (−27,39 ; 47,64), de 24 et 30 cm dans le mur sud de `halle_au_seau`.

L'essai `--rouler` suppose les axes proposés, les horaires ci-dessus et une levée de 2 minutes. Il ne simule ni la Haie en travers de la rue, ni un joueur qui bloque, ni les appels de la porteuse. Les emprises viennent des briefs : elles sont à remesurer sur chaque modèle livré.
