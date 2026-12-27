"""La Glaneuse (BES-ROUL-VOIR) : balayeuse de rue vivante. Basse, large, deux disques à contre-sens devant, coffre bombé derrière.
Énergie : accumulateur de vapeur (900 kg d'eau, rempli par le Dameur à la bouche à baïonnette du flanc droit)
-> moteur à deux cylindres en V à manivelle à coulisse -> train droit module 8 (flanc gauche) -> chaînes sous carters : arbre des disques (renvois coniques z15/z30), rouleau-brosse ; roues arrière.
La brosse flotte autour de l'axe de son pignon menant ; les disques basculent autour de leur arbre. Le tambour aimanté trie la limaille.
Chaleur perdue : crosse d'échappement à gauche, soupape, purge. Entretien : graisseurs, lamelles de rechange, burette, trappes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('balayeuse', 'vehicule', tol=.5)
V = V3; rg = np.random.default_rng(231)

# ---------------- organes communs allégés (à l'échelle d'un rouleur, un chanfrein sur deux ne se voit pas)
_plq = base.plaque
def plaque(nom, contours, ep, Mx, mat, biseau=.05):
    o = _plq(nom, contours, ep, Mx, mat, biseau)
    if ep < 1.4: o.data.bevel_depth = 0; o.data.extrude = ep/2
    return o
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3], np.c_[.62*r*np.cos(a), .62*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    if Vv: return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def couronne_vis_(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.3, mat, .8, 'Vis_couronne')
meca.couronne_vis = couronne_vis = couronne_vis_; base.rivets = rivets
_bte, _txt = base.boite, base.texte
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if biseau > .5: return _bte(nom, centre, dims, mat, biseau, Mx, sans)
    h = np.array(dims, float)/2; v = np.array([(x, y, z) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)])*h
    o = maillage(nom, v, [[0,2,3,1],[4,5,7,6],[0,1,5,4],[2,6,7,3],[0,4,6,2],[1,3,7,5]], mat, lisse=30.); C = Matrix.Translation(V3(centre)); o.matrix_world = Mx@C if Mx is not None else C; return o
def barre(nom, a, b, r, mat, bv=.04, n=None):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, min(n or 8, 6 if r < 1.8 else 8))
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0; return o
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (r,r*2.3), (0,r*2.8)], repere(p, n), 'laiton', 6 if r < 1.2 else 8)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
for m_ in (meca, base): m_.barre, m_.texte = barre, texte
meca.graisseur, meca.vis, meca.rivets = graisseur, vis, rivets
_vol = meca.volant
meca.volant = lambda p, n, r, mat='peinture_rouge', bras=5, tige=None, pivot=None: _vol(p, n, r, mat, 3, tige, pivot)
def chaine(pts, pas=4.6, w=1.4, ferme=True, mat='acier'):
    P = [V3(p) for p in pts]+([V3(pts[0])] if ferme else []); d = np.r_[0, np.cumsum([(b-a).length for a, b in zip(P, P[1:])])]; n = int(d[-1]/pas); n -= n % 2
    q = [V3([np.interp(t, d, [p[k] for p in P]) for k in range(3)]) for t in np.linspace(0, d[-1], n+1)]
    for i in range(n):
        a, b = q[i], q[i+1]; u = (b-a).normalized(); e = w/2 if i % 2 else w/2-.3; v = u.cross(UX).normalized()
        for s_ in (1, -1):
            c = (a+b)/2+UX*e*s_; h = pas*.34
            boite('Maille', (0,0,0), (.3, (b-a).length+pas*.5, h*2), mat, .0, base3(c, UX, v))
        maillage('Rouleau', [a+UX*s_*(w/2+.3)+V3((0, math.cos(t_), math.sin(t_)))*pas*.22 for s_ in (-1, 1) for t_ in (0, 2.09, 4.19)], [[0,1,4,3],[1,2,5,4],[2,0,3,5],[0,2,1],[3,4,5]], 'acier_poli', lisse=30.)
def tetes(pts, n, r=.9, mat='laiton_mat'): return rivets(pts, [V(n)]*len(pts), r, mat)
def ligne(a, b, k, n, r=.9, mat='laiton_mat'): a, b = V(a), V(b); return tetes([a.lerp(b, (i+.5)/k) for i in range(k)], n, r, mat)
def disque(nom, c, axe, r, ep, mat, bv=.3, n=None): return tour(nom, arrondir([(0,-ep/2), (r,-ep/2), (r,ep/2), (0,ep/2)], bv), repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, n=None, bv=.3): return tour(nom, arrondir([(r0,-ep/2), (r1,-ep/2), (r1,ep/2), (r0,ep/2)], bv, ferme=True)+[(r0,-ep/2+bv*.3)], repere(V(c), axe), mat, n)
def tube(pts, r, mat='fer_noir', n=6, nom='Tube', k=None):
    P = lissage([V(p) for p in pts], k or (len(pts)-1)*3+1) if len(pts) > 2 else [V(p) for p in pts]
    return tuyau(nom, P, r, mat, lisse=False, n=n)
def cyl(a, b, r, mat, n=10, bv=.3, nom='Barre'): return barre(nom, a, b, r, mat, bv, n)
def profil_x(nom, pts, x0, x1, mat, biseau=.6):
    """tôle découpée dans le plan YZ (pts en (y, z)), épaisseur de x0 à x1"""
    return plaque(nom, pts if isinstance(pts[0], list) else [pts], x1-x0, base3(((x0+x1)/2,0,0), UY, UX), mat, biseau)

# ================= pivots
CAISSE = pivot('caisse', (0, 10, 60))
COUV = pivot('couvercle', (0, 160, 124), CAISSE)
YB, ZB = -34., 30.                  # rouleau-brosse
YS, ZS = -118., 46.                 # arbre des disques
YA, ZA, RA = 105., 31., 31.         # essieu arrière
MACH = pivot('machoire', (0, -86, 74), CAISSE)
TROMPE = pivot('trompe', (0, -90, 101), CAISSE)
VOLG = pivot('volet_g', (-47, -93, 108), CAISSE)
VOLD = pivot('volet_d', (47, -93, 108), CAISSE)
SOUP = pivot('soupape_levier', (-30, -12, 158), CAISSE)
XO, ZO = 15.8, 98.5                  # yeux
PAUPG = pivot('paupiere_g', (-XO, -94, ZO), CAISSE); PAUPD = pivot('paupiere_d', (XO, -94, ZO), CAISSE)
SRCG = pivot('sourcil_g', (-18, -92, 116), CAISSE); SRCD = pivot('sourcil_d', (18, -92, 116), CAISSE)

# ================= train d'engrenages, flanc gauche (module 8)
M8 = .8; XG, XP = -80., -73.
W46 = .4565; W14 = -W46*46/14; W36 = -W14*48/36; W30 = -W36*36/30; W22 = -W30*30/22
def F(x, y, z): return base3((x, y, z), UY, UX)
def cal(M, ph): return M@Matrix.Rotation(ph, 4, 'Z')
F46 = F(XP, YA, ZA)
F14, p14 = engrener(F46, M8, 46, 14, math.radians(150), 0.)
a14 = V(F14.translation); F48 = F(XG, a14.y, a14.z)
F36, p36 = engrener(F48, M8, 48, 36, math.radians(181), 0.)
F30, p30 = engrener(F36, M8, 36, 30, math.radians(172), p36)
F22, p22 = engrener(F30, M8, 30, 22, math.radians(188), p30)
A36, A30, A22, A48 = (V(M.translation) for M in (F36, F30, F22, F48))
roue('Roue_essieu_46', M8, 46, 3.0, F46, 'laiton', W46, trou=3.4, bras=6, moyeu=6, k=2)
roue('Pignon_14', M8, 14, 3.4, cal(F14, p14), 'acier', W14, trou=1.6, k=2)
roue('Roue_48', M8, 48, 3.0, F48, 'laiton_mat', W14, trou=2.0, bras=6, moyeu=4.6, k=2)
roue('Roue_disques_36', M8, 36, 3.0, cal(F36, p36), 'laiton', W36, trou=2.0, bras=5, moyeu=4.4, k=2)
roue('Roue_vilebrequin_30', M8, 30, 3.0, cal(F30, p30), 'cuivre', W30, trou=2.0, bras=5, moyeu=4.2, k=2)
roue('Roue_brosse_22', M8, 22, 3.0, cal(F22, p22), 'laiton_mat', W22, trou=1.6, bras=0, moyeu=3.6, k=2)
for a, x0 in ((A36, -101), (A30, -88), (A22, -104), (A48, -86)):
    cyl((-62, a.y, a.z), (x0, a.y, a.z), 1.7, 'acier_poli', 10)
    disque('Palier_train', (-65.5, a.y, a.z), UX, 4.6, 6, 'bronze', .8, 12); couronne_vis(repere((-69, a.y, a.z), -UX), 3.2, 4, .55)
    disque('Ecrou', (x0 if x0 > -90 else -84, a.y, a.z), UX, 2.6, 2.4, 'acier', .4, 6)
# platine du train : tôle ajourée, portée par le longeron gauche
def contour_platine():
    pts = [(A22.y-11, A22.z-7), (A36.y, A36.z-19), (A48.y, A48.z-22), (YA-4, ZA-14), (YA+16, ZA-2), (YA+10, ZA+20), (A48.y+4, A48.z+25), (A36.y, A36.z+28), (A30.y, A30.z+29), (A22.y-6, A22.z+28)]
    return pts
profil_x('Platine_train', [contour_platine(), cercle(YA, ZA, 5.5, 14), cercle(A48.y+1, A48.z+14, 6, 12), cercle(A36.y, A36.z+17, 7, 12), cercle(A36.y+1, A36.z-10, 5, 12), cercle(A30.y-2, A30.z+17, 6, 12), cercle(YA-17, ZA+9, 4, 10)], -69.5, -66.5, 'fer_noir', .5)
tetes([V((-69.6, y, z)) for y, z in ((A22.y-7, A22.z-4), (A22.y-3, A22.z+24), (A36.y+12, A36.z+22), (A48.y+2, A48.z+20), (YA+10, ZA+14), (YA+10, ZA-1), (A48.y, A48.z-17), (A36.y, A36.z-15))], -UX, 1.3, 'bronze')

# ---------------- moteur à deux cylindres en V, à manivelle à coulisse : le maneton glisse dans la coulisse de chaque tige (mouvement exact)
XM, RM = -110., 4.4
C = V((XM, A30.y, A30.z))
mn = disque('Plateau_manivelle', (-105.6, A30.y, A30.z), UX, 7.4, 2.2, 'laiton', .4, 20); rm = rotor(mn, W30)
with pris(rm):
    couronne_vis(repere((-106.8, A30.y, A30.z), -UX), 4.6, 4, .7)
    cyl((-106, A30.y+RM, A30.z), (-115.6, A30.y+RM, A30.z), 1.25, 'acier_poli', 10); disque('Chapeau_maneton', (-115.6, A30.y+RM, A30.z), UX, 2.2, 1.4, 'bronze', .3, 8)
    boite('Contrepoids_manivelle', (-105.6, A30.y-4.4, A30.z), (2.8, 4.6, 8), 'fonte', 1.2)
for s, dx in ((1, 1.9), (-1, -1.9)):
    fond = V((XM, A30.y+s*21, A30.z+27)); D_ = (C-fond).length; d = (C-fond).normalized(); e = UX.cross(d).normalized(); R_ = repere(fond, d)
    tour('Cylindre_moteur', arrondir([(0,-3), (5.0,-3), (5.6,-1.5), (4.3,0), (4.3,18), (5.8,19), (5.8,21.5), (2.4,21.5), (2.2,23), (0,23)], .3), R_, 'laiton' if s > 0 else 'laiton_mat', 18)
    for z in (4, 9, 14): tour('Frette_cyl', [(4.0, z-.7), (4.9, z), (4.0, z+.7)], R_, 'bronze', 18)
    couronne_vis(repere(fond-d*3, -d), 3.4, 5, .6)
    ph = .25-math.atan2(d.z, d.y)/(2*math.pi)
    Cx = C+UX*dx
    ti = tour('Tige_piston', [(0,0), (2.4,0), (2.4,2), (1.25,2), (1.25,D_-13-2.6), (2.0,D_-13-2.6), (2.0,D_-13-2.2), (0,D_-13-2.2)], repere(fond+d*13+UX*dx, d), 'acier_poli', 10); piston(ti, 2*RM, W30, ph)
    contour = [(-3.4,-6.6), (-2.2,-8), (2.2,-8), (3.4,-6.6), (3.4,6.6), (2.2,8), (-2.2,8), (-3.4,6.6)]
    fente = [(-1.3,-5.8), (1.3,-5.8), (1.3,5.8), (-1.3,5.8)]
    co = plaque('Coulisse', [contour, fente], 2.6, base3(Cx, d, UX), 'laiton' if s > 0 else 'acier', .5)
    # la coulisse glisse selon l'axe du cylindre : repère dont l'axe Z est cet axe
    cg = bpy.data.objects.new('Coulisse_guide', None); bpy.context.scene.collection.objects.link(cg)
    me = co.data
    if co.type != 'MESH':
        dg_ = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(co.evaluated_get(dg_))
    bpy.context.view_layer.update(); Wc = co.matrix_world.copy(); Rg = repere(Cx, d)
    pts_ = [Rg.inverted()@(Wc@v.co) for v in me.vertices]; faces_ = [list(f.vertices) for f in me.polygons]
    bpy.data.objects.remove(co); bpy.data.objects.remove(cg)
    co = maillage('Coulisse', pts_, faces_, 'laiton' if s > 0 else 'acier', lisse=30.); co.matrix_world = Rg; piston(co, 2*RM, W30, ph)
    b0 = fond+d*1.
    cyl((-80, b0.y, b0.z), (XM, b0.y, b0.z), 1.9, 'fer_noir', 8); disque('Tourillon_cyl', (XM+6, b0.y, b0.z), UX, 3.4, 2.4, 'bronze', .4, 10)
    boite('Chape_cyl', (-81, b0.y, b0.z), (6, 7, 7), 'fonte', .8)
    cyl((-81, b0.y, b0.z), (-64, b0.y*.5, 76), 1.6, 'fer_noir', 6)
    tube([(XM, fond.y-d.y*2, fond.z-d.z*2), (XM, fond.y+s*3, fond.z+10), (-90, -4+s*8, 96), (-66, -10+s*6, 101)], 1.7, 'cuivre', 8)
    collier((XM, fond.y+s*1.6, fond.z+5), (0, .3*s, 1), 1.7)
cyl((-90, A30.y-21, A30.z+27), (-90, A30.y+21, A30.z+27), 2.2, 'fonte', 8); tube([(-90, A30.y, A30.z+27), (-80, A30.y, A30.z+33), (-68, A30.y-4, 78)], 2.4, 'fonte')
robinet((-78, -10, 92), (1, -.3, .7), -UX, 1.7)

# ---------------- chaînes sous carters rivetés (bain d'huile) : seuls les moyeux et les regards montrent qu'elles tournent
def stade(a, b, r, n=9):
    a, b = np.array(a, float), np.array(b, float); u = (b-a)/np.linalg.norm(b-a); v = np.array((-u[1], u[0])); P = []
    for c, a0 in ((b, -math.pi/2), (a, math.pi/2)):
        for t in np.linspace(a0, a0+math.pi, n): q = c+r*(u*math.cos(t)+v*math.sin(t)); P.append((float(q[0]), float(q[1])))
    return P
def carter(a, b, r, x0, x1, mat, wa, wb, regards=(.3, .72)):
    a, b = np.array(a, float), np.array(b, float); xe = x0 if x0 < x1 else x1; xm = (x0+x1)/2; u = (b-a)/np.linalg.norm(b-a); v = np.array((-u[1], u[0])); L = np.linalg.norm(b-a)
    profil_x('Carter_chaine', stade(a, b, r), x0, x1, mat, 1.2)
    P = stade(a, b, r-.6, 9); P += [P[0]]
    tube([V((xe-.2, y, z)) for y, z in P], .9, 'laiton_mat', 6, 'Jonc_carter', k=len(P))
    tetes([V((xe-.3, *(a+u*L*t+v*sg*(r-2.6)))) for t in np.linspace(.08, .92, 8) for sg in (-1, 1)], -UX, 1.0, 'bronze')
    for t in regards:
        c = a+u*L*t; anneau('Regard_carter', (xe-.6, c[0], c[1]), UX, 3.4, 5.2, 1.6, 'laiton', 18); disque('Fond_regard', (xe-.2, c[0], c[1]), UX, 3.6, .6, 'trou', .1, 14)
        for k in (-1, 0, 1): disque('Rouleau_vu', (xe-.55, c[0]+u[0]*k*2.2, c[1]+u[1]*k*2.2), UX, .95, .5, 'acier_poli', .1, 8)
    for c, w in ((a, wa), (b, wb)):
        h = disque('Moyeu_carter', (xe-1.4, c[0], c[1]), UX, 4.8, 2.8, 'laiton', .8, 16); rh = rotor(h, w)
        with pris(rh): boite('Ecrou_moyeu', (xe-3.4, c[0], c[1]), (1.6, 4.6, 4.6), 'acier', .7)
carter((A36.y, A36.z), (YS, ZS), 9.6, -103.6, -98.6, 'tole', W36, W36)
disque('Bouchon_huile', (-101, -70, ZS+9.6), UZ, 2.6, 2.4, 'laiton', .5, 10)

# ================= châssis
for s in (1, -1):
    balayage('Longeron', [V((s*62, y, z)) for y, z in ((-100, 70), (-84, 76), (-40, 76), (20, 76), (70, 68), (152, 62))], [(-2.4,-3.8), (2.4,-3.8), (2.4,3.8), (-2.4,3.8)], 'fer_noir')
    ligne((s*64.5, -82, 76), (s*64.5, 20, 76), 6, UX*s, 1.2)
    ligne((s*64.5, 30, 74), (s*64.5, 148, 62.5), 7, UX*s, 1.2)
    # flèches avant qui portent l'arbre des disques
    tube([(s*60, -96, 72), (s*42, -112, 62), (s*36, -118, ZS)], 3.2, 'fer_noir')
    disque('Palier_arbre', (s*36, YS, ZS), UX, 5.6, 6, 'bronze', 1., 14); couronne_vis(repere((s*39.2, YS, ZS), UX*s), 4, 5, .65); graisseur((s*36, YS, ZS+5.2), UZ, 1.3)
for y, z in ((-92, 72), (-40, 76), (20, 76), (60, 70), (140, 63)): cyl((-64, y, z), (64, y, z), 2.8, 'fer_noir', 8)
cyl((-103, YS, ZS), (62, YS, ZS), 1.8, 'acier_poli', 10); disque('Bout_arbre', (63, YS, ZS), UX, 3.2, 3, 'laiton', .8, 8)
# essieu arrière et ressorts
cyl((-100, YA, ZA), (100, YA, ZA), 2.8, 'acier_poli', 12)
for s in (1, -1):
    x = s*58
    boite('Boite_essieu', (x, YA, ZA), (9, 13, 11), 'fonte', 1.6); couronne_vis(repere((x+s*4.6, YA, ZA), UX*s), 4.4, 4, .7, a0=.78); graisseur((x, YA-7, ZA+2), -UY, 1.3)
    for i in range(5):
        L = 60-i*10; balayage('Lame_ressort', [V((x, YA+t*L/2, ZA+11+i*1.5+(t*t)*9*L/60)) for t in np.linspace(-1, 1, 9)], [(-3.4,-.6), (3.4,-.6), (3.4,.8), (-3.4,.8)], 'acier' if i % 2 else 'fer_noir')
    for y in (-30, 30): cyl((x, YA+y, ZA+20), (s*62, YA+y, 67-y*.07), 1.8, 'fer_noir', 8)
    boite('Bride_ressort', (x, YA, ZA+13), (9, 6, 16), 'fer_noir', .8)
# roues arrière : bandage de fer, rais plats, moyeu de laiton
def roue_ar(c, gauche):
    c = V(c); Fm = repere(c, UX); w = W46
    m = tour('Moyeu_roue', arrondir([(0,-7), (5,-7), (6,-5.4), (9,-4.6), (9,4.6), (6,5.4), (5,7), (0,7)], .6), Fm, 'laiton', 18); r = rotor(m, w)
    with pris(r):
        tour('Bandage', arrondir([(27.4,-6), (30,-6.2), (RA,-4.6), (RA,4.6), (30,6.2), (27.4,6), (27.4,-6)], .4), Fm, 'fer_noir', 36)
        tour('Jante', [(23.5,-3.4), (27.8,-4.4), (27.8,4.4), (23.5,3.4), (23.5,-3.4)], Fm, 'email_bleu', 36)
        for i in range(8):
            a = 2*math.pi*(i+.2)/8; d = V((0, math.cos(a), math.sin(a))); boite('Rai', (0,0,0), (3.4, 17.5, 4.4), 'laiton_mat' if (gauche < 0 and i == 3) else 'email_bleu', .9, Matrix.Translation(c+d*16)@Matrix.Rotation(a, 4, 'X'))
        for s in (1, -1):
            couronne_vis(repere(c+UX*s*4.8, UX*s), 7.3, 6, .8); tour('Chapeau', arrondir([(3.8,0), (3.8,2), (2,3.6), (0,4)], .5), repere(c+UX*s*6.6, UX*s), 'bronze', 12)
            tetes([c+V((s*4.2, 25.7*math.cos(a), 25.7*math.sin(a))) for a in np.arange(10)*math.pi/5], UX*s, 1.0, 'acier')
for s in (1, -1): roue_ar((s*94, YA, ZA), s)
# garde-boue des roues arrière
for s in (1, -1):
    pts = [V((s*94, YA+36*math.cos(a), ZA+36*math.sin(a))) for a in np.linspace(math.radians(20 if s > 0 else 34), math.radians(168), 16)]
    balayage('Garde_boue', pts, [(-8,0), (-7,1.4), (7,1.4), (8,0), (6.4,.4), (-6.4,.4)], 'tole' if s > 0 else 'tole_rouillee', haut=UX)
    for i in (3, 12): cyl(pts[i]+V((-s*5, 0, .6)), (s*61, pts[i].y, max(63, pts[i].z-4)), 1.4, 'fer_noir', 6)
    tetes([pts[i]+(pts[i]-V((s*94, YA, ZA))).normalized()*1.4 for i in range(1, 15, 3)], UZ, 1.0, 'acier')
# roulette avant pivotante
YR, RR = -84., 17.
ro = tour('Moyeu_roulette', arrondir([(0,-7), (4,-7), (5,-5), (5,5), (4,7), (0,7)], .6), repere((0, YR, RR), UX), 'laiton', 14); rr_ = rotor(ro, W46*RA/RR)
with pris(rr_):
    tour('Bandage_roulette', arrondir([(12,-5.4), (15.4,-5.6), (RR,-3.6), (RR,3.6), (15.4,5.6), (12,5.4), (12,-5.4)], .5), repere((0, YR, RR), UX), 'fer_noir', 28)
    tour('Voile', [(5,-2), (12.4,-3), (12.4,3), (5,2)], repere((0, YR, RR), UX), 'peinture_rouge', 28)
    for s in (1, -1): tetes([V((s*3, YR+9*math.cos(a), RR+9*math.sin(a))) for a in np.arange(6)*math.pi/3], UX*s, 1.2, 'acier')
cyl((-11, YR, RR), (11, YR, RR), 1.6, 'acier', 8)
for s in (1, -1): tube([(s*9.5, YR, RR), (s*9.5, YR-2, 32), (s*7, YR+2, 40), (0, YR+4, 43)], 2.2, 'fer_noir')
cyl((0, YR+4, 40), (0, YR+4, 62), 3.6, 'fer_noir', 12); anneau('Couronne_pivot', (0, YR+4, 45), UZ, 3, 7.4, 2.4, 'laiton', 18); couronne_vis(repere((0, YR+4, 46.2), UZ), 5.6, 6, .7); graisseur((3.0, YR+2, 56), UX, 1.2)
tube([(0, YR+4, 60), (0, -86, 70), (0, -92, 72)], 4, 'fonte')

# ================= rouleau-brosse : Ø 60 x 180, bras flottants sur l'axe du pignon menant
BRAS = pivot('bras_brosse', A22, CAISSE)
with pris(BRAS):
    carter((A22.y, A22.z), (YB, ZB), 8.2, -99.4, -95.4, 'tole_rouillee', W22, W22, regards=(.5,))
    ame = tour('Ame_brosse', arrondir([(0,-90), (13,-90), (14,-88), (14,88), (13,90), (0,90)], .6), repere((0, YB, ZB), UX), 'tole', 18)
    rb = rotor(ame, W22, parent=BRAS)
    with pris(rb):
        VV = []; FF = []; VV2 = []; FF2 = []
        for i in range(8):
            a = 2*math.pi*i/8
            x = -87.
            while x < 87:
                lg = float(rg.uniform(4.6, 6.6)); r1 = float(rg.uniform(28.2, 29.6)) if x < 62 else float(rg.uniform(25.5, 27.5)); tw = a+x*.0045+float(rg.uniform(-.02, .02))
                bx = x+lg/2; e = V((0, math.cos(tw), math.sin(tw))); t = V((0, -math.sin(tw), math.cos(tw))); P0 = V((bx, YB, ZB))+e*13.6; P1 = V((bx+float(rg.uniform(-.8,.8)), YB, ZB))+e*r1-t*4.5
                L_, Fz = (VV, FF) if (i+int((x+87)//22)) % 6 else (VV2, FF2); k = len(L_)
                for P, w_ in ((P0, lg*.42), (P1, lg*.36)):
                    for dx, dt in ((-w_, -.55), (w_, -.55), (w_, .55), (-w_, .55)): L_.append(P+UX*dx+t*dt)
                Fz += [[k, k+1, k+5, k+4], [k+1, k+2, k+6, k+5], [k+2, k+3, k+7, k+6], [k+3, k, k+4, k+7], [k+4, k+5, k+6, k+7]]
                x += lg+.5
            boite('Porte_lamelles', (0,0,0), (176, 3.4, 2.2), 'fer_noir', .4, Matrix.Translation((0, YB, ZB))@Matrix.Rotation(a, 4, 'X')@Matrix.Translation((0, -1.4, 14.4)))
        maillage('Lamelles', VV, FF, 'acier', lisse=30.); maillage('Lamelles_neuves', VV2, FF2, 'acier_poli', lisse=30.)
        for s in (1, -1):
            disque('Flasque_brosse', (s*89, YB, ZB), UX, 19, 2.4, 'bronze', .6, 24); couronne_vis(repere((s*90.3, YB, ZB), UX*s), 15, 5, 1.0)
    cyl((-97, YB, ZB), (94, YB, ZB), 2.2, 'acier_poli', 10)
    for s in (1, -1):
        x = s*92.5 if s > 0 else -92.5
        longeron((x, A22.y, A22.z), (x, YB, ZB), UX, 5.6, 6.6, 2.6, 0, 'fonte', 2)
        disque('Palier_brosse', (x, YB, ZB), UX, 6, 4.2, 'bronze', .8, 16); couronne_vis(repere((x+s*2.2, YB, ZB), UX*s), 4.4, 5, .65); graisseur((x, YB, ZB+6), UZ, 1.3)
        disque('Moyeu_bras', (x, A22.y, A22.z), UX, 5, 3.6, 'laiton_mat', .6, 14)
    # traverse qui lie les deux bras, avec anneau de levage
    tube([(92.5, -14, 39), (84, -10, 60), (60, -10, 68)], 2.0, 'fer_noir')
cyl((-70, A22.y, A22.z), (-62, A22.y, A22.z), 4, 'fonte', 10); cyl((-64, A22.y, A22.z), (94, A22.y, A22.z), 1.5, 'acier', 10)
boite('Palier_droit_bras', (62, A22.y, 62), (5, 7, 24), 'fonte', 1.)
# vérin de relevage de la brosse
verin((60, -44, 80), (60, -10, 68), 6, 2.6, .45, pivots=(CAISSE, BRAS))
# capot de brosse : tôle cintrée ajourée de fentes, bavette de mailles
def capot_brosse():
    for x0, x1, mat, a0, a1 in ((-86, -32, 'email_bleu', 45, 148), (-32, 22, 'email_bleu', 45, 160), (22, 60, 'tole_rouillee', 52, 148), (60, 86, 'email_bleu', 45, 140)):
        pts = [(YB+33.5*math.cos(math.radians(a)), ZB+33.5*math.sin(math.radians(a))) for a in np.linspace(a0, a1, 12)]
        pts += [(YB+35*math.cos(math.radians(a)), ZB+35*math.sin(math.radians(a))) for a in np.linspace(a1, a0, 12)]
        profil_x('Capot_brosse', pts, x0+.3, x1-.3, mat, .3)
        for x in (x0+2.4, x1-2.4): tetes([V((x, YB+35.2*math.cos(math.radians(a)), ZB+35.2*math.sin(math.radians(a)))) for a in np.linspace(a0+8, a1-8, 4)], (0, 0, 1), 1.0, 'bronze')
    for x in (-86, -32, 22, 60, 86):
        balayage('Couvre_joint', [V((x, YB+35.4*math.cos(math.radians(a)), ZB+35.4*math.sin(math.radians(a)))) for a in np.linspace(50, 142, 12)], [(-1.4,-.6), (1.4,-.6), (1,.9), (-1,.9)], 'laiton', haut=UX)
    for x in (-58, -18, 40): cyl((x, YB+4, ZB+34), (x, -40, 78), 1.6, 'fer_noir', 6)
with pris(CAISSE): capot_brosse()

# ================= tambour aimanté et bac à limaille
YT, ZT = 14., 57.
tb = tour('Virole_laiton', arrondir([(0,-78), (13,-78), (15,-77), (15,77), (13,78), (0,78)], .5), repere((5, YT, ZT), UX), 'laiton_mat', 24); rt = rotor(tb, .5)
with pris(rt):
    for x in (-66, 8, 76): anneau('Rayure', (x, YT, ZT), UX, 14.6, 15.4, 1.0, 'laiton', 24, .1)
    for x, s in ((-74, -1), (84, 1)): couronne_vis(repere((x-s*1., YT, ZT), UX*s), 11, 8, .8)
cyl((-77, YT, ZT), (89, YT, ZT), 2, 'acier', 10)
for x in (-75, 87): boite('Chape_tambour', (x, YT+2, ZT+10), (3, 8, 26), 'fonte', .8); disque('Ecrou_axe', (x+(1.8 if x > 0 else -1.8), YT, ZT), UX, 3, 2, 'acier', .4, 6)
cyl((-75, 16, 75), (87, 16, 75), 1.8, 'fer_noir', 8)
# barbe de limaille aux extrémités
pp = []; nn = []
for _ in range(36):
    x = float(rg.choice([-68, 77]))+float(rg.normal(0, 3)); a = float(rg.uniform(.2, 3.0)); d = V((float(rg.normal(0,.3)), math.cos(a), math.sin(a))).normalized(); pp.append(V((x, YT, ZT))+d*15); nn.append(d)
rivets(pp, nn, .5, 'fer_noir', 5.0, 'Barbe_limaille')
# bac à limaille, flanc droit
for dx, dy, dz, sx, sy, sz in ((0,-11,0,24,1.6,22), (0,11,0,24,1.6,22), (-12,0,0,1.6,23,22), (12,0,0,1.6,23,22), (0,0,-11,24,23,1.6)):
    boite('Bac_limaille', (80+dx, 44+dy, 49+dz), (sx, sy, sz), 'tole_rouillee', .4)
for i in range(24): boite('Limaille', (80+float(rg.uniform(-9,9)), 44+float(rg.uniform(-8,8)), 59.5+float(rg.uniform(0,.3))), (float(rg.uniform(1,4)), 1, .8), 'fer_noir' if i % 3 else 'acier', .2, None)
boite('Fond_limaille', (80, 44, 48.5), (22.6, 20.6, 22), 'fer_noir', .4)
profil_x('Goulotte', [(20, 68), (22, 71), (40, 60), (38, 58)], 70, 90, 'tole', .3)
for x in (68.6,): boite('Attache_bac', (65, 44, 58), (8, 5, 5), 'fer_noir', .6)
for y in (32.5, 55.5): ligne((70, y, 56), (90, y, 56), 4, UY*(1 if y > 44 else -1), .9)
tube([(68, y, 60) for y in (33,)]+[(94, 33, 62), (94, 55, 62), (68, 55, 60)], .9, 'laiton', 6, 'Anse_bac')

# ================= accumulateur de vapeur (la « petite chaudière »)
with pris(CAISSE):
    CA = V((0, -18, 115)); RAC = 36.
    tour('Accumulateur', arrondir([(0,-86), (14,-84.5), (27,-80), (34,-74), (RAC,-68), (RAC,68), (34,74), (27,80), (14,84.5), (0,86)], .6), repere(CA, UX), 'tole', 30)
    for x in (-66, -40, 40, 66):
        anneau('Frette', CA+UX*x, UX, RAC-.4, RAC+1.3, 4.6, 'laiton' if abs(x) > 50 else 'fer_noir', 28)
        tetes([CA+V((x, math.cos(a)*(RAC+1.3), math.sin(a)*(RAC+1.3))) for a in np.arange(0, 2*math.pi, 2*math.pi/20)][:], (0, 0, 1), 0.1) if False else None
        rivets([CA+V((x, math.cos(a)*(RAC+1.3), math.sin(a)*(RAC+1.3))) for a in np.arange(14)*math.pi/7], [V((0, math.cos(a), math.sin(a))) for a in np.arange(14)*math.pi/7], 1.1, 'bronze')
    for s in (1, -1):
        rivets([CA+V((s*71, math.cos(a)*35.2, math.sin(a)*35.2)) for a in np.arange(24)*math.pi/12], [V((s*.45, math.cos(a), math.sin(a))) for a in np.arange(24)*math.pi/12], 1.1, 'bronze')
        anneau('Trappe_fond', CA+UX*s*85, UX, 8, 13, 3, 'fer_noir', 20); disque('Tampon', CA+UX*s*86.2, UX, 8.4, 2.4, 'bronze', .8, 16); couronne_vis(repere(CA+UX*s*86.6, UX*s), 10.6, 8, 1.0)
        # berceaux
        for x in (-52, 52):
            profil_x('Berceau', [(-44, 72), (8, 72), (8, 84)]+[(CA.y+(RAC-.6)*math.cos(a), CA.z+(RAC-.6)*math.sin(a)) for a in np.linspace(-.82, -2.32, 9)]+[(-44, 84)], x-3, x+3, 'fonte', .8)
    # plaque rapportée sur la panse : une tôle refaite, de travers
    pts = [V((float(x), CA.y+(RAC+.9)*math.cos(a), CA.z+(RAC+.9)*math.sin(a))) for x, a in [(14, a) for a in np.linspace(1.55, 2.5, 8)]]
    for i, (x0, x1, a0, a1, mat) in enumerate(((10, 34, 1.5, 2.45, 'zinc'),)):
        sec = [(CA.y+(RAC+r)*math.cos(a), CA.z+(RAC+r)*math.sin(a)) for r, aa in ((.1, np.linspace(a0, a1, 10)), (1.0, np.linspace(a1, a0, 10))) for a in aa]
        profil_x('Piece_rapportee', sec, x0, x1, mat, .2)
        for x in (x0+2, x1-2): rivets([V((x, CA.y+(RAC+1)*math.cos(a), CA.z+(RAC+1)*math.sin(a))) for a in np.linspace(a0+.08, a1-.08, 5)], [V((0, math.cos(a), math.sin(a))) for a in np.linspace(a0+.08, a1-.08, 5)], 1.1, 'acier')
    # dôme de prise de vapeur, soupape à levier et contrepoids
    Fd = repere((-18, -12, 149), UZ)
    tour('Dome', arrondir([(0,-2), (13,-2), (13,1), (10,2), (10,7), (8,11), (4,13), (0,13.6)], .8), Fd, 'laiton', 24); couronne_vis(repere((-18, -12, 150.2), UZ), 11.6, 6, 1.0)
    cyl((-18, -12, 160), (-18, -12, 165), 2.4, 'bronze', 10); cyl((-30, -12, 148), (-30, -12, 159), 1.6, 'acier', 8)
    vapeur((-18, -16, 165), (0, -.3, 1), .5, .14, 1.4, rythme=.25)
    # manomètre face avant droite
    cadran(repere((26, -47.5, 134), (0, -1, .25)), 8.4, 16, 13, 9, animer=(.04, 2.2)); tube([(26, -49, 134), (26, -44, 140), (26, -40, 143)], 1.4, 'cuivre')
    # niveau à verre et purge, fond droit
    cyl((89, -38, 100), (89, -38, 132), 1.9, 'verre', 8); cyl((89, -38, 100), (89, -38, 115), 1.2, 'email_bleu', 6)
    for z in (99, 133): boite('Monture_niveau', (87, -37, z), (7, 6, 4), 'laiton', .8); cyl((86, -36, z), (78, -30, z), 1.4, 'laiton', 6)
    for dy in (-2.0, 2.0): cyl((89, -38+dy, 101), (89, -38+dy, 131), .5, 'laiton_mat', 5)
    # conduite de prise : dôme -> moteur
    conduite([(-24, -12, 156), (-48, -12, 162), (-68, -12, 152), (-72, -12, 130), (-66, -10, 101)], 2.6, 'cuivre'); robinet((-58, -12, 160.6), (-1, 0, -.15), UZ, 2.6)
    for p, d in (((-72, -12, 138), UZ), ((-66, -10, 103), (-.4, 0, 1))): bride(p, d, 2.6)
    cyl((-66, -13, 101), (-66, -4, 101), 3, 'bronze', 10)
    cyl((66, -28, 80), (66, -28, 68), 1.6, 'bronze', 8); robinet((66, -28, 74), UZ, UX, 1.6); tube([(66, -28, 69), (68, -30, 62), (74, -32, 56)], 1.2, 'cuivre')
    vapeur((74, -32, 55), (.4, -.2, -1), .2, .08, .8, genre='goutte', rythme=.6)
with pris(SOUP):
    cyl((-30, -12, 158), (-6, -12, 166), 1.1, 'acier', 8); disque('Contrepoids', (-8, -12, 165.2), (1, 0, .33), 4.4, 4.4, 'fonte', 1., 12); disque('Axe_soupape', (-30, -12, 158), UY, 2.4, 4, 'bronze', .5, 8)
with pris(CAISSE):
    cyl((-18, -12, 164), (-18, -12, 162), 3, 'bronze', 10)
    # bouche de prêt à baïonnette, flanc droit : par là le Dameur la nourrit
    conduite([(62, -2, 134), (80, 6, 140), (98, 6, 128), (99, 6, 108)], 3.2, 'cuivre'); robinet((89, 6, 135.6), (1, 0, -.6), (.3, -1, .2), 3.2)
    Fb = repere((99, 6, 108), (.15, 0, -1))
    tour('Bouche_pret', arrondir([(0,-2), (4.6,-2), (4.8,2), (6.4,3), (6.4,7), (5,8), (5,11), (3.4,11), (3.4,6), (0,6)], .5), Fb, 'bronze', 16)
    for a in (0, math.pi): boite('Ergot', (0,0,0), (3, 2.2, 2.2), 'acier_poli', .3, Fb@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((5.9, 0, 9)))
    chaine([V((99+4*math.sin(t*3), 11+t*6, 104-18*math.sin(math.pi*t))) for t in np.linspace(0, 1, 10)], 2.4, 1, False)
    disque('Bouchon_prêt', (99, 18, 101), UY, 5, 2.4, 'laiton', .5, 14)
    cyl((80, 6, 122), (99, 6, 120), 1.4, 'fer_noir', 6)

# ================= visage : bougon, entre les phares
with pris(CAISSE):
    masque = [(-31, 70), (31, 70), (35, 92), (32, 112), (12, 116), (0, 109), (-12, 116), (-32, 112), (-35, 92)]
    def F_(y): return base3((0, y, 0), UX, -UY)      # plan XZ, face vers -Y
    plaque('Masque', [masque, cercle(-XO, ZO, 11.6, 22), cercle(XO, ZO, 11.6, 22), [(-22, 70.8), (-20, 78), (-10, 84), (10, 84), (20, 78), (22, 70.8)]], 5, F_(-88), 'laiton', 1.0)
    boite('Fond_masque', (0, -80, 92), (60, 8, 40), 'fer_noir', 2.)
    tetes([V((x*.91, -90.6, 93+(z-93)*.86)) for x, z in masque], -UY, 1.5, 'acier')
    for x in np.linspace(-27, 27, 7): tetes([V((float(x), -90.6, 90 if abs(x) > 22 else 89))], -UY, .9, 'bronze')
    # yeux : grandes lentilles ambre, paupières de fonte et sourcils de tôle mobiles
    for s in (1, -1):
        c = V((s*XO, -90, ZO))
        anneau('Orbite', c, -UY, 10.6, 13.6, 4.2, 'fer_noir', 24); anneau('Bague_oeil', c-UY*2.0, -UY, 10, 12.2, 1.8, 'laiton' , 24)
        tour('Lentille', [(10.8, -.4), (8.6, 2.0), (5, 4.0), (0, 4.8)], repere(c, -UY), 'verre_ambre', 22)
        disque('Fond_oeil', c+UY*1.6, -UY, 11.2, 1.6, 'trou', .1, 18); cyl(c+UY*1.6, c+V((-s*2.2, -.4, -1.6)), 2.4, 'laiton', 8)
        disque('Pupille_lampe', c+UY*.4+V((-s*2.2, 0, -1.6)), -UY, 4.4, 1, 'lampe', .2, 16); disque('Iris', c-UY*.2+V((-s*2.2, 0, -1.6)), -UY, 1.5, .6, 'trou', .1, 10)
        couronne_vis(repere(c-UY*2.4, -UY), 12.4, 8, .65, a0=.3)
        ancre('regard', (s*XO, -95, ZO), -UY)
    lampe((0, -104, ZO), 22, (1., .6, .2), 3.0)
    # joues : ouïes obliques
    for s in (1, -1):
        for k in range(4): boite('Ouie', (0,0,0), (10, 2, 2.2), 'fer_noir', .5, Matrix.Translation((s*27, -91, 80+k*4.6))@Matrix.Rotation(math.radians(s*18), 4, 'Y'))
    # dents de la grille : barreaux de longueurs inégales, en moue
    for i, x in enumerate(np.linspace(-17, 17, 8)):
        zt = 85.6-(abs(x)/21)**2*9
        cyl((float(x), -87, 70.5), (float(x), -88.5, zt), 1.25, 'acier' if i != 5 else 'bronze', 8)
    boite('Gorge', (0, -83, 78), (44, 3, 17), 'trou', .5)
    # toiture du museau : raccord jusqu'à l'accumulateur
    profil_x('Museau', [(-86, 108), (-78, 118), (-58, 120), (-46, 108), (-46, 84), (-84, 84)], -30, 30, 'email_bleu', 2.)
    ligne((-27, -76, 120), (-27, -59, 121.6), 4, UZ, 1.1); ligne((27, -76, 120), (27, -59, 121.6), 4, UZ, 1.1)
    for x in (-18, -9, 0, 9, 18): boite('Fente_museau', (x, -68, 120), (2.4, 15, 1.6), 'fer_noir', .4)
    plaque_id((0, -90.7, 64.5), -UY, [('GLANEUSE 4-0231', 2.6), ('PROPRIÉTÉ DE LA FONDERIE', 1.5)], 38, 9)
    boite('Support_plaque', (0, -87, 67), (32, 6, 6), 'fer_noir', .8)
# mâchoire : bavette-pelle de tôle qui mâche
with pris(MACH):
    for s in (1, -1): cyl((s*30, -86, 74), (s*30, -94.5, 60), 2, 'fer_noir', 8); disque('Axe_machoire', (s*32, -86, 74), UX, 3.2, 4, 'bronze', .6, 10)
    balayage('Levre_basse', [V((x, -95+(x/34)**2*4, 66-(x/34)**2*9)) for x in np.linspace(-34, 34, 13)], [(-3,-3.4), (2,-3.4), (3,2), (-1,3)], 'fer_noir')
    for x in np.linspace(-27, 27, 7): tetes([V((float(x), -97.8+(x/34)**2*4, 65-(x/34)**2*9))], -UY, 1.3, 'acier')
for s, PP in ((-1, PAUPG), (1, PAUPD)):
    with pris(PP):
        c = V((s*XO, -90, ZO))
        arc = [(11.8*math.cos(a), 11.8*math.sin(a)) for a in np.linspace(math.radians(14), math.radians(166), 14)]
        plaque('Paupiere', [arc+[(-7, 2.0), (0, 1.4), (7, 2.0)]], 1.5, base3(c+V((0, -5.6, 1.6)), (1, 0, s*.16), -UY), 'fonte', .4)
        tube([c+V((x, -6.6, 1.6+z)) for x, z in ((-11.4, 2.8-s*1.8), (-7, 2.0-s*1.1), (0, 1.4), (7, 2.0+s*1.1), (11.4, 2.8+s*1.8))], .9, 'laiton', 6, 'Cil', k=9)
        disque('Axe_paupiere', c+V((s*12.6, -3.8, 2)), -UY, 2.0, 4.4, 'bronze', .5, 10)
for s, PP in ((-1, SRCG), (1, SRCD)):
    with pris(PP):
        d = V((s*31, 0, 7)); Mx = base3((s*18, -93, 115.5), d*s, UZ)
        boite('Levre_capot', (0, 0, 0), (33, 11, 5.8), 'email_bleu', 2.0, Mx)
        boite('Liston', (0, -5.3, -2.6), (33.4, 1.8, 2.2), 'laiton', .6, Mx)
        for k in range(4): tetes([Mx@V((-12+k*8, -5.8, 1))], -UY, 1.2, 'bronze')
        cyl((s*18, -92, 115.5), (s*18, -80, 114), 1.6, 'acier', 8)
# trompe à deux tons : deux pavillons inégaux au-dessus des yeux, poire métallique à soufflet
with pris(TROMPE):
    for x, z, L, R_, mat in ((-5.5, 130, 30, 8, 'laiton'), (8, 127, 19, 5.6, 'cuivre')):
        Ft = repere((x, -80, z), (x*.075, -1, .12))
        tour('Pavillon_trompe', arrondir([(0,0), (2.2,0), (2.2,L*.4), (3,L*.62), (4.8,L*.82), (R_,L), (R_*.92,L), (3.4,L*.76), (1.2,L*.5), (0,L*.5)], .15), Ft, mat, 20)
        anneau('Levre_pavillon', Ft@V((0,0,L)), Ft.to_3x3()@UZ, R_-.9, R_+.6, 1.4, 'laiton_mat', 20)
        anneau('Collier_trompe', Ft@V((0,0,L*.3)), Ft.to_3x3()@UZ, 2, 3.4, 2, 'bronze', 12)
        cyl((x, -76, z), (x, -66, 118), 1.6, 'fer_noir', 8)
with pris(CAISSE):
    tube([(-5.5, -80, 130), (-6, -68, 133), (-10, -56, 135), (-18, -48, 136)], 1.6, 'laiton', 8); tube([(8, -80, 127), (10, -68, 129), (14, -52, 132)], 1.3, 'cuivre', 8)

# ---------------- phares
for s, VOL, R_ in ((-1, VOLG, 13.2), (1, VOLD, 11.6)):
    c = V((s*48, -92, 98 if s < 0 else 97)); Fp = repere(c, -UY)
    with pris(CAISSE):
        tour('Corps_phare', arrondir([(0,-15), (5,-14.4), (10,-11), (R_-1,-4), (R_,0), (R_,4.5), (R_+1.4,5), (R_+1.4,7), (R_-1.6,7), (R_-2.2,4), (0,4)], .5), Fp, 'laiton' if s < 0 else 'laiton_mat', 28)
        disque('Reflecteur', c-UY*3.4, -UY, R_-3, 1.6, 'acier_poli', .3, 24); disque('Filament_phare', c-UY*4.4, -UY, 4.4, 1.2, 'lampe', .3, 12)
        tour('Verre_phare', [(R_-1.8, 0), (R_*.6, 2.2), (0, 3.2)], repere(c-UY*5.6, -UY), 'verre', 28)
        for x in (-R_*.45, R_*.45): balayage('Cage_phare', [c+V((x, -6.4-3.4*math.sqrt(max(0, 1-(t*t+(x/R_)**2))), t*(R_-.6))) for t in np.linspace(-.88, .88, 9)], [(-.55,-.5), (.55,-.5), (.55,.5), (-.55,.5)], 'fer_noir', haut=UX)
        couronne_vis(repere(c-UY*7.1, -UY), R_-.1, 7, .8)
        tube([(s*60, -84, 74), (s*58, -86, 84), (s*50, -85, 90)], 3, 'fer_noir'); disque('Rotule_phare', (s*49, -85, 90), UY, 4.4, 6, 'bronze', .8, 12)
        tube([(s*47, -78, c.z), (s*44, -66, c.z-4), (s*36, -52, 90), (s*30, -44, 84)], 1.1, 'fer_noir', 6)
        cyl((s*47, -79, c.z), (s*47, -76, c.z), 3, 'porcelaine', 10)
    lampe((s*47, -104, c.z), 110, portee=10., d=(0, -1, -.25), angle=80, parent=CAISSE)
    with pris(VOL):
        cyl((s*47-R_*.8, -93, c.z+R_*.8 if False else 108), (s*47+R_*.8, -93, 108), 1.0, 'acier', 6) if False else None
        # visière : calotte de tôle qui bascule sur le verre, inclinée vers le museau (l'air renfrogné)
        a0, a1 = (math.radians(20), math.radians(178)) if s < 0 else (math.radians(2), math.radians(160))
        for k, (y0, y1, rr_o) in enumerate(((-96, -101, R_+1.8), (-100.6, -105, R_+2.4))):
            sec = [(rr_o*math.cos(a), rr_o*math.sin(a)) for a in np.linspace(a0, a1, 14)]+[((rr_o-1.3)*math.cos(a), (rr_o-1.3)*math.sin(a)) for a in np.linspace(a1, a0, 14)]
            plaque('Visiere', [[(x, z) for x, z in sec]], 5.2, base3((s*47, (y0+y1)/2, c.z), UX, -UY), 'peinture_noire' if k == 0 else 'fonte', .3)
        for a in (a0, a1): cyl((s*47+(R_+1.6)*math.cos(a), -98, c.z+(R_+1.6)*math.sin(a)), (s*47+(R_+1.6)*math.cos(a), -92, c.z+(R_+1.6)*math.sin(a)), 1.3, 'laiton', 8)
# les visières pivotent autour de l'axe optique des phares
for p, s in ((VOLG, -1), (VOLD, 1)): pass

# ================= coffre à cendre bombé
def coffre_profil(e=0.): return [(36-e, 70-e), (44, 56-e), (146, 50-e), (164+e, 66), (170+e, 90), (168+e, 108), (161+e, 124+e), (38-e, 124+e), (32-e, 108), (32-e, 88)]
with pris(CAISSE):
    XC = 62.
    for s in (1, -1):
        hole = cercle(118, 92, 15, 20) if s < 0 else [(70, 80), (110, 80), (110, 106), (70, 106)]
        profil_x('Flanc_coffre', [coffre_profil(), hole], s*XC-1.6, s*XC+1.6, 'email_bleu', .8)
    prof = coffre_profil()
    for i in range(len(prof)):
        (y0, z0), (y1, z1) = prof[i], prof[(i+1) % len(prof)]
        if z0 > 123 and z1 > 123: continue
        d = V((0, y1-y0, z1-z0)); boite('Paroi_coffre', (0,0,0), (XC*2-2, d.length+1, 2.6), 'email_bleu', .5, base3((0, (y0+y1)/2, (z0+z1)/2), UX, UX.cross(d)))
    for s in (1, -1):
        for i in range(len(prof)):
            (y0, z0), (y1, z1) = prof[i], prof[(i+1) % len(prof)]
            cyl((s*(XC+.6), y0, z0), (s*(XC+.6), y1, z1), 2.0, 'fer_noir' if z0 < 100 else 'laiton_mat', 8)
            k = max(1, int(math.hypot(y1-y0, z1-z0)/14)); cy, cz = 100, 90
            tetes([V((s*(XC+1.7), y0+(y1-y0)*(j+.5)/k+(cy-y0)*.06, z0+(z1-z0)*(j+.5)/k+(cz-z0)*.08)) for j in range(k)], UX*s, 1.25, 'bronze')
    # nervures bombées à l'arrière
    for x in (-38, 0, 38):
        balayage('Nervure', [V((x, y, z)) for y, z in ((147, 49.4), (165.4, 66), (171.4, 90), (169.4, 108), (162, 125))], [(-2.4,-1.2), (2.4,-1.2), (1.6,1.6), (-1.6,1.6)], 'fer_noir', haut=UX)
        tetes([V((x, 172.8, z)) for z in (84, 96)], UY, 1.4, 'bronze')
    # hublot gauche : on voit la cendre
    anneau('Cadre_hublot', (-64, 118, 92), UX, 14.6, 19, 2.6, 'laiton', 24); disque('Vitre_hublot', (-63.6, 118, 92), UX, 15.4, .6, 'vitre_sale', .1, 24); couronne_vis(repere((-65.5, 118, 92), -UX), 16.8, 10, .9)
    # trappe de vidange droite, à verrou
    plaque('Trappe_vidange', [[(68, 78), (112, 78), (112, 108), (68, 108)], [(76, 98), (104, 98), (104, 101), (76, 101)]], 2.4, base3((64.4, 0, 0), UY, UX), 'tole_rouillee', .6)
    for y in (78, 92): cyl((65.6, y-0, 108), (65.6, y+10, 108), 2.0, 'fer_noir', 8)
    tetes([V((65.8, y, z)) for y in (71, 90, 109) for z in (81, 105)], UX, 1.2, 'acier'); cyl((66, 90, 84), (71, 90, 84), 2.2, 'laiton', 10); cyl((71, 80, 84), (71, 94, 84), 1.3, 'acier_poli', 8)
    boite('Fond_trou', (58, 90, 93), (2, 42, 28), 'trou', .2)
    # tiroir des objets perdus, sous le coffre
    boite('Tiroir', (-14, 154, 45), (64, 30, 13), 'peinture_creme', 1.)
    boite('Facade_tiroir', (-14, 170, 45), (68, 2.6, 16), 'laiton_mat', .8)
    for x in (-32, 4): disque('Bouton_tiroir', (x, 172.6, 45), UY, 2.4, 3, 'laiton', .6, 10)
    disque('Entree_cle', (-14, 171.4, 46), UY, 1.8, .8, 'trou', .1, 8); tetes([V((x, 171.4, z)) for x in (-45, 17) for z in (39, 51)], UY, 1.1, 'acier')
    for x in (-48, 20): boite('Glissiere_tiroir', (x, 148, 50), (3, 40, 6), 'fer_noir', .5)
    # butoirs arrière, feu rouge
    cyl((34, 168, 60), (34, 148, 57), 2.0, 'fer_noir', 8); disque('Feu_cadre', (34, 169, 60), UY, 6, 3, 'laiton', .8, 14); disque('Feu_rouge', (34, 170.6, 60), UY, 3.8, 1.2, 'signal_rouge', .4, 12)
    ancre('panneau', (-20, 173.4, 112), (0, 1, 0), id='cons_bague_cendre', largeur=.3) if False else None
    plaque_id((-19, 167.4, 112), UY, [('CENDRE  4e SECTEUR', 2.6), ('UN ONZIÈME MANQUE, TU PAIES', 1.7)], 34, 9)
    plaque_id((-63.8, 56+22, 66-4) if False else (-64.4, 70, 70), -UX, [('K-M06  30 th', 2.0)], 18, 5)
    # la cendre dans le coffre
    P = []; FF = []; nx, ny = 17, 17
    for i in range(nx):
        for j in range(ny):
            x = -59+118*i/(nx-1); y = 40+120*j/(ny-1); h = 104+13*math.exp(-((x+8)**2/1400+(y-112)**2/1600))+float(rg.uniform(-1.4, 1.4)); P.append((x, y, h))
    for i in range(nx-1):
        for j in range(ny-1): k = i*ny+j; FF.append([k, k+ny, k+ny+1, k+1])
    maillage('Tas_de_cendre', P, FF, 'cendre', lisse=20.)
    for i in range(26): boite('Debris', (lambda x, y: (x, y, 104.6+13*math.exp(-((x+8)**2/1400+(y-112)**2/1600))))(float(rg.uniform(-45, 45)), float(rg.uniform(60, 140))), (float(rg.uniform(3, 8)), float(rg.uniform(2, 5)), 3.2), ('fer_noir', 'acier', 'brique', 'laiton_mat')[i % 4], .3, None)
# couvercle bombé, charnière à l'arrière
with pris(COUV):
    def dome(y): t = (y-35)/128; return 124+30*math.sin(math.pi*min(.985, max(.015, t*.93+.035)))**.6
    ys = np.linspace(35, 163, 17)
    for x0, x1, mat, k in ((-64, -34, 'email_bleu', 1.), (-34, 0, 'email_bleu', 1.02), (0, 34, 'tole', 1.02), (34, 64, 'email_bleu', 1.)):
        pts = [(float(y), float(124+(dome(y)-124)*k)) for y in ys]; sec = pts+[(y, z-2.4) for y, z in pts[::-1]]
        profil_x('Couvercle', sec, x0+.2, x1-.2, mat, .3)
    for x in (-64, -34, 0, 34, 64):
        balayage('Cote_couvercle', [V((x, float(y), float(dome(y))+.8)) for y in ys], [(-2,-1.4), (2,-1.4), (1.4,1.2), (-1.4,1.2)], 'fer_noir' if abs(x) < 50 else 'laiton_mat', haut=UX)
        tetes([V((x, float(y), float(dome(y))+2)) for y in np.linspace(44, 154, 5)], UZ, 1.2, 'bronze')
    for s in (1, -1):
        profil_x('Joue_couvercle', [(float(y), float(dome(y))) for y in ys]+[(162, 123), (36, 123)], s*63-1.2, s*63+1.2, 'email_bleu', .4)
        cyl((s*63, 36, 125), (s*63, 162, 125), 1.7, 'laiton', 8)
    # poignée et claquoir
    for x in (-16, 16): cyl((x, 40, dome(40)-1), (x, 34, dome(40)+1), 1.6, 'fer_noir', 8)
    cyl((-19, 34, dome(40)+1), (19, 34, dome(40)+1), 2.2, 'acier_poli', 10)
    cyl((-58, 160, 124), (58, 160, 124), 2.2, 'acier', 10)
    for x in (-46, 0, 46): anneau('Noeud_charniere', (x, 160, 124), UX, 2, 4.2, 9, 'bronze', 12)
    # évent grillagé
    anneau('Event', (-17, 100, dome(100)+1), UZ, 8, 11, 3, 'laiton', 20); disque('Grille_fond', (-17, 100, dome(100)+.4), UZ, 8.4, 1, 'trou', .1, 16)
    for dx in (-5, 0, 5): cyl((-17+dx, 92, dome(100)+1.8), (-17+dx, 108, dome(100)+1.8), .8, 'fer_noir', 6)
    vapeur((-17, 100, dome(100)+4), (0, 0, 1), .25, .15, .5, genre='suie', rythme=.3, parent=COUV)
with pris(CAISSE):
    for x in (-46, 0, 46): boite('Patte_charniere', (x+5.5, 162, 119), (5, 6, 11), 'fer_noir', .8)
    verin((-46, 28, 84), (-58, 36, 112), 6.4, 2.8, .4) if False else None
    for s in (1, -1): verin((s*54, 34, 80), (s*54, 46, 124), 5.6, 2.4, .4, pivots=(CAISSE, COUV))
    # assise du coffre sur le châssis
    for y, z in ((48, 60), (100, 56), (144, 54)): boite('Traverse_coffre', (0, y, z), (130, 7, 8), 'fer_noir', 1.)

# ================= crosse d'échappement (arrière gauche), outils (arrière droit)
with pris(CAISSE):
    conduite([(-81, A30.y, A30.z+24), (-72, 34, 84), (-72, 48, 110), (-72, 50, 150), (-72, 56, 163), (-72, 68, 165), (-72, 74, 157)], 4.2, 'fer_noir')
    for z in (92, 122, 144): collier((-72, 48 if z < 100 else 50, z), UZ, 4.4, 'laiton_mat'); cyl((-72, 49, z), (-62, 49, z), 1.4, 'fer_noir', 6)
    anneau('Bec_echappement', (-72, 74.4, 156), (0, .4, -1), 3.4, 5.6, 3, 'fonte', 14)
    vapeur((-72, 76, 152), (0, .7, -.3), .8, .18, 1.2, rythme=1.2)
    # lamelles de rechange en botte, burette, raclette pendue
    for i in range(9): boite('Lamelle_rechange', (66.5+(i % 3)*1.4, 140+(i//3)*3.2, 98), (1, 2.2, 46), 'acier' if i % 4 else 'acier_poli', .2)
    for z in (84, 112): boite('Sangle_rechange', (67.6, 143.2, z), (7.4, 13, 3), 'laiton_mat', .5); boite('Cavalier', (64, 143, z), (4, 6, 3), 'fer_noir', .4)
    Fbu = repere((70, 122, 66), UZ); tour('Burette', arrondir([(0,0), (6,0), (6.4,13), (3,18), (1.6,19), (1.6,22), (0,22)], .6), Fbu, 'cuivre', 14); tube([(70, 122, 87), (72, 116, 93), (74, 108, 97)], .9, 'cuivre', 6)
    boite('Panier_burette', (67, 122, 67), (12, 15, 3), 'fer_noir', .5); anneau('Cercle_burette', (70, 122, 76), UZ, 6.4, 7.4, 1.6, 'fer_noir', 14); cyl((64, 122, 76), (62, 122, 76), 1.4, 'fer_noir', 6)

# ================= disques à contre-sens : Ø 70, mèches de 25
def conique(nom, c, axe, m, z, h, mat):
    R0 = m*z/2; d = lambda a, k: (np.where((a*z/(2*math.pi)) % 1 < .5, m, -m))*((k >= 1) & (k <= 2))
    return tour(nom, [(0,0), (R0, 0), (R0*.72, h), (0, h)], repere(V(c), axe), mat, z*4, d)
def disque_balai(s):
    XD = s*58.; W = -s*1.0      # s = -1 : gauche, tourne en +1
    BD = pivot(f'bras_disque_{"g" if s < 0 else "d"}', (XD, YS, ZS))
    with pris(BD):
        # pignon conique sur l'arbre, côté intérieur ; couronne sur l'axe vertical
        pg = conique('Pignon_conique_15', (XD-s*7.4, YS, ZS), (s, 0, 0), .4, 15, 2.6, 'acier'); r1 = rotor(pg, 2.0*s, parent=BD)
        cr = conique('Couronne_conique_30', (XD, YS, ZS-5.6), UZ, .4, 30, 2.6, 'laiton'); r2 = rotor(cr, W, parent=BD)
        # étrier ajouré : on voit les dents
        for dy in (-10, 10):
            plaque('Etrier_renvoi', [[(-11, -15), (11, -15), (11, 3), (5, 9), (-5, 9), (-11, 3)], cercle(0, 0, 2.6, 10), cercle(0, -10, 2.6, 10)], 2, base3((XD, YS+dy, ZS), UX, -UY), 'fonte', .5)
            for x, z in ((-8, -12), (8, -12), (-7, 3), (7, 3)): tetes([V((XD+x, YS+dy*1.11, ZS+z))], UY*np.sign(dy), 1.2, 'laiton_mat')
        for x in (-10, 10): anneau('Manchon', (XD+x, YS, ZS), UX, 1.65, 4.6, 3.4, 'bronze', 14)
        for x, y in ((-10, 0), (10, 0)): boite('Flanc_etrier', (XD+x, YS, ZS-7), (2.4, 21, 8), 'fonte', .6)
        boite('Semelle_etrier', (XD, YS, ZS-15), (24, 22, 3.4), 'fonte', .8); graisseur((XD, YS-11, ZS-4), -UY, 1.3)
        cyl((XD, YS, ZS-5), (XD, YS, 12), 2.4, 'acier_poli', 10)
        tour('Fourreau', arrondir([(2.4,0), (6,0), (6,3), (4.2,5), (4.2,12), (5.4,13), (5.4,14.5), (2.4,14.5)], .5), Matrix.Translation((XD, YS, 17)), 'fer_noir', 16)
        pl = tour('Plateau_laiton', arrondir([(0,14), (8,14.6), (8,17.6), (10,18), (31,14.4), (34,15), (35,13), (34,10.8), (31,11.4), (0,12)], .5), Matrix.Translation((XD, YS, 0)), 'laiton', 36); rd = rotor(pl, W, parent=BD)
        with pris(rd):
            couronne_vis(repere((XD, YS, 17.7), UZ), 6, 4, 1.0)
            for a in np.arange(8)*math.pi/4: boite('Nervure_plateau', (0,0,0), (22, 2.2, 1.6), 'laiton_mat', .4, Matrix.Translation((XD, YS, 0))@Matrix.Rotation(float(a), 4, 'Z')@Matrix.Translation((20, 0, 16.6))@Matrix.Rotation(math.radians(9.6), 4, 'Y'))
            rivets([V((XD+32*math.cos(a), YS+32*math.sin(a), 15.1)) for a in np.arange(12)*math.pi/6], [UZ]*12, 1.1, 'bronze')
            # mèches de fil d'acier : usées côté trottoir
            VV = []; FF = []; VV2 = []; FF2 = []
            for i in range(34):
                a = 2*math.pi*i/34; e = V((math.cos(a), math.sin(a), 0)); tg = V((-e.y, e.x, 0))*(-np.sign(W))
                base_ = V((XD, YS, 12))+e*31.5
                boite('Douille_meche', (0,0,0), (4.4, 3.4, 4.4), 'fer_noir', .3, base3(base_+V((0,0,-.6)), e, (e.x*-.3, e.y*-.3, 1)))
                for j in range(4):
                    court = 1.0 if not (i % 9 == 4) else .72
                    tip = V((XD, YS, 0))+e*(float(rg.uniform(44, 50))*(1 if court == 1 else .93))+tg*float(rg.uniform(1, 7)); tip.z = 0. if court == 1 else 3.0
                    if j == 0 and court == 1: tip.z = 0.
                    p0 = base_+tg*(j-1.5)*1.1; mid = p0.lerp(tip, .55)+e*2+V((0,0,2)); tip2 = tip+tg*(j-1.5)*1.5
                    L_, Fz = (VV, FF) if (i+j) % 6 else (VV2, FF2); k = len(L_); pts = (p0, mid, tip2)
                    for q, p in enumerate(pts):
                        rr_ = .55 if q < 2 else .34
                        for t in range(3):
                            an = t*2.094; L_.append(p+tg*math.cos(an)*rr_+e*math.sin(an)*rr_*.8+V((0, 0, math.sin(an)*rr_*.5 if q < 2 else math.sin(an)*.2)))
                    for q in range(2):
                        for t in range(3): u = k+q*3; Fz.append([u+t, u+(t+1) % 3, u+3+(t+1) % 3, u+3+t])
                    Fz.append([k+6, k+7, k+8])
            for L_, Fz, mat in ((VV, FF, 'acier'), (VV2, FF2, 'fer_noir')):
                # les pointes posent exactement au sol
                for v_ in L_:
                    if v_.z < 0: v_.z = 0.
                maillage('Meches', L_, Fz, mat, lisse=60.)
    return BD
BDG = disque_balai(-1); BDD = disque_balai(1)
# bavette de mailles entre les disques et la brosse
with pris(CAISSE):
    for i, x in enumerate(np.linspace(-84, 84, 29)):
        if i in (19,): continue
        if abs(x) <= 14: continue
        h_ = float(rg.uniform(10, 17)); Mb = Matrix.Translation((float(x), -71.0+(i % 2)*.8, 68))@Matrix.Rotation(math.radians(float(rg.uniform(-16, 8))), 4, 'X')@Matrix.Rotation(math.radians(float(rg.uniform(-4, 4))), 4, 'Y')
        boite('Maillon_bavette', (0, 0, -h_/2), (float(rg.uniform(4.2, 5.4)), 1.2, h_), 'mailles' if i % 7 else 'tole_rouillee', .2, Mb)
        boite('Ourlet_bavette', (0, -.2, -h_), (4.4, 2.0, 1.6), 'acier' if i % 5 else 'laiton_mat', .2, Mb)
    for s in (1, -1): cyl((s*16, -70.6, 67), (s*86, -70.6, 67), 1.6, 'fer_noir', 8); cyl((s*60, -70.6, 67), (s*60, -74, 76), 1.4, 'fer_noir', 6)

with pris(CAISSE):
    # veilleuse de service : elle éclaire la brosse et le bord de rue
    cyl((62, -88, 74), (76, -96, 82), 1.4, 'fer_noir', 6)
    Fv = repere((76, -96, 68), UZ); tour('Culot_veilleuse', arrondir([(0,0), (4.6,0), (4.6,3), (3,4), (0,4)], .4), Fv, 'laiton', 12)
    tour('Verre_veilleuse', [(3.4,4), (4.4,7.5), (3.4,11), (0,11)], Fv, 'verre_ambre', 12); disque('Meche_veilleuse', (76, -96, 74.5), UZ, 1.6, 7.4, 'lampe', .4, 8)
    tour('Chapeau_veilleuse', arrondir([(0,10.6), (5.6,10.6), (3,14), (0,15)], .4), Fv, 'laiton_mat', 12)
    for a in (.8, 2.9, 5.0): cyl((76+4.3*math.cos(a), -96+4.3*math.sin(a), 71), (76+4.3*math.cos(a), -96+4.3*math.sin(a), 79), .45, 'fer_noir', 5)
    lampe((76, -102, 72), 26, (1., .66, .3), 3.5)
ancre('interaction', (102, 6, 100), (1, 0, 0), action='prêter de la vapeur')
ancre('interaction', (-14, 176, 45), (0, 1, 0), action='réclamer un objet perdu')
ancre('prise_vapeur', (99, 6, 97), (.15, 0, -1), parent=CAISSE)
vapeur((100, 6, 96), (0, 0, -1), .15, .06, .5, genre='vapeur', rythme=.4)

# ================= cycles
def tout(c=(0,0,0), rc=(0,0), cv=0., br=0., dg=0., dd=0., ma=0., tr=(0,0), vg=0., vd=0., so=0., pg=0., pd=0., bg=(0,0), bd=(0,0)):
    placer(CAISSE, c[0], c[1], c[2], rx=rc[0], ry=rc[1]); tourner(COUV, x=-cv); tourner(BRAS, x=br); tourner(BDG, x=dg); tourner(BDD, x=dd)
    tourner(MACH, x=ma); placer(TROMPE, 0, tr[0], 0, rx=tr[1]); tourner(VOLG, y=vg); tourner(VOLD, y=vd); tourner(SOUP, y=so)
    # paupières : pg, pd = descente en cm (négatif : écarquillé) ; sourcils : (hauteur, froncement en degrés)
    placer(PAUPG, 0, 0, -pg); placer(PAUPD, 0, 0, -pd)
    placer(SRCG, 0, 0, bg[0], ry=bg[1]); placer(SRCD, 0, 0, bd[0], ry=-bd[1])
pic = lambda t, a, w: math.exp(-((t-a)/w)**2)
# repos : elle bougonne, l'accumulateur respire, le couvercle se soulève et claque une fois
def repos(t):
    r = onde(t)
    tout(c=(0, 0, .5*r), rc=(.3*r, .25*onde(t, 1, .25)), cv=10*pic(t, .55, .09)+1.4*pic(t, .68, .025), br=1.0*onde(t, 1, .1), dg=1.5*max(0, onde(t)), dd=1.5*max(0, onde(t, 1, .5)),
         ma=3*max(0, onde(t, 2))+7*pic(t, .8, .05), vg=8*pic(t, .3, .08), vd=-8*pic(t, .34, .08), so=-9*pic(t, .56, .06),
         pg=1.5+11*pic(t, .42, .025)+11*pic(t, .9, .022), pd=1.5+11*pic(t, .43, .025)+11*pic(t, .9, .022), bg=(1.2*r+4*pic(t, .2, .08), 4*pic(t, .7, .09)), bd=(1.2*r, -6*pic(t, .2, .08)+4*pic(t, .7, .09)))
cycle('repos', 4.5, repos)
def marche(t):
    tout(c=(0, 0, 1.6*abs(onde(t))), rc=(1.1*onde(t, 2), 2.0*onde(t)), cv=4.5*max(0, onde(t, 2, .1)), br=2.6*onde(t, 2, .3), dg=1.8*onde(t, 2), dd=1.8*onde(t, 2, .5), ma=7*onde(t, 2, .2), tr=(0, 3.5*onde(t, 2)), vg=6*onde(t), vd=6*onde(t), so=5*onde(t, 4),
         pg=2.5+1.0*onde(t, 2), pd=2.5+1.0*onde(t, 2), bg=(1.4*onde(t, 2, .15), 5), bd=(1.4*onde(t, 2, .15), 5))
cycle('marche', 1.6, marche, avance=1.0)
# travail : brosse à fond, disques qui balaient en cognant, le coffre avale puis claque
def travail(t):
    cv = 30*(pic(t, .5, .1)) + 7*pic(t, .7, .03)
    tout(c=(0, 0, 1.6*onde(t, 4)), rc=(1.6+1.1*onde(t, 4), 1.8*onde(t, 2)), cv=cv, br=-3.6+2.4*onde(t, 4), dg=3.6*max(0, onde(t, 2)), dd=3.6*max(0, onde(t, 2, .5)), ma=20*pic(t, .25, .1)+6*onde(t, 4), tr=(0, 3*onde(t, 4)), vg=20, vd=-20, so=-12*pic(t, .8, .08),
         pg=6+1.2*onde(t, 4)-7*pic(t, .52, .08), pd=6+1.2*onde(t, 4)-7*pic(t, .52, .08), bg=(-2+5*pic(t, .52, .1), 10), bd=(-2+5*pic(t, .52, .1), 10))
cycle('travail', 3.0, travail)
# parle : trompe à deux tons, mâchoire qui mord les mots, couvercle qui claque
def parle(t):
    s1 = pic(t, .14, .055)+pic(t, .38, .05); s2 = pic(t, .62, .07)
    tout(c=(0, -1.5*s1, 1.2*s2), rc=(-2.2*s2+1.4*s1, 0), cv=12*s1+7*pic(t, .84, .04), br=3.5*s2, dg=-4*s2, dd=-4*s2, ma=20*s1+14*s2+6*pic(t, .76, .04), tr=(-3.5*s1-2*s2, -5*s1+4*s2), vg=16*(s1+s2), vd=-16*(s1+s2), so=-10*s2,
         pg=4*s1-4*s2, pd=4*s1-4*s2+2*pic(t, .84, .05), bg=(5*s1-2*s2+2*pic(t, .84, .05), -6*s1+13*s2), bd=(2*s1-2*s2+5*pic(t, .84, .05), -6*s1+13*s2))
cycle('parle', 2.6, parle)
# peur : disques relevés, couvercle plaqué, elle se tasse
def peur(t):
    u = lisse01(0, .15, t)*(1-lisse01(.82, 1, t)); tr_ = .5*onde(t, 14)*u
    tout(c=(0, 2.5*u, -1.6*u+tr_), rc=(-2.2*u, tr_), br=7*u, dg=-13*u, dd=-13*u, ma=-4*u, tr=(5*u, 6*u), vg=28*u, vd=-28*u, pg=-5*u, pd=-5*u, bg=(6*u+.6*tr_, -16*u), bd=(6*u-.6*tr_, -16*u))
cycle('peur', 3.2, peur)

exporter(dict(titre='Glaneuse', espece='balayeuse de rue', metier='ramasser cendre, neige et limaille devant le Dameur', resume='Balayeuse vivante à disques d\'acier, coffre bombé et accumulateur de vapeur', fiche='docs/bestiaire/rouleurs/rouleaux-et-balayeuses.md'), taille=(220, 340, 170), tolerer=('Graduation', 'Texte'))
