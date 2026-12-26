# BES-MEN-CHAIN Chaîne alimentaire de la menuaille

## 1. Nom, famille, code
L'écosystème entier de la menuaille (K-B01), code `BES-MEN-CHAIN`. Aucune bouche ne mange au sens propre : on se nourrit de **mouvement** (le remontage) et on se bâtit de **métal** (les pièces). Les deux flux ne passent pas par les mêmes mains.

## 2. Métier, et pourquoi cette forme (R-B03)
Un réseau qui ramasse ce que 1,4 million d'Ouvrés (K-V01) perdent en usure. Sa forme est un anneau : usure, récolte, moule-nid, vente, et retour du métal au marché qui le revendra à ceux qui l'ont perdu.

## 3. Silhouette
Au plan large : des traînées dorées au sol qui convergent vers une bride d'artère, des croix tournantes sur les grilles, des festons de cuivre sur les tuyaux et, au point où tout converge, une boîte de tôle qui claque lentement.

```mermaid
flowchart TB
    U["Usure : 700 kg par jour"] --> L["Limaille au sol : 3 t par jour"]
    A["Chutes d'atelier : 2,3 t par jour"] --> L
    L -->|"70 %"| B["Balayeurs de la Fonderie"]
    L -->|"15 %"| R["Rats et menuaille"]
    L -->|"15 %"| T["Caniveaux et Traînée"]
    R --> N["Moules-nids"]
    N -->|"neufs"| R
    N -->|"laiton trié"| V["Nicheurs, marché noir"]
    PN["Pince-nez"] -->|"prend le remontage"| R
    V -->|"ressorts volés"| N
```

## 4. Fiche chiffrée (flux et stocks, chiffres locaux)
| Grandeur | Valeur |
|---|---|
| Usure des corps | 0,5 g par Ouvré et par jour, soit 700 kg |
| Chutes d'atelier non récupérées par les services | 2,3 t par jour |
| Part de la menuaille sauvage | 15 %, environ 450 kg par jour |
| Population de rats | 200 000, soit 84 t de métal sur pattes |
| Autres | 600 000 scarabées, 1 million de phalènes, 20 000 araignées, 500 000 puces |
| Rats neufs nécessaires | 667 par jour pour 300 jours de vie, soit 280 kg |
| Récolte des rats | 2 g par rat et par jour, 400 kg |

**Le métal boucle.** Les carcasses rendent 60 % des pièces (local) : il manque 112 kg de neuf, tirés des chutes, et 267 lames par jour, achetées ou volées. Des 400 kg récoltés restent environ 290 kg de laiton à vendre. À 2 th le kilo, les nicheurs encaissent **580 th par jour**, de quoi louer 290 alcôves (K-A09) : répartis sur 300 nids, 1,9 th chacun, à peine plus que le trou quotidien d'un endetté (K-A07).

**Le mouvement boucle moins.** Un rat fait une quarantaine de pleins par jour à 28,8 J : 200 000 rats prélèvent **64 kWh par jour**, soit 2,7 kW en moyenne, contre 86 MW aux [postes](../../energie/poste-de-recharge/ratelier-a-batteries.md) (K-P07), environ un trente-millième. La guerre que la Fonderie leur fait coûte davantage que ce qu'ils prennent. Elle la fait quand même : le métal porte son poinçon (R-S02).

**Le ressort est le goulot.** Un nid sait emboutir et étamer, pas tremper une lame. Toute la population est limitée par le nombre de ressorts en circulation : la menuaille meurt, on récupère sa lame, elle repart dans une autre. Le ressort est la monnaie de cette faune.

## 5. Anatomie de l'écosystème

### BES-MEN-CHAIN-01 Moule-nid
- **Matière et cotes** : boîte de tôle rivée 400 × 300 × 250, plaquée contre une bride nue d'[artère](../../energie/reseau-vapeur/arteres.md) (surface vers 190 °C, local ; vapeur à 201 °C, K-N06). À l'intérieur : quatre poinçons d'emboutissage, un plateau d'étamage, un arbre de sortie, un tambour à cames de montage.
- **Fonction** : elle reçoit la récolte contre un tour d'arbre, emboutit les coques dans les chutes, soude à l'étain-plomb, qui fond à 183 °C, sous la chaleur de la bride.
- **Mouvement** : le tambour avance d'un cran par pièce ; un moteur à ressort, remonté par le battement d'une soupape voisine, ou par le nicheur avec sa clé.
- **Son** : « clonk » lent des poinçons, grésillement du flux.
- **Usure** : tôle noircie, coulures d'étain, cames creusées.
- **Défaillance** : came de montage usée : les neufs sortent faux, une patte trop courte, un nez décalé. Les faux qui marchent reviennent livrer et sont démontés moins souvent ; **le nid dérive** sans que personne ne décide rien. Deux quartiers n'ont pas les mêmes rats.

### BES-MEN-CHAIN-02 Pince-nez, prédateur
- **Matière et cotes** : menuaille de 12 cm et 300 g, deux mâchoires d'acier et un carré mâle de 5 mm, barillet à 240 J par kilo comme les autres.
- **Fonction** : elle saisit un rat à l'arrêt par le nez, enfonce du menton le poussoir de son cliquet et laisse la lame du rat se détendre dans son propre carré. Un pignon de 12 sur une roue de 36 (module 0,5, entraxe 12 mm) triple le couple à l'entrée de son barillet : elle se remonte même sur un rat presque vide, et 25 tours volés font 8 tours chez elle.
- **Mouvement** : embuscade sous un arbre fréquenté, morsure, 8 s de succion, relâche.
- **Son** : « couic » du carré qui s'engage.
- **Usure** : mâchoires ébréchées.
- **Défaillance** : cliquet du rat rouillé : elle reste accrochée et se fait traîner jusqu'à l'arrêt des deux.

