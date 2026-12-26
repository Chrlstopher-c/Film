# PRO-PIPE-ORG Organisation des fichiers

## Fonction

Retrouver, pour n'importe quel triangle à l'écran, le script qui l'a fait, la fiche qui l'a commandé et la licence de ce qu'il emprunte. Interdire l'entrée à ce qui contredit le canon.

## Principe et calculs

**La source est le texte.** Scripts, `fiche.json` et registres sont versionnés ; `.blend`, `.brut`, bibliothèques compilées et caches se refont (`.gitignore`). Le `.blend` de la V2 pèse 51,8 Mo, ses scripts 69 Ko : un rapport de 750. Trente versions du binaire feraient 1,5 Go pour une différence illisible.

```mermaid
flowchart TD
    R["Dépôt"] --> D["docs : la bible"]
    R --> P["production"]
    R --> J["jeu : src, donnees, public"]
    R --> H["personnages/0417 : v1 et v2"]
    P --> A["atelier : bibliothèque commune"]
    P --> PI["pieces/famille/nom"]
    P --> T["textures et cuisson"]
    PI --> F["modele.py, fiche.json, apercu.png"]
    F -->|"export"| B["jeu/public/pieces"]
```

Les contrats entre modules sont fixés dans `docs/production/contrats.md` : on les change là avant de changer le code.

## Pièces

### PRO-PIPE-ORG-01 Script de pièce `modele.py`

| Champ | Valeur |
|---|---|
| Emplacement | `production/pieces/<famille>/<nom>/` |
| Premier appel | `demarrer(nom, genre)` : vide la scène, prépare les matières, fixe la tolérance |
| Dernier appel | `exporter(fiche, taille=(l, p, h), au_sol=…)` : contrôle puis écrit |
| Interdit | modéliser à la main, lire la scène d'un autre script, tirer au hasard sans graine |
| Défaillance | deux passages donnant deux nombres de triangles : une graine manque |

### PRO-PIPE-ORG-02 Fiche machine `fiche.json`

| Champ | Valeur |
|---|---|
| Contenu | code, titre, genre, taille en cm, masse en kg, organes, pivots, cycles, canaux d'expression |
| Exemple | `{"code": "BES-MEN-RAT", "genre": "menuaille", "taille": [26, 6, 4.5], "masse": 0.42}` |
| Règle | chaque nombre vient de la fiche P3 ou porte `"local": true` (R-F01) |
| Le jeu lit | titre, métier, espèce ; les prix et textes restent dans `jeu/donnees/` |
| Défaillance | cote changée dans le script seul : la fiche ment, le contrôle de taille refuse au-delà de 7 % plus 1 cm |

### PRO-PIPE-ORG-03 Nomenclature des objets

| Champ | Valeur |
|---|---|
| Noms | français sans accent : `Fut`, `Presse_etoupe`, `Vis`, `Chaine` |
| Code de pièce | propriété `o['code'] = 'BES-BRAS-FORGE-03'` sur tout objet d'un organe (à généraliser) |
| Repères | centimètres, Z vers le haut, avant vers −Y, sol à z = 0 ; l'export passe en mètres, Y vers le haut |
| Pivots | nom du côté et de l'axe : `coude_D`, `azimut`, `barillet` |
| Volumes invisibles | préfixe `COL` pour les collisions, `ANCRE_` pour les points lus par le jeu |
| Défaillance | pièce nommée `Cube.012` : introuvable quand le contrôle la signale comme flottante |

### PRO-PIPE-ORG-04 Matières partagées

| Champ | Valeur |
|---|---|
| Liste | `production/atelier/matieres.json`, 45 matières, indices fixes |
| Absents | toute matière vivante (R-B02) et le plastique |
| Refus | un nom hors liste arrête l'export |
| Film | `base.demarrer` importe `matieres_film.py`, absent à la rédaction : le mode `film` s'arrête à l'import. Premier fichier à écrire, à partir de `metal()` |

La V2 nomme ses matières en anglais ; table de passage, à poser dans la propriété `jeu` :

