# BES-ORD-PELO Peloton de surveillance

Sous-système : [machines de l'ordre](README.md). Constantes : K-B02, K-E01, K-E03, K-M05, K-P02, K-E09, K-V05. Règles : R-B03, R-B04, R-B05, R-B08, R-M07, R-M09.

## 1. Nom, famille, code

Peloton de surveillance, six gabarits liés, code BES-ORD-PELO. On l'appelle « la Haie ». C'est une des rares formations où R-B04 autorise les silhouettes identiques : l'uniformité est son métier.

## 2. Métier, et pourquoi cette forme

Il contrôle les plaques, ferme une rue, tient des Ouvrés immobiles jusqu'à l'arrivée d'un Huissier ou du fourgon. Il n'a pas d'arme. Il lui faut avancer en ligne sans un mot, et aucune machine de ce monde ne parle à distance (R-M07) : les six sont donc liés par un arbre qui les traverse à la taille et leur impose le même pas. Il lui faut occuper l'espace : chacun porte un volet d'acier. Il lui faut affaiblir sans abîmer le métal, que la Fonderie compte récupérer : une longue gaffe ferme la vanne d'isolement de la cuve adverse (R-B03).

## 3. Silhouette

Six colonnes droites à intervalles égaux, réunies à mi-hauteur par une barre horizontale qui s'allonge et se plie dans les virages. Chacune porte devant elle une grande porte plate et, sur l'épaule, une perche plus haute qu'elle. Six jambes droites se lèvent ensemble, puis six gauches.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 1,95 m par membre ; ligne de 6 m |
| Masse | 210 kg par membre, dont 33 de volet (K-B02) |
| Puissance | 300 W en marche par membre |
| Vitesse | 0,98 m/s : pas de 0,65 m, 1,5 pas par seconde |
| Énergie | cuve de 14 kg d'eau (local) à 16 bar, soit 2,15 fois celle de K-E01 |
| Autonomie | 11 minutes de marche, 670 m ; debout immobile, des heures |

**Calcul (R-B08).** 210 × 9,81 × 0,975 × 0,15 = 301 W. Vapeur : 14 × 0,76 / 6,5 = 1,64 kg (K-E01, K-E03), soit 57 Wh, 11 minutes. Un gabarit commun tiendrait 5. La ronde va de poste en poste. À une borne unique, six arrêts de 4 minutes (K-P02) font 24 minutes, avec priorité sur la file.

## 5. Anatomie

### BES-ORD-PELO-01 Arbre de pas

| Champ | Valeur |
|---|---|
| Fonction | Imposer à six corps la même phase de marche |
| Matière | Tubes d'acier cannelés coulissants, doubles cardans, croisillons de bronze |
| Cotes (mm) | Ø 24 ; entre membres 900 à 1 500 ; 35° par cardan |
| Liaison | Traverse chaque bassin, entraîne la came de marche de chaque membre |
| Mouvement | Un tour par cycle de deux pas, 0,75 tour par seconde |
| Usure visible | Cannelures luisantes, graisse noire en bourrelets, soufflets de toile |
| Son | Battement sourd, deux fois par tour, audible dans le pavé |
| Défaillance | Croisillon grippé : la ligne boite d'un bout à l'autre |

**Pourquoi des cardans doubles.** Un cardan simple plié à 35° fait varier la vitesse de sortie de 0,82 à 1,22 fois celle d'entrée et décale la phase de 5,7°. Sur cinq intervalles, le dernier marcherait à contretemps. Deux cardans à fourches alignées, pliés du même angle, annulent l'écart. Ils permettent aussi 60° par intervalle, 30° par cardan : cinq intervalles d'arbre et les crochets des volets pour le sixième côté ferment un hexagone de 1,2 m de côté, 3,7 m² à l'intérieur. Quatre gabarits y tiennent serrés.

### BES-ORD-PELO-02 Goupille de rupture

| Champ | Valeur |
|---|---|
| Fonction | Céder avant que la chute d'un membre n'entraîne les cinq autres |
| Matière | Goupille de laiton, une de rechange sous capot |
| Cotes (mm) | Ø 4, en travers de l'arbre Ø 24 |
| Liaison | Manchon à l'entrée de chaque bassin |
| Mouvement | Casse net ; le manchon tourne à vide |
| Usure visible | Tronçons oubliés collés à la graisse |
| Son | Détonation sèche, puis un pas qui se désaccorde |
| Défaillance | Goupille de fer mise à la place : une chute couche toute la ligne |

Cisaillement double : C = A × τ × D = 12,6 mm² × 200 MPa × 24 mm = 60 N·m. Recaler un membre demande deux minutes à genoux. Les [Souffleurs](../../societe/factions/souffleurs.md) glissent des goupilles de fer dans les rechanges, pour que la première chute couche les six.

### BES-ORD-PELO-03 Volet-rempart

| Champ | Valeur |
|---|---|
| Fonction | Barrer la rue et arrêter le vent sur les compteurs |
| Matière | Tôle d'acier 2 mm, cornières rivetées, crochets de jonction |
| Cotes (mm) | 1 900 × 1 100 ; 33 kg |
| Liaison | Deux gonds sur le flanc gauche, roulette au bas |
| Mouvement | Pivote de 0 à 110° ; les crochets prennent le voisin |
| Usure visible | Rayures à hauteur de mains, affiches émaillées vissées dessus |
| Son | Claquement en chaîne, six coups en une seconde |
| Défaillance | Gond faussé : un jour de 20 cm, que les petites coulées connaissent |

Affiche vissée sur chaque volet : « CONTRÔLE DE CHAUFFE. RESTEZ TIÈDE, RESTEZ EN PLACE. » (R-D06)

### BES-ORD-PELO-04 Gaffe à volant

| Champ | Valeur |
|---|---|
| Fonction | Fermer à 2 m la vanne d'isolement d'une cuve |
| Matière | Tube d'acier à arbre tournant interne, couronne à quatre fentes, manivelle |
| Cotes (mm) | Longueur 2 200 ; couronne Ø 60 pour volant Ø 50 |
| Liaison | Fourche sur l'épaule droite, se prend à deux mains |
| Mouvement | Coiffe le volant et fait trois tours |
| Usure visible | Couronne ébréchée, poignée de manivelle polie |
| Son | Couinement, puis choc sourd au siège |
| Défaillance | Rayon tordu chez la cible : la couronne ne coiffe pas, il faut six mains |

La [vanne d'isolement](../../automate/vapeur-et-echappement/soupapes-et-purges.md) coupe la cuve du tronc sans la vider. La cible reste debout, chaude, parlante, et ses membres faiblissent à mesure que la distribution se vide. Le membre plombe le volant : le rouvrir soi-même est un délit. Jamais de purge : un jet à 201 °C abîme du métal appartenant à la compagnie.

### BES-ORD-PELO-05 Peigne à matricule

| Champ | Valeur |
|---|---|
| Fonction | Lire au toucher les quatre chiffres embossés d'une plaque de poitrine |
| Matière | Vingt-huit palpeurs d'acier à ressort, sept par chiffre, gaine de laiton |
| Cotes (mm) | 90 × 30 ; palpeurs Ø 1,5, course 2 |
| Liaison | Au bout d'un bras sortant à hauteur de la [plaque](../../automate/energie-embarquee/trois-cadrans-et-modes-degrades.md) |
| Mouvement | Se plaque, appuie, reste |
| Usure visible | Palpeurs inégaux, suie tassée entre eux |
| Son | Un crissement, puis vingt-huit petits déclics |
| Défaillance | Palpeur cassé : un 8 se lit 0, et l'on embarque un autre |

### BES-ORD-PELO-06 Bande des mandats

| Champ | Valeur |
|---|---|
| Fonction | Comparer la plaque lue à la liste du jour |
| Matière | Ruban de cuivre poinçonné, grille à tomber, timbre d'acier |
| Cotes (mm) | 800 mandats au pas de 6, soit 4,8 m |
| Liaison | Dans le dos du chef de ligne ; tringles depuis le peigne |
| Mouvement | La bande court à 0,5 m/s sous la grille, qui tombe quand les trous concordent |
| Usure visible | Ruban recoupé et ravivé au marteau, chiffres poinçonnés par-dessus d'anciens |
| Son | Glissement de métal, puis un coup de timbre ou rien |
| Défaillance | Ruban cassé : tout le monde passe jusqu'au soir |

Au pire, 4,8 / 0,5 = 9,6 secondes. La cible attend ces secondes le peigne sur la poitrine, sans savoir lequel des deux bruits viendra.

### BES-ORD-PELO-07 Lanterne à éclipses

| Champ | Valeur |
|---|---|
| Fonction | Signaler au loin l'appel d'un Huissier ou du fourgon |
| Matière | Lampe à incandescence 8 W, volet à came, lentille de verre |
| Cotes (mm) | Lentille Ø 120 ; mât 400 |
| Liaison | Sur le chef de ligne, câble de sa caisse |
| Mouvement | Volet battant selon une came choisie à la molette |
| Usure visible | Verre enfumé, molette aux crans usés |
| Son | Battement de tôle, à la cadence du message |
| Défaillance | Came folle : un faux appel fait venir le fourgon dans une rue vide |

Portée utile 200 m aux Presses, 90 m à l'Étage de Cendre (K-V05).

## 6. Expression (R-B05)

Canaux : la **cadence de l'arbre**, l'**angle des volets** (fermés, entrouverts, à plat), la **perche** haute ou abaissée, les **panaches** des six soupapes.

- **Peur** : les volets se resserrent et se chevauchent, le pas devient court, les panaches partent ensemble.
- **Joie** : à la relève, ils désengagent l'arbre et marchent quelques mètres chacun à son pas.
- **Fatigue** : les jambes des bouts traînent ; l'arbre gémit à chaque rattrapage.

## 7. Comportement, langage, vie sociale

Ils ne parlent que par coups sur les volets : un pour halte, deux pour fermer l'anneau. Le chef de ligne, au milieu, seul à porter la bande, donne le pas à la came maîtresse. Attelés jusqu'à douze heures, ils finissent par bouger ensemble une fois libérés. Ils sont endettés au même tarif que ceux qu'ils contrôlent. Les [foules](../../ville/vie-de-rue/foules-et-comportements.md) ne fuient pas : elles s'arrêtent, présentent la poitrine et attendent.

## 8. Trois individus

- **Aubin, troisième de file**, retient son volet d'un doigt d'écart devant les petites coulées. Ses cinq voisins le sentent à la barre et ne disent rien.
- **Mado Quatre-Goupilles** a cassé la sienne quatre fois en une saison, toujours dans la même rue. L'Étude a changé sa ronde sans demander pourquoi.
- **Le Chef Bastide** recopie de nuit les mandats sur la bande et, parfois, frappe un chiffre de travers. Il n'en a jamais parlé.

## 9. Pannes et mort

Gel des soufflets de cardan, goupille cassée, volet arraché par le vent. Privé de vapeur loin d'un poste, le peloton reste en ligne, debout, pendant que les cuves tiédissent, plus lentement que les 2 h 40 (K-E09) d'une cuve de 6,5 kg seule dans la rue. Un membre mort n'est pas détaché : les cinq autres le portent par l'arbre jusqu'à l'atelier, ses jambes traînant à la cadence.

## 10. Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) pour cardans, rivets, ressorts (R-P04). Cycles : une seule marche instanciée six fois en phase exacte, arbre piloté par contraintes ; fermeture en anneau ; chaîne des six claquements. Plan idéal : travelling à hauteur d'arbre le long de la ligne, puis recul qui découvre l'anneau fermé avec trois silhouettes à l'intérieur.
