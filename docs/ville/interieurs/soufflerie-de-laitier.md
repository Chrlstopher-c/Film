# VIL-INT-SOUFL : La soufflerie de laitier

Constantes : K-A04, K-E03, K-E08, K-N06, K-V04, K-M01, K-M02, K-M06. Règles : R-M01, R-M02, R-M09, R-M10, R-S03, R-F02, R-F03, R-F10.

## Fonction
Fabriquer le calorifuge des conduites : de la laine de laitier. Un atelier légal, compté au kilo, qui sert aussi de couverture à une équipe de [Souffleurs](../../societe/factions/souffleurs.md). Le bruit du jet couvre le sifflement d'une prise, et la laine stockée en balles étouffe le reste.

## Plan coté (mm)

```
 rue du Gel
   |  cubilot 5 000 et coulée  ->  chambre bombée 7 000 × 5 000, saillie 1 200 au-dessus de 3 000
   |  3 hublots Ø 500 : filet, tempête, tambour
   |  cardes, balles           mur pivotant  ->  puits Ø 900
   |  toit : cubilot à mitre, 3 manches de 6 000, cyclone, silo, potence
        visitable 8 000 × 7 000 ; hauteur 19 000
```

## Énergie et calcul
**La fusion.** 90 kg de laitier à l'heure (local) portés à 1 450 °C demandent environ 150 MJ ; au coke de 29 MJ/kg et 35 % de rendement, 15 kg de coke à l'heure.

**Le jet.** Détendue à 4 bar sur un Capillaire (K-N06), la vapeur sort par une fente annulaire d'environ 48 mm² et éclate le filet en fibres : 90 kg à l'heure au compteur, un kilo de vapeur par kilo de laine (local).

**Ce que la nuit vole.** Derrière le mur, une selle percée à 3 mm sur une dérivation d'Artère à 16 bar prend 39 kg à l'heure. Six heures vingt font 243 kg, soit quarante corps à 8 injections de 0,76 kg (K-A04, K-E03). La perte se divise entre les livrets du secteur : 0,24 th par jour et par voisin ([comptage](../../energie/reseau-vapeur/comptage.md)).

**Cinq questions (R-M01).** Source : coke, Capillaire, 110 V. Transformation : cubilot, jet, train de laiton. Mouvement : filet, tambour, cardes. Rejet : fumée à la mitre, poussière dans les manches, eau de purge. Entretien : le tenancier, qui secoue les manches et vide le cyclone.

## Pièces

### VIL-INT-SOUFL-01 Cubilot
| Champ | Valeur |
|---|---|
| Fonction | Fondre le laitier des foyers |
| Matière | Tôle rivée, garnissage de brique réfractaire, goulotte, mitre |
| Cotes (mm) | Ø 900 × 5 000 ; rivets Ø 10 au pas de 30 (K-M06) ; goulotte de 600 |
| Liaison | Socle de fonte, gueulard sur le toit avec treuil |
| Mouvement | Charge au treuil toutes les 20 minutes (local) |
| Usure visible | Peinture cloquée en bandes, coulures vertes au bec |
| Son | Ronflement, crépitement de la charge |
| Défaillance | Réfractaire percé : la tôle rougit, on arrose et l'on coule le reste au sable |

### VIL-INT-SOUFL-02 Chambre de soufflage
| Champ | Valeur |
|---|---|
| Fonction | Retenir la fibre en vol |
| Matière | Tôle rivée bombée, trois hublots de verre armé, buse de bronze |
| Cotes (mm) | 7 000 × 5 000 ; hublots Ø 500 ; fente annulaire de 48 mm² |
| Liaison | Consoles sur l'ossature ; buse vissée sur le tuyau venant du détendeur |
| Mouvement | Jet continu, filet orange qui éclate en blanc |
| Usure visible | Hublots dépolis à l'intérieur, chiffon gras au verrou |
| Son | Rugissement du jet, qu'on entend au canal |
| Défaillance | Buse bouchée : le filet tombe en boule au fond de la chambre |

