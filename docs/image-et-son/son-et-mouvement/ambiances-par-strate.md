# ART-SON-STRATE : Ambiances par strate

Sous-système : [Son et mouvement](README.md).

## Fonction
Donner à chaque niveau de Hautfourneau (K-V02) un fond qu'on reconnaît les yeux fermés, fait de sources qu'on peut aller voir.

## Principe et calculs
Un fond a trois couches : une **nappe** continue (grondement, vent, eau), des **coups réguliers** tenus par une machine nommée, des **accidents** tirés par la foule et la pression. La nappe suit la pression du quartier : vanne fermée, elle tombe, et il reste les gouttes et la tôle qui se contracte.

**Réverbération.** Sabine, T = 0,161 V / A, sur un volume type de chaque strate (dimensions et absorptions locales) :

| Lieu type | V (m³) | A (m²) | T |
|---|---|---|---|
| Galerie 50 × 4 × 3 m, brique mouillée | 600 | 28 | 3,4 s |
| Rue couverte, segment de 40 m, deux bouts ouverts | 10 000 | 860 | 1,9 s |
| Atelier des Presses, tôle | 4 800 | 300 | 2,6 s |
| Halle d'Arcades tendue de mailles | 14 400 | 533 | 4,3 s |
| Salon de Verrière, verre et émail | 576 | 26 | 3,6 s |

La Verrière est la strate la plus calme et l'une des plus longues en écho : rien n'y absorbe une tasse posée.

## Pièces

### ART-SON-STRATE-01 Galeries
| Champ | Valeur |
|---|---|
| Fonction | Entendre qu'on est sous la ville et que l'eau monte |
| Matière et cotes | Voûtes de brique, caniveaux de fonte, pompe d'exhaure |
| Nappe | Ruissellement, 60 dB, 90 près de l'exhaure |
| Coups | Un coup de pompe toutes les 15 s, ressenti dans la dalle |
| Accidents | Gouttes, sifflets de convoi, coups de conduite qui courent de colonne en colonne |
| Signe de panne | La pompe manque un coup : les têtes se lèvent avant que l'eau bouge |

### ART-SON-STRATE-02 Étage de Cendre
| Champ | Valeur |
|---|---|
| Fonction | Se diriger sans voir au-delà de 90 m, 40 en Purge (K-V05) |
| Matière et cotes | Dalles sur mâchefer, plancher de tôle à 25 m, [timbres de carrefour](../../ville/strates/etage-de-cendre.md) à cloches Ø 250 et Ø 180 |
| Nappe | Foule ferrée et purges, 80 dB |
| Coups | Timbres à came, un motif propre à chaque carrefour |
| Accidents | Câble de tramway dans sa fente, trompe de coursier, sirène de coupure |
| Signe de panne | Timbre muet : un frappeur loué tape à contretemps, et les habitués se trompent de rue |

### ART-SON-STRATE-03 Presses
| Champ | Valeur |
|---|---|
| Fonction | Faire sentir des ateliers posés sur des poutres |
| Matière et cotes | Poutres de 8 m, plancher à 5,7 Hz, courroies, poinçons |
| Nappe | 95 dB en atelier, 70 sur les coursives |
| Coups | Presses à des cadences toutes différentes, jamais entre 155 et 185 par minute, bande interdite |
| Accidents | Conversations de [Bras](../../bestiaire/main-d-oeuvre/bras-de-poutre.md) frappées sur les rails |
| Signe de panne | Une presse entre dans la bande : les vitres se mettent à vibrer en montant, puis quelqu'un hurle au volant |

### ART-SON-STRATE-04 Arcades
| Champ | Valeur |
|---|---|
| Fonction | Faire entendre les comptes |
| Matière et cotes | Tubes pneumatiques, guichets de laiton, volets de tôle émaillée 2 200 × 900 |
| Nappe | 55 dB, patins sur les dalles |
| Coups | Tampons et poinçons, sans période commune |
| Accidents | Cartouche qui tombe dans son sac de mailles, claquement en file des volets |
| Signe de panne | Sirène météo, deux coups : la Lame arrive, la halle se vide, les tubes restent seuls |

