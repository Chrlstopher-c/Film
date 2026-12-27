# Atelier : fabriquer une pièce

Guide de celui qui modélise. Une **pièce** est une créature, un bâtiment, une structure ou un objet, décrit par un script Python. Le script est la source ; tout le reste se régénère.

## 1. La boucle de travail
1. Lire la ou les fiches de la bible indiquées, puis `docs/production/atelier-reference.md` (toutes les fonctions) et un modèle déjà fait dans `production/pieces/`.
2. Écrire `production/pieces/<famille>/<nom>/modele.py`.
3. `production/atelier/fabriquer.sh production/pieces/<famille>/<nom>` : construit, contrôle, compresse, photographie sous la lumière du jeu. Compter 40 à 90 secondes. Pendant la mise en volume, `--sans-planche` ne prend que 10 secondes.
4. **Regarder** `apercu.png` (et `apercu-cycles.png`) avec l'outil de lecture d'image. Vues sur mesure : `fabriquer.sh <dossier> '30,8,3,0,0.4,0'` écrit `vue.png` (chemin affiché).
5. Corriger. Recommencer. **Quatre passes au minimum** : silhouette, mécanique, habillage, usure et détail. S'arrêter quand plus rien ne gêne dans l'image, pas quand le script tourne.

La sortie de contrôle liste `ERREUR` (à corriger, toujours) et `à voir` (à juger). Une pièce livrée a **zéro ERREUR**.

## 2. Conventions
| Sujet | Règle |
|---|---|
| Unité, repère | centimètre ; Z en haut ; l'avant regarde **−Y** ; X vers la droite de l'image de face |
| Origine | créature : au sol, sous le centre de masse. Bâtiment : milieu de la façade, au niveau de la rue ; la façade est le plan y = 0, le bâtiment s'étend vers +Y. Objet : au sol, au centre |
| Nom | `demarrer('<nom>', '<genre>')` avec le nom du dossier, minuscules, `_`, sans accent |
| Genres et triangles au plus près | creature 62 000 (`heros=True` : 260 000), vehicule 90 000, objet 9 000, menuaille 6 500, batiment 130 000, structure 110 000, colosse 210 000 |
| Matières | uniquement les 45 noms de `matieres.json`. Usure, suie, huile, vert-de-gris sont ajoutés par l'export et le jeu |
| Texte de rue | `panneau(id, p, n, largeur)` avec un id de `jeu/donnees/panneaux.json`. Matricules et plaques de fabricant : `plaque_id` ou `texte` |

Squelette :
```python
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('porteur', 'creature')
# ... géométrie, pivots, cycles, lampes, émetteurs, ancres ...
exporter(dict(titre='Porteur', resume='une phrase', fiche='docs/bestiaire/gabarits/porteurs.md'), taille=(110, 95, 205))
```
`taille=(largeur X, profondeur Y, hauteur Z)` fait vérifier les cotes de la fiche à 7 % près (0 = libre).

## 3. Ce qui fait une pièce digne du film
**La silhouette d'abord.** L'ombre chinoise doit dire le métier et ne ressembler à aucune autre pièce. Avant tout détail : proportions, masses, asymétrie, porte-à-faux. Un corps générique « tronc, tête ronde, deux bras » est refusé.

**La mécanique porte la forme.** On part de l'ossature et des axes, on place les actionneurs avec un vrai bras de levier, on route l'huile, la vapeur et le courant d'une source à un consommateur, puis on capote. Les capots laissent voir le mécanisme : ajours, hublots, tôles manquantes.

| Exigence | Détail |
|---|---|
| Trois échelles | à 10 m la silhouette, à 1 m les organes, à 10 cm les vis, rivets, gravures, joints, graisseurs |
| Engrenages vrais | `train()` ou `engrener()` : même module, bon entraxe, sens opposés. Module dans la norme K-M01, 12 dents au moins. Une roue seule est une ERREUR. Le laiton et les engrenages sont la signature du projet : les montrer partout où ils servent |
| Cinq réponses | énergie, transformation, mouvement, chaleur perdue, entretien : chacune **visible** sur la pièce |
| Contacts | tout touche ce qui le porte. Le contrôle repère les pièces qui flottent |
| Rien de neuf | greffes, plaques rapportées, vis dépareillées, couleurs refaites. Chaque usure vient d'un geste (R-M09) |
| Couleur | deux ou trois matières dominantes et un accent. Laiton, fer noir, une peinture ; pas un nuancier |
| Densité hiérarchisée | des zones chargées contre des zones calmes. Un détail partout égal ne se lit plus |
| Aucune matière vivante (R-B02) | métal, verre, émail, porcelaine, brique, laine de laitier, toile d'amiante, mailles, bitume |

