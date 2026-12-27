# VIL-RUE-FOU : Foules et comportements

Sous-système : [vie de rue](README.md). Constantes : K-B01, K-B02, K-B04, K-B08, K-C07, K-E08, K-E09, K-P02, K-P06, K-T03, K-V05. Règles : R-B04, R-B05, R-D02, R-D03, R-D05, R-A22, R-A25.

## Fonction

Faire marcher ensemble des corps de 2 cm et de 90 m sans que la rue ressemble à une boucle. La fiche fixe les allures, les priorités, les arrêts et les niveaux de détail, pour le film et pour le jeu.

## Principe et calcul

Marcher coûte peu : environ 0,012 m g v (local), soit 19 W pour un gabarit de 145 kg à 1,1 m/s. Attendre debout dehors coûte 173 W à la cuve par −9 °C (K-E08). La foule se comporte donc en conséquence : on avance, on s'abrite contre un mur tiède, on se serre dans les files et on ne flâne pas. Seuls les affranchis s'arrêtent sans raison.

**Débit d'une rue.** Largeur 6 m, densité 0,8 corps par m² (relève), 0,8 m/s : 0,8 × 0,8 × 6 = **3,8 corps par seconde**, 230 par minute. Hors relève, 0,2 par m². Un plan large de 30 × 8 m à 0,5 par m² tient 120 agents.

**La brume.** À l'[Étage de Cendre](../strates/etage-de-cendre.md), la vue tombe à 40 m en Purge (K-V05). Un coursier à 4 m/s a 10 s entre le moment où il voit et celui où il touche, et 5,4 m de freinage sur le givre ([coursiers](../../bestiaire/gabarits/coursiers.md)). Il sonne donc sa trompe, et la foule réagit au son avant l'image.

## Allures

Vitesses tirées des fiches liées ; rayons, priorités et seuil de froid locaux.

| Agent | Vitesse (m/s) | Rayon (m) | Priorité |
|---|---|---|---|
| [Colosse](../../bestiaire/colosses-de-chantier/grue-marcheuse.md) (K-B08) | 0,013 | 25 | 1, on ne le contourne pas, on change de rue |
| [Tramway](../../bestiaire/rouleurs/tramways.md) (K-B04) | 4 | largeur de la voie | 2 |
| [Coursier](../../bestiaire/gabarits/coursiers.md) | 4 à 6 | 0,5 | 3 |
| [Porteur](../../bestiaire/gabarits/porteurs.md) chargé | 0,7 | 1,0 | 4, il ne peut pas dévier |
| Gabarit courant (K-B02) | 1,1 | 0,4 | 5 |
| Gabarit froid (manomètre sous 6 bar) | 0,6 | 0,4 | 5 |
| [Menuaille](../../bestiaire/menuaille/rats-de-laiton.md) (K-B01) | 0,6 | 0,1 | aucune, elle évite tout |

La priorité suit la masse et la charge : celui qui ne peut pas freiner passe. Un tramway de 28 t à 4 m/s, freiné à 1 m/s², s'arrête en 12 m, came comprise ([rues](../transports/rues-et-regles-de-circulation.md)).

## Comportements

### VIL-RUE-FOU-01 La file du poste
Un agent dont le manomètre (K-C07) passe sous 6 bar ou dont la batterie faiblit vise le poste le plus proche. La file est à un de front, dos tourné à la Lame ; elle avance d'un cran toutes les 4 minutes (K-P02) et compte en moyenne 9 actifs par poste (K-P06), davantage à 5 h 15. Cycle : accrocher le jeton, avancer, offrir le dos. On laisse un corps froid remonter de deux places, sans un mot.

### VIL-RUE-FOU-02 Le flot de relève
De 5 h 15 à 6 h 30 et de 17 h 15 à 18 h 30, six vagues par quart. Deux courants qui se croisent se rangent d'eux-mêmes en couloirs le long des deux murs, le plus chargé du côté le plus tiède. On voit des sacs de condensat et des outils à l'épaule. Les couronnes fument en bouffées égales (K-T03).