### ART-SON-STRATE-05 Verrière
| Champ | Valeur |
|---|---|
| Fonction | Vendre le silence comme un luxe (R-S04) |
| Matière et cotes | Pans de verre, porcelaine, balanciers, tasses à huile |
| Nappe | 30 dB ; condensation dans les descentes |
| Coups | Balanciers de salon, peignes sous cloche |
| Accidents | Émail qui frotte, lunette qu'on règle, très loin les Presses qui martèlent |
| Signe de panne | Un pan fêlé siffle au vent à −25 °C (K-V04) : le seul bruit que personne n'a payé pour entendre |

### ART-SON-STRATE-06 Les six voix de relève
| Champ | Valeur |
|---|---|
| Fonction | Dire à chacun que c'est son heure |
| Matière et cotes | Sifflets de cheminée à tube fermé, L = c / 4f, c = 480 m/s (local) |
| Rythme | 5 h 15 à 6 h 30, puis à partir de 17 h 15, un toutes les 15 min |
| Notes (local) | Galeries 110 Hz (1 090 mm), Cendre 165 (727), Presses 220 (545) puis 277 (433), Arcades 370 (324), Verrière 554 (217) |
| Usure | Calcaire et givre : la voix monte ou se dédouble |
| Défaillance | Voix absente : la strate part en retard d'un quart d'heure, et le retard est poinçonné |

### ART-SON-STRATE-07 Sœur-marteau et son répons
| Champ | Valeur |
|---|---|
| Fonction | Donner à la ville un battement qu'on peut aller chercher |
| Matière et cotes | Pilon de 12 t, chute de 2 m, 235 kJ, assis au sol de l'aciérie basse ; aucune poutre des Presses ne le porterait |
| Rythme | Un coup toutes les 4 s (local), chute en 15 images |
| Répons | Le [marteleur](../../bestiaire/colosses-de-chantier/marteleur-de-pieux.md) Contrecoup, un coup toutes les 2 s, laisse tomber le sien 1 s avant et 1 s après elle |
| Signe | Burettes qui tintent dans les alcôves |
| Défaillance | Lingot froid refusé : elle s'arrête, Contrecoup continue seul et le quartier sait qu'on discute à l'aciérie |

Le son parcourt 326 m/s à −9 °C. Un marcheur qui va de l'un à l'autre change l'écart d'arrivée de 6 ms par mètre : tous les 163 m, les coups passent de l'unisson à l'alternance.

### ART-SON-STRATE-08 Le brouillard et la distance
| Champ | Valeur |
|---|---|
| Fonction | Faire arriver le son avant l'image |
| Matière et cotes | Air chargé de suie, tôles, conduites d'acier |
| Rythme | 0,12 s de retard à 40 m ; dans l'acier, environ 5 100 m/s, le coup arrive avant le bruit |
| Règle | La brume coupe la vue, pas le son ; une tôle entre source et oreille coupe d'abord les aigus |
| Usure | Givre sur les façades : réflexions plus claires la nuit |
| Défaillance | Une vanne fermée se remarque au trou qu'elle laisse dans la nappe |

## Montage
1. Choisir la strate et l'heure ; poser la nappe selon la pression.
2. Placer les coups réguliers sur leurs machines, dans l'espace.
3. Semer les accidents selon la foule, jamais deux fois au même intervalle.
4. Réserver trois plans : contact proche, travail à 10 m, machine lointaine (R-D02).
5. Laisser des creux (R-D05).

## Pannes et réparation de fortune
- Bouillie aux Presses : retirer des sources, garder trois machines lisibles.
- Boucle qu'on reconnaît : allonger, désaccorder les périodes.
- Montée en cage : fondre les fonds sur la cote, les chocs s'espacent, s'aiguisent puis disparaissent.

## Pour la 3D et le jeu
Une source sonore par objet modélisé, attachée à sa pièce mobile ; priorité aux coups porteurs d'information (relève, coupure, trompe). Le moteur sonore dose les nappes sur la hauteur, la pression, l'heure et la foule. Les effectifs visibles suivent la [vie de rue](../../ville/vie-de-rue/foules-et-comportements.md).

## Un détail qui raconte
Un Ouvré muté des Galeries aux Arcades dort à travers la sirène du matin pendant une fournée : son oreille attend encore 110 Hz. La première retenue sur son livret vient d'un sifflet qu'il a entendu et pris pour celui des autres.
