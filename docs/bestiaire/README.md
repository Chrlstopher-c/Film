# BES : Bestiaire

[Canon](../00-canon/03-constantes.md) · [Règles](../00-canon/02-regles.md) · [Nomenclature](../00-canon/05-nomenclature.md)

## Rôle

Le bestiaire décrit tout ce qui se meut, travaille, surveille, pousse ou rouille dans Hautfourneau : des Ouvrés conscients, des bêtes à ressort sans esprit propre à parler, et des installations que personne n'a voulu vivantes. Chaque espèce a un métier qui décide de sa forme (R-B03), une source d'énergie, une façon de s'exprimer (R-B05) et quelqu'un qui paie quand elle tombe en panne. Les familles de taille sont fixées de K-B01 à K-B09 ; un plan large en montre au moins cinq (R-B04).

## Enchaînement des sous-systèmes

```mermaid
flowchart LR
    COUL["Machines de la coulée"] -->|"corps neufs et dette"| METIERS["Métiers : gabarits, Bras, colosses, rouleurs, rampants, volants, nageurs, fixes"]
    METIERS -->|"limaille, huile, pièces perdues"| MEN["Menuaille"]
    METIERS -->|"fuites, cendre, rallonges"| FLORE["Flore mécanique"]
    METIERS -->|"travail inscrit au livret"| NOB["Noblesse de la Verrière"]
    ORDRE["Ordre et police"] -->|"compte, coupe, saisit"| METIERS
    ORDRE -->|"corps au Fourgon"| COUL
    COUL -->|"pièces détournées"| CHI["Greffes et chimères"]
    ORDRE -->|"morts sur les registres"| CHI
    CHI -->|"services sans tampon"| METIERS
    NOB -->|"échéances et rendement"| ORDRE
```

## Sous-systèmes et fiches

