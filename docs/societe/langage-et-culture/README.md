# SOC-CULT : Langage, corps et culture

## Rôle
Ce sous-système dit comment les Ouvrés se parlent, se couvrent, s'attachent, jouent, s'insultent et perdent les leurs, à hauteur de rue et en gestes filmables. Sa règle tient en une ligne de compte : chaque parole, parure ou cadeau dépense de la vapeur, du courant, du ressort ou du métal, et la Fonderie sait compter les quatre. Ce qui échappe à ce compte (un coup sur un carter, une peinture sous une semelle, une bille de limaille) devient le bien le plus gardé d'une chambrée.

## Schéma de fonctionnement

```mermaid
flowchart TD
    C["Corps : anches, sifflet, purges, carter, capots"] --> P["Parler : voix, coups, signes"]
    C --> H["Se couvrir : capes, mailles, peintures"]
    P --> D["Expressions et insultes"]
    H --> R["Reconnaître une travée, une guilde, un lien"]
    R --> L["Naître, s'attacher, mourir"]
    P --> A["Musiques, fresques, silhouettes"]
    F["Fonderie : livret, poste, Huissier, Loi du Tampon"] -->|"facture, saisit, plombe"| P
    F -->|"vend, repeint, interdit"| H
    F -->|"possède le métal du mort"| L
    L -->|"perle du dernier panier"| A
```

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entre | Anches, soufflet, peigne d'écoute | [Mâchoire](../../automate/tete/machoire.md), [oreille et hublot](../../automate/tete/oreille-et-hublot.md) |
| Entre | Gestes gravés (saluer, se mettre en veille) | [Cahier de cames](../../automate/regulateur/cahier-de-cames.md) |
| Entre | Naissance, premier remontage, effacement | [Assembleuse](../../bestiaire/machines-de-la-coulee/assembleuse.md), [presse de refonte](../../bestiaire/machines-de-la-coulee/presse-de-refonte.md) |
| Sort | Rumeurs, coups, chants de file | [Foules](../../ville/vie-de-rue/foules-et-comportements.md), [rituel des quatre minutes](../../energie/poste-de-recharge/rituel-des-quatre-minutes.md) |
| Sort | Capes, bandes de travée, silhouettes | [Gabarits](../../bestiaire/gabarits/chauffeurs-et-soutiers.md), [matériaux](../../image-et-son/materiaux/toiles-goudronnees-et-mailles.md) |
| Sort | Répliques et expressions | [Personnages](../personnages/anselme-0417.md), [ambiances sonores](../../image-et-son/son-et-mouvement/ambiances-par-strate.md) |

Les domaines du grand monde traitent déjà les signaux (LAN-SIG), les argots (LAN-ARG), les noms (LAN-NOM), la musique (SPE-MUS), la mode (SPE-MOD), les rites de mort (CRO-MORT) et l'amitié (VIE-LIEN). Les fiches ci-dessous les citent par code et ajoutent les pièces qu'un accessoiriste peut fabriquer.

## Assemblages

| Fiche | Code | Contenu |
|---|---|---|
| [Voix et langages](voix-et-langages.md) | SOC-CULT-VOIX | anches, sifflet, coups de carter, purges, signes, parleur à lame |
| [Habillage et parures](habillage-et-parures.md) | SOC-CULT-HABIT | cape, tablier de mailles, bande de travée, émail caché, semelle peinte, capuchon à givre |
| [Naissance, amour et mort](naissance-amour-et-mort.md) | SOC-CULT-VIE | premier tic, burette d'accueil, bague sur mesure, clé à cardan, perle du dernier panier, dés du crassier |
| [Musique et arts](musique-et-arts.md) | SOC-CULT-ART | râtelier à seize, chant des six cents temps, fresque d'essuyage, tambour à silhouettes, capot retourné |
| [Insultes et proverbes](insultes-et-proverbes.md) | SOC-CULT-DIT | quarante expressions populaires et le fait derrière chacune |

## Ce que l'on voit et entend à l'image
- Des files où les doigts battent les carters à 2,5 Hz (K-C05) pendant que le premier est branché.
- Des sifflets courts, chacun suivi d'un regard au manomètre.
- Des capes noires percées d'une lucarne de laiton, et sous elles une couleur qui n'apparaît qu'assis.
- Une bille de bronze de 4 mm qu'un doigt enfonce dans la cendre tiède.

## Règles et constantes appliquées
R-B01, R-B02, R-B05, R-B07 ; R-M01, R-M02, R-M07, R-M10 ; R-S01, R-S02 ; R-D01 à R-D06. K-E03, K-E06, K-E08, K-E13, K-E14, K-C05, K-C06, K-C07, K-T01, K-T03, K-P02, K-P08, K-A01, K-A07, K-A08, K-A09, K-G01, K-V04, K-M05, K-M06.
