# VIL-INT-TAV : Aux Sept Cheminées

Constantes : K-E08, K-A09, K-V02, K-V04, K-M06. Règles : R-B02, R-M01, R-M09, R-D02, R-S01, R-F02, R-F11.

## Fonction
Verser de l'huile tiède à la fin du quart et tenir ses clients au chaud assez longtemps pour qu'ils en reprennent. Cantine à l'[Étage de Cendre](../strates/etage-de-cendre.md), à 200 m de la porte de chauffe (local), tenue par Eulalie, gabarit à trois bras. Elle ne sert pas un insolvable à crédit et lui laisse la burette des fonds.

## Plan coté (mm)

```
 rue  ||rideau de chaînes                               fond
      ||  [plaque]   === comptoir 4000 sur tréteaux ===  [fût tiédi]
      ||  brasero       Eulalie, rail de 3 bras          [ardoise]
      ||                 burettes pendues à 2050
      ||  == banc ==    == banc ==    == banc ==         renfoncement
      ||  == banc ==    == banc ==    == banc ==         (parties)
      |<------------------------- 8000 ---------------------------->|
                   largeur 4200, hauteur 2800, porte 1200
```

## Chaleur et lumière
- **Brasero** sous la plaque d'essai : un seau de 5 kg par jour, 1,5 th (K-A09), à 24 MJ/kg : 2,1 kW sur seize heures.
- **Les clients** : chacun cède 146 W par sa cuve dans une salle tiède (K-E08).
- **Fût** : serpentin sur le retour de condensats du quartier.
- **Lumière** : une lampe de district sur le comptoir, la braise rouge sous la plaque, les points de rue entre les chaînes.

**Calcul de salle.** Murs, toit et rideau perdent environ 150 W/K (local). Vide, brasero seul : 14 K, soit 5 °C par -9 °C (K-V04). Douze clients ajoutent 1,75 kW : 26 K, **17 °C**. La salle la plus chaude est la plus pleine, et un banc vide se voit au givre. Eulalie garde donc les bavards.

**Calcul de caisse.** Marge de 0,1 th par burette, comme à la [fontaine](../../bestiaire/fixes/fontaines-a-huile.md) (local) : le seau de charbon se paie à la quinzième.

## Pièces

### VIL-INT-TAV-01 Comptoir à gouttière
| Champ | Valeur |
|---|---|
| Fonction | Servir, et rattraper chaque goutte |
| Matière | Tôle de laiton sur tréteaux de fonte, filtre de grille, jarre d'étain |
| Cotes (mm) | 4 000 × 450, haut 1 100 ; gouttière 30 × 25, pente 1 pour 100 |
| Liaison | Quatre tréteaux boulonnés au sol de brique |
| Mouvement | Filet lent vers la jarre : la « burette des fonds » |
| Usure visible | Deux plages claires à hauteur de coudes, lies noires au filtre |
| Son | Goutte sonore dans la jarre presque vide, sourde quand elle monte |
| Défaillance | Filtre crevé : limaille dans les fonds, et c'est le plus pauvre qui la boit |

### VIL-INT-TAV-02 Rail des burettes
| Champ | Valeur |
|---|---|
| Fonction | Garder les burettes tièdes et hors de portée |
| Matière | Fer plat, pendeloques à ressort, cols d'étain |
| Cotes (mm) | 3 600 de long, à 2 050 ; 40 places au pas de 90 |
| Liaison | Trois suspentes au plafond |
| Mouvement | Balancement à chaque porte ; le bras haut d'Eulalie les décroche |
| Usure visible | Cols polis, huit crochets vides, un crochet à ruban de cuivre réservé à un mort |
| Son | Carillon sec quand un tramway passe |
| Défaillance | Ressort fatigué : une burette tombe, et l'on compte qui se baisse |

### VIL-INT-TAV-03 Brasero et plaque à goutte
| Champ | Valeur |
|---|---|
| Fonction | Essayer l'huile avant de payer, chauffer la salle |
| Matière | Panier de fonte, plaque de fonte dressée, hotte de tôle |
| Cotes (mm) | Plaque 500 × 300 × 12 à 1 000 ; hotte Ø 250 |
| Liaison | Trois pieds, chaîne de retenue au mur |
| Mouvement | Fumée droite, ou crépitement qui saute |
| Usure visible | Constellation d'étoiles brunes à bords durs, traces d'huile coupée |
| Son | Grésil ; un « pac » sec pour l'eau |
| Défaillance | Plaque fendue : la goutte fume de travers, plus personne ne croit personne |

### VIL-INT-TAV-04 Fût tiédi
| Champ | Valeur |
|---|---|
| Fonction | Tenir 100 L à 35 °C, assez fluide pour couler |
| Matière | Cuivre cerclé, serpentin, laine de laitier sous tôle |
| Cotes (mm) | Ø 450 × 650, sur chantier de fer à 600 |
| Liaison | Deux raccords à vanne sur le retour, robinet à quart de tour |
| Mouvement | Flotteur dont la tige monte d'un doigt au-dessus du couvercle |
| Usure visible | Vert-de-gris au raccord, craie des niveaux sur la tôle |
| Son | Glouglou bref au soutirage |
| Défaillance | Retour coupé en Purge : huile épaisse, burette remplie en cinq minutes |

