# BES-MEN-PHAL Phalènes de suie

## 1. Nom, famille, code
Phalène de suie, menuaille (K-B01), code `BES-MEN-PHAL`. Posée et tournante, on l'appelle « un moulinet ».

## 2. Métier, et pourquoi cette forme (R-B03)
Un verre de lampe encrassé perd sa lumière, et la suie se redépose chaque nuit. La phalène fut moulée pour brosser les verres hauts, sans échelle : quatre ailes à frange d'acier qui essuient en passant, une poche qui garde le noir. Ses ailes servent aussi à la nourrir : déployées en croix sur une grille chaude, elles deviennent les pales d'une turbine qui remonte le ressort. Le même organe nettoie, porte et recharge.

## 3. Silhouette
Posée pour se remonter, une croix de quatre longues palettes qui tourne au-dessus d'un fuseau immobile. En vol, deux paires d'ailes étroites et dentelées, et deux antennes courbées vers la chaleur. Contre un globe de lampe, une étoile sombre qui frotte.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Taille | envergure 18 cm, fuseau de 6 cm (local) |
| Masse | 9 g, dont 2,5 g de ressort (local) |
| Puissance | 0,13 W en vol battu, 0,015 W en moulinet (K-B01) |
| Vitesse | 3,6 m/s (local) |
| Énergie | ressort : 0,6 J emmagasiné, 0,42 J utile |
| Autonomie | 3,3 s de vol battu, soit 12 m ; sans limite dans un courant montant |

**Planer d'abord.** Surface alaire 0,012 m², poids 0,088 N, air à 1,25 kg/m³, portance 0,9 (local) : v = √(2 × 7,4 / (1,25 × 0,9)) = **3,6 m/s**. Finesse 5 : elle descend de 0,72 m/s. Au-dessus d'une bouche chaude où l'air monte à 1 m/s (local), elle s'élève donc sans rien dépenser. Son virage demande un cercle de 2,3 m de rayon à 30° : il lui faut des grilles larges, pas des filets de fumée.

**Battre ensuite.** Tenir le palier à la force coûte 0,088 × 0,72 = 0,064 W, et le double avec les pertes du battement (local). D'où la vie par bonds : 12 m d'une colonne chaude à la suivante.

**Le moulinet.** Posée sur une grille d'échappement qui souffle à 2 m/s, rotor de Ø 18 cm, coefficient 0,12 (local) : P = ½ × 1,25 × 2³ × 0,0254 × 0,12 = **0,015 W**. Rotation vers 320 tours par minute. Train de module 0,3 : pignon de 12 sur roue de 60, puis pignon de 12 sur roue de 64, rapport 26,7, entraxes 10,8 et 11,4 mm (K-M02). Couple au barillet 0,011 N·m, 8,5 tours, plein en **40 s**.

**Cinq questions (R-M01).** Source : air chaud rejeté par la ville. Transformation : rotor, train, lame ; puis lame, vilebrequin, ailes. Mouvement : battement, plané, brossage. Rejet : suie secouée, cliquetis. Entretien : elle s'ébroue toute seule ; le reste au [moule-nid](./chaine-alimentaire.md).

## 5. Anatomie

### BES-MEN-PHAL-01 Ailes à frange
- **Matière et cotes** : clinquant de fer-blanc de 0,03 mm, 85 × 35, nervure de fil d'acier Ø 0,4 ; bord arrière peigné en 60 fils de 5 mm.
- **Liaison** : quatre emplantures sur un moyeu annulaire.
- **Mouvement** : battement 8 fois par seconde ; en moulinet, chaque aile se cale à 15° et le moyeu tourne librement.
- **Son** : froissement de fer-blanc.
- **Usure** : noire au bord d'attaque, argentée au pli.
- **Défaillance** : clinquant déchiré : elle tourne en tombant, comme une rondelle.

### BES-MEN-PHAL-02 Moyeu à verrou
- **Matière et cotes** : bague de bronze Ø 12 sur le fuseau, doigt d'acier à ressort.
- **Fonction** : deux états. Doigt rentré, le moyeu est fixe et une manivelle bat les ailes ; doigt sorti, la manivelle se débraye et le moyeu entraîne le train de remontage.
- **Mouvement** : bascule quand les pattes touchent une grille.
- **Son** : « clic » net à l'atterrissage.
- **Usure** : bronze ovalisé.
- **Défaillance** : doigt coincé : elle bat contre la grille jusqu'à se vider.