| V2 | Liste | V2 | Liste |
|---|---|---|---|
| `brass`, `brass_polished` | `laiton` | `enamel` | `email_blanc` |
| `steel` | `acier` | `acier_frotte` | `acier_poli` |
| `iron`, `fer_noir` | `fer_noir` | `dark` | `fonte` |
| `copper` | `cuivre` | `glass`, `amberglass` | `verre`, `verre_ambre` |
| `ink`, `redink` | `encre`, `encre_rouge` | `toile_goudronnee` | `toile` |
| `glow`, `glowhot` | `lampe` | `glowdim` | `lueur` |

`bronze`, `braise` et `trou` gardent leur nom.

### PRO-PIPE-ORG-05 Sorties non versionnées

| Champ | Valeur |
|---|---|
| `.brut` | en-tête JSON puis tableaux : positions, normales, textures, couleurs d'usure, matière, os, triangles, cycles, collisions |
| Dossier | variable `ATELIER_TMP`, par défaut `/tmp/atelier` |
| Aperçu | `apercu.png` versionné, 360 × 540 : la preuve visible de la pièce |
| Défaillance | `.brut` plus vieux que son script : le jeu montre une pièce disparue ; comparer les dates avant d'empaqueter |

### PRO-PIPE-ORG-06 Registre des emprunts

| Champ | Valeur |
|---|---|
| Sources admises | CC0 seulement (R-P01) : ambiances lumineuses et photos de métaux, briques, pierres |
| Registre | `textures.json` : nom, taille en mètres, source, licence ; même table pour les polices et leurs fichiers de licence |
| Refus | image sans ligne au registre ; tout élément d'une oeuvre existante (R-P06) |
| Téléchargement | une fois, rangé dans un cache hors dépôt ; jamais pendant un rendu |

### PRO-PIPE-ORG-07 Quarantaine de la V1

La V1 reste une étude de matière. Une partie de sa chaîne contredit R-B01 et R-B02 et ne doit plus être appelée.

| Élément | Sort |
|---|---|
| `prep.py`, `prep1.py`, `cloth.py`, `run.sh` | bannis : maillages et simulation d'origine organique, téléchargement associé |
| Matières `skin`, `eyeball`, `tear`, `hair`, `beard`, `brow`, `leather`, `strap`, `cloth` de `mats.py` | à purger aussi de la V2, qui les garde en bibliothèque sans les poser |
| `lib.py` | gardé pour lecture ; rien ne l'importe depuis `production/` |
| `metal()` de `mats.py` | gardé pour le film : usure par occultation et arêtes |
| Lunette, couronne d'échappements, manomètre | refaits avec l'atelier |

### PRO-PIPE-ORG-08 Environnement d'exécution

| Champ | Valeur |
|---|---|
| Blender | module `bpy==5.3.1` et `numpy` dans un environnement Python isolé, sans interface |
| Compilateur | `gcc` avec OpenMP, pour `ao.c` (occultation, 72 rayons par sommet) |
| Modes | `ATELIER_MODE=jeu` ou `film` |
| Reproductibilité | même version de `bpy` pour tous : la conversion des courbes change d'une version à l'autre |
| Défaillance | `-march=x86-64-v3` refusé par un vieux processeur : retirer l'option |

## Montage

1. Créer l'environnement et exporter une pièce d'essai : le contrôle tourne dans `exporter`. 2. Créer le dossier de la pièce, recopier les cotes de la fiche dans `fiche.json`. 3. Écrire `modele.py`. 4. Exporter, lire les erreurs, corriger. 5. Rendre `apercu.png`. 6. Lancer `docs/outils/verifier.py` si la fiche a bougé.

## Pannes et réparation de fortune

Deux agents qui touchent le même fichier : la règle des contrats est un module par auteur. Cache de textures perdu : `production/textures/fabriquer.py` refait les images. Fiche absente : on n'écrit pas la pièce (R-P02), on écrit la fiche.

## Pour la 3D

L'export fusionne tous les objets en un seul jeu de tableaux, chaque sommet portant sa matière et son os : mille objets ne coûtent rien au jeu, mais ils coûtent au script. Le champ `fiche` de `exporter` voyage jusqu'au jeu, qui peut ainsi nommer ce que le joueur regarde.

## Un détail qui raconte

Le dossier de la V1 contient encore le script qui allait chercher un corps tout fait chez un tiers. Il reste là, débranché : c'est la seule preuve de l'ancien héros, et personne ne doit le relancer.
