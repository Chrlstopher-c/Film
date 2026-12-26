# BES-ORD-HUIS Huissier de chaleur

Sous-système : [machines de l'ordre](README.md). Constantes : K-B02, K-E09, K-E10, K-E13, K-H08, K-A05, K-A07, K-M01, K-M05. Règles : R-B03, R-B05, R-B08, R-M06, R-M07, R-M08, R-S02.

## 1. Nom, famille, code

Huissier de chaleur, gabarit de recouvrement, code BES-ORD-HUIS. Créé en 39 (local). On dit « le Guichet ». L'individu qui suit le héros a sa fiche : [l'Huissier](../../societe/personnages/l-huissier.md).

## 2. Métier, et pourquoi cette forme

Il exécute les saisies de l'[Étude](../../ville/interieurs/bureau-de-l-huissier.md) : il vérifie le [livret](../../societe/economie/livret-et-calcul-de-la-dette.md), ferme la vanne de nuque, retire la batterie, dresse le portrait. Tout découle de là (R-B03). Lire un livret demande un comptoir à la hauteur des mains d'un débiteur assis : sa bouche est un guichet. Fermer une vanne dans la nuque d'un Ouvré qui fait face demande de passer par-dessus lui : un col de cygne. Attendre des heures devant une alcôve sans rien dépenser demande trois appuis. Arriver sans être entendu interdit la vapeur : seul agent de l'ordre à jambes sans accumulateur, il marche à la batterie. Rien ne fume au-dessus de lui.

## 3. Silhouette

Un coffre étroit, plus haut qu'une porte d'alcôve, sur deux jambes grêles, avec une béquille qui descend derrière. Au-dessus, un long bras replié en crosse laisse pendre une mâchoire devant le coffre, à hauteur du regard. Aucune cheminée, aucun panache : dans une rue où tout fume, c'est le creux dans la vapeur qu'on remarque.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 2,05 m debout, 1,45 m jambes pliées ; coffre 420 × 300 mm |
| Masse | 165 kg (K-B02) |
| Puissance | 332 W électriques en marche, 12 W à l'arrêt |
| Vitesse | 1,1 m/s, ne court jamais |
| Énergie | deux caisses nickel-fer de 300 Wh (K-E10), en parallèle |
| Autonomie | 1 h 48 de marche, ou 50 h d'attente |
| Esprit | barillet de 30 h (K-E13) |

**Calcul (R-B08).** Marche : P = m × g × v × c, avec un coût de transport électrique c de 0,18 (local) : 165 × 9,81 × 1,1 × 0,18 = 320 W, plus 12 W d'organes, soit 332 W, ou 13,9 A sous 24 V. Une tournée type compte 1 h 15 de marche (5 km) et 10 h d'attente : 415 + 120 = 535 Wh sur 600. Il rentre avec 65 Wh.

## 5. Anatomie

### BES-ORD-HUIS-01 Guichet de poitrine

| Champ | Valeur |
|---|---|
| Fonction | Recevoir le livret, le percer, parler |
| Matière | Volet de laiton, tiroir d'acier, grille de fer, six anches de laiton |
| Cotes (mm) | Ouverture 220 × 60, à 1 050 du sol jambes pliées ; tiroir course 90 |
| Liaison | Coulisse vissée sur la façade ; poinçon sous le tiroir |
| Mouvement | Le volet monte, le tiroir sort, attend, rentre |
| Usure visible | Seuil du tiroir poli par les feuilles de cuivre, confettis dans la rainure |
| Son | Claquement du volet, puis une voix d'anches, basse et lente |
| Défaillance | Tiroir faussé : le livret reste coincé, et le débiteur ne peut plus prouver ce qu'il a payé |

### BES-ORD-HUIS-02 Compteur de dette

| Champ | Valeur |
|---|---|
| Fonction | Afficher la somme due, réglée avant de frapper à la porte |
| Matière | Six tambours de fer-blanc émaillé, roues de laiton, verre |
| Cotes (mm) | Tambours Ø 40 × 18 ; pignons 12 et 120, module 0,5, a = 33 (K-M01) |
| Liaison | Au-dessus du guichet, molettes sous un capot plombé |
| Mouvement | Le dernier chiffre avance pendant la visite, à mesure que les frais courent |
| Usure visible | Chiffre des milliers jauni : il bouge rarement vers le bas |
| Son | Un « clac » par unité |
| Défaillance | Report grippé : le total affiché est faux, et il fait foi |

