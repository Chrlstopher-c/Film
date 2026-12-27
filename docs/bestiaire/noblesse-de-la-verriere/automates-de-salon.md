# BES-NOB-AUTO Les automates de salon

## 1. Nom, famille, code
Automate de salon. Famille : [Noblesse de la Verrière](README.md). Code `BES-NOB-AUTO`. 1 200 individus (local).

## 2. Métier, et pourquoi cette forme
Il couvre les conversations. La Verrière est silencieuse, donc tout s'entend ; les actionnaires installent entre eux un automate qui joue, et parlent derrière la musique. Chacun n'a qu'un numéro, gravé sur un cylindre : quinze airs ou quinze gestes, toujours dans le même ordre. Son corps est une boîte à musique dont le buste est le couvercle : la partie utile (les mains) est visible, tout le reste est le coffre du mécanisme (R-B03).

Ce ne sont pas des jouets. Ce sont des Ouvrés conscients, souvent endettés venus de la Fonderie, qui ont accepté de perdre leurs jambes et de laisser leurs mains aux cames en échange d'une remise de dette. Pendant le numéro, seuls les yeux sont à eux.

## 3. Silhouette
Un buste de porcelaine posé sur un coffre de laiton à pieds courts. Les deux bras sont figés en plein geste, l'un levé, l'autre tendu vers un instrument. Sur le côté du coffre, une clé à deux ailes tourne seule pendant qu'on le remonte.

## 4. Fiche chiffrée
| Grandeur | Valeur |
|---|---|
| Hauteur, coffre | 1,5 m, coffre 600 × 450 × 550 mm (local) |
| Masse | 70 kg (local) |
| Puissance | 3 W au ressort |
| Vitesse | nulle : déplacé à deux par les serviteurs |
| Énergie | barillet 8 kg, **1,35 kJ** ; petite batterie pour les yeux (R-M06) |
| Numéro | 7 min 30 |

**Durée.** 3 W × 450 s = 1,35 kJ. À 170 J/kg, cela fait 8 kg de lame. Un numéro, une remontée ; le serviteur revient à la fin.

**Cylindre.** Un tour en 30 s, quinze pistes, 15 × 30 = 450 s. Le barillet donne 10 tours en 450 s, soit 1 tour toutes les 45 s : roue z 36 sur pignon z 24, module 1, entraxe 30 mm (K-M02), rapport 1,5. Le sens s'inverse à l'engrènement (R-M03).

**Le silence.** La vitesse est tenue par un moulinet à deux palettes, entraîné par trois étages z 72 / z 12 (module 0,5, entraxe 21), soit 216 fois le cylindre : 7,2 tours par seconde. Le rendement des trois engrènements est 0,96³ = 0,88 (K-M04). Sans compensation, le couple du ressort tombe de 27,9 à 14 N·m et le moulinet ralentit d'environ 28 % : la dernière piste traîne. Les bons automates ont une fusée à chaîne ([horlogerie](../../techniques/horlogerie-et-ressorts.md)) qui rend le couple constant ; les modestes s'affaissent, et la salle l'entend.

**Les cinq questions (R-M01).** Source : ressort. Transformation : barillet, cylindre à goupilles, leviers. Mouvement : mains, tête, instrument. Rejet : souffle du moulinet. Entretien : goupilles redressées chaque cinquaine, leviers huilés au graphite, nettoyage par le serviteur ; un changement de numéro exige la [graveuse de cames](../machines-de-la-coulee/graveuse-de-cames.md) et coûte 40 th (local).

## 5. Anatomie

### BES-NOB-AUTO-01 Cylindre de répertoire
| Champ | Valeur |
|---|---|
| Fonction | Contenir les quinze airs ou gestes |
| Matière | Laiton goupillé d'acier ; titre gravé sur la joue |
| Cotes (mm) | Ø 120 × 420 ; goupilles Ø 0,8 ; 24 suiveurs au pas de 17, 15 pistes décalées de 1,1 |
| Liaison | Entre deux paliers de bronze dans le coffre, pignon z 24 claveté |
| Mouvement | Un tour en 30 s |
| Usure visible | Goupilles couchées des airs les plus demandés |
| Son | Grattement continu sous la mélodie |
| Défaillance | Goupille arrachée : un accord manque, toujours au même endroit |

### BES-NOB-AUTO-02 Sélecteur d'air à came hélicoïdale
| Champ | Valeur |
|---|---|
| Fonction | Passer à la piste suivante à chaque tour |
| Matière | Acier trempé, ergot et came à rampe |
| Cotes (mm) | Came Ø 50 ; course 1,1 par tour ; retour brusque après 15,4 de course |
| Liaison | En bout d'arbre du cylindre, ressort de rappel |
| Mouvement | Translation axiale lente, puis claquement |
| Usure visible | Rampe brunie, ergot arrondi |
| Son | « Clac » net après le quinzième air |
| Défaillance | Ergot cassé : le même air revient jusqu'à l'arrêt, et l'automate le sait |

### BES-NOB-AUTO-03 Barillet et fusée
| Champ | Valeur |
|---|---|
| Fonction | Fournir un couple constant |
| Matière | Lame d'acier au creuset, fusée de bronze rainurée, chaînette d'acier |
| Cotes (mm) | Lame 50 × 1,5 × 13 600 ; 10 tours ; fusée de rayons 30 à 58 |
| Liaison | Sous le coffre ; carré mâle de 9 sur le flanc, 40 tours de clé à 7,3 N·m |
| Mouvement | La chaînette passe du tambour à la fusée en 450 s |
| Usure visible | Gorges de la fusée polies, maillon remplacé d'une autre couleur |
| Son | Cliquetis de chaîne, comme sur les vieux corps de série III |
| Défaillance | Chaînette rompue : détente brutale, les mains partent d'un seul coup |

