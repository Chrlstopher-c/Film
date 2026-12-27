"""Colmateuse (BES-ROUL-COLM). Voiture d'urgence de la Fonderie : chaudière debout au milieu, deux éventails de colliers aux flancs,
échelle double à crémaillère couchée sur le dos et finie par deux mains, bouclier percé et cornet à la proue.
Retenue de l'échelle : couronne calée sur son axe -> pignon -> roue -> pignon à moulinet, qui freine la descente si l'huile lâche.
Le regard a une paupière de tôle et une prunelle mobile.
Énergie : houille (soute, vis d'alimentation) et eau (bâche de croupe) -> chaudière -> deux cylindres à coulisse, pignon z18 -> roue z36 (module 8)
sur l'essieu arrière. Huile : multiplicateur 10:1 -> vérin de levée, moteur de crémaillère, clés des mains. Came de l'essieu avant -> marteau de la cloche.
Rejet : échappement dans la cheminée, mâchefer au cendrier, soupape. Entretien : graisseurs, porte de foyer, grille à tringle, goupilles.
marche : références à 1 m/s (rotors) ; travail : 18 s, échelle dressée à 40 degrés et allongée de 2,9 m en 8 s, collier fermé, deux vis serrées."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from meca import _developpante
import base, meca
demarrer('colmateuse', 'vehicule', tol=.27)

# ---------------- visserie et gravures allégées (budget : 70 000 triangles)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.5], np.c_[.55*r*np.cos(a), .55*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix())
        if r <= .85:
            Vv.append(np.r_[B[:4], [[0, 0, h*r*1.15]]]@Q.T+np.array(p)); k = sum(len(x) for x in Vv)-5; Ff += [[k+j, k+(j+1) % 4, k+4] for j in range(4)]; continue
        Vv.append(B@Q.T+np.array(p)); k = sum(len(x) for x in Vv)-8; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=40.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): return rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; return rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def graisseur(p, n, r=.45): return tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (0,r*2.6)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .03; return o
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
V = V3
def disque(nom, c, axe, r, ep, mat, bv=.3, n=None):
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, bv=.3, n=None):
    return tour(nom, [(r0,-ep/2), (r1-bv,-ep/2), (r1,-ep/2+bv), (r1,ep/2-bv), (r1-bv,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def tige(a, b, r, mat='fer_noir', nom='Tige', n=6): a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def tube(pts, r, mat='cuivre', nom='Tube', n=6, c=6.):
    P = [V(p) for p in pts]; return tuyau(nom, coudes(P, c) if len(P) > 2 else P, r, mat, lisse=False, n=n)
def gaine_(pts, rr): return tuyau('Gaine', [V(p) for p in pts], rr, 'fer_noir', n=6), [tige(V(p), V(p)+(V(pts[1 if i == 0 else -2])-V(p)).normalized()*3, rr+.35, 'laiton', 'Embout', 8) for i, p in ((0, pts[0]), (-1, pts[-1]))]
def fer(pts, w, h, mat='fer_noir', nom='Fer', haut=UZ): return balayage(nom, [V(p) for p in pts], [(-w/2,-h/2), (w/2,-h/2), (w/2,h/2), (-w/2,h/2)], mat, haut=haut)
def tetes(pts, n, r=.55, mat='bronze'): return rivets(pts, [V(n)]*len(pts), r, mat)
def cadre_yz(x): return base3((x, 0, 0), UY, UX)          # plan local XY = (y, z) du monde

ZA, YAV, YAR, RR = 40., -132., 122., 40.
W = 1./(2*math.pi*RR*.01)                                  # tours/s des roues à 1 m/s
CAISSE = pivot('caisse', (0, YAR, ZA))                    # tangue autour de l'essieu arrière : l'entraxe des engrenages ne change pas

# ================= roues de 800 : bandage, dix rais, moyeu
def roue_route(c, s):
    c = V(c); F = repere(c, UX)
    m = tour('Moyeu', [(0,-7), (4.5,-7), (5.5,-5.6), (8.2,-4.6), (8.2,4.6), (5.5,5.6), (4.5,7), (0,7)], F, 'fonte', 12); r = rotor(m, W)
    with pris(r):
        tour('Bandage', [(36.4,-4.6), (39,-5), (RR,-3.8), (RR,3.8), (39,5), (36.4,4.6), (36.4,-4.6)], F, 'acier', 30)
        tour('Jante', [(32.4,-3.2), (36.6,-3.8), (36.6,3.8), (32.4,3.2), (32.4,-3.2)], F, 'peinture_noire', 30)
        for i in range(10):
            a = 2*math.pi*i/10+.2*s; d = V((0, math.cos(a), math.sin(a)))
            tuyau('Rai', [c+d*7, c+d*20, c+d*33], 2., 'peinture_rouge', lisse=False, rayons=[1.3, 1.0, .8], n=6)
        for s2 in (1,-1): tetes([F@V((38.2*math.cos(a), 38.2*math.sin(a), s2*4.6)) for a in np.arange(10)*2*math.pi/10+.1], UX*s2, .9, 'fer_noir')
        couronne_vis(repere(c+UX*s*5.6, UX*s), 6.6, 6, .8)
        tour('Chapeau', [(3.6,0), (3.6,2.), (2.2,3.4), (0,3.6)], repere(c+UX*s*6.8, UX*s), 'laiton', 8)
for y in (YAV, YAR):
    for s in (1,-1): roue_route((s*66, y, ZA), s)
    tige((-70, y, ZA), (70, y, ZA), 3.1, 'acier_poli', 'Essieu', 10)
# roue dentée z36 calée sur l'essieu arrière (dans le plan médian)
M36 = repere((0, YAR, ZA), UX)
roue('Roue_z36', .8, 36, 5., M36, 'fonte', W, bras=6, trou=2.9, moyeu=5.6, jante=2.4, k=2)
couronne_vis(M36, 4.4, 4, .55, 2.7, 'acier')
for x in (-4.5, 4.5): anneau('Clavette', (x, YAR, ZA), UX, 2.9, 5.2, 3.4, 'acier', n=10)

# ================= châssis
with pris(CAISSE):
    for s in (1,-1):
        fer([(s*33, y, z) for y, z in ((-186,62), (-160,58), (-95,58), (95,58), (185,60), (206,62))], 4.6, 8, 'fer_noir', 'Longeron')
        tetes([V((s*35.3, y, 58)) for y in np.arange(-150, 190, 14)], UX*s, 1.0)
        boite('Palier_ar', (s*33, YAR, 46), (7, 13, 17), 'bronze', 1.4); graisseur((s*33, YAR-6.6, 46), -UY, 1.1); couronne_vis(repere((s*36.6, YAR, 46), UX*s), 4.6, 4, .7, a0=.78)
        for i in range(4):                                  # ressorts avant à lames
            L = 28-i*5.2
            fer([(s*33, YAV+t*L, 45.5-i*1.6+4.4*(t*L/28)**2) for t in (-1,-.5,0,.5,1)], 5.4, 1.5, 'acier', 'Lame')
        boite('Bride_ressort', (s*33, YAV, 42), (8, 8, 10), 'fonte', .8)
        for y in (-27, 27): tige((s*33, YAV+y, 49), (s*33, YAV+y*.94, 56), 1.3, 'fer_noir', 'Jumelle')
    for y in (-184, -150, -90, -40, 40, 92, 150, 204): tige((-33, y, 59), (33, y, 59), 2.5, 'fer_noir', 'Traverse')
    boite('Tablier_av', (0, -88, 62.5), (62, 100, 2.2), 'plaque_sol', .3)
    couronne_vis(repere((0, -88, 63.4), UZ), 40, 4, .9, a0=.78)

# ================= chaudière debout Ø 700 x 1 400, toujours allumée
RC = 35.
with pris(CAISSE):
    tour('Cendrier', [(0,40), (24,40), (31,46), (33,58), (0,58)], repere((0,0,0), UZ), 'fonte', 24)
    tour('Virole', [(RC+3,56), (RC+3,62), (RC,63), (RC,192), (RC+1.5,194), (RC+1.5,198), (34,200), (27,207), (14,211), (0,212)], repere((0,0,0), UZ), 'tole', 36)
    for z in (66, 104, 148, 189):
        if z != 66: anneau('Frette', (0,0,z-2.6), UZ, RC-.5, RC+.8, 3.4, 'fer_noir', n=36)
        for zz in (z, z+3.6):
            aa = np.arange(0, 2*math.pi, 7.0/RC)
            if z == 66 and zz > z: continue
            rivets([V((RC*math.cos(a), RC*math.sin(a), zz)) for a in aa], [V((math.cos(a), math.sin(a), 0)) for a in aa], .7, 'fer_noir', .7)
    # couture verticale et pièce rapportée
    for a in (math.radians(20), math.radians(200)):
        rivets([V((RC*math.cos(a+d/RC), RC*math.sin(a+d/RC), z)) for d in (-1.8, 1.8) for z in np.arange(72, 188, 5)], [V((math.cos(a+d/RC), math.sin(a+d/RC), 0)) for d in (-1.8, 1.8) for z in np.arange(72, 188, 5)], .65, 'acier')
    # porte de foyer : cadre de fonte, grille rougeoyante, loquet, charnière
    PF = V((0, -RC-1.5, 90))
    boite('Seuil_foyer', PF+V((0,2.6,0)), (34, 7, 38), 'fonte', 2.)
    plaque('Braise', [rectangle(22, 24, 6)], .8, base3(PF+V((0,-1.1,0)), UX, -UY), 'braise', .1)
    plaque('Porte_foyer', [rectangle(29, 32, 9)]+[rectangle(2.4, 15, 1.2, x, -2) for x in (-7.5,-2.5,2.5,7.5)]+[cercle(0, 10, 2.6, 8)], 2.4, base3(PF+V((0,-2.6,0)), UX, -UY), 'fonte', .5)
    for z in (-11, 11): barre('Gond_foyer', PF+V((-16,-3,z-3)), PF+V((-16,-3,z+3)), 1.8, 'acier', .3, 8); boite('Penture', PF+V((-10,-4,z)), (12, 1., 3), 'acier', .2)
    tige(PF+V((12,-4,0)), PF+V((19,-7,0)), 1.1, 'acier_poli', 'Loquet'); disque('Pommeau', PF+V((19.5,-7.4,0)), -UY, 1.9, 2.4, 'laiton', n=8)
    couronne_vis(repere(PF+V((0,-3.9,0)), -UY), 17.5, 8, .9, 0, 'acier', a0=.4)
    fer([(-24,-RC-3,66), (-24,-RC-10,66), (24,-RC-10,66), (24,-RC-3,66)], 2.4, 1.6, 'fer_noir', 'Tablette')
    # manomètre, niveau d'eau, robinet d'essai, purge
    tige((-13, -RC+3, 176), (-13, -RC-6.6, 176), 2, 'laiton', 'Col_mano', 8); cadran(repere((-13, -RC-6, 176), -UY), 10.5, 16, 10, 8.5, 32, animer=(.04, 3))
    for z in (124, 158):
        tige((17, -RC+5, z), (17, -RC-6, z), 2.2, 'laiton', 'Robinet_niveau', 8); disque('Tete_niveau', (17, -RC-6.5, z), UZ, 2.9, 4.4, 'laiton', n=8); tige((17, -RC-7, z), (22, -RC-8, z), .7, 'acier', 'Cle_niveau')
    tige((17, -RC-6.5, 126), (17, -RC-6.5, 156), 1.5, 'verre', 'Tube_niveau', 8); tige((17, -RC-6.5, 126), (17, -RC-6.5, 141), .9, 'email_bleu', 'Eau_niveau')
    for x in (14.4, 19.6): tige((x, -RC-6.5, 124), (x, -RC-6.5, 158), .45, 'laiton', 'Garde_niveau')
    tube([(17, -RC-7, 122), (17, -RC-8, 110), (24, -RC-4, 70), (24, -RC-4, 52)], .9, 'cuivre', 'Purge')
    disque('Dos_mano', (-13, -RC-5.8, 176), -UY, 11.8, 1.4, 'fer_noir', .3, 18)
    plaque_id((0, -RC+.02, 136), -UY, [('FONDERIE', 2.6), ('10 BAR  N° 11', 2.2)], 22, 9)
    # dôme, soupape à levier et contrepoids, sifflet
    tour('Dome', [(0,206), (11,206), (11,213), (9,217), (5,220), (0,221)], repere((-12,-6,0), UZ), 'laiton', 18)
    tige((-12,-6,219), (-12,-6,226), 2.4, 'bronze', 'Soupape', 8)
    boite('Levier', (-12,-13,227), (2.2, 22, 1.6), 'acier', .3); tige((-12,-22,218), (-12,-22,226), .8, 'acier'); disque('Contrepoids', (-12,-21.5,227), UY, 4.2, 5, 'fonte', 1.)
    tige((-12,-22,206), (-12,-22,219), 1.4, 'fer_noir', 'Appui_levier')
    # cheminée courte à chapeau, décalée pour laisser passer l'échelle
    tour('Cheminee', [(13,200), (13,207), (9.6,209), (9.6,262), (11.4,263), (11.4,267), (8.2,267), (8.2,240), (0,240)], repere((19, 6, 0), UZ), 'fer_noir', 20)
    for a in (0, 2.09, 4.18): tige((19+9*math.cos(a), 6+9*math.sin(a), 264), (19+12*math.cos(a), 6+12*math.sin(a), 273), .8, 'fer_noir', 'Patte_chapeau')
    tour('Chapeau_chem', [(0,279.6), (7,277), (16,272.6), (16.4,271.4), (7,274), (0,274.6)], repere((19, 6, 0), UZ), 'tole', 20)
    couronne_vis(repere((19, 6, 207), UZ), 11.4, 8, .8)

# ================= train moteur : deux cylindres sous la chaudière, coulisses, pignon z18
YV = YAR-21.6
with pris(CAISSE):
    M18, ph18 = engrener(M36, .8, 36, 18, math.atan2(*((M36.to_3x3().inverted()@V((0,-1,0))).yx)))
    roue('Pignon_z18', .8, 18, 6., M18@Matrix.Rotation(ph18, 4, 'Z'), 'acier', -2*W, trou=2., k=2)
    vil = tige((-26, YV, ZA), (26, YV, ZA), 2.1, 'acier_poli', 'Vilebrequin', 10)
    for s in (1,-1): boite('Palier_vil', (s*9.5, YV, 49), (4, 9, 17), 'bronze', 1.); graisseur((s*9.5, YV+5, 54), UY, .9)
    boite('Traverse_vil', (0, YV, 56), (66, 9, 4), 'fonte', .5)
    for s, th0 in ((1, math.pi/2), (-1, 0.)):
        x = s*19; pin = V((x, YV+7.5*math.cos(th0), ZA+7.5*math.sin(th0)))
        ma = disque('Manivelle', (x-s*4.2, YV, ZA), UX, 10.5, 2.8, 'acier', .5, 16); piv = rotor(ma, -2*W)
        with pris(piv):
            tige(pin+V((-s*3,0,0)), pin+V((s*4.4,0,0)), 2.0, 'acier_poli', 'Maneton', 8)
            disque('Balourd', (x-s*4.2, 2*YV-pin.y, 2*ZA-pin.z), UX, 3.4, 4., 'fonte', .5, 8)
        cad = plaque('Coulisse', [rectangle(9, 26, 3.5), rectangle(4.6, 20, 2.)], 3.0, base3((x+s*1.6, YV, ZA), UY, UX), 'acier', .3)
        axe = tige((x+s*1.6, YV-32, ZA), (x+s*1.6, YV-3.5, ZA), 1.8, 'acier_poli', 'Tige_piston', 8)
        attacher(cad, piston(axe, 15., 2*W, .25-th0/(2*math.pi)))
        # cylindre, boîte à tiroir, fonds boulonnés
        cx = x+s*1.6
        tour('Cylindre', [(0,0), (8.6,0), (8.6,2.4), (7.6,3.2), (7.6,28), (9,28.6), (9,32), (3,32.6), (3,35), (0,35)], repere((cx, 34, ZA), UY), 'fonte', 20)
        couronne_vis(repere((cx, 66.2, ZA), UY), 6.4, 6, .7); couronne_vis(repere((cx, 33.8, ZA), -UY), 6.8, 6, .7)
        boite('Boite_tiroir', (cx+s*7.5, 50, ZA+5), (6, 24, 9), 'bronze', 1.2); couronne_vis(repere((cx+s*10.6, 50, ZA+5), UX*s), 3.2, 4, .6, a0=.78)
        tige((cx, 50, 46), (cx, 50, 57), 2.4, 'fonte', 'Support_cyl', 8)
        tube([(-12+s*8, -8, 212), (s*30, 14, 208), (s*31, 33, 190), (s*31, 34, 76), (cx+s*7.5, 40, 58), (cx+s*7.5, 44, 47)], 2.1, 'cuivre', 'Admission', 8, 8)
        for z in (90, 130, 170): collier((s*31, 33.6, z), UZ, 2.3, 'laiton')
        tube([(cx+s*7.5, 60, 46), (cx+s*7.5, 64, 56), (19+s*9, 40, 66), (19+s*7, 36, 196), (19, 15, 205)], 2.4, 'fer_noir', 'Echappement', 8, 7)

# ================= soute à houille, vis d'alimentation, bâche à eau, multiplicateur
with pris(CAISSE):
    for s in (1,-1):
        plaque('Joue_soute', [[(40,62), (88,62), (88,100), (74,108), (40,108)]], 1.8, cadre_yz(s*27), 'peinture_rouge', .3)
        tetes([V((s*28, y, z)) for y in (43, 85) for z in (66, 78, 90, 100)], UX*s, .9, 'fer_noir')
    boite('Fond_soute', (0, 64, 63), (54, 48, 2), 'tole', .2); boite('Dos_soute', (0, 87.5, 81), (54, 1.8, 38), 'tole', .3)
    rg = np.random.default_rng(7)
    boite('Lit_houille', (0, 63, 92), (52, 44, 8), 'charbon', 3.)
    for k in range(16):
        c = V((rg.uniform(-21,21), rg.uniform(46,81), rg.uniform(94,97.5))); r = rg.uniform(3.2,5.2)
        tour('Houille', [(0,-r*.7), (r,-r*.1), (r*.55,r*.7), (0,r*.8)], repere(c, (rg.uniform(-1,1), rg.uniform(-1,1), 1)), 'charbon', 5+int(rg.integers(0,2)))
    tige((-8, 66, 66), (-8, 29, 80), 5., 'tole_rouillee', 'Goulotte_vis', 12)
    for t in (.12, .5, .9): p = V((-8,66,66)).lerp(V((-8,29,80)), t); anneau('Bride_vis', p, V((0,-37,14)), 4.6, 6.2, 1.6, 'fer_noir', n=12)
    pig = disque('Roue_vis', (-8, 68, 65.3), V((0,37,-14)), 5.4, 1.8, 'bronze', n=14); 
    tube([(-13, 68, 65), (-13, YV, 52), (-13, YV, ZA+4)], .7, 'acier', 'Tringle_vis', 6, 6)
    tige((10, 36, 50), (10, 96, 50), 1., 'acier', 'Tringle_grille'); tige((10, 96, 50), (14, 101, 64), 1., 'acier', 'Levier_grille'); disque('Boule', (14,101,65), UZ, 2.2, 3, 'laiton', n=8)
    # bâche de croupe : 300 L, cerclée
    tour('Bache', [(0,-33), (20,-33), (25,-30), (26,-28), (26,28), (25,30), (20,33), (0,33)], repere((0, 178, 89), UX), 'peinture_rouge', 24)
    for x in (-20, 0, 20):
        anneau('Cercle_bache', (x, 178, 89), UX, 25.5, 27, 3, 'fer_noir', n=18)
        tetes([V((x, 178+27*math.cos(a), 89+27*math.sin(a))) for a in np.radians([20, 65, 110, 155])], UZ, .8, 'bronze')
    for x in (-24, 24): plaque('Selle_bache', [[(160,60), (196,60), (192,74), (178,68), (164,74)]], 5, cadre_yz(x), 'fonte', .5)
    tour('Bouchon', [(0,0), (7,0), (7,4), (8.2,4.6), (8.2,7), (0,8)], repere((12, 178, 114), UZ), 'laiton', 12); tige((1,178,120), (23,178,120), .9, 'laiton', 'Barrette')
    tube([(-22, 196, 74), (-30, 196, 66), (-32, 100, 66), (-31, 40, 66), (-28, 20, 82)], 1.7, 'cuivre', 'Alimentation', 8, 8)
    robinet((-32, 130, 66), UY, -UX, 1.7)
    # multiplicateur 10:1 : deux pistons étagés
    tour('Multiplicateur', [(0,0), (9,0), (9,20), (10,21), (10,23), (4,24), (4,38), (5,39), (5,42), (0,42)], repere((-22, 100, 70), UY), 'bronze', 16)
    couronne_vis(repere((-22, 99.8, 70), -UY), 6.5, 6, .8)
    boite('Berceau_mult', (-27, 112, 62), (16, 14, 4), 'fonte', .5)
    plaque_id((0, 204., 92), UY, [('COLM 11', 4.), ('AU LIVRET DE LA CIE', 2.2)], 30, 13)

# ================= tablier avant : coffre de vis de rechange, clé à carré, tampons roulés, burette
with pris(CAISSE):
    boite('Coffre_vis', (17, -82, 72), (24, 38, 18), 'peinture_noire', 1.2)
    for y in (-96, -68): boite('Ferrure_coffre', (17, y, 72.3), (25, 2.4, 19), 'laiton_mat', 0)
    for x, y, a in ((11,-90,.2), (18,-85,-.5), (21,-73,-1.3), (14,-76,2.0)):
        tige((x, y, 81.6), (x+6*math.cos(a), y+6*math.sin(a), 82.4), 1.2, 'acier', 'Vis_rechange'); disque('Tete_vis', (x, y, 81.8), V((math.cos(a), math.sin(a), .1)), 2.2, 2, 'acier', 0, 4)
    tige((-19, -116, 65), (-10, -62, 65), 1.5, 'acier_poli', 'Cle_carre', 8); tige((-22, -61, 65), (2, -65, 65), 1.3, 'acier', 'Cle_travers', 8)
    for k, (y, rr) in enumerate(((-108, 9), (-88, 8), (-71, 6.5))):
        tour('Tampon_roule', [(2,-9), (rr,-9), (rr,9), (2,9), (2,-9)], repere((-14+k*1.5, y, 63+rr), UX), 'toile', 10)
        for x in (-19, -9): anneau('Sangle_tampon', (x+k*1.5, y, 63+rr), UX, rr-.3, rr+.6, 2, 'fer_noir', 0, 10)
    tour('Burette', [(0,0), (5,0), (5,9), (2,11), (1.6,13), (0,13)], repere((16, -112, 63), UZ), 'cuivre', 10); tube([(16, -112, 75), (16, -118, 79), (16, -124, 79)], .7, 'laiton', 'Bec_burette', 6, 2)

# ================= proue : bouclier percé à trois pans, plaque, regard et aiguille d'écoute
def pan_bouclier(nom, x0, y0, x1, y1, trous, mat, fente=None):
    a, b = V((x0,y0,0)), V((x1,y1,0)); l = (b-a).length; u = (b-a)/l; n = u.cross(UZ)
    F = base3((a+b)/2+V((0,0,84)), u, n); H = [rectangle(l, 88, 4)]
    if trous:
        for j, v in enumerate(np.arange(-34, 30, 7.6)):
            for k in np.arange(-l/2+6.5+3.8*(j % 2), l/2-5, 7.6):
                if fente and fente(k, v): continue
                H.append(cercle(k, v, 2.1, 7))
    plaque(nom, H, 1.6, F, mat, 0)
    for v in (-41, 41): fer([F@V((-l/2+1, v, .9)), F@V((l/2-1, v, .9))], 4.4, 1.2, 'fer_noir', 'Lisse_bouclier', haut=F.to_3x3()@UY)
    tetes([F@V((k, v, 1.6)) for v in (-41, 41) for k in np.arange(-l/2+4, l/2-2, 8.5)], F.to_3x3()@UZ, 1.0, 'bronze')
    return F
with pris(CAISSE):
    pan_bouclier('Bouclier', -34, -207, 34, -207, True, 'peinture_rouge', lambda k, v: v < -16 or v > 17 or abs(k-14) < 17 and v > -8)
    Fd = pan_bouclier('Aile_d', -62, -188, -34, -207, True, 'peinture_rouge')
    Fg = pan_bouclier('Aile_g', 34, -207, 62, -188, True, 'peinture_rouge')
    for x in (-34, 34): tige((x, -207.4, 40), (x, -207.4, 128), 2., 'fer_noir', 'Montant_bouclier', 8)
    for s in (1,-1):
        tube([(s*30, -205, 100), (s*33, -182, 62)], 1.8, 'fer_noir', 'Jambe_bouclier'); tube([(s*33, -186, 62), (s*33, -206, 56)], 2.4, 'fer_noir', 'Patte_bouclier')
    # plaque émaillée de la compagnie
    boite('Plaque_fuite', (0, -208.6, 55), (66, 2, 26), 'peinture_creme', .8)
    for t, z, m, h in (('FUITE : PLACE.', 60.5, 'encre_rouge', 8.6), ('CORPS FROID : VEILLEUR.', 48.8, 'encre', 5.6)):
        o = texte(t, base3((0, -209.61, z), UX, -UY), h, m, .05); o.data.offset = h*.018
    for x in (-30.5, 30.5): vis((x, -209.6, 55), -UY, 1.1, 'bronze')
    # regard à paupière : gros hublot grillagé sous une visière de fer
    E = V((-17, -208, 105))
    tour('Regard', [(12,-2), (15.5,-1.5), (15.5,4), (13.6,6), (11.4,5), (10.8,1.5), (0,1.5)], repere(E, -UY), 'laiton', 24)
    disque('Lentille', E+V((0,-2.2,0)), -UY, 10.9, 1.8, 'verre_ambre', .7, 20); PRUN = pivot('prunelle', E+V((0,-3.3,0)), CAISSE)
    with pris(PRUN):
        anneau('Iris', E+V((0,-3.2,0)), -UY, 4.8, 7.4, 1.4, 'fer_noir', .4, 14); disque('Prunelle', E+V((0,-3.4,0)), -UY, 5., 1.4, 'lueur', n=12)
    for x in (-5, 5): tige(E+V((x,-5.5,-12.4)), E+V((x,-5.5,12.4)), .7, 'fer_noir', 'Barreau_regard')
    couronne_vis(repere(E+V((0,-5.4,0)), -UY), 14.2, 9, .8)
    a_ = np.linspace(-.05, math.pi+.05, 12)
    PV = [E+V((17.5*math.cos(a), y, 17.5*math.sin(a)*z+dz+e)) for e in (0, 1.4) for y, z, dz in ((1,1,0), (-13,.82,-1.5)) for a in a_]
    FV = [[i, i+1, 13+i, 12+i] for i in range(11)]
    PAUP = pivot('paupiere', E, CAISSE)
    for s in (1,-1): disque('Axe_paupiere', E+V((s*16.6,0,0)), UX, 2.6, 4.4, 'bronze', .5, 8)
    vl = maillage('Visiere', PV, [f[::-1] for f in FV]+[[k+24 for k in f] for f in FV]+[[12+i, 13+i, 37+i, 36+i] for i in range(11)], 'fer_noir')
    jv = tube([E+V((17.5*math.cos(a), -13, 14.35*math.sin(a)-1.5)) for a in a_], .9, 'laiton', 'Jonc_visiere', 6, 1.)
    attacher([vl, jv], PAUP)
    # aiguille d'écoute : grand cadran à membrane
    tour('Boitier_ecoute', [(0,-2), (15.5,-2), (15.5,3), (14,5), (0,5)], repere((14, -208, 104), -UY), 'laiton', 24)
    cadran(repere((14, -212.4, 104), -UY), 13.5, 10, 7, 6.5, 30, animer=(.05, 5))
    tube([(14, -208, 119), (20, -208, 130), (38, -204, 134), (44, -198, 134)], 1.6, 'laiton', 'Tube_ecoute', 8, 5)

# ================= cornet Ø 500 sur pivot
PC = V((46, -196, 134))
with pris(CAISSE):
    tube([(52, -194, 100), (46, -196, 112), (46, -196, 134)], 2.4, 'fer_noir', 'Potence_cornet', 8, 4); disque('Crapaudine', PC+V((0,0,-1)), UZ, 4.6, 5, 'bronze', n=12)
CORNET = pivot('cornet', PC, CAISSE)
with pris(CORNET):
    d = V((.12, -1, .1)).normalized(); b = PC+V((0,0,19))
    tige(PC, b+V((0,0,-3)), 2.0, 'acier_poli', 'Axe_cornet', 8)
    disque('Membrane', b+d*-2, d, 7.4, 8, 'bronze', 1.4, 16); couronne_vis(repere(b+d*-6.2, -d), 5.6, 6, .7)
    tour('Pavillon', [(3.4,0), (4.2,9), (6.4,18), (11,25), (18,30), (24,32), (25.4,33), (24,34), (17,31), (10,26), (5.4,19), (3,9), (2.4,0)], repere(b, d), 'laiton', 28)
    anneau('Jonc', b+d*33, d, 23.6, 25.8, 1.8, 'laiton_mat', .6, 28)
    for z, r in ((8, 4.6), (17, 6.8)): anneau('Bague', b+d*z, d, r-1.2, r, 2.4, 'bronze', n=14)
    tige(b+d*24+V((0,0,-17)), PC+V((0,0,6)), .8, 'fer_noir', 'Contrefiche_cornet')

# ================= cloche Ø 350 : came à deux bosses, tringle, marteau
CL = V((-38, -172, 160))
with pris(CAISSE):
    tube([(-33, -160, 60), (-38, -150, 80), (-38, -150, 190), (-38, -172, 196), (-38, -172, 181)], 2.8, 'fer_noir', 'Potence_cloche', 8, 12)
    tube([(-38, -150, 165), (-38, -163, 193)], 1.3, 'fer_noir', 'Volute'); tetes([V((-38, -153, z)) for z in (90, 120, 150)], -UY, 1.2)
    tour('Cloche', [(17.5,-14), (17,-12), (13.6,-6), (11.4,4), (10.4,11), (7,15.5), (0,17), (0,14.6), (6,13), (8.6,9), (9.6,3), (11.6,-6), (15,-12), (17.5,-14)], repere(CL, UZ), 'bronze', 28)
    tour('Anse', [(0,16), (3.6,16), (3.6,19), (2,20), (2,23), (0,23)], repere(CL, UZ), 'acier', 10)
    anneau('Point_de_frappe', CL+V((0,0,-9.5)), UZ, 14.6, 15.7, 3.6, 'acier_poli', .4, 28)
    cam = plaque('Came', [[((6.5+4.5*abs(math.cos(a))**5)*math.cos(a), (6.5+4.5*abs(math.cos(a))**5)*math.sin(a)) for a in np.linspace(0, 2*math.pi, 40, endpoint=False)]], 4.4, repere((-24, YAV, ZA), UX), 'acier', .5)
    rotor(cam, W)
    boite('Guide_tringle', (-24, YAV, 70), (8, 9, 5), 'bronze', .8); tige((-33, YAV, 70), (-25, YAV, 70), 1.6, 'fer_noir')
    tg = tige((-24, YAV, 54), (-24, YAV, 136), 1.0, 'acier_poli', 'Tringle', 8); gal = disque('Galet', (-24, YAV, 54), UX, 3., 3.4, 'bronze', n=10)
    attacher(gal, piston(tg, 4.4, 2*W, 0.))
    boite('Chape_marteau', (-31, -147, 140), (14, 5, 8), 'fonte', .8)
MART = pivot('marteau_bras', (-38, -142, 140), CAISSE)
with pris(MART):
    ax = disque('Axe_marteau', (-31, -142, 140), UX, 3., 18, 'acier', n=10); osc = oscillant(ax, .09, 2*W, .5)
    with pris(osc):
        fer([(-38, -142, 140), (-38, -150, 146), (-38, -151, 150)], 3, 3, 'acier', 'Manche'); boite('Queue', (-25, -137, 138), (3, 12, 3), 'acier', .5)
        disque('Masse', (-38, -153.5, 151), V((0,-1,.25)), 3.6, 7, 'acier', 1., 12)

# ================= râteliers à colliers : deux éventails, douze diamètres
DIAM = [9, 11.5, 14, 17, 20, 25, 30, 35, 42, 50, 62, 70]
YC = [-150.]
for i in range(1, 12): YC.append(YC[-1]+.75*(DIAM[i-1]+DIAM[i])/2+2.)
def zrail(y): return float(np.interp(y, [-160,-90,-20,50,110,175], [139,150,163,172,174,167]))
def arc(c, r, a0, a1, n): return [c+V((0, r*math.cos(a), r*math.sin(a))) for a in np.linspace(a0, a1, n)]
def pave(nom, c, d, mat):
    h = np.array(d)/2; P = np.array([(x, y, z) for x in (-1,1) for y in (-1,1) for z in (-1,1)])*h+np.array(c)
    return maillage(nom, P, [[0,1,3,2], [4,6,7,5], [0,4,5,1], [2,3,7,6], [0,2,6,4], [1,5,7,3]], mat, lisse=30.)
def collier_serrage(c, D, w, i, s):
    R = D/2.; n = max(6, int(4+D*.13)); ep = 1.2 if D > 20 else .9
    for a0, a1 in ((math.radians(91.5), math.radians(266)), (math.radians(-86), math.radians(88.5))):
        balayage('Demi_lune', arc(c, R+ep/2, a0, a1, n), [(-ep/2,-w/2), (ep/2,-w/2), (ep/2,w/2), (-ep/2,w/2)], 'acier', haut=UX)
        if D >= 14: balayage('Tampon', arc(c, R-.5, a0+.08, a1-.08, n), [(-.7,-w*.36), (.7,-w*.36), (.7,w*.36), (-.7,w*.36)], 'toile', haut=UX)
        if D >= 30: balayage('Nervure', arc(c, R+ep+.8, a0+.1, a1-.1, n), [(-1.,-w*.2), (1.,-w*.2), (1.,w*.2), (-1.,w*.2)], 'peinture_rouge', haut=UX)
    top = c+V((0,0,R+1)); bot = c-V((0,0,R+1.2)); k = min(1., .35+D/50.)
    tige(top+V((-w/2-.8,0,0)), top+V((w/2+.8,0,0)), 1.6*k+.4, 'bronze', 'Charniere', 6)
    for d in (-1, 1): pave('Oreille', bot+V((0, d*(1.2+k), 0)), (w*.8, 1.8*k+.4, 4.4*k+1), 'acier')
    tige(bot+V((0, -4.6*k-1, 0)), bot+V((0, 4.6*k+1, 0)), .9*k+.2, 'fer_noir', 'Vis_collier', 4)
    if D >= 20:
        tetes([c+V((s*(w/2), R*math.cos(a)+.0, R*math.sin(a))) for a in np.radians([60, 120, 240, 300])], UX*s, .7, 'fer_noir')
        boite('Frappe', c+V((0, -R-ep-.6 if D >= 40 else -R-ep+.3, 0)), (w*.7, .9, min(9, D*.2)), 'laiton_mat', .2)
    if D >= 62 and s > 0:
        texte('%d' % (D*10), base3(c+V((s*0, -R-ep-1.05, 0)), V((-1,0,0)), -UY), 3.6, 'encre', .05)
COLS = []
for s in (1,-1):
    with pris(CAISSE):
        fer([(s*59, y, zrail(y)+1.2) for y in np.linspace(-160, 178, 18)], 3.4, 3.4, 'peinture_noire' if s > 0 else 'fer_noir', 'Arc_ratelier')
        for y, zb in ((-112, 62), (-4, 62), (92, 62), (168, 62)):
            tube([(s*34, y, 58), (s*44, y, 64), (s*44, y, zrail(y)-9), (s*59, y, zrail(y)+1)], 1.8, 'fer_noir', 'Potelet', 6, 6)
            couronne_vis(repere((s*35.2, y, 58), UX*s), 3., 4, .6, a0=.78)
        disque('Bout_arc', (s*59, -161, zrail(-160)+1.2), UY, 3.2, 3, 'laiton', n=10); disque('Bout_arc', (s*59, 179, zrail(178)+1.2), UY, 3.2, 3, 'laiton', n=10)
    for i, D in enumerate(DIAM):
        x = s*(66.5 if i % 2 else 52.); y = YC[i]; zr = zrail(y); zh = zr-3.6; w = min(13., 4.+D*.14)
        with pris(CAISSE):
            tige((s*59, y, zr+.5), (x+s*(1.8 if abs(x) > 59 else -1.8), y, zr+.5), 1.0, 'acier', 'Crochet', 4)
            tetes([V((s*60.9, y+3.2, zr+1.2))], UX*s, .9)
        if s > 0 and i == 8:        # ce collier est dans les mains : la peinture est restée claire sous lui
            with pris(CAISSE):
                anneau('Trace', (s*60.9, y, zr+1.2), UX, 0.2, 3.6, .5, 'peinture_creme', .1, 10)
                tube([(x, y, zr), (x, y+1, zr-7), (x, y, zr-11)], .35, 'acier', 'Goupille_pendante'); anneau('Boucle', (x, y, zr-12.4), UX, 1.1, 1.8, .6, 'laiton', .1, 8)
            continue
        p = pivot('col%d%s' % (i, 'g' if s > 0 else 'd'), (x, y, zr+.5), CAISSE); COLS.append((p, i, s))
        with pris(p):
            tige((x, y, zr+1), (x, y, zh-.5), .5, 'acier', 'Goupille', 4)
            collier_serrage(V((x, y, zh-D/2-2.2)), D, w, i, s)

# ================= tourelle de l'échelle, vérin de levée
XE, YE, ZE = -19., 150., 140.
with pris(CAISSE):
    for s in (1,-1):
        x = XE+s*27.5
        plaque('Chevalet', [[(120,58), (188,58), (158,146), (142,146)], [(133,66), (149,66), (149.5,112)], [(175,66), (156,66), (153,112)]], 3.4, cadre_yz(x), 'fonte', .6)
        couronne_vis(repere((x+s*1.8, YE, ZE), UX*s), 6, 6, .9)
        tetes([V((x+s*1.8, y, 62)) for y in (125, 136, 164, 178)], UX*s, 1.1, 'acier')
    tige((XE-32, YE, ZE), (XE+41, YE, ZE), 3.4, 'acier_poli', 'Axe_echelle', 12); graisseur((XE-32.5, YE, ZE), -UX, 1.4)
    for s in (1,-1): boite('Semelle_chevalet', (XE+s*27.5, 154, 60), (12, 72, 3), 'fer_noir', .4)
    boite('Chape_verin', (XE, 92, 66), (16, 12, 12), 'fonte', 1.4); tige((XE, 92, 60), (XE, 92, 66), 3, 'fonte')
ECH = pivot('echelle', (XE, YE, ZE), CAISSE)
verin((XE, 92, 73), (XE, 110, 205), 9.4, 4.6, .34, pivots=(CAISSE, ECH))
with pris(CAISSE): gaine_([(-22, 141, 70), (-27, 130, 78), (-25, 100, 82), (XE-5, 93, 79)], 1.1)

# ---- train de retenue : couronne calée sur l'axe de l'échelle -> pignon -> roue -> moulinet à ailettes qui freine la descente
def au(y, z, d, a): return (y-d*math.cos(math.radians(a)), z+d*math.sin(math.radians(a)))
A1 = (YE, ZE); A2 = au(YE, ZE, 2.*(24+12)/2, 62); A3 = au(*A2, .8*(32+12)/2, 172)
XG, XH = XE+35.5, XE+40.
R1 = base3((XG, A1[0], A1[1]), UY, UX); R2a = base3((XG, A2[0], A2[1]), UY, UX); R2b = base3((XH, A2[0], A2[1]), UY, UX); R3 = base3((XH, A3[0], A3[1]), UY, UX)
def phase(Ma, Mb, m, z1, z2, ph=0.):
    d = Ma.to_3x3().inverted()@(Mb.translation-Ma.translation); Mm, pm = engrener(Ma, m, z1, z2, math.atan2(d.y, d.x), ph); return Mm@Matrix.Rotation(pm, 4, 'Z'), pm
P1 = pivot('ret1', (XG, A1[0], A1[1]), CAISSE); P2 = pivot('ret2', (XG, A2[0], A2[1]), CAISSE); P3 = pivot('ret3', (XH, A3[0], A3[1]), CAISSE)
M2, ph2 = phase(R1, R2a, 2., 24, 12); M3, ph3 = phase(R2b, R3, .8, 32, 12)
with pris(P1):
    roue('Couronne_retenue', 2., 24, 3.6, R1, 'laiton', 0., bras=5, trou=3.3, moyeu=7., k=2); couronne_vis(repere((XG+2.2, YE, ZE), UX), 4.8, 5, .8)
with pris(P2):
    roue('Pignon_retenue', 2., 12, 4.4, M2, 'acier', 0., trou=1.7, k=2)
    roue('Roue_retenue', .8, 32, 2.6, R2b, 'laiton', 0., bras=4, trou=1.7, moyeu=4., k=2)
    tige((XE+29, A2[0], A2[1]), (XH+3.4, A2[0], A2[1]), 1.8, 'acier_poli', 'Arbre_retenue', 8); disque('Ecrou_retenue', (XH+3, A2[0], A2[1]), UX, 3.2, 2, 'laiton', .4, 6)
with pris(P3):
    roue('Pignon_moulinet', .8, 12, 3., M3, 'acier', 0., trou=1.3, k=2)
    tige((XE+29, A3[0], A3[1]), (XH+9, A3[0], A3[1]), 1.4, 'acier_poli', 'Arbre_moulinet', 8)
    disque('Moyeu_moulinet', (XH+6.5, A3[0], A3[1]), UX, 3.4, 4, 'bronze', .5, 8)
    for k in range(4):
        u = V((0, math.cos(k*math.pi/2+.5), math.sin(k*math.pi/2+.5))); c = V((XH+6.5, A3[0], A3[1]))
        tige(c+u*2, c+u*9, .8, 'acier', 'Bras_moulinet'); boite('Ailette', (0,0,0), (6, 9, .8), 'laiton', 0, Mx=base3(c+u*12.5, UX, u.cross(UX)))
with pris(CAISSE):
    ct = [(A1[0]+9, A1[1]-9), (A1[0]+9, A1[1]+6), (A3[0]+6, A3[1]+5), (A3[0]-4, A3[1]+7), (A2[0]-8, A2[1]+4), (A1[0]-10, A1[1]-9)]
    plaque('Platine_retenue', [ct, cercle(A1[0], A1[1], 3.3, 10)], 2.4, cadre_yz(XE+30), 'fonte', .4)
    tetes([V((XE+31.4, y, z)) for y, z in ((A1[0]+5, A1[1]-5), (A1[0]-6, A1[1]-5), (A3[0], A3[1]+2), (A2[0]-4, A2[1]+2))], UX, 1.1, 'acier')

def L(s, x, z): return V((XE+x, YE-s, z))      # point de l'échelle : s depuis le pivot vers l'avant
Z1 = 220.
with pris(ECH):
    for sg in (1,-1):
        x = sg*23.
        plaque('Talon', [[(YE+5,136), (YE+7,Z1+5), (YE-60,Z1+5), (YE-60,Z1-8), (YE-6,134)], [(YE-2,160), (YE-2,207), (YE-34,208)]], 2.6, cadre_yz(XE+x), 'peinture_noire', .5)
        anneau('Moyeu_talon', (XE+x, YE, ZE), UX, 3.4, 7.4, 6, 'bronze', .6, 16)
        tetes([V((XE+x+sg*1.4, y, z)) for y, z in ((YE+3,Z1-6), (YE-52,Z1), (YE-30,Z1), (YE+1,150))], UX*sg, 1.2, 'acier')
        H = [[(YE, Z1-6.5), (YE-292, Z1-6.5), (YE-292, Z1+6.5), (YE, Z1+6.5)]]
        for k in range(8): y0 = YE-20-k*32.5; H.append([(y0, Z1-2.8), (y0-11, Z1+2.8), (y0-26, Z1+2.8), (y0-15, Z1-2.8)])
        plaque('Montant_bas', H, 3.6, cadre_yz(XE+x), 'peinture_rouge', 0)
        for zz in (Z1+6.8, Z1-6.8): fer([L(2, x-sg*2.2, zz), L(290, x-sg*2.2, zz)], 4.6, 1.4, 'fer_noir', 'Aile_montant')
        tetes([L(s, x+sg*2., Z1) for s in range(14, 290, 22)], UX*sg, .9, 'fer_noir')
        boite('Butee', L(294, x, Z1+2), (6, 5, 14), 'bronze', 1.2)
    for s in (26, 70, 114, 158, 202, 246): tige(L(s, -23, Z1-3), L(s, 23, Z1-3), 1.5, 'fer_noir', 'Echelon_bas', 8)
    tige(L(58, -23, Z1-5), L(58, 23, Z1-5), 2.6, 'acier', 'Traverse_verin', 10); boite('Chape_haute', L(40, 0, Z1-9), (14, 9, 14), 'fonte', 1.2)
    boite('Gousset_verin', L(46, 0, Z1-6), (8, 16, 6), 'fonte', .8)
    tube([L(10, -26, Z1-9), L(280, -26, Z1-9)], 1., 'cuivre', 'Huile_bas'); 
    for s in (20, 130, 270): collier(L(s, -26, Z1-9), UY, 1.3, 'laiton'); tige(L(s, -26, Z1-9), L(s, -24, Z1-5), .6, 'laiton')
    gaine_([(XE-26, YE+12, 130), (XE-30, YE+14, 170), (XE-28, YE-2, 206), L(12, -26, Z1-9)], 1.1)
    # arbre de crémaillère : deux pignons z12, roue z24 menée par le moteur d'huile z12
    SP = 285.; ZP = 208.2
    for sg in (1,-1):
        boite('Palier_pignon', L(SP, sg*21.6, ZP+1), (2.6, 9, 11), 'bronze', .7); graisseur(L(SP+4.8, sg*21.6, ZP), -UY, .8)
    for sg in (1,-1):
        pg = plaque('Pignon_z12', _developpante(.8, 12, trou=1.4, k=2), 3.6, repere(L(SP, sg*16.6, ZP), UX), 'laiton', .2)
        pp = pivot('pig%d' % (sg+1), L(SP, sg*16.6, ZP), ECH); attacher(pg, pp)
    PIGS = [o for o in bpy.data.objects if o.name.startswith('pig') and 'os' in o]
    PARB = pivot('arbre_cre', L(SP, 0, ZP), ECH); PMOT = pivot('moteur_cre', L(SP, 0, ZP-14.4), ECH)
    M24 = repere(L(SP, 0, ZP), UX)
    with pris(PARB):
        roue('Roue_z24', .8, 24, 2.6, M24, 'laiton', 0., trou=1.6, bras=4, k=2)
        tige(L(SP, -23, ZP), L(SP, 23, ZP), 1.5, 'acier_poli', 'Arbre_pignons', 10)
    Mm, pm = engrener(M24, .8, 24, 12, math.atan2(*((M24.to_3x3().inverted()@V((0,0,-1))).yx)))
    with pris(PMOT): roue('Pignon_moteur', .8, 12, 3., Mm@Matrix.Rotation(pm, 4, 'Z'), 'acier', 0., trou=1., k=2)
    disque('Moteur_huile', L(SP, -7.5, ZP-14.4), UX, 7, 10, 'bronze', 1.4, 14); couronne_vis(repere(L(SP, -12.6, ZP-14.4), -UX), 5, 5, .7)
    tube([L(SP, -12, ZP-14.4), L(SP-4, -23, ZP-13), L(SP-12, -26, Z1-9)], .9, 'cuivre', 'Huile_moteur', 6, 3)
    for sg in (1,-1): tube([L(SP, -12 if sg < 0 else -3, ZP-20), L(SP, sg*23, ZP-14), L(SP, sg*23, Z1-6)], 1.3, 'fer_noir', 'Bras_moteur', 6, 4)

VOL = pivot('volee', (XE, YE, Z1), ECH)
with pris(VOL):
    for sg in (1,-1):
        x = sg*16.6
        H = [[(YE+12, Z1-5), (YE-302, Z1-5), (YE-302, Z1+5), (YE+12, Z1+5)]]
        for k in range(9): y0 = YE-4-k*32.5; H.append([(y0, Z1+2.2), (y0-11, Z1-2.2), (y0-26, Z1-2.2), (y0-15, Z1+2.2)])
        plaque('Montant_haut', H, 3.2, cadre_yz(XE+x), 'acier', 0)
        m = .8; pr = [(-math.pi*m*58, -3.4)]
        for i in range(116): u = math.pi*m*(i-58); pr += [(u+m*.35, -1.16*m), (u+m*1.05, m), (u+m*2.05, m), (u+m*2.75, -1.16*m)]
        pr += [(math.pi*m*58, -3.4)]
        C = plaque('Cremaillere', [pr[::-1]], 2.8, base3(L(141, x, 213.), UY, UX), 'acier', 0)
        if (C.matrix_world.to_3x3()@UY).z > 0: C.matrix_world = base3(L(141, x, 213.), -UY, UX)
        tetes([L(s, x+sg*1.7, Z1+3.8) for s in range(0, 300, 30)], UX*sg, .8, 'bronze')
    for s in (2, 48, 92, 136, 180, 224, 268): tige(L(s, -16.6, Z1+2.5), L(s, 16.6, Z1+2.5), 1.3, 'acier', 'Echelon_haut', 8)
    boite('Tete_echelle', L(302, 0, Z1), (41, 9, 9), 'fonte', 1.6); tetes([L(306.7, x, Z1) for x in (-16, -8, 8, 16)], -UY, 1.2, 'acier')
    tube([L(20, 12, Z1+7), L(298, 12, Z1+7)], .9, 'cuivre', 'Huile_haut')
    for s in (40, 170, 290): boite('Attache_huile', L(s, 14, Z1+6), (6, 3, 2.4), 'laiton', .3)

# ================= poignet (joint tournant) et les deux mains
YH = -182.; ZH = 217.; RH = 21.
POI = pivot('poignet', (XE, -158, Z1), VOL)
with pris(VOL):
    for sg in (1,-1): plaque('Joue_poignet', [capsule(9, 5.5, 4)], 2.4, base3((XE+sg*11, -152, Z1), -UY, UX), 'fonte', .5)
with pris(POI):
    tige((XE-14, -158, Z1), (XE+14, -158, Z1), 3., 'bronze', 'Axe_poignet', 12)
    for sg in (1,-1): disque('Joint_tournant', (XE+sg*14, -158, Z1), UX, 4.6, 3.6, 'laiton', .8, 14); couronne_vis(repere((XE+sg*16, -158, Z1), UX*sg), 2.8, 4, .5)
    boite('Paume', (XE, -167, ZH-1), (17, 14, 11), 'bronze', 2.4)
    tige((XE, -170, ZH), (XE, YH-9, ZH), 2.6, 'acier_poli', 'Charniere_mains', 10); disque('Ecrou', (XE, YH-9.5, ZH), UY, 3.6, 2.4, 'laiton', .5, 8)
    boite('Cylindre_mains', (XE, -166, ZH+8), (10, 10, 6), 'fonte', 1.5)
MAINS = []; CLES = []
for sg, nom in ((1,'main_g'), (-1,'main_d')):
    p = pivot(nom, (XE, YH, ZH), POI); MAINS.append((p, sg))
    c = V((XE, YH, ZH+RH+1.4))
    with pris(p):
        def arcx(r, a0, a1, n, y=0.): return [c+V((sg*r*math.sin(a), y, -r*math.cos(a))) for a in np.linspace(a0, a1, n)]
        balayage('Demi_lune_main', arcx(RH, .06, math.pi-.06, 15), [(-.8,-6), (.8,-6), (.8,6), (-.8,6)], 'acier', haut=UY)
        balayage('Tampon_main', arcx(RH-1.4, .12, math.pi-.12, 15), [(-.7,-4.6), (.7,-4.6), (.7,4.6), (-.7,4.6)], 'toile', haut=UY)
        for yy in (-5.2, 5.2): balayage('Nervure_main', arcx(RH+1.3, .1, math.pi-.1, 13, yy), [(-.7,-.8), (.7,-.8), (.7,.8), (-.7,.8)], 'fer_noir', haut=UY)
        # bras de la main : paume articulée et trois doigts qui enserrent la demi-lune
        yb = 0 if sg > 0 else 0
        tour('Phalange_base', [(0,-4.4), (4.4,-4.4), (4.4,4.4), (0,4.4)], repere((XE+sg*1.5, YH, ZH), UY), 'bronze', 12)
        poi = c+V((sg*(RH+9), 1, -5))
        fer([(XE+sg*2, YH+3, ZH), (XE+sg*16, YH+4, ZH-3.5), poi+V((0,3,-4)), poi], 5, 4.4, 'bronze', 'Bras_main', haut=UY)
        disque('Poignet_bronze', poi, UY, 5.4, 11, 'bronze', 1.4, 14); couronne_vis(repere(poi+V((0,-5.6,0)), -UY), 3.4, 5, .65)
        for k, yy in enumerate((-7., 0., 7.)):
            a = [1.15, 2.25, 1.35][k] if k != 1 else 2.15
            q = c+V((sg*(RH+3.4)*math.sin(a), yy, -(RH+3.4)*math.cos(a))); bout = c+V((sg*(RH+2.2)*math.sin(a+(.45 if a > 1.8 else -.45)), yy, -(RH+2.2)*math.cos(a+(.45 if a > 1.8 else -.45))))
            tube([poi+V((0, yy*.55, 0)), q+V((sg*2.4,0,0)), q], 1.7, 'acier', 'Doigt', 8, 2.5); tube([q, bout], 1.35, 'acier_poli', 'Bout_doigt', 8)
            disque('Phalange', q, UY, 2.4, 3, 'fer_noir', .5, 10)
        tube([(XE+sg*5, -168, ZH+9), poi+V((0,9,6)), poi+V((0,3,4))], .8, 'cuivre', 'Huile_main', 6, 4)
        # oreille haute, vis Ø 24 et clé à tête carrée menée à l'huile
        o = c+V((sg*3.6, 0, RH+2.2))
        boite('Oreille_main', o+V((0,0,-.4)), (5.4, 11, 4.4), 'acier', .8)
        tige(o+V((sg*2.4,0,0)), o+V((sg*6,0,0)), 1.2, 'fer_noir', 'Vis_M24', 8)
    pc = pivot(nom+'_cle', o+V((sg*7,0,0)), p); CLES.append((pc, sg))
    with pris(pc):
        boite('Cle_carree', o+V((sg*7,0,0)), (4.4, 4.4, 4.4), 'acier_poli', .6); tige(o+V((sg*8.5,0,0)), o+V((sg*11,0,0)), 1.4, 'acier', 'Queue_cle', 8)
        boite('Ergot', o+V((sg*10,0,0)), (1.4, 1.2, 6.4), 'laiton', .3)
    with pris(p):
        disque('Moteur_cle', o+V((sg*13.6,0,0)), UX, 3.8, 6, 'bronze', .9, 12)
        tube([o+V((sg*14,0,-2)), o+V((sg*15,0,-9)), poi+V((0,0,4))], 1.3, 'fer_noir', 'Porte_cle', 6, 4)

# ================= usure : cloques et plaques rapportées du côté de l'Artère (gauche), suie, coulures
with pris(CAISSE):
    rg = np.random.default_rng(31)
    for k in range(11):        # cloques sur l'aile gauche du bouclier
        t, v = (rg.choice((-1,1))*rg.uniform(13.5,15.5), rg.uniform(-6,38)) if k % 3 else (rg.uniform(-14,14), rg.uniform(31.5,38))
        p = Fg@V((t, v, .7)); n = Fg.to_3x3()@UZ; r = rg.uniform(.9,2.6)
        tour('Cloque', [(r,0), (r*.8,r*.28), (r*.4,r*.45), (0,r*.5)], repere(p, n), 'tole_rouillee' if k % 3 else 'fer_noir', 6)
    for k in range(10):        # cloques sur la bâche et la joue de soute
        a = rg.uniform(.1, 2.2); x = rg.uniform(3, 26); r = rg.uniform(.9,2.3)
        n = V((0, math.cos(a), math.sin(a))) if k % 2 else UX; p = V((x, 178, 89))+n*25.4 if k % 2 else V((27.8, rg.uniform(46,82), rg.uniform(68,104)))
        tour('Cloque', [(r,0), (r*.8,r*.28), (r*.4,r*.45), (0,r*.5)], repere(p, n), 'peinture_rouge' if k % 3 else 'tole_rouillee', 6)
    pl = plaque('Rustine', [[(-11,-9), (10,-11), (12,8), (-9,11)]], 1., Fd@Matrix.Translation((2, -18, 1.1)), 'tole_rouillee', .2)
    for dx, dz in ((-8,-7), (8,-8), (9,6), (-7,8)): vis(pl.matrix_world@V((dx,dz,.7)), pl.matrix_world.to_3x3()@UZ, 1.0, 'bronze')
    # matricules frappés et étiquette du soudeur
    plaque_id((-27.9, 66, 84), -UX, [('CROCHET 700 : SOUDEUR', 2.2), ('NON VENU. 14 TH/J', 2.2)], 30, 10)

# ================= lampes, émetteurs, ancres
lampe((0, -50, 92), 110., (1., .4, .12), 6., (0,-1,-.3), 140., parent=CAISSE, groupe='braise')
lampe((0, -20, 46), 25., (1., .3, .08), 2.5, parent=CAISSE, groupe='braise')
vapeur((19, 6, 281), (0,0,1), 1.2, .28, 1.6, 'fumee', 0., CAISSE)
vapeur((-12, -6, 229), (-.2,0,1), .5, .1, 2., 'vapeur', .3, CAISSE)
for s in (1,-1): vapeur((s*22, 68, 34), (s*.5,.3,-.6), .6, .1, 1.2, 'vapeur', 2*W, CAISSE)
vapeur((24, -40, 50), (0,0,-1), .3, .03, .3, 'goutte', .7, CAISSE)
vapeur((44, -200, 40), (0,0,-1), .4, .03, .2, 'goutte', 1.3, CAISSE)
vapeur((0, -12, 40), (0,0,-1), .25, .04, .3, 'braises', .4, CAISSE)
vapeur((0, -44, 112), (0,-.3,1), .4, .2, .4, 'chaleur', 0., CAISSE)
ancre('regard', (-17, -213, 104), (0,-1,0), parent=CAISSE)
for p, sg in MAINS: ancre('main', (XE+sg*(RH+6), YH, ZH+RH), (0,-1,0), parent=p, cote='gauche' if sg > 0 else 'droite')
for s in (1,-1):
    ancre('interaction', (s*72, 70, 120), (s,0,0), parent=CAISSE, action='collier')
    ancre('poste', (s*105, 60, 0), (-s,0,0), metier='porte-collier')

# ================= cycles
def pt(t, *cles):
    T = [c[0] for c in cles]; k = max(0, min(len(T)-2, int(np.searchsorted(T, t, 'right'))-1)); a, b = cles[k], cles[k+1]
    u = max(0., min(1., (t-a[0])/(b[0]-a[0]))); u = u*u*(3-2*u); return a[1]+(b[1]-a[1])*u
def echelle_(leve, ext, contre=None):
    tourner(ECH, x=-leve); placer(VOL, dy=-ext); tourner(POI, x=leve if contre is None else contre)
    tourner(P1, x=-leve); tourner(P2, x=leve*2); tourner(P3, x=-leve*2*32/12)
    ang = math.degrees(ext/4.8)
    for p in PIGS+[PARB]: tourner(p, x=ang)
    tourner(PMOT, x=-2*ang)
def mains(o):
    for p, sg in MAINS: tourner(p, y=sg*o)
def colliers(t, amp, k=1):
    for p, i, s in COLS: tourner(p, x=amp*(1.-i*.05)*onde(t, k, i*.137+(0 if s > 0 else .5)))
def oeil(ferme, dx=0., dz=0.):
    tourner(PAUP, x=ferme); placer(PRUN, dx=dx, dz=dz)
def repos(t):
    oeil(pt(t, (0,3), (.38,3), (.41,48), (.44,3), (.8,3), (.83,48), (.86,3), (1,3)), pt(t, (0,0), (.18,3), (.34,3), (.5,-3), (.8,-3), (1,0)), pt(t, (0,0), (.56,-1.5), (.8,-1.5), (1,0)))
    tourner(CAISSE, x=.18*onde(t, 1), y=.12*onde(t, 2, .1))
    tourner(CORNET, z=pt(t, (0,0), (.18,34), (.34,34), (.5,-20), (.56,-28), (.62,-24), (.8,-24), (1,0)), x=pt(t, (0,0), (.56,5), (.8,5), (1,0)))
    mains(27+5*onde(t, 1, .2)); colliers(t, .5); echelle_(0, 0)
cycle('repos', 6., repos)
def marche(t):
    oeil(15+2*onde(t, 2), 1.2*onde(t, 1), .5*onde(t, 4))
    tourner(CAISSE, x=1.*onde(t, 2)+.25*onde(t, 4, .15), y=1.1*onde(t, 1, .2)+.35*onde(t, 3))
    tourner(CORNET, x=2.4*onde(t, 2, .3), z=3*onde(t, 1))
    echelle_(.7+.7*onde(t, 2, .3), 0); mains(12+6*onde(t, 2, .4)); colliers(t, 4.8, 2)
cycle('marche', 1., marche, avance=1.)
def travail(t):     # 18 s : anticipation, dressage en 8 s en deux temps, ouverture, fermeture, serrage, repli
    leve = pt(t, (0,0), (.03,-.8), (.24,41.5), (.27,39.6), (.3,40), (.86,40), (.985,-.6), (1,0))
    ext = pt(t, (0,0), (.09,0), (.27,160), (.3,154), (.33,158), (.46,292), (.48,288), (.5,290), (.83,290), (.95,0), (1,0))
    echelle_(leve, ext)
    oeil(pt(t, (0,3), (.05,-10), (.24,-10), (.34,6), (.55,30), (.79,30), (.86,0), (.9,45), (.93,3), (1,3)), pt(t, (0,0), (.1,-3), (.86,-3), (1,0)), pt(t, (0,0), (.1,2.5), (.83,2.5), (1,0)))
    mains(pt(t, (0,27), (.3,27), (.46,42), (.52,42), (.57,-1.5), (.59,0), (.79,0), (.84,34), (.95,27), (1,27)))
    v = pt(t, (0,0), (.6,0), (.68,1080), (.7,1080), (.77,1440), (1,1440))
    for p, sg in CLES: tourner(p, x=sg*v)
    tourner(CAISSE, x=pt(t, (0,0), (.04,.4), (.24,-.7), (.3,-.5), (.48,-1.), (.5,-.7), (.57,-1.2), (.6,-.8), (.83,-.8), (.97,0), (1,0)), y=pt(t, (0,0), (.57,0), (.6,.5), (.65,-.4), (.7,.4), (.76,-.3), (.8,0), (1,0)))
    tourner(CORNET, z=pt(t, (0,0), (.1,-30), (.86,-30), (1,0)), x=pt(t, (0,0), (.1,-14), (.86,-14), (1,0)))
    colliers(t, 1.0, 6)
cycle('travail', 18., travail)
def parle(t):
    oeil(pt(t, (0,3), (.15,-10), (.3,-10), (.36,25), (.42,-8), (.8,-6), (1,3)), pt(t, (0,0), (.15,-3), (.8,-3), (1,0)))
    tourner(CORNET, z=pt(t, (0,0), (.15,-38), (.8,-34), (1,0)), x=pt(t, (0,0), (.2,-8), (.35,4), (.5,-8), (.65,4), (1,0)))
    mains(pt(t, (0,27), (.2,38), (.3,0), (.38,24), (.46,0), (.7,30), (1,27)))
    tourner(MART, x=pt(t, (0,0), (.52,0), (.58,-14), (.62,6), (.68,-14), (.72,6), (.8,0), (1,0)))
    tourner(CAISSE, x=.5*onde(t, 2)); colliers(t, 1.2, 2); echelle_(0, 0)
cycle('parle', 3., parle)
def froid(t):
    oeil(44+4*onde(t), 0, -2.2); echelle_(-.6, 0, 9); mains(2+.6*onde(t)); tourner(CORNET, z=46, x=17+.8*onde(t)); tourner(CAISSE, x=.12*onde(t))
    colliers(t, .2)
cycle('froid', 9., froid)

exporter(dict(titre='Colmateuse', resume="Voiture d'urgence de la Fonderie : chaudière toujours allumée, vingt-trois colliers aux flancs, échelle à deux mains, cloche qui dit son allure.",
    fiche='docs/bestiaire/rouleurs/colmateuse.md', metier='colmater les fuites de l Artère'), taille=(150, 440, 280), tolerer=('Graduation',))