### VIL-RUE-FOU-03 La grappe tiède
Autour d'une bouche à purge, d'une fontaine ou d'un brasero, des agents immobiles se serrent en demi-cercle, dos vers le vent. Huit corps perdent environ 1,4 kW et la purge en rend près de 2,9 ([strates](../strates/etage-de-cendre.md)). La grappe se resserre à chaque coup de flotteur, toutes les quatre minutes, et s'écarte entre deux.

### VIL-RUE-FOU-04 L'ouverture sur le coursier
La trompe sonne à 15 m ; les agents devant s'écartent d'un demi-pas du même côté, sans tourner la tête, puis referment. Un porteur ne bouge pas : la trompe change de ton et le coursier passe au large.

### VIL-RUE-FOU-05 L'arrêt au peloton
Quand un [peloton](../../bestiaire/ordre-et-police/peloton-de-surveillance.md) barre la rue, on s'immobilise, poitrine tournée vers lui pour montrer la plaque et le manomètre. Personne ne fuit. Les couronnes montent. Les petits métiers replient leur établi sans se presser, ceux qui ont un boulon dans la main ferment la pince.

### VIL-RUE-FOU-06 L'annonce qui fige
Un [crieur](../../bestiaire/fixes/orgues-et-crieurs.md) lit un arrêt : tous les agents à portée de voix marquent un temps de 1,5 s, soufflets gonflés, puis les têtes pivotent vers le pavillon. La menuaille, qui ne comprend rien, continue : c'est ce qui donne du mouvement au plan figé.

### VIL-RUE-FOU-07 Le couloir du colosse
Vingt minutes avant le passage (local), les Vanniers frappent trois coups. Les étals se replient, les agents passent dans les rues latérales, les dalles [portantes](../strates/etage-de-cendre.md) restent nues. Les retardataires se collent aux piliers. Le sol vibre à chaque pose de sabot, toutes les 2 à 3 minutes.

### VIL-RUE-FOU-08 La rumeur de coups
Un coup sur conduite se propage de voisin en voisin ; chaque maillon entend, puis refrappe après un délai de réflexe de 0,4 s (local). La foule n'entend pas tout en même temps : on voit les têtes se tourner comme une vague qui remonte la rue, et la [rumeur](../../communications/rumeur-et-chocs-de-poutre.md) arrive en retard au bout.

## Composition d'un plan large

| Couche | Contenu |
|---|---|
| Premier plan | 2 à 4 corps coupés par le cadre, dont un arrêté (tour de clé, outil) |
| Plan médian | la file, un porteur, un étal, un coursier qui traverse |
| Fond | lampes et silhouettes floues, une façade avec [Fixes](../../bestiaire/fixes/README.md), un tramway |

Règle de tirage : 12 mouvements indépendants au moins (R-D03), 5 familles (R-B04), 20 % du cadre calme (R-D05).

## Chaque agent

Un agent porte cinq valeurs : destination, charge, raison d'être pressé, manomètre, canaux d'expression (3 au moins, R-B05). Il choisit son allure d'après elles. Sa voix ne se déclenche que s'il a quelque chose à dire.

## Montage d'une scène

Placer les Fixes et les étals, puis les files, puis le flot, puis la menuaille au sol et les volants au-dessus. Le décor mobile vient avant le figurant.

## Pannes visibles

Un agent sur 500 tombe en cours de plan (local) : genou bloqué, couronne en jet continu, chute en deux temps. Deux voisins s'arrêtent, un rachemineur est appelé. Le reste contourne. Sans cet incident la foule paraît neuve.

## Pour la 3D

- Niveaux : à moins de 15 m, squelette complet, expression, usure ; de 15 à 40 m, cycles instanciés à variantes (R-A22) ; de 40 à 90 m (K-V05), lampes et capots simplifiés, sans membres.
- Animations : marche, marche chargée, file, serrage, arrêt poitrine, chute ; chaque cycle décalé d'une phase propre à l'agent, sinon les corps marchent ensemble comme un peloton.
- Évitement : forces de voisinage à 3 pas de rayon, priorité du tableau, sans jamais se traverser.

## Un détail qui raconte

Dans une file, personne ne regarde celui qui dépasse. On regarde son manomètre : sous 4 bar, on se tait ; au-dessus, on lui dit son matricule à voix haute, et le Postier l'a entendu.
