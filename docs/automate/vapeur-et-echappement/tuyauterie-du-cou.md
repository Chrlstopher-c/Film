# Tuyauterie du cou (AUT-VAP-COU)

Sous-système : [circuit vapeur](README.md). Règles : R-M01, R-M05, R-M06, R-M07, R-M08, R-M09, R-V01.

## Fonction

Dix conduites relient le tronc à la tête. Aucune ne porte de vapeur vive (R-M05). La matière dit la fonction : cuivre pour l'eau, fer annelé pour l'électricité, laiton pour l'huile, acier pour les câbles Bowden, bronze pour le retour d'eau. Un ajusteur dépose la tête en lisant les couleurs, sans plan.

Cinq questions (R-M01). Source : condensats, huile du circuit des membres, batterie 24 V (K-E10), moteurs et cames. Transformation : aucune, ce sont des liaisons. Mouvement : lacet de ±75° et tangage de ±30° (local). Rejet : gouttes, suintements. Entretien : graisse des câbles à chaque octave, recuit des spires chaque saison.

## Principe et calcul

| N° | Matière | Contenu | Pression maximale |
|---|---|---|---|
| 1 | cuivre | eau montante vers la tête | 0,3 bar effectif |
| 2 | cuivre | prise de niveau | 0,05 bar |
| 3 | bronze | retour d'eau | écoulement libre |
| 4 | laiton | huile vers l'amortisseur | 3 bar |
| 5 | laiton | huile de retour | écoulement libre |
| 6 | fer annelé | puissance 24 V | sans objet |
| 7 | fer annelé | sens du corps | sans objet |
| 8 | acier | tangage | traction |
| 9 | acier | commande de marche | traction |
| 10 | acier | mâchoire | traction |

Le flexible de marche Ø 4 du [barillet](../regulateur/barillet-et-remontage.md), qui tourne sans rien transporter, passe à part, derrière la bague.

**Le collier de spires.** Un tube droit qui tourne de ±75° à chaque regard finirait cassé. Les deux cuivres s'enroulent en double filet : 8 spires chacun, rayon 35, pas 16, hauteur 128. La torsion se partage sur 1,76 m de tube ; l'allongement de la fibre extrême vaut environ ε = (d/2) × φ / (2π n R), soit 3 × 1,31 / (2π × 8 × 35) = 0,22 %. Le cuivre recuit l'encaisse longtemps, mais s'écrouit : on le repasse à la lampe chaque saison.

**Électricité.** Pointe de la tête : lampe 8 W (K-C04) et moteurs, 40 W au total (local), soit 1,7 A sous 24 V. Fil de cuivre de 1,5 mm², 1,1 m aller-retour : R = 1,72 × 10⁻⁸ × 1,1 / 1,5 × 10⁻⁶ = 12,6 mΩ, chute de 21 mV, 0,1 %.

**Mâchoire.** Le treuil est au tronc ([mâchoire](../tete/machoire.md)) : le câble porte 28 N à la chape et 38 N au treuil, sur 13,1 mm de course.

**Tangage.** Tête de 9 kg (K-C02), centre de masse 30 mm devant le pivot (local) : couple 2,7 N·m. Sur une poulie de rayon 35, le câble tire 76 N. Avec un coude de 90° et μ = 0,10, facteur e^(μθ) = e^0,157 = 1,17 : le moteur fournit 89 N, dont 15 % se perdent dans la gaine. Course : ±30° × 35 = 37 mm.

**Commande de marche.** Le robinet demande environ 33 N au levier (local). Avec 180° de coudes cumulés, e^0,314 = 1,37 : il faut tirer à 45 N.

**Vérification vapeur.** La plus haute température du cou est celle des condensats, sous 100 °C. La fumée de la couronne naît dans la tête, par évaporation (K-T02, K-T03), et non dans un tuyau (R-V04).

## Pièces

### AUT-VAP-COU-01 Montée d'eau, cuivre

| Champ | Valeur |
|---|---|
| Fonction | Porte l'eau distillée de la [bâche](condenseur-et-retour-d-eau.md) au crâne ; cuivre, car il ne rouille pas et ne salit pas l'eau |
| Matière | Cuivre rouge recuit |
| Cotes (mm) | Ø 6 × 1 ; développé 1 760 |
| Liaison | Raccords à olive, vanne à chaque bout |
| Mouvement | Les spires se serrent et s'ouvrent au lacet |
| Usure visible | Rouge poli aux contacts, vert aux raccords |
| Son | Glouglou d'une pulsation par coup de piston |
| Défaillance | Fissure d'écrouissage : la tête n'est plus remplie et chauffe en fin de journée (K-T01) |

### AUT-VAP-COU-02 Prise de niveau, cuivre

