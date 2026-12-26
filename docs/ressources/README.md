# RES : Mines et ressources

Domaine P1. Code `RES`.

## Rôle du domaine
Ce domaine dit ce qui sort du sol, combien par jour, par quels corps, à quel prix et jusqu'à quand. Chaque matière de Hautfourneau a une carrière, un convoi, un déchet et un propriétaire contesté (R-F03). Il fournit aux autres domaines les tonnages, les villes des puits et la date qui presse.

## Vue d'ensemble
Le Bassin n'est riche que de houille, de schiste et de sable à gros grain. Le cuivre lui vient du Voltar, l'étain des Cantons, la fonte de l'Empire, l'eau de ses voisins d'amont. Il tire 52 000 t de houille par jour, 20,8 Mt par an, dont 37 000 t brûlées par le pays (local) ; la seule Chaudière-mère en prend 5 760 t (K-N02). Au rythme de 94, les veines exploitables finissent en l'an 116, vingt-deux ans avant la date affichée.

```mermaid
flowchart LR
  HC["Hauts-Carreaux : houille et billes de fer"]
  CUV["Cuvette : schiste, sable, grès"]
  GRI["La Grise : eau et glace"]
  CAN["Cantons : étain, eau d'amont"]
  EMP["Empire : fonte"]
  VOL["Voltar : cuivre"]
  CAS["Grande Casse : ferraille, bitume"]
  HF["Hautfourneau"]
  REJ["Cendre, terrils, boues"]
  HC -->|"chalands et voie de fer"| HF
  CUV -->|"huile, moules, verre"| HF
  GRI -->|"990 m³ par heure"| HF
  CAN -->|"étain tenu et eau"| HF
  EMP -->|"lingots"| HF
  VOL -->|"cinq à six semaines de mer"| HF
  CAS -->|"pièces limées"| HF
  HF -->|"houille troquée"| CAS
  HF -->|"houille du zinc"| VOL
  HF --> REJ
```

## Les flux en un tableau

| Matière | Quantité (local sauf constante) | Qui tient le robinet | Rejet |
|---|---|---|---|
| Houille extraite | 52 000 t par jour | les houillères, la Fonderie | cendre, poussier, sols affaissés |
| Eau d'appoint | 990 m³/h (K-N04) | Cantons, puis Fonderie | tartre, panaches |
| Fer des billes | 384 t de métal par jour | les houillères | laitier |
| Refonte des corps | 5 300 t par an en ville | la Fonderie | cames effacées |
| Schiste à huile | 3 500 t par jour pour la ville | la Fonderie | terrils qui s'enflamment |
| Cuivre | acheté au Voltar | la mer et ses écluses | gaines, limaille |
| Étain | filons cantonais et désétamage | les Cantons | boues de lessive |
| Sable | dragage et grès | la Fonderie | liant brûlé |

## Fiches

| Fiche | Code | Question |
|---|---|---|
| [La houille](charbon.md) | RES-CHAR | Comment la sort-on, et qu'est-ce qui tue au fond ? |
| [Fer et ferraille](fer-et-ferraille.md) | RES-FER | À qui est ce qui tombe ? |
| [Cuivre et étain](cuivre-et-etain.md) | RES-CUI | Que trahit un tonnage, que cache une soudure ? |
| [Eau et glace](eau-et-glace.md) | RES-EAU | Qui la retient, qui la puise ? |
| [Sable et verre](sable-et-verre.md) | RES-SAB | Pourquoi manque-t-on de sable à côté des déserts ? |
| [Huile de schiste et bitume](huile-de-schiste-et-bitume.md) | RES-SCH | Pourquoi brûle-t-on ailleurs ce qu'on boit ici ? |
| [Villes minières](villes-minieres.md) | RES-MIN | Comment vit-on sur ce qu'on vide ? |
| [Épuisement](epuisement.md) | RES-EPU | Jusqu'à quand, et qui le sait ? |

## Liens avec les autres domaines
[Géographie](../geographie/README.md), [économie mondiale](../economie-mondiale/README.md), [techniques](../techniques/README.md), [nations](../nations/README.md), [travail](../travail/README.md), [mine de la Scorie](../vaisseaux/mine-de-la-scorie.md).

## Sujets à approfondir
- Un puits de Culot en coupe : chevalement, cage, machine d'extraction, exhaure, aérage (P3).
- La haveuse, l'étançon siffleur et la pastille de platine, pièce par pièce (P4).
- Le cadastre des galeries du Grand Banc sous Hautfourneau.
- La cour aux bacs : parcours d'un corps de l'arrivée au lingot.
- La cornue à descente et le feu des terrils.
- Ce qu'il y a au-delà de la faille de Lormel, et qui voudrait payer le sondage.
- L'amiante : carrières, cardage, tissage, et les corps qui le travaillent.
- La négociation de l'eau de la Grise à l'échéance de 94.
