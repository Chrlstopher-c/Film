"""Lucien Trente-Neuf, porteur déclassé de série VI, qui tient les dates de la tour tiède (SOC-FACT-INSO-02).
Cotes en cm, avant vers -Y ; sa droite est à x < 0.
Forme : joug très large où manque le bât (deux embases vides), tête rentrée sous le joug, taille creusée, genoux à rochet trop gros.
Energie : accumulateur au dos (vapeur), pompe à huile aux hanches ; barillet remonté par un balourd que la marche secoue."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from mathutils.bvhtree import BVHTree
import base, meca
demarrer('lucien_trente_neuf', 'creature', tol=.22)
# visserie et articulations allégées : le budget est de 62 000 triangles
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    a = np.linspace(0, 2*np.pi, 5, endpoint=False); B = np.array([[0, 0, r*h*1.15]]+[[r*math.cos(x), r*math.sin(x), -r*.1] for x in a]); VV, FF = [], []
    for i, (p, d) in enumerate(zip(P, N)): VV.append(B@np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()).T+np.array(p)); FF += [(i*6, i*6+1+j, i*6+1+(j+1) % 5) for j in range(5)]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=75.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if tete == 'carree': tour('Vis', [(r*1.0, -r*1.3), (r*1.25, r*.9), (0, r*1.15)], F, mat, 4)
    else: tour('Vis', [(r*1.0, -r*1.3), (r*.9, r*.8), (0, r*.9)], F, mat, 7); barre('Fente', F@V3((-r*.8, 0, r*.9)), F@V3((r*.8, 0, r*.9)), r*.16, 'trou', 0, n=4)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.55, -.3), (r*.55, r*.7), (r, r*1.1), (r*.7, r*2.), (0, r*2.4)], repere(p, n), 'laiton', 5)
base.rivets = rivets; meca.vis = vis; meca.graisseur = graisseur
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0, -h), (r*.66, -h), (r*.98, -h+.4), (r*.98, -h*.45), (r*.84, -h*.4), (r*.84, h*.4), (r*.98, h*.45), (r*.98, h-.4), (r*.66, h), (0, h)], repere(p, ax), mat, 10)
    for s in (1, -1):
        F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.34, -.1), (r*.3, r*.13), (0, r*.13)], F, 'acier', 8)
        for i in range(2 if n <= 5 else 3): a = 2*math.pi*i/(2 if n <= 5 else 3)+.4; vis(F@V3((r*.53*math.cos(a), r*.53*math.sin(a), 0)), ax*s, vr or max(.16, r*.085))
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.3, r*.11))
_txt, _flex = texte, flexible
def ressort(p, q, rayon, r, n, mat='acier'):
    n = max(3, n-1)
    p, q = V3(p), V3(q); F = base3(p, (q-p).orthogonal(), q-p); L = (q-p).length
    return tuyau('Ressort', [F@V3((rayon*math.cos(a), rayon*math.sin(a), L*a/(2*math.pi*n))) for a in np.linspace(0, 2*math.pi*n, int(n*6)+1)], r, mat, False, n=4)
def texte(txt, Mx, h, mat='encre', ep=.02): o = _txt(txt, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0.; return o
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None): return _flex(pts, r, mat, colliers, r*18.)
FN, FO, LM, LA, AC, AP, BZ, CU = 'fer_noir', 'fonte', 'laiton_mat', 'laiton', 'acier', 'acier_poli', 'bronze', 'cuivre'
rg = np.random.default_rng(39); ip = np.interp
mn = lambda *a: np.minimum.reduce(np.broadcast_arrays(*a))
def rect(a, b, ca, cb, wa, wb, r=1.):
    dx = np.abs(a-ca)-wa+r; dy = np.abs(b-cb)-wb+r; return r-np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))-np.minimum(np.maximum(dx, dy), 0)
def alleger(o, k):
    if o is not None and k < 1: m = o.modifiers.new('Allege', 'DECIMATE'); m.ratio = k; m.use_collapse_triangulate = True
    return o
class Coque:
    """surface de référence d'où l'on découpe des tôles formées"""
    def __init__(c, P, N, T, x, y, z, s): c.P, c.N, c.T, c.x, c.y, c.z, c.s = P, N, T, x, y, z, s; c.b = None
    def tole(c, nom, f, mat, garde=(150, .1), **k):
        d = dict(rmat=FN if mat in (FN, FO) else BZ, ep=.35, r=.2, bosse=.1, riv=(.7, 3.6, .24)); d.update(k); o = tole(nom, c.P, c.N, c.T, f, mat, **d)
        return alleger(o, min(1, garde[0]/len(o.data.polygons)+garde[1])) if o else None
    def sur(c, o, d):
        c.b = c.b or BVHTree.FromPolygons(c.P.tolist(), c.T.tolist()); h = c.b.ray_cast(V3(o), V3(d).normalized()); return h[0], h[1]
def gaine(p, q, st, ax=UX, nu=90, nv=50, e=2.3):
    """coque autour de l'axe p vers q. st : [(t, demi-largeur, avant(+y local), arrière, décalage)]"""
    p, q = V3(p), V3(q); L = (q-p).length; F = np.array(base3(p, ax, q-p)); A = np.array(st, float)
    def fn(u, v):
        a = 2*np.pi*u; c, s = np.sin(a), np.cos(a); k = 2/e; f = lambda i: ip(v, A[:, 0], A[:, i]); Y = np.sign(s)*np.abs(s)**k; Q = np.stack([f(1)*np.sign(c)*np.abs(c)**k, np.where(Y > 0, f(2), f(3))*Y+f(4), v*L], 1); return Q@F[:3, :3].T+F[:3, 3]
    P, N, T = surface(fn, nu, nv, 1); l = (P-F[:3, 3])@F[:3, :3]; v = l[:, 2]/L
    return Coque(P, N, T, l[:, 0], l[:, 1], l[:, 2], np.arctan2(l[:, 0], l[:, 1])*(ip(v, A[:, 0], A[:, 1])+ip(v, A[:, 0], A[:, 2]))/2)
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=3):
    p, q = V3(p), V3(q); L = (q-p).length; Mx = base3(p+V3(axe).normalized()*dec, q-p, axe)
    c0 = [(r0*math.cos(a), r0*math.sin(a)) for a in np.linspace(math.pi/2, 3*math.pi/2, 7)]+[(L+r1*math.cos(a), r1*math.sin(a)) for a in np.linspace(-math.pi/2, math.pi/2, 7)]
    holes = []; a, b = r0*1.35, L-r1*1.35; st = (b-a)/trous
    for i in range(trous):
        x0 = a+st*(i+.14); x1 = a+st*(i+.86); w = lambda x: (r0+(r1-r0)*x/L)*.48; holes.append([(x0, -w(x0)), (x0, w(x0)), (x1, w(x1)), (x1, -w(x1))])
    return plaque('Longeron', [c0]+holes+[cercle(0, 0, r0*.4, 7), cercle(L, 0, r1*.4, 7)], ep, Mx, mat, 0.)
def arc(c, r, a0, a1, n, axe='y'):
    return [V3(c)+V3((r*math.cos(a), 0, r*math.sin(a))) for a in np.linspace(a0, a1, n)]

# ================= AXES =================
rac = pivot('bassin', (0, 1, 86)); tr_ = pivot('tronc', (0, 2, 98), rac)
cou = pivot('cou', (0, -9, 141), tr_); tete = pivot('tete', (0, -17, 141), cou); mach = pivot('anche', (0, -25, 135.5), tete)
SD, ED, WD = V3((-33, 2, 143)), V3((-42, 1, 113)), V3((-19, -23, 106))
SG, EG, WG = V3((33, 2, 143)), V3((38.5, 1, 111)), V3((27, -23, 100.5))
epD, epG = pivot('epaule_D', SD, tr_), pivot('epaule_G', SG, tr_); coD, coG = pivot('coude_D', ED, epD), pivot('coude_G', EG, epG); poD, poG = pivot('poignet_D', WD, coD), pivot('poignet_G', WG, coG)
HD, KD_, AD = V3((-13, 1, 84)), V3((-15.5, -3.5, 47)), V3((-16.5, 2.5, 11)); HG, KG_, AG = V3((13, 1, 84)), V3((15.5, -3.5, 47)), V3((16.5, 2.5, 11))
cuD, cuG = pivot('cuisse_D', HD, rac), pivot('cuisse_G', HG, rac); tiD, tiG = pivot('tibia_D', KD_, cuD), pivot('tibia_G', KG_, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)

# ================= BASSIN : taille creusée, pompe à huile =================
with pris(rac):
    B = gaine((0, 1, 77), (0, 1, 95), [(0, 8, 8, 8, 0), (.3, 15, 10.5, 11, 0), (.7, 16, 11, 11.5, 0), (1, 12.5, 9.5, 10, 0)], nu=100, nv=40, e=2.6)
    B.tole('Culotte', mn(B.z-ip(np.abs(B.x), [0, 5, 9, 18], [1, 2.5, 8, 9.5]), 15.5-B.z), FN, base=.15, riv=(.8, 5.6, .3), bosse=.2)
    B.tole('Ceinture', mn(B.z-14.6, 18-B.z), LM, base=.5, riv=(.8, 5.6, .28))
    for H, s in ((HD, -1), (HG, 1)): tourillon(H, UX, 6.2, 9.5, FO, n=8)
    boite('Selle', (0, 1, 84), (17, 12, 9), FO, 1.)
    for k in range(4): tour('Vertebre', arrondir([(0, -1), (3.4, -1), (4.8, -.5), (4.8, .5), (3.4, 1), (0, 1)], .2), repere((0, 4, 95+k*2.4), UZ), FO if k % 2 else AC, n=12)
    # pompe à huile et collecteur, sur l'arrière du bassin
    barre('Pompe', (-7, 13.5, 89), (6, 13.5, 89), 3.4, BZ, .5); [tour('Ailette', [(3.4, -.3), (4.6, -.15), (4.6, .15), (3.4, .3)], repere((x, 13.5, 89), UX), FO, 12) for x in (-4.5, -2, .5)]
    boite('Platine_pompe', (0, 11, 89), (12, 3, 6), FN, .3)
    for s, H in ((-1, HD), (1, HG)): flexible([(s*6, 13.6, 89), (s*11, 13, 84), (s*14.5, 7, 76), H+V3((s*1.5, 5.5, -10))], .75, pas=2.4)