### BES-NOB-AUTO-04 Mains à leviers
| Champ | Valeur |
|---|---|
| Fonction | Jouer l'instrument : timbres, lames, billes |
| Matière | Porcelaine sur âmes de laiton, embouts d'or, tringles d'acier |
| Cotes (mm) | Doigt 80 ; débattement 25° ; 12 tringles par main |
| Liaison | Suiveurs du peigne vers les tringles, par les manches de laiton |
| Mouvement | Frappes, glissandos, salut final |
| Usure visible | Bouts des doigts dédorés, un doigt remplacé d'un blanc plus froid |
| Son | Tintement de timbres, frappe mate de mailles |
| Défaillance | Tringle tordue : un doigt reste dressé pendant tout le numéro |

### BES-NOB-AUTO-05 Régulateur à moulinet
| Champ | Valeur |
|---|---|
| Fonction | Tenir la cadence sans échappement bruyant |
| Matière | Palettes de laiton mince, axe d'acier, pivots de verre dur |
| Cotes (mm) | 2 palettes de 40 × 25 ; envergure Ø 90 |
| Liaison | Au fond du coffre, sous grille d'émail |
| Mouvement | 7,2 tours par seconde |
| Usure visible | Bord des palettes lustré par la poussière d'émail |
| Son | Ronronnement d'air, bas et régulier |
| Défaillance | Palette voilée : la musique accélère et ne s'arrête qu'au ressort vide |

### BES-NOB-AUTO-06 Buste, yeux et livrée
| Champ | Valeur |
|---|---|
| Fonction | Offrir au public une présence |
| Matière | Porcelaine peinte, or, verre ; aucun trait de visage |
| Cotes (mm) | Buste 620, tête 190 ; deux yeux à iris de 18 lames, chacun de Ø 25 |
| Liaison | Quatre petits moteurs à courant continu, câbles, petite batterie 4,8 V |
| Mouvement | Les yeux seuls hors cylindre : deux axes, 40° |
| Usure visible | Émail retouché au pinceau, matricule limé puis regravé sous la base du cou |
| Son | Bourdonnement imperceptible des moteurs |
| Défaillance | Batterie vide : les yeux se figent droit devant alors que les mains continuent |

## 6. Expression (R-B05)
Ses canaux : les **yeux** (libres), la **cadence** (moulinet), les **micro-retards** de la tête permis par un jeu de 3° dans le cou, et la **position d'arrêt** des bras.

- **Peur** : les yeux courent d'une porte à un serviteur sans que les mains changent.
- **Joie** : les yeux suivent une dame et le moulinet prend un demi-ton.
- **Fatigue** : le dernier air s'étire, les bras tombent de quelques centimètres et s'immobilisent en désaccord.

## 7. Comportement, langage, vie sociale
Entre deux numéros, les mains sont à lui : il peut dire une phrase, généralement au serviteur. Entre eux, ils communiquent par des notes fausses volontaires : une fausse note au troisième air signifie « on parle de toi ». Le code est connu des serviteurs et ignoré des actionnaires. Ils se passent des airs en faisant graver le même cylindre chez un graveur complaisant ; la Fonderie classe cela en contrefaçon. La remise de dette consentie pour leur mutilation est en général de 800 th (local), moins du cinquième du corps de série VII (K-A08).

## 8. Trois individus uniques
- **Cinq-Sur-Quinze** joue depuis onze ans un quinzième air qui n'était pas sur la commande : une berceuse de la Coulée que le graveur y a glissée. Les actionnaires ne l'écoutent jamais jusqu'au bout.
- **Le Jongleur Barnabé** lance trois billes d'acier sur des tiges cachées, sans jamais les toucher. Il a demandé qu'on lui laisse un jour une bille libre, et le serviteur en a posé une de plus au fond de son coffre.
- **Sidonie-aux-Timbres**, ancien Bras trieur de la Main-d'œuvre remonté en buste, a gardé sa vieille patine sur l'avant-bras gauche. Quand le patron parle de tarifs, elle tient un accord faux qu'on ne peut pas lui reprocher : c'est dans son cylindre.

## 9. Pannes et mort
Goupilles couchées, chaîne rompue, batterie oubliée, moulinet voilé. Une panne pendant une réception se punit : on laisse l'automate muet dans un couloir jusqu'à réparation, parfois des fournées. Il meurt quand le barillet casse sans que la Fonderie juge le remplacement rentable ; son cylindre est alors effacé à la lime et vendu comme laiton, le buste refondu. Quand l'actionnaire change de goût, l'automate change d'air, c'est-à-dire de cames : c'est la refonte à petite échelle, et il perd ce qu'il savait faire la veille.

## 10. Pour la 3D
- **Générateurs** : [paramétriques](../../production/pipeline/generateurs-parametriques.md) pour le cylindre goupillé, les engrenages et la fusée (R-P04).
- **Détail** : à 10 m, le buste au geste figé ; à 1 m, les tringles ; à 10 cm, les goupilles et l'émail retouché.
- **Animation** : cylindre et mains synchronisés à partir d'une même piste sonore ; yeux animés à part, en clés manuelles ; affaissement final de cadence.
- **Plan idéal** : gros plan sur les yeux qui cherchent un allié, mains floues au premier plan frappant le même air pour la centième fois.
