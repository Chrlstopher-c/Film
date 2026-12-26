# BES-RAMP-RAM Ramoneur annelé

Sous-système : [rampants](README.md). Constantes : K-B05, K-E10, K-M01, K-M02, K-M04, K-T01, K-A05. Règles : R-B03, R-B05, R-B08, R-M01, R-M02, R-M09.

## 1. Nom, famille, code

Ramoneur annelé, famille des rampants, code BES-RAMP-RAM. Matricule poinçonné sur chaque anneau : « RAM-VII-0312-3/6 — Propriété de la Fonderie » (R-S02) ; le dernier chiffre dit la place dans le corps.

## 2. Métier, et pourquoi cette forme

Il décolle la suie des [conduits de fumée](../../ville/architecture/toits-et-cheminees.md), de l'[Étage de Cendre](../../ville/strates/etage-de-cendre.md) aux toits des Presses. Un conduit est un tube vertical de 360 à 520 mm, gras, sans prise, coudé. Des jambes y glisseraient, un treuil ne passerait pas les coudes. Le Ramoneur est donc une pile d'anneaux qui se coincent dans la paroi : cinq tiennent pendant que le sixième monte. Sa tête est la brosse. Et son esprit est à la queue, tout en bas, dans l'air frais que le tirage aspire : il grimpe sa pensée en dernier (R-B03).

## 3. Silhouette

Six disques épais enfilés, hérissés chacun de trois griffes courbes, sous une couronne de lames d'acier. En bas pend un seau cylindrique, coiffé d'un cône de tôle comme d'un parapluie. En ombre chinoise sur un toit : une colonne segmentée qui sort d'une cheminée, plus haute que large, qui avance par à-coups.

## 4. Fiche chiffrée

| Grandeur | Valeur |
|---|---|
| Taille | 2,4 m de long, corps de Ø 200, griffes de Ø 355 à 528 (local) |
| Masse | 63 kg : six anneaux de 6 kg, couronne 5, queue 6, motorisation 4, caisse 12 |
| Puissance | 130 W électriques en montée, pointe 0,2 kW (K-B05) |
| Vitesse | 35 mm/s, soit 2,1 m/min |
| Énergie | une caisse nickel-fer standard de 300 Wh (K-E10) |
| Autonomie | 2 h 20 en montée |

**Calcul (R-B08).** Travail utile : m × g × v = 63 × 9,81 × 0,035 = 22 W. Frottement des lames : 150 N × 0,035 = 5 W (local). Réarmement des griffes : 18 griffes × 1,2 J à un tour par seconde = 22 W (local). Total 49 W, divisé par les rendements des cames (0,6, local), des engrenages (0,92, K-M04) et du moteur (0,7, local) : 126 W. Un conduit de 90 m demande 43 minutes et 93 Wh à la montée, environ 50 Wh à la descente. Une caisse fait deux conduits. Au troisième, il change la sienne chez le [postier](../../energie/poste-de-recharge/le-postier-vivant.md) : 2 th inscrits au [livret](../../energie/poste-de-recharge/caisse-et-livret.md) (K-A05).

## 5. Anatomie

### BES-RAMP-RAM-01 Anneau porteur

| Champ | Valeur |
|---|---|
| Fonction | Segment du corps : porte trois griffes et loge une came de progression |
| Matière | Flasques de laiton 70/30 emboutis, virole d'acier, soufflet de toile d'amiante goudronnée entre anneaux |
| Cotes (mm) | Ø 200 × 220 ; virole 2 ; jeu entre anneaux variant de 45 à 80 (local) |
| Liaison | Deux colonnes de guidage Ø 16 dans des douilles de bronze phosphoreux, qui empêchent l'anneau de tourner sur son voisin |
| Mouvement | Translation de 35 mm, une fois par tour d'arbre |
| Usure visible | Flasques polis en croissant là où ils frottent les coudes, suie tassée dans les vis fendues |
| Son | Soufflet qui claque en s'étirant |
| Défaillance | Soufflet crevé : la suie entre et grippe les douilles |

### BES-RAMP-RAM-02 Griffe spirale autobloquante

