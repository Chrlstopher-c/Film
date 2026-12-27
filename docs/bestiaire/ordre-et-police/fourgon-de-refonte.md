# BES-ORD-FOUR Fourgon de refonte

Sous-système : [machines de l'ordre](README.md). Constantes : K-B04, K-B02, K-C01, K-E08, K-E09, K-E13, K-N02, K-V04, K-M01, K-A09. Règles : R-B03, R-B05, R-B08, R-M01, R-M10, R-S02, R-S03.

## 1. Nom, famille, code

Fourgon de refonte, rouleur conscient, code BES-ORD-FOUR. On l'appelle « le Tiède ».

## 2. Métier, et pourquoi cette forme

Il ramasse les morts froids et les insolvables saisis et les porte à la [presse de refonte](../machines-de-la-coulee/presse-de-refonte.md). Un corps sans vapeur ne monte pas tout seul : sa bouche est un tablier à maillons qui glisse dessous (R-B03). Il doit prendre jusqu'à 400 kg (K-B02) sans grue ni aide, et ne rien bosseler, car le métal se revend. Il les couche sur des berceaux à deux rangées, pour passer les rues. Il les pèse en montant, parce que la compagnie paie ses ateliers au poids. Sa chaudière est à l'avant : l'arrière est tout entier une bouche.

## 3. Silhouette

Un long coffre bas et arrondi sur six roues ferrées, une cheminée courte à l'avant, aucune ouverture sur les flancs. À l'arrière, une porte lourde qui monte dans ses glissières et un tablier plat qui sort jusqu'au pavé. Par temps de gel, ses flancs fument légèrement.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 6,4 m × 2,1 m × 2,6 m |
| Masse | 9 t à vide, 12,2 t avec huit grands gabarits (K-B04) |
| Puissance | chargé : 4 kW sur le plat, 17 kW en côte à 8 % |
| Vitesse | 1,5 m/s, 1,2 en côte |
| Énergie | foyer à charbon, 120 kg de soute, 600 L d'eau |
| Autonomie | environ 10 h, limitée par l'eau |

**Calcul (R-B08).** Chargé, à 12 200 kg. Roulement : F = 12 200 × 9,81 × 0,02 = 2,39 kN ; à 1,5 m/s et 0,85 de transmission, 4,2 kW. En côte à 8 % : 12 kN à 1,2 m/s, 16,9 kW. À 14 kg de vapeur par kWh (local) : 59 à 237 kg/h, soit 8 à 32 kg de charbon par heure (7,5 kg de vapeur par kg, comme K-N02). Les 600 L durent 10 h à 60 kg/h en moyenne.

**La chaleur perdue.** Flancs à 40 °C, 14 m², 10 W/m²K (local), air à −9 °C (K-V04) : 6,9 kW, autant que 40 gabarits au repos (173 W chacun à −9 °C, K-E08). La nuit, des insolvables sans alcôve se collent contre lui. Il attend qu'ils s'endorment ou qu'ils partent. Aucune règle ne lui dit lequel des deux attendre.

## 5. Anatomie

### BES-ORD-FOUR-01 Tablier avaleur

| Champ | Valeur |
|---|---|
| Fonction | Passer sous un corps couché et le tirer à bord |
| Matière | Maillons d'acier à crans, lèvre de bronze, deux chaînes, rouleaux |
| Cotes (mm) | Sorti 1 800, large 900 ; roue 72 dents et pignon 12, module 4, a = 168 (K-M01) |
| Liaison | Arbre pris sur la machine par embrayage à griffes |
| Mouvement | La lèvre glisse au sol, la bande tourne à 0,1 m/s |
| Usure visible | Lèvre affûtée par le pavé, peinture disparue, huile de corps dans les crans |
| Son | Raclement long, puis le cliquetis régulier des maillons |
| Défaillance | Maillon rompu : le corps reste à moitié dehors et la porte attend |

**Calcul.** Corps de 400 kg sur rampe à 15°, frottement 0,35 : F = 400 × 9,81 × (sin 15° + 0,35 × cos 15°) = 2,34 kN ; à 0,1 m/s, 234 W. Tambour de rayon 80 : 187 N·m, soit 32 N·m au pignon avec 0,96 de rendement.

### BES-ORD-FOUR-02 Porte à guillotine

| Champ | Valeur |
|---|---|
| Fonction | Fermer la bouche, sans moteur |
| Matière | Acier riveté 4 mm, deux contrepoids de fonte, chaînes, poulies, verrou |
| Cotes (mm) | 1 500 × 1 400 ; 70 kg ; contrepoids 2 × 32 kg |
| Liaison | Deux glissières boulonnées, frein à sabot |
| Mouvement | Monte à la chaîne, retombe freinée |
| Usure visible | Bosses à l'intérieur, à hauteur des pieds |
| Son | Grondement de chaînes, puis un choc que la rue entière reconnaît |
| Défaillance | Frein glacé : la porte tombe d'un coup sur le tablier |

### BES-ORD-FOUR-03 Berceau

| Champ | Valeur |
|---|---|
| Fonction | Retenir un corps couché pendant le roulage |
| Matière | Cornières d'acier, sangles de mailles, deux mâchoires aux chevilles |
| Cotes (mm) | 2 400 × 700 × 450 ; huit berceaux, deux colonnes de quatre |
| Liaison | Rails à billes, élévateur à vis au centre |
| Mouvement | Descend au niveau du tablier, reçoit, remonte |
| Usure visible | Rayures parallèles, matricules gravés à l'ongle d'acier dans la peinture du berceau supérieur |
| Son | Vis qui chante, sangles qui claquent |
| Défaillance | Mâchoire grippée : on découpe la cheville à l'atelier et on le déduit du prix |

Les saisis vivants y sont couchés face au plafond, sous une fente d'air. Leur barillet tient 30 h (K-E13) : ils entendent tout jusqu'à l'arrivée.

### BES-ORD-FOUR-04 Bascule de gueule

| Champ | Valeur |
|---|---|
| Fonction | Peser chaque corps à l'entrée |
| Matière | Couteaux d'acier trempé, fléau de fer, curseur de laiton |
| Cotes (mm) | Levier 1:20 ; portée 500 kg ; graduation au kilogramme |
| Liaison | Sous le seuil, fléau visible derrière un verre sur le flanc droit |
| Mouvement | Le fléau monte, hésite, se pose |
| Usure visible | Verre essuyé par une seule trace de doigt, toujours au même endroit |
| Son | Tintement des couteaux |
| Défaillance | Couteau émoussé : il pèse lourd, et le Fourgon le sait |

Un corps de série VII pèse 145 kg (K-C01). La valeur du métal est portée au livret en crédit, très inférieure à la dette de naissance, qui ne s'éteint pas (R-S03).

### BES-ORD-FOUR-05 Chaudière de ventre

| Champ | Valeur |
|---|---|
| Fonction | Produire la vapeur et chauffer le Fourgon |
| Matière | Tôle d'acier rivetée, tubes de cuivre, grille de fonte, soupape |
| Cotes (mm) | Corps Ø 900 × 1 400 ; 10 bar ; foyer 500 × 400 |
| Liaison | Sur le châssis avant, deux cylindres de Ø 140 sur l'essieu central |
| Mouvement | Bielles lentes, volant sous capot |
| Usure visible | Suie au toit, calcaire aux joints, cendrier éraflé |
| Son | Ronflement continu, échappement à deux temps mous |
| Défaillance | Tube percé : le foyer s'éteint et il refroidit sur place avec sa charge |

Cinq questions (R-M01). Source : charbon de la soute. Transformation : foyer, vapeur, deux cylindres à double effet. Mouvement : six roues, tablier, élévateur. Rejet : fumée, cendre au cendrier, 6,9 kW par les flancs. Entretien : soutier aux postes, ramonage chaque cinquaine, soupape plombée, purge chaque matin (R-M10).

### BES-ORD-FOUR-06 Boîte à peigne

| Champ | Valeur |
|---|---|
| Fonction | Jouer pour que les saisis ne se débattent pas et n'abîment pas leurs pièces |
| Matière | Cylindre de laiton à picots, peigne d'acier de 36 lames |
| Cotes (mm) | Cylindre Ø 80 × 220 |
| Liaison | Entraînée par l'essieu arrière, sous les berceaux |
| Mouvement | Un tour par tour de roue ; muette à l'arrêt |
| Usure visible | Lames remplacées, plus claires que les autres |
| Son | Une ritournelle lente dont une note manque |
| Défaillance | Lame cassée : le silence d'une note, que les saisis attendent |

La musique s'arrête quand il s'arrête. C'est alors qu'on entend ce qui se passe dedans.

### BES-ORD-FOUR-07 Frappeuse d'étiquettes

| Champ | Valeur |
|---|---|
| Fonction | Marquer chaque corps de son poids et de sa provenance |
| Matière | Disques poinçons d'acier, rouleau de laiton en ruban, levier |
| Cotes (mm) | Étiquette 90 × 35 × 0,8 ; fil d'acier |
| Liaison | Près du fléau, chargée par le flanc |
| Mouvement | Un coup de levier par corps, l'étiquette tombe dans un godet |
| Usure visible | Godet bosselé, étiquettes ratées au fond |
| Son | Coup sec, comme une porte de casier |
| Défaillance | Disque bloqué : tous les corps suivants portent le même poids |

## 6. Expression (R-B05)

Canaux : la **porte** (hauteur et vitesse), le **panache** et le sifflet, la **musique** (tempo, qui suit les roues), le **feu de tête**, une lampe qu'il voile.

- **Peur** : il ferme sa porte à moitié et recule sans musique.
- **Joie** : un corps encore tiède qu'il rend, parce qu'une clé est arrivée à temps : la porte reste ouverte longtemps.
- **Fatigue** : la ritournelle ralentit et traîne sur la note manquante.

## 7. Comportement, langage, vie sociale

Il ne force jamais : il attend que la vanne soit fermée et la batterie retirée. Il répond aux saisis par un cornet de ventre, à voix basse, sur la distance et l'heure ; on ne lui en fait pas obligation. Les voisins sonnent les volets à son passage, et le [catalogue des pannes](../../automate/entretien-et-pannes/catalogue-des-pannes.md) donne leur prix aux réparations « avant le fourgon ». La [trieuse de membres](../machines-de-la-coulee/trieuse-de-membres.md) l'accueille sans un mot.

## 8. Trois individus

- **La Berceuse** a une soute à charbon si mal fermée qu'elle sème des morceaux sur sa route. Des chauffeurs la suivent avec un seau, à 1,5 th le seau (K-A09) qu'ils ne paient pas.
- **Gros Fulbert** prend les côtes au plus lent pour que les saisis du haut ne glissent pas. Il a été puni deux fois pour retard, et pas une pour avaries.
- **Numéro Douze**, dont la porte porte une fissure, laisse passer un filet de lumière. Il dit que c'est la tôle ; il aurait pu la changer en 90.

## 9. Pannes et mort

Roue prise dans un rail de tramway, foyer éteint par la cendre, porte soudée par le gel. Quand il meurt chargé, les corps refroidissent avec lui en 2 h 40 (K-E09) et un autre Fourgon vide d'abord ses berceaux un à un, puis prend en remorque la carcasse de 9 t, que son tablier de 400 kg ne porterait pas.

## 10. Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) : chaînes, maillons, rivets, engrenages module 4 (R-P04). Cycles : roulement ferré, tablier, porte freinée, élévateur, panache motivé. Plan idéal : de nuit, caméra au ras du pavé face à l'arrière ; le tablier avance vers l'objectif, l'intérieur ambré, et des silhouettes froides appuyées contre les flancs ne bougent pas.
