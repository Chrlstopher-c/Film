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