| Champ | Valeur |
|---|---|
| Fonction | Coincer l'anneau contre la paroi sans dépenser d'énergie |
| Matière | Acier au creuset trempé, denture fine, axe sur palier de bronze |
| Cotes (mm) | Profil en spirale : rayon r = 80 × e^(0,268 θ), de 80 à 170 ; épaisseur 18 ; axe Ø 14 à 100 de l'axe du corps (local) |
| Liaison | Trois par anneau à 120° ; ressort de torsion qui ouvre, câble d'acier Ø 2 qui referme |
| Mouvement | Pivot libre de 160° |
| Usure visible | Dents luisantes, celles du bas limées deux fois déjà |
| Son | « Tac-tac-tac » sec, triple, à chaque prise |
| Défaillance | Câble rompu : la griffe reste ouverte et l'anneau ne peut plus monter |

Le profil en spirale garde le même angle d'attaque, 15°, quel que soit le diamètre. Le poids tire vers le bas, la griffe tourne et pousse la paroi avec N = F / tan 15° = 3,7 F. Tant que la friction dépasse tan 15° = 0,27, rien ne glisse ; sur la suie sèche (0,35, local), la marge est de 1,3. Chacune des quinze griffes au travail porte 41 N et pousse à 154 N. Vers le haut, elle glisse librement. D'où la règle du métier : un Ramoneur en panne reste coincé où il est, et ne se repêche que **par le haut**, au crochet, par l'anneau de tête. Tirer par le bas ne fait que serrer.

### BES-RAMP-RAM-03 Came cylindrique de progression

| Champ | Valeur |
|---|---|
| Fonction | Fixer la distance entre deux anneaux voisins |
| Matière | Tambour de bronze à gorge fraisée, galet d'acier |
| Cotes (mm) | Ø 160 × 90, gorge 12, course 35, loi sinusoïdale sur 60° (local) |
| Liaison | Tambour retenu dans un anneau, galet porté par l'anneau supérieur ; cinq cames pour six anneaux |
| Mouvement | Un tour par seconde : repos 240°, allongement 60°, raccourcissement 60° |
| Usure visible | Gorge élargie aux flancs de montée, limaille grise |
| Son | Roulement de galet, choc mou en fin de course |
| Défaillance | Galet grippé : l'onde se casse, le corps se cabre et cale |

L'angle de pression vaut atan((π/2 × 35 / 1,047) / 80) = 33°, acceptable à cette vitesse. Les cames sont décalées de 60° : l'anneau de tête part le premier, puis le suivant, jusqu'à la queue. L'onde descend pendant que le corps monte. Le même tambour porte une bosse qui tire le câble des griffes de l'anneau qui s'apprête à bouger. Inverser le moteur inverse l'ordre : il redescend sans une pièce de plus.

### BES-RAMP-RAM-04 Arbre traversant et réducteur

| Champ | Valeur |
|---|---|
| Fonction | Faire tourner les cinq cames avec un seul moteur |
| Matière | Arbre cannelé d'acier, doubles cardans, pignons d'acier sur paliers de bronze |
| Cotes (mm) | Arbre Ø 20 ; deux étages z 12/60, module 1, entraxe 36 (K-M02) |
| Liaison | Moteur 24 V dans l'anneau du bas ; cannelures coulissant à chaque jointure |
| Mouvement | Moteur 1 500 tr/min, arbre 60 tr/min (rapport 5 × 5), 13 N·m |
| Usure visible | Cannelures brillantes, graissées à l'huile minérale qui suinte |
| Son | Ronflement continu, plus grave dans les coudes |
| Défaillance | Cardan cassé : tout ce qui est au-dessus se fige, griffes ouvertes à la paroi |

### BES-RAMP-RAM-05 Couronne de ramonage

| Champ | Valeur |
|---|---|
| Fonction | Racler la suie avant que les griffes ne s'y posent |
| Matière | Lames d'acier à ressort, moyeu de laiton |
| Cotes (mm) | 24 lames de 160 × 18 × 0,8, Ø libre 560 (local) |
| Liaison | Sur l'anneau de tête, par un train à deux prises : z 15/45 puis 30/30, module 1, entraxes 30 |
| Mouvement | 20 tr/min, même sens que l'arbre |
| Usure visible | Lames de longueurs inégales, remplacées une à une |
| Son | Crissement circulaire, seul bruit que les habitants entendent derrière leurs cloisons |
| Défaillance | Lame pliée qui frappe un coude à chaque tour |

