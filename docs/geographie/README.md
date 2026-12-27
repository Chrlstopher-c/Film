# Géographie d'Enclume

`GEO` · P1. Ce domaine fixe où sont les choses, à quelle distance, par quel froid, et ce qui sort du sol. Il répond à une question pour tous les autres : un Ouvré peut-il aller de là à là sans devenir froid ?

## Vue d'ensemble
Enclume a 6 400 km de rayon (K-G02), 4 continents et 2 océans (K-G04), un tiers sous la glace, et 41 millions d'Ouvrés (K-G05). Les terres font environ 157 millions de km², les mers 358 (local) : moins d'un habitant pour 3 km². Les pays ne sont pas des surfaces mais des réseaux de postes.

| Continent | Surface (local) | Nations | Ressources | Moyennes (local) |
|---|---|---|---|---|
| [Le Bassin](le-bassin.md) | 34 M km² | le Bassin (9 M), Cantons du Ressort (3 M), Ligue des Écluses (6 M) | charbon des Hauts-Carreaux, neige fondue, marées | 13 à −40 °C |
| [La Fonte](continent-de-la-fonte.md), Seuil compris | 52 M km² | Empire de Fonte (12 M), Grande Casse (4 M) | fer, basalte, ferraille | 13 à −40 °C |
| [L'Ambre](continent-de-l-ambre.md) | 52 M km² | Voltar (4 M) | foudre, cuivre, soufre | 13 à −25 °C |
| [Le Blanc](continent-du-blanc.md) | 18 M km² | Verre-Blanc (2 M) | lumière, roche, verre | −45 à −60 °C |

Les Vents-Libres (1 M) n'ont pas de territoire : ils s'amarrent aux mâts des quatre continents et suivent les vents d'ouest.

## Carte de principe
De Hautfourneau vers l'est on rencontre : le Bassin, le Seuil, la Fonte, l'Huileuse, l'Ambre, la Trempe, puis de nouveau le Bassin. Le Blanc coiffe le nord.

```mermaid
flowchart LR
  BLANC["Le Blanc (pôle nord) : Verre-Blanc"]
  MC["Mer Close (Trempe gelée)"]
  NAPPE["Grande Nappe et ville abandonnée"]
  subgraph BASSIN["Continent du Bassin"]
    LIG["Ligue des Écluses (estuaires ouest)"]
    HF["Hautfourneau (la Cuvette)"]
    CAN["Cantons du Ressort (Crémaillères)"]
    BIG["Mont Bigorne et Mortier"]
    HC["Hauts-Carreaux (charbon)"]
    PORT["Port de la Trempe"]
  end
  LF["Ligne Froide"]
  SEUIL["Seuil : Grande Casse"]
  FON["Continent de la Fonte : Empire"]
  HUI["Océan l'Huileuse"]
  AMB["Continent de l'Ambre : Voltar"]
  TRE["Océan la Trempe"]
  BLANC --- MC
  MC --- NAPPE
  NAPPE ---|"1 500 km"| HF
  HF ---|"1 810 km"| LIG
  HF ---|"1 760 km"| PORT
  HF ---|"1 460 km"| CAN
  HF ---|"90 km"| BIG
  HF ---|"600 km"| HC
  CAN -->|"la Grise"| HF
  HF -->|"la Grise"| LIG
  HF ---|"2 720 km"| LF
  LF --- SEUIL
  SEUIL --- FON
  FON --- HUI
  HUI --- AMB
  AMB --- TRE
  TRE --- LIG
```

## Table de référence des distances
Distances à vol d'aérostat depuis la Chaudière-mère (34° N, méridien zéro du Bassin), calculées sur la sphère, arrondies (local). Par route, ajouter environ 15 %. Tous les domaines suivent cette table.

| Lieu | Latitude | Distance | Postes au minimum | Moyenne annuelle |
|---|---|---|---|---|
| Mont Bigorne | 33° N | 90 km | 6 | −39 °C au Mortier |
| Hauts-Carreaux | 34° N | 600 km | 38 | −11 °C |
| Capitale des Cantons | 39° N | 1 460 km | 91 | −25 °C (à 1 500 m) |
| Ville abandonnée | 47° N | 1 510 km | 95 | −25 °C |
| Port de la Trempe | 37° N | 1 760 km | 110 | −11 °C |
| Capitale des Écluses | 27° N | 1 810 km | 114 | −1 °C |
| Ligne Froide | 29° N | 2 720 km | 170 | −4 °C |
| Foire de la Casse | 25° N | 3 710 km | maritime et pistes | 1 °C |
| Monastère des Miroirs | 79° N | 5 220 km | sans route continue | −55 °C |
| Pôle nord | 90° N | 6 260 km | aucune | −58 °C |
| Ville marcheuse de Fonte (position moyenne) | 31° N | 7 170 km | mobile | −10 °C (plateau) |
| Cité des Éclairs | 9° S | 12 650 km | par mer | 12 °C |
| Ville flottante des Vents | variable | 500 à 20 000 km | aérostat | selon l'altitude |

Les postes au minimum valent distance divisée par 16 km (K-G01) sur le tronçon à vol, jusqu'à la Ligne Froide. Au-delà, les réseaux étrangers ne sont pas compatibles sans adaptation.

## Repères de temps de voyage (local)
À pied, 5 km/h, hors arrêts : la capitale des Cantons est à 12 jours, la Ligne Froide à 23. Chaque poste ajoute 4 minutes (K-P02). Un train à 40 km/h va aux Cantons en moins de deux jours ; un cargo à 18 km/h relie le Bassin à l'Ambre en trente-cinq jours environ, escales comprises ; un aérostat porté par les Ponts d'air fait 3 000 km par jour, quand il les trouve.

## Fiches P2

| Fiche | Code | Contenu |
|---|---|---|
| [Le Bassin](le-bassin.md) | GEO-BAS | la Cuvette, la Grise, les Crémaillères, la Nappe |
| [La Fonte](continent-de-la-fonte.md) | GEO-FON | basalte porteur, villes qui marchent |
| [L'Ambre](continent-de-l-ambre.md) | GEO-AMB | orages secs, cuivre, Terres Muettes |
| [Le Blanc](continent-du-blanc.md) | GEO-BLA | calotte, miroirs, puits à sel |
| [La Trempe et l'Huileuse](oceans-trempe-et-huileuse.md) | GEO-OCE | marées, courants, nappes |
| [Climats et vents](climats-et-vents.md) | GEO-CLI | modèle de température, saisons, vents nommés |
| [Reliefs et mont Bigorne](reliefs-et-mont-bigorne.md) | GEO-REL | coût de l'altitude, site du Mortier |
| [Déserts et Grande Casse](deserts-et-grande-casse.md) | GEO-DES | le Seuil, stock de guerre |
| [Lieux légendaires](lieux-legendaires.md) | GEO-LEG | ce qu'on ne peut pas vérifier |

## Liens avec les autres domaines
[Nations](../nations/README.md), [villes du monde](../villes-du-monde/README.md), [frontières](../frontieres/README.md), [voyages](../voyages/README.md), [cosmos](../cosmos/README.md), [ressources](../ressources/README.md). Canon : [le grand monde](../00-canon/08-le-grand-monde.md).

## Sujets à approfondir
- Atlas régional de la Cuvette, avec les sols affaissés et la Traînée.
- Cartographie des réseaux de postes étrangers et de leurs raccords incompatibles.
- Hydrologie de la Grise, de Pierre-Sourde aux estuaires : débits par saison, droits de retenue, scénario de rupture.
- La mer Close et les itinéraires d'été vers le Blanc.
- Relevé des Socles de la Fonte et logistique d'une ville en marche.
- Intérieur de l'Ambre et calotte australe.
