# Atelier : référence des fonctions

Fichier généré par `docs/outils/reference_atelier.py`. Longueurs en cm, repère Blender : Z en haut, avant vers −Y. `Mx` est une matrice de repère (`repere(p, z)` ou `base3(o, x, z)`). `UX UY UZ` sont les axes unité, `V3` un vecteur.

## Formes (`base.py`)

- `demarrer(nom, genre='creature', mode=None, tol=None)` Vide la scène et prépare les matières. genre : creature, objet, menuaille, batiment, structure, vehicule, colosse
- `seg(r, n=None)` nombre de côtés d'un cercle de rayon r pour un écart de corde sous la tolérance
- `lies(o, mat=None)` 
- `maillage(nom, V, F, mat=None, uv=None, lisse=50.0)` V : (n,3), F : tableau (m,3|4) ou liste de faces ; uv : (n,2) en mètres, facultatif
- `repere(p, z, roulis=0.0)` matrice posée en p dont l'axe Z suit z
- `base3(o, x, z)` matrice posée en o : X suit x exactement, Z au plus près de z
- `cercle(x, y, r, n=None)` 
- `rectangle(w, h, r=0.0, x=0.0, y=0.0)` rectangle centré, coins arrondis de rayon r
- `capsule(L, r0, r1)` bielle plate : cercle r0 à l'origine, cercle r1 en x = L
- `arrondir(pts, b=0.05, s=None, ferme=False)` casse les angles d'une ligne brisée (profil de tour, contour) sur une longueur b
- `tour(nom, profil, Mx, mat, n=None, mod=None)` solide de révolution autour de Z local. profil : [(rayon, z)...] de la face à l'autre. mod(angle, k) déforme le rayon
- `barre(nom, a, b, r, mat, bv=0.04, n=None)` cylindre plein de a à b, arêtes cassées
- `plaque(nom, contours, ep, Mx, mat, biseau=0.05)` tôle découpée dans le plan XY local, épaisseur ep centrée. contours[0] = bord extérieur, les suivants = trous
- `boite(nom, centre, dims, mat, biseau=0.1, Mx=None, sans='')` pavé droit à arêtes cassées. centre et dims en cm, Mx facultatif multiplie à gauche. sans : faces à omettre parmi '-x+x-y+y-z+z'
- `lissage(P, n)` courbe de Catmull-Rom passant par P, n points répartis
- `coudes(P, r)` tracé de plombier : segments droits et coudes de rayon r (à préférer pour toute tuyauterie de bâtiment)
- `tuyau(nom, pts, r, mat, lisse=True, rayons=None, n=None, bouts=True)` tube le long de pts. lisse=True : courbe souple passant par les points ; False : suit exactement pts (voir coudes)
- `balayage(nom, pts, section, mat, haut=UZ, ferme=False)` profilé : section 2D [(côté, haut)...] fermée, balayée le long de pts (corniches, rails, gouttières, mains courantes)
- `bruit(P, s=0)` 
- `fbm(P, o=4, s=0)` 
- `lisse01(a, b, x)` 
- `normales(V, T)` 
- `surface(fn, nu, nv, passes=0)` surface fermée en u : fn(u, v) -> (n,3) avec u, v dans 0..1. Rend P, N, T. passes : lissages
- `points_iso(V, N, T, f, niv, pas)` 
- `tole(nom, P, N, T, f, mat, base=0.1, ep=0.35, r=0.2, riv=(0.5, 1.8, 0.16), graine=3, bosse=0.08, rmat='bronze')` tôle formée : garde la partie de la surface où f > 0 (f = distance au bord, en cm). Bord rabattu, bosses, rivets (retrait, pas, rayon)
- `rivets(P, N, r, mat='bronze', h=0.6, nom='Rivets')` têtes rondes posées en P selon N (une seule pièce)
- `rivets_ligne(a, b, n, pas, r, mat='bronze')` ligne de rivets de a à b sur une face de normale n, au pas K-M06
- `texte(txt, Mx, h, mat='encre', ep=0.02)` gravure courte sur une pièce (matricule). Les textes de rue passent par ancre('panneau', ...)

## Mécanique (`meca.py`)

