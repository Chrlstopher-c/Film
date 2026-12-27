# BES-NOB Noblesse de la Verrière

Sous-système du [Bestiaire](../README.md). Il peuple la strate haute, de 120 à 180 m (K-V02) : [la Verrière](../../ville/strates/verriere.md), 3 km de visibilité (K-V05), air propre, sans suie.

## 1. Rôle
La noblesse détient les parts de la Fonderie, décide des tarifs et se fait admirer en ne faisant rien de ses membres. Ses corps de porcelaine, d'émail, de verre et d'or ne produisent aucune force : ils vivent d'un ressort que d'autres remontent. Elle est fragile au point de craindre un courant d'air, et puissante au point qu'une tuile de son dos fixe le prix de l'injection pour 1,4 million d'Ouvrés (K-V01).

**La règle d'or de la strate : aucun feu dans un corps noble.** Pas d'accumulateur, donc pas de suie, pas d'échappement, pas de bruit. La chaleur vient du dehors : des radiateurs de la Capillaire à 4 bar (K-N06) et du ventre des serviteurs. La Verrière est tenue à 22 °C (local).

## 2. Schéma de fonctionnement
```mermaid
flowchart LR
    VEINE["Capillaire 4 bar et radiateurs"] --> SALON["Salon à 22 °C"]
    POSTE["Postes des étages bas"] --> SERV["Serviteurs silencieux"]
    SERV -->|"clé carrée, travail"| BARIL["Barillets des nobles"]
    SERV -->|"ventre d'eau chaude"| SALON
    RES["Réseau 110 V"] --> ACCUS["Petites batteries de nuit"]
    ACCUS --> FIN["Yeux, cou, doigts"]
    BARIL --> ACT["Actionnaires de porcelaine"]
    BARIL --> DAME["Dames-pendules"]
    BARIL --> AUTO["Automates de salon"]
    BARIL --> CRIST["Enfants de cristal"]
    ACT -->|"pesée des parts"| TARIF["Tarifs de la vapeur"]
    DAME -->|"échéances"| HUIS["Huissiers de chaleur"]
    AUTO -->|"musique qui couvre les voix"| ACT
    CRIST -->|"héritage des parts"| ACT
```