| Champ | Valeur |
|---|---|
| Fonction | L'Ouvré ne voit pas l'intérieur de sa tête : la colonne d'eau agit sur une capsule à la poitrine |
| Matière | Cuivre ; capsule de laiton ondulé, cadran émaillé |
| Cotes (mm) | Ø 4 × 0,5 ; cadran Ø 30 ; plage 0 à 6 kPa |
| Liaison | Spire jumelle du n° 1 ; jauge sous la plaque des trois cadrans |
| Mouvement | L'aiguille bouge de 90 mm de niveau, soit 0,9 kPa |
| Usure visible | Repère « vide » gratté, verre embué |
| Son | Aucun |
| Défaillance | Bulle d'air : la jauge ment et annonce une réserve absente |

### AUT-VAP-COU-03 Retour d'eau, bronze

| Champ | Valeur |
|---|---|
| Fonction | Ramène à la bâche le trop-plein du réservoir ; bronze, car il sert d'axe frottant au joint tournant (K-M07) |
| Matière | Bronze phosphoreux, garniture graphitée |
| Cotes (mm) | Ø 8 × 1 ; droit, sur l'axe de lacet ; joint Ø 16 |
| Liaison | Raccord tournant au pied du crâne, fixe au tronc |
| Mouvement | Tourne de ±75° au centre des spires |
| Usure visible | Anneau brun brillant, tartre blanc |
| Son | Couinement bref en fin de rotation |
| Défaillance | Joint grippé : le bronze entraîne et tord le tube |

### AUT-VAP-COU-04 Huile d'amortisseur, laiton

| Champ | Valeur |
|---|---|
| Fonction | La marche frappe 1,2 pas par seconde ; son double, 2,4 Hz, frôle le balancier (2,5 Hz, K-C05) : un amortisseur à huile protège l'esprit |
| Matière | Laiton 70/30, huile minérale brune (K-H09) |
| Cotes (mm) | Ø 6 × 1 ; détendeur à 3 bar (local) en amont |
| Liaison | Vanne au tronc, raccord à la rotule de nuque |
| Mouvement | Boucle souple de 60 de mou |
| Usure visible | Film gras sur l'olive |
| Son | Soupir d'huile quand la tête s'arrête net |
| Défaillance | Amortisseur sec : la tête rebondit, le 0417 bégaie ses gestes |

### AUT-VAP-COU-05 Retour d'huile, laiton

| Champ | Valeur |
|---|---|
| Fonction | L'huile coûte 0,4 th la burette (K-A09) : ce qui traverse l'amortisseur redescend, avec les bulles |
| Matière | Laiton 70/30, voyant de verre |
| Cotes (mm) | Ø 6 × 1 ; voyant Ø 12 |
| Liaison | De la rotule au réservoir du multiplicateur, vanne aux deux bouts |
| Mouvement | Suit la boucle du n° 4 |
| Usure visible | Voyant bruni, trace de pouce |
| Son | Gargouillis d'air après une réparation |
| Défaillance | Tube pincé : la rotule se gorge et suinte sur le col |

### AUT-VAP-COU-06 Puissance électrique, fer annelé

| Champ | Valeur |
|---|---|
| Fonction | Alimente lampe, soufflet et lacet (R-M06) ; le fer porte et protège |
| Matière | Gaine de fer annelé ; deux fils de cuivre enfilés de perles de porcelaine |
| Cotes (mm) | Gaine Ø 14 ; perles Ø 5 ; rayon minimal 40 |
| Liaison | Cosses à vis, coupe-circuit à lame au tronc |
| Mouvement | Ploie en S derrière le crâne |
| Usure visible | Anneaux rouillés, perle fêlée |
| Son | Cliquetis de perles quand il tourne la tête |
| Défaillance | Perle cassée : arc bleu dans la gaine, lampe qui clignote |

### AUT-VAP-COU-07 Sens du corps, fer annelé

| Champ | Valeur |
|---|---|
| Fonction | Monte vers les [relais](../regulateur/relais-et-commande.md) les contacts des [doigts](../main/capteurs-de-toucher.md) et des pieds ; séparé de la puissance contre les courants parasites |
| Matière | Douze fils fins de cuivre émaillé sous gaine annelée |
| Cotes (mm) | Gaine Ø 10 ; fils Ø 0,3 |
| Liaison | Barrette à douze vis numérotées de chaque côté |
| Mouvement | Côte à côte avec le n° 6, à 20 mm |
| Usure visible | Vis noircies, un fil refait en plus gros |
| Son | Petits claquements de relais à l'autre bout |
| Défaillance | Fil coupé : un doigt devient muet, il serre trop fort |

### AUT-VAP-COU-08 Tangage, Bowden d'acier

