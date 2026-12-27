# Bras trieur (BES-BRAS-TRI)

## 1. Nom, famille, code
Bras trieur, famille des Bras, code BES-BRAS-TRI.

## 2. Métier, et pourquoi cette forme
Au-dessus d'un tapis de ferraille, il sépare laiton, bronze, cuivre, fer, porcelaine et pièces encore bonnes. La couleur ment sous la suie : il **écoute**. Il tapote chaque pièce et lit le son sur un peigne de lamelles vibrantes. Le tapis étant plat, ses deux grandes articulations tournent à plat, comme on balaie une table, et la pesanteur n'y coûte rien (R-B03). Des segments courts et légers, faits pour aller vite.

## 3. Silhouette
Une tige suspendue, deux segments plats en équerre, et une main à trois doigts longs. À côté de la main, une baguette mince qui bat sans cesse. Au coude, un pavillon de laiton tourné vers le bas.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | segments 0,7 et 0,6 m, portée 1,3 m, coulisse verticale 0,4 m |
| Masse | 90 kg |
| Charge | 8 kg (mouvement ralenti), 3 kg en cadence |
| Puissance | 0,9 kW en pointe, 0,5 kW en moyenne (K-B03) |
| Cadence | 1 pièce toutes les 2,4 s, 1 500 à l'heure |
| Énergie | Veine 10 bar ; 0,9 × 25,6 = 23 kg/h, piquage de 10 mm |

**Quatre axes.** A1 épaule à plat ±160°, A2 coude à plat ±145°, A3 coulisse verticale, A4 roulis de la main sans butée. Rayon : r² = 0,7² + 0,6² + 2 × 0,7 × 0,6 × cos θ2 ; coude à 90°, r = 0,92 m.

**Vitesse et couple.** Charge de 3 kg à 1,3 m, bras et main compris : J = 17,7 kg·m². Quart de tour en 0,8 s, profil en triangle : α = 4θ/t² = 9,8 rad/s², couple 174 N·m, pointe 0,68 kW. En 0,6 s il faudrait 1,6 kW : le Bras ne les a pas, et cette limite fixe sa cadence. Avec 8 kg (J = 26 kg·m²) il prend 1,0 s.

## 5. Anatomie

### BES-BRAS-TRI-01 Potence, platine et réducteur d'épaule
- **Matière et cotes** : tube d'acier Ø 120 mm, platine de 300 mm ; multiplicateur miniature, vanne, manomètre, soupape, purge (R-M10). Réducteur à deux étages : 15/75 dents module 1 (a = 45 mm), puis 15/60 module 2 (a = 75 mm), rapport 20.
- **Calcul** : 174 N·m en sortie demandent 174 / (20 × 0,92) = 9,4 N·m au moteur à huile (K-M04). Le dernier étage est au module 2 car le module 1 casserait.
- **Son et usure** : ronronnement aigu, deux fois par pièce ; poussière de rouille sur la platine.
- **Panne** : jeu cumulé, la main rate le bord des petites pièces.

### BES-BRAS-TRI-02 Baguette de frappe et peigne d'écoute
- **Matière et cotes** : baguette d'acier de 180 mm à bille de 8 mm, rappelée par ressort ; pavillon de laiton Ø 140 mm ; 36 lamelles d'acier de 20 à 80 mm accordées à des hauteurs croissantes.
- **Principe** : la lamelle dont la fréquence propre répond au son se met à vibrer et ferme un levier léger vers les cames. Un son long et net désigne une pièce saine ; un son court, une fêlure ou un métal mou.
- **Mouvement** : deux frappes, 0,2 s d'écoute.
- **Son** : le *ting-ting* qu'on entend avant de voir le Bras.
- **Usure et panne** : bille aplatie ; lamelle encrassée, il devient sourd à une note et jette du bronze avec le fer.

### BES-BRAS-TRI-03 Main à trois doigts et aimant
- **Matière et cotes** : doigts de 160 mm à deux phalanges d'acier, coussinets de toile d'amiante goudronnée, câbles de 0,8 mm vers trois petits moteurs (R-M06) ; au creux, un électro-aimant de 40 mm sur 110 V.
- **Fonction** : l'aimant dit d'abord « fer ou non » ; les doigts pèsent la pièce par la flexion d'un ressort de poignet.
- **Calcul** : pince de 60 N et frottement 0,4 sur deux côtés : 48 N, 4,9 kg ; les 8 kg exigent de glisser les doigts dessous.
- **Usure et panne** : coussinets luisants, câble effiloché, doigt qui reste raide et pointé.

