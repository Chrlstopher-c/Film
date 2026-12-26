# Société

`SOC` · P1. Ce domaine suit une dette depuis la coulée d'un corps jusqu'à sa refonte : qui l'inscrit, qui la perce au poste, qui la fait payer, qui triche et qui en parle.

## Rôle du domaine

Un Ouvré sort du moule en devant son propre corps : 4 200 th en série VII (K-A08). Il lui faut 1 kg de vapeur facturé à chaque injection (K-A01), et sa journée inscrite ne couvre pas ce qu'il dépense : il perd 1,6 th par jour (K-A07). La société de Hautfourneau se construit sur cet écart. La Fonderie coule et refond, le poste écrit, le code tarife, les factions cherchent une sortie, huit personnages en portent les conséquences et la langue des rues en garde le compte.

## Enchaînement des sous-systèmes

```mermaid
flowchart TD
  FOND["Fonderie : coule le corps, inscrit 4 200 th"]
  ECO["Économie : le livret percé, 1,6 th de trou par jour"]
  LOI["Lois et propagande : tarif, surveillance, affiches, rituels"]
  FACT["Factions : payer moins, voler, s'organiser ou posséder"]
  PERSO["Personnages : Anselme 0417 et sept Ouvrés"]
  CULT["Langage et culture : mots, voix, rites, capes"]
  FOND -->|"livret et bon de première eau"| ECO
  ECO -->|"arriéré"| LOI
  LOI -->|"coupure, saisie, huissier"| FACT
  ECO -->|"prix du therme"| FACT
  FACT -->|"greffes, trous, votes"| PERSO
  ECO --> PERSO
  LOI --> CULT
  FACT --> CULT
  CULT -->|"expressions et rythmes"| PERSO
  ECO -->|"refonte sur la Marque"| FOND
```

## Sous-dossiers et fiches

| Sous-système | Question | Fiches |
|---|---|---|
| [Fonderie](fonderie/README.md) | Comment une coulée devient-elle une créance ? | [Coulée et dette de naissance](fonderie/coulee-et-dette-de-naissance.md), [hiérarchie et services](fonderie/hierarchie-et-services.md), [histoire](fonderie/histoire.md), [procédure de refonte](fonderie/procedure-de-refonte.md), [symboles et livrées](fonderie/symboles-et-livrees.md) |
| [Économie de la dette](economie/README.md) | Combien coûte une journée, et qui l'écrit ? | [Therme et prix](economie/therme-et-prix.md), [livret et calcul de la dette](economie/livret-et-calcul-de-la-dette.md), [journée type en chiffres](economie/journee-type-en-chiffres.md), [marché noir](economie/marche-noir.md) |
| [Lois et propagande](lois-et-propagande/README.md) | Comment la règle se lit-elle sur un mur ? | [Code de la chaleur](lois-et-propagande/code-de-la-chaleur.md), [surveillance mécanique](lois-et-propagande/surveillance-mecanique.md), [affiches émaillées et slogans](lois-et-propagande/affiches-emaillees-et-slogans.md), [rituels publics](lois-et-propagande/rituels-publics.md) |
| [Classes et factions](factions/README.md) | Qui gagne ou perd à la dette ? | [Actionnaires](factions/actionnaires.md), [culte du Premier Moule](factions/culte-du-premier-moule.md), [insolvables](factions/insolvables.md), [Souffleurs](factions/souffleurs.md), [syndicat des Bras](factions/syndicat-des-bras.md) |
| [Personnages principaux](personnages/README.md) | Quels corps portent le film ? | [Anselme 0417](personnages/anselme-0417.md), [la petite coulée](personnages/la-petite-coulee.md), [le Postier](personnages/le-postier.md), [la Vannière](personnages/la-vanniere.md), [la greffeuse](personnages/la-greffeuse.md), [l'Huissier](personnages/l-huissier.md), [le Bras de poutre](personnages/le-bras-de-poutre.md), [l'Actionnaire de porcelaine](personnages/l-actionnaire-de-porcelaine.md) |
| [Langage, corps et culture](langage-et-culture/README.md) | Que dit-on d'un corps qui doit ? | [Habillage et parures](langage-et-culture/habillage-et-parures.md), [insultes et proverbes](langage-et-culture/insultes-et-proverbes.md), [musique et arts](langage-et-culture/musique-et-arts.md), [naissance, amour et mort](langage-et-culture/naissance-amour-et-mort.md), [voix et langages](langage-et-culture/voix-et-langages.md) |

## Cinq choses à retenir

1. La dette commence avant le premier pas : 4 200 th, plus 2 th de première eau, puis 3 th d'intérêts par jour (K-A06).
2. Une écriture est un trou dans une feuille de cuivre : rond pour une injection, carré pour une caisse de batterie, fente pour les intérêts.
3. Après quarante jours sans injection inscrite, le porteur est déclaré mort (ordre de 92).
4. La refonte ne rend presque rien au livret : 87 th de métal crédité, et le reste de la créance passe au quartier puis à la série suivante.
5. Personne ne lit tout. Le compteur tolère 2 % d'écart, les Souffleurs piquent les conduites, et la perte retombe sur les voisins endettés.

## Canon

Les règles viennent de [la vision](../00-canon/01-vision.md), des [règles](../00-canon/02-regles.md), des [constantes](../00-canon/03-constantes.md) et des [règles de fer](../00-canon/09-regles-de-fer.md). Aucune fiche de ce domaine ne change une valeur.