| Champ | Valeur |
|---|---|
| Fonction | Incline la tête depuis un moteur du tronc, ce qui allège le crâne et tient le moteur loin de la chaleur |
| Matière | Gaine spiralée d'acier, câble tressé, graisse de plomb |
| Cotes (mm) | Gaine Ø 5 ; câble Ø 1,2 ; course 37 |
| Liaison | Poulie de rayon 35, tendeur à vis carrée ; ressort de rappel arrière |
| Mouvement | Traction, rappel au ressort |
| Usure visible | Brins hérissés à la sortie de gaine |
| Son | Crissement fin |
| Défaillance | Rupture : le ressort jette la tête en arrière, hublot vers le plafond |

### AUT-VAP-COU-09 Commande de marche, Bowden d'acier

| Champ | Valeur |
|---|---|
| Fonction | Les cames de la tête tirent le [robinet de marche](distribution-et-tiroirs.md) : la volonté descend sans relais électrique (R-M07) |
| Matière | Comme le n° 8 |
| Cotes (mm) | Gaine Ø 5 ; course 47 |
| Liaison | Came de tête, levier de 30 au tronc, ressort de fermeture |
| Mouvement | Tire et lâche au rythme du geste |
| Usure visible | Anneau de laiton frappé du matricule |
| Son | Frottement qui précède d'un instant chaque effort |
| Défaillance | Rupture : le robinet se ferme, esprit éveillé, corps sans force |

### AUT-VAP-COU-10 Bague de passage à dix lumières

| Champ | Valeur |
|---|---|
| Fonction | Range et cale les dix conduites entre tronc et crâne ; la dixième, celle de la mâchoire, est un Bowden de Ø 5 |
| Matière | Deux disques de laiton, passe-tubes en porcelaine |
| Cotes (mm) | Ø 110 ; dix lumières chiffrées ; épaisseur 4 |
| Liaison | Haute sur le crâne, basse sur la [cage](../ossature/cage-et-berceau-dorsal.md) |
| Mouvement | La haute tourne avec la tête, la basse reste |
| Usure visible | Chiffres polis, porcelaine ébréchée |
| Son | Aucun |
| Défaillance | Passe-tube perdu : le tube s'use sur le bord et perce |

### AUT-VAP-COU-11 Mâchoire, Bowden d'acier

| Champ | Valeur |
|---|---|
| Fonction | Fermer le clapet depuis le treuil du tronc (R-M06), contre la pesanteur et le ressort d'ouverture |
| Matière | Comme le n° 8 |
| Cotes (mm) | Gaine Ø 5 ; course 13,1 |
| Liaison | Treuil au tronc, chape du [clapet](../tete/machoire.md) ; lumière n° 10 |
| Mouvement | Trois syllabes par seconde en parole courante |
| Usure visible | Graisse au graphite en perle à l'entrée de gaine |
| Son | Frottement bref sous chaque syllabe |
| Défaillance | Rupture : le ressort laisse le clapet grand ouvert, la couronne ne souffle plus |

## Montage dans l'ordre

1. Fixer la bague basse, visser le joint tournant et le bronze sur l'axe.
2. Enfiler les deux spires de cuivre sur un mandrin, les poser, raccorder.
3. Passer les gaines électriques, vis par vis, numéro par numéro.
4. Passer les trois Bowden, graisser, tendre sans traction au repos.
5. Poser les deux laitons, purger l'air au voyant.
6. Coiffer la bague haute, tourner la tête à la main d'une butée à l'autre avant d'ouvrir les vannes.

La dépose se fait dans l'ordre inverse, ressort de rappel goupillé.

## Pannes et réparation de fortune

Un cuivre fendu reçoit un manchon serti et une goutte d'étain. Une huile qui fuit se ligature à la filasse d'amiante sous fil recuit. Une perle manquante se remplace par un bouton d'émail percé. Un câble rompu se remplace par une corde d'[orgue de rue](../../bestiaire/fixes/orgues-et-crieurs.md), trop raide : le hochement devient saccadé.

## Pour la 3D

[Générateurs paramétriques](../../production/pipeline/generateurs-parametriques.md) de tubes le long de courbes, d'hélice double et de gaine annelée (R-P04). Spires animées par le lacet : rayon 35 qui varie de 5 %. Visibles à 1 m entre la bague et le col ; chiffres à 10 cm. Gros plan conseillé : de trois quarts arrière, contre-jour, les spires en premier plan (R-D01).

## Un détail qui raconte

La lumière n° 9 a été élargie à la lime. La commande de marche venue de la moitié de série III était plus grosse. Personne n'a changé la bague : on a percé ce qu'il fallait et laissé le trou trop grand, où le câble bat contre le laiton quand le 0417 hésite.