**Écrire court et paramétré** : boucles, fonctions locales, `for s in (1, -1)` pour la symétrie. Varier volontairement un côté de l'autre. Utiliser `rivets_ligne`, `couronne_vis`, `tole`, `balayage`, `conduite(coude=...)` plutôt que des primitives nues. En mode jeu les fonctions allègent d'elles-mêmes les petits rayons.

## 4. Mouvement
Un **pivot** est un axe réel. Tout ce qui est créé dans `with pris(p):` le suit. Une chaîne : `epaule = pivot('epaule', P, tronc, axe)` puis `coude = pivot('coude', P2, epaule, axe)`.
- **Perpétuel** (roues, volants, pistons, balanciers) : paramètre `tours=` de `roue` et `train`, ou `rotor`, `piston`, `oscillant`. Le jeu les ralentit quand la créature refroidit. Ne jamais les échantillonner dans un cycle.
- **Vérins et bielles** : toujours `pivots=(A, B)` pour qu'ils suivent les deux bouts.
- **Cycles** : `cycle('marche', 1.2, pose, avance=1.3)` où `pose(t)` remet les pivots avec `tourner(p, x=, y=, z=)` ou `placer`. `t` va de 0 à 1 et la pose en 1 égale celle en 0.

| Genre | Cycles attendus |
|---|---|
| Gabarits, personnages | `repos` (3 à 6 s, vivant : poids, regard, soupapes), `marche` (`avance` en mètres par cycle, pieds sans glissement grâce à `patte`), `travail` (le geste du métier), `parle`, `froid` (recroquevillé, lent). Héros : aussi `recharge`, `peur` et les gestes de sa fiche |
| Bras, fixes, machines | `repos`, `travail`, `parle` si elle parle |
| Rouleurs | `repos`, `marche` (caisse qui tangue, `avance` = 1 si les roues sont des `rotor`) |
| Volants, menuaille | `repos`, `marche` (vol ou course) |
| Bâtiments, structures | aucun cycle obligatoire ; machines internes en `rotor`, `piston` ; portes : pivot + cycle `ouvre` non bouclé (`boucle=False`) |

Une machine lourde a de l'inertie : départ lent, dépassement, rattrapage. Pas de sinus identique partout.

## 5. Ce que le jeu lit dans la pièce
| Fonction | Emploi |
|---|---|
| `lampe(...)`, `lampe_ampoule(...)` | sources de lumière réelles. Mettre un vrai luminaire autour. `ombre=True` seulement pour une ou deux sources maîtresses |
| `vapeur(p, d, genre=...)` | là où quelque chose fuit, brûle ou purge : vapeur, fumee, suie, etincelles, goutte, braises, chaleur |
| `ancre('regard', p, n)` | les yeux d'une créature |
| `ancre('main', p, n, parent=pivot, cote='droite')` | prise d'objet |
| `ancre('prise_vapeur' / 'prise_courant', p, n)` | injection et batterie |
| `ancre('interaction', p, n, action='...')` | où le joueur agit |
| `ancre('poste', p, n, metier='...')` | où un habitant se tient pour travailler, n = direction de son regard |
| `ancre('file', p, n, rang=0)` | places d'attente, dans l'ordre |
| `ancre('assise', p, n)` | place assise ou adossée |
| `ancre('porte', p, n, classe='P3', largeur=100, vers='interieur')` | passage |
| `ancre('chemin', p, id='a', liens='b,c')` | nœud de circulation à l'intérieur ou en hauteur |
| `ancre('accroche', p, n, sorte='...')` | où l'on peut pendre une lanterne, une conduite, une affiche |
| `collision(objet)`, `boite_col(centre, dims, Mx)` | ce qui arrête un corps ou le porte. Bâtiments et structures : sols, murs, garde-corps, **rampes inclinées à la place des marches**. Volumes simples, moins de 3 000 triangles. Créatures : rien |