# colonne lombaire, deux vérins de redressement
with pris(rac):
    barre('Colonne_basse', (0, 4, 86), (0, 4, 103), 2.4, FO, n=8)
    for x in (-9, 9): boite('Chape_dos', (x, 5.5, 91), (3, 3, 8), FN, .3); boite('Traverse_dos', (x/2, 4.5, 88), (9, 2.4, 2.4), FN, .3)
with pris(tr_): barre('Colonne', (0, 4, 100), (0, 5, 148), 2.2, FO, n=10)
for x in (-9, 9): verin((x, 6, 93.5), (x*1.05, 9, 112), 3.6, 1.6, .42, FN if x > 0 else AC, prises=False, pivots=(rac, tr_))

# ================= THORAX =================
def torse(u, v):
    a = 2*np.pi*u; z = 102+v*52; f = lambda *k: ip(v, [0, .12, .35, .6, .8, .92, 1.], k); c, s = np.cos(a), np.sin(a); e = 2/2.9
    rx = f(13, 16, 20.5, 24.5, 26, 24, 19); ry = f(10.5, 13, 16, 17.5, 16.5, 14, 11)
    return np.stack([rx*np.sign(c)*np.abs(c)**e, ry*np.sign(s)*np.abs(s)**e+1.5-2*np.sin(np.pi*v), z], 1)
P, N, T = surface(torse, 300, 170, 3); x, y, z = P.T; Th = Coque(P, N, T, x, y, z, x); av = y < 1
HX, HZ = 13.5, 122.
hub = np.where(av, np.hypot(x-HX, z-HZ)-6.8, 99)
flanc = x+17.5      # à droite de x = -17,5 la tôle d'origine manque : la réclame la remplace
dosf = np.where(y > 8, rect(x, z, 9.5, 122, 9.5, 10, 2), -9)
trous_bras = np.where(np.abs(x) > 19, np.hypot(y-2, z-143)-8, 9.)
with pris(tr_):
    k = dict(garde=(600, .14))
    Th.tole('Plastron', mn(1.2-y, z-118, 147-z, hub-.3, flanc, trous_bras), FN, base=.3, ep=.45, riv=(.8, 5.6, .3), bosse=.2, graine=4, **k)
    Th.tole('Ventriere', mn(1.2-y, z-103.5, 118.6-z, hub-.3, x+15), FO, base=.15, riv=(.8, 5.6, .28), graine=8, **k)
    Th.tole('Flanc_G', mn(y-.4, x-.3, z-105, 147-z, -dosf, trous_bras), FN, base=.1, riv=(.8, 5.6, .28), graine=12, **k)
    Th.tole('Flanc_D', mn(y-9, -.3-x, z-105, 147-z, flanc+5, trous_bras), FN, base=.2, riv=(.8, 5.6, .28), graine=15, **k)
    Th.tole('Jonction', mn(1.6-np.abs(y-1), z-112, 135-z, x-18, trous_bras), LM, base=.6, riv=(.8, 4, .26), **k)
    Th.tole('Cadre_dos', mn(dosf+1.5, .2-dosf, y-8), LM, base=.7, riv=(.7, 3.4, .26), **k)
    # empreinte du bât repris : métal resté clair et quatre trous de boulon
    for q, r in ((-10.5, 143), (10.5, 143), (-10.5, 134.5), (10.5, 134.5)):
        p, n = Th.sur((q, 60, r), -UY)
        if p is None: p, n = V3((q, 17.5, r)), UY
        F = repere(p+n*.75, n); tour('Patte_bat', [(3.3, -.5), (3.3, .25), (2.7, .5), (1.5, .5)], F, AC, 10); tour('Trou_boulon', [(1.7, .42), (1.4, -.2), (0, -.2)], F, 'trou', 8); tour('Filet', [(1.65, .3), (1.65, .62), (1.35, .62), (1.35, .3)], F, FN, 8)
    # ---- hublot de balancier : boîte, échappement, verre rayé
    p0, _ = Th.sur((HX, -60, HZ), UY); fy = p0.y
    tour('Cuvelage', [(7.3, -.4), (7.3, 9.5), (0, 9.5)], repere((HX, fy, HZ), UY), 'laiton_mat', 18)
    tour('Lunette', arrondir([(6.4, .2), (6.4, -1.5), (7.2, -2.), (8.2, -1.7), (8.6, -.6), (8.6, .6)], .2), repere((HX, fy, HZ), UY), LA, 24); couronne_vis(repere((HX, fy-1.7, HZ), -UY), 7.6, 4, .48, mat=AC)
    A = repere((HX-1.2, fy+5.2, HZ+.6), -UY)
    z1 = 22; m1 = .2; roue('Roue_centre', m1, z1, .7, A, LM, .06, trou=.4, bras=5)
    B_, ph = engrener(A, m1, z1, 14, math.radians(-50)); roue('Pignon_ech', m1, 14, 1.0, B_@Matrix.Rotation(ph, 4, 'Z'), AC, -.06*z1/14, trou=.25)
    for F_ in (A, B_): barre('Arbre_h', F_@V3((0, 0, -5)), F_@V3((0, 0, 1.2)), .28, AP, n=6)
    bal = [tour('Serge', [(3.3, -.25), (3.95, -.25), (3.95, .25), (3.3, .25), (3.3, -.25)], repere((HX+1., fy+2., HZ+1.), -UY), LA, 24)]
    bal += [boite('Bras_bal', (0, 0, 0), (7., .45, .25), LA, .08, repere((HX+1., fy+2., HZ+1.), -UY)@Matrix.Rotation(a, 4, 'Z')) for a in (0, math.pi/2)]
    o2 = barre('Axe_bal', (HX+1., fy+1.6, HZ+1.), (HX+1., fy+10, HZ+1.), .3, AP, n=6)
    pv = pivot('balancier', (HX+1., fy+2., HZ+1.), tr_, -UY); attacher(bal, pv); o = tour('Virole_bal', [(.7, -.6), (.7, .6), (0, .7)], repere((HX+1., fy+2., HZ+1.), -UY), AC, 8); attacher(o, pv)
    for a in (0, math.pi/2): pass
    with pris(tr_):
        tuyau('Spiral', [V3((HX+1.+(0.5+t*.17)*math.cos(t), fy+1.4, HZ+1.+(0.5+t*.17)*math.sin(t))) for t in np.linspace(0, 15, 40)], .09, AP, False, n=4)
        boite('Coq', (HX+4.2, fy+1.0, HZ+1.), (6.5, .5, 1.3), BZ, .15); vis((HX+6.3, fy+.7, HZ+1.), -UY, .35)
        tour('Glace', [(6.5*math.sin(t), -1.1-.7*math.cos(t)) for t in np.linspace(1.57, 0, 6)], repere((HX, fy, HZ), UY), 'verre', 20)
        for (ax, az, bx, bz) in ((-4, 2.5, 1, 4.2), (-3, .5, 2.2, 3), (1.5, -4.2, 4.6, -1.8), (-1, -1.5, -.2, -.8)):
            vy = lambda a_, b_: fy-1.1-.7*math.sqrt(1-(a_*a_+b_*b_)/42.25)-.02
            tuyau('Rayure', [(HX+ax+(bx-ax)*t, vy(ax+(bx-ax)*t, az+(bz-az)*t), HZ+az+(bz-az)*t) for t in (0, .5, 1)], .08, AP, False, n=3)
    # ---- manomètre de poitrine, aiguille basse
    MX, MZ = -5.5, 122.5; pm, _ = Th.sur((MX, -60, MZ), UY); MY = pm.y-.4
    tour('Siege_mano', [(7.2, -1.6), (7.2, .2), (6.4, .5)], repere((MX, MY, MZ), -UY), BZ, 20)
    cadran(repere((MX, MY, MZ), -UY), 6.2, 20, 16, 3.2, divisions=10, animer=(.035, 2.2))
    conduite([(MX+6, MY+.4, MZ-2), (MX+9, MY-.3, MZ-7), (MX+7, pm.y+1.5, MZ-14)], .55, CU)
    # plaque de fabricant et matricule
    p, n = Th.sur((-6, -60, 108.5), UY); plaque_id(p+n*.55, n, [('PORT VI 2739', 1.25), ('PROPRIETE DE LA FONDERIE', .6)], 12.5, 3.6)
    for q, r, m in ((-13, 139, AC), (6.5, 139.5, LM), (15.5, 112, AC), (3, 108, BZ), (-13.5, 113.5, AC)):
        p, n = Th.sur((q, -60, r), UY); vis(p+n*.7, n, .6, m, 'fendue' if r > 120 else 'carree')
    # pièce rapportée boulonnée de travers sur le plastron
    p, n = Th.sur((10, -60, 137), UY); F = base3(p+n*.7, V3((1, 0, .22)), n)
    plaque('Rustine', [[(-5, -3.6), (4.6, -3), (5.2, 3.2), (-4.2, 3.8)]], .4, F, 'tole_rouillee', .1)
    for q in ((-3.9, -2.6), (3.8, -2.), (4., 2.2), (-3.3, 2.7)): vis(F@V3((q[0], q[1], .25)), n, .42)
    # conduites de poitrine vers les épaules
    for s in (1, -1): flexible([(s*4, -9.5, 147), (s*14, -14.5, 147.5), (s*24, -9, 146), (s*29, -1, 146)], .8, pas=2.6)