Il affiche aussi ce qui est ajouté par la visite : 6 th de saisie (local) et 2 th d'échange de caisse pour ses propres jambes (K-A05). Le débiteur paie la marche de celui qui vient. À −1,6 th par jour (K-A07), ces 8 th représentent cinq journées de dérive.

### BES-ORD-HUIS-03 Col de cygne et pince de nuque

| Champ | Valeur |
|---|---|
| Fonction | Passer par-dessus l'épaule et fermer la vanne de nuque d'un quart de tour (R-M08) |
| Matière | Bras en tube d'acier, mâchoire à empreinte carrée interchangeable, bronze |
| Cotes (mm) | Portée 1 050 depuis l'épaule à 1 750 ; bras 2,6 kg, mâchoire 1,2 kg ; carré de 11 (local) |
| Liaison | Deux étages 12/48 et 12/60, module 1, a = 30 et 36 ; rochet de maintien |
| Mouvement | Se déplie en trois secondes, descend, tourne, remonte |
| Usure visible | Peinture usée au revers du col, mâchoire bleuie, six empreintes de rechange à la ceinture |
| Son | Cliquet lent ; un choc sourd au siège de la vanne |
| Défaillance | Empreinte usée qui ripe : il recommence, devant tout le monde, sans s'excuser |

**Calculs.** Moment à l'épaule : (1,2 × 1,05 + 2,6 × 0,5) × 9,81 = 25,1 N·m. Réduction 20:1 à 0,96 par engrènement : 1,36 N·m au moteur, 16 W à 0,6 rad/s. La vanne demande 6 N·m (local) sur un quart de tour en 1,5 s : 6 × 1,57 / 1,5 = 6,3 W, soit 9,4 J. La saisie d'un corps coûte moins qu'une seconde de sa propre marche.

Sur les corps de série VII, la vanne de nuque immobilise la [commande de marche](../../automate/vapeur-et-echappement/tuyauterie-du-cou.md) en position fermée : le ressort du [robinet de marche](../../automate/vapeur-et-echappement/distribution-et-tiroirs.md) fait le reste. La cuve reste pleine et chaude, l'esprit veille, le corps ne peut plus marcher. Tant que la batterie est là, il peut parler et bouger les doigts.

### BES-ORD-HUIS-04 Pince à batterie

| Champ | Valeur |
|---|---|
| Fonction | Extraire et emporter la caisse de 12 kg (K-E10) |
| Matière | Deux mors d'acier à crochets, vis à deux filets inverses au profil de 55° (K-M05) |
| Cotes (mm) | Vis Ø 10, pas 1,5 ; mors 160 × 40 |
| Liaison | Au bout d'un bras court sorti du flanc droit |
| Mouvement | Serre, soulève, rentre la caisse dans le bas du coffre |
| Usure visible | Mors rayés, crochets refaits à la forge |
| Son | Sifflement du petit moteur, puis le silence de la caisse débranchée |
| Défaillance | Moteur mort mors fermés : il porte la caisse jusqu'à l'Étude au bout du bras |

Angle d'hélice 3,0°, angle de frottement 9,6° : la vis est irréversible. Pour 1,2 N·m, F = T / (r × tan 12,6°) = 1 190 N. Un pincement d'Ouvré donne 140 N (K-H08). On ne lui reprend pas sa caisse.

### BES-ORD-HUIS-05 Patins sourds

| Champ | Valeur |
|---|---|
| Fonction | Marcher sans bruit sur la tôle et le pavé |
| Matière | Galette de laine de laitier sous cotte de mailles fine, semelle cloutée de plomb |
| Cotes (mm) | 280 × 140 × 35 |
| Liaison | Quatre vis à tête fendue sur la cheville |
| Mouvement | S'écrase de 8 à chaque pas |
| Usure visible | Mailles ouvertes au talon, laine qui sort en mèches |
| Son | Un froissement, audible à moins de 3 m |
| Défaillance | Plomb perdu : un tintement à un pas sur deux, et la rue le sait |

