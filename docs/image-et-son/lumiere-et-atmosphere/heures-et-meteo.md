# ART-LUM-HEUR : Heures et météo

Sous-système : [lumière et atmosphère](README.md). Constantes : K-V01, K-V04, K-V05, K-G02, K-E09. Règles : R-F05, R-F07, R-V02, R-S04, R-D05.

## Fonction
Dire quel ciel, quel air et quelles lampes allumées à chaque moment du film et de la journée jouée.

## Principe et calcul
Ville à 34° nord, axe incliné de 17°, équinoxe au jour 10 de la fournée 8 (LAN-CAL). Déclinaison δ = 17° × sin(2π j / 400), j compté depuis l'équinoxe. Hauteur du Foyer : sin h = sin 34° sin δ + cos 34° cos δ cos(15° × (heure − 12)). L'heure de la ville est celle de la Chaudière-mère.

| Date du film | δ | Lever | À 5 h 40 | À 6 h | Midi | Coucher |
|---|---|---|---|---|---|---|
| F8 J13 | 0,8° | 5 h 58 | −3,7° | +0,4° | 57° | 18 h 02 |
| F8 J19 | 2,4° | 5 h 54 | −2,8° | +1,3° | 58° | 18 h 06 |
| F9 J13 | 6,0° | 5 h 44 | −0,8° | +3,4° | 62° | 18 h 16 |
| F9 J14 | 6,3° | 5 h 43 | −0,6° | +3,5° | 62° | 18 h 17 |

L'[ouverture](../mise-en-scene/sequence-d-ouverture.md), de 5 h 15 à 5 h 40 le F8 J13, passe donc d'un Foyer à 9° sous l'horizon à 4° : la Verrière sort d'un bleu profond, et le premier quart commence sans aucun jour direct. Trois semaines plus tard, la lance descend à 6 h avec un premier rayon rasant sur les seuls toits.

**Temps du film** (choix local, à suivre par toutes les fiches qui datent une scène) :

| Jours | Temps | Air |
|---|---|---|
| F8 J13 à J17 | calme, ciel voilé | −14 °C à l'aube du J13 ([ouverture](../mise-en-scene/sequence-d-ouverture.md)), −9 °C en moyenne ; visibilité nominale (K-V05) |
| F8 J18 à J20 | la Lame (trois jours), ciel net ; Scorie pleine la nuit du J19 | −25 °C la nuit (K-V04), vent du nord à 15 m/s |
| F9 J1 à J5 | la Chape | vue divisée par deux en bas : 20 m à l'Étage de Cendre |
| F9 J6 à J12 | Crue : vent d'ouest, neige fondue, gel la nuit | 2 à 3 m/s, caniveaux noirs |
| F9 J13 et J14 | ciel dégagé en haut, brouillard nominal en bas | −9 °C |

La Scorie repasse pleine le F9 J18, 18,85 jours plus tard, hors du récit.

## Unités

### ART-LUM-HEUR-01 L'Allume, de 5 h 15 à 6 h 30
| Champ | Valeur |
|---|---|
| Fonction | Relève : le moment le plus peuplé et le plus blanc |
| Matière | Ciel de crépuscule, lampes encore allumées, sifflets |
| Cotes | Voûte de 50 lux à 6 h (local), bleue ; lampes à pleine tension |
| Liaison | Six voix de sifflet, strate après strate |
| Mouvement | Sous la charge, les lampes des ruelles baissent, rougissent et s'éteignent ; le carrefour reste allumé |
| Usure visible | Givre de la nuit sur tout ce qui n'a pas dormi contre une Veine |
| Son | Sifflets, toux des purges de mise en chauffe |
| Défaillance | Réveil sans lampe : une file marche à la main, au mur |

### ART-LUM-HEUR-02 Midi en tranchée
| Champ | Valeur |
|---|---|
| Fonction | Le jour d'en bas |
| Matière | Ciel seul : la rue entre pignons ne reçoit presque jamais le disque |
| Cotes | 29 000 lux sur les toits à l'équinoxe, environ 300 au sol de l'Étage de Cendre (local) |
| Liaison | Colonne de brouillard d'épaisseur optique 4 entre toit et rue |
| Mouvement | Une trouée de vent donne 20 s de bleu clair, puis se ferme |
| Usure visible | Sans ombres portées, les volumes se lisent par la suie et les arêtes polies |
| Son | Trafic plein, sirène météo des Arcades |
| Défaillance | Plan de Cendre avec ombres solaires nettes : faux |

La lumière descendue sous ce ciel seul tire vers le bleu gris : voilà le froid de R-V02, obtenu par la géométrie. Les portes de forge y font les seules taches orange.