# ================= VENTRE : le train du balancier, à nu sur sa platine boulonnée =================
with pris(tr_):
    P0 = base3(V3((0, -12.4, 0)), UX, -UY)   # local x = X, local y = Z
    plaque('Platine_train', [[(2, 105.2), (13, 103.4), (18.6, 105.6), (19, 111.6), (13, 113), (6, 115.2), (-.6, 113.4), (2.5, 108)]], .9, P0, FN, .12)
    A = base3(V3((8.8, -13.9, 108.4)), UX, -UY); m = .4
    roue('Roue_ventre', m, 22, 1.1, A, LA, .08, trou=.7, bras=4)
    B_, ph = engrener(A, m, 22, 12, 0.); roue('Pignon_ventre', m, 12, 1.4, B_@Matrix.Rotation(ph, 4, 'Z'), AC, -.08*22/12, trou=.6)
    C_, ph2 = engrener(A, m, 22, 14, math.radians(152)); roue('Renvoi_ventre', m, 14, 1.0, C_@Matrix.Rotation(ph2, 4, 'Z'), LM, -.08*22/14, trou=.7)
    for F_ in (A, B_, C_):
        q = F_.translation; barre('Arbre_ventre', V3((q.x, -6, q.z)), q-UY*1.3, .65, AP, n=6); vis(q-UY*1.4, -UY, .85, FN)
    for q in ((3.6, 105.8), (17.6, 110.8), (13, 104.4)): vis((q[0], -12.9, q[1]), -UY, .6, BZ); barre('Patte_platine', (q[0], -12.2, q[1]), (q[0]*.75, -5, q[1]), .7, FN, n=6)

# ================= FLANC DROIT : la réclame émaillée, plate =================
Fr = base3(V3((-22.6, -11.4, 126)), V3((.82, -.57, -.03)), V3((-.57, -.82, 0)))
with pris(tr_):
    def L2(pts, z=0.): return [(a, b) for a, b in pts]
    bord = [(-12.5, -21), (10.5, -19.5), (11.5, -6), (10.2, 4), (12, 19), (3, 17.6), (1.5, 20.5), (-10.5, 19), (-12, 6), (-11, -4)]
    plaque('Reclame', [bord], .5, Fr, 'email_blanc', .12)
    R2 = Fr@Matrix.Translation((0, 0, .27))
    plaque('Bande_bleue', [[(-11.8, -19.2), (10, -18), (10.4, -12.5), (-11.3, -13.2)]], .1, R2, 'email_bleu', .02)
    plaque('Filet_bleu', [[(-11, 14.6), (10.9, 15.4), (11.1, 16.8), (-10.8, 16.2)]], .1, R2, 'email_bleu', .02)
    T_ = Fr@Matrix.Translation((0, 0, .27))
    texte('CHAL', T_@Matrix.Translation((-3, 9, 0)), 7.4, 'encre_rouge', .03)
    texte('3', T_@Matrix.Translation((-5.4, -4, 0)), 17, 'encre', .03)
    texte('TH LA', T_@Matrix.Translation((3.2, -5.5, 0)), 3.6, 'encre', .03)
    texte('PAR FOUR', T_@Matrix.Translation((-.6, -15.6, .06)), 3.1, 'email_blanc', .04)
    # éclats : la tôle rouillée reparaît
    for cx, cy, r in ((-11, -18, 2.2), (9.6, 16.5, 2.6), (10.3, -3, 1.4), (-10.6, 12, 1.2), (2, 18.4, 1.3), (5, 1.5, .7)):
        plaque('Eclat', [[(cx+r*rg.uniform(.5, 1.1)*math.cos(a), cy+r*rg.uniform(.5, 1.1)*math.sin(a)) for a in np.linspace(0, 2*math.pi, 8)[:-1]]], .08, Fr@Matrix.Translation((0, 0, .27+rg.uniform(0, .02))), 'tole_rouillee', .01)
    n_ = (Fr.to_3x3()@V3((0, 0, 1))).normalized()
    for cx, cy, m in ((-10, -10.5, AC), (8.8, -16.5, BZ), (8.6, 12.5, AC), (-9.5, 16.5, FN), (-10.2, 2, AC)):
        F = repere(Fr@V3((cx, cy, .24)), n_); tour('Canon', [(1.15, -.05), (1.0, .35), (0, .35)], F, 'porcelaine', 8); vis(Fr@V3((cx, cy, .65)), n_, .5, m)
    # équerres : la tôle plate ne touche la coque qu'en trois points
    for cx, cy in ((-9, -15), (7.5, 8), (-8, 14)):
        a = Fr@V3((cx, cy, -.1)); barre('Entretoise', a, V3((a.x*.6, a.y*.6+2, a.z)), .85, FN, .1, n=8)
# ce que la réclame laisse voir dans le flanc : réservoir d'huile et ses conduites
with pris(tr_):
    barre('Bidon_huile', (-15, 3, 108), (-15, 3, 124), 3.8, CU, 1.2, n=14)
    for zz in (111, 120): tour('Sangle_bidon', [(3.6, -.6), (4.15, -.45), (4.15, .45), (3.6, .6)], repere((-15, 3, zz), UZ), FN, 14)
    conduite([(-15, 3, 122.4), (-15, 3, 130), (-22, 3, 136), (-28, 2, 142)], .7, CU, coude=2.5)
    conduite([(-15, 3, 108), (-13, 4, 102), (-6, 11, 97)], .7, CU)
    barre('Traverse_flanc', (-19, -4, 134), (0, 4, 134), 1., FN, n=6); barre('Traverse_flanc', (-17, -4, 108), (0, 4, 108), 1., FN, n=6)

# ================= JOUG : le bât repris =================
def yz(x): return 154.6-4.5*math.exp(-(x/13.)**2)
with pris(tr_):
    pts = [V3((x, 3.5, yz(x)-abs(x/40.)**4*5)) for x in np.linspace(-38, 38, 27)]
    balayage('Joug', pts, [(-8.5, -3), (8.5, -3), (9.5, -1.6), (9.5, 2), (8, 3.6), (-8, 3.6), (-9.5, 2), (-9.5, -1.6)], FN)
    for yy in (-6.1, 13.1): tuyau('Jonc', [p+V3((0, yy-3.5, -.6)) for p in pts], .8, LM, False, n=6)
    for yy in (-4.2, 11.2): rivets([V3((x, yy, yz(x)-abs(x/40.)**4*5+3.7)) for x in np.linspace(-34, 34, 16) if abs(abs(x)-19) > 7], [UZ]*20, .5, BZ)
    for s in (-1, 1):   # embases vides du bât
        zb = yz(19)+2.6; m_ = FO if s < 0 else AC
        boite('Semelle_embase', (s*19, 4, zb+.7), (15, 13, 1.6), m_, .4)
        for dy, h in ((-4.2, 8.6), (4.2, 10.8)):
            prof = [(-6.2, 0), (6.2, 0), (5.6, h*.45), (3.6, h-1)]+[(2.6*math.cos(a), h-2.6+2.6*math.sin(a)) for a in np.linspace(.9, math.pi-.9, 4)]+[(-3.6, h-1), (-5.6, h*.45)]
            plaque('Oreille_bat', [prof, cercle(0, h-4.2, 2.3, 9)], 1.8, base3((s*19, 4+dy, zb+.8), UX, -UY), m_, .25)
            tour('Bague_bat', [(3.0, -1.1), (3.0, 1.1), (2.3, 1.1), (2.3, -1.1)], repere((s*19, 4+dy, zb+.8+h-4.2), UY), BZ, 10)
        for dx in (-5.9, 5.9):
            for dy in (-4.6, 4.6): vis((s*19+dx, 4+dy, zb+1.5), UZ, .75, AC if (dx*s > 0) else BZ)
        barre('Goupille_embase', (s*19, -2.2, zb+3.5), (s*19, 9.6, zb+5.9), .7, AP, n=6) if s < 0 else barre('Cisaillee', (s*19, 6.6, zb+5.8), (s*19+1, 11.2, zb+4.8), .7, AP, n=6)
        for dy in (-9.5, 9.5):
            boite('Patte_sangle', (s*30, 3.5+dy*.95, 153.5), (4, 2, 7), BZ, .3); tuyau('Anneau', arc((s*30, 3.5+dy*1.1, 149), 2.4, 0, 2*math.pi, 9), .55, AC, False, n=5)
    # moignon de sangle coupée qui pend
    for k, (w, m) in enumerate(((3.6, 'mailles'), (3.6, 'mailles'))):
        s = -1 if k == 0 else 1; L = 15 if s < 0 else 6
        balayage('Sangle_coupee', [V3((s*30, -4.5, 150)), V3((s*30.5, -11, 147.5)), V3((s*31, -11.6, 149-L*.6)), V3((s*31.5, -11, 149-L))], [(-w/2, -.25), (w/2, -.25), (w/2, .25), (-w/2, .25)], m)

# ================= COU ET TETE =================
with pris(tr_):
    boite('Col_platine', (0, -9, 139), (10, 6, 9), FO, .8)
    tour('Soufflet_cou', [(4.6+(k % 2)*.9, k*.9) for k in range(9)], repere((0, -8, 141), -UY), 'toile', 14)
with pris(cou):
    tourillon((0, -13.5, 141), UX, 3.4, 9, AC, n=5)
