# BES-MEN-PUCE Puces de came

## 1. Nom, famille, code
Puce de came, menuaille (K-B01), code `BES-MEN-PUCE`. On dit d'un Ouvré infesté qu'il « a la came qui gratte ».

## 2. Métier, et pourquoi cette forme (R-B03)
La Fonderie voulait connaître l'usure d'un [cahier de cames](../../automate/regulateur/cahier-de-cames.md) sans le démonter. La puce devait se glisser entre deux cames, frotter une petite pointe sur chaque bossage et en marquer le relief sur une bande de plomb. Elle est plate pour passer, lestée pour se remonter des secousses de son hôte, griffue pour tenir sur une pièce qui tourne. Un moule-nid clandestin a remplacé la pointe de jauge par une lime : la puce ne mesure plus, elle enlève. Le laiton arraché remplit un godet, qu'elle vide au nid.

## 3. Silhouette
Une lentille plate large comme une tête de grosse vis, six crochets rentrés, deux pattes arrière en lames pliées pour sauter. Une antenne unique, fine comme un spiral. Sur une came, un grain sombre qui ne tourne pas avec elle.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | 20 × 8 × 4 mm (local) |
| Masse | 5 g, dont 0,5 g de ressort (local) |
| Puissance | 0,01 W par bouffée d'une seconde (K-B01) |
| Vitesse | bonds de 2 cm ; 2 mm/s en reptation (local) |
| Énergie | ressort : 0,12 J emmagasiné, 0,084 J utile |
| Autonomie | 8 s d'activité cumulée |

**Vivre des secousses.** Une masselotte de 1,5 g sur 4 mm de course, sous 3 m/s² d'un hôte qui marche, deux pas par seconde, moitié perdue au cliquet (local) : 0,0015 × 3 × 0,004 × 2 × 0,5 = **18 µW**. Le plein prend 78 minutes de marche, et une bouffée d'une seconde coûte environ 9 minutes. Un hôte immobile la fait dormir ; un hôte qui pioche la réveille. **Les tics viennent au travail.**

**Le saut.** 2 mJ lâchés par les lames, moitié rendue : h = 0,001 / (0,005 × 9,81) = **2 cm**, de quoi franchir d'une came à l'autre parmi les 24 cames de geste (K-C05).

**Le ravage.** Chaque puce ôte environ 0,002 mm par jour sur un bossage ; une colonie de 10, 0,02 mm. En 25 jours, 0,5 mm sur une levée de 4 mm (local) : **un huitième du geste**. Le métal enlevé, environ 1,2 mm³ par jour pour la colonie, coûte 2,4 J de limage à 2 J/mm³ (local), soit 0,24 J par puce : une journée de travail de l'hôte y suffit (R-M04).

**Cinq questions (R-M01).** Source : mouvement de l'hôte. Transformation : masselotte, cliquet, micro-lame, lime oscillante. Mouvement : saut, reptation, limage. Rejet : poussière jaune dans la graisse, crissement. Entretien : un autre Ouvré, avec un peigne et de la patience.

## 5. Anatomie

### BES-MEN-PUCE-01 Carapace plate
- **Matière et cotes** : deux demi-coques d'acier bleui de 0,3, rivetées par deux grains.
- **Mouvement** : aucun ; son épaisseur passe entre deux cames montées à 5 mm.
- **Son** : tintement quand elle tombe sur la platine.
- **Usure** : dos poli par la came voisine.
- **Défaillance** : coque pincée entre came et suiveur : le train s'arrête, l'hôte reste figé au milieu d'un geste.

### BES-MEN-PUCE-02 Masselotte de récolte
- **Matière et cotes** : demi-lune de laiton 1,5 g sur pivot Ø 0,6, cliquet à 30 dents.
- **Mouvement** : balance à chaque secousse, ne remonte que dans un sens.
- **Son** : grattement à peine audible.
- **Usure** : pivot élargi.
- **Défaillance** : pivot grippé : la puce meurt sur place, grain inerte qu'un balancier finira par broyer.

### BES-MEN-PUCE-03 Lime de jauge
- **Matière et cotes** : bande d'acier taillée 6 × 1,5, sur une bielle de 0,4 mm de course.
- **Mouvement** : va-et-vient à 40 coups par seconde pendant la bouffée.
- **Son** : « zii » que l'hôte perçoit par son propre châssis.
- **Usure** : dents empâtées de laiton.
- **Défaillance** : lime lisse : elle ne fait plus que polir ; les anciennes sont presque inoffensives.