## 6. Monter un bâtiment
La loi est `docs/production/charte-des-batiments.md` : un bâtiment est une machine où l'on entre. `archi.py` donne les murs, les ouvertures, l'ossature et les toits ; `machines.py` donne les organes qui bougent.
1. Imports : `from archi import *; from machines import *` après `base`, `meca`, `anim`. Origine au milieu de la façade, au niveau de la rue.
2. Repère de façade : `F = pan((0, 0, 0))`. X court le long du mur, Z monte, **−Y sort vers la rue**. Quatre faces d'un volume : `f = faces(1440, 1000)`, puis `Mx, l = f['avant']` (aussi `droite`, `arriere`, `gauche`). Décaler : `dec(Mx, x=, y=, z=)`.
3. Choisir **la machine avant le mur** : quel organe dit le métier, d'où vient sa vapeur, où elle s'échappe. Lui réserver sa baie, son toit ou sa saillie.
4. Façade : `facade(Mx, l, niveaux, style, motif, graine=n)`. Styles `cendre`, `presses`, `fonderie`. `motif` : une chaîne par niveau, du bas vers le haut, une lettre par travée. `F` fenêtre, `P` porte, `.` mur plein ; les autres lettres sont dans la référence. `F['haut']` rend la cote du dessus, `F['baies']` les ouvertures.
5. Mur sur mesure : liste de `baie(x, z, l, h, genre)` et `baie_porte(x, 'P3')`, puis `mur(Mx, l, h, baies)`, puis `fenetre(Mx, b)` ou `porte(Mx, b)` pour chacune. Un mur sans baie déclarée n'est pas percé.
6. Aux angles, passer `onglets` à `soubassement`, `bandeau` et `corniche` : les moulures se rejoignent.
7. Toit : `terrasse`, `pan_zinc`, `sheds`, puis au moins cinq organes de tailles différentes.
8. Collisions : `mur`, `plancher`, `escalier` (rampe) et `garde_corps` posent les leurs. Une porte `ouverte` laisse passer ; une porte `battante` n'arrête personne.
9. Tout traverse ce qui le porte de 1 à 2 cm. Poser un `Lot('Trottoir')` sous ce qui tient au sol devant la façade.
10. `graine` différente sur chaque appel : deux façades de même graine ont les mêmes réparations.
11. Finir par les sept questions du test du bloc, sur les quatre faces.

```python
F = pan((0, 0, 0)); f = facade(F, 960, 3, 'presses', ['FPGF', 'FFFF', 'OFFO'], graine=11)
for (Mx, l) in [v for k, v in faces(960, 800).items() if k != 'avant']: mur(Mx, l, f['haut'], [])
terrasse(-480, 480, 0, 800, f['haut'])
souche((-300, 500, f['haut']), graine=3); citerne((250, 520, f['haut'])); ventilateur((0, 300, f['haut']))
```
Coûts : façade de 9,6 m à trois niveaux, 11 300 à 11 600 triangles (`detail=0` : 9 100 à 9 500 ; `detail=2` : 11 900 à 12 200).

## 7. Pièges connus
- Un objet déjà attaché à un pivot ne se rattache pas : créer dans le bon `with pris(...)`.
- `rotor`, `piston`, `oscillant` prennent un **objet** dont l'axe Z local est l'axe de rotation (`tour`, `roue` conviennent).
- Les appuis au sol sont à z = 0 exactement, au repos.
- Les surfaces d'une pièce posée sur une autre doivent se pénétrer de 1 à 2 mm : ni jour, ni faces confondues.
- Pour percer une tôle, donner des trous à `plaque`. Pas de booléens.
- Un panneau plat de plus de 60 cm sans nervure, joint, rivet ni bosse paraît faux.
- `tolerer=('Nom',)` dans `exporter` n'excuse que des pièces réellement tenues autrement (magnétisme, flottaison).
- Ne jamais modifier `production/atelier/` depuis une pièce. Un manque se signale dans le compte rendu.