with pris(tete):
    H = V3((0, -20, 141.5))
    # calotte : tambour couché, bombé derrière, face plate
    tour('Calotte', arrondir([(0, -8.5), (6, -7.6), (9.2, -5), (10.2, -1), (10.2, 6), (10.8, 6.4), (10.8, 8), (8.6, 8.6), (0, 8.6)], .4), Matrix.Translation(H)@repere((0, 0, 0), -UY)@Matrix.Diagonal((1.12, .94, 1, 1)), FN, 28)
    couronne_vis(repere(H+V3((0, -8.7, 0)), -UY), 9.3, 7, .46, mat=BZ)
    rivets([H+V3((11.45*math.cos(a), -1.5, 9.6*math.sin(a))) for a in np.linspace(-.3, math.pi+.3, 13)], [V3((math.cos(a), 0, math.sin(a))) for a in np.linspace(-.3, math.pi+.3, 13)], .42, BZ)
    tuyau('Couture_crane', [H+V3((0, 8.3-17.*t, 0)) if False else H+V3((0, y_, z_)) for t, (y_, z_) in enumerate(((8.4, 4.5), (5, 8.3), (1, 9.7), (-4, 9.7), (-7, 9.2)))], .55, LM, True, n=6)
    # auvent de tôle, cabossé, plus long du côté de l'oeil
    for i, (a0, a1, d0) in enumerate(((.12, .42, 4.5), (.42, .74, 6.), (.74, .9, 3.5))):
        V = []; n = 7
        for j in range(n):
            a = math.pi*(a0+(a1-a0)*j/(n-1)); c, s = math.cos(a), math.sin(a)
            V += [H+V3((12.4*c, -5, 10.6*s)), H+V3((13.8*c, -8.6-d0, 10.9*s-2.6)), H+V3((14.1*c, -8.6-d0, 11.3*s-2.6)), H+V3((12.7*c, -5, 11.*s))]
        F = [(j*4+k, j*4+(k+1) % 4, j*4+4+(k+1) % 4, j*4+4+k) for j in range(n-1) for k in range(4)]+[(0, 3, 2, 1), tuple((n-1)*4+k for k in (0, 1, 2, 3))]
        maillage('Auvent', V, F, 'tole' if i != 2 else LM, lisse=40.)
        for j in (1, 5): a = math.pi*(a0+(a1-a0)*j/(n-1)); vis(H+V3((12.45*math.cos(a), -6, 10.75*math.sin(a))), V3((math.cos(a), 0, math.sin(a))), .5, AC)
    # oeil unique
    E = V3((-2.2, -28.8, 142.2)); F = repere(E, -UY)@Matrix.Diagonal((1.2, 1.2, 1.15, 1))
    tour('Orbite', arrondir([(7.3, -1.4), (7.3, .8), (6.6, 1.6), (6.0, 2.6), (5.0, 2.9), (4.5, 2.4), (4.4, .3)], .2), F, LA, 24); couronne_vis(repere(E+V3((0, -.9, 0)), -UY), 8.1, 5, .5, mat=FN)
    tour('Fond_oeil', [(4.7, .5), (0, .5)], F, 'trou', 20); tour('Filament', [(1.7, .4), (1.2, .7), (0, .8)], F, 'lampe', 12)
    tour('Bague_iris', [(4.45, 1.4), (4.45, 1.9), (3.9, 1.9), (3.9, 1.4)], F, AC, 20)
    tour('Lentille', [(4.45*math.sin(t), 2.2+1.1*math.cos(t)) for t in np.linspace(1.57, 0, 6)], F, 'verre', 20)
    blades = []
    for k in range(6):
        a = 2*math.pi*k/6; bp = pivot(f'iris_{k}', E, tete)
        ca = lambda r, da: (r*math.cos(a+da), r*math.sin(a+da))
        o = plaque('Lame_iris', [[ca(1.55, -.56), ca(1.55, .56), ca(4.2, .66), ca(4.3, 0), ca(4.2, -.6)]], .18, F@Matrix.Translation((0, 0, 1.0+k*.07)), AC if k % 2 else FN, .03); attacher(o, bp); blades.append((bp, a))
    paup = pivot('paupiere', E+V3((0, -4.6, 0)), tete)
    with pris(paup):
        Lp = base3(E+V3((0, -4.6, 0)), UX, -UY)
        arc_ = [(7.2*math.cos(a), 7.2*math.sin(a)) for a in np.linspace(.66, math.pi-.66, 9)]
        plaque('Paupiere', [arc_+[(-5.6, 4.5), (0, 4.2), (5.6, 4.5)]], .6, Lp, 'tole', .1)
        tuyau('Levre', [Lp@V3((x, y_, .35)) for x, y_ in ((-6.6, 4.5), (-3.3, 4.3), (0, 4.2), (3.3, 4.3), (6.6, 4.5))], .55, LA, False, n=5)
        for k in (-1, 1): vis(Lp@V3((k*3.6, 5.8, .35)), -UY, .55, FN); barre('Biellette', Lp@V3((k*5.6, 4.6, -.2)), V3((E.x+k*5.6, E.y-2.6, E.z+4.4)), .45, AC, n=5)
    # un second trou d'optique bouché : l'oeil de série qu'on a vendu
    G = repere((7.0, -28.4, 140), -UY); tour('Bouchon', [(2.6, -.6), (2.6, .5), (2.0, .8), (0, .8)], G, BZ, 14); boite('Barrette', (7, -29.5, 140), (6, .5, 1.4), AC, .15); vis((5, -29.8, 140), -UY, .42); vis((9, -29.8, 140), -UY, .42, FN)
    # manette d'oreille : le diaphragme d'écoute
    for s in (-1, 1):
        Fo = repere(H+V3((s*11.2, .5, -.5)), UX*s); tour('Oreille', arrondir([(4, -.8), (4, .6), (3.2, 1.4), (1.2, 1.6), (0, 1.6)], .15), Fo, LM if s < 0 else FO, 16); couronne_vis(Fo@Matrix.Translation((0, 0, 1.1)), 2.6, 4, .34, mat=AC)
    for k in range(3): boite('Ouie', (11.6, -23.5, 144.5-k*1.7), (.5, 4, .8), LM, .1)
    # boîte d'anche sous l'oeil
    boite('Boite_anche', (-1, -26.5, 134.3), (11, 5, 4.6), FO, .8)
    for k in range(5): boite('Barreau', (-5+k*2, -29.1, 134.6), (.6, .8, 3.4), AC, .15)
    tour('Fond_anche', [(1.6, 0), (0, 0)], repere((-1, -29.02, 134.6), -UY), 'trou', 6)
    flexible([(4.6, -26, 134), (10, -20, 133), (8, -12, 135)], .8, pas=2.2)
    flexible([(-8, -13, 147), (-11.5, -10, 146), (-9, -8, 140)], .5, pas=2.)
    lampe((-2.2, -33, 142), 6, (1., .66, .3), 1.2, d=(0, -1, -.3), angle=110, parent=tete, groupe='logis')
with pris(mach):
    boite('Clapet_anche', (-1, -28.9, 132.3), (10, 1.2, 1.6), LM, .3); barre('Axe_clapet', (-7, -28.6, 133.2), (5, -28.6, 133.2), .45, AP, n=6)

# ================= TABLIER D'AMIANTE =================
tab = pivot('tablier', (-5.5, -19.5, 133.5), tr_)
pm_y = pm.y
with pris(tab):
    nx, nz = 16, 15; V = []; idx = {}
    def pos(i, j, dy=0.):
        u = i/(nx-1); v = j/(nz-1); w = 17+6*v
        X = -5.5+(u-.5)*w+.8*math.sin(v*5+u*3)*v; Z = 133-v*32-(1-v)*1.6*math.sin(math.pi*u)**2+2.4*abs(u-.5)*v+(1.5*math.sin(u*14) if j == nz-1 else 0)
        Y = -19.7-2.2*v*v-3.3*math.exp(-((Z-122.5)/8.)**2)*math.exp(-((X+5.5)/9.)**4)+1.2*v*v-3.1*math.sin(u*math.pi*5)*(.25+v*.85)-.8*v+dy
        return (X, Y, Z)
    for d in (0, .55):
        for i in range(nx):
            for j in range(nz): V.append(pos(i, j, d))
    q = lambda i, j, k: k*nx*nz+i*nz+j
    troue = lambda i, j: False
    F = []
    for i in range(nx-1):
        for j in range(nz-1):
            if troue(i+.0, j): continue
            F.append((q(i, j, 0), q(i, j+1, 0), q(i+1, j+1, 0), q(i+1, j, 0))); F.append((q(i, j, 1), q(i+1, j, 1), q(i+1, j+1, 1), q(i, j+1, 1)))
            for di, dj, a, b in ((-1, 0, (0, 0), (0, 1)), (1, 0, (1, 1), (1, 0)), (0, -1, (1, 0), (0, 0)), (0, 1, (0, 1), (1, 1))):
                ni, nj = i+di, j+dj
                if not (0 <= ni < nx-1 and 0 <= nj < nz-1) or troue(ni, nj):
                    A_, B2 = (i+a[0], j+a[1]), (i+b[0], j+b[1]); F.append((q(*A_, 0), q(*A_, 1), q(*B2, 1), q(*B2, 0)))
    maillage('Tablier', V, F, 'toile', lisse=35.)
    for pts in ([pos(i, nz-1, -.1) for i in range(nx)], [pos(0, j, -.1) for j in range(nz)], [pos(nx-1, j, -.1) for j in range(nz)], [pos(i, 0, -.1) for i in range(nx)]): tuyau('Ourlet', pts, .8, 'bitume', False, n=5)
    # rapiéçage cousu au fil de fer
    Vp = [pos(i, j, -.18) for i, j in ((9, 9), (14, 8.6), (14.2, 13), (9.3, 13.4))]; maillage('Piece_toile', Vp+[V3(v)+V3((0, .4, 0)) for v in Vp], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'mailles')
    for k in range(4):
        a, b = V3(Vp[k]), V3(Vp[(k+1) % 4])
        for t in (.2, .5, .8): c = a.lerp(b, t); d = (b-a).normalized().cross(UY)*.9; barre('Point', c-d, c+d, .13, AP, n=4)
    for i in (2, 14):
        X, Y, Z = pos(i, 0); tour('Oeillet', [(1.2, -.1), (1.2, .35), (.6, .35)], repere((X, Y-.1, Z-1), -UY), BZ, 10)
        tuyau('Crochet', [(X, Y, Z-1), (X, Y-1.4, Z-.2), (X, Y-1.2, Z+1.6), (X, Y+1.5, Z+2.4), (X, Y+5, Z+2.4)], .42, AC, True, n=5)
