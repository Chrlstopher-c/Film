# Hautfourneau (projet Film)

Jeu 3D, à lancer comme une application de bureau sur la carte graphique du PC. Canon du monde : `docs/00-canon/`.

## Jouer

Il faut [Git](https://git-scm.com/downloads) et [Node.js](https://nodejs.org) 22.12 ou plus récent. Les commandes sont les mêmes dans PowerShell et dans un terminal Mac ou Linux.

```sh
git clone --depth 1 --filter=blob:none --sparse --branch claude/fervent-heisenberg-w49sxg https://github.com/Chrlstopher-c/Film.git
cd Film
git sparse-checkout set jeu production/atelier
cd jeu
npm install
npm start
```

La branche `main` est vide : gardez le `--branch`. `production/atelier` contient la table des matières, lue à la construction du jeu.

| Ce qui se télécharge | Taille |
|---|---|
| Dépôt, version allégée (le dépôt entier avec son historique : 1,5 Go) | environ 150 Mo |
| Electron, au premier `npm start` | environ 120 Mo |
| Sur le disque après installation et construction | environ 900 Mo |

Ensuite, depuis `Film/jeu` : `npm start` pour jouer, `git pull` puis `npm install` puis `npm start` pour mettre à jour.

## Un exécutable à double-cliquer

```sh
npm run paquet
```

Le résultat est dans `jeu/sortie/Hautfourneau-<système>-<processeur>/` : `Hautfourneau.exe` sous Windows, `Hautfourneau.app` sur Mac, `Hautfourneau` sous Linux. Gardez le dossier entier. Il se construit pour la machine qui lance la commande.

## Dans le jeu

- Plein écran au lancement, `F11` bascule, `Échap` reste au jeu, `Alt+F4` (Mac : `Cmd+Q`) ou « Quitter le jeu » dans l'arrêt (`P`) ferment.
- L'arrêt règle l'image : qualité, échelle de rendu (50 à 200 %), résolution dynamique, limite d'images par seconde, champ de vision. Il affiche la carte graphique utilisée.
- Au premier lancement : Ultra sur une carte dédiée, Haute sinon.
- `I` affiche les images par seconde et la taille d'image calculée.
- La sauvegarde reste d'un lancement à l'autre (elle est distincte de celle du navigateur).

## Si ça coince

- **PowerShell refuse `npm`** (« l'exécution de scripts est désactivée ») : tapez `npm.cmd` à la place de `npm`.
- **Le jeu dit « puce intégrée » alors que le PC a une carte** (Windows) : Paramètres, Système, Affichage, Graphiques, ajoutez `Hautfourneau.exe` (ou `jeu\node_modules\electron\dist\electron.exe`), choisissez « Performances élevées ».
- **Linux, portable NVIDIA** : `__NV_PRIME_RENDER_OFFLOAD=1 __GLX_VENDOR_LIBRARY_NAME=nvidia npm start`
- **Linux, message sur `chrome-sandbox`** : `npm start -- --no-sandbox`
- **Mac, exécutable non signé refusé** : clic droit, Ouvrir.

## Développer

Depuis `jeu/` : `npm run dev` (navigateur), `npm run types`, `npm run essais`.
