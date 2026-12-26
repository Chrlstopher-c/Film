# ENE-CHAU : La Chaudière-mère

## Rôle
La Chaudière-mère brûle 240 t de houille à l'heure (K-N02) et en tire 1 800 t de vapeur à 16 bar (K-N01), soit la chaleur, la lumière et les injections de 1,4 million de corps (K-V01). Elle n'est pas une chaudière mais 63 chaudières multitubulaires, rangées en 7 nefs rayonnantes autour du Premier Ballon de l'an 0, chaque nef ayant sa cheminée de 240 m (K-V03). C'est le lieu de travail du [0417](../../societe/personnages/anselme-0417.md), chauffeur de la nef II, et l'un des rares endroits de Hautfourneau où un gabarit a trop chaud.

## Schéma de fonctionnement
```mermaid
flowchart LR
    CH["Houille : 240 t/h"] --> TR["63 trémies, 8 h de réserve"]
    TR --> GR["Grilles à chaîne : 56 allumées"]
    EAU["Condensats 45 % et eau d'appoint 990 m³/h"] --> PA["Pompes alimentaires"]
    PA --> ECO["Économiseurs : 34 vers 115 °C"]
    ECO --> BA["Ballons et tubes : 16 bar, 201 °C"]
    GR --> BA
    BA --> CN["7 collecteurs de nef Ø 650"]
    CN --> CO["Couronne de vapeur Ø 900"]
    CO --> ART["8 artères Ø 600"]
    GR --> FU["Fumées 1 067 kg/s"]
    FU --> ECO
    ECO --> CHEM["7 cheminées de 240 m"]
    GR --> CE["Cendre : 576 t/jour"]
```

## Plan et cotes d'ensemble
Toutes les valeurs de ce tableau sont (local), sauf constante citée.

| Ouvrage | Cotes | Nombre |
|---|---|---|
| Emprise totale | disque d'environ 320 m de diamètre | 1 |
| Rotonde centrale (Premier Ballon, salle des vannes) | Ø 80 m, voûte à 52 m | 1 |
| Nef de chauffe | 32 m de large, 96 m de long, voûte à 45 m | 7 |
| Chaudière | 6,2 m de large, 9 m de profondeur, 14 m de haut | 9 par nef, 63 |
| Cheminée | 240 m (K-V03), à 150 m du centre | 7 |
| Niveau de chauffe | 0 m, Étage de Cendre (K-V02) ; cendriers à −12 m | |

Les nefs sont en étoile pour trois raisons de calcul : les collecteurs convergent au plus court vers la rotonde ; la houille arrive par un anneau de rails extérieur et descend dans les trémies sans traverser les salles ; les cheminées, écartées de 130 m d'axe en axe, ne se volent pas leur tirage.

Dans chaque nef, les façades se regardent par-dessus l'allée de chauffe : cinq chaudières d'un côté (1 à 5), quatre de l'autre (6 à 9). La dixième place abrite les deux postes de recharge de l'équipe. Une chaudière se nomme par sa nef et son rang : II-4.

## Combien de chaudières
1 800 t/h à 30 kg de vapeur par m² de surface chauffée et par heure (local) demandent 60 000 m². Un corps porte 608 tubes de Ø 102 sur 5,5 m, soit 1 072 m². Il en faut **56 allumées** (32,1 t/h chacune). Une chaudière par nef reste éteinte pour détartrage et visite : 56 + 7 = **63 installées**. À la saison des Purges, cette neuvième est la seule marge de la ville ([corps de chauffe](corps-de-chauffe.md)).

## Interfaces
| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Houille, 5 760 t/jour (K-N02) | [Arrivée du charbon](../charbon-eau-cendres/arrivee-du-charbon.md) |
| Entrée | Eau adoucie, 990 m³/h (K-N04), et condensats | [Eau et adoucissement](../charbon-eau-cendres/eau-et-adoucissement.md) |
| Sortie | Vapeur, 8 artères de 600 mm à 27 m/s (K-N05) | [Artères](../reseau-vapeur/arteres.md), puis [vannes](../reseau-vapeur/vannes.md) |
| Sortie | 860 t/h aux dynamos (K-N09) | [Dynamos de district](../reseau-electrique/dynamos-de-district.md) |
| Sortie | 470 t/h aux injections (K-N09) | [Alimentation du poste](../poste-de-recharge/alimentation-du-poste.md) |
| Sortie | 470 t/h à l'industrie et au chauffage (K-N09) | [Artères](../reseau-vapeur/arteres.md) |
| Sortie | Cendre, 576 t/jour (K-N03) | [Évacuation des cendres](../charbon-eau-cendres/evacuation-des-cendres.md), [fouisseur](../../bestiaire/rampants/fouisseur-de-cendre.md) |
| Sortie | Ordres de coupure affichés la veille | [Vannier](../../bestiaire/ordre-et-police/vannier.md) |