- `vis(p, n, r=0.3, mat='acier', tete='carree', rondelle=True)` vis à tête carrée ou fendue, avec rondelle. r = demi-largeur de tête, en cm
- `couronne_vis(Mx, R0, n, r, z=0.0, mat='acier', tete='carree', a0=0.0)` n vis en cercle de rayon R0 sur une bride de repère Mx
- `graisseur(p, n, r=0.45)` 
- `roue(nom, m, z, ep, Mx, mat, tours=0.0, parent=None, **k)` roue dentée à développante. m : module en cm, z : dents (12 au moins), tours : vitesse en tours/s (signe = sens autour de Z). k : trou, bras (nombre), moyeu, jante. Inscrite au registre : le contrôle vérifie module, entraxe et sens avec ses voisines
- `engrener(Mx, m, z1, z2, angle, phase=0.0)` repère d'une roue de z2 dents en prise avec celle de repère Mx (z1 dents, calée à phase), centre placé à l'angle donné. Rend (repère, phase)
- `train(nom, Mx, etages, tours, mats=('laiton', 'laiton_mat', 'cuivre'), ep=None, pas_z=None)` train d'engrenages complet, cinématique exacte. etages : [(m, z_menante, z_menee, angle)...] ; chaque menée partage l'axe de la menante suivante. Rend la liste des repères d'axes et la vitesse de sortie
- `cremaillere(nom, m, n, h, ep, Mx, mat='acier')` crémaillère de n dents le long de X local, dents vers +Y
- `pignon_chaine(p, axe, z, pas=1.27, ep=0.6, mat='acier', tours=0.0)` 
- `chaine(pts, pas=1.27, w=0.75, ferme=True, mat='acier')` chaîne à rouleaux, plaques alternées, le long d'un tracé
- `tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None)` articulation complète : moyeu, joues, axe, vis de chapeau, graisseur. r rayon, L largeur totale
- `longeron(p, q, axe, r0, r1, ep, dec, mat, trous=3)` joue ajourée entre deux articulations p et q, décalée de dec le long de l'axe
- `verin(p, q, D=4.4, tige=1.8, sortie=0.45, mat='fer_noir', prises=True, pivots=None)` vérin double effet à huile entre p (fond) et q (chape de tige). sortie : part de tige visible. pivots=(A, B) : le corps suit le pivot A, la tige suit B, et chacun vise l'autre (animation correcte). Rend les 2 prises d'huile
- `bielle(p, q, axe, r0, r1, ep, mat='acier', pivots=None)` bielle à deux têtes baguées de bronze
- `ressort(p, q, rayon, r, n, mat='acier')` 
- `collier(p, d, r, mat='laiton')` 
- `flexible(pts, r=0.38, mat='fer_noir', colliers=True, pas=None)` gaine annelée souple, colliers aux deux bouts
- `conduite(pts, r=0.45, mat='cuivre', ecrous=True, coude=None)` conduite rigide. coude=rayon : tracé de plombier, segments droits. Sinon courbe souple
- `bride(p, d, r, mat='fonte', n=8)` paire de brides boulonnées sur une conduite de rayon r
- `volant(p, n, r, mat='peinture_rouge', bras=5, tige=None, pivot=None)` volant de vanne manœuvrable. Rend l'objet jante
- `robinet(p, d, n, r, mat='laiton')` vanne à soupape sur une conduite : p centre, d direction de la conduite, n direction du volant, r rayon de la conduite
- `cadran(Mx, r, maxi, rouge, valeur, divisions=40, animer=None)` manomètre ou compteur gradué. animer=(amplitude, tours/s) fait vibrer l'aiguille
- `cheminee(p, h, r, mat='tole', brides=3, pavillon=True)` tuyère verticale avec brides et pavillon ouvert, conduit noir visible du dessus
- `plaque_id(p, n, lignes, w, h, mat='laiton_mat', haut=UZ)` petite plaque gravée vissée. lignes : [(texte, hauteur de lettre)...]
- `lampe_ampoule(p, d, r=2.2, cage=True, culot='laiton', puissance=60.0, couleur=(1.0, 0.62, 0.26), portee=9.0)` ampoule à filament sous verre, cage de protection, source de lumière du jeu incluse. d : direction du culot vers l'ampoule
- `grille_barreaux(centre, w, h, n, r, Mx=None, mat='fer_noir', cadre=True)` grille verticale de n barreaux dans le plan XZ

## Architecture (`archi.py`)