## 3. Interfaces
| Sens | Ce qui circule | Vers ou depuis |
|---|---|---|
| Entrée | Chaleur de strate, sans vapeur vive dans les corps (R-M05) | [Veines et capillaires](../../energie/reseau-vapeur/veines-et-capillaires.md) |
| Entrée | Courant continu 110 V (K-N07) pour les petites batteries | [Câbles et tableaux](../../energie/reseau-electrique/cables-et-tableaux.md) |
| Entrée | Travail de remontage, payé au livret du serviteur (K-A03) | [Livret et dette](../../societe/economie/livret-et-calcul-de-la-dette.md) |
| Entrée | Corps commandés à la coulée | [Matrice de coulée](../machines-de-la-coulee/matrice-de-coulee.md), [graveuse](../machines-de-la-coulee/graveuse-de-cames.md) |
| Entrée | Porcelaine, émail, verre, or | [Émaux, porcelaine et verre](../../image-et-son/materiaux/emaux-porcelaine-et-verre.md) |
| Sortie | Tarifs votés, dividendes en thermes (K-A01) | [La Fonderie](../../societe/fonderie/hierarchie-et-services.md), [Actionnaires](../../societe/factions/actionnaires.md) |
| Sortie | Échéances sonnées | [Huissier de chaleur](../ordre-et-police/huissier-de-chaleur.md) |
| Sortie | Corps fêlés | [Procédure de refonte](../../societe/fonderie/procedure-de-refonte.md) |
| Voisinage | Portes qui filtrent, jardins mécaniques | [Portes et concierges](../fixes/portes-et-concierges.md), [jardins de la Verrière](../flore-mecanique/jardins-de-la-verriere.md) |
| Figure du film | Un actionnaire particulier | [L'Actionnaire de porcelaine](../../societe/personnages/l-actionnaire-de-porcelaine.md) |

## 4. Assemblages (P3)
| Code | Espèce | Effectif à Hautfourneau (local) | Idée de forme | Fiche |
|---|---|---|---|---|
| BES-NOB-ACT | Actionnaires de porcelaine | 600 | Chaque part est une tuile vissée sur le corps | [actionnaires-de-porcelaine.md](actionnaires-de-porcelaine.md) |
| BES-NOB-DAME | Dames-pendules | 84 | Le corps est l'horloge ; l'esprit bat à la seconde | [dames-pendules.md](dames-pendules.md) |
| BES-NOB-AUTO | Automates de salon | 1 200 | Un répertoire unique, des mains qui n'obéissent pas | [automates-de-salon.md](automates-de-salon.md) |
| BES-NOB-CRIST | Enfants de cristal | 200 | Transparents pour prouver qu'ils n'ont aucune greffe | [enfants-de-cristal.md](enfants-de-cristal.md) |
| BES-NOB-SERV | Serviteurs silencieux | 9 000 | Endettés dont le ventre d'eau chaude avale leur propre bruit | [serviteurs-silencieux.md](serviteurs-silencieux.md) |

Actionnaires et enfants de cristal comptent parmi les affranchis (2 % de la population, K-A02) ; les automates, le plus souvent, et les serviteurs sont endettés.

**Silhouettes** (R-B04 : un plan large n'en répète pas plus de trois identiques) :

| Espèce | Trait en ombre |
|---|---|
| Actionnaire | Cloche à écailles sur un trône roulant, traîne de plaques |
| Dame-pendule | Haute flûte de porcelaine dans une cloche de verre où balance un disque |
| Automate de salon | Buste sur coffre à manivelle, bras figés en plein geste |
| Enfant de cristal | Petit corps clair où tournent des roues dorées |
| Serviteur | Gros ventre rond, dos voûté, un bras qui finit en bouquet de clés |

## 5. Ce que l'on voit et entend
Le silence est le premier effet : après les purges et les pelles des étages bas, la Verrière n'a que des tics, des frottements d'émail et le tintement d'une tasse à huile posée. La palette est celle de l'émail `#D9D2BF` et de l'or sous la lumière froide des grandes vitres ; l'ambre (R-V02) ne vient que des foyers cachés et des lampes. Le givre dessine les vitres extérieures, à −9 °C de moyenne (K-V04).

Plan large : au premier plan, un serviteur tourne une clé dans le dos d'une dame ; au plan médian, trois actionnaires sur leurs rails et un automate qui joue la même mesure ; au fond, les sept cheminées (K-V03) derrière les vitres. Au moins douze mouvements (R-D03) : balanciers, clés, rails, diaphragmes, aiguilles, roues d'enfants.

## 6. Règles et constantes appliquées
**Convention de calcul commune (local).** Un ressort d'acier au creuset rend 170 J par kg utiles, sur une fenêtre de tours (cohérent avec [barillet et remontage](../../automate/regulateur/barillet-et-remontage.md) : 134 J pour 0,80 kg). Les nobles ne marchent que sur quelques centaines de mètres par remontée. Le serviteur dépense 17,2 fois le travail rendu en énergie de cuve, comme tout gabarit (K-E01 à K-E04) ; la remontée d'un noble coûte donc moins de 0,02 th de vapeur. Ce que la noblesse consomme n'est pas la vapeur, c'est le temps de celui qui tourne la clé.

**Fragilité.** La porcelaine se dilate de 4,5 × 10⁻⁶ par kelvin, le laiton de 19 × 10⁻⁶ (local). Une armature qui se refroidit de 40 K autour d'une coque de 400 mm crée un écart de 0,23 mm ; les jeux de montage sont de 0,2 mm. C'est ainsi que les porcelaines se sont fendues au dix-neuvième jour de la [Grève des Chauffes](../../histoire/annees-81-a-94.md).

**Le ciel fermé.** Le Mortier tire à 150 fois la pesanteur (K-X04) : aucun corps noble n'y survivrait.

Constantes : K-A01, K-A02, K-A03, K-A04, K-A07, K-A08, K-B01, K-B02, K-E01 à K-E04, K-E08, K-E10, K-G02, K-M01 à K-M07, K-N06, K-N07, K-V01 à K-V05, K-X04.

Règles : R-M01, R-M02, R-M03, R-M04, R-M06, R-M07, R-M08, R-M09, R-M10, R-B01 à R-B08, R-D01 à R-D06, R-S02 à R-S05, R-V01 à R-V04.