## Assemblages
| Code | Assemblage | Ce qu'il fait | Fiche |
|---|---|---|---|
| ENE-CHAU-FOY | Foyers et grilles | brûle 4,3 t/h par chaudière sur une chaîne qui rampe | [foyers-et-grilles.md](foyers-et-grilles.md) |
| ENE-CHAU-CORPS | Corps de chauffe | transforme 23,7 MW en vapeur par chaudière | [corps-de-chauffe.md](corps-de-chauffe.md) |
| ENE-CHAU-VAN | Salle des vannes | partage la vapeur entre 8 artères | [salle-des-vannes.md](salle-des-vannes.md) |
| ENE-CHAU-CHEM | Cheminées et tirage | aspire l'air sans un seul ventilateur | [cheminees-et-tirage.md](cheminees-et-tirage.md) |
| ENE-CHAU-EQUI | Équipes de chauffe | 112 corps par quart de 12 heures | [equipes-de-chauffe.md](equipes-de-chauffe.md) |

## Ce que l'on voit et entend
Dans une nef : deux rangs de façades de brique cerclées de fer, des portes rondes à hublot, au-dessus les ballons rivetés, plus haut les trémies et les passerelles, plus haut encore la voûte noire percée de verrières crasseuses (R-D02). Les grilles avancent de 2,6 mm par seconde, les grattoirs d'économiseur montent et descendent, les soutiers piquent les trémies (R-D03). Orange aux portes, bleu-gris partout où le feu ne porte pas (R-V02). On entend les chaînes de grille, le battement des pompes alimentaires, le sifflement d'une soupape qui se lève, les coups de perche, et dessous un grondement continu de tirage qui cesse seulement quand un registre tombe.

## La Chaudière est-elle vivante ?
Les affiches de la Fonderie disent « l'installation ». Les chauffeurs disent « elle », ce qui ne prouve rien, puisque chaudière est féminin. Aucune pièce connue ne porte de cahier de cames. **Réponse réservée** (R-F10) : aucune fiche ne tranche, et aucun indice ne doit devenir une preuve.

| Indice | Où on le voit | Explication proposée, et ce qui lui manque |
|---|---|---|
| La règle de dilatation de la couronne oscille de 3 mm, toutes les 9 minutes (local), à pression constante | [salle des vannes](salle-des-vannes.md) | courants d'air ; les portes fermées, l'aiguille continue |
| Le Premier Ballon, hors service, est plus tiède sur la face sans conduite | rotonde | rayonnement de la voûte ; la voûte est symétrique |
| Son tube de niveau monte pendant les Purges | trappe de visite | condensation ; personne n'a trouvé l'entrée d'eau |
| La nuit, les façades craquent dans l'ordre I à VII | nefs | refroidissement des registres ; l'ordre tient quand on les manœuvre autrement |
| Une lame de l'[inspecteur](../../bestiaire/rampants/inspecteur-de-chaudiere.md) vibre avant son coup de marteau | ballon II-4 (local) | un voisin qui frappe ; la chaudière voisine était éteinte et vide |

## Règles et constantes appliquées
R-M01, R-M02, R-M09, R-M10 ; R-B03, R-B04 ; R-D02, R-D03 ; R-F03 (bilan fermé) ; R-S02 ; R-V02, R-V04. K-N01 à K-N05, K-N09, K-V01 à K-V05.

**Bilan de chaleur (R-F03).** Houille à 24 MJ/kg (local) : 66,7 kg/s donnent 1 600 MW. La vapeur, de l'eau à 34 °C à la vapeur saturée à 16 bar, emporte 500 kg/s × 2 652 kJ/kg = 1 326 MW. Rendement 83 %. Les fumées à 200 °C emportent 234 MW, les murs et le mâchefer les 40 MW restants.