### BES-MEN-PUCE-04 Lames de saut
- **Matière et cotes** : deux lames d'acier 8 × 1 × 0,1, genou à butée.
- **Mouvement** : pliées par came, déclenchées par le palpeur.
- **Son** : « tsec » isolé, à contretemps du balancier à 2,5 Hz (K-C05).
- **Usure** : lames ternies.
- **Défaillance** : lame cassée : saut en biais, chute hors du cahier.

### BES-MEN-PUCE-05 Six crochets et godet
- **Matière et cotes** : crochets de 2 mm ; godet ventral de 6 mm³ à clapet.
- **Mouvement** : les crochets s'agrippent quand la pièce accélère.
- **Usure** : pointes matées.
- **Défaillance** : godet plein, clapet bloqué : elle cherche la sortie, et c'est le moment où on peut la prendre.

### BES-MEN-PUCE-06 Antenne-spiral
- **Matière et cotes** : fil d'acier de 0,05 enroulé, 10 mm déployé.
- **Fonction** : elle résonne aux vibrations fortes et tiédies ; la puce va vers le plus gros battement.
- **Mouvement** : frémit.
- **Défaillance** : antenne tordue : elle reste sur la première came venue et la creuse jusqu'au bout.

## 6. Expression (R-B05)
Le « tsec » du saut, le « zii » de la lime, la poussière d'or dans le hublot ; surtout, l'hôte.
- **Peur** : la tête qui chauffe près de 60 °C (K-T01) la fait fuir vers le [hublot](../../automate/tete/oreille-et-hublot.md), où on la voit enfin.
- **Joie** : un hôte au travail lourd, lime continue, godet qui se remplit.
- **Fatigue** : un hôte couché ; elle se cale au creux d'un moyeu et ne se distingue plus d'une bavure.

**Chez l'hôte** : un geste qui s'arrête trop tôt, une main qui salue deux fois, un mot qui manque. La perte d'une came peut emporter un souvenir : un chemin, la silhouette d'un voisin, un nom. Ce n'est pas une maladie de l'esprit, c'est une pièce amincie.

## 7. Comportement, langage, vie sociale
Elles passent d'une tête à l'autre quand deux Ouvrés dorment front contre front ou se prêtent un peigne. Les ateliers serrés des Presses en sont pleins. Traitement : tenir la tête fraîche ne suffit pas ; on présente devant le hublot ouvert un **leurre**, une boîte à balancier qui bat à 2,5 Hz tiédie à 45 °C (local), où elles sautent. Prix d'une séance chez un gratteur : 3 th, une journée d'intérêts (K-A06). Le cahier limé se refait à la graveuse : came neuve, geste appris, mémoire non rendue. Certains Ouvrés cherchent les puces exprès, pour perdre un témoignage avant que l'huissier de chaleur ne les lise.

**Reproduction.** Un nid d'horlogerie, rare, les assemble à la loupe avec des barillets de montre. Il paie en thermes les godets de poussière qu'on lui rapporte ; la puce y revient parce qu'on l'y secoue, ce qui la remonte.

## 8. Trois individus
- **La Grise**, trouvée dans la tête d'un vieux tambourineur. Sa lime usée ne faisait plus qu'un brillant ; on l'a laissée en place, parce que son hôte affirme qu'elle tient la mesure avec lui.
- **Numéro-Sept**, poinçon de la Fonderie encore lisible et bande de plomb vierge. La dernière des jauges d'origine connue (compte des gratteurs) : elle mesure toujours et ne lime rien.
- **La Mangeuse de Clef**, atelier des Galeries. Elle a creusé la came du geste de remontage d'un porteur, qui depuis demande à un voisin de tourner sa clé de 9 mm (K-E14) et ne sait plus qu'il savait le faire.

## 9. Pannes et mort
Broyée entre deux roues, noyée dans l'huile figée, tombée dans la chemise d'eau, ou gelée. La mort la plus sale est la puce écrasée : ses lames restent dans la denture et l'hôte boite d'un geste à chaque tour. Réparation de fortune : un fil de cuivre aplati en cuiller, tête ouverte, sous la loupe, avec l'hôte arrêté (R-M08 : le hublot a ses quatre vis).

## 10. Pour la 3D
Générateurs : coque biconvexe, spiral, dentures partagées avec le régulateur. Échelle : modèle à part pour la macro, simple grain instancié dans le hublot au plan moyen. Cycles : saut, limage avec poussière, fuite à la chaleur. Plan idéal : derrière le verre du hublot, les roues tournent au rythme, et un seul grain bouge à contretemps ; coupe sur la main de l'hôte qui refait le même geste.