with pris(tr_):
    for X in (-12.4, 1.4): boite('Bec_crochet', (X, -15.2, 135.6), (2, 3.6, 1.4), FN, .25)

# ================= DOS : accumulateur, barillet, balourd =================
with pris(tr_):
    # accumulateur couché bas sur les reins
    AZ, AY = 108.5, 19.
    base.R['tol'], tol_ = .09, base.R['tol']
    tour('Accumulateur', arrondir([(0, -15), (4.5, -14.6), (6.8, -12.5), (6.8, 12.5), (4.5, 14.6), (0, 15)], .6), repere((0, AY, AZ), UX), 'tole', 22)
    for q in (-9, 9):
        tour('Frette', [(6.8, -1), (7.3, -.8), (7.3, .8), (6.8, 1)], repere((q, AY, AZ), UX), FN, 22); boite('Berceau', (q, AY-5.5, AZ-1), (2.4, 6, 7), FN, .3)
        rivets([V3((q, AY+7.2*math.sin(a), AZ+7.2*math.cos(a))) for a in np.linspace(-1., 2.4, 7)], [V3((0, math.sin(a), math.cos(a))) for a in np.linspace(-1., 2.4, 7)], .36, BZ)
    tour('Calorifuge', [(6.85, -5), (7.6, -4.6), (7.6, 4.6), (6.85, 5)], repere((0, AY, AZ), UX), 'toile', 22); 
    for q in (-3.2, 3.2): tour('Sangle_acc', [(7.5, -.6), (7.95, -.45), (7.95, .45), (7.5, .6)], repere((q, AY, AZ), UX), BZ, 22); vis((q, AY+8, AZ+.5), UY, .55, AC)
    base.R['tol'] = tol_
    conduite([(15, AY, AZ), (19.5, AY, AZ), (19.5, AY-2, 128), (14, 17, 134), (10, 14, 144)], .85, CU, coude=2.5)
    robinet((19.5, AY, 116), UZ, UY, .85); vis((14.5, AY, AZ+3), UX, .6)
    conduite([(-15, AY, AZ), (-18.5, AY-2, AZ-3), (-14, 15, 97), (-7, 13.5, 91)], .85, CU)
    # soupape et petit échappement
    tour('Soupape', arrondir([(1.8, 0), (1.8, 2), (2.4, 2.4), (2.4, 4), (1.4, 4.6), (1.4, 6.5), (0, 6.8)], .15), repere((-10, AY+1, AZ+6), UZ), BZ, 12)
    boite('Levier_soupape', (-7, AY+1, AZ+13), (8, .8, .9), AC, .2); tour('Contrepoids', [(0, -1.6), (1.7, -1.2), (1.7, 1.2), (0, 1.6)], repere((-3.4, AY+1, AZ+13), UX), FO, 10)
    cheminee((-14, 17.5, 128), 27, 2.4, 'tole', 2); conduite([(-14, 14, 120), (-14, 17.5, 123), (-14, 17.5, 129)], 1.5, 'tole')
    vapeur((-14, 17.5, 155), (0, .25, 1), .35, .08, .7, rythme=.35, parent=tr_); vapeur((-10, AY+1, AZ+14), (0, .6, 1), .2, .05, .5, rythme=.15, parent=tr_)
    # barillet et train, dans la fenêtre gauche du dos
    boite('Platine_bar', (12, 14.4, 124), (24, 1.6, 21), FN, .5)
    A = repere((13.5, 18.4, 124), UY)
    tour('Barillet', arrondir([(0, -2.6), (4.6, -2.6), (5.2, -2), (5.2, 0), (4.4, .4), (1.6, .5), (0, .5)], .2), repere((13.5, 17.2, 124), UY), BZ, 22)
    tuyau('Ressort', [V3((13.5+(1.+t*.085)*math.cos(t), 17.8, 124+(1.+t*.085)*math.sin(t))) for t in np.linspace(0, 34, 70)], .16, AP, False, n=4)
    m = .4; roue('Roue_barillet', m, 24, 1.1, repere((13.5, 19.6, 124), UY), LA, .03, trou=.5, bras=4)
    A = repere((13.5, 19.6, 124), UY); B_, ph = engrener(A, m, 24, 14, math.radians(12), 0.); roue('Pignon_balourd', m, 14, 1.3, B_@Matrix.Rotation(ph, 4, 'Z'), AC, -.03*24/14, trou=.4)
    c2 = B_.translation; C_, ph2 = engrener(A, m, 24, 16, math.radians(128), 0.); roue('Pignon_report', m, 16, 1.1, C_@Matrix.Rotation(ph2, 4, 'Z'), LM, -.03*24/16, trou=.5)
    for F_ in (A, B_, C_): q = F_.translation; barre('Arbre_bar', q-UY*5, q+UY*1.6, .55, AP, n=8); vis(q+UY*1.7, UY, .55, FN)
    for q in ((1.5, 133), (21.5, 115), (1.5, 115), (21.5, 133)): vis((q[0], 15.3, q[1]), UY, .6, BZ)
# balourd de remontage : pendule à cliquet que la marche secoue
bl = pivot('balourd', (c2.x, c2.y+2.6, c2.z), tr_, UY)
with pris(bl):
    barre('Tige_balourd', (c2.x, c2.y+2.4, c2.z), (c2.x-1.5, c2.y+2.4, c2.z-9.5), .55, AC, n=6); tour('Masse', arrondir([(0, -1), (2.8, -1), (3.2, -.5), (3.2, .5), (2.8, 1), (0, 1)], .2), repere((c2.x-1.6, c2.y+2.4, c2.z-10.5), UY), FO, 14); vis((c2.x-1.6, c2.y+3.5, c2.z-10.5), UY, .7, BZ)

# ================= JAMBES =================
def rochet(nom, c, r, n, ep, mat):
    pts = []
    for k in range(n):
        a = 2*math.pi*k/n; pts += [(r*math.cos(a), r*math.sin(a)), ((r-1.1)*math.cos(a+.08), (r-1.1)*math.sin(a+.08))]
    hole = [(1.2*math.cos(a), 1.2*math.sin(a)) for a in np.linspace(0, -2*math.pi, 8)[:-1]]
    return plaque(nom, [pts, hole]+[[(r*.52*math.cos(b)+1.4*math.cos(a), r*.52*math.sin(b)+1.4*math.sin(a)) for a in np.linspace(0, -2*math.pi, 9)[:-1]] for b in np.linspace(.3, 2*math.pi+.3, 6)[:-1]], ep, base3(c, UY, UX), mat, .15)
