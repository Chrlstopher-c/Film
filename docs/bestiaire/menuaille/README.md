# BES-MEN Menuaille : la petite faune mécanique

## 1. Titre et code
Menuaille, code `BES-MEN`, famille K-B01 : 2 à 30 cm, 5 g à 3 kg, 0,01 à 5 W, à ressort.

## 2. Rôle
La menuaille ramasse ce que la ville perd : métal, fil, suie, têtes de rivet, et un peu de mouvement. Elle n'est pas consciente (lexique) : ce sont des cames, des ressorts et un échappement qui répètent un métier (R-M07), parfois bien après que ce métier a disparu. Elle nourrit un commerce de ressorts et de laiton trié, gêne la Fonderie, rend service aux [Bras](../main-d-oeuvre/colonie-de-bras.md) et, dans un cas, dévore la mémoire.

## 3. Fonctionnement
```mermaid
flowchart LR
    U["Usure de la ville : limaille, chutes, fil, suie"] --> M["Menuaille sauvage"]
    G["Mouvement perdu : arbres, chocs, jets, secousses"] --> M
    M --> N["Moule-nid sur bride d'artère"]
    N -->|"neufs"| M
    N -->|"laiton trié"| C["Nicheurs et marché noir"]
    P["Pince-nez"] -->|"vole le remontage"| M
    M -->|"puces de came"| T["Têtes des Ouvrés"]
    F["Balayeurs de la Fonderie"] -.->|"concurrents"| U
```
Aucune espèce ne se remonte sur une prise officielle. Chacune a trouvé un gaspillage de la ville et s'y est ajustée : le rat boit aux bouts d'arbre, le scarabée se secoue sous les marteaux, la phalène fait moulinet sur les grilles chaudes, l'araignée tend une turbine aux fuites, la puce vit des soubresauts de son hôte.

## 4. Interfaces
| Entre | Sort | Vers |
|---|---|---|
| Mouvement des arbres et poulies d'atelier | Table de came débarrassée de sa limaille | [Colonie de Bras](../main-d-oeuvre/colonie-de-bras.md) |
| Têtes de rivet ratées, chocs d'atelier | Tôles rivées à tort et à travers | [Bras soudeur et riveur](../main-d-oeuvre/bras-soudeur-et-riveur.md) |
| Suie de verre de lampe | Verres clairs, boulettes de noir | [Allumeurs de lampes](../volants/allumeurs-de-lampes.md), [nuée de phalènes](../volants/nuee-de-phalenes.md) |
| Jets de vapeur des brides | Signal de fuite, fil recuit | [Réparateur de fuites](../rampants/reparateur-de-fuites.md), [purges et fuites](../../energie/reseau-vapeur/purges-fuites-et-dilatation.md) |
| Chaleur de surface des artères | Brasures des neufs | [Artères](../../energie/reseau-vapeur/arteres.md) |
| Secousses d'un corps hôte | Cames limées, gestes faux | [Cahier de cames](../../automate/regulateur/cahier-de-cames.md) |
| Laiton et ressorts de contrebande | Thermes | [Souffleurs](../../societe/factions/souffleurs.md), [marché noir](../../societe/economie/marche-noir.md) |

## 5. Assemblages
| Code | Fiche | Métier d'origine | Remontage | Taille et masse |
|---|---|---|---|---|
| BES-MEN-RAT | [Rats de laiton](./rats-de-laiton.md) | Trier la limaille | Bout d'arbre tournant | 26 cm, 420 g |
| BES-MEN-SCAR | [Scarabées riveurs](./scarabees-riveurs.md) | Retendre les petits rivets | Chocs sur la tôle | 3,5 cm, 60 g |
| BES-MEN-PHAL | [Phalènes de suie](./phalenes-de-suie.md) | Ramoner les verres de lampe | Moulinet sur grille | 18 cm, 9 g |
| BES-MEN-ARAI | [Araignées tireuses de fil](./araignees-tireuses-de-fil.md) | Retréfiler les vieux bobinages | Jet de fuite | 14 cm, 90 g |
| BES-MEN-PUCE | [Puces de came](./puces-de-came.md) | Jauger l'usure des cames | Secousses de l'hôte | 2 cm, 5 g |
| BES-MEN-CHAIN | [Chaîne alimentaire](./chaine-alimentaire.md) | L'écosystème entier | Flux de métal et d'énergie | sans objet |

## 6. À l'image et au son
- **Le sol grouille par saccades.** Personne ne court longtemps : un rat roule quelques dizaines de mètres, puis cherche un arbre. La queue enroulée ou pendante dit sa charge de loin.
- **Les grilles tièdes tournent.** Des rangées de moulinets argentés sur chaque bouche chaude : les phalènes qui se remontent (R-D03).
- **Les brides des artères scintillent.** Du fil de cuivre en festons, rose quand il sort de la filière, bruni après recuit.
- **Trois timbres.** Le « bzzz » du frein à ailettes des rats, le « tic-tac-CLAC » des scarabées, le sifflet montant des araignées sur leur fuite. La puce ne s'entend que dans la tête de son hôte.
- **Trois échelles** (R-D01) : la traînée qui bouge, l'engin et son métier, le numéro de poinçon à moitié limé sur la platine.

## 7. Règles et constantes
R-M01, R-M02, R-M03, R-M04, R-M07, R-M08, R-M09 ; R-B01, R-B02, R-B03, R-B05, R-B06, R-B07, R-B08 ; R-S02, R-S05. Constantes : K-B01, K-E14, K-M01, K-M02, K-M03, K-M04, K-M06, K-N06.

**Loi du petit ressort** (local, tirée de la fiche TEC-HORL des techniques du monde) : 240 J par kilogramme de lame, 70 % rendus, soit 168 J utiles par kilogramme. Un corps de menuaille qui met 30 % de sa masse en ressort ne tient donc que de quelques secondes à quelques minutes. Tout son comportement en découle : saccades, attente, et recherche d'une source.