À 35 °C, la viscosité vaut 0,04 Pa·s ; à -9 °C, 1,0 (local). Quand le quartier est coupé, la buvette ferme à moitié.

### VIL-INT-TAV-05 Bancs-perchoirs
| Champ | Valeur |
|---|---|
| Fonction | S'appuyer sans loger sa cuve contre un dossier |
| Matière | Profil creux de fer, sans dossier |
| Cotes (mm) | 2 400 × 40 × 80, paroi 4, à 780, trois pieds |
| Liaison | Pieds rivetés Ø 10 (K-M06) sur platines |
| Mouvement | Fléchit à peine quand un porteur s'y pose |
| Usure visible | Arêtes usées aux quatre places, initiales au burin |
| Son | Tintement qui annonce le poids de l'arrivant |
| Défaillance | Rivet cisaillé : le banc pivote et vide tout le rang |

**Calcul.** Quatre corps de 150 kg, portée de 1,2 m entre pieds : environ 25 MPa, loin des 235 de l'acier doux (local). Un porteur de 400 kg peut s'y joindre.

### VIL-INT-TAV-06 Ardoise à dix clous
| Champ | Valeur |
|---|---|
| Fonction | Tenir les dettes de comptoir, au nombre de dix |
| Matière | Planche de tôle noircie, dix clous forgés, plaquettes percées |
| Cotes (mm) | 600 × 300, à 1 700 |
| Liaison | Vissée derrière le comptoir |
| Mouvement | Les plaquettes se balancent au passage d'Eulalie |
| Usure visible | Traits de craie effacés au pouce, un clou tordu |
| Son | Crissement de la craie |
| Défaillance | Plaquette perdue : Eulalie paie la différence de mémoire |

Un onzième clou a existé. Elle l'a scié le jour où son client est parti à la refonte et où la somme est passée sur son livret à elle.

## Trente accessoires
1. Godets à anse.
2. Burette des fonds à col large.
3. Pelle à granulés.
4. Trois bacs de grésil, pois, gros grains.
5. Assiette de fer pour le grésil tiède.
6. Bac à granulés usés.
7. Entonnoirs gradués.
8. Craie de soufre.
9. Chiffon de mailles.
10. Balance à burettes.
11. Volet à prix chaulés.
12. Cloche de fermeture.
13. Tisonnier.
14. Seau marqué.
15. Jeu du Train sur un tabouret de fonte.
16. Jetons de Douze mille.
17. Clés de chauffeurs posées en tas pendant les parties.
18. Patères à capes.
19. Râtelier à béquilles.
20. Tapis de chaînes au seuil contre la suie.
21. Seringue à déboucher les becs.
22. Fiole d'huile claire sous le comptoir, sans cachet.
23. Boîte de briquettes de coke.
24. Cornet d'oreille du fond.
25. Affiche : « PASSÉ 60 DEGRÉS, LA CASSE EST POUR VOUS. »
26. Bassin d'eau de tête à louche.
27. Pince à burettes hautes.
28. Manomètre du retour, cadran fêlé.
29. Lanterne sourde pendue près de la porte de derrière.
30. Tôle : « ARDOISE : DIX CLOUS. PAS ONZE. »

## Cinq éléments en mouvement
1. Les trois bras d'Eulalie sur leur rail : un verse, un essuie, un marque.
2. Les burettes qui se balancent.
3. La fumée de la plaque.
4. La goutte vers la jarre.
5. Le rideau de chaînes, écarté à chaque relève.

## Sons
Grésil de la plaque, entendu à vingt mètres ; broyeurs qui mâchent chacun à sa cadence ; craie ; tic d'un jeu qui bloque puis un juron ; à la relève, les sifflets des sept cheminées et vingt clés de 9 qui tintent.

## Montage
Raccorder le fût au retour avant tout ; poser le comptoir avec sa pente, vérifiée à la bille ; pendre le rail ; visser les bancs ; allumer le brasero en dernier, rideau fermé.

## Pannes et réparation de fortune
Brasero mort faute de charbon : les bancs se resserrent dos à dos et la tournée devient gratuite pour qui reste. Fût figé : burettes posées sur la plaque, à surveiller. Lampe grillée : on joue à la lueur des yeux.

## Pour la 3D
[Générateurs](../../production/pipeline/generateurs-parametriques.md) : chaînes, rivets, burettes avec trois différences. Huit clients en trois plans (R-D02). Plan idéal : depuis la jarre, contre-plongée le long de la gouttière, une goutte au premier plan, la plaque qui fume, la rue bleue dans le rideau.

## Un détail qui raconte
La jarre des fonds n'est jamais vide quand un certain insolvable doit passer. Eulalie penche un bras, verse une dose pleine dans la gouttière comme par maladresse, et essuie autour sans toucher au filet.