for s, H, K, A, cu, ti, pi_ in ((-1, HD, KD_, AD, cuD, tiD, piD), (1, HG, KG_, AG, cuG, tiG, piG)):
    nom = 'D' if s < 0 else 'G'
    with pris(cu):
        for d in (-4.6, 4.6): longeron(H, K, UX*s, 5.4, 6.4, .9, d, FN if d*1 > 0 else FO, 2)
        barre('Entretoise_c', H.lerp(K, .49)-UX*5.4, H.lerp(K, .49)+UX*5.4, 1.2, AC, n=8)
        Cu = gaine(H.lerp(K, .14), H.lerp(K, .80), [(0, 7.6, 8, 8, 0), (.5, 8.6, 9, 8.4, 0), (1, 7.2, 7.6, 7, 0)], nu=80, nv=40, e=2.8)
        # +y local : l'avant de la cuisse
        av_ = V3(np.array(base3((0, 0, 0), UX, K-H).to_3x3())@np.array((0, 1, 0))).y < 0
        front = Cu.y if av_ else -Cu.y
        Cu.tole(f'Cuisse_{nom}', mn(front-2.5, Cu.z-.3, (K-H).length*.66-.3-Cu.z), FN if s < 0 else FO, base=.2, riv=(.8, 5.6, .3), bosse=.2, graine=20+s)
        Cu.tole(f'Cuisse_ext_{nom}', mn(s*Cu.x-6, Cu.z-.5, (K-H).length*.6-Cu.z, 2.8-front), 'tole' if s < 0 else 'tole_rouillee', base=.55, riv=(.8, 5.6, .3), graine=25+s)
    verin(H.lerp(K, .12)+V3((0, 7.5, 0)), K.lerp(A, .22)+V3((0, 7.8, 0)), 4.6, 2.2, .45, AC if s < 0 else FN, pivots=(cu, ti))
    with pris(ti):
        for q in (H, A):
            pass
        for d in (-3.6, 3.6): longeron(K, A, UX*s, 6, 4.4, .9, d, FO, 2)
        barre('Entretoise_t', K.lerp(A, .53)-UX*4.4, K.lerp(A, .53)+UX*4.4, 1.1, AC, n=8)
        boite('Patte_verin', K.lerp(A, .22)+V3((0, 5, 0)), (4, 7, 3), FN, .4)
        Sh = gaine(K.lerp(A, .2), K.lerp(A, .92), [(0, 7, 8.6, 6, 0), (.3, 7.6, 9.4, 6, 0), (1, 5.4, 6.4, 5, 0)], nu=80, nv=40, e=2.6)
        av_ = V3(np.array(base3((0, 0, 0), UX, A-K).to_3x3())@np.array((0, 1, 0))).y < 0; front = Sh.y if av_ else -Sh.y
        Sh.tole(f'Greve_{nom}', mn(front-.5, Sh.z-.3, (A-K).length*.72-.3-Sh.z), FN, base=.2, riv=(.8, 3.2, .3), bosse=.24, graine=30+s)
        q, n_ = Sh.sur(K.lerp(A, .5)+V3((0, -40, 0)), UY)
        if q is not None: balayage('Arete_greve', [K.lerp(A, t)+V3((0, -40, 0)) for t in (.3,)]+[Sh.sur(K.lerp(A, t)+V3((0, -40, 0)), UY)[0]+V3((0, -.7, 0)) for t in (.34, .5, .66, .82)] if False else [Sh.sur(K.lerp(A, t)+V3((0, -40, 0)), UY)[0]+V3((0, -.6, 0)) for t in (.28, .45, .62, .8)], [(-1.1, -.3), (1.1, -.3), (.7, .6), (-.7, .6)], LM if s < 0 else BZ, haut=-UY)
        flexible([K.lerp(H, .18)+V3((-s*2, 6, 0)), K+V3((-s*2, 9.5, 1)), K.lerp(A, .5)+V3((-s*2, 4.5, 0))], .7, pas=2.6)
        tourillon(A, UX, 4.2, 10.5, AC, n=5)
    # genou à rochet, trop fort pour ce qu'il porte
    with pris(cu):
        tourillon(K, UX*s, 5.6, 11.5, FO, n=8)
        rochet('Rochet', K+UX*s*7.3, 9.4, 22, 2.2, AC if s < 0 else BZ)
        tour('Moyeu_rochet', arrondir([(3.2, 0), (3.2, 1.2), (2.2, 2), (0, 2.2)], .2), repere(K+UX*s*8.3, UX*s), LM, 14); couronne_vis(repere(K+UX*s*9.6, UX*s), 2.2, 5, .42, mat=FN)
        piv = K+V3((s*7.3, -7.5, 9.5))
        bielle(piv, K+V3((s*7.3, -5.6, 7.4)), UX*s, 1.8, .9, 2., AC)
        vis(piv+UX*s*1.2, UX*s, .8, BZ); boite('Porte_doigt', (piv.x-s*2, piv.y+1, piv.z), (4, 4, 3), FN, .4)
        ressort(piv+V3((0, .5, 1.5)), K+V3((s*7.3, 1.5, 13.5)), .8, .18, 5, AC); vis(K+V3((s*6.6, 1.5, 13.5)), UX*s, .6)
    with pris(pi_):
        X = A.x
        boite('Semelle', (X, -3, 1.3), (17, 29, 2.6), FN, .7)
        for k in range(4): boite('Crampon', (X, -14.5+k*7.4, .5), (17.6, 2.2, 1.), FO, .2)
        tour('Coquille', arrondir([(8.2, 0), (8, 2), (6.4, 4.4), (3.4, 5.8), (0, 6.2)], .4), Matrix.Translation((X, -10.5, 2.4))@Matrix.Diagonal((1.04, .98, 1, 1)), FN if s < 0 else LM, 24)
        rivets([V3((X+8.5*math.cos(a), -10.5+8.0*math.sin(a), 3.2)) for a in np.linspace(math.pi, 2*math.pi, 9)], [V3((math.cos(a), math.sin(a), .2)) for a in np.linspace(math.pi, 2*math.pi, 9)], .42, BZ)
        for d in (-6, 6): plaque('Chape_pied', [[(-5.5, 2), (6, 2), (3, 13.5), (-3, 13.5)]], 1.2, base3((X+d, 2.5, 0), UY, UX), FO, 0.); vis((X+d*1.13, 2.5, 11), UX*np.sign(d), .9, AC)
        boite('Talon', (X, 8, 4), (14, 6, 3.4), AC if s < 0 else FO, .8)
        for k in (-1, 1): ressort((X+k*3.4, -3.5, 2.4), (X+k*3.4, -.8, 9.5), 1.1, .28, 4, AC)
        barre('Axe_ressorts', (X-6, -.6, 9.8), (X+6, -.6, 9.8), .6, AC, n=6)

# ================= BRAS =================
def epaule(s, S, E, W, ep_, co_):
    nom = 'D' if s < 0 else 'G'
    with pris(tr_):
        barre('Arbre_ep', (s*19, 2, 143), S-UX*s*4, 3.4, FO, n=10)
    with pris(ep_):
        tourillon(S, UX*s, 6.6, 9, AC if s < 0 else FO, n=8)
        # calotte d'épaule en deux tôles
        C = gaine(S+V3((s*.5, 0, 9.5)), S+V3((s*3, 0, -8)), [(0, 3, 4, 4, 0), (.2, 7.6, 9, 9, 0), (.55, 9, 10.4, 10.4, 0), (1, 9.4, 10.8, 10.8, 0)], nu=90, nv=40, e=2.3)
        C.tole(f'Spalliere_{nom}', mn(C.z-.2, 15-C.z, s*(C.P[:, 0]-S.x)+1.5), FN, base=.3, riv=(.9, 3.4, .32), bosse=.18, graine=40+s)
        C.tole(f'Rebord_{nom}', mn(C.z-13.6, 16.4-C.z, s*(C.P[:, 0]-S.x)+2), LM, base=.8, riv=(.9, 3.6, .3))
        for d in (-3.4, 3.4): longeron(S, E, UX*s, 4.6, 4., .8, d, FN, 3)
        barre('Entretoise_b', S.lerp(E, .41)-UX*3.6, S.lerp(E, .41)+UX*3.6, .9, AC, n=6)
        boite('Patte_vb', S.lerp(E, .28)+V3((0, 4, 0)), (3, 6, 3), FN, .3)
        M_ = gaine(S.lerp(E, .42), S.lerp(E, .84), [(0, 5.4, 5.6, 5.6, 0), (1, 4.8, 5, 5, 0)], nu=60, nv=24)
        M_.tole(f'Brassard_{nom}', mn(M_.z-.2, 12.6-M_.z, s*(M_.P[:, 0]-S.lerp(E, .6).x)+1.), 'tole' if s < 0 else FN, base=.15, riv=(.7, 4.4, .28), graine=44+s)
        flexible([S+V3((0, 5.5, -3)), S.lerp(E, .4)+V3((s*1, 8.5, 0)), E+V3((s*1, 6.5, 3)), E+V3((0, 3, -5))], .7, pas=2.4)
    verin(S.lerp(E, .28)+V3((0, 6.6, 0)), E.lerp(W, .3)+V3((0, 1.5, 4.6)), 3.4, 1.6, .45, AC, pivots=(ep_, co_))
    with pris(co_):
        tourillon(E, UX*s, 4.8, 10, FO, n=6)
        d = (W-E).normalized()
        A_ = gaine(E.lerp(W, .14), E.lerp(W, .9), [(0, 5.4, 5.8, 5.8, 0), (.35, 6.4, 6.6, 6.6, 0), (1, 3.8, 3.8, 3.8, 0)], nu=80, nv=36, e=2.4)
        up = V3(np.array(base3((0, 0, 0), UX, W-E).to_3x3())@np.array((0, 1, 0))).z
        top = A_.y*(1 if up > 0 else -1); L_ = (W-E).length*.76
        A_.tole(f'Canon_bras_{nom}', mn(A_.z-.2, L_-.2-A_.z, top+2.5), LM if s > 0 else FN, base=.2, riv=(.8, 2.8, .26), bosse=.2, graine=50+s)
        if s > 0:
            A_.tole('Bande_travee', mn(A_.z-L_*.42, L_*.6-A_.z, top+3.0), 'peinture_rouge', base=.75, ep=.3, riv=None, bosse=.02)
        A_.tole(f'Manchette_{nom}', mn(A_.z-L_*.78, L_+.6-A_.z), BZ, base=.6, riv=(.6, 2.6, .24))
        for t_, rr, ep2 in ((.15, 5.3, 1.2), (.885, 3.9, 1.0)):
            c_ = E.lerp(W, t_); tour('Fond_canon', [(rr, -ep2), (rr, 0), (rr*.6, .5), (0, .5)] if t_ < .5 else [(rr, 0), (rr, ep2), (rr*.6, ep2+.5), (0, ep2+.5)], repere(c_, d), AC, 10); vis(c_+d*((.5 if t_ < .5 else ep2+.5)), d, .9, FO)
        for d_ in (-1, 1): barre('Os_av', E+UX*d_*3., W+UX*d_*2.2, .9, AC, n=6)
        flexible([E+V3((0, 3, -5)), E.lerp(W, .4)+V3((0, 1, -7)), W+V3((0, 2, -2.5))], .55, pas=2.2)
epaule(-1, SD, ED, WD, epD, coD); epaule(1, SG, EG, WG, epG, coG)