### ART-LUM-HEUR-03 La Couve, de 18 h à 5 h
| Champ | Valeur |
|---|---|
| Fonction | Nuit courante |
| Matière | Lampes, gaz, foyers, lueur du ciel urbain |
| Cotes | 2 lux sous une lampe, moins de 0,1 entre deux (local) |
| Liaison | Délestage selon la tension ([éclairage](../../energie/reseau-electrique/eclairage-public.md)) |
| Mouvement | Façades allumées par vagues ; rues qui perdent leurs lampes quand la tension baisse |
| Usure visible | Films de suie plus épais d'heure en heure |
| Son | Pas rares, chocs de métal qui refroidit |
| Défaillance | Tout éclairé à 3 h : faux, et cher |

La couverture de vapeur renvoie l'orange de la ville : le ciel de nuit, vu d'en bas, est un brun roux, jamais noir pur.

### ART-LUM-HEUR-04 Nuit de Scorie pleine
| Champ | Valeur |
|---|---|
| Fonction | Nuit la plus froide et la plus lisible en haut |
| Matière | Scorie à 0,1 lux, ciel net, givre |
| Cotes | Ombres nettes sur les toits ; −25 °C (K-V04) |
| Liaison | Verrière et Arcades ; l'Étage de Cendre n'en voit qu'une pâleur |
| Mouvement | Panaches des sept cheminées qui coupent le disque |
| Usure visible | Tout tuyau piqué se trahit par son fil blanc |
| Son | Cerclages qui claquent |
| Défaillance | Peindre la nuit de Cendre en bleu lunaire : la lune n'y arrive pas |

Le F8 J19 à 2 h, le 0417 marche 1,1 km : en bas, des halos et du givre ; au-dessus, une Scorie qu'il ne voit pas.

### ART-LUM-HEUR-05 La Lame
| Champ | Valeur |
|---|---|
| Fonction | Ouvrir la vue et raccourcir les vies |
| Matière | Vent catabatique sec (GEO-CLI-01) |
| Cotes | 15 m/s par à-coups ; visibilité jusqu'au double en bas (local) |
| Liaison | Arrive par le nord, couche tout vers le sud |
| Mouvement | Panaches horizontaux, bouffées de 0,4 s, lampes suspendues qui battent |
| Usure visible | Volets de capotage fermés, givre d'un seul côté |
| Son | Sirène à deux coups, tôles qui vibrent |
| Défaillance | Vapeur verticale dans un plan de Lame : faute de raccord |

La perte d'une cuve à chaud passe de 140 à plus de 200 W (K-E08, GEO-CLI-01) : on voit des files doubler aux postes.

### ART-LUM-HEUR-06 La Chape
| Champ | Valeur |
|---|---|
| Fonction | Peser sur le deuxième acte |
| Matière | Couvercle d'air chaud à 300 m (GEO-CLI-02) |
| Cotes | β doublé à l'Étage de Cendre, 0,196 par mètre |
| Liaison | Les panaches montent, butent et s'étalent sous le couvercle |
| Mouvement | Air presque immobile : les bouffées restent sur place |
| Usure visible | Suie doublée sur les lentilles, essuyées chaque heure |
| Son | Ville étouffée, sifflets sans écho |
| Défaillance | Vent visible dans la rue : la Chape n'en a pas |

Depuis la Verrière, c'est le plus beau temps : une mer brune et orangée, percée par les sept cheminées. En bas, on ne voit pas son voisin de file à 20 m.

### ART-LUM-HEUR-07 Coupure et délestage
| Champ | Valeur |
|---|---|
| Fonction | Faire de la lumière un événement |
| Matière | Tableau de salle, vannes de quartier |
| Cotes | Sous 108 V : ruelles, puis arcs sans Œil de rue, puis treuils |
| Liaison | Une coupure de vapeur arrête aussi les timbres et les treuils |
| Mouvement | Extinction par départs, à 2 s d'intervalle (local) |
| Usure visible | Braseros sortis, chaînes de mains le long des murs |
| Son | Claquements au tableau, puis silence |
| Défaillance | Carrefour surveillé éteint : quelqu'un a saboté |

## Montage
1. Date et heure. 2. Hauteur du Foyer. 3. Temps du jour (vent, β, température). 4. Lampes autorisées à cette heure. 5. Givre accumulé depuis le dernier redoux : il reste jusqu'à ce qu'une chaleur l'enlève (R-F07).

## Pannes et réparation de fortune
Un raccord faux vient d'un vent qui change entre deux plans : noter sur chaque plan direction et vitesse. Dans la ville, faute de bulletin, on lit l'heure aux sifflets et le froid à la longueur des couronnes.

## Pour la 3D
Lampe soleil de 0,6° ; intensité = lux / 683 (51 pour 35 000 lux), teinte selon la hauteur ([sources](sources-de-lumiere.md)). Scorie : second soleil de 0,55°, 0,00015. Voûte : fond coloré, 11 800 K clair, 7 000 K couvert (local). Jeu : une seule horloge pilote ciel, tension et sifflets (R-F12).

## Un détail qui raconte
Un coursier de l'Étage de Cendre porte au col un petit miroir incliné vers le haut. Personne d'autre n'en a. Il attend les trouées de midi : en onze ans de tournées (local), il a attrapé le disque entier trois fois, et il a poinçonné les trois dates à l'intérieur de son capot.