### VIL-INT-SOUFL-03 Tambour collecteur
| Champ | Valeur |
|---|---|
| Fonction | Rouler la nappe de laine |
| Matière | Tambour de tôle perforée, roue et pignon de laiton |
| Cotes (mm) | Ø 3 000 ; z 96 et 16, module 8 (K-M01), d = 768 et 128, entraxe 448 (K-M02) |
| Liaison | Arbre sur deux paliers de bronze, moteur de 0,75 kW |
| Mouvement | Deux tours par minute |
| Usure visible | Trous obturés par des touffes grises, dents polies |
| Son | Cliquetis régulier sous le rugissement |
| Défaillance | Nappe enroulée trop serrée : l'arbre cale, le fusible saute |

### VIL-INT-SOUFL-04 Manches et cyclone
| Champ | Valeur |
|---|---|
| Fonction | Garder les fibres hors de la rue |
| Matière | Toile d'amiante goudronnée en manches, cyclone de tôle, silo |
| Cotes (mm) | Trois manches Ø 700 × 6 000 |
| Liaison | Suspendues à une traverse sur le toit, conduit depuis la chambre |
| Mouvement | Gonflement à chaque bouffée, secousse à la corde |
| Usure visible | Reprises à la tresse, blanc au pied |
| Son | Claquement de voile, puis chute de poussière dans le silo |
| Défaillance | Manche déchirée : neige grise sur la rue, amende de la compagnie |

### VIL-INT-SOUFL-05 Potence, balle et mur
| Champ | Valeur |
|---|---|
| Fonction | Dire au dehors si la prise est ouverte |
| Matière | Fer rond, poulie, corde de mailles, balle de laine, mur pivotant sur crapaudine |
| Cotes (mm) | Balle de 80 kg, Ø 600 ; mur 1 200 × 2 200 ; puits Ø 900 |
| Liaison | Potence sur la façade ; mur ouvrant sur le puits vers la dérivation |
| Mouvement | Balle haute : collier ouvert ; au sol : un Vannier rôde |
| Usure visible | Poulie brillante, arc au sol devant le mur |
| Son | Claquement de la corde, gond qui grince |
| Défaillance | Balle coincée haute : des insolvables montent quand la prise est fermée |

## Métier et dette
Le tenancier et ses cardeurs sont endettés ; la laine sort sous contrat, le compteur la précède. Damase Contretemps tient l'horaire ([Souffleurs](../../societe/factions/souffleurs.md)). La compagnie a raison sur un point : une prise mal posée gèle une rue. Les Souffleurs ont tort de dire que leur trou ne coûte rien. Le perdant est le voisin qui n'a jamais vu la balle monter.

## Ce que l'on voit et entend
Un ventre de tôle qui déborde sur la rue, trois hublots où l'on voit passer du feu et de la neige, les manches qui respirent sur le toit, la balle au bout de la potence. Plaque d'atelier : « COMPTEUR PLOMBÉ. PLOMB ROMPU : 12 TH. »

## Montage, dans l'ordre
1. Cubilot et socle. 2. Chambre, consoles. 3. Tambour et moteur. 4. Détendeur, compteur plombé, buse (R-M10). 5. Manches, cyclone. 6. Puis, sans témoin, le puits et le mur.

## Pannes et réparation de fortune
Coke manquant : le cubilot tombe au rouge sombre, le filet casse. Fusible sauté : tambour à la manivelle. Vannier à la porte : balle descendue, robinet fermé, mur rabattu.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : tôle bombée rivetée, denture laiton, manches à trois silhouettes. Cycles : jet, tambour, gonflement des manches, balle `monte` et `descend`. Interactions `balle`, `mur`, `injection_cachee`.

## Un détail qui raconte
Derrière le mur pivotant, quarante traits de craie sur une poutre, effacés chaque soir et retracés chaque matin. Un quarante et unième apparaît certains jours, plus court. Personne dans l'équipe ne le trace devant les autres.