### BES-ORD-HUIS-06 Béquille de guet

| Champ | Valeur |
|---|---|
| Fonction | Fermer le trépied et couper les jambes |
| Matière | Tube d'acier à genouillère, sabot de bronze |
| Cotes (mm) | Longueur déployée 1 050, Ø 28 |
| Liaison | Axe sous le coffre, ressort de rappel, verrou à came |
| Mouvement | Tombe, se raidit au-delà du point mort ; les moteurs se coupent |
| Usure visible | Trois ronds d'usure devant les portes les plus visitées |
| Son | Un seul « toc » au sol : c'est le bruit qu'on apprend à craindre |
| Défaillance | Verrou usé : il s'affaisse lentement sur une jambe |

### BES-ORD-HUIS-07 Boîte à portraits

| Champ | Valeur |
|---|---|
| Fonction | Dresser l'image de l'insolvable, épreuve unique |
| Matière | Chambre de laiton, objectif à diaphragme, plaque de cuivre argentée |
| Cotes (mm) | Plaque 80 × 100 ; tirage 150 |
| Liaison | Niche à 1 600 du sol, derrière un volet |
| Mouvement | Le volet s'ouvre ; pose de 40 s (local) |
| Usure visible | Taches jaunes d'iode autour du tiroir |
| Son | Le déclic, puis le compte à voix basse |
| Défaillance | Plaque voilée : il faut revenir, et la visite est facturée deux fois |

La saisie précède le portrait : on ne bouge plus.

## 6. Expression (R-B05)

Canaux : le **volet du guichet** (entrouvert, ouvert, claqué), la **hauteur** (il plie les jambes pour mettre le tiroir à portée), la **cadence des tambours**, la **mâchoire** qui pend ou se range.

- **Peur** : le col de cygne se replie serré sur le dos, le guichet se ferme, la béquille reste levée pour pouvoir reculer.
- **Joie** : un dossier soldé. Les six tambours reviennent à zéro ensemble et il les laisse ainsi un moment avant de fermer.
- **Fatigue** : sous 100 Wh, il s'appuie aux murs et ne déplie plus entièrement les jambes.

## 7. Comportement, langage, vie sociale

Il frappe une fois. Il annonce le matricule, le montant, le motif inscrit dans le [code de la chaleur](../../societe/lois-et-propagande/code-de-la-chaleur.md), puis attend le livret. La saisie dure moins d'une minute. Il arrive aux heures du plan de coupure. Endetté lui aussi, ses saisies lui valent au livret des remises de 0,2 th (local), qui ne couvrent pas l'intérêt. Personne ne lui parle au poste ; le postier le sert sans un mot. Refuser à un Ouvré à terre la clé de remontage sur son ordre est la loi.

## 8. Trois individus

- **Onésime 3920** pose sa propre caisse de secours contre la porte des saisis quand il gèle. Il la note à son livret, pour qu'on ne puisse pas l'accuser de vol.
- **La Politesse** a fait changer ses anches pour parler plus doux. Ses saisis se débattent moins, l'Étude l'envoie donc chez les grands gabarits.
- **Barnabé Sans-Patin** a perdu un plomb de semelle en 93 et ne l'a pas remplacé. Il tinte dans la rue un pas sur deux et dit que c'est l'atelier qui tarde.

## 9. Pannes et mort

Givre dans le col de cygne : il reste déplié et doit marcher ainsi. Caisses à plat loin du poste : il tombe sur sa béquille, debout, et attend qu'on le porte ; les voisins passent. La pluie glacée dans le guichet soude le tiroir. Forcer ses tambours pour effacer un total est puni de refonte. Quand son barillet s'arrête, un confrère lui ferme la nuque dans les formes, dresse son portrait et remet son livret à l'Étude.

## 10. Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : trains module 0,5 et 1, tambours chiffrés, vis, mailles (R-P04). Cycles : marche lente à appui plat, flexion, chute de béquille, dépliage du col en trois temps, tiroir. Plan idéal : en intérieur, à hauteur d'alcôve ; le héros au premier plan, la porte entrouverte, et la mâchoire qui descend dans le champ par le haut avant qu'on ait vu le coffre.
