# Contrats techniques

Chaque module s'écrit contre ces interfaces. Changer un contrat se fait ici d'abord. Unités du jeu : mètre, seconde, repère main droite, **Y vers le haut**, avant d'une créature vers **+Z**. Blender reste en centimètres, Z vers le haut, avant vers −Y : l'export convertit.

## 1. Arborescence
| Dossier | Contenu |
|---|---|
| `production/atelier/` | bibliothèque Blender commune, export, contrôle |
| `production/pieces/<famille>/<nom>/` | `modele.py` (source), `fiche.json`, `apercu.png` |
| `production/cuisson/` | calcul des volumes de lumière |
| `jeu/src/` | `noyau/` `rendu/` `monde/` `vie/` `joueur/` `recit/` `son/` `interface/` |
| `jeu/donnees/` | registre lu par le jeu (JSON) |
| `jeu/public/` | `pieces/*.bin`, `textures/`, `volumes/`, `polices/` |

TypeScript strict, modules ES, aucune dépendance hors `three` et `three-mesh-bvh`. Pas de WebAssembly. Noms de fichiers, classes et fonctions en français sans accent. Un module ne touche pas aux fichiers d'un autre.

## 2. Matières
Liste fermée. L'indice est celui du jeu, l'ordre ne change jamais. `T` = texture répétable.

| # | Nom | T | Emploi |
|---|---|---|---|
| 0 | laiton | T | laiton frotté, capots, instruments |
| 1 | laiton_mat | T | laiton bruni, vieilli |
| 2 | cuivre | T | conduites, vert-de-gris par la patine |
| 3 | bronze | T | paliers, pièces de frottement |
| 4 | fer_noir | T | fer forgé noirci, série III |
| 5 | fonte | T | fonte moulée, grain gras |
| 6 | acier | T | acier usiné, stries fines |
| 7 | acier_poli | T | tiges, axes |
| 8 | tole | T | tôle grise tachée |
| 9 | tole_rouillee | T | tôle attaquée |
| 10 | zinc | T | toitures |
| 11 | fer_blanc | T | affiches embouties, bidons |
| 12 | peinture_noire | T | peinture écaillée sur fer |
| 13 | peinture_verte | T | vert bouteille |
| 14 | peinture_rouge | T | minium, oxyde |
| 15 | peinture_creme | T | crème de gare |
| 16 | peinture_bleue | T | bleu de Prusse |
| 17 | brique | T | brique encrassée, appareil anglais |
| 18 | brique_vernissee | T | carreau de métro crème, joints noirs |
| 19 | pierre | T | pierre de taille noircie |
| 20 | pave | T | pavés de laitier moulé |
| 21 | beton | T | béton de mâchefer |
| 22 | email_blanc | T | émail, éclats rouillés |
| 23 | email_bleu | T | émail bleu de rue |
| 24 | porcelaine | T | noblesse de la Verrière |
| 25 | verre | | verre clair, passe transparente |
| 26 | verre_ambre | | lentilles |
| 27 | vitre_sale | | fenêtres, pièce simulée derrière |
| 28 | charbon | T | tas, soutes |
| 29 | cendre | T | sol de scorie et de cendre |
| 30 | bitume | T | goudron lissé |
| 31 | toile | T | toile d'amiante goudronnée |
| 32 | mailles | T | cotte de mailles |
| 33 | laine_laitier | T | calorifuge |
| 34 | refractaire | T | brique de four |
| 35 | braise | | émissif rouge orangé |
| 36 | lampe | | émissif filament |
| 37 | lueur | | émissif faible, chaud |
| 38 | arc | | émissif bleu-blanc |
| 39 | signal_rouge | | émissif rouge |
| 40 | encre | | noir de gravure |
| 41 | encre_rouge | | zone rouge des cadrans |
| 42 | trou | | noir absorbant |
| 43 | plaque_sol | T | tôle larmée de passerelle |
| 44 | carreau_ciment | T | sol intérieur |

## 3. Textures
`jeu/public/textures/<nom>_c.webp` couleur sRGB sans ombre cuite ; `<nom>_n.webp` R et V = normale (OpenGL, +Y), B = hauteur ; `<nom>_r.webp` R = rugosité, V = patine (0 neuf, 1 oxydé ou écaillé), B = creux. 1024 × 1024, répétables sans couture ni motif reconnaissable. `textures.json` : `{nom: {taille_m, source, licence}}`. Total sous 16 Mo.

## 4. Volumes de lumière
Grille régulière, cellule cubique. Deux volumes RGBA8 : `ciel.bin` (lumière du dehors pour un ciel de luminance 1) et `lampes.bin` (toutes les lampes allumées). R = racine(A / A_max) × 255, VBA = d × 127,5 + 127,5, avec A = moyenne sphérique de la luminance incidente, d = vecteur moyen normalisé (|d| de 0 diffus à 1 directionnel). Ordre : x le plus rapide, puis y (haut), puis z. `volumes.json` : `{origine:[x,y,z], dims:[nx,ny,nz], cellule, max_ciel, max_lampes}`.

`cuisson <scene.bin> <lampes.bin> <dossier_sortie> x y z nx ny nz cellule [rayons] [rebonds]`
- `scene.bin` : `CUIS`, u32 nb triangles, puis par triangle 9 f32 (sommets), f32 albédo, f32 émission, u32 drapeaux (1 = deux faces, 2 = laisse passer la moitié).
- `lampes.bin` : `LAMP`, u32 nb, puis par lampe 3 f32 position, 3 f32 direction, f32 cos intérieur, f32 cos extérieur, f32 intensité (cd), f32 rayon de la source, f32 portée. Direction nulle = omnidirectionnelle.

## 5. Vie
`jeu/src/vie/` est un noyau pur, sans rendu, déterministe pour une graine donnée. Il avance par `avancer(dt)` et publie des événements. Le rendu lit l'état, il ne le modifie pas.

## 6. Son
Tout est synthétisé, rien n'est téléchargé. `Son.demarrer()` depuis un geste du joueur, puis `jouer(nom, {position, volume, hauteur})`, `boucle(nom, options)` qui rend une poignée, `ambiance(etat)`, `parler(texte, voix, position)`.

## 7. Panneaux
Les textes du monde viennent de `jeu/donnees/panneaux.json` et sont dessinés à l'exécution dans un atlas. Aucune texture ne contient de texte en dur.