| Sous-système | Ce qu'on y trouve | Fiches |
|---|---|---|
| [Menuaille](menuaille/README.md) | Petites bêtes à ressort, K-B01 | [araignées](menuaille/araignees-tireuses-de-fil.md), [chaîne alimentaire](menuaille/chaine-alimentaire.md), [phalènes](menuaille/phalenes-de-suie.md), [puces](menuaille/puces-de-came.md), [rats](menuaille/rats-de-laiton.md), [scarabées](menuaille/scarabees-riveurs.md) |
| [Gabarits](gabarits/README.md) | Travailleurs à jambes, K-B02 | [ajusteurs](gabarits/ajusteurs-a-quatre-bras.md), [chauffeurs](gabarits/chauffeurs-et-soutiers.md), [coursiers](gabarits/coursiers.md), [petites coulées](gabarits/petites-coulees.md), [porteurs](gabarits/porteurs.md), [veilleurs](gabarits/veilleurs-de-nuit.md) |
| [Main-d'œuvre](main-d-oeuvre/README.md) | Bras boulonnés, K-B03 | [forge](main-d-oeuvre/bras-de-forge.md), [poutre](main-d-oeuvre/bras-de-poutre.md), [soudeur](main-d-oeuvre/bras-soudeur-et-riveur.md), [trieur](main-d-oeuvre/bras-trieur.md), [colonie](main-d-oeuvre/colonie-de-bras.md) |
| [Rouleurs](rouleurs/README.md) | Véhicules conscients, K-B04 | [convoi minier](rouleurs/convoi-minier.md), [fiacres](rouleurs/fiacres-a-ressort.md), [locomotives](rouleurs/locomotives-sans-foyer.md), [rouleaux](rouleurs/rouleaux-et-balayeuses.md), [tramways](rouleurs/tramways.md) |
| [Rampants](rampants/README.md) | Gaines et galeries, K-B05 | [fouisseur](rampants/fouisseur-de-cendre.md), [inspecteur](rampants/inspecteur-de-chaudiere.md), [ramoneur](rampants/ramoneur-annele.md), [réparateur](rampants/reparateur-de-fuites.md), [scolopendre](rampants/scolopendre-de-conduite.md) |
| [Volants](volants/README.md) | Au-dessus de la foule, K-B06 | [laveuses](volants/aerostat-vivant.md), [allumeurs](volants/allumeurs-de-lampes.md), [guetteurs](volants/guetteurs-de-brume.md), [nuée de phalènes](volants/nuee-de-phalenes.md), [pigeons](volants/pigeons-telegraphes.md) |
| [Nageurs](nageurs/README.md) | Canal et bassins, K-B07 | [brise-glace](nageurs/brise-glace.md), [dragueur](nageurs/dragueur.md), [filtreurs](nageurs/filtreurs.md), [péniche](nageurs/peniche-vivante.md), [plongeurs](nageurs/plongeurs-de-citerne.md) |
| [Colosses](colosses-de-chantier/README.md) | Chantiers géants, K-B08 | [porteur de quartier](colosses-de-chantier/colosse-porteur-de-quartier.md), [excavatrice](colosses-de-chantier/excavatrice-a-godets.md), [grue](colosses-de-chantier/grue-marcheuse.md), [marteleur](colosses-de-chantier/marteleur-de-pieux.md), [poseur de ponts](colosses-de-chantier/poseur-de-ponts.md) |
| [Fixes](fixes/README.md) | Scellés à la ville, K-B09 | [ascenseurs](fixes/ascenseurs.md), [fontaines](fixes/fontaines-a-huile.md), [horloges](fixes/horloges-publiques.md), [orgues et crieurs](fixes/orgues-et-crieurs.md), [portes](fixes/portes-et-concierges.md) |
| [Machines de la coulée](machines-de-la-coulee/README.md) | Naissance et refonte | [assembleuse](machines-de-la-coulee/assembleuse.md), [graveuse](machines-de-la-coulee/graveuse-de-cames.md), [matrice](machines-de-la-coulee/matrice-de-coulee.md), [presse](machines-de-la-coulee/presse-de-refonte.md), [trieuse](machines-de-la-coulee/trieuse-de-membres.md) |
| [Ordre et police](ordre-et-police/README.md) | Comptage, coupure, saisie | [Fourgon](ordre-et-police/fourgon-de-refonte.md), [Huissier](ordre-et-police/huissier-de-chaleur.md), [œil de rue](ordre-et-police/oeil-de-rue.md), [peloton](ordre-et-police/peloton-de-surveillance.md), [Vannier](ordre-et-police/vannier.md) |
| [Noblesse](noblesse-de-la-verriere/README.md) | La strate haute, sans feu | [actionnaires](noblesse-de-la-verriere/actionnaires-de-porcelaine.md), [automates](noblesse-de-la-verriere/automates-de-salon.md), [dames-pendules](noblesse-de-la-verriere/dames-pendules.md), [enfants de cristal](noblesse-de-la-verriere/enfants-de-cristal.md), [serviteurs](noblesse-de-la-verriere/serviteurs-silencieux.md) |
| [Flore mécanique](flore-mecanique/README.md) | Dépôts, cônes, conduites rallongées | [arbre à soupapes](flore-mecanique/arbre-a-soupapes.md), [champignons](flore-mecanique/champignons-de-cendre.md), [jardins](flore-mecanique/jardins-de-la-verriere.md), [lierre](flore-mecanique/lierre-de-tuyaux.md), [mousses](flore-mecanique/mousses-de-condensation.md) |
| [Greffes et chimères](greffes-et-chimeres/README.md) | Corps modifiés sans poinçon | [Caniveaux](greffes-et-chimeres/chimeres-de-ruelle.md), [demi-corps](greffes-et-chimeres/demi-corps.md), [géants déchus](greffes-et-chimeres/geants-dechus.md), [Chœur des têtes](greffes-et-chimeres/le-choeur-des-tetes.md), [doubles](greffes-et-chimeres/ouvres-doubles.md) |

## Cinq choses à retenir

1. La silhouette annonce le métier avant que la créature ne bouge.
2. Toute machine paie son énergie : une cuve, un ressort, une batterie ou une conduite, et une chaleur perdue que quelqu'un vient chercher.
3. Le métal d'un mort revient dans le corps d'un autre ; la Fonderie le vend au prix du neuf.
4. Aucune espèce n'est à l'abri du comptage : ce qui fuit, lève, pèse ou dort finit sur une facture.
5. Rien n'est neuf sans raison : greffes, rivets rapportés et numéros frappés racontent chaque vie.
