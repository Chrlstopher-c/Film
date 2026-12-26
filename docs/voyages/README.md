# VOY : Voyages au long cours

`VOY` · P1. Ce domaine dit comment un Ouvré va loin, ce que cela lui coûte, qui l'entretient en route et ce qui arrive quand le charbon manque avant le retour.

## Rôle du domaine
Un gabarit commun est froid après 16 km sans poste (K-G01). Voyager consiste donc à emporter sa chaleur, ou à payer quelqu'un qui en emporte. Six moyens existent : le rail, la coque, le gaz, la chaudière traînée, l'alcôve de relais et, pour ceux qui n'ont rien, les jambes avec une pompe de passage. Chacun a un propriétaire, et ce propriétaire tient le voyageur tant que dure le trajet (R-S05). Un endetté ne touche jamais ses thermes (K-A03) : son billet s'inscrit au livret, après un ordre de route.

## Vue d'ensemble

```mermaid
flowchart TD
  HF["Hautfourneau, gare des mineurs"]
  HF -->|"690 km, 17 h"| HC["Hauts-Carreaux"]
  HF -->|"1 680 km de voie, 42 h"| CLA["Clairance"]
  HF -->|"2 020 km de voie, 51 h"| PORT["Port de la Trempe"]
  HF -->|"3 130 km de voie, 78 h"| DR["Dernier-Robinet"]
  HF -->|"mât de la compagnie, vers l'est seulement"| AIR["Ronde d'Est des nefs"]
  PORT -->|"cargo, 26 jours sans escale"| AMB["Ambre : Voltar"]
  PORT -->|"nef ou brise-glace d'été"| BLA["Verre-Blanc"]
  DR -->|"pompes de passage, 16 km"| REL["Relève du Seize"]
  REL -->|"caravane, 38 jours"| FOI["Foire de la Casse"]
```

## Trajets depuis la Chaudière-mère
Distances à vol : table de [géographie](../geographie/README.md). La voie ajoute environ 15 %. Prix d'un passage pour un gabarit de 145 kg (K-C01), hors vapeur et batteries consommées en route (local).

| Vers | Moyen | Distance | Durée | Passage |
|---|---|---|---|---|
| Hauts-Carreaux | rail | 690 km | 17 h | 60 th |
| Clairance | rail | 1 680 km | 42 h | 146 th |
| Clairance | nef, aller seul | 1 460 km | environ 34 h | 8 cubes, soit 176 th |
| Port de la Trempe | rail | 2 020 km | 51 h | 176 th |
| Dernier-Robinet | rail | 3 130 km | 78 h | 272 th |
| Ambre, depuis le Port | cargo | 11 000 km | 26 jours, 35 avec escales | 240 th |
| Foire de la Casse, depuis la Ligne | caravane | 1 140 km de piste | 38 jours | 2 280 boulons |

Une journée d'Ouvré vaut 14 th (K-A02). Aller à Clairance par le rail coûte donc dix journées et demie, et un endetté qui perd déjà 1,6 th par jour (K-A07) ajoute à sa ligne l'équivalent de 91 jours de dérive, quatre fournées et demie.

## Fiches

| Code | Fiche | Question |
|---|---|---|
| VOY-RAIL | [Rail transcontinental](rail-transcontinental.md) | Qui passe quand le charbon passe d'abord ? |
| VOY-NAV | [Navires et ports](navires-et-ports.md) | Combien coûte de rester chaud sur l'eau ? |
| VOY-AER | [Lignes d'aérostats](lignes-d-aerostats.md) | Pourquoi ne revient-on pas par où l'on est parti ? |
| VOY-CAR | [Caravanes de chaleur](caravanes-de-chaleur.md) | Qui débranche-t-on quand la soute baisse ? |
| VOY-AUB | [Auberges et relais](auberges-et-relais.md) | Qui remonte le dormeur ? |
| VOY-EXP | [Expéditions perdues](expeditions-perdues.md) | Jusqu'où va une soute de charbon ? |
| VOY-PAS | [Passeports et bagages](passeports-et-bagages.md) | Comment prouve-t-on qu'un corps est le même à l'arrivée ? |

## Lois du domaine
1. Aucun trajet ne figure sur une plaque de gare sans ses postes : distance divisée par 16, arrondie au-dessus (K-G01).
2. Tout ce qui voyage se pèse, corps compris. Le tarif du rail est de 0,6 th par kilogramme et par millier de kilomètres (local).
3. Le temps d'attente se paie comme le temps de route : la cuve perd ses watts à l'arrêt comme en marche (K-E08).
4. Un barillet s'arrête en 30 h (K-E13). Tout voyage sans marche plus long que cela désigne qui tient la clé de 9 mm (K-E14).
5. Aucun message ne devance le voyageur sans fil, feu, miroir ou porteur (R-B01, R-M07).

## Liens voisins
[Géographie](../geographie/README.md), [frontières](../frontieres/README.md), [villes du monde](../villes-du-monde/README.md), [poste et colis](../communications/poste-et-colis.md), [matières premières et routes](../economie-mondiale/matieres-premieres-et-routes.md), [logis](../vie-quotidienne/logis-et-voisinage.md), [vaisseaux](../vaisseaux/README.md).

## Sujets à approfondir
- Le wagon-étuve en P3 : râteliers, rotules de conduite, purge, évacuation.
- La gare des mineurs, quai par quai, avec sa bascule et ses files.
- L'horaire mural des trains, ses volets et ses retards affichés.
- La locomotive à foyer en fiche de bestiaire, avec son caractère.
- La nef à passagers : soute froide, berceaux, clé de bord.
- Les pistes de la Casse : bornes, caches de schiste, péages de bandes.
- Le retour d'un voyageur déclaré mort : procédure, témoins, cas jugés.
- Les carnets de route gravés et leur marché aux Presses.