### BES-MEN-PHAL-03 Antennes bilames
- **Matière et cotes** : deux lames laiton et acier soudées, 30 × 2 × 0,2 ; δ = 3 Δα ΔT L² / 4e, avec Δα = 7,5·10⁻⁶ : la pointe se déplace de 1,5 mm pour 60 °C d'écart.
- **Fonction** : chaque antenne tire sur l'incidence des ailes du côté opposé. Le côté le plus chaud se courbe plus, et la phalène vire vers lui : une direction sans tête (R-M07).
- **Son** : aucun.
- **Usure** : irisations de revenu aux pointes.
- **Défaillance** : antenne perdue : spirale sans fin autour de la lampe, l'image la plus courante de la ville.

### BES-MEN-PHAL-04 Barillet de fuseau
- **Matière et cotes** : lame d'acier 6 × 0,12, longueur 0,45 m, tambour Ø 14 × 8, fente de regard. En vol, une roue de 36 sur un pignon de 12 (module 0,3, entraxe 7,2 mm) mène la manivelle : 2,6 tours de barillet par seconde en donnent 8 de battement.
- **Mouvement** : se bande au moulinet, se détend en bond.
- **Son** : grésillement de cliquet.
- **Usure et défaillance** : lame recuite au-dessus d'une bouche trop chaude : elle se pose et ne repart plus.

### BES-MEN-PHAL-05 Poche à noir
- **Matière et cotes** : soufflet de toile d'amiante goudronnée, 0,3 g de capacité (local), bouche à clapet.
- **Mouvement** : les franges déposent la suie sur un râtelier ventral ; un peigne la pousse dans la poche.
- **Son** : soupir du soufflet au décollage.
- **Usure** : toile raide, craquelée.
- **Défaillance** : poche pleine non vidée : trop lourde, elle reste clouée sous son verre.

### BES-MEN-PHAL-06 Pattes-griffes
- **Matière et cotes** : six fils d'acier Ø 0,5, crochets de 1 mm.
- **Fonction** : saisir une maille de grille, déclencher le moyeu.
- **Mouvement** : fermeture par leur propre poids.
- **Défaillance** : griffe cassée, le souffle l'emporte.

## 6. Expression (R-B05)
Vitesse et timbre du rotor, angle des antennes, cadence du battement, poche gonflée.
- **Peur** : au choc, toutes lâchent la grille ensemble et la nappe monte dans le courant chaud comme une poignée de limaille.
- **Joie** : le moulinet régulier, chant de 21 passages de pale par seconde.
- **Fatigue** : battement qui claque lentement, descente en tournoyant, attente sur le sol qu'un courant d'air fasse tourner une aile.

## 7. Comportement, langage, vie sociale
Elles vont à la chaleur, pas à la lumière : une lampe froide ne les attire pas, un tuyau nu dans le noir les couvre. Leur rassemblement et ses figures relèvent de la [nuée de phalènes](../volants/nuee-de-phalenes.md). Les [allumeurs de lampes](../volants/allumeurs-de-lampes.md) les laissent faire là où ils ne montent plus. La suie tassée en boulettes au nid se vend comme noir pour encre et pour émail (0,2 th les dix, local) ; les [Souffleurs](../../societe/factions/souffleurs.md) s'en servent pour barrer les affiches. Ceux qui cherchent une fuite de chaleur sans permis regardent où les moulinets se posent : une rangée sur un mur froid trahit une conduite piquée. Les Vanniers le savent aussi.

**Reproduction.** Le nid étame les nervures sur une bride à 190 °C (local), pince le clinquant entre elles et monte des barillets récupérés.

## 8. Trois individus
- **La Fidèle du Cadran**, horloge publique des Arcades. Seule à brosser le même verre chaque nuit depuis des années, elle a tracé dans la suie restante un arc exact ; l'horloge la tolère et s'arrête une seconde quand elle passe devant l'aiguille.
- **Troisième-Aile**, grille d'un poste aux Presses. Elle n'a que trois ailes, tourne en boitant et charge en deux fois le temps des autres ; le postier l'abrite du vent avec une plaque.
- **Blanche**, gaine de la chaudière. Trop près du souffle sec, sa suie brûle et son clinquant reste clair, ce qui la fait prendre pour une neuve depuis deux ans.

## 9. Pannes et mort
Lame recuite, aile arrachée par un tramway, engorgement gras sur un verre huileux, gel des pivots par nuit à −25 °C (K-V04) loin de tout souffle. Les balayeurs de la Fonderie les ramassent au matin au pied des lampes mortes. Mortes de froid et réchauffées, certaines repartent : le ressort n'a pas su qu'il avait dormi.

## 10. Pour la 3D
Générateurs : ailes à nervures avec usure peinte par zones, frange par courbes instanciées, engrenages module 0,3. Essaim par particules avec deux états (battement, moulinet). Cycles : atterrissage avec « clic » et passage en rotor, brossage d'un globe laissant une trace nette, plané en cercle. Plan idéal : contre-jour sur une grille, des dizaines de croix tournant à des vitesses différentes dans la vapeur, une seule qui se replie et s'envole (R-D02).