def phalange(a, b, r, mat): barre('Phalange', a, b, r, mat, 0., n=5)
def doigt(pts, r=1.15, mat=FN):
    pts = [V3(p) for p in pts]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        phalange(a.lerp(b, .07), b.lerp(a, .07), r*(1-.12*i), mat); d = (b-a).cross(UX)
        barre('Rotule', a-UX*r*1.15, a+UX*r*1.15, r*.62, AC, 0., n=5)
    tour('Bout', [(r*.6, -.5), (r*.55, r*.7), (0, r*.9)], repere(pts[-1].lerp(pts[-2], .07), pts[-1]-pts[-2]), AP, 6)
def paume(W, Q, largeur, mat):
    d = (Q-W).normalized(); tourillon(W, UX, 2.6, 7.4, AC, n=4, gr=False)
    h = largeur/2; balayage('Paume', [W+d*.8, Q+d*.6], [(-h, -1.3), (h, -1.3), (h, .8), (h-.8, 1.5), (-h+.8, 1.5), (-h, .8)], mat, haut=UZ)
# main gauche : tient la règle par son bout
RY, RZ = -33.5, 100.
with pris(poG):
    Q = V3((26, -29, 101.6)); paume(WG, Q, 8., FN)
    for dx in (-2.8, 0., 2.8): doigt([(26+dx, -29, 101.8), (26+dx, -34.5, 103), (26+dx, -37.6, 100.6), (26+dx, -36, 97.6)], 1.15)
    doigt([(29.5, -27, 99), (29, -30.5, 97), (27, -34, 97.6)], 1.35, AC)
# main droite : l'index au-dessus de la règle, près de la goupille
with pris(poD):
    Q = V3((-12.5, -28, 109.5)); paume(WD, Q, 8., FN)
    GL = V3((-10.5, -34.7, 104.5))      # boucle de la goupille
    doigt([(-9.4, -28, 109.5), (-8.2, -32, 109.4), (-8.6, -34.8, 107.4), GL+V3((1.5, 0, .2))], 1.15, AC)
    for dx in (-2.8, -5.6): doigt([(-9.8+dx, -28, 109.5), (-9.8+dx, -31.5, 110), (-9.8+dx, -33, 107.6), (-9.8+dx, -31.6, 106)], 1.05)
    doigt([(-14.6, -26, 108), (-14, -31, 106.6), GL+V3((-1.6, 0, .1))], 1.3, AC)

# ================= LA REGLE A GOUPILLES =================
RN = V3((0, -.28, .96)).normalized(); RF = base3(V3((-2, RY, RZ)), UX, RN)
with pris(poG):
    plaque('Regle', [rectangle(60, 4.6, .8)], .8, RF, 'fer_blanc', .15)
    for d in (-2.45, 2.45): boite('Nervure', (0, d, -.1), (60.2, .5, 1.3), BZ, .15, RF)
    V_, F__ = [], []
    for k in range(40):
        u = -28.1+k*1.4; o = .2 if abs(k-19) < 8 else .05; q0 = len(V_)
        V_ += [(u+(.42+o)*math.cos(a), .36*math.sin(a), zz) for zz in (.3, .43) for a in np.linspace(0, 2*math.pi, 6)[:-1]]
        F__ += [tuple(q0+5+i for i in range(5))]+[(q0+i, q0+(i+1) % 5, q0+5+(i+1) % 5, q0+5+i) for i in range(5)]
        if k % 10 == 9: boite('Repere10', (u, -1.45, .42), (.22, 1.1, .1), 'encre', .02, RF)
    maillage('Trous', V_, F__, 'trou', lisse=20.).matrix_world = RF
    for u, t in ((-22.5, '10'), (-8.5, '20'), (19.5, '39')): texte(t, RF@Matrix.Translation((u, -1.3, .42)), 1.0, 'encre_rouge' if t == '39' else 'encre')
    for u in (-29.2, 29.2): vis(RF@V3((u, 0, .45)), RN, .45, FN)
    goup = pivot('goupille', RF@V3((-28.1+14*1.4, 0, .4)), poG)
with pris(goup):
    g0 = RF@V3((-28.1+14*1.4, 0, .4)); barre('Goupille', g0-RN*.6, g0+RN*2.4, .38, AP, .08, n=8)
    tuyau('Boucle_goupille', [g0+RN*4.+V3((1.5*math.cos(a), 0, 0))+RN*1.5*math.sin(a) for a in np.linspace(0, 2*math.pi, 11)], .42, LA, True, n=5)
    boite('Fanion', (0, 0, 2.5), (1.8, .5, 1.7), 'peinture_rouge', .12, RF@Matrix.Translation((-28.1+14*1.4, 0, 0)))

# ================= CLE DE 9 MM, nue au poignet droit =================
KO = V3((-23.2, -22.5, 107)); KE = V3((-.06, -1, -.22)).normalized()
with pris(poD):
    boite('Bracelet', (-20.4, -21.5, 108), (5.5, 4, 3.4), BZ, .6); tour('Palier_cle', [(1.9, -2), (1.9, 2), (1.2, 2.4)], repere(KO, KE), AC, 10); vis((-20.4, -21.5, 110), UZ, .6)
cle = pivot('cle', KO, poD, KE)
with pris(cle):
    barre('Tige_cle', KO-KE*4, KO+KE*15, .85, AP, .15, n=8)
    a = KE.orthogonal().normalized(); b = KE.cross(a)
    barre('Poignee_T', KO-KE*3-a*3.6, KO-KE*3+a*3.6, .7, AC, .2, n=8)
    for q in (-3.6, 3.6): tour('Bout_T', [(0, -.9), (.95, -.4), (.95, .4), (0, .9)], repere(KO-KE*3+a*q, a), LA, 8)
    tour('Canon_cle', [(1.0, 0), (1.45, .4), (1.45, 4.2), (1.25, 4.5), (.68, 4.5), (.68, 2.6), (0, 2.6)], repere(KO+KE*13, KE), FN, 4)
    tour('Bague_cle', [(.8, -.6), (1.3, -.4), (1.3, .4), (.8, .6)], repere(KO+KE*8, KE), LA, 8)