- `pan(origine, direction=(0, -1, 0))` repère de façade posé en origine (milieu du mur, au sol), direction = vers l'extérieur
- `faces(l, p, x=0.0, y=0.0, z=0.0)` les quatre façades d'un bâtiment de largeur l et profondeur p, avant en y : dict avant, droite, arriere, gauche -> (repère, longueur)
- `dec(Mx, x=0.0, y=0.0, z=0.0)` même repère, origine décalée de x, y, z en cotes locales
- `Lot(p)` fabrique légère : accumule des solides simples en repère local, puis fin() rend une pièce par matière. mat peut être ('lueur', intensité) ou ('brique', suie)
- `baie(x, z, l, h, genre='cintre', fleche=None, passe=False, **k)` ouverture d'un mur : x centre, z bas, l largeur, h hauteur totale. genre : cintre (plein cintre), arc (surbaissé, fleche), droit, rond. passe=True : un corps y passe (porte). k : nu=True sans arc ni appui
- `baie_porte(x, classe='P3', genre='droit', z=0.0, imposte=0.0, **k)` baie aux cotes d'une porte de classe P1 à P5, cadre compris. imposte : hauteur vitrée au-dessus. À donner à mur() puis à porte()
- `contour(b, e=0.0, n=10)` contour d'une baie vu de dehors, sens direct depuis le bas gauche, dilaté de e
- `mur(Mx, l, h, baies=(), mat='brique', ep=36.0, interieur=None, z=0.0, arcs='refractaire', appui='pierre', linteau='pierre', relief=3.5, detail=1, chants='h', col=True, suie=None, pas=160.0)` mur percé de l x h posé à la cote z : parement, tableaux, arcs et linteaux en relief, appuis. interieur : matière de la face intérieure (None = pas de face). arcs, appui : matières (None = sans). linteau : pierre, fer ou brique. chants : faces de bout visibles (g, d, h). Rend le repère du haut du mur
- `soubassement(Mx, l, h=90.0, sail=6.0, mat='pierre', baies=(), z=0.0, detail=1, onglets='', col=False)` socle mouluré, interrompu par les baies. detail=2 : blocs à bossage. onglets : 'g', 'd' ou 'gd' pour tourner les angles. Rend le haut
- `bandeau(Mx, l, z, mat='pierre', genre='larmier', baies=(), onglets='', x=0.0)` bandeau horizontal en relief à la cote z. genre : plat, larmier, dents (dentelure de brique). Interrompu par les baies
- `chaine_angle(Mx, l, z0, z1, cote='d', mat='pierre', h=30.0, sail=3.5)` chaîne d'angle harpée au bout g ou d d'un mur de longueur l, retournée sur la façade voisine
- `pilastre(Mx, x, z0, z1, l=48.0, sail=12.0, mat='brique', orne='pierre', base=True, chapiteau=True, table=True)` pilastre en relief avec base (True, False, ou 'cul' : porté par un cul-de-lampe), table creuse simulée et chapiteau à astragale
- `corniche(Mx, l, z, sail=42.0, h=70.0, genre='brique', onglets='', pas=120.0, mat='brique', dessus='zinc', detail=1, x=0.0)` corniche moulurée : denticules, corbeaux au pas donné, tablette. genre : brique, pierre, fonte. onglets : 'g', 'd' aux angles sortants. Rend la cote du dessus
- `fronton(Mx, x, l, z, h=110.0, genre='triangle', mat='brique', orne='pierre', oculus=0.0, ep=30.0)` fronton posé en z : triangle, cintre ou pas (pignon à gradins). oculus : diamètre d'un œil-de-bœuf. Rend la baie de l'oculus ou None
- `mur_tole(Mx, l, h, baies=(), z=0.0, pas=120.0, mat='tole', ep=30.0, interieur=None, usure=0.3, graine=0, detail=1, **k)` mur calorifugé à parement de tôle rivetée : couvre-joints vissés au pas donné, panneaux refaits d'une autre teinte. Rend le haut
- `rapiecage(Mx, x, z, l=60.0, h=45.0, mat='tole_rouillee', graine=0)` plaque rapportée, de travers, boulonnée sur un mur (ou brique refaite si mat est une brique)
- `fenetre(Mx, b, petits=(3, 4), mat='fer_noir', retrait=17.0, allumee=0.25, usure=0.12, graine=0, detail=1, fond=True, forts=0, ouvrant=None, w=4.5, rideau=True)` croisée de fer dans la baie b : petits bois (colonnes, rangs), carreaux de vitre_sale posés un à un, tôles de remplacement selon usure, vasistas ouvrant. allumee : probabilité d'une lueur derrière. fond=False si une pièce existe derrière. Rend True si allumée
- `verriere(Mx, b, carreau=(42, 52), **k)` grande verrière d'atelier : petits bois au pas du carreau, montants forts tous les trois rangs, vasistas
- `oeil_de_boeuf(Mx, b, graine=0, allumee=0.3, mat='fonte', **k)` œil-de-bœuf dans une baie de genre rond : anneau mouluré boulonné et rayons de fer. Rend True si allumé
- `volets(Mx, b, ouverture=1.0, mat='fonte', graine=0, travers=True, cote='gd')` volets de fonte à deux vantaux. ouverture : 0 fermé, 1 rabattu sur le mur. Un vantail peut pendre de travers ou manquer
- `fenetre_muree(Mx, b, mat='refractaire', retrait=9.0, graine=0)` baie murée : brique d'une autre teinte en retrait, reste d'un petit jour ou plaque de saisie
- `bow_window(Mx, x, z, l=210.0, h=300.0, sail=75.0, niveaux=1, graine=0, allumee=0.4, mat='fonte', detail=1)` oriel de fonte en encorbellement sur consoles, trois pans vitrés, allège rivetée, toit de zinc. Le mur derrière reste plein
- `grille_huit(txt, Mx, vertical=False, pas=1.8, r=0.3, mat='bronze', plaque='laiton_mat', y=0.0)` texte riveté en Grille à huit (LAN-ECR), centré. Porte : pas 1,8 r 0,3 ; façade : pas 6 r 1 avec plaque=None. vertical : une case par ligne
- `porte(Mx, b, etat='fermee', mat='peinture_verte', retrait=16.0, matricule='', graine=0, detail=2, gonds=None, vers='interieur', allumee=0.6, ouverture=0.0, fond=True, cadre='fer_noir', cycle='ouvre')` porte complète dans une baie de baie_porte(). etat : fermee, ouverte (angle fixe), battante (pivot et cycle ouvre). P1 clapet, P2 et P3 vantail, P4 deux vantaux inégaux et portillon, P5 rideau de lames (ouverture 0 à 1). matricule en Grille à huit sur le jambage droit. Pose l'ancre porte. Rend le pivot ou None
- `porte_conduites(Mx, l, z=320.0, lyres=(), vannes=(), purges=(), gaz=True, graine=0, detail=1, x=0.0, pas=120.0)` corniche porte-conduites aux cotes d'accroche : Capillaire Ø 40 à (y -12, z), câble 110 V sur porcelaine à (y -8, z+25), tube à gaz. lyres, vannes, purges : abscisses. Rend les ancres accroche des deux bouts
- `purge(Mx, x, z, h=45.0, graine=0, debit=0.5)` pied de purge sous la conduite de vapeur (y -12) : pot, robinet, bec tourné vers la rue, bouffées de vapeur et goutte
- `descente(Mx, x, z0, z1, r=5.5, mat='zinc', y=None, cuvette=True, dauphin=True, graine=0)` descente d'eau à emboîtures et colliers, cuvette en haut, dauphin de fonte en bas ; un tronçon refait d'une autre matière
- `gaine(Mx, x, z0, z1, l=26.0, e=16.0, mat='tole', graine=0)` gaine verticale de tôle rivetée (descente de poste, tube à cartouches, gaz) avec brides et trappes de visite
- `compteur(Mx, x, z, valeur=0.4, genre='vapeur', detail=1, graine=0)` compteur scellé sur sa planche de fonte : cadran, plomb, tuyaux d'arrivée et de départ. genre : vapeur ou courant. Pose une ancre interaction
- `bouche_purge(Mx, x, z=22.0, genre='mur', debit=1.2, rythme=0.08)` bouche de purge de façade : bride de fonte à lames, coulure de calcaire, jet de vapeur par bouffées au ras du trottoir
- `poteau(p, h=360.0, c=24.0, mat='fer_noir', detail=1, trappe=True, col=True, tete=True)` poteau-descente : caisson riveté creux de côté c posé en p, socle boulonné, trappe de condensat, platine en tête. Rend le point du dessus
- `colonne(p, h=360.0, r=11.0, mat='fonte', bras=4, l_bras=45.0, cannelee=True, col=True, n=14)` colonne de fonte à base, fût galbé et chapiteau, bras : consoles ajourées en tête (0, 2 selon X, 4). Rend le point du dessus
- `poutre_i(a, b, h=24.0, l=12.0, mat='fer_noir', rivets_pas=0.0)` poutre en I de a à b (points du dessous)
- `poutre_treillis(a, b, h=36.0, l=20.0, mat='fer_noir', detail=1, pas=None)` poutre treillis rivetée de a à b (axe du dessous) : membrures en cornières, diagonales à 45°, goussets
- `voutains(x0, x1, y0, y1, z, pas=120.0, fleche=14.0, mat='brique', poutre='fer_noir', h=22.0)` plafond à voûtains de brique entre poutres en I parallèles à Y, sous-face des clés à la cote z
- `plancher(x0, x1, y0, y1, z, mat='plaque_sol', ep=2.0, trou=None, pas=(120, 240), solives=True, col=True, Mx=None, graine=0)` plancher de tôle larmée par plaques jointives vissées, dessus à la cote z, solives dessous. trou=(x0, x1, y0, y1) : trémie. Mx : repère local facultatif
- `caillebotis(x0, x1, y0, y1, z, pas=5.0, mat='fer_noir', col=True, Mx=None)` caillebotis de fer plat à claire-voie, dessus à la cote z. Compter 150 triangles au m² (pas 5)
- `console(Mx, x, z, sail=120.0, mat='fer_noir', essai=True)` console à tirant : bras de fer au niveau z (dessus), tirant à 45° et contrefiche, plaques d'ancrage traversantes
- `ferme(a, b, fleche=140.0, mat='fer_noir', n=4)` ferme de toit de a à b (appuis) : arbalétriers, entrait, poinçon, contrefiches et goussets. Rend le faîte
- `garde_corps(pts, h=110.0, pas=120.0, mat='fer_noir', genre='tube', main='laiton_mat', col=True, ferme=False, L=None)` garde-corps le long d'un tracé (points au sol, en pente admis). genre : tube (trois lisses), barreaux (verticaux tous les 15), croix (panneaux en X). main : matière de la main courante
- `passerelle(a, b, larg=150.0, suspentes=230.0, gc='tube', plaque=True, treillis=False)` passerelle de a à b (axe du dessus du tablier) : longerons en U, tôle larmée, garde-corps, suspentes de la hauteur donnée, à portique que l'appelant doit tenir (0 = sans, tablier posé sur appuis). Pose les ancres chemin et la plaque de charge
- `coursive(Mx, l, z, sail=120.0, x=0.0, pas=240.0, gc='tube', bouts='gd', claire=False)` coursive en encorbellement sur consoles à tirant, dessus à la cote z, garde-corps en rive et aux bouts g, d. claire : caillebotis au lieu de tôle
- `escalier(Mx, larg=120.0, n=10, marche=(18.0, 30.0), mat='plaque_sol', limon='fer_noir', gc='gd', pleine=False, genre='tube', col=True)` volée droite : Mx au pied (milieu du premier nez), elle monte vers +Y local. marche=(hauteur, giron). gc : côtés munis d'un garde-corps. Rampe de collision incluse. Rend le repère du haut
- `escalier_u(Mx, niveaux=2, hn=360.0, larg=120.0, jour=20.0, palier=130.0, marche_g=28.0, gc='tube', portiques=True)` escalier en U : deux volées par niveau de hn. Mx au pied de la première volée (à gauche), il monte vers +Y puis revient. Encombrement (2 larg + jour + 6) x (volée + 2 paliers). Rend la liste des repères des paliers d'étage
- `echelle(Mx, x, z0, z1, larg=42.0, recul=18.0, crinoline=True, mat='fer_noir')` échelle de fer scellée au mur, crinoline à partir de 2,2 m. Pose les ancres interaction du bas et du haut
- `ascenseur(p, h, l=180.0, prof=180.0, cabine=0.0, niveaux=360.0, mat='fer_noir', detail=1)` ascenseur à gaine ajourée posé en p (centre) : pylône treillis, cabine à grille au niveau donné, contrepoids, câbles, poulie. Ouvert vers -Y
- `pan_zinc(Mx, l, course, pente=40.0, z=0.0, g=0.0, d=0.0, mat='zinc', pas=60.0, graine=0, usure=0.08, debord=12.0, faite=True, col=True)` pan de zinc à joints debout : Mx et z à l'égout, monte vers +Y local sur la course horizontale donnée. g, d : retrait de chaque rive en haut (croupe). Rend (repère incliné, longueur de rampant)
- `garde_neige(T, l, S, rangs=2, graine=0)` rangs de garde-neige pincés sur un pan de zinc (T et S rendus par pan_zinc), un support tordu ou manquant
- `gouttiere(Mx, l, z, sail=12.0, mat='cuivre', onglets='', graine=0, glacons=True)` gouttière demi-ronde de 20 en rive d'égout, crochets tous les 50, glaçons
- `terrasse(x0, x1, y0, y1, z, acrotere=60.0, mat='bitume', mur_mat='brique', couvre='zinc', ep=26.0, trou=None, col=True, sauf='')` toit-terrasse : étanchéité de bitume par lés, acrotère couvert, crapaudines. sauf : côtés sans acrotère parmi 'av', 'ar', 'g', 'd' séparés par des espaces
- `sheds(x0, x1, y0, y1, z, n=3, h=190.0, mur_mat='brique', allumee=0.6, graine=0)` toiture d'usine en dents de scie : n sheds, verrière vers -Y, pan de zinc derrière, joues pleines
- `souche(p, l=120.0, prof=60.0, h=190.0, conduits=3, mat='brique', mitres='mixte', graine=0, fumee=1, detail=1)` souche de cheminées en brique : corps à table, couronnement en encorbellement, cerclage de fer, mitres (poterie, girouette, mixte), anneau de ramoneur. fumee : nombre de conduits qui fument
- `lucarne(Mx, x, z, l=110.0, h=130.0, prof=150.0, pente=40.0, allumee=0.5, graine=0, mat='zinc')` lucarne à fronton sur un pan de toit : Mx façade, z au pied de la fenêtre, joues de zinc, petit toit à deux pans, qui rentre de prof vers +Y
- `citerne(p, r=95.0, h=170.0, pieds=110.0, mat='tole', graine=0, toit=True)` citerne rivetée sur pieds : viroles cerclées, toit conique, niveau à verre, trop-plein, vanne de fond
- `ventilateur(p, r=38.0, h=90.0, d=(0, -1, 0), tours=1.2, mat='tole')` tourelle de ventilation : fût, coude, pavillon grillagé orienté vers d et hélice de laiton qui tourne
- `depot(x0, x1, y0, y1, z, e=6.0, genre='cendre', graine=0, Mx=None, n=None)` dépôt irrégulier sur une horizontale ou un pan (Mx) : cendre ou neige (neige sale). Épaisseur e au milieu, bords mourants
- `dim_panneau(id)` largeur et hauteur en cm d'un panneau de jeu/donnees/panneaux.json
- `affiche(Mx, x, z, id, largeur=None, cadre='fonte', graine=0, y=0.0, bord=3.0)` affiche ou plaque émaillée du jeu : tôle, cadre et vis, texte posé par panneau(). z = bas de la plaque. cadre=None : plaque nue vissée. Rend (largeur, hauteur)
- `enseigne(Mx, x, z, id, largeur=None, feux=0, mat='fer_noir', graine=0)` enseigne à plat sur consoles, inclinée vers la rue, corniche de tôle, feux : nombre de réflecteurs en col de cygne (lampes réelles)
- `enseigne_potence(Mx, x, z, id, largeur=None, sail=None, graine=0, piece=None)` enseigne en drapeau sur potence à volutes, texte sur les deux faces, balancement au vent. z = dessus de la potence. piece='roue', 'burette' ou 'cle' : pièce morte pendue dessous
- `applique(Mx, x, z, genre='abat', puissance=80.0, portee=9.0, sail=34.0, graine=0, groupe='rue', allumee=True)` applique murale à filament, lampe réelle comprise. genre : abat (réflecteur émaillé), col (col de cygne pour enseigne), hublot (grillagé, au ras du mur), gaz (lanterne à cage)
- `lanterne(p, chaine=60.0, puissance=90.0, portee=10.0, couleur=(1.0, 0.66, 0.3), pose=False, groupe='rue', mat='laiton_mat')` lanterne vitrée 28 x 28 x 42 suspendue en p par une chaîne (pose=True : posée sur p), lampe réelle. Rend le point lumineux
- `reverbere(p, h=420.0, d=(0, -1, 0), genre='filament', puissance=120.0, portee=12.0)` réverbère de fonte : filament (potence et abat-jour), lanterne (en tête) ou arc (mât à treuil, 8 m conseillés). d : direction de la potence
- `marquise(Mx, x, z, l=300.0, sail=130.0, allumee=False, graine=0, mat='fonte')` marquise vitrée : consoles ajourées de fonte, chevrons, carreaux sales, lambrequin de tôle découpée, chéneau. z = rive haute
- `auvent(Mx, x, z, l=200.0, sail=90.0, graine=0, mat='tole_rouillee', pente=0.32)` auvent de tôle ondulée sur équerres, feuilles dépareillées. z = rive haute
- `fusibles(Mx, x, z, n=(3, 2), graine=0)` tableau de fusibles 110 V : ardoise émaillée, coupe-circuits de porcelaine, barres de cuivre, câbles, capot relevé. z = bas
- `palan(Mx, x, z, sail=170.0, charge=140.0, crochet=True)` rail de levage en I sortant du mur à la cote z, chariot à galets, palan à chaîne et crochet descendu de charge. Rend le point du crochet
- `boite_livrets(Mx, x, z=125.0, graine=0)` boîte à livrets : fente de laiton à clapet, vantail à serrure carrée, numéro en Grille à huit
- `soupirail(Mx, b, retrait=8.0, lueur=0.5, graine=0, vapeur_=False)` grille de soupirail dans une baie basse : cadre et barreaux de fonte, cave noire ou rougeoyante, souffle de vapeur
- `banc_veine(Mx, x, l=180.0, veine=True, graine=0)` banc à Veine 180 x 45, assise à 50, dossier à 70 au-dessus de la conduite calorifugée ; deux creux polis. Pose les ancres assise
- `chasse_roue(p)` borne chasse-roue de fonte, base Ø 40, hauteur 50
- `cloison(Mx, l, h=320.0, baies=(), ep=14.0, mat='brique_vernissee', frise='email_bleu', plinthe='carreau_ciment', detail=0)` cloison de brique vernissée à deux faces, plinthe et frise émaillée des deux côtés. Rend le haut
- `sol_carreau(x0, x1, y0, y1, z=0.0, mat='carreau_ciment', bord='pierre', graine=0, usure=0.05, col=True)` sol de carreau ciment à bordure, grandes dalles subdivisées, plaques de tôle de réparation
- `suspension(p, chute=120.0, puissance=110.0, portee=8.0, groupe='atelier', mat='peinture_verte', grille=False)` suspension d'atelier : rosace en p (plafond), câble, abat-jour émaillé Ø 40, ampoule, lampe réelle. Rend le point lumineux
- `rayonnage(Mx, x, l=180.0, h=220.0, n=5, prof=45.0, charge=True, graine=0)` rayonnage de cornières et tôle adossé au mur, chargé de caisses, bidons et bocaux. Rend la liste des niveaux
- `comptoir(Mx, x, l=240.0, h=105.0, prof=60.0, dessus='zinc', mat='fonte', graine=0)` comptoir : façade de fonte à panneaux, dessus de zinc bordé de laiton, barre repose-pied. Le client se tient côté -Y. Pose l'ancre poste derrière
- `facade(Mx, l, niveaux=3, style='presses', motif=None, travee=240.0, graine=0, allumee=0.3, interieur=None, onglets='', portes=None, conduites=True, corniche_=True, socle=True, detail=1, ep=36.0, pilastres=None, h_niveau=360.0, rdc=None, descentes='d', angles='', z=0.0, reglages=None)` façade entière composée sur la trame. niveaux : nombre d'étages (rdc compris), h_niveau et rdc : leurs hauteurs. style : cendre, presses, fonderie. motif : une chaîne par niveau (la dernière se répète), une lettre par travée : F fenêtre, D deux fenêtres étroites, G grand cintre, V verrière, O œil-de-bœuf, M murée, B oriel, P Q R portes P3 P4 P5 (R prend deux travées : 'R.'), T trappe P1, S soupirail, . plein. portes : liste d'options de porte() dans l'ordre. pilastres : tous les n travées (0 = sans). angles : 'g', 'd' reçoivent une chaîne d'angle ; onglets : bouts où corniche et bandeaux tournent. descentes : bouts munis d'une descente. reglages : remplace des valeurs de STYLES. Rend dict(haut=cote du dessus de corniche, mur=cote du haut du mur, baies=[(niveau, lettre, baie)], portes=[pivots], z=[cotes des niveaux], x=[axes des travées])