### BES-BRAS-TRI-04 Coulisse et roulis
- **Matière et cotes** : deux colonnes d'acier poli Ø 30 mm, course 400 mm, vérin Ø 25 mm (3,9 kN), rotule de laiton à came.
- **Mouvement** : descente en 0,25 s, freinée par un étranglement d'huile.
- **Son et usure** : petit hoquet en bas ; colonnes miroir sur la zone utile, ternes ailleurs.
- **Panne** : joint qui suinte, gouttes brunes sur les pièces propres.

### BES-BRAS-TRI-05 Œil et lampe de tri
- **Matière et cotes** : lentille Ø 40 mm, mosaïque 19 × 19 (K-C04), lampe de 8 W à réflecteur sur 110 V.
- **Fonction** : distinguer l'émail et la porcelaine, trouver les numéros de série avant de jeter (R-S02) : une pièce numérotée va dans un bac à part.
- **Mouvement et son** : volet qui cligne pour chasser la suie, clic minuscule.
- **Panne** : lampe grillée, il trie au son seul, plus lentement.

### BES-BRAS-TRI-06 Cahier des métaux
- **Matière et cotes** : boîte de laiton 180 × 120 × 100 mm sous la platine, tambour à 36 rangées de goupilles, barillet (K-E13).
- **Fonction** : relie chaque combinaison de lamelles, de poids et d'aimant à un bac. Il apprend : un ajusteur ajoute une goupille pour chaque erreur.
- **Remontage** : le va-et-vient de A1 suffit (K-E14) ; à l'arrêt du tapis, il continue de balayer à vide.
- **Son, usure, panne** : grattement de tambour ; goupilles limées, hésitations et main suspendue.

## 6. Expression
- **Baguette** : elle bat la mesure de son humeur ; arrêtée, il est saisi.
- **Doigts** : joints en faisceau, peine ; écartés en étoile, surprise.
- **Volet de l'œil** : mi-clos, ennui.
- **Pavillon** : il le relève vers qui lui parle.

La peur ramène la main contre le coude. La joie est une petite gamme jouée sur des pièces alignées. La fatigue supprime la seconde frappe, et les erreurs montent.

## 7. Comportement, langage, vie sociale
En ligne de six ou huit au-dessus du même tapis, les trieurs se répartissent sans parler : le premier prend le fer, les suivants raffinent. Ils communiquent en faisant sonner des pièces choisies, un anneau de bronze pour appeler, un isolateur fêlé pour se moquer. Chacun garde un bac secret d'objets qui sonnent bien, ce qui est un vol. Quand arrive un membre portant un numéro connu, toute la ligne s'arrête le temps de trois coups. Ce qui vient des Ouvrés morts repart vers la [trieuse de membres](../machines-de-la-coulee/trieuse-de-membres.md), et ils détestent qu'on les confonde avec elle, qui ne pense pas.

## 8. Trois individus
- **Do-Dièse**, [fosse aux ferrailles](../../ville/chantiers/fosse-aux-ferrailles.md). Il a une lamelle en trop, limée par un Souffleur, et entend les matricules limés sous la peinture.
- **La Glaneuse**, série VII. Elle détourne toutes les clés carrées de 9 mm du tapis et les distribue par le Bras de poutre aux voisins confisqués.
- **Vieux Mat**, série III, sourd de douze lamelles. Il trie au toucher et au poids et forme les neufs en leur tenant le poignet.

## 9. Pannes et mort
Câble de doigt rompu : ligature de cuivre et manchon. Lamelle cassée : une aiguille de manomètre rebutée, raccourcie jusqu'à la note. Un copeau pris sur l'aimant fausse tout jusqu'au nettoyage. La mort vient quand son taux d'erreur dépasse le seuil du patron (1 sur 50, local) : on ferme la vanne, et le trieur suivant trie ses pièces.

## 10. Pour la 3D
Générateurs : ferrailles instanciées à partir des pièces des autres assemblages, engrenages (m 1 et 2), câbles sur courbes. Détail : lamelles et goupilles modélisées pour les gros plans. Cycles : frappe double, saisie, quart de tour, dépôt, en 2,4 s, décalé d'un bras à l'autre (R-D03). Plan idéal : macro sur le peigne, les lamelles qui frémissent nettes et le tapis flou, puis on recule sur toute la ligne qui joue à contretemps.