### BES-MEN-CHAIN-03 Nicheur et sa balance
- **Matière et cotes** : balance à fléau de laiton, portée 2 kg, sensibilité 1 g ; tablier de toile goudronnée, clé carrée.
- **Fonction** : un Ouvré endetté, ni propriétaire ni voleur à ses yeux, pose les nids, les graisse, vide le bac à laiton, vend aux [Souffleurs](../../societe/factions/souffleurs.md) et au [marché noir](../../societe/economie/marche-noir.md). Environ 300 nids tournent en ville (local).
- **Mouvement et son** : visite de nuit, tinte le fléau.
- **Risque** : la refonte pour détention de métal poinçonné.
- **Usure** : ses pinces sont étamées à force de brasures.

### BES-MEN-CHAIN-04 Leurre et piège de la Fonderie
- **Matière et cotes** : faux bout d'arbre Ø 8 tournant sous un capot à trappe, mené par la Veine d'un atelier.
- **Fonction** : le rat s'y colle, la trappe tombe au bout de 6 s, avant le plein.
- **Son** : claquement de tôle.
- **Usure** : capot bosselé de coups de nez.
- **Défaillance** : les scarabées riveurs rivent la trappe parce qu'elle bat : un piège sur quatre reste ouvert (local). Aucun nicheur n'a eu besoin de le leur apprendre.

### BES-MEN-CHAIN-05 Boulette de noir et bobine
- **Matière et cotes** : deux produits de transit : boulette de suie tassée Ø 8, bobine de fil recuit de 100 m et 28 g.
- **Fonction** : les [phalènes](./phalenes-de-suie.md) livrent le noir, les [araignées](./araignees-tireuses-de-fil.md) livrent le fil aux brides ; le nicheur les prend au passage.
- **Mouvement** : portées dans la trémie d'un rat, qui ne fait pas la différence avec de la limaille et roule avec sa charge.
- **Son** : ferraillement étouffé.
- **Usure** : noir sur les doigts du nicheur, vert-de-gris sur les bobines mouillées.
- **Défaillance** : boulette oubliée contre la bride : la suie couve et le nid fume, ce qui le trahit.

### BES-MEN-CHAIN-06 Carcasse
- **Matière et cotes** : tout engin à l'arrêt, de 5 g à 420 g.
- **Fonction** : réserve de pièces. Un rat la pousse vers le nid si elle est dorée ; les balayeurs de la Fonderie (NAT-BAS-05) l'emportent le matin ; des [petites coulées](../gabarits/petites-coulees.md) en tirent les ressorts.
- **Mouvement** : traînée, puis désossée en quatre vis (R-M08).
- **Usure** : rouille dès que l'huile a séché.

## 6. Expression (R-B05)
L'ensemble s'exprime par la **densité** des traînées, la **note générale** (ailettes, cloches, sifflets) et la **direction** des files.
- **Peur** : purge massive d'un Vannier : tous lâchent leurs brides, silence de trois secondes.
- **Joie** : un arbre neuf sans capuchon ; file qui serpente sur dix mètres.
- **Fatigue** : saison froide : les grilles se vident, les files se figent à mi-parcours, et la ville retrouve sa crasse.

## 7. Comportement, langage, vie sociale
Qui mange qui : le **rat** ramasse le métal ; la **Pince-nez** prend le mouvement du rat ; le **scarabée** glane têtes et chutes sous les Bras ; la **phalène** vide les verres de leur suie et vit du souffle des grilles ; l'**araignée** boit les fuites ; la **puce** vit du mouvement d'un Ouvré et lui prend du laiton, seule espèce qui atteint les conscients. Le nid est l'unique point où tous les flux se touchent. Les Bras tolèrent les rats pour la limaille de leurs tables, les Souffleurs élèvent les araignées, les Vanniers chassent les nids à la chaleur.

**Reproduction.** Aucune menuaille n'en engendre une autre : un nid assemble, un nicheur choisit, la came de montage s'use. Sélection sans intention (R-D04) : les rats qui reviennent le plus souvent sont les mieux copiés.

## 8. Trois individus
- **Vieux-Trébuchet**, nicheur des Galeries. Pèse tout sur le même fléau depuis la guerre de Fonte, et rend au poids les lames aux rats qu'il aurait pu garder, parce qu'un nid sans rats ne livre rien.
- **La Mère-Clonk**, nid de la bride 12. Son tambour usé produit des rats à queue double ; les Pince-nez les ratent, car elles ne savent saisir que le nez, et le quartier en est plein.
- **Gueule-Noire**, Pince-nez des Presses. Mâchoire ébréchée, elle garde toujours un rat attelé à son carré et le traîne avec elle comme une réserve de remontage.

## 9. Pannes et mort
La chaîne casse aux coupures : un quartier privé de vapeur voit ses brides refroidir, ses nids s'arrêter et ses rats mourir sans relève ; la limaille s'accumule, les paliers des Bras grippent, et la Colonie paie la panne avec son vote. Une purge générale, à la saison des Purges (K-V01), balaie les grilles et les phalènes ensemble. Les nids sont détruits à coups de masse, puis réapparaissent à la bride suivante.

## 10. Pour la 3D
Générateurs : traînées de rats par courbes, nids à pièces modulaires, variantes de dérive (une patte, un nez, une queue) tirées au hasard par quartier. Cycles : clonk du poinçon, morsure de Pince-nez, pesée. Plan idéal : travelling qui suit un grain de laiton : tombé d'un palier, brossé par un rat, roulé jusqu'au nid, embouti en coque, ressorti sur quatre galets. Douze mouvements au plan large (R-D03).