## Mouvement, ancres, lampes (`anim.py`)

- `pivot(nom, p, parent=None, axe=None, x=None)` crée un axe de rotation en p. axe : direction de Z local (facultatif), x : direction de X local
- `pris(p)` with pris(pivot): tout ce qui est créé dans le bloc est attaché au pivot
- `attacher(objs, p)` 
- `rotor(o, tours, parent=None)` rotation perpétuelle autour de Z local de o, en tours/s à pleine cadence. Rend le pivot tournant : attacher(…, pivot) pour y ajouter des pièces
- `piston(o, course, coups, phase=0.0, parent=None)` va-et-vient sinusoïdal le long de Z local : course totale en cm, coups par seconde, phase en tours
- `oscillant(o, angle, battements, phase=0.0, parent=None)` balancement autour de Z local : demi-angle en radians, battements par seconde
- `viser(objs, pivot_a, a, pivot_b, b)` les pièces objs, attachées en a au pivot A, visent toujours le point b attaché au pivot B (vérins, bielles)
- `cycle(nom, duree, pose, boucle=True, avance=0.0)` enregistre un cycle. pose(t) reçoit t de 0 à 1 et règle les pivots avec tourner() et placer(). avance : mètres parcourus par cycle (marche). Noms attendus par le jeu : repos, marche, travail, recharge, parle, peur, froid
- `neutre()` 
- `tourner(p, x=0.0, y=0.0, z=0.0)` rotation (degrés) autour des axes du pivot, à partir de sa pose de repos. Les axes sont ceux donnés à la création (monde si axe=None)
- `placer(p, dx=0.0, dy=0.0, dz=0.0, rx=0.0, ry=0.0, rz=0.0)` translation (cm, axes du parent) puis rotation (degrés)
- `cinematique2(a, but, l1, l2, pli=(0, -1, 0))` deux segments l1, l2 depuis a vers but, genou ou coude plié du côté pli. Rend la position du genou
- `orienter(p, de0, vers0, de1, vers1)` tourne et place le pivot p pour que le segment (de0, vers0) de la pose de repos devienne (de1, vers1), en repère monde
- `patte(cuisse, tibia, pied, H, K, A, t, foulee, leve, appui=0.62, pli=(0, -1, 0), bassin=None, sol=0.0)` une patte de marche complète pour l'instant t (0..1). H, K, A : hanche, genou, cheville au repos (monde). foulee, leve en cm. appui : part du cycle au sol. bassin : déplacement (dx,dy,dz) du bassin à cet instant. Le pied reste au sol sans glisser pendant l'appui
- `ancre(sorte, p, n=(0, -1, 0), haut=UZ, parent=None, **info)` repère nommé pour le jeu. sorte : panneau, poignee, assise, file, main, regard, porte, prise_vapeur, prise_courant, interaction, chemin… info : données libres (texte, largeur, id…)
- `panneau(id, p, n, largeur, haut=UZ, parent=None)` emplacement d'un texte de jeu/donnees/panneaux.json (id), largeur en cm ; le jeu le dessine
- `lampe(p, puissance=60.0, couleur=(1.0, 0.62, 0.26), portee=9.0, d=None, angle=180.0, parent=None, ombre=False, groupe='rue')` source de lumière. puissance en candelas (ampoule de rue 60 à 150, foyer 300 à 1500), portee en mètres, d : direction d'un projecteur d'ouverture angle. groupe : rue, atelier, forge, logis, signal, secours
- `vapeur(p, d=(0, 0, 1), debit=1.0, taille=0.3, vitesse=1.5, genre='vapeur', rythme=0.0, parent=None)` émetteur. genre : vapeur, fumee, suie, etincelles, goutte, braises, chaleur. taille en m au départ, vitesse en m/s, rythme : bouffées par seconde (0 = continu)
- `collision(o, seul=False)` la pièce o arrête les corps. seul=True : volume invisible, uniquement pour les collisions
- `boite_col(centre, dims, Mx=None)` 
- `os_de(o)` pivot dont dépend l'objet

## Export (`export.py`)

- `exporter(fiche=None, genre=None, ao_dist=None, dossier=None, au_sol=True, taille=None, heros=False, tolerer=())` dernier appel d'un modele.py. fiche : dict libre (titre, espece, metier…) recopié pour le jeu. taille=(l, p, h) cm attendues. au_sol=False pour ce qui vole, pend ou s'accroche
