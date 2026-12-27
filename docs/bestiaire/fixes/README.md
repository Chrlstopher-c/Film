# Fixes : ceux qui sont des lieux (BES-FIX)

## Rôle
Les Fixes sont des Ouvrés conscients scellés dans la maçonnerie, où ils tiennent lieu de porte, d'horloge, d'ascenseur, d'orgue, de fontaine ou de caisse (K-B09 : de 0,3 à 40 m, énergie prise au réseau). Ils ne peuvent ni fuir, ni se cacher, ni détourner le regard : tout ce qui passe devant eux s'inscrit quelque part dans leur mécanisme. Ils sont la mémoire des quartiers, leurs commères et, qu'ils le veuillent ou non, les registres que l'Huissier de chaleur vient lire.

Les [postiers](../../energie/poste-de-recharge/le-postier-vivant.md), qui sont aussi des Fixes, ont leur propre dossier.

## Schéma de fonctionnement

```mermaid
flowchart LR
  VE["Veine 10 bar ou Capillaire 4 bar"] --> VI["Vanne d'isolement, manomètre, purge"]
  CC["Courant continu 110 V"] --> TB["Coupe-circuit de scellement"]
  VI --> CO["Corps : vérins, serpentins, pistons"]
  TB --> MO["Moteurs, verrous, soufflerie"]
  MO --> RM["Remontoir"]
  RM --> BA["Barillet : 30 h"]
  BA --> RG["Régulateur et cahier de cames"]
  RG --> CO
  RG --> MO
  CO --> SE["Ce que le lieu fait : ouvrir, sonner, porter, chanter, verser"]
  SE --> ME["Registre du lieu"]
  RG --> PA["Boîte à parole"]
  PA --> PV["Porte-voix de façade vers les voisins"]
  ME --> HU["Lecture par l'Huissier"]
```

## Ce que tous les Fixes ont en commun

**Le scellement.** Un Fixe est coulé à la Fonderie, puis amené en pièces et scellé : tiges à bout fendu noyées dans la brique, mortier, rivets (K-M06). Sa plaque porte série, matricule, date de scellement et « Propriété de la Fonderie » (R-S02). Il compte son âge à partir de ce jour.

**La prise.** Force et chaleur viennent des réseaux (K-N06, K-N07). L'esprit reste horloger : balancier, [cahier de cames](../../automate/regulateur/cahier-de-cames.md), barillet de 30 h (K-E13). Quand le quartier est coupé, les moteurs se taisent mais l'esprit veille encore 30 h, puis il faut qu'un voisin le remonte à la clé carrée de 9 mm, 40 tours (K-E14, R-M08). Remonter la porte d'en face pendant une coupure est un devoir que personne n'a écrit.

**La boîte à parole** (local). Un soufflet de toile d'amiante goudronnée de 2 L, une anche de laiton, trois cavités dont les parois sont des volets mus par cames, et une fente mince pour les sifflantes. La position des volets fait les voyelles, des clapets coupent les consonnes. Débit : environ trois syllabes par seconde. Le vocabulaire est celui gravé au scellement, augmenté de ce qu'un graveur a bien voulu ajouter : une vieille porte parle vieux.

**Le porte-voix de façade** (local). Un tube de cuivre de Ø 25 court sous les corniches d'un Fixe à l'autre, avec un clapet à chaque bout. Le son met 0,6 s à parcourir 200 m à −9 °C (célérité 326 m/s). Ni radio, ni électricité (R-M07). La rumeur avance de façade en façade, et chacun la déforme un peu.

**La dette.** Un Fixe doit le prix de son corps comme tout Ouvré, et sa vapeur est inscrite à son [livret](../../societe/economie/livret-et-calcul-de-la-dette.md) au cours d'un therme par kilogramme (K-A01). Il est le débiteur parfait : on sait toujours où le trouver.

**L'ennui.** Un corps qui ne se déplace pas et un esprit qui ne s'arrête pas. Les Fixes comptent : passants, gouttes, rivets d'en face. Ils parient entre eux sur l'heure du prochain porteur, donnent des sobriquets, inventent des querelles qu'ils entretiennent des années. Un Fixe qui cesse de commérer inquiète plus qu'un Fixe qui fume.

## Interfaces

| Sens | Quoi | Vers ou depuis |
|---|---|---|
| Entre | Vapeur de Veine ou de Capillaire | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Entre | Coupure ou rétablissement | [Vannier](../ordre-et-police/vannier.md), [vannes](../../energie/reseau-vapeur/vannes.md) |
| Entre | Courant continu 110 V (K-N07) | [Câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Sort | Registres de passage, d'heures et de vidanges | [Huissier de chaleur](../ordre-et-police/huissier-de-chaleur.md), [surveillance mécanique](../../societe/lois-et-propagande/surveillance-mecanique.md) |
| Sort | Condensats et fuites | [Purges, fuites et dilatation](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md) |
| Sort | Rumeurs, airs, annonces | [Foules et comportements](../../ville/vie-de-rue/foules-et-comportements.md) |
| Décor | Prise dans le bâti | [Façades modulaires](../../ville/architecture/facades-modulaires.md), [mobilier urbain](../../ville/architecture/mobilier-urbain.md) |

## Assemblages

| Fiche | Code | Taille | Pointe (local) | Ce qu'il retient |
|---|---|---|---|---|
| [Portes et concierges](portes-et-concierges.md) | BES-FIX-PORTE | 3,2 m | 0,2 kW | le poids de chaque passant |
| [Horloges publiques](horloges-publiques.md) | BES-FIX-HORL | 18 m | 0,25 kW | chaque relève |
| [Ascenseurs](ascenseurs.md) | BES-FIX-ASC | 40 m | 10,5 kW | qui monte, et avec qui |
| [Orgues et crieurs](orgues-et-crieurs.md) | BES-FIX-ORGUE, BES-FIX-CRIEUR | 6 m et 5 m | 0,2 kW | les airs et les annonces |
| [Fontaines à huile](fontaines-a-huile.md) | BES-FIX-FONT | 2,2 m | 0,2 kW thermiques | l'usure de chaque buveur |
| [Caissière aux tubes](caissiere-aux-tubes.md) | BES-FIX-CAISSE | 5,6 m | 4 kW | chaque boulon payé |

## Ce que l'on voit et entend
Une rue où les murs réagissent avant les passants : un volet de linteau qui s'entrouvre, une aiguille qui frémit, deux façades qui se parlent par-dessus une foule qui n'écoute pas. Sous le bruit des [tramways](../rouleurs/tramways.md), un fond de tic-tac à 2,5 Hz, des soufflets qui reprennent leur charge avant une phrase, le sifflement grêle des « s » dans les tubes. Aucun Fixe n'a de visage : on lit ses volets, ses aiguilles, ses purges (R-B05).

## Règles et constantes appliquées
R-B01, R-B02, R-B03, R-B05, R-B07, R-B08 ; R-M01, R-M02, R-M05, R-M07 à R-M10 ; R-S02, R-S05. K-B09, K-N06, K-N07, K-E13, K-E14, K-M01 à K-M06, K-A01.
