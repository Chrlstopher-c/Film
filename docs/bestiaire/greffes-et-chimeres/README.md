# BES-CHI : Greffes, chimères et parias

Sous-système du [Bestiaire](../../00-canon/04-lexique.md). Code `BES-CHI`.

## Rôle
Ce sous-système rassemble les Ouvrés dont le corps n'est plus celui que la Fonderie a coulé : pièces ajoutées, retirées ou partagées sans tampon. Chacun vient d'une ligne de compte : une saisie pour arriéré, quarante jours sans injection, un effacement de cames qui n'a pas eu lieu. Les [Souffleurs](../../societe/factions/souffleurs.md) les montent, les alimentent et les cachent, et chaque montage doit marcher avec ce qu'on a trouvé.

## Schéma de fonctionnement

```mermaid
flowchart LR
    CAUSE["Saisie, arriéré, ordre des 40 jours, cames non effacées"] --> CORPS["Corps incomplet ou déclaré mort"]
    STOCK["Pièces de refonte détournées, sans tampon"] --> ATEL["Atelier de greffe des Souffleurs"]
    CORPS --> ATEL
    ATEL --> ADAPT["Adaptation : filetage, tension, huile, module"]
    ADAPT --> RUELLE["Chimères de ruelle"]
    ADAPT --> DOUBLE["Ouvrés doubles"]
    ADAPT --> DEMI["Demi-corps"]
    ADAPT --> GEANT["Géants couchés"]
    ADAPT --> CHOEUR["Chœur des têtes"]
    PIQ["Collier de prise sur la Veine, 10 bar"] --> RUELLE
    PIQ --> GEANT
    HOTE["Livret d'un hôte en règle"] --> DOUBLE
    RUELLE --> SERV["Services payés en charbon, en tours, en abri"]
    DOUBLE --> SERV
    DEMI --> SERV
    CHOEUR --> SERV
```

## Ce qu'un Souffleur vérifie avant de boulonner

La Loi du Tampon (84, local) punit de refonte toute greffe sans poinçon. Le montage clandestin a donc deux contraintes : marcher, et passer devant un Huissier.

| Question | Série III (an 52) | Série VII (an 81) | Ce qu'on monte |
|---|---|---|---|
| Perçage | crans de 2,25 (local), pas de 22,5 | pas de 30, métrique (local) | plaque à deux peignes, vis communes tous les 90 |
| Filetage | profil 55° (K-M05), diamètres en crans | profil 55°, diamètres métriques | raccord bâtard en laiton, deux filets |
| Électricité | 12 V, retour par le châssis | 24 V à deux fils (K-E10) | prise au dixième élément, inverseur |
| Force | chaînes, câbles, sans huile | huile à 80 bar (K-H01) | moteur à dents et arbre carré |
| Denture | modules de K-M01 | modules de K-M01 | deux roues sur un arbre, jamais deux modules en prise |

Les procédés viennent de la [couture du 0417](../../automate/couture-des-deux-moities/README.md), qui est le même problème résolu une fois par un assembleur de la compagnie, avec un plomb.

## Interfaces

| Sens | Ce qui passe | Vers ou depuis |
|---|---|---|
| Entrée | Membres saisis, corps froids, têtes à effacer | [Procédure de refonte](../../societe/fonderie/procedure-de-refonte.md), [trieuse de membres](../machines-de-la-coulee/trieuse-de-membres.md) |
| Entrée | Vapeur piquée et vapeur légale d'un hôte | [Veines](../../energie/reseau-vapeur/veines-et-capillaires.md), [poste](../../energie/poste-de-recharge/rituel-des-quatre-minutes.md) |
| Entrée | Atelier, outils, gestes de montage | [Atelier clandestin](../../ville/interieurs/atelier-clandestin-des-souffleurs.md), [greffeuse](../../societe/personnages/la-greffeuse.md) |
| Sortie | Anomalies de consommation et de poids | [Surveillance mécanique](../../societe/lois-et-propagande/surveillance-mecanique.md), [Huissier](../ordre-et-police/huissier-de-chaleur.md) |
| Sortie | Rigoles déglacées, comptes, guet, témoignages | [Étage de Cendre](../../ville/strates/etage-de-cendre.md), [Galeries](../../ville/strates/galeries.md) |
| Voisinage | Colosses effondrés, portes descellées | [Colosses](../colosses-de-chantier/README.md), [portes](../fixes/portes-et-concierges.md) |

## Assemblages P3

| Code | Groupe | Idée de forme | Ce qui les a faits | Fiche |
|---|---|---|---|---|
| BES-CHI-RUELLE | Chimères de ruelle, « les Caniveaux » | deux jambes inégales de 120 mm, droites dans la rigole | ordre des 40 jours | [chimeres-de-ruelle.md](chimeres-de-ruelle.md) |
| BES-CHI-DOUBLE | Ouvrés doubles, « les Hottes » | un passager éveillé porté dos à dos | un livret pour deux | [ouvres-doubles.md](ouvres-doubles.md) |
| BES-CHI-DEMI | Demi-corps, « les Posés » | un tronc sur galets qui loue des jambes | saisie pour arriéré | [demi-corps.md](demi-corps.md) |
| BES-CHI-GEANT | Géants déchus, « les Couchés » | un colosse à terre dont l'esprit est chauffé par ses dormeurs | effacement simulé | [geants-dechus.md](geants-dechus.md) |
| BES-CHI-CHOEUR | Chœur des têtes | vingt-quatre têtes en nacelles sur une grande roue | têtes sorties de la refonte | [le-choeur-des-tetes.md](le-choeur-des-tetes.md) |

## Ce que l'on voit et entend
- **Silhouettes** : une démarche de biais au bord d'une rue, un porteur dont le bât tourne la tête, un tronc à hauteur de guichet, une façade qui était une grue, une roue lente de visages tous penchés du même angle.
- **Matières** : tôles émaillées recoupées, où restent des morceaux de tarifs ; laiton clair neuf sur fer noir ; plombs refaits au grain trop lisse.
- **Sons** : le raclement d'un ciseau dans la glace, le cliquet d'une clé qu'on donne à un voisin, quatre coups longs et deux brefs sur une conduite (le rythme de Noële des Galeries, local), l'échappement d'une roue au fond d'une galerie.
- **Cadrage** : à hauteur de leurs yeux. Un Caniveau se filme depuis le trottoir, un Posé depuis le guichet, une tête depuis la manivelle. Personne n'est montré d'en haut comme une curiosité de foire ; on voit d'abord ce qu'il fait, puis comment il est monté.

## Règles et constantes appliquées
R-B01, R-B02, R-B03, R-B05, R-B07, R-B08, R-M01 à R-M10, R-S01, R-S02, R-S03, R-F02, R-F04, R-A22, R-D04, R-V03.

K-A02 à K-A09, K-B02, K-B08, K-C01, K-C02, K-C07, K-E01 à K-E14, K-G02, K-H01, K-M01 à K-M07, K-N06, K-T01 à K-T04, K-V04.