# ================= SACOCHE DE GOUPILLES, hanche gauche =================
with pris(rac):
    C = V3((22.5, -1, 82.5))
    boite('Sacoche', C, (8, 15, 14), 'toile', 2.6); boite('Fond_sac', C-V3((0, 0, 6.2)), (8.4, 15.4, 2.4), 'mailles', 1.)
    Vr = [V3((C.x-4.2, C.y-7.8, 89.8)), V3((C.x+4.6, C.y-7.8, 89.6)), V3((C.x+5, C.y-8, 85)), V3((C.x-4.2, C.y-8, 86))]
    maillage('Rabat', Vr+[v+V3((0, .7, 0)) for v in Vr], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'bitume')
    vis((C.x+.5, C.y-8.2, 86.8), -UY, .9, LA)
    for k in range(6):
        q = V3((C.x-2.6+(k % 3)*2.4+rg.uniform(-.4, .4), C.y-4+(k//3)*5, 89)); t = q+V3((rg.uniform(-.8, .8), rg.uniform(-.8, .8), 3.4+rg.uniform(-.6, 1)))
        barre('Goupille_sac', q-UZ*2, t, .34, AP, n=6); tuyau('Boucle_sac', [t+V3((.8*math.sin(a), 0, .75-.75*math.cos(a))) for a in np.linspace(0, 2*math.pi, 9)], .22, AC, False, n=4)
    for d in (-5, 5): tuyau('Passant', [(C.x-2, C.y+d, 88), (19, C.y+d, 93), (15, C.y+d, 93.6)], .8, 'mailles', True, n=6)

# ================= INSIGNE D'EPAULE, goupille de rechange =================
with pris(epG):
    p0 = V3((38.6, -8.6, 144)); n0 = V3((.35, -.94, .06)).normalized(); F = base3(p0, V3((0, 0, 1)).cross(n0), n0)
    boite('Pied_insigne', p0-n0*1.6, (6, 4, 6), FN, .6)
    tour('Insigne', arrondir([(4.6, -.6), (4.6, .35), (4.1, .7), (0, .7)], .12), F, LA, 24); tour('Email_insigne', [(3.6, .75), (0, .78)], F, 'email_blanc', 24)
    texte('39', F@Matrix.Translation((0, .5, .8)), 3.6, 'encre_rouge'); texte('VI · BAT', F@Matrix.Translation((0, -2.2, .8)), 1.05)
    for a in (-1, 1): vis(F@V3((a*3.9, 0, .7)), n0, .4, FN)
    g = V3((39, -3, 153.5)); boite('Agrafe', g-V3((0, 0, 2)), (3, 3, 3), BZ, .4)
    barre('Goupille_rechange', g+V3((-3.4, 0, 0)), g+V3((3.4, 0, .6)), .38, AP, n=6); tuyau('Boucle_r', [g+V3((4.3+.9*math.cos(a), 0, .7+.9*math.sin(a))) for a in np.linspace(0, 2*math.pi, 11)], .25, LA, False, n=4)

# ================= ANCRES =================
ancre('regard', (-2.2, -32, 142.2), (0, -1, -.15), parent=tete)
ancre('main', (-11, -33, 104), (0, -1, 0), parent=poD, cote='droite')
ancre('main', (26, -34, 100), (0, -1, 0), parent=poG, cote='gauche')
ancre('insigne', (39.2, -9.6, 144), tuple(V3((.35, -.94, .06))), parent=epG)
ancre('interaction', (0, -36, 120), (0, -1, 0), parent=tr_, action='parler')
ancre('interaction', (0, 29, 124), (0, 1, 0), parent=tr_, action='remonter')
ancre('prise_vapeur', (20, 23, 118), (0, 1, 0), parent=tr_)
ancre('prise_courant', (0, 17.5, 89), (0, 1, 0), parent=rac)

# ================= CYCLES =================
bpy.context.view_layer.update(); _repos_tr = tr_.matrix_world.copy()
lis = lambda x: min(max(x, 0.), 1.)**2*(3-2*min(max(x, 0.), 1.))
def seg_(t, *k):
    """clés (instant, valeur) lissées"""
    for (a, va), (b, vb) in zip(k, k[1:]):
        if a <= t <= b: return va+(vb-va)*lis((t-a)/max(b-a, 1e-6))
    return k[-1][1]
def iris(o):
    """ouverture du diaphragme : 0 pupille étroite, 1 grand ouvert"""
    for bp, a in blades: placer(bp, dx=math.cos(a)*2.3*o, dz=math.sin(a)*2.3*o)
def paupiere(f=0., penche=0.):
    """f : 0 relevée, 1 à mi-oeil ; penche : degrés"""
    placer(paup, dz=-3.6*f, ry=penche)
def jambes(dz=0., dy=0., dx=0.):
    placer(rac, dx=dx, dy=dy, dz=dz)
    for H, K, A, cu, ti, pi_ in ((HD, KD_, AD, cuD, tiD, piD), (HG, KG_, AG, cuG, tiG, piG)):
        patte(cu, ti, pi_, H, K, A, 0., 0., 0., 1., bassin=(dx, dy, dz))
def repos(t):
    neutre(); r = onde(t); jambes(-.8-.5*r, 0, .6*onde(t, 1, .2))
    tourner(tr_, x=1.5+1.*onde(t, 2), z=.8*onde(t))
    bx = seg_(t, (0, 0), (.08, -5), (.18, -5), (.26, -2.5), (.36, -2.5), (.44, 0), (.56, 0), (.62, 0), (1, 0))
    tourner(epD, y=-bx*.9, x=-1.6*max(0, onde(t, 9))*(t < .5)); tourner(poD, x=7*max(0, onde(t, 9))*(t < .5))
    lever = seg_(t, (0, 0), (.5, 0), (.6, 1), (.8, 1), (.9, 0), (1, 0))
    tourner(cou, x=14*(1-lever)-3*lever, z=seg_(t, (0, -3), (.45, 4), (.62, 24), (.8, -18), (.92, -3), (1, -3)))
    iris(seg_(t, (0, .1), (.55, .1), (.66, .75), (.84, .75), (1, .1))); tourner(tab, x=-1.2*(1+onde(t, 2)))
    tourner(mach, x=0); tourner(bl, z=4*onde(t, 2)); paupiere(1-lever, -6*(1-lever))
def marche(t):
    neutre()
    b = (1.3*onde(t, 1, 0.), 0, -3.2+1.5*onde(t, 2, .17)); placer(rac, *b); 
    for H, K, A, cu, ti, pi_, ph in ((HD, KD_, AD, cuD, tiD, piD, 0.), (HG, KG_, AG, cuG, tiG, piG, .5)):
        patte(cu, ti, pi_, H, K, A, t+ph, 55.8, 7, .62, bassin=b)
    tourner(rac, y=0); tourner(tr_, x=9+1.8*onde(t, 2, .05), y=3*onde(t, 1, .05), z=5*onde(t))
    tourner(cou, x=2-2.2*onde(t, 2, .15), z=-4*onde(t))
    tourner(epD, x=20*onde(t, 1, .25)-4, y=4); tourner(coD, x=52+9*onde(t, 1, .15), z=-12); tourner(poD, x=10*onde(t, 1, .05))
    tourner(epG, x=-3+3*onde(t, 2, .1), y=0); tourner(coG, x=4*onde(t, 2, .2))
    tourner(tab, x=-6-24*abs(onde(t, 1, -.08))**1.6)
    iris(.25); paupiere(.45); tourner(bl, z=32*onde(t, 2, .1))
def bras(ep_, co_, S, E, W, but, pli):
    """place le poignet sur une cible du monde, coude plié vers pli"""
    bpy.context.view_layer.update(); S1 = tr_.matrix_world@(tr_.matrix_world.inverted()@ep_.matrix_world).translation
    E1 = cinematique2(S1, but, (E-S).length, (W-E).length, pli); orienter(ep_, S, E, S1, E1); orienter(co_, E, W, E1, V3(but))
def travail(t):
    """la ronde de clé : plié sur un couché, il tient la règle de côté et remonte le barillet, huit quarts de tour (deux tours par boucle)"""
    neutre(); jambes(-19-.6*onde(t, 4), 9)
    tourner(tr_, x=37+1.5*onde(t, 4), z=5); tourner(cou, x=4+4*onde(t), z=10+3*onde(t, 1, .3))
    q = t*8; k = math.floor(q); f = q-k; tourner(cle, z=90*(k+lis(f/.65)))
    pouss = math.sin(math.pi*min(f/.65, 1))
    bras(epD, coD, SD, ED, WD, (-17-1.2*pouss, -45, 62-1.5*pouss), (-1, .5, .2))
    bras(epG, coG, SG, EG, WG, (37, -23, 84), (1, .6, .2)); tourner(poG, z=72)
    tourner(poD, y=5*pouss)
    tourner(tab, x=-37-4*pouss); iris(.45+.1*onde(t, 2)); paupiere(.35, 9); tourner(bl, z=8*onde(t, 8))
def parle(t):
    neutre(); jambes(-1-.4*onde(t, 2))
    tourner(tr_, x=2+1.5*onde(t, 2), z=3*onde(t))
    tourner(cou, x=-6+4*onde(t, 3), z=seg_(t, (0, 0), (.25, -14), (.55, -10), (.75, 8), (1, 0)))
    sy = max(0, onde(t, 7))*(1 if (t*3) % 1 < .75 else 0); tourner(mach, x=-24*sy); iris(.45+.3*sy)
    g = seg_(t, (0, 0), (.2, 1), (.7, 1), (1, 0)); paupiere(.3-.5*sy, -12*g)
    tourner(epD, x=-14*g, y=16*g); tourner(coD, x=-6*g+5*g*onde(t, 3), z=-30*g); tourner(poD, y=-55*g, x=-8*g)
    tourner(tab, x=-1.5*(1+onde(t, 3))); tourner(bl, z=3*onde(t, 3))
def froid(t):
    neutre(); tr = .35*onde(t, 23)+.2*onde(t, 37)
    jambes(-15+.5*onde(t), 6)
    tourner(tr_, x=21+2*onde(t)+tr*.5, z=tr*.6); tourner(cou, x=19+2*onde(t, 1, .3), z=tr*2)
    tourner(epD, x=4, y=-7+tr); tourner(epG, x=4, y=7-tr); tourner(coD, x=-10, z=14); tourner(coG, x=-2, z=-4)
    tourner(poD, x=18+tr*3); iris(0.+.04*onde(t)); paupiere(1.35+.1*onde(t), 4); tourner(tab, x=-22-.8*tr); tourner(bl, z=1.5*onde(t)); tourner(mach, x=-6*max(0, onde(t, 2))**6)
def compte(t):
    """il avance une goupille d'un trou : il pince, lève, porte, laisse tomber"""
    neutre(); jambes(-1)
    ap = seg_(t, (0, 0), (.22, 1), (.72, 1), (1, 0))
    leve = seg_(t, (0, 0), (.24, 0), (.4, 1), (.56, 1), (.68, 0), (1, 0)); av_ = seg_(t, (0, 0), (.38, 0), (.58, 1), (1, 1))
    tourner(tr_, x=3*ap); tourner(cou, x=4+18*ap, z=-5*ap); iris(.1+.55*ap); paupiere(.9*ap, 7*ap)
    placer(goup, dx=1.4*av_, dz=2.6*leve)
    bpy.context.view_layer.update()
    but = tr_.matrix_world@(_repos_tr.inverted()@(WD+V3((1.4*av_*ap, -.4*(1-ap), 2.6*leve+1.8*(1-ap)))))
    bras(epD, coD, SD, ED, WD, but, ED-(SD+WD)/2)
    tourner(tab, x=-2*ap); tourner(mach, x=-14*max(0, math.sin(math.pi*seg_(t, (0, 0), (.68, 0), (.84, 1), (1, 1))))); tourner(bl, z=4*onde(t, 2))
cycle('repos', 5.6, repos)
cycle('marche', 1.2, marche, avance=.9)
cycle('travail', 4.0, travail)
cycle('parle', 3.2, parle)
cycle('froid', 6.0, froid)
cycle('compte', 2.6, compte, boucle=False)
neutre()
for o in list(bpy.context.scene.objects):
    n_ = o.name.split('.')[0]
    if o.type != 'MESH': continue
    k = {'Chape': .65, 'Accumulateur': .75, 'Calotte': .75, 'Coquille': .72, 'Jonc': .8, 'Collier': .35, 'Flexible': .7, 'Conduite': .7, 'Ressort': .72, 'Phalange': .8, 'Rotule': .8, 'Ourlet': .7, 'Crochet': .7, 'Point': .6, 'Boucle_goupille': .6, 'Boucle_sac': .7}.get(n_)
    if n_.startswith(('Plastron', 'Flanc', 'Ventriere', 'Cadre_dos', 'Jonction', 'Culotte', 'Ceinture', 'Canon_bras', 'Spalliere', 'Greve', 'Cuisse', 'Brassard', 'Rebord', 'Manchette')): k = .35
    if k: md = o.modifiers.new('Allege', 'DECIMATE'); md.ratio = k; md.use_collapse_triangulate = True
exporter(dict(titre='Lucien Trente-Neuf', espece='Porteur déclassé, série VI', metier='tient les dates de la tour tiède', resume='porteur sans bât qui compte sur une règle à goupilles les jours de trente corps', fiche='docs/societe/factions/insolvables.md'), taille=(0, 0, 168), tolerer=('Graduation', 'Texte'))