### BES-RAMP-RAM-06 Queue pensante

| Champ | Valeur |
|---|---|
| Fonction | Abriter le régulateur, sa réserve d'eau et l'expression |
| Matière | Fonte mince de laiton, chapeau conique de tôle, verre épais |
| Cotes (mm) | Ø 240 × 250 ; hublot Ø 60 ; réserve 0,3 L ; trois volets de 80 × 40 (local) |
| Liaison | Vissée sous le dernier anneau ; la caisse (330 × 140 × 230) pend dessous dans un seau sur cardan |
| Mouvement | Balancier du régulateur, volets, pendule lent du seau |
| Usure visible | Chapeau cabossé par les blocs de suie qui tombent de la couronne |
| Son | Tic-tac à 2,5 Hz, audible dans un conduit à l'arrêt |
| Défaillance | Réserve sèche : au-delà de 60 °C (K-T01), l'esprit déraille et il remonte sans fin |

## 6. Expression (R-B05)

Trois canaux : les **volets** de queue, la **cadence** de l'onde, et le **tac** des griffes, qu'il peut faire claquer à vide une par une.

- **Peur** : les six anneaux bloqués ensemble, les volets plaqués, un tremblement de griffes qui fait tomber de la suie.
- **Joie** : au sommet, à l'air libre, il déploie la couronne au ralenti et fait courir l'onde sur place, les trois volets battant l'un après l'autre.
- **Fatigue** : la caisse faiblit, l'onde passe à deux secondes, un volet reste entrouvert.

## 7. Comportement, langage, vie sociale

Ils travaillent la nuit, foyers couverts. Ils se parlent en frappant la paroi d'une griffe, dans la langue des conduites, que les [voisins de cloison](../../societe/langage-et-culture/voix-et-langages.md) apprennent sans le vouloir. Ils entendent tout ce qui se dit au coin du feu : l'[Huissier](../ordre-et-police/huissier-de-chaleur.md) leur offre des caisses gratuites contre des noms, les [Souffleurs](../../societe/factions/souffleurs.md) leur en offrent contre le silence. La suie va aux [métiers de la suie](../../energie/charbon-eau-cendres/metiers-de-la-suie.md), qui la ramassent au pied du conduit et la pèsent ; le Ramoneur ne touche rien sur la vente.

## 8. Trois individus

- **Tierce** a perdu son troisième anneau dans un coude et travaille à cinq, la came manquante remplacée par une bielle fixe. Elle avance en boitant et refuse l'anneau neuf que la Fonderie lui propose à 600 th.
- **Onésime** a passé onze jours coincé, barillet remonté par un voisin avec une clé au bout d'une chaîne descendue du toit. Depuis, il ne monte plus sans avoir frappé trois coups et entendu une réponse.
- **Quatre-Suies** porte quatre anneaux de récupération, dont un en fer noir de série III. Il affirme que cet anneau-là se souvient d'un conduit démoli depuis quarante ans et veut y retourner.

## 9. Pannes et mort

Pannes courantes : câble de griffe rompu, friction trop faible sur conduit gras (il glisse d'un anneau à la fois, en hurlant de métal), caisse vide à mi-hauteur. Réparation de fortune : ligaturer la griffe ouverte au fil de fer et monter à dix-sept. Mort : le barillet s'arrête dans le conduit. Si personne ne monte au crochet, on rallume dessous. La suie se dépose, le corps disparaît sous la croûte, et un quartier chauffe mal sans savoir pourquoi.

## 10. Pour la 3D

- [Générateurs](../../production/pipeline/generateurs-parametriques.md) : anneau (diamètre, vis), griffe spirale extrudée, gorge de came sur cylindre, soufflet, lames en tableau circulaire.
- [Animation](../../production/pipeline/rig-et-animation.md) : boucle d'une seconde, 24 images, un anneau toutes les 4 images ; griffes refermées 4 images avant la translation ; couronne à un tiers de tour par seconde.
- Plan idéal : coupe d'un mur d'alcôve, l'onde qui monte dans le conduit pendant qu'un voisin, l'oreille à la cloison, compte les tacs.
