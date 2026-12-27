# Écosystème mécanique : règles jouables

Règles, prix et témoins communs : [README](../README.md).

La chaîne : une fuite laisse sortir vapeur et sel. La [mousse](../../../docs/bestiaire/flore-mecanique/mousses-de-condensation.md) garde le sel, la goutteuse prend la goutte, la phalène à chaleur prend l'air tiède. Les rats mangent la limaille, la pince-nez vide les rats, le [moule-nid](../../../docs/bestiaire/menuaille/chaine-alimentaire.md) refond les prises. Au canal, le filtreur retire l'huile. Le trop-plein de vapeur sort par l'arbre à soupapes et finit sur la facture.

## 1. Ce qui se passe sans le joueur

**Fuites.** Cinq colliers fuient au départ. Chacun a un état (ouvert, serré, éclaté) et une épaisseur de croûte. Ouvert, il gagne 0,44 mm par jour. La mousse grossit sous le tube. Veine fermée : le jet s'éteint, la goutte gèle, la goutteuse s'arrête.

**Rats et nids.** Chaque rue a une réserve de limaille entre 0 et 1 : elle monte aux heures d'atelier, chaque rat la baisse. Un nid ajoute un rat toutes les six heures (local) si sa rue a de la limaille et si la bride est chaude. Une pince-nez en vide un par nuit. Le quartier garde de quatre à quatorze rats. Nid froid : le « clonk » cesse, la poudre brille au pied des murs.

**Jour.**

| Heure | Visible |
|---|---|
| 5 h | purges ; les phalènes lâchent les murs, trois secondes sans bruit de bêtes |
| 5 h 45 | relève : un arbre à soupapes sur deux lève |
| 6 h | un ramasseur décroche les phalènes à la perche |
| 18 h | lâcher : vingt-quatre phalènes remontent la chaussée vers la fuite la plus forte |
| 22 h | une levée toutes les vingt-cinq minutes ; les filtreurs s'alignent au quai, braises allumées |

**Purge.** Pendant une coupure, la chaleur manque : les vingt-quatre phalènes se serrent sur la dernière rue ouverte, et des dormeurs les suivent. À la réouverture, un joint du lierre a une chance sur quatre d'éclater (local).

## 2. Ce que fait le joueur

| Geste | Effet | Compte |
|---|---|---|
| Serrer un collier du lierre, 20 s | jet coupé ; phalènes et goutteuse partent dans l'heure | 0 th ; le dormeur d'en dessous perd sa place |
| Signaler la fuite au guichet | un contrôleur vient jauger, un réparateur ajoute un tube au lierre | 0,2 th inscrit au livret ; jusqu'à trois heures de file, soit 1 th de vapeur |
| Gratter la croûte | plaques au sol, brique nue, un seau de sel | 0,2 th le seau, en jetons ; 600 th si le geste est vu |
| Se tenir sous un jet | le corps remonte en température, le givre fond | 0 th ; les phalènes posées sur lui le montrent à l'Huissier |
| Ouvrir le tiroir d'un nid | 1 kg de laiton trié ; aucun rat neuf pendant un jour | 2 th en jetons à la presse du quai ; 3 th d'amende si vu |
| Remonter un rat arrêté | il repart et mène à son nid | vingt-cinq tours pris sur son ressort |
| Vider un nichoir | dix boulettes de noir ; les phalènes de suie reviennent au soir | 0,2 th en jetons, dus au locataire |
| Casser un chapeau de cendre | la colonne s'ouvre et chauffe une heure, puis s'éteint | 0 th ; un dormeur perd son mur tiède |
| Lester une boule d'arbre | la levée suivante manque, 4 th gardés dans le réseau | à la troisième, un joint de la rue éclate |
| Donner une caisse à la scolopendre | un tronçon de l'Artère est rhabillé de laine, la perte de ligne baisse d'un chiffre au poste de vannes | 2 th, prix d'un échange |

La croûte vaut 60 th par millimètre, partagés entre les cinq abonnés du nœud (local) : 12 th chacun. Signaler inscrit 0,2 th au joueur. Un voisin lui demande donc de se taire. Une fuite serrée garde sa croûte : la facture reste possible.

## 3. Ce qui change dans la rue

1. Un mur réparé porte un tube clair de plus ; un mur coupé montre un bras mort et du givre.
2. L'amas de phalènes désigne une fuite à quarante mètres. Le Vannier s'y rend dans les deux heures ; il signale sans attendre le joueur.
3. Une rue sans rats se couvre de limaille, une rue sans chasseuse en a dix devant le même bout d'arbre.
4. Le cadran de l'arbre avance d'un cran par therme. Plaque au pied : « 1 LEVÉE : 4 TH. PAYÉE LE 3. »
5. Derrière un banc de filtreurs, l'eau redevient noire ; le film irisé revient en dix minutes (local).

## 4. Réactions

- Rat : fuit à 2,2 m, comme aujourd'hui. Goutteuse : s'arrête à 1 m, ne fuit jamais. Pince-nez : quitte l'affût si le joueur l'éclaire.
- Phalène : va vers la fuite, sinon vers la cuve la plus chaude à huit mètres, donc souvent le joueur après une injection.
- Filtreur : penche quand il force. Un coup de sifflet signale l'huile, trois le feu. Rallumer un filtreur éteint coûte un seau, 1,5 th ; son banc salue ensuite le joueur au volet.

## 5. Données nécessaires

- `jeu/donnees/ecosysteme.json` : fuites (id, rue, position, état, mm de croûte, tuyau : lierre, Veine ou Artère), nids (rue, bride, tiroir), bancs, arbres (cran, lest), réserve de limaille des six rues.
- `jeu/src/ecosysteme/ecosysteme.module.ts`, ordre 45, 1 ms par image : populations calculées une fois par seconde. Lit `vie.horloge`, `vie.reseau.rues[i].vanneOuverte` et `capillaire` ; publie `fuite_vapeur` ; écoute `purges`, `sirene`, `vanne_fermee`, `vanne_ouverte`.
- Gestes par `interactions.ajouter`, jets par `particules.bouffee`, comptes par `corps.payer`, `corps.gagner` (livret) et `corps.crediter` (jetons).
- À ouvrir ailleurs : le nombre de rats de `foule-menuaille.ts` doit devenir réglable, et `vie` doit offrir une écriture au livret de tous les abonnés d'une rue.
- Sauvegarde : état et millimètres des fuites, tiroirs, crans, rats par rue.
