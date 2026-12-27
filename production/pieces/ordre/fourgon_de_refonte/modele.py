"""Fourgon de refonte (BES-ORD-FOUR), « le Tiède ». Un long coffre noir voûté sur six roues ferrées, poli comme un corbillard, chaudière au nez, tout l'arrière en bouche.
Énergie : charbon de soute -> foyer au nez, chaudière à 10 bar -> deux cylindres à coulisse (manivelles à 90 degrés) -> pignon z16, intermédiaire z32, roue z48 (module 8) sur l'essieu central
-> chaînes vers les essieux avant et arrière. Essieu arrière -> boîte à peigne (z40/z40, module 4). Prise de tablier : pignon z12 -> roue z72 (module 4) sur l'axe de bascule.
Porte : deux chaînes sans fin, arbre haut commun, contrepoids, frein à sabot. Perte : fumée, cendrier, flancs tièdes. Entretien : soupape plombée, trappe de soute, purge, graisseurs.
travail : la porte monte, le tablier sort, se pose au pavé, la bande avale, le fléau pèse, la frappeuse frappe, le tablier rentre, la porte tombe."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('fourgon_de_refonte', 'vehicule', tol=.34)
V = V3
import base, meca
# ---------------- quincaillerie et chaînes allégées (budget véhicule)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*2*np.pi/4; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3], np.c_[.62*r*np.cos(a), .62*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    if Vv: return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=70.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.3, mat, .8, 'Vis_couronne')
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.3, mat, .85, 'Vis')
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (0,r*2.6)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .012; return o
base.texte = meca.texte = texte; base.rivets = rivets
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
_pl = meca.plaque
meca.plaque = lambda nom, c, ep, Mx, mat, biseau=.05: _pl(nom, c, ep, Mx, mat, 0. if nom.startswith(('Roue', 'Pignon')) else biseau)
_bx = boite
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if min(dims) >= 3.5: return _bx(nom, centre, dims, mat, biseau, Mx, sans)
    Mx = Mx or Matrix.Identity(4); h = V3(dims)/2; c = V3(centre)
    P = [tuple(Mx@(c+V3((i*h.x, j*h.y, k*h.z)))) for i in (-1,1) for j in (-1,1) for k in (-1,1)]
    return maillage(nom, P, [[0,1,3,2], [4,6,7,5], [0,4,5,1], [2,3,7,6], [0,2,6,4], [1,5,7,3]], mat, lisse=30.)
def prisme(Vv, Ff, poly, o, X, Y, Z, e0, e1, sauf=()):
    n = len(poly); k = len(Vv); Vv += [tuple(o+X*x+Y*y+Z*e) for e in (e0, e1) for x, y in poly]
    Ff += [[k+j, k+(j+1) % n, k+n+(j+1) % n, k+n+j] for j in range(n) if j not in sauf]+[[k+j for j in range(n-1, -1, -1)], [k+n+j for j in range(n)]]
_fl = flexible
def flexible(pts, r=.38, mat='fer_noir'): return _fl(pts, r, mat, pas=r*3.4)
def chaine(pts, pas=6., w=2., mat='fer_noir'):
    P = lissage(list(pts)+[pts[0]], 500); d = np.r_[0, np.cumsum([(b-a).length for a, b in zip(P, P[1:])])]; n = int(d[-1]/pas); n -= n % 2
    q = [V3([np.interp(t, d, [p[k] for p in P]) for k in range(3)]) for t in np.linspace(0, d[-1], n+1)]; ax = UX; Vv = []; Ff = []; Rv = []; Rf = []
    for i in range(n):
        a, b = q[i], q[i+1]; X = (b-a); L = X.length; X.normalize(); Y = ax.cross(X).normalized(); o = w/2 if i % 2 else w/2-.45; h = pas*.26
        for s in (1,-1): prisme(Vv, Ff, [(-h,-h), (L+h,-h), (L+h,h), (-h,h)], a, X, Y, ax, s*o-.2, s*o+.2, sauf=(1, 3))   # bouts noyés dans le maillon voisin : sans faces
        prisme(Rv, Rf, [(pas*.22*math.cos(u), pas*.22*math.sin(u)) for u in np.arange(3)*math.pi*2/3], a, X, Y, ax, -w/2-.5, w/2+.5)
    maillage('Chaine', np.array(Vv), Ff, mat, lisse=40.); maillage('Rouleaux', np.array(Rv), Rf, 'acier_poli', lisse=40.)
def pignon_chaine(p, axe, z, pas=6., ep=1.8, mat='acier', tours=0.):
    r = pas/2/math.sin(math.pi/z)
    L = [((r+k)*math.cos(2*math.pi*(i+a)/z), (r+k)*math.sin(2*math.pi*(i+a)/z)) for i in range(z) for a, k in ((-.34,-.22*pas), (-.12,.28*pas), (.12,.28*pas), (.34,-.22*pas))]
    o = plaque('Pignon_chaine', [L]+[cercle(r*.55*math.cos(a), r*.55*math.sin(a), r*.24, 6) for a in np.arange(3)*math.pi*2/3], ep, repere(p, axe), mat, 0.)
    return (rotor(o, tours) if tours else o), r

# ---------------------------------------------------------------- outils locaux
def XZ(y): return Matrix(((1,0,0,0), (0,0,-1,y), (0,1,0,0), (0,0,0,1)))          # plan de face : X, Z ; normale -Y
def YZ(x, s=1): return base3((x,0,0), (0,s,0), (s,0,0))                              # plan de flanc : local x = s*Y, y = Z ; normale s*X
def GX(y, z, x): return base3((x,y,z), UY, UX)                                       # roue d'axe X, angle compté de +Y vers +Z
def anneau(nom, c, axe, r0, r1, ep, mat, b=.4, n=None):
    return tour(nom, [(r0,-ep/2), (r1-b,-ep/2), (r1,-ep/2+b), (r1,ep/2-b), (r1-b,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def disque(nom, c, axe, r, ep, mat, b=.4, n=None):
    return tour(nom, [(0,-ep/2), (r-b,-ep/2), (r,-ep/2+b), (r,ep/2-b), (r-b,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def bar(a, b, r, mat='fer_noir', n=5, nom='Tige'): a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, 4 if r < 1.3 else n)
def jonc(pts, r=.9, mat='laiton', n=5, nom='Jonc'): return tuyau(nom, [V(p) for p in pts], r, mat, lisse=False, n=n)
def tetes(pts, n, r=1.0, mat='bronze'): return rivets([V(p) for p in pts], [V(n)]*len(pts), r, mat)
def ligne(a, b, n, pas, r=1.0, mat='bronze'): return rivets_ligne(a, b, V(n), pas*1.75, r*1.15, mat)
W = 1./(2*math.pi*36*.01)                              # tours/s des roues à 1 m/s

# ---------------------------------------------------------------- pivots
CAISSE = pivot('caisse', (0, 0, 56))

# ================================================================ roues ferrées, essieux, transmission (non suspendus)
YAV, YC, YAR, ZA = -218., -8., 185., 36.
def roue_route(y, s, k):
    c = V((s*96, y, ZA)); F = repere(c, UX)
    m = tour('Moyeu', [(0,-6.5), (5,-6.5), (6,-5), (9,-4.4), (9,4.4), (6,5), (5,6.5), (0,6.5)], F, 'fonte', 10); r = rotor(m, W)
    with pris(r):
        tour('Bandage', [(32.8,-4.2), (35,-4.6), (36,-3.4), (36,3.4), (35,4.6), (32.8,4.2), (32.8,-4.2)], F, 'acier', 22)
        tour('Jante', [(28.6,-3.2), (32.9,-3.8), (32.9,3.8), (28.6,3.2), (28.6,-3.2)], F, 'fer_noir', 18)
        tour('Filet', [(29.6,3.3), (30.6,4.2), (31.4,3.6)] if s > 0 else [(31.4,-3.6), (30.6,-4.2), (29.6,-3.3)], F, 'laiton', 24)
        for i in range(10):
            a = 2*math.pi*i/10+k*.37; d = V((0, math.cos(a), math.sin(a)))
            tuyau('Rai', [c+d*7, c+d*18, c+d*29.4], 1.9, 'fer_noir', lisse=False, rayons=[1.25, 1.0, .85], n=5)
        tetes([F@V((34.3*math.cos(a), 34.3*math.sin(a), s*4.6)) for a in np.arange(10)*2*math.pi/10+k*.2], UX*s, 1.1, 'acier_poli')
        anneau('Frette', c+UX*s*5.6, UX, 4.6, 8.2, 1.6, 'laiton', .3, 16); couronne_vis(repere(c+UX*s*6.3, UX*s), 6.6, 6, .75, 0., 'acier')
        tour('Chapeau', [(4.4,0), (4.4,1.6), (3,3.2), (1.2,3.8), (0,3.9)], repere(c+UX*s*6.4, UX*s), 'laiton', 10)
for k, y in enumerate((YAV, YC, YAR)):
    for s in (1,-1): roue_route(y, s, k+(s > 0)*3)
    bar((-99, y, ZA), (99, y, ZA), 3.4, 'acier_poli', 10, 'Essieu')

# réduction : roue 48 sur l'essieu central, intermédiaire 32, pignon 16 sur le vilebrequin (module 8 mm)
M8 = .8; A0 = GX(YC, ZA, 68); am = math.radians(171)
B1, ph1 = engrener(A0, M8, 48, 32, am); am2 = math.radians(176)
roue('Roue_essieu_48', M8, 48, 4.4, A0, 'laiton', W, trou=3.4, bras=5)
B1r = B1@Matrix.Rotation(ph1, 4, 'Z'); roue('Roue_intermediaire_32', M8, 32, 4.4, B1r, 'laiton_mat', -W*1.5, trou=2.2, bras=4)
B2, ph2 = engrener(B1, M8, 32, 16, am2, ph1); WC = W*3
roue('Pignon_vilebrequin_16', M8, 16, 5.2, B2@Matrix.Rotation(ph2, 4, 'Z'), 'acier', WC, trou=2.2)
CY, CZ = B2.translation.y, B2.translation.z
bar((62, B1.translation.y, B1.translation.z), (74, B1.translation.y, B1.translation.z), 2.2, 'acier_poli')
bar((-64, CY, CZ), (75, CY, CZ), 2.4, 'acier_poli', 10, 'Vilebrequin')
# deux manivelles à 90 degrés, coulisses (mouvement exactement sinusoïdal), cylindres de 140
RM = 7.5
for s, ang, ph in ((1, math.pi/2, 0.), (-1, 0., .75)):
    x = s*50.; c = V((x, CY, CZ))
    d = disque('Plateau', c, UX, 11, 3.4, 'fonte', .6, 24); r = rotor(d, WC)
    pm = c+V((0, RM*math.cos(ang), RM*math.sin(ang)))
    with pris(r):
        bar(pm, pm+UX*s*6.5, 1.7, 'acier_poli', 10, 'Maneton'); anneau('Galet', pm+UX*s*4.6, UX, 1.6, 2.8, 3.2, 'bronze', .3, 12)
        boite('Contrepoids', (0,0,0), (4.2, 7, 4), 'fer_noir', 1.2, Matrix.Translation(c)@Matrix.Rotation(ang+math.pi/2, 4, 'X')@Matrix.Translation((0, 0, -0))@Matrix.Translation((0,6.6,0)))
    xc = x+s*4.8
    cad = plaque('Coulisse', [rectangle(9.6, 25, 4), rectangle(5.8, 20, 2.8)], 2.4, base3((xc, CY, CZ), -UY, -UX), 'acier')
    p = piston(cad, 2*RM, WC, ph)
    with pris(p):
        bar((xc, CY-4.5, CZ), (xc, CY-44, CZ), 1.6, 'acier_poli', 8, 'Tige_piston'); bar((xc, CY+4.5, CZ), (xc, CY+22, CZ), 1.6, 'acier_poli', 8, 'Queue')
    yc = CY-51
    tour('Cylindre', arrondir([(0,-19), (8,-19), (9.6,-18), (9.6,-15.5), (7,-15), (7,15), (9.6,15.5), (9.6,18), (8,19), (0,19)], .5), repere((xc, yc, CZ), UY), 'fer_noir', 14)
    for dy in (-15, 15): anneau('Cercle_cyl', (xc, yc+dy*.9, CZ), UY, 7, 8.2, 1.4, 'laiton', .2, 18)
    couronne_vis(repere((xc, yc+19.2, CZ), UY), 7.4, 6, .8); couronne_vis(repere((xc, yc-19.2, CZ), -UY), 6, 6, .8)
    tour('Presse_etoupe', [(3.2,0), (3.2,2.4), (2.2,3), (1.6,3)], repere((xc, yc+19, CZ), UY), 'laiton', 8)
    boite('Guide', (xc, CY+19, CZ), (6, 4, 7), 'bronze', .8); bar((xc, CY+19, CZ), (xc, CY+19, 55), 1.5)
    boite('Patte_cyl', (xc-s*7, yc, CZ+5), (13, 14, 4), 'fonte', .8); bar((s*36, yc, 56), (xc-s*9, yc, CZ+5), 2.4)
    boite('Palier_vil', (s*40, CY, 49), (6, 9, 17), 'bronze', 1); graisseur((s*40, CY, 57.6), UZ, 1.0)
    conduite([(s*36, -150, 80), (s*44, -150, 66), (xc, yc-10, CZ+13), (xc, yc-10, CZ+7)], 2.2, 'cuivre', coude=5)
    conduite([(xc, yc+10, CZ+7), (xc, yc+10, CZ+11), (s*30, yc+10, 62), (s*30, -150, 72)], 2.6, 'fer_noir', coude=4)
    vapeur((xc, yc-18, CZ-8), (s*.4, -.3, -1), debit=.35, taille=.08, vitesse=1.2, rythme=1.3)

# chaînes : droite (x<0) vers l'avant, gauche (x>0) vers l'arrière
RS = 7./2/math.sin(math.pi/12)
for x, ya, yb in ((-76, YAV, YC), (76, YC, YAR)):
    for y in (ya, yb):
        pignon_chaine((x, y, ZA), UX, 12, pas=7., ep=1.8, mat='acier', tours=W); anneau('Moyeu_chaine', (x, y, ZA), UX, 3.2, 6, 5, 'fonte', .5, 12)
    t = np.linspace(0, math.pi, 7)
    pts = [(x, yb+RS*math.sin(a), ZA+RS*math.cos(a)) for a in t]+[(x, (ya+yb)/2, ZA-RS+.6)]+[(x, ya-RS*math.sin(a), ZA-RS*math.cos(a)) for a in t]+[(x, (ya+yb)/2, ZA+RS-.6)]
    chaine([V(p) for p in pts], pas=7., w=2.4, mat='fer_noir')

# boîte à peigne, à découvert sur le flanc gauche : un tour par tour de roue, par un train de trois roues de 48 (module 8) depuis l'essieu arrière
XG, M8 = 83., .8
A = GX(YAR, ZA, XG); B1, ph1 = engrener(A, M8, 48, 48, math.pi); B2, ph2 = engrener(B1, M8, 48, 48, math.pi, ph1)
roue('Roue_essieu_peigne_48', M8, 48, 4., A, 'laiton', W, trou=3.4, bras=5)
roue('Roue_renvoi_peigne_48', M8, 48, 4., B1@Matrix.Rotation(ph1, 4, 'Z'), 'bronze', -W, trou=2.2, bras=5)
roue('Roue_cylindre_48', M8, 48, 4., B2@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', W, trou=1.6, bras=5)
yr, yb = B1.translation.y, B2.translation.y
boite('Bras_train', (79.6, (YAR+yb)/2, ZA), (2, YAR-yb+10, 7), 'fer_noir', .6)
for y in (yr, yb): bar((77, y, ZA), (86, y, ZA), 1.8, 'acier_poli'); disque('Chapeau_train', (86, y, ZA), UX, 3.6, 2.4, 'laiton', .6, 10)
for y in (yr+12, yb+9): bar((79.6, y, ZA+2), (68, y, 62), 2.0)
cyl = tour('Cylindre_peigne', arrondir([(0,0), (4,0), (4,19), (0,19)], .3), repere((85, yb, ZA), UX), 'laiton', 18); r = rotor(cyl, W)
with pris(r):
    bar((84, yb, ZA), (107, yb, ZA), 1.2, 'acier_poli')
    for x in (86.2, 102.8): anneau('Joue_cylindre', (x, yb, ZA), UX, 3.6, 5.4, 1.4, 'laiton', .3, 16)
    rg = np.random.default_rng(4); Pp = []; Nn = []
    for i in range(48):
        a = rg.uniform(0, 2*math.pi); n = V((0, math.cos(a), math.sin(a))); Pp.append(V((87+i*.31, yb, ZA))+n*4.05); Nn.append(n)
    rivets(Pp, Nn, .42, 'acier_poli', 1.6, 'Picots')
boite('Sommier_peigne', (95.5, yb-11.4, ZA-4), (21, 5, 4), 'bronze', .8)
for i in range(18): boite('Lame', (87+i*.98, yb-6.2, ZA-2.6), (.7, 6.2, .5), 'acier_poli' if i not in (5, 6, 13) else 'fer_blanc', .06)
ligne((88, yb-11.4, ZA-1.9), (103, yb-11.4, ZA-1.9), UZ, 5, .9, 'laiton')
boite('Flasque', (107, yb-6, ZA+2), (2, 19, 13), 'fer_noir', .5); vis((108.2, yb, ZA), UX, 1.4, 'laiton')
jonc([(107, yb-12, ZA+5), (102, yb-12, ZA+22), (83, yb-12, 66)], 1.6, 'fer_noir', 6, 'Potence_peigne')

# ================================================================ châssis suspendu
with pris(CAISSE):
    for s in (1,-1):
        balayage('Longeron', [V((s*34, y, z)) for y, z in ((-296,66), (-250,57), (-140,57), (200,57), (262,57))], [(-2.6,-5), (2.6,-5), (2.6,5), (-2.6,5)], 'fer_noir')
        tetes([(s*36.8, y, 57) for y in np.arange(-240, 250, 34)], UX*s, 1.3)
        for y in (YAV, YC, YAR):
            for i in range(3):
                L = 30-i*7
                balayage('Lame_ressort', [V((s*34, y+t*L, 43.5-i*1.8+7*(t*L/30)**2)) for t in (-1,-.5,0,.5,1)], [(-3,-.85), (3,-.85), (3,.85), (-3,.85)], 'acier' if i != 2 else 'fer_noir')
            boite('Bride_ressort', (s*34, y, 40), (9, 7, 11), 'fonte', .8)
            for d in (-28, 28): bar((s*34, y+d, 49.5), (s*34, y+d*.95, 55), 1.4)
    for y in (-250, -150, -90, 30, 110, 240): bar((-36, y, 57), (36, y, 57), 2.6, 'fer_noir', 8, 'Traverse')
    # butoir avant : barre, deux tampons bagués, chasse-pierres
    boite('Butoir', (0, -301, 62), (150, 9, 13), 'fer_noir', 2); ligne((-70, -305.6, 62), (70, -305.6, 62), -UY, 14, 1.4, 'laiton')
    for s in (1,-1):
        tour('Tampon', arrondir([(0,0), (5,0), (5,6), (3.4,6.4), (3.4,9), (9,10), (9,13), (6,14.4), (0,14.8)], .5), repere((s*54, -304.6, 62), -UY), 'fer_noir', 16); anneau('Bague_tampon', (s*54, -311, 62), UY, 3.4, 5.6, 2, 'laiton', .4, 14)
        jonc([(s*70, -298, 57), (s*84, -296, 34), (s*96, -270, 14)], 2.0, 'fer_noir', 6, 'Chasse_pierres')
        bar((s*34, -296, 66), (s*48, -301, 62), 3)

# ================================================================ garde-boue laqués
with pris(CAISSE):
    for k, y in enumerate((YAV, YC, YAR)):
        for s in (1,-1):
            a0, a1 = (12, 168); pts = [V((s*97, y+44*math.cos(a), ZA+44*math.sin(a))) for a in np.radians(np.linspace(a0, a1, 13))]
            balayage('Garde_boue', pts, [(-.8,-8), (.8,-8), (2.2,0), (.8,8), (-.8,8)], 'fer_noir', haut=UX)
            jonc([p+V((s*8.2, 0, 0)) for p in pts], 1.0, 'laiton')
            for i in (2, 10):
                p = pts[i]; bar((s*34, p.y, 57), (p.x-s*4, p.y, p.z), 1.6)
            tetes([pts[i]+(pts[i]-V((s*97, y, ZA))).normalized()*2.2 for i in (1, 4, 8, 11)], UZ, 1.0, 'laiton')

# ================================================================ le coffre : voûte laquée noire
ZB, ZS, ZT, HW = 63., 150., 214., 84.
Y0, Y1 = -152., 260.
def profil(e=0., n=18):
    P = [(-HW+e, ZB+e), (-HW+e, 100), (-HW+e, ZS)]
    for t in np.linspace(math.pi, 0, n)[1:-1]:
        c, s = math.cos(t), math.sin(t); P.append(((HW-e)*math.copysign(abs(c)**(2/3), c), ZS+(ZT-ZS-e)*abs(s)**(2/3)))
    return P+[(HW-e, ZS), (HW-e, 100), (HW-e, ZB+e)]
def demi(z): return HW if z <= ZS else HW*max(0, 1-((z-ZS)/(ZT-ZS))**3)**(1/3)
def peau(y0, y1, e, mat, dedans=False, nom='Coque'):
    P = profil(e); m = len(P); Vv = [(x, y, z) for y in (y0, y1) for x, z in P]; F = [[i, (i+1) % m, m+(i+1) % m, m+i] for i in range(m)]
    if dedans: F = [f[::-1] for f in F]
    maillage(nom, np.array(Vv), F, mat, lisse=40.)
with pris(CAISSE):
    peau(Y0, Y1, 0, 'fer_noir'); peau(-10, Y1, 4.5, 'tole', True, 'Doublage')
    plaque('Fond_avant', [profil(0)], 3, XZ(Y0+1), 'fer_noir', .8)
    plaque('Cloison', [profil(2.5)], 2, XZ(-10), 'tole', 0.)   # au gabarit de la voûte
    OUV = [(-72,66), (72,66), (72,192), (64,201), (-64,201), (-72,192)]
    plaque('Cadre_bouche', [profil(-.6), OUV], 5, XZ(Y1), 'fer_noir', 1.0)
    jonc([(x*1.03, Y1+3, z+(2.4 if z > 100 else -1.6)) for x, z in OUV+OUV[:1]], 1.5, 'laiton', 6)
    boite('Plancher', (0, 125, 64), (162, 270, 3), 'plaque_sol', .4)
    boite('Seuil', (0, 261, 63.5), (146, 9, 4), 'bronze', 1)
    # cercles de la voûte : cornières à joncs, rivetées
    for y in (Y0+3, -62, 30, 122, Y1-6):
        pr = profil(-.6, 16); jonc([(x, y, z) for x, z in pr], 1.9, 'fer_noir', 6, 'Cercle_voute')
        for dy in (-4, 4):
            tetes([(x*1.004, y+dy, z+.3) for x, z in profil(0, 14)[2:-2:1]], UZ, .85, 'fer_noir')
        for x, z in ((HW, 70), (HW, 92), (HW, 122), (HW, 148)):
            for s in (1,-1): tetes([(s*(x+1.6), y, z)], UX*s, 1.5, 'laiton')
    # joncs de laiton longitudinaux : ceinture, naissance de voûte, bas de caisse
    for z, r in ((ZB+3, 2.0), (108, 1.1), (ZS-2, 1.6), (ZS+47, 1.0)):
        for s in (1,-1): jonc([(s*(demi(z)+.6), Y0+2, z), (s*(demi(z)+.6), Y1-2, z)], r, 'laiton' if z < 190 else 'laiton_mat', 6)
    # panneaux moulurés : filets en pans coupés, comme une voiture de deuil
    for s in (1,-1):
        for y0, y1 in ((-144, -70), (-54, 22), (38, 114), (130, 248)):
            if s < 0 and y0 == 130: y1 = 162
            for d, rr, mm in ((0, 1.0, 'laiton'), (5, .5, 'laiton_mat')):
                a, b, c, e = y0+d, y1-d, 114+d, 142-d
                jonc([(s*(HW+.3), y, z) for y, z in ((a+7,c), (b-7,c), (b,c+7), (b,e-7), (b-7,e), (a+7,e), (a,e-7), (a,c+7), (a+7,c))], rr, mm, 5, 'Filet')
    # écussons : la clef de la Fonderie, au milieu de chaque flanc
    for s in (1,-1):
        c = V((s*(HW+1.4), 76, 129))
        anneau('Ecusson', c, UX, 16, 20.5, 3, 'laiton', .8, 24); disque('Champ_ecusson', c-UX*s*.4, UX, 16.6, 1.6, 'email_blanc', .3, 24)
        anneau('Cle_flanc', c+UX*s*.9+UZ*7, UX, 3, 6, 1.4, 'fer_noir', .3, 12); boite('Tige_flanc', c+UX*s*.9-UZ*4, (1.4, 2.6, 17), 'fer_noir', .3)
        for dz in (-6.5, -11.5): boite('Dent_flanc', c+UX*s*.9+V((0, s*3.2, dz)), (1.4, 5, 2.4), 'fer_noir', .2)
        for a in np.arange(4)*math.pi/2+math.pi/4: vis(c+V((s*1.8, 18.3*math.cos(a), 18.3*math.sin(a))), UX*s, 1.2, 'fer_noir')
    # galerie du toit et fleurons : la bienséance
    for s in (1,-1):
        z = 204.5; x = s*(demi(z)-3)
        jonc([(x, Y0+8, z+11), (x, Y1-12, z+11)], 1.3, 'laiton', 8, 'Galerie')
        for y in np.linspace(Y0+8, Y1-12, 9):
            tour('Balustre', [(1.6,0), (.8,2), (1.5,5), (.7,8), (1.3,11), (0,12.2)], repere((x, y, z-1), UZ), 'laiton', 4)
        for y in (Y0+8, Y1-12):
            tour('Fleuron', [(2.6,0), (2.6,2), (1.4,3), (4.4,7), (4.4,9.5), (2,13), (.8,17), (1.8,18.5), (0,21)], repere((x, y, z+10), UZ), 'laiton', 10)
    # lés du toit, lanterneau d'aération pour les saisis (la fente d'air)
    boite('Lanterneau', (0, 90, ZT+2.5), (38, 150, 7), 'fer_noir', 2.5)
    for y in np.arange(24, 160, 9): boite('Ouie', (0, y, ZT+6.6), (26, 3.2, 1.8), 'trou', .4); boite('Lame_ouie', (0, y+2.6, ZT+7), (30, 2.2, 1.6), 'laiton_mat', .4)
    for y in (16, 164): ligne((-16, y, ZT+6), (16, y, ZT+6), UZ, 8, .9, 'laiton')
    # la greffe : un panneau remplacé, d'un autre noir, vis neuves (flanc gauche) ; bosse rattrapée
    boite('Rapiece', (HW+.7, -18, 90), (1.6, 58, 38), 'peinture_noire', .7)
    for y in (-44, -18, 8):
        for z in (74, 106): vis((HW+1.5, y, z), UX, 1.5, 'acier_poli')
    # plaques de propriété, des deux flancs
    for s in (1,):
        boite('Fond_plaque', (s*(HW+.6), -100, 128), (1.6, 54, 17), 'email_blanc', .6)
        F = base3((s*(HW+1.34), -100, 128), (0, s, 0), (s, 0, 0))
        texte('LA FONDERIE', F@Matrix.Translation((0, 3.1, .05)), 5.6); texte('REPRISE  N° 0038', F@Matrix.Translation((0, -4, .05)), 4.4)
        for dy in (-24, 24): vis((s*(HW+1.6), -100+dy, 128), UX*s, .9, 'fer_noir')
    plaque_id((-HW-.08, -100, 101), -UX, [('PROPRIÉTÉ DE LA FONDERIE', 2.0)], 34, 8)
    # rivets de bas de caisse
    for s in (1,-1): ligne((s*(HW+.3), Y0+6, ZB+8), (s*(HW+.3), Y1-6, ZB+8), UX*s, 11, 1.1, 'fer_noir')

# ================================================================ intérieur : élévateur à vis, huit berceaux, ambre
with pris(CAISSE):
    vf = tour('Vis_elevateur', [(0,0), (3,0), (3,142), (0,142)], repere((0, 206, 65), UZ), 'acier', 10)
    hel = tuyau('Filet_vis', [V((3.4*math.cos(a), 206+3.4*math.sin(a), 66+a*140/(2*math.pi*16))) for a in np.linspace(0, 2*math.pi*16, 80)], 1.1, 'acier_poli', lisse=False, n=4)
    for z in (66, 207): boite('Palier_vis', (0, 206, z), (16, 12, 5), 'bronze', 1)
    for s in (1,-1):
        for y in (20, 250): bar((s*4, y, 65), (s*4, y, 202 if abs(s*4) else 202), 1.3, 'fer_noir', 6, 'Montant')
def berceau(x, z, y0=14, y1=250):
    for s in (1,-1):
        boite('Corniere', (x+s*31, (y0+y1)/2, z), (2.4, y1-y0, 6), 'acier', .4)
    for y in np.linspace(y0+4, y1-4, 6): boite('Latte', (x, y, z-1.6), (62, 5, 1.4), 'fer_noir', .3)
    for y in (90, 170):
        jonc([(x-31, y, z+2), (x-20, y, z+9), (x, y, z+11), (x+20, y, z+9), (x+31, y, z+2)], 1.4, 'mailles', 6, 'Sangle'); boite('Boucle', (x+31, y, z+4), (3.6, 5, 4), 'laiton', .5)
    for s in (1,-1):
        jonc([(x+s*14, y1-8, z), (x+s*16, y1-8, z+10), (x+s*7, y1-8, z+14)], 1.8, 'acier', 6, 'Machoire')
    bar((x-31, y1-8, z), (x+31, y1-8, z), 1.2, 'acier_poli', 6)
ELEV = pivot('elevateur', (38, 206, 140), CAISSE)
with pris(CAISSE):
    for x, z in ((-41, 72), (41, 72), (-41, 104), (-41, 138), (41, 170), (-41, 170)): berceau(x, z)
    for x, z in ((-41, 72), (41, 72), (-41, 138), (-41, 170), (41, 170)):
        bar((x+(31 if x < 0 else -31), 206, z), (0, 206, z), 1.8, 'fer_noir', 6, 'Bras_berceau')
with pris(ELEV):
    berceau(41, 126); bar((10, 206, 126), (0, 206, 126), 3, 'bronze', 8, 'Ecrou_bras'); anneau('Ecrou', (0, 206, 126), UZ, 4.4, 8, 9, 'bronze', .8, 12)
# un saisi couché : face au plafond, plomb à la nuque (berceau bas gauche)
with pris(CAISSE):
    x = -41; z = 81
    tour('Torse', arrondir([(0,0), (10,0), (15,10), (13,26), (16,40), (15,58), (7,64), (0,64)], 2), repere((x, 120, z+6), UY), 'tole', 12)
    for y in (132, 162): anneau('Cerclage', (x, y, z+6), UY, 12, 16.4, 3, 'bronze', .6, 14)
    bar((x, 180, z+5.5), (x, 190, z+5), 4, 'fer_noir', 8, 'Cou')
    tour('Tete', arrondir([(0,0), (6,0), (8.5,3), (8.5,14), (6,18), (0,19)], 1.5), repere((x, 188, z+5), UY), 'fer_noir', 12)
    anneau('Oeil_eteint', (x-3.4, 197, z+12.6), UZ, 1.5, 3, 2, 'laiton', .3, 10); disque('Verre_eteint', (x-3.4, 197, z+12.8), UZ, 1.8, 1.6, 'verre', .3, 10)
    anneau('Volant_nuque', (x+10.6, 185, z+5), UX, 2.4, 4.2, 1.4, 'peinture_rouge', .3, 12); bar((x+2.5, 185, z+5), (x+11.5, 185, z+5), 1.1); disque('Plomb', (x+12, 185, z+.5), UX, 2, 1.2, 'fer_blanc', .2, 8)
    jonc([(x+11.5, 185, z+1.5), (x+11.5, 185, z+5)], .25, 'acier', 4)
    for s in (1,-1):
        jonc([(x+s*13, 172, z+8), (x+s*21, 146, z+3), (x+s*19, 122, z+3)], 3.4, 'acier', 7, 'Bras_saisi'); disque('Coude', (x+s*21, 146, z+3), UZ, 4.4, 6, 'laiton_mat', .8, 10)
        jonc([(x+s*7, 120, z+6), (x+s*9, 84, z+6), (x+s*9, 44, z+4)], 4.6, 'tole', 7, 'Jambe_saisi'); disque('Genou', (x+s*9, 84, z+6), UX, 5.6, 8, 'laiton_mat', .8, 10)
        boite('Pied_saisi', (x+s*9, 43, z+8), (9, 6, 16), 'fonte', 1.6)
    lampe((0, 190, 186), 90, (1., .62, .22), 4.5, parent=CAISSE, groupe='atelier')
    tour('Ampoule_coffre', [(0,0), (3,1), (4,5), (2,8), (0,9)], repere((0, 200, 200), -UZ), 'lampe', 10)
    anneau('Cage_coffre', (0, 200, 193), UZ, 4.6, 5.6, 1, 'fer_noir', .2, 10); bar((0, 200, 209), (0, 200, 200), 1.6, 'laiton')

# ================================================================ porte à guillotine, glissières, chaînes, contrepoids, frein
YP, YS, ZH, ZL = 266.4, 278., 248., 76.
RP = 6./2/math.sin(math.pi/10)
with pris(CAISSE):
    for s in (1,-1):
        for x, w in ((s*78.6, 3.4),):
            boite('Glissiere', (x, 269, 157), (3.4, 8, 190), 'fer_noir', .7); boite('Levre_glissiere', (s*76, 271, 157), (3, 2.4, 190), 'acier_poli', .3)
        boite('Montant_portique', (s*94.5, 274, 156), (6, 11, 196), 'fer_noir', 1.4)
        ligne((s*94.5, 279.4, 66), (s*94.5, 279.4, 250), UY, 12, 1.1, 'laiton')
        for z in (70, 150, 244): boite('Ancrage', (s*86, 267, z), (20, 5, 8), 'fer_noir', .8); couronne_vis(repere((s*88, 269.4, z), UY), 3, 4, .8)
        boite('Traverse_basse', (s*86, 272, 64), (22, 14, 5), 'fer_noir', 1)
        tour('Fleuron_portique', [(3,0), (3,2), (1.6,3), (4.6,6), (4.6,8), (1.6,11), (0,12)], repere((s*94.5, 274, 253), UZ), 'laiton', 10)
    boite('Linteau', (0, 270, 254), (196, 12, 7), 'fer_noir', 1.8)
    jonc([(-96, 276.5, 254), (96, 276.5, 254)], 1.4, 'laiton', 6); ligne((-70, 276.4, 256.5), (70, 276.4, 256.5), UY, 11, .9, 'laiton')
    for x in (-50, 50): bar((x, 262, 205), (x, 270, 251), 2.2)
def chaine_porte(x):
    t = np.linspace(0, math.pi, 7)
    pts = [(x, YS+RP*math.sin(a), ZH+RP*math.cos(a)) for a in t]+[(x, YS+RP, 160)]+[(x, YS+RP*math.cos(a), ZL-RP*math.sin(a)) for a in t]+[(x, YS-RP, 160)]
    chaine([V(p) for p in pts], pas=6., w=2.2, mat='acier')
ARBRE = pivot('arbre_porte', (0, YS, ZH), CAISSE); BAS = [pivot('renvoi_porte_%d' % i, (s*86, YS, ZL), CAISSE) for i, s in enumerate((1,-1))]
with pris(CAISSE):
    for i, s in enumerate((1,-1)):
        chaine_porte(s*86.)
        boite('Palier_haut', (s*91, YS-2, ZH), (4, 12, 11), 'bronze', 1.2); boite('Palier_bas', (s*91, YS-3, ZL), (4, 13, 9), 'bronze', 1); graisseur((s*91, YS-4, ZH+6), UZ, 1.0)
for i, s in enumerate((1,-1)):
    with pris(ARBRE): pignon_chaine((s*86, YS, ZH), UX, 10, pas=6., ep=1.6, mat='acier')
    with pris(BAS[i]): pignon_chaine((s*86, YS, ZL), UX, 10, pas=6., ep=1.6, mat='acier'); bar((s*83, YS, ZL), (s*92, YS, ZL), 1.6, 'acier_poli')
with pris(ARBRE):
    bar((-92, YS, ZH), (92, YS, ZH), 2.4, 'acier_poli', 10, 'Arbre_porte')
    tambour = disque('Tambour_frein', (34, YS, ZH), UX, 9, 9, 'fonte', 1, 24); couronne_vis(repere((38.6, YS, ZH), UX), 5.6, 6, .9)
    anneau('Volant_secours', (-40, YS, ZH), UX, 9.4, 11.6, 2.2, 'peinture_rouge', .5, 24)
    for a in np.arange(4)*math.pi/2: bar((-40, YS, ZH), (-40, YS+10*math.cos(a), ZH+10*math.sin(a)), 1.0, 'peinture_rouge', 6)
FREIN = pivot('frein', (34, YS-12, ZH+9), CAISSE)
with pris(FREIN):
    jonc([(34, YS-12, ZH+9), (34, YS-2, ZH+12), (34, YS+16, ZH+9)], 1.8, 'acier', 6, 'Levier_frein'); boite('Sabot_frein', (34, YS, ZH+10), (8, 8, 2.6), 'bronze', .8)
    bar((34, YS+16, ZH+9), (34, YS+17, ZH-10), .8, 'acier', 6); disque('Poids_frein', (34, YS+17, ZH-13), UZ, 4, 7, 'fonte', 1, 10)
with pris(CAISSE): bar((34, YS-12, ZH+9), (34, 268, 256), 2.2); tourillon((34, YS-12, ZH+9), UX, 3, 8, 'bronze', 6)
PORTE = pivot('porte', (0, YP, 68), CAISSE)
with pris(PORTE):
    DOOR = [(-75.6,66), (75.6,66), (75.6,194), (66,205), (-66,205), (-75.6,194)]
    plaque('Porte', [DOOR], 4, XZ(YP), 'fer_noir', .9)
    jonc([(x*.945, YP+2.4, z+(5 if z < 100 else -6)) for x, z in DOOR+DOOR[:1]], 1.4, 'laiton', 6)
    for z in (82, 174):
        boite('Renfort', (0, YP+2.8, z), (146, 2.4, 9), 'fer_noir', .8); ligne((-68, YP+4, z), (68, YP+4, z), UY, 9.6, 1.3, 'acier')
    # médaillon frappé : la clef
    anneau('Medaillon', (0, YP+3, 132), UY, 15, 20, 3, 'laiton', .8, 28); disque('Champ', (0, YP+2.4, 132), UY, 15.6, 1.4, 'email_blanc', .3, 28)
    anneau('Cle_anneau', (0, YP+3.6, 139), UY, 3, 5.6, 1.4, 'fer_noir', .3, 14); boite('Cle_tige', (0, YP+3.6, 128), (2.4, 1.2, 14), 'fer_noir', .3)
    for z in (122, 126.5): boite('Cle_dent', (3, YP+3.6, z), (4.6, 1.2, 2.2), 'fer_noir', .2)
    couronne_vis(repere((0, YP+4.4, 132), UY), 17.6, 8, .9, 0., 'acier_poli')
    # fissure : un filet d'ambre passe
    jonc([(46, YP+2.15, 158), (42, YP+2.15, 147), (45, YP+2.15, 141), (38, YP+2.15, 128), (39, YP+2.15, 119)], .65, 'lueur', 4, 'Fissure')
    # barreau de fente d'air et poignée de levage
    for x in (-18, -6, 6, 18): boite('Fente_air', (x, YP+2.2, 190), (8, .8, 2.6), 'trou', .2)
    jonc([(-20, YP+2, 96), (-20, YP+8, 100), (20, YP+8, 100), (20, YP+2, 96)], 1.6, 'acier_poli', 8, 'Poignee')
    for s in (1,-1):
        boite('Oreille', (s*80, YP+2.6, 90), (9, 4, 9), 'fer_noir', .8); boite('Mordache', (s*86, YS-RP, 90), (5.4, 4.6, 9), 'bronze', .8); bar((s*80, YP+3, 90), (s*86, YS-RP, 90), 1.6, 'acier', 6)
        boite('Coulisseau', (s*75.4, YP+1.6, 184), (3.2, 5, 14), 'bronze', .5)
CP = [pivot('contrepoids_%d' % i, (s*86, YS+RP+8, 190), CAISSE) for i, s in enumerate((1,-1))]
for i, s in enumerate((1,-1)):
    with pris(CP[i]):
        x = s*86.; y = YS+RP+6.4
        tour('Contrepoids', arrondir([(0,0), (6.4,0), (7,1.5), (7,38), (6.4,40), (0,40)], 1), repere((x, y, 168), UZ), 'fonte', 14)
        for z in (176, 200): anneau('Cercle_cp', (x, y, z), UZ, 6.6, 7.6, 2.4, 'laiton_mat', .5, 14)
        boite('Mordache_cp', (x, YS+RP+1, 205), (4.6, 5, 6), 'bronze', .8); tourillon((x, y, 209), UX, 2.4, 6, 'acier', 4, gr=False)

# ================================================================ tablier avaleur : bascule, coulisse, bande à maillons
HY, HZ = 255., 55.
BASC = pivot('bascule_tablier', (0, HY, HZ), CAISSE); COUL = pivot('coulisse_tablier', (0, HY, HZ), BASC); BANDE = pivot('bande', (0, HY, HZ), COUL)
with pris(BASC):
    for s in (1,-1):
        boite('Guide_tablier', (s*53, 262, 52), (4, 44, 9), 'fer_noir', .8); ligne((s*55.2, 244, 52), (s*55.2, 280, 52), UX*s, 9, 1.1)
        boite('Corne', (s*59, 283, 54), (9, 6, 6), 'fonte', 1.2)
        for y in (246, 270): disque('Galet_guide', (s*50.4, y, 57), UX, 2.6, 2.4, 'bronze', .5, 10)
    bar((-64, HY, HZ-1), (84, HY, HZ-1), 2.4, 'acier_poli', 10, 'Axe_bascule')
with pris(COUL):
    for s in (1,-1):
        balayage('Rive', [V((s*47, y, 54)) for y in (137, 309)], [(-2,-4.6), (2,-4.6), (2,4.2), (-2,4.2)], 'acier')
        ligne((s*49.2, 144, 54), (s*49.2, 306, 54), UX*s, 12, 1.1, 'bronze')
        for y in (142, 309): disque('Joue_rouleau', (s*49, y, 54), UX, 5.6, 2, 'fer_noir', .5, 14); couronne_vis(repere((s*50.2, y, 54), UX*s), 2.6, 3, .8)
    for y in (142, 309): tour('Rouleau', [(0,0), (4,0), (4,90), (0,90)], repere((-45, y, 54), UX), 'acier_poli', 12)
    for y in (175, 225, 275): bar((-47, y, 52), (47, y, 52), 1.8, 'fer_noir', 6, 'Entretoise')
    plaque('Levre', [[(309, 57), (316, 55.6), (322, 51.4), (320, 50.2), (310, 50.6)]], 98, YZ(0, 1), 'bronze', .6)
    for x in (-38, -13, 13, 38): vis((x, 312.5, 56.5), V((0,.35,.94)), 1.1, 'acier')
    for x in (-32, 32):
        plaque_ = [(x-3, 60.2)]
with pris(BANDE):
    for i, y in enumerate(np.arange(147, 307, 8.0)):
        boite('Maillon', (0, y, 58.6), (91, 6.6, 1.8), 'acier' if i % 7 != 3 else 'tole_rouillee', .5)
        for x in (-2,): boite('Cran', (x+(i % 2)*7, y, 60), (48, 2.4, 1.6), 'acier_poli', .4)
        boite('Axe_maillon', (0, y+4, 58.2), (89.6, 2.2, 1.1), 'bronze', 0)
# prise de tablier : roue 72 sur l'axe de bascule, pignon 12 (module 4, entraxe 168)
AG = GX(HY, HZ-1, 81.); PB, ph = engrener(AG, .4, 72, 12, math.pi)
R72 = pivot('roue72', (81., HY, HZ-1), CAISSE, UX, UY); P12 = pivot('pignon12', tuple(PB.translation), CAISSE, UX, UY)
with pris(R72): roue('Roue_tablier_72', .4, 72, 3., AG, 'laiton', bras=6, trou=2.4); disque('Chapeau_72', (83.4, HY, HZ-1), UX, 4.4, 2.4, 'laiton_mat', .6, 10)
with pris(P12): roue('Pignon_tablier_12', .4, 12, 3.6, PB@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.0); bar((56, PB.translation.y, HZ-1), (84, PB.translation.y, HZ-1), 1.4, 'acier_poli')
with pris(CAISSE):
    boite('Palier_pignon', (59.5, PB.translation.y, 58), (4, 9, 13), 'bronze', 1)
    # arbre de prise et embrayage à griffes, depuis l'essieu central
    bar((59, PB.translation.y, HZ-1), (57, 200, 55), 1.6, 'acier_poli'); bar((57, 200, 55), (57, 40, 55), 1.6, 'acier_poli', 8, 'Arbre_prise')
    for y in (70, 130, 196): boite('Palier_arbre', (57, y, 59), (6, 6, 9), 'bronze', 1); bar((36, y, 57), (55, y, 58), 1.6)
    for y in (90, 99): anneau('Griffe', (57, y, 55), UY, 1.4, 4.4, 6, 'fonte', .6, 10)
    jonc([(57, 99, 55), (64, 104, 56), (92, 108, 62)], 1.1, 'acier', 6, 'Levier_embrayage'); disque('Pommeau', (92, 108, 62), UX, 2.6, 5, 'laiton', 1.2, 10)
    for s in (1,-1): boite('Chape_verin', (s*66, 264, 100), (8, 7, 8), 'fonte', 1.2)
for s in (1,-1): verin((s*66, 268, 100), (s*63, 284, 55.5), 6.4, 2.6, .42, 'fer_noir', pivots=(CAISSE, BASC))
with pris(CAISSE):
    for s in (1,-1): flexible([(s*66, 265, 100), (s*66, 258, 80), (s*50, 252, 66)], 1.0)

# ================================================================ flanc droit (x<0) : bascule de gueule et frappeuse
XF = -HW
with pris(CAISSE):
    boite('Boite_fleau', (XF-2, 208, 93), (7, 72, 34), 'fer_noir', 1.4)
    boite('Fond_fleau', (XF-5.4, 208, 93), (.6, 64, 26), 'email_blanc', .1)
    jonc([(XF-7.6, y, z) for y, z in ((173,78), (243,78), (243,108), (173,108), (173,78))], 2.2, 'laiton', 8)
    for y in (173, 243):
        for z in (78, 108): vis((XF-9.6, y, z), -UX, 1.3)
    for i, y in enumerate(np.linspace(180, 236, 15)): boite('Graduation', (XF-5.8, y, 101 if i % 4 else 100), (.3, .55, 3 if i % 4 else 5), 'encre', .03)
    boite('Couteau', (XF-6.6, 194, 85), (2.6, 3, 7), 'acier', .5); bar((XF-6.6, 194, 80), (XF-4, 194, 80), 1.4)
FLEAU = pivot('fleau', (XF-7, 194, 90), CAISSE)
with pris(FLEAU):
    boite('Fleau', (XF-7, 208, 91), (1.4, 58, 2.4), 'fer_noir', .4); tourillon((XF-7, 194, 90), UX, 2.2, 3, 'laiton', 4, gr=False)
    boite('Curseur', (XF-7.4, 214, 91), (2.6, 6, 7), 'laiton', 1); disque('Contre', (XF-7, 180, 91), UX, 4, 2.6, 'fonte', .8, 12)
    bar((XF-7, 232, 90), (XF-7, 232, 96), .7, 'laiton')
with pris(CAISSE):
    maillage('Verre_fleau', [(XF-8.4, 175, 80), (XF-8.4, 241, 80), (XF-8.4, 241, 106), (XF-8.4, 175, 106)], [[3,2,1,0]], 'verre')
    plaque_id((XF-6, 208, 70), -UX, [('PORTÉE 500 kg', 2.6)], 30, 6, 'laiton')
    # frappeuse d'étiquettes : bâti, disques poinçons, levier, godet bosselé
    boite('Bati_frappeuse', (XF-4, 148, 84), (10, 20, 26), 'fonte', 2)
    for i, y in enumerate((142, 146.4, 150.8, 155.2)):
        disque('Disque_poincon', (XF-10, y, 92), UY, 6.6, 3, 'acier' if i != 2 else 'laiton_mat', .5, 16)
        tetes([(XF-10+6.4*math.cos(a), y, 92+6.4*math.sin(a)) for a in np.arange(7)*.52+1.6], -UX, .55, 'fer_noir')
    bar((XF-10, 139, 92), (XF-10, 159, 92), 1.2, 'acier_poli')
    for y in (139, 159): boite('Joue', (XF-6, y, 90), (10, 2, 12), 'fer_noir', .6)
    anneau('Rouleau_ruban', (XF-7, 132, 96), UX, 2, 7, 4, 'laiton', .8, 16); bar((XF, 132, 96), (XF-10, 132, 96), 1.2)
    jonc([(XF-7, 136, 101), (XF-9, 141, 98), (XF-10, 144, 92)], .5, 'fer_blanc', 4, 'Ruban')
    tour('Godet', arrondir([(0,0), (6,0), (8,11), (7,11), (5.4,1.4), (0,1.4)], .5), repere((XF-9, 149, 60), UZ), 'laiton_mat', 12); bar((XF, 149, 66), (XF-4, 149, 66), 2.4)
    for i, (dx, dy, a) in enumerate(((0,0,.3), (2,3,1.4), (-2,-2,2.5))): boite('Etiquette', (0,0,0), (9, 3.5, .5), 'fer_blanc', .08, Matrix.Translation((XF-9+dx*.5, 149+dy*.5, 62+i*.6))@Matrix.Rotation(a, 4, 'Z'))
LEV = pivot('levier_frappeuse', (XF-10, 151, 98), CAISSE)
with pris(LEV):
    jonc([(XF-10, 151, 97), (XF-13, 146, 112), (XF-15, 134, 120)], 1.5, 'acier', 8, 'Levier_frappe'); disque('Boule', (XF-15, 133, 121), UX, 3.4, 6, 'fer_noir', 2, 12)

# ================================================================ flanc gauche (x>0) : soute mal fermée, cornet de ventre, eau
with pris(CAISSE):
    plaque('Trappe_cadre', [rectangle(56, 40, 6), rectangle(46, 30, 4)], 3, YZ(HW+1.2, 1)@Matrix.Translation((-112, 88, 0)), 'fer_noir', .8)
    boite('Soute_fond', (HW+.2, -112, 88), (1, 46, 30), 'trou', .1)
    rg = np.random.default_rng(9)
    for i in range(16):
        c = V((HW+rg.uniform(1.5, 4.5), -112+rg.uniform(-20, 20), 74+rg.uniform(0, 7))); r = rg.uniform(2.4, 4.6)
        tour('Charbon', [(0,-r*.8), (r, -r*.2), (r*.7, r*.6), (0, r*.8)], repere(c, V((rg.uniform(-1,1), rg.uniform(-1,1), 1))), 'charbon', 5)
TRAPPE = pivot('trappe_soute', (HW+4, -112, 106), CAISSE)
with pris(TRAPPE):
    boite('Trappe', (HW+3.6, -112, 91), (2.6, 52, 32), 'fer_noir', 1.2, Matrix.Translation((HW+3.6, -112, 107))@Matrix.Rotation(math.radians(-13), 4, 'Y')@Matrix.Translation((-HW-3.6, 112, -107)))
    for y in (-132, -92): bar((HW+3, y-5, 107), (HW+3, y+5, 107), 2.2, 'bronze', 8, 'Charniere')
    jonc([(HW+10.6, -120, 80), (HW+14, -112, 80), (HW+10.6, -104, 80)], 1.2, 'laiton', 6)
with pris(CAISSE):
    # cornet de ventre : la voix basse
    tour('Cornet', [(1.8,0), (2,6), (3,11), (5.4,15), (9.6,17.4), (10.4,18.2), (9.4,18.2), (4.6,15.4), (2,11), (1.2,0)], repere((HW+1, 62, 84), V((1, .15, -.25))), 'laiton', 18)
    anneau('Embase_cornet', (HW+1.6, 62, 84), UX, 2, 6, 3, 'fer_noir', .5, 14); couronne_vis(repere((HW+3.2, 62, 84), UX), 4.2, 5, .7)
    jonc([(HW+2, 62, 84), (HW+5, 50, 76), (HW-4, 44, 62)], 1.5, 'cuivre', 7, 'Porte_voix')
    # bouche à eau, 600 L, et niveau
    tour('Bouchon_eau', arrondir([(4.6,0), (4.6,5), (6.4,5.6), (6.4,9), (4,10), (0,10.4)], .5), repere((HW, 96, 92), UX), 'laiton', 14); anneau('Poignee_eau', (HW+11.6, 96, 92), UX, 4.4, 6, 1.6, 'peinture_rouge', .3, 14)
    bar((HW+9, 96, 92), (HW+12, 96, 92), 1.6, 'laiton'); bar((HW+11.6, 90.5, 92), (HW+11.6, 101.5, 92), .8, 'peinture_rouge')
    conduite([(HW+1, 96, 92), (HW+4, 96, 92), (HW+4, 96, 66), (60, 96, 62)], 2.0, 'cuivre', coude=4)
    bar((HW+4, 110, 74), (HW+4, 110, 104), 1.3, 'verre', 8, 'Niveau'); bar((HW+4, 110, 74), (HW+4, 110, 88), .8, 'email_bleu', 6)
    for z in (74, 104): boite('Monture_niveau', (HW+2, 110, z), (5, 5, 4), 'laiton', .8)

# ================================================================ nez : chaudière sous capot, foyer, feu de tête voilé, cheminée
ZN, RN, YN0, YN1 = 124., 57., -282., Y0
with pris(CAISSE):
    tour('Capot_chaudiere', arrondir([(RN,0), (RN,YN1-YN0)], .1), repere((0, YN0, ZN), UY), 'fer_noir', 44)
    tour('Boite_fumee', [(RN+.5,0), (RN+1,3), (RN-4,8), (RN-18,13), (RN-36,16), (0,17)], repere((0, YN0+1, ZN), -UY), 'fer_noir', 44)
    for y in (YN0+2, -240, -196, YN1-3):
        anneau('Cercle_chaud', (0, y, ZN), UY, RN-1, RN+2.2, 6, 'laiton' if y in (YN0+2, YN1-3) else 'fer_noir', 1, 28)
        tetes([((RN+2.4)*math.cos(a), y, ZN+(RN+2.4)*math.sin(a)) for a in np.linspace(-.5, math.pi+.5, 18)], UZ, 1.0, 'bronze') if y not in (YN0+2, YN1-3) else None
    couronne_vis(repere((0, YN0-4.5, ZN), -UY), RN-3, 18, 1.5, 0., 'acier')
    for a in (math.radians(28), math.radians(152), math.radians(90+34)):
        jonc([(RN*1.005*math.cos(a), y, ZN+RN*1.005*math.sin(a)) for y in (YN0+4, YN1-4)], 1.0, 'laiton', 6)
    # berceau de chaudière
    for y in (-258, -180):
        plaque('Berceau_chaud', [[(-42,60), (42,60)]+[(RN*.98*math.cos(a), ZN+RN*.98*math.sin(a)) for a in np.linspace(math.radians(-55), math.radians(-125), 9)]], 8, XZ(y), 'fonte', .8)
    # portillon du foyer : ouïes qui rougeoient, cendrier éraflé
    FY = YN0-14.6
    anneau('Cadre_foyer', (0, FY, 103), UY, 19, 25, 6, 'fer_noir', 1.2, 28); disque('Porte_foyer', (0, FY-1.4, 103), UY, 19.5, 4, 'fonte', 1, 28)
    for z, w in ((95, 20), (101, 28), (107, 28), (113, 20)): boite('Ouie_foyer', (0, FY-3.6, z), (w, 1.2, 2.4), 'braise', .2); boite('Levre_ouie', (0, FY-4.4, z+2.2), (w+3, 2.6, 1.3), 'fonte', .4)
    for s in (-1,): 
        for z in (96, 110): bar((-24, FY-2, z-4), (-24, FY-2, z+4), 1.9, 'bronze'); boite('Penture', (-13, FY-3.6, z), (24, 1.2, 3), 'acier', .3)
    jonc([(13, FY-4, 103), (20, FY-9, 103), (22, FY-9, 92)], 1.4, 'acier_poli', 8, 'Clenche')
    couronne_vis(repere((0, FY-3.2, 103), -UY), 22, 8, 1.3)
    boite('Cendrier', (0, YN0-2, 74), (48, 20, 12), 'tole', 1.6); boite('Levre_cendre', (0, YN0-13, 70), (40, 3, 3), 'fer_noir', .8); jonc([(-9, YN0-12, 76), (-9, YN0-16, 76), (9, YN0-16, 76), (9, YN0-12, 76)], 1.0, 'laiton', 6)
    lampe((0, FY-12, 101), 35, (1., .4, .08), 2.6, d=(0, -1, -.3), angle=120, parent=CAISSE, groupe='forge')
    # feu de tête : un seul, haut, à gauche du nez, sous sa visière
    E = V((-16, YN0-19, 148)); F = repere(E, -UY)
    bar((-16, YN0-8, 148), (-16, YN0-17, 148), 12, 'fer_noir', 24)
    tour('Corps_feu', arrondir([(12,-6), (17,0), (18,8), (18,13), (20,13.6), (20,17), (16.4,18), (15.4,14)], .6), F, 'laiton', 32)
    tour('Fond_feu', [(18.6,9), (0,9)], F, 'trou', 24); tour('Reflecteur', [(18.4,12.6), (12,10.6), (0,9.6)], F, 'acier_poli', 24)
    tour('Flamme', [(0,9.0), (3.6,11), (4.4,13), (2,15), (0,15.6)], F, 'lampe', 12)
    tour('Lentille', [(16,14.6), (11,17.4), (6,18.8), (0,19.3)], F, 'verre_ambre', 28)
    couronne_vis(F, 18.8, 10, 1.1, 17.2, 'fer_noir')
    for a in (-.45, .45): jonc([F@V((15.8*math.cos(t), 15.8*math.sin(t), 18.6+3*math.cos(t*3))) for t in (math.pi/2+a, -math.pi/2-a)], .6, 'fer_noir', 4)
    lampe(E+V((0, -19, 0)), 160, (1., .7, .3), 11., d=(0, -1, -.12), angle=80, parent=CAISSE, ombre=True, groupe='signal')
    ancre('regard', E+V((0,-20,0)), (0,-1,0), parent=CAISSE)
    # prunelle secondaire : un regard de service, bas à droite
    F2 = repere((30, YN0-13, 136), -UY)
    tour('Orbite2', [(6.4,0), (6.4,4), (8,5), (8,7), (5.6,7.6), (5,5)], F2, 'laiton_mat', 18); tour('Fond2', [(7.3,4.4), (0,4.4)], F2, 'trou', 12); tour('Iris2', [(0,3.8), (1.8,5), (0,6.4)], F2, 'lampe', 8); tour('Lentille2', [(5.8,6.8), (3,8.4), (0,8.8)], F2, 'verre', 14); couronne_vis(F2, 6.8, 5, .7, 7)
    bar((30, YN0-6, 136), (30, YN0-13.4, 136), 5, 'fer_noir', 12)
VOILE = pivot('voile', (-16, YN0-42, 158), CAISSE)
with pris(VOILE):
    yv = YN0-41.
    seg_ = [(-16+21*math.cos(a), 148+21*math.sin(a)) for a in np.linspace(math.radians(22), math.radians(158), 14)]
    plaque('Voile', [seg_], 2.2, XZ(yv), 'fer_noir', .5)
    jonc([(x, yv-.6, z) for x, z in seg_], 1.1, 'laiton', 6, 'Lisere'); jonc([(seg_[-1][0], yv-.6, seg_[-1][1]), (seg_[0][0], yv-.6, seg_[0][1])], 1.6, 'laiton', 6, 'Cil')
    for x in (-27, -5): bar((x, yv+.5, 164), (x, yv+.5, 186), 1.1, 'acier_poli')
with pris(CAISSE):
    for x in (-27, -5): boite('Coulisse_voile', (x, YN0-41, 176), (4.6, 5, 7), 'bronze', 1); bar((x, YN0-41, 176), (x, YN0-4, 176), 1.7)
    bar((-30, YN0-30, 176), (-2, YN0-30, 176), 2, 'laiton')
    flexible([(-3, YN0-30, 176), (14, YN0-16, 180), (24, -250, 182)], 1.1)
    # cheminée courte, à capuchon, légèrement à gauche
    CX, CYc = 8., -232.
    tour('Embase_chem', arrondir([(22,0), (20,4), (15,8), (14,12)], 1), repere((CX, CYc, ZN+RN-6), UZ), 'laiton', 28)
    tour('Cheminee', arrondir([(13,0), (12,40), (13,52), (16,58), (16,64), (13,66), (11,58)], 1), repere((CX, CYc, ZN+RN+2), UZ), 'fer_noir', 28)
    tour('Conduit', [(15.8,57), (0,57)], repere((CX, CYc, ZN+RN+2), UZ), 'trou', 20)
    for z, r in ((ZN+RN+22, 14), (ZN+RN+54, 14.6), (ZN+RN+66, 17.4)): anneau('Frette_chem', (CX, CYc, z), UZ, r-3, r, 3.4, 'laiton', .8, 28)
    for a in np.arange(3)*2.1+.5:
        bar((CX+13.5*math.cos(a), CYc+13.5*math.sin(a), 243), (CX+13.5*math.cos(a), CYc+13.5*math.sin(a), 257), 1.1, 'fer_noir', 5)
    tour('Chapeau_chem', [(19.5,0), (18,1.6), (9,5.4), (3,6.6), (3,9), (0,9.6)], repere((CX, CYc, 250.6), UZ), 'fer_noir', 24); anneau('Bord_chapeau', (CX, CYc, 251.4), UZ, 17.6, 19.8, 1.6, 'laiton', .4, 24)
    for a in (.6, 2.5, 4.4): jonc([(CX+15*math.cos(a), CYc+15*math.sin(a), 232), (CX+35*math.cos(a), CYc+40*math.sin(a), ZN+math.sqrt(RN*RN-(CX+35*math.cos(a))**2)-1)], .35, 'acier', 4, 'Hauban')
    vapeur((CX, CYc, 262), (0, .15, 1), debit=1.0, taille=.22, vitesse=1.3, genre='fumee', rythme=1.3, parent=CAISSE)
    vapeur((CX, CYc+6, 258), (0, .4, .6), debit=.3, taille=.1, vitesse=.5, genre='suie', parent=CAISSE)
    # dôme de vapeur, soupape plombée, sifflet, manomètre
    tour('Dome', arrondir([(17,0), (17,12), (15,18), (9,23), (0,25)], 1.5), repere((-6, -184, ZN+RN-5), UZ), 'laiton', 28); couronne_vis(repere((-6, -184, ZN+RN-2), UZ), 18, 8, 1.1)
    tour('Siege_soupape', [(5,0), (5,6), (7,7), (7,9), (3,10), (0,10)], repere((-6, -184, ZN+RN+18), UZ), 'bronze', 14)
    disque('Sceau', (-12.6, -184, ZN+RN+21), UX, 2.6, 1.2, 'fer_blanc', .2, 8); jonc([(-12, -184, ZN+RN+23), (-7, -184, ZN+RN+26)], .25, 'acier', 4)
    tour('Sifflet', [(2,0), (2,14), (4.6,15), (4.6,28), (3,29.4), (1,29.6), (1,33), (0,33)], repere((26, -168, ZN+44), UZ), 'laiton', 14); bar((14, -168, ZN+44), (26, -168, ZN+46), 1.8, 'cuivre')
    cadran(repere((34, -158, 186), (.12, -1, .05)), 10.5, 16, 10, 7.4, animer=(.04, 2.2))
    bar((34, -156, 186), (34, -148, 186), 4, 'laiton'); conduite([(34, -154, 176), (34, -164, 168), (14, -176, 176)], 1.3, 'cuivre')
    conduite([(-18, -184, ZN+RN+6), (-44, -170, 186), (-60, -158, 170), (-64, -150, 130)], 3.4, 'cuivre', coude=10); bride((-64, -150.5, 145), UZ, 3.6, 'fonte', 6); robinet((-52, -164, 179), V((-1, .72, -1)), V((-.3, -.5, 1)), 2.6)
    # purge sous le nez
    conduite([(-30, -268, 76), (-48, -268, 72), (-48, -276, 46)], 2.0, 'cuivre', coude=5); robinet((-48, -272, 60), V((0,-.3,-1)), -UX, 1.8)
    vapeur((-48, -277, 44), (-.2, -.3, -1), debit=.25, taille=.07, vitesse=.8, parent=CAISSE)
    plaque_id((-42, YN0-12.6, 124), -UY, [('SOUPAPE 10 bar', 1.8), ('PLOMBÉE', 1.8)], 20, 7)
    for s in (1,-1): flexible([(s*26, YN0-3, 74), (s*40, YN0-12, 68), (s*46, -296, 62)], 1.4) if s > 0 else None
VAL = pivot('soupape', (-6, -184, ZN+RN+30), CAISSE)
with pris(VAL):
    jonc([(-6, -188, ZN+RN+29), (-6, -184, ZN+RN+30), (-6, -154, ZN+RN+32)], 1.2, 'acier', 6, 'Levier_soupape'); disque('Poids_soupape', (-6, -156, ZN+RN+31.8), UY, 4.4, 8, 'fonte', 1.2, 14)
with pris(CAISSE):
    bar((-6, -188, ZN+RN+26), (-6, -188, ZN+RN+32), 1.4, 'bronze')
    vapeur((-6, -184, ZN+RN+36), (0, 0, 1), debit=.3, taille=.07, vitesse=1.6, rythme=.25, parent=CAISSE)

# ================================================================ lanternes de deuil, sonnette, traces
def lanterne_deuil(x, y, z, s):
    with pris(CAISSE):
        bar((x-s*15, y, z-22), (x, y, z-10), 1.8); bar((x-s*15, y, z-10), (x, y, z-10), 1.4); bar((x, y, z-12), (x, y, z-8), 2.4, 'laiton')
        tour('Cul_lanterne', [(1.6,0), (4,3), (8,5), (8,8), (0,8)], repere((x, y, z-9), UZ), 'laiton', 6)
        tour('Verre_lanterne', [(6.6,0), (7.6,16)], repere((x, y, z-2), UZ), 'verre_ambre', 6)
        tour('Flamme_lanterne', [(0,-.5), (1.8,5), (1.2,8), (0,11)], repere((x, y, z-2), UZ), 'lampe', 6)
        for i in range(6):
            a = i*math.pi/3; bar((x+6.8*math.cos(a), y+6.8*math.sin(a), z-2), (x+7.9*math.cos(a), y+7.9*math.sin(a), z+14), .7, 'fer_noir', 4)
        tour('Toit_lanterne', [(10,0), (9,2), (4,6), (1.6,7), (2.4,9), (0,11)], repere((x, y, z+13.4), UZ), 'fer_noir', 6); anneau('Bord_lanterne', (x, y, z+14.4), UZ, 8, 10.4, 1.4, 'laiton', .3, 6)
        lampe((x+s*6, y, z+6), 28, (1., .6, .2), 3.4, parent=CAISSE, groupe='signal')
for s in (1,-1):
    lanterne_deuil(s*(HW+13), Y0+4, 170, s)
    lanterne_deuil(s*(HW+13), 246, 188, s)
with pris(CAISSE):
    # marche du soutier et poignées
    for s in (1,):
        boite('Marche', (90, -112, 56), (14, 44, 2.6), 'plaque_sol', .6); 
        for y in (-128, -96): bar((HW-2, y, 68), (88, y, 56), 1.8)
    for s in (1,-1): jonc([(s*(HW-1), Y0+12, 118), (s*(HW+7), Y0+12, 122), (s*(HW+7), Y0+12, 160), (s*(HW-1), Y0+12, 164)], 1.6, 'laiton', 8, 'Main_courante')
    # chaleur des flancs, gouttes et suie
    for s in (1,-1):
        for y in (-80, 60): vapeur((s*(HW+3), y, 100), (s*.3, 0, 1), debit=.15, taille=.35, vitesse=.18, genre='chaleur', parent=CAISSE)
    vapeur((40, -90, 52), (0, 0, -1), debit=.15, taille=.02, vitesse=.4, genre='goutte', parent=CAISSE, rythme=.5)

ancre('interaction', (XF-14, 208, 93), (-1,0,0), action='lire le poids sur le fléau', parent=CAISSE)
ancre('interaction', (0, 340, 100), (0,1,0), action='protester avant la frappe')
ancre('interaction', (HW+16, -112, 88), (1,0,0), action='ramasser le charbon tombé de la soute')
ancre('prise_vapeur', (HW+14, 96, 92), (1,0,0), parent=CAISSE)
ancre('poste', (130, -112, 0), (-1,0,0), metier='soutier')
ancre('porte', (0, 270, 64), (0,1,0), classe='P3', largeur=144, vers='interieur')
ancre('assise', (-102, 70, 40), (-1,0,0))

# ================================================================ mouvement
def S(a, b, t): u = max(0, min(1, (t-a)/(b-a))); return u*u*(3-2*u)
def pose_porte(h):
    placer(PORTE, dz=h)
    for c in CP: placer(c, dz=-h)
    ang = -math.degrees(h/RP)                     # le brin avant (porte) monte
    tourner(ARBRE, x=ang)
    for b in BAS: tourner(b, x=ang)
def repos(t):
    placer(CAISSE, dz=.5*onde(t, 2))
    placer(VOILE, dz=-19*S(.55,.6,t)*(1-S(.64,.74,t)))
    pose_porte(1.6*max(0, onde(t, 1, .1))**6)
    tourner(VAL, x=7*max(0, onde(t, 2))**8)
    tourner(FLEAU, x=.6*onde(t, 3)); tourner(TRAPPE, y=-1.4*max(0, onde(t, 4)))
cycle('repos', 5., repos)
def marche(t):
    placer(CAISSE, dz=1.1*abs(onde(t, 2))-.5, ry=.55*onde(t, 1), rx=.3*onde(t, 2, .2))
    tourner(TRAPPE, y=-5*max(0, onde(t, 4, .1))); placer(VOILE, dz=-1.5*abs(onde(t, 2, .3)))
    tourner(VAL, x=3*abs(onde(t, 4))); tourner(FLEAU, x=1.5*onde(t, 4, .2))
    pose_porte(1.0*abs(onde(t, 2, .1)))
dm = 1./W
cycle('marche', dm, marche, avance=dm)
PAS = 8.0
def travail(t):
    h = 104*(S(.04,.2,t)-S(.85,.925,t))+5*(math.sin(math.pi*S(.925,.975,t)) if t > .925 else 0)
    pose_porte(h)
    tourner(FREIN, x=-9*(S(.02,.05,t)-S(.2,.23,t))-9*(S(.83,.855,t)-S(.9,.93,t)))
    sortie = S(.2,.34,t)-S(.73,.85,t); incl = S(.34,.42,t)-S(.66,.73,t)
    placer(COUL, dy=122*sortie); tourner(BASC, x=-16.6*incl)
    u = S(.42,.66,t)*14; placer(BANDE, dy=-PAS*(u % 1.0))
    a = 360*(S(.2,.34,t)+2*S(.42,.66,t)-S(.73,.85,t)); tourner(R72, z=-a/2); tourner(P12, z=a*3)
    k = S(.54,.6,t)-S(.74,.8,t)
    tourner(FLEAU, x=(9*k+(5*math.exp(-(t-.6)*40)*math.sin((t-.6)*200) if .6 < t < .74 else 0)))
    tourner(LEV, x=40*(S(.62,.66,t)-S(.665,.69,t)))
    placer(ELEV, dz=-52*(S(.1,.3,t)-S(.7,.84,t)))
    placer(CAISSE, dz=-2.2*incl+1.6*math.exp(-max(0, t-.925)*60)*math.sin(max(0, t-.925)*220), rx=-.5*incl)
    placer(VOILE, dz=-9*(S(.0,.06,t)-S(.93,1.,t)))
cycle('travail', 12., travail)
def parle(t):
    placer(VOILE, dz=-5-5*onde(t, 3)*onde(t, 1, .1)); placer(CAISSE, dz=.6*onde(t, 2)); tourner(VAL, x=4*max(0, onde(t, 5))); pose_porte(9*S(0,.2,t)*(1-S(.8,1,t)))
cycle('parle', 4., parle)
def peur(t):
    k = S(0,.25,t)-S(.75,1,t); pose_porte(48*k); placer(VOILE, dz=-13*k); placer(CAISSE, rx=2.3*k, dz=1.2*k+.8*onde(t, 9)*k); tourner(TRAPPE, y=-4*k*abs(onde(t, 9))); tourner(VAL, x=9*k)   # porte à mi-course, caisse cabrée, paupière basse, soupape qui crache
cycle('peur', 4., peur)
def froid(t):
    placer(CAISSE, dz=-2.4+.35*onde(t, 1), rx=-.7); placer(VOILE, dz=-15-2*onde(t, 1, .2)); tourner(TRAPPE, y=-.8*max(0, onde(t, 1))); tourner(VAL, x=0)   # fatigue : affaissé sur ses lames, l'oeil presque clos
cycle('froid', 8., froid)

if os.environ.get('COMPTE'):
    dg = bpy.context.evaluated_depsgraph_get(); T = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH','CURVE','FONT'):
            m = o.evaluated_get(dg).to_mesh(); n = o.name.split('.')[0]; T[n] = T.get(n,0)+sum(len(p.vertices)-2 for p in m.polygons)
    print(' '.join(f'{k}:{v}' for k,v in sorted(T.items(), key=lambda q:-q[1])[:45]))
for o in bpy.context.scene.objects:   # il est tenu propre : peu de suie, sauf à la cheminée
    if o.type in ('MESH', 'CURVE', 'FONT') and 'suie' not in o: o['suie'] = .85 if o.name.startswith(('Chapeau_chem', 'Cheminee', 'Bord_chapeau', 'Cendrier', 'Levre_cendre', 'Charbon', 'Chasse')) else .1
exporter(dict(titre='Fourgon de refonte', espece='rouleur conscient', metier='ramasse les morts froids et les saisis', surnom='le Tiède', fiche='docs/bestiaire/ordre-et-police/fourgon-de-refonte.md'), taille=(210, 640, 260), tolerer=('Graduation',))
