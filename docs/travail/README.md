# TRA : Travail et guildes

Domaine P1. Code `TRA`. Canon : [règles](../00-canon/02-regles.md), [constantes](../00-canon/03-constantes.md), [lexique](../00-canon/04-lexique.md), [grand monde](../00-canon/08-le-grand-monde.md).

## Rôle du domaine
Ce domaine dit ce que les Ouvrés font de leurs douze heures, avec qui, à quel rythme, et ce qui arrive quand ils s'arrêtent. La cause est double. Physique : un corps qui ne fait rien refroidit quand même (K-E09) et son ressort se détend (K-E13). Comptable : la journée inscrite à 14 th (K-A03) ne couvre pas les dépenses, mais l'absence de journée coûte plus de cinq fois plus cher. On travaille pour creuser moins vite.

## Vue d'ensemble

```mermaid
flowchart TD
  C["Coulée : cames de base"] --> A["Apprentissage : graver les gestes"]
  A --> M["Cinquante métiers"]
  M --> Q["Deux quarts de douze heures"]
  Q --> L["Journée poinçonnée au livret"]
  M --> ACC["Accident"]
  ACC --> CH["Chômage"]
  Q --> G["Guildes : clés, gestes, tours"]
  G --> GR["Grèves : travailler autrement"]
  CH --> R["Livret suspendu, puis quarante jours"]
  R --> F["Refonte ou clandestinité"]
  GR --> R
```

## Trois lois du travail
1. **S'arrêter n'est pas se reposer.** La grève est un travail détourné, le chômage est une dépense.
2. **Le geste est une pièce.** Il occupe une des 24 cames (K-C05), il se grave, se vole et se rabote.
3. **La seule monnaie que la Fonderie ne saisit pas est le service.** Un tour de clé donné à un voisin ne s'inscrit nulle part.

## Fiches

| Fiche | Code | Question |
|---|---|---|
| [Cinquante métiers](cinquante-metiers.md) | TRA-MET | Qui fait quoi, avec quel corps ? |
| [Guildes](guildes.md) | TRA-GUIL | Qui garde les clés et les gestes ? |
| [Cadences et horaires](cadences-et-horaires.md) | TRA-CAD | Qui règle le temps ? |
| [Accidents du travail](accidents-du-travail.md) | TRA-ACC | Qui paie la pièce cassée ? |
| [Grèves](greves.md) | TRA-GREV | Comment refuser sans s'éteindre ? |
| [Apprentissage](apprentissage.md) | TRA-APP | Comment un geste entre dans un corps ? |
| [Chômage et insolvabilité](chomage-et-insolvabilite.md) | TRA-CHOM | Que devient un corps sans journée ? |

## Répartition avec les voisins
La rue et ses petits commerces relèvent de la fiche ville « vie de rue » : on n'en donne ici que le versant métier. Les espèces sont décrites au bestiaire ([gabarits](../bestiaire/gabarits/README.md), [Bras](../bestiaire/main-d-oeuvre/README.md)). La grève de 91 est datée par [les années 81 à 94](../histoire/annees-81-a-94.md). Voir aussi [soins](../soins/mecaniciens-et-dispensaires.md), [savoirs](../savoirs/graver-un-esprit.md), [peines](../crime-et-justice/peines.md) et [industrie](../economie-mondiale/industrie-et-production.md).

## Vu depuis Hautfourneau
Le travail s'entend avant de se voir : les sifflets des sept cheminées à la relève, les coups sur les poutres, les clés carrées de 9 mm qui tintent aux ceintures, et les files aux postes qui disent l'heure mieux qu'un cadran.

## À l'image
1. Plan large à 6 h : une équipe monte, une équipe descend, sur le même escalier rivé ; les couronnes fument blanc d'un côté, à peine de l'autre.
2. Gros plan : un poinçon frappe « 14 » sur une feuille de cuivre, puis frappe quatre fois en dessous.
3. Plan moyen : dans un atelier arrêté, des Bras pinces ouvertes oscillent ensemble, une fois.

## Sujets à approfondir
- Les métiers au-delà des cinquante : mine, rail, Mortier, Verrière domestique.
- Le registre des tours de clé d'une chambrée, ligne à ligne.
- La tôle de cadence : matériel, triche, effacement.
- Le barème complet des pièces cassées.
- La grève de 91 jour par jour, vue d'un quartier.
- La came-étalon : fabrication, garde, vol.
- Le travail des affranchis (2 %, K-A02) et leur jour chômé.
- Les métiers des étrangers dans la ville : Mouillés, Cantonais, Voltariens.
