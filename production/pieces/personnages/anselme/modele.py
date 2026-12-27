"""Anselme 0417. Droite (x < 0) : laiton et acier, série VII, an 81. Gauche (x > 0) : fer noir riveté, série III, an 52.
Reprise de personnages/0417/v2. Cotes en cm, avant vers -Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
from mathutils.bvhtree import BVHTree
demarrer('anselme', 'creature', tol=.036)
# visserie et tôles allégées : 3 000 rivets et 600 vis à tenir dans un budget de héros
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    n = 6 if r > .31 or r < .25 else 5; a = np.linspace(0, 2*np.pi, n, endpoint=False); B = np.array([[0, 0, r*h]]+[[q*r*math.cos(x), q*r*math.sin(x), z*r] for q, z in ((.8, h*.62), (1.02, -.4)) for x in a]); F = [(0, 1+j, 1+(j+1) % n) for j in range(n)]+[(1+j, 1+n+j, 1+n+(j+1) % n, 1+(j+1) % n) for j in range(n)]; VV, FF = [], []
    if r < .25: B, F = B[[0]+list(range(n+1, 2*n+1))]*[1, 1, 1], F[:n]             # petite tête : un cône lissé suffit
    for i, (p, d) in enumerate(zip(P, N)): VV.append(B@np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()).T+np.array(p)); FF += [tuple(k+i*len(B) for k in f) for f in F]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); rondelle = rondelle and r > .33
    if rondelle: tour('Rondelle', [(r*1.55, -r*.12), (r*1.5, r*.26), (r*1.0, r*.3)], F, 'fer_noir', 6)
    b = r*.2 if rondelle else -r*.25
    if tete == 'carree': tour('Vis', [(r*1.25, b), (r*1.25, r), (r*.95, r*1.25), (0, r*1.25)] if r > .28 else [(r*1.25, b), (r*1.15, r*1.2), (0, r*1.25)], F, mat, 4)
    else: tour('Vis', [(r*1.15, b), (r*1.05, r*.7), (0, r*.97)], F, mat, 6); maillage('Fente', [(-r*1.03,-r*.14,r*.6), (r*1.03,-r*.14,r*.6), (r*1.03,r*.14,r*.6), (-r*1.03,r*.14,r*.6), (-r*.3,-r*.14,r*1.02), (r*.3,-r*.14,r*1.02), (r*.3,r*.14,r*1.02), (-r*.3,r*.14,r*1.02)], [(0,4,7,3), (4,5,6,7), (5,1,2,6)], 'trou').matrix_world = F
_arr, _flex, _txt = arrondir, flexible, texte
def arrondir(pts, b=.05, s=None, ferme=False): return list(pts) if b < .08 and max(abs(q[0]) for q in pts) < 1.7 and not ferme and s is None else _arr(pts, b, s or (1 if b < .5 else 2), ferme)
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None): return _flex(pts, r, mat, colliers, pas or r*3.)
def texte(txt, Mx, h, mat='encre', ep=.02): o = _txt(txt, Mx@Matrix.Translation((0, 0, max(ep, .015))), h, mat, 0.); o.data.resolution_u = 1; return o
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-.2-r*.3), (r*.5,r*.55), (r,r*.65), (r,r*1.25), (r*.62,r*1.4), (r*1.02,r*1.7), (r*.8,r*2.6), (0,r*2.8)], repere(p, n), 'laiton', 7)
base.rivets = rivets; meca.vis = vis; meca.arrondir = arrondir; meca.graisseur = graisseur; meca.texte = texte
def alleger(o, k):
    if o is not None and k < 1: m = o.modifiers.new('Allege', 'DECIMATE'); m.ratio = k; m.use_collapse_triangulate = True
    return o
RANGES = []
class pris(pris):
    """comme l'atelier, mais les maillages attachés quittent la scène jusqu'à l'export : la mise à jour reste rapide avec 2 000 pièces"""
    def __exit__(s, *a): super().__exit__(*a); ranger()
def ranger():
    c = bpy.context.scene.collection.objects
    for o in list(c):
        if o.type != 'EMPTY' and o.parent is not None: c.unlink(o); RANGES.append(o)
def sortir(): [bpy.context.scene.collection.objects.link(o) for o in RANGES]; RANGES.clear()
L_, F_ = 'laiton', 'fer_noir'; rg = np.random.default_rng(417)
mn = lambda *a: np.minimum.reduce(np.broadcast_arrays(*a)); mx = lambda *a: np.maximum.reduce(np.broadcast_arrays(*a)); ip = np.interp
def rect(a, b, ca, cb, wa, wb, r=1.):
    """distance signée à un rectangle arrondi, positive dedans"""
    dx = np.abs(a-ca)-wa+r; dy = np.abs(b-cb)-wb+r; return r-np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))-np.minimum(np.maximum(dx, dy), 0)
class Coque:
    """surface de référence d'où l'on découpe des tôles ; x, y, z : coordonnées locales, s : arc compté depuis l'avant (ou le haut)"""
    def __init__(c, P, N, T, x, y, z, s): c.P, c.N, c.T, c.x, c.y, c.z, c.s = P, N, T, x, y, z, s; c.b = None
    def tole(c, nom, f, mat, **k):
        d = dict(rmat=F_ if mat in (F_, 'fonte') else 'bronze'); d.update(k); a, b = d.pop('garde', (190, .09)); o = tole(nom, c.P, c.N, c.T, f, mat, **d); return alleger(o, min(1, a/len(o.data.polygons)+b)) if o else None
    def sur(c, o, d):
        """point et normale de la surface vus depuis o dans la direction d"""
        c.b = c.b or BVHTree.FromPolygons(c.P.tolist(), c.T.tolist()); h = c.b.ray_cast(V3(o), V3(d).normalized()); return h[0], h[1]
    def face(c, x, z):
        for _ in range(60):
            h = c.sur((x, -90, z), UY)
            if h[0]: return h
            x *= .97
def gaine(p, q, ax, st, nu=100, nv=60, e=2.25, passes=1):
    """coque autour de l'axe p vers q. ax : côté (X local). st : [(t, demi-largeur, avant, arrière, décalage avant)]"""
    p, q = V3(p), V3(q); L = (q-p).length; F = np.array(base3(p, ax, q-p)); A = np.array(st, float)
    def fn(u, v):
        a = 2*np.pi*u; c, s = np.sin(a), np.cos(a); k = 2/e; f = lambda i: ip(v, A[:,0], A[:,i]); Y = np.sign(s)*np.abs(s)**k; Q = np.stack([f(1)*np.sign(c)*np.abs(c)**k, np.where(Y > 0, f(2), f(3))*Y+f(4), v*L], 1); return Q@F[:3,:3].T+F[:3,3]
    P, N, T = surface(fn, nu, nv, passes); l = (P-F[:3,3])@F[:3,:3]; v = l[:,2]/L; cy = l[:,1]-ip(v, A[:,0], A[:,4]); r = (ip(v, A[:,0], A[:,1])+ip(v, A[:,0], A[:,2]))/2
    return Coque(P, N, T, l[:,0], l[:,1], l[:,2], np.arctan2(l[:,0], cy)*r)
KD = dict(ep=.24, r=.18, bosse=.05, riv=(.45, 2.3, .14)); KG = dict(ep=.42, r=.2, bosse=.17, riv=(.7, 2.1, .28), rmat=F_)   # tôle fine vissée à droite, tôle épaisse à gros rivets à gauche
def rive(c, s, zs, m, w=1.25, h=1., mat=None):
    """plat de rive de la couture, plié sur la coque ; les tôles sont trop grossières pour une bande de 12 mm"""
    q = [c.face(s*w*.55, z) for z in zs]; balayage('Rive', [a+b*(h*.5) for a, b in q], [(-w/2,-h/2-.1), (w/2,-h/2-.1), (w/2,h/2-.14), (w/2-.14,h/2), (-w/2+.14,h/2), (-w/2,h/2-.14)], m, haut=-UY)
def niche(c, x0, x1, z0, z1, fond, mat='fonte'):
    """caisson sombre derrière une baie percée dans la coque c, faces vers l'intérieur"""
    V = [c.face(x, z)[0]+UY*.25 for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]; V += [V3((v.x, fond, v.z)) for v in V]; maillage('Caisson', V, [(4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, lisse=20.)

# ================= AXES =================
HD, KD_, AD = V3((-12.6,0,89)), V3((-14,-3.2,50)), V3((-14.5,2.2,12.5)); HG, KG_, AG = V3((13.2,0,89)), V3((15.,-2.8,49.5)), V3((16,3,13))
SD, ED, WD = V3((-32.5,0,137.5)), V3((-40.5,3.5,110)), V3((-40.5,-16.5,90.5)); SG, EG, WG = V3((33,0,136)), V3((42,3.5,106.5)), V3((43,-14,81))
CT = V3((0,-4.5,166.3))
rac = pivot('bassin', (0,0,92)); lom = pivot('lombes', (0,2,103), rac); tr_ = pivot('tronc', (0,2,109), lom); cou = pivot('cou', (0,1.5,149), tr_); tete = pivot('tete', (0,-1.5,155.5), cou); mach = pivot('machoire', CT+V3((0,2,-4.6)), tete)
clD, clG = pivot('clavicule_D', (-20,2,137), tr_), pivot('clavicule_G', (20,2,137), tr_); epD, epG = pivot('epaule_D', SD, clD), pivot('epaule_G', SG, clG); coD, coG = pivot('coude_D', ED, epD), pivot('coude_G', EG, epG); poD, poG = pivot('poignet_D', WD, coD), pivot('poignet_G', WG, coG)
cuD, cuG = pivot('cuisse_D', HD, rac), pivot('cuisse_G', HG, rac); tiD, tiG = pivot('tibia_D', KD_, cuD), pivot('tibia_G', KG_, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)
nrm = lambda a, b, c: (V3(b)-V3(a)).cross(V3(c)-V3(b)).normalized()
axD, axG = -nrm(SD, ED, WD), -nrm(SG, EG, WG)      # axes de coude, vers +X

# ================= BASSIN =================
with pris(rac):
    B = gaine((0,.5,103), (0,.5,79), UX, [(0,17.5,12.5,12,0), (.2,20.5,13.8,13,0), (.45,21.5,13.8,13.2,0), (.7,19,12.4,12.4,0), (1,10,9,9,0)], 150, 60, 2.6); xw = B.P[:,0]; zw = B.P[:,2]; bas = zw-ip(np.abs(xw), [0,4.5,8,11,24], [80.5,81.5,88.5,92,93.5])
    B.tole('Culotte_D', mn(.9-xw+.0, bas, 101.2-zw), L_, base=.1, **KD); B.tole('Culotte_G', mn(xw+.9, bas, 101.2-zw), F_, base=.18, **KG)
    for s, m in ((-1, L_), (1, F_)): rive(B, s, np.linspace(81.6, 97., 9), m)
    for z in (83.5, 86.8, 90.1, 93.4, 96.7):
        p, n = B.face(0, z)
        for s in (-1, 1): vis(p+n*.84+UX*s*.72, n, .3)
    B.tole('Ceinture', mn(zw-97.2, 101.4-zw), 'bronze', base=.55, ep=.35, r=.2, riv=(.6, 2.4, .2), bosse=.05)
    for s, H, m, r, L in ((-1, HD, L_, 7., 12.5), (1, HG, F_, 7.8, 13.6)):
        tourillon(H, UX, r, L, 'laiton_mat' if s < 0 else F_, n=10); F = repere(H+UX*s*(L/2+.2), UX*s)
        for dy in (-1, 1): plaque('Chape_hanche', [[(-3.4,-1.6), (3.4,-1.6), (4.6,9.5), (-4.6,9.5)]], 1.2, base3(H+V3((s*(L/2-.6 if dy > 0 else -L/2+.9),0,1.5)), UY, UX), m, .15)
        boite('Sommier', (H.x, .5, 97.2), (11.5, 17, 5.5), 'fonte' if s > 0 else 'acier', .5)
    boite('Selle', (0,1,90.4), (16,12,10), 'fonte', 1.2); barre('Colonne', (0,4.5,94), (0,4.9,103.6), 2.4, 'fonte')
    for k in range(3): z = 100.4+k*3.1; tour('Vertebre', arrondir([(0,-1), (3.6,-1), (4.9,-.8), (5.4,-.3), (5.4,.4), (4.9,.9), (3.,1.05), (0,1.05)], .15), repere((0,4.5+k*.25,z), UZ), 'fonte' if k % 2 else 'acier')
# articulation du dos : deux vérins, une chaîne plate dans la rainure
for x, m in ((-7.5, L_), (7.5, F_)): verin((x,9.5,97), (x*.92,11.5,115.5), 3.4, 1.5, .4, m, pivots=(rac, tr_))
def ventre(piv, z0, z1, k, lui):
    with pris(piv):
        A = gaine((0,.5,z1), (0,.5,z0), UX, [(0,18.6+k,13.8+k*.8,12,.6), (.5,18+k,13.4+k*.8,11.6,.4), (1,17.6+k,13+k*.8,11.6,.2)], 120, 40, 2.6, 0); xw, sw, zz = A.P[:,0], np.abs(A.s), A.P[:,2]; h = mn(zz-z0, z1-zz, 27-sw)
        A.tole('Lame_ventre_D', mn(.7-xw, h), 'laiton_mat' if lui else L_, base=.15, **{**KD, 'riv': (.5, 2.2, .14)}); A.tole('Lame_ventre_G', mn(xw+.7, h), F_, base=.2, **{**KG, 'riv': (.7, 2.4, .24)})
        for s, m in ((-1, L_), (1, F_)): rive(A, s, np.linspace(z0+.4, z1-.4, 4), m, 1.2, .95)
        p, n = A.face(0, (z0+z1)/2-.6)
        for s in (-1, 1): vis(p+n*.78+UX*s*.7, n, .32)
ventre(rac, 99.4, 105.2, 0., 0); ventre(lom, 103.6, 110., .75, 1); ventre(tr_, 108.4, 116., 1.5, 0)
with pris(lom): barre('Colonne', (0,4.9,103), (0,5.4,110.2), 2.2, 'acier'); tour('Vertebre', arrondir([(0,-1), (3.6,-1), (5.6,-.3), (5.6,.4), (3.,1.05), (0,1.05)], .15), repere((0,5.4,109.6), V3((0,-.06,1))), 'fonte')

# ================= THORAX =================
def torse(u, v):
    a = 2*np.pi*u; z = 112.5+v*38.5; f = lambda *k: ip(v, [0,.1,.26,.42,.58,.7,.8,.89,.95,1.], k); c, s = np.cos(a), np.sin(a); e = 2/2.7
    rx = f(19.6,21.6,24.4,26.6,28.2,28.2,26.,20.5,15.2,11.2); ry = f(14.2,16.,18.4,19.8,20.2,19.2,17.2,14.,11.6,9.4); X = rx*np.sign(c)*np.abs(c)**e; Y = ry*np.sign(s)*np.abs(s)**e
    X = np.where(X > 0, X*1.045, X); pec = np.exp(-((np.abs(X)-12.5)/8.5)**2-((z-137.5)/6.5)**2)*(s < 0); return np.stack([X, Y+1.2-1.6*v-1.5*pec, z], 1)
P, N, T = surface(torse, 420, 230, 5); x, y, z = P.T; Th = Coque(P, N, T, x, y, z, x); av = y < 0
S = ip(z, [112,151], [1.2,-.6])-x; D, G = S+.5, .5-S       # couture : positif à droite
nD = np.where(av, rect(x, z, -13.6, 124.6, 8.6, 7.2, 1.8), -9); nG = np.where(av, rect(x, z, 14.4, 124.2, 8.4, 6.6, .9), -9); ep = lambda c: np.hypot(y-.5, z-c)
trD = np.where(x < -19, ep(137.5)-8.6, 9.); trG = np.where(x > 19, ep(136)-9.4, 9.); hd = lambda a, b: mn(z-a, b-z)
with pris(tr_):
    barre('Colonne', (0,5.4,109.7), (0,5,150), 2., 'fonte')
    k = dict(KD, riv=(.55, 2.2, .16), garde=(420, .13)); Th.tole('Flanc_D', mn(D, hd(113, 133.6), -nD, trD), L_, base=.1, graine=5, **k); Th.tole('Plastron_D', mn(D, hd(132.6, 149.6), trD, 8.5-y), L_, base=.36, graine=2, **k); Th.tole('Omoplate_D', mn(D, hd(132.6, 149.4), trD, y-7.7), 'laiton_mat', base=.2, graine=8, **k)
    for i, (a, b) in enumerate(((113,119), (118,131.4), (130.4,139.6), (138.8,149.6))): Th.tole('Virole_G', mn(G, hd(a, b), -nG, trG), F_, base=.12+.28*(i % 2), graine=20+i, **{**KG, 'riv': (.75, 1.9, .3), 'bosse': .24, 'garde': (420, .13)})
    for s, q, m in ((1, S, L_), (-1, -S, F_)): Th.tole('Couture', mn(q, 1.35-q, hd(113.2, 149.4)), m, base=.55, ep=1.25, r=.25, riv=None, bosse=.03, garde=(700, .2))
    for i, zz in enumerate(np.linspace(115, 147.5, 11)):                      # 22 vis de couture avec le dos : pas neufs contre pas anciens
        for o, d in (((ip(zz, [112,151], [1.2,-.6]), -90, zz), UY),):
            p, n = Th.sur(o, d)
            for s in (-1, 1):
                h = p+n*1.05+UX*s*1.3; tour('Porcelaine', [(.75,0), (.75,.32), (0,.32)], repere(h, UX*s), 'porcelaine', 10); vis(h+UX*s*.3, UX*s, .44, F_ if (i == 7 and s < 0) else 'acier')
    for q, m in ((nD, L_), (nG, F_)): Th.tole('Cadre_baie', mn(q+1.3, .15-q), m, base=.62, ep=.4, r=.25, riv=(.65, 2., .17), rmat='acier')
    niche(Th, -23, -4.4, 116.6, 132.6, 2.); niche(Th, 5.2, 23.6, 116.8, 131.6, 2.)
    # baie droite : multiplicateur à deux cylindres et balancier de couplage (AUT-NRJ-MULT)
    MC = V3((-13.6,-9.5,0))
    for i, dx in enumerate((-4.7, 4.7)):
        c = MC+UX*dx; tour('Cylindre_vapeur', arrondir([(0,116.8), (3.9,116.8), (3.9,117.6), (3.35,117.8), (3.35,123.4), (3.9,123.6), (3.9,124.5), (1.7,124.6), (1.7,125.5), (.84,125.6)], .12), Matrix.Translation(c), 'laiton_mat' if i else 'cuivre'); couronne_vis(Matrix.Translation(c+UZ*124.5), 3., 7, .24); piston(barre('Plongeur', c+UZ*121, c+UZ*129.2, .9, 'acier_poli'), 1.8, 1.1, .5*i)
        for zz in (118.9, 120.4, 121.9): tour('Cercle', [(3.35,-.16), (3.6,-.12), (3.6,.12), (3.35,.16)], Matrix.Translation(c+UZ*zz), 'laiton')
    o = plaque('Balancier', [[(-6.2,-.5), (-6.2,.5), (-1.4,1.3), (1.4,1.3), (6.2,.5), (6.2,-.5), (1.4,-1.1), (-1.4,-1.1)], cercle(0, 0, .55), cercle(-3, .1, .35), cercle(3, .1, .35)], .8, base3(MC+V3((0,-1.6,129.3)), UX, -UY), 'acier', .08); oscillant(o, .17, 1.1, .25); barre('Axe_balancier', MC+V3((0,-2.3,129.3)), MC+V3((0,9,129.3)), .5, 'acier_poli'); boite('Bati_mult', MC+V3((0,5.5,125)), (17,3,15), 'fonte', .4)
    conduite([MC+V3((-4.7,-3.2,118.4)), MC+V3((0,-5.6,117.6)), MC+V3((4.7,-3.2,118.4))], .6, 'cuivre'); boite('Boite_tiroir', MC+V3((0,-1.2,121)), (2.6,4.4,5.2), 'fonte', .3); barre('Tige_tiroir', MC+V3((0,-1.6,123.5)), MC+V3((0,-1.6,128.2)), .25, 'acier_poli')
    for dz in (119.2, 122.6): vis(MC+V3((0,-3.4,dz)), -UY, .3)
    # baie gauche : boîte à crabots et treuil, derrière les barreaux
    W0 = repere((9.4,-10.5,121.4), -UY); axes, w_ = train('Boite_crabots', W0, [(.2,20,20,.62), (.2,14,34,-.15), (.2,12,24,1.9)], .5, ep=.8, pas_z=1.1)
    for a in axes: barre('Manchon_boite', a.translation-UY*3.1, a.translation+UY*1, .84, 'acier')
    for a in axes: barre('Palier', a.translation+UY*.8, a.translation+UY*9, .9, 'bronze')
    boite('Bati_boite', (14.4,-2,124.2), (17.6,8,14), 'fonte', .4)
    for i in range(6): xx = 7.4+i*2.8; p, n = Th.face(xx, 124.2); q = [Th.face(xx, zz) for zz in np.linspace(117.2, 131.2, 5)]; tuyau('Barreau', [a+b*.55 for a, b in q], .42, F_, n=6)
    # platines d'épaule, colletin
    for s, cl, C, r, m in ((-1, clD, SD, 8.6, L_), (1, clG, SG, 9.4, F_)):
        tour('Platine_epaule', arrondir([(0,-6), (r+.9,-6), (r+1.3,-4.6), (r+1.3,-3.4), (r+.4,-3), (r-.8,-2.4), (r-1.2,.5), (0,.5)], .3), repere(C-UX*s*8, UX*s), 'fonte' if s > 0 else 'acier'); couronne_vis(repere(C-UX*s*8, UX*s), r+.1, 12, .36, -3.)
    tour('Colletin', arrondir([(8.2,-1.6), (12.6,-1.8), (13.1,-1.), (12.6,0), (10.9,1.2), (10.5,3.4), (9.9,3.7), (9.3,3.2), (9.1,.2), (8.2,-.4)], .2), Matrix.Translation((0,-.5,149.6))@Matrix.Diagonal((1.,.9,1.,1.)), 'bronze'); tour('Collerette', arrondir([(10.6,-.5), (14.7,-1.5), (15.1,-1.2), (15.,-.6), (10.6,.45)], .15), Matrix.Translation((0,-.4,149.9))@Matrix.Diagonal((1.,.8,1.,1.)), 'bronze', 44); tour('Fond_col', [(9.6,0), (0,.6)], Matrix.Translation((0,-.5,149.8)), 'fonte', 24)
    # manomètre K-C07, prise de pression et collier de vanne
    p, n = Th.face(-13.6, 140.2); GM = repere(p+n*.3, n+V3((0,-.35,.12))); cadran(GM, 4.5, 20, 16, 12.5, animer=(.03, 2.3)); tour('Embase_mano', arrondir([(5.7,-1.), (5.7,.4), (5.1,.6), (4.6,.6)], .1), GM, 'acier'); couronne_vis(GM, 5.35, 8, .2, .45, tete='fendue'); q = GM@V3((0,0,1.))
    colv = [V3((11.7*math.sin(a), -.5-10.7*math.cos(a), 150.9)) for a in np.radians((168,140,110,80,50,22,-4,-18))]; conduite(colv+[V3((-6.4,-12.2,150.5)), Th.face(-9.8, 147.6)[0]+V3((0,-1.6,1.1)), GM@V3((.1,6.6,1.9)), GM@V3((0,4.6,1.5))], .72, 'cuivre')
    robinet(V3((-.4,-11.2,150.9)), UX, V3((-.10,-1,.02)), .98, 'laiton'); conduite([colv[0], V3((4.4,14.6,149.4)), V3((2.6,15.8,148.4))], .72, 'cuivre'); [collier(V3((11.7*math.sin(a), -.5-10.7*math.cos(a), 150.9)), V3((math.cos(a), .9*math.sin(a), 0)), .78, 'bronze') for a in (1.9, .75, -.45)]
    p, n = Th.face(-6.2, 135.2); cadran(repere(p+n*.3, n), 1.5, 6, 5, 3.6, 12); tuyau('Capillaire', [p+n*.6+UZ*1.4, p+n*1.1+UZ*5, V3((-5.2,-14.4,145.4))], .14, 'cuivre')
    # plaques, doublante de l'an 86, matricule limé
    for xx, zz, li, w, h, m in ((-13.4, 134.1, [('PROPRIETE DE LA FONDERIE', .62)], 11.6, 1.5, 'laiton_mat'), (15.5, 142.4, [('SERIE III', 1.), ('AN 52', .8)], 7, 3., 'laiton_mat'), (8.2, 147.3, [('III-6158', .7)], 4.6, 1.2, F_)): p, n = Th.face(xx, zz); q_ = [Th.face(xx+d*w/2, zz+e*h/2)[0] for d in (-1, 1) for e in (-1, 1)]; n = ((q_[2]-q_[0]).cross(q_[1]-q_[0])).normalized(); n = n if n.y < 0 else -n; plaque_id(p+n*(.95 if xx > 0 else .66), n, li, w, h, m); barre('Cale_plaque', p-n*.3, p+n*(.94 if xx > 0 else .65), .8, F_)
    p, n = Th.face(4.3, 134.4); F = base3(p+n*1.05, UZ, n); plaque('Doublante', [rectangle(12, 3.6, .3)], .5, F, 'tole_rouillee', .06); rivets([F@V3((a, b, .25)) for a in (-4.6,0,4.6) for b in (-1.1,1.1)][:3], [n]*3, .42, 'laiton'); rivets([F@V3((a, b, .25)) for a in (-4.6,0,4.6) for b in (-1.1,1.1)][3:], [n]*3, .42, F_)
    graisseur(Th.face(-22.4, 135.4)[0], Th.face(-22.4, 135.4)[1], .5)

# ================= DOS : accumulateur, batterie, cheminées =================
with pris(tr_):
    A = V3((-10.4,25,109.5)); Ra = 10.2; Rz = Matrix.Translation(A)
    tour('Accumulateur', arrondir([(0,-2.8), (4.6,-2.6), (8.4,-1.2), (Ra-.5,.2), (Ra,1.4), (Ra,40), (Ra-.5,41.4), (8.4,43), (5,44.6), (2,45), (0,45)], .6), Rz, 'tole', 44)
    for i, h in enumerate((3, 14.5, 26, 37.5)): tour('Cerclage', arrondir([(Ra-.05,-1.), (Ra+.4,-.9), (Ra+.4,.9), (Ra-.05,1.)], .1), Matrix.Translation(A+UZ*h), L_ if i != 2 else 'cuivre', 44); a = np.arange(24)*2*np.pi/24; rivets(np.stack([A.x+(Ra+.4)*np.cos(a), A.y+(Ra+.4)*np.sin(a), a*0+A.z+h], 1), np.stack([np.cos(a), np.sin(a), a*0], 1), .24, 'acier')
    for h in (8.7, 32): boite('Sauterelle', A+V3((-3.2,Ra-.25,h)), (1.4,1.2,4.4), 'laiton', .2); barre('Axe_sauterelle', A+V3((-4.4,Ra+.3,h)), A+V3((-2,Ra+.3,h)), .3, 'acier_poli')
    rivets_ligne(A+V3((3.6,Ra-.62,1.6)), A+V3((3.6,Ra-.62,39.5)), V3((.35,.93,0)), 1.8, .24, 'acier'); plaque_id(A+V3((-1.2,Ra-.02,20.4)), UY, [('8,8 L  16 BAR', .8), ('0417', 1.1)], 6.4, 3.2)
    tour('Dome', arrondir([(3.4,44.2), (3.4,45.6), (2.7,45.8), (2.7,48.4), (2.2,49.4), (0,49.6)], .15), Rz, 'cuivre'); couronne_vis(Rz, 3.05, 6, .22, 45.6); tour('Injection', arrondir([(2.2,-2), (2.2,-3.4), (1.7,-3.6), (1.7,-5.2), (1.1,-5.2), (1.1,-3)], .1), Rz, 'bronze')
    robinet(A+V3((5.6,.5,46.8)), UX, V3((.1,1,.25)), .95, 'laiton'); conduite([A+V3((2.4,.5,46.8)), A+V3((9.8,.5,46.8)), A+V3((12.4,-3,44)), A+V3((12.4,-8.5,40))], .95, 'cuivre', coude=2.6); tour('Detendeur', arrondir([(0,-3.6), (2.4,-3.6), (2.8,-3), (2.8,0), (2.1,.6), (2.1,3.2), (1.2,4), (0,4)], .2), repere((2.1,15.6,147), V3((0,.5,1))), 'laiton_mat')
    # soupape de cuivre (K-C06) et les trois cheminées sur leur platine
    CF, CU, CL = V3((-22.4,14.2,0)), V3((-15.4,11.4,0)), V3((-28.4,13.2,0)); plaque('Platine_cheminees', [rectangle(21, 9.6, 1.6)], 1., Matrix.Translation((-22.4,12.6,141.6)), 'acier', .12)
    for a in (-31, -14): barre('Equerre', (a,15.5,141.4), (a*.72,13,130), .7, 'fonte')
    cheminee(CF+UZ*139, 45, 2.7, 'tole', 4); cheminee(CU+UZ*142, 31, 1.75, 'cuivre', 3); cheminee(CL+UZ*140, 24.5, 1.55, 'laiton', 2)
    tour('Pot_detente', arrondir([(0,115), (3,115.2), (4.4,116.4), (4.5,118), (4.5,136), (4.2,137.4), (3,138.4), (3,140)], .3), Matrix.Translation(CF), 'tole')
    for h in (119, 134): tour('Collier_pot', [(4.5,-.7), (4.8,-.6), (4.8,.6), (4.5,.7)], Matrix.Translation(CF+UZ*h), L_); vis(CF+V3((-3.4,3.4,h)), V3((-1,1,0)), .36)
    conduite([CF+V3((0,4.2,121)), CF+V3((1.5,6.5,119)), CF+V3((2.6,3.6,113.5)), CF+V3((7,-3,113))], 1.05, 'fonte'); conduite([A+V3((0,0,48.6)), A+V3((-3.4,-6.8,49.2)), CU+V3((1.9,2.6,152)), CU+V3((0,1.4,146))], .85, 'cuivre'); flexible([CL+V3((0,1.2,143)), CL+V3((-2.4,3.4,136)), CL+V3((-1,2,126)), V3((-22.5,10,117))], .65, 'laiton_mat')
    tour('Soupape', arrondir([(0,5.6), (.7,5.6), (.7,4.6), (1.3,4.4), (1.3,1.), (1.8,.8), (1.8,-1)], .1), repere(A+V3((-4.6,2.6,43.6)), V3((-.25,.15,1))), 'laiton'); ressort(A+V3((-4.9,2.8,45.1)), A+V3((-5.7,3.2,48.2)), 1., .17, 4)
    # batterie nickel-fer dans sa loge, verrou quart de tour, couteau, câbles
    bx, by = 11.4, 24.2; boite('Loge', (bx,20,127), (16.4,10,34), 'fonte', .5); boite('Caisse_batterie', (bx,by+1,128), (14.4,14.4,29), F_, .5)
    for zz in (115.6, 128, 140.6): boite('Frette', (bx,by+.9,zz), (15.2,15.2,1.7), 'fonte', .25); rivets_ligne((bx-6.4,by+8.55,zz), (bx+6.4,by+8.55,zz), UY, 2.1, .27, F_); rivets_ligne((bx+7.65,by-5.4,zz), (bx+7.65,by+7,zz), UX, 2.1, .27, F_)
    for i in range(5):
        for j in range(4): tour('Borne', [(.95,0), (.95,.5), (.5,.55), (.5,1.4), (0,1.4)], Matrix.Translation((bx-5.4+i*2.7,by-4.4+j*3.5,142.4)), 'porcelaine' if (i+j) % 2 else 'cuivre', 8)
    for j in range(4): boite('Barrette', (bx,by-4.4+j*3.5,143.4), (12,.9,.26), 'cuivre', .05)
    tour('Verrou', arrondir([(2.6,0), (2.6,.6), (2,.8), (1.3,.9), (1.3,1.8), (0,1.8)], .1), repere((bx,by+8.2,134.4), UY), L_); boite('Poignee', (bx,by+10.2,134.4), (8.6,.9,1.3), 'acier_poli', .3, None); tuyau('Anse', [(bx-4.6,by+8,122.5), (bx-4.6,by+10.6,122.5), (bx,by+11,122.3), (bx+4.6,by+10.6,122.5), (bx+4.6,by+8,122.5)], .6, 'acier'); plaque_id((bx,by+8.24,118.8), UY, [('24 V  300 WH', .9)], 8.4, 1.7, 'laiton_mat')
    flexible([(bx-5.4,by-5,143.6), (bx-7,by-8,147.4), (3.6,12.6,149.6), (4.6,8.6,150.2)], .62, F_); flexible([(bx+5.4,by-5,143.6), (bx+8.4,by-8,146.2), (22.4,12,142), (24.4,7,139)], .62, F_); flexible([(bx+5.4,by+2,143.4), (bx+10,by+1,141), (bx+11.6,by-4,131), (24,12.5,122)], .55, 'cuivre')
    # râble à braises (le métier se lit à la silhouette) : hampe en fer, anneau de poigne, palette ajourée ; deux mâchoires à ressort le tiennent
    R0, R1 = V3((-17,38.6,91)), V3((31,36.4,176)); ur = (R1-R0).normalized(); tr_r = ur.cross(UY).normalized(); tr_r = tr_r if tr_r.x > 0 else -tr_r
    barre('Hampe_rable', R0, R1, 1.05, 'fer_noir', n=10)
    for t in (.06, .1, .14): tour('Bague_poigne', [(1.05,-.7), (1.5,-.5), (1.5,.5), (1.05,.7)], repere(R0.lerp(R1, t), ur), 'bronze', 10)
    tuyau('Anneau_rable', [R0+tr_r*3.4*math.sin(a)-ur*(3.4-3.4*math.cos(a)) for a in np.linspace(0, 2*math.pi, 17)], .75, 'fer_noir', n=8)
    tour('Douille_rable', arrondir([(1.05,-3), (1.9,-2.4), (1.9,1.2), (1.3,2.4), (0,2.4)], .15), repere(R1, ur), 'fonte', 12)
    FP = base3(R1+ur*7.2, tr_r, UY); ys_ = 1 if (FP.to_3x3()@UY).dot(ur) > 0 else -1
    pal = [(-3.,-5.2*ys_), (3.,-5.2*ys_), (10.,.6*ys_), (10.,5.8*ys_), (6.6,3.8*ys_), (3.3,5.8*ys_), (0,3.8*ys_), (-3.3,5.8*ys_), (-6.6,3.8*ys_), (-10.,5.8*ys_), (-10.,.6*ys_)]
    plaque('Palette_rable', [pal, cercle(-4.6,.8*ys_,1.35,10), cercle(0,.2*ys_,1.35,10), cercle(4.6,.8*ys_,1.35,10)], 1.1, FP, 'tole', .2)
    plaque('Nervure_rable', [capsule(8.6, 1.5, 1.)], 1.9, base3(R1+ur*4.4, ur, tr_r), 'fonte', .25)
    rivets([FP@V3((a_, b_*ys_, .55)) for a_, b_ in ((-6.5,1.2), (6.5,1.2), (-1.6,-3.2), (1.6,-3.2))], [UY]*4, .5, 'acier')
    for t, yb in ((.3, 31.2), (.55, 32.)):
        q = R0.lerp(R1, t); boite('Bras_machoire_rable', (q.x, (q.y+yb)/2-.6, q.z), (2.2, q.y-yb+1.4, 1.6), 'acier', .25)
        tour('Machoire_rable', [(1.05,-1.3), (1.75,-1.1), (1.75,1.1), (1.05,1.3)], repere(q, ur), 'laiton', 12); vis(q+UY*1.8, UY, .42)
    # rainure : dynamo d'échappement et son train 12/48 module 1 (AUT-NRJ-DYN-04), chaîne plate du dos
    chaine([(1.6,20.6,113), (1.6,21,125), (1.6,20.8,136), (1.6,19.6,144)], 1.27, 1.6, False); DY = repere((4.4,29.3,112.6), UY)
    boite('Carter_dynamo', (7.6,24.6,110.8), (17,8.4,6.4), 'fonte', .8); roue('Pignon_turbine', .1, 12, .9, DY@Matrix.Translation((-1.2,-.7,0)), 'acier', 6.4, trou=.18); Mx_, ph = engrener(DY@Matrix.Translation((-1.2,-.7,0)), .1, 12, 48, .12); roue('Roue_dynamo', .1, 48, .7, Mx_@Matrix.Rotation(ph, 4, 'Z'), 'laiton', -1.6, trou=.3, bras=5); barre('Arbre_dynamo', Mx_.translation-UY*1.5, Mx_.translation+UY*.7, .3, 'acier_poli'); barre('Arbre_turbine', (DY@V3((-1.2,-.7,-1.5))), (DY@V3((-1.2,-.7,.7))), .2, 'acier_poli')
    tour('Generatrice', arrondir([(0,-3), (2.5,-3), (2.8,-2.6), (2.8,2.6), (2.5,3), (0,3)], .15), repere((12.4,28,110.4), UX), 'cuivre'); flexible([(15.2,28,110.6), (18.6,27.6,113), (19.4,25,120), (18.4,24,126)], .4, F_)
    # contrepoids de la série III sur ses guides, à gauche
    for yy in (12.2, 16.6): barre('Guide_poids', (24.6,yy-1.5,113.5), (23.4,yy-1.5,141.5), .45, 'acier_poli')
    boite('Contrepoids', (24.1,12.9,124), (5.4,8.6,8.4), 'fonte', .7); [boite('Traverse_guide', (24.6-.03*(zz-113),12.9,zz), (3.6,8.2,1.4), F_, .2) for zz in (114, 141)]; tour('Poulie', arrondir([(0,-.6), (2.2,-.6), (2.2,-.4), (1.7,0), (2.2,.4), (2.2,.6), (0,.6)], .05), repere((23.6,12.9,144), UX), 'fonte'); barre('Cable', (24,15,128), (23.6,14.9,144), .13, 'acier_poli', n=6); boite('Etrier_poulie', (23.5,12.9,142.6), (2.4,2,3), F_, .2); plaque_id((26.84,12.9,124), UX, [('5 KG', 1.3)], 5, 2.4, 'fonte')

# ================= EPAULES =================
def spalliere(piv, C, s, prof, lames):
    """lames de révolution autour de l'axe d'épaule : elles tournent avec le bras sans jamais mordre le tronc"""
    q = C+UX*s*(prof[-1][0]); p = C+UX*s*prof[0][0]; L = prof[-1][0]-prof[0][0]; E = gaine(p, q, UY*s, [((a-prof[0][0])/L, r, r*1.04, r, 0) for a, r in prof], 110, 60, 2.06, 1)
    for pv, nom, z0, z1, av_, ar, m, k in lames:
        with pris(pv): E.tole(nom, mn(E.z-z0, z1-E.z, av_-E.s*(1 if s > 0 else -1), ar+E.s*(1 if s > 0 else -1)), m, **k)
    return E
with pris(clD):
    tour('Rotule_D', arrondir([(0,-8.4), (6.4,-8.4), (6.8,-7.6), (6.8,-3), (7.8,-2.6), (7.8,1.8), (7.2,2.4), (4.6,2.8), (0,2.8)], .25), repere(SD, -UX), 'laiton_mat')
    M0 = repere(SD-UX*6.2, -UX, .3); an = math.radians(128)
    tour('Moteur_epaule', arrondir([(0,-7.6), (1.7,-7.6), (2.1,-7.2), (2.1,-1.4), (1.5,-1.1), (0,-1.1)], .15), M0@Matrix.Translation((7.4*math.cos(an), 7.4*math.sin(an), 0)), 'fonte')
with pris(epD): roue('Couronne_epaule', .2, 60, 1.1, M0, 'acier', trou=2., bras=6)
with pris(clD):
    m1, ph = engrener(M0, .2, 60, 14, an); pigE = pivot('pignon_epaule', m1.translation, clD, -UX)
    with pris(pigE): roue('Pignon_epaule', .2, 14, 1.5, m1@Matrix.Rotation(ph, 4, 'Z'), 'laiton', trou=.4); barre('Arbre_pignon', m1.translation+UX*2, m1.translation-UX*1.2, .45, 'acier_poli')
kD = dict(KD, riv=(.6, 2.1, .17), ep=.28)
spalliere(None, SD, -1, [(-5.4,9.9), (-2.5,11.1), (1,11.7), (5,11.3), (8.5,10.), (11.,8.6)], [(clD, 'Spalliere_D1', .3, 6.4, 14.5, 15.5, L_, dict(kD, base=.75)), (epD, 'Spalliere_D2', 5.2, 11.8, 14, 15, 'laiton_mat', dict(kD, base=.4)), (epD, 'Spalliere_D3', 10.6, 16.2, 11.5, 13.5, L_, dict(kD, base=.05))])
with pris(epD):
    F = repere(SD-UX*8.2, -UX); tour('Chapeau_epaule', arrondir([(2.9,-1.4), (3.5,-1.), (3.5,.1), (2.6,.7), (1.2,1.1), (0,1.2)], .2), F, 'laiton'); couronne_vis(F, 2.7, 6, .26, .35); graisseur(SD-UX*9.3, -UX, .5)
    plaque('Jante_flasque', [cercle(0,0,8.9), cercle(0,0,7.9)], .5, repere(SD-UX*7.3, -UX), L_, .08)
    for a in np.radians((20,110,200,290)): plaque('Bras_flasque', [capsule(8.6, .75, .6)], .45, base3(SD-UX*7.3, V3((0,math.cos(a),math.sin(a))), -UX), 'laiton_mat', .08)
with pris(clG): tour('Rotule_G', arrondir([(0,-8.4), (7.6,-8.4), (8.,-7.6), (8.,-3), (9,-2.4), (9,2.4), (8.2,3.2), (0,3.4)], .3), repere(SG, UX), 'fonte')
kG = dict(KG, riv=(.8, 2., .33), bosse=.34, ep=.6)
EGp = spalliere(None, SG, 1, [(-6,11.2), (-2.5,12.9), (1.5,13.6), (5,13.3), (8.2,12.2)], [(clG, 'Spalliere_G1', .3, 7.6, 17.5, 18.5, F_, dict(kG, base=.8)), (epG, 'Spalliere_G2', 6.2, 13.9, 16, 17.5, F_, dict(kG, base=.1, graine=11))])
with pris(clG):          # deux nervures de portage : les sangles de l'an 60 ont creusé entre elles
    for zz in (2.2, 5.2): EGp.tole('Nervure', mn(.75-np.abs(EGp.z-zz), 15-np.abs(EGp.s)), 'tole_rouillee' if zz > 4 else F_, base=1.2, ep=.7, r=.2, riv=None, bosse=.1)

# ================= BRAS DROIT : huile, 80 bar =================
uD = (ED-SD).normalized(); fD = (WD-ED).normalized(); U0 = SD+uD*1.; nA = axD.cross(uD).normalized(); nA = nA if nA.y < 0 else -nA; nF = axD.cross(fD).normalized(); nF = nF if nF.z > 0 else -nF
with pris(epD):
    for o in (-3.9, 3.9): longeron(SD+uD*5, ED, axD, 5.2, 4.5, 1., o, L_, 3).data.bevel_depth = .06
    barre('Humerus', SD+uD*2, ED, 3., 'acier'); tourillon(SD+uD*6.5, axD, 4.7, 9.4, 'laiton_mat'); tourillon(ED, axD, 4.9, 10.6, 'laiton_mat', n=10)
    HU = gaine(SD+uD*8.5, ED-uD*3.6, UX, [(0,7.7,7.9,8.2,0), (.35,8.4,8.7,8.8,0), (.75,7.3,7.7,7.5,0), (1,6.2,6.6,6.3,0)], 96, 56, 2.35); h = mn(HU.z-.2, (ED-uD*3.6-SD-uD*8.5).length-.2-HU.z)
    HU.tole('Brassard_ext', mn(h, 13.8-np.abs(HU.s+15.)), L_, base=.1, **KD); barre('Entretoise_brassard', SD+uD*17., HU.sur(SD+uD*17., V3((5.2,3.1,0)))[0]+V3((.3,.18,0)), .9, 'acier'); HU.tole('Brassard_dos', mn(mn(HU.z-3, 13.5-HU.z), 6.4-np.abs(HU.s-18.5)), 'laiton_mat', base=.1, **KD)
att = ED+fD*6.2+nF*3.6; pp = verin(SD+uD*7.5+nA*7.8, att, 4.2, 1.8, .42, 'acier', pivots=(epD, coD)); pq = verin(SD+uD*8-nA*7.4, ED+fD*1.2-nF*5.2, 3., 1.3, .3, 'laiton_mat', pivots=(epD, coD))
with pris(epD):
    flexible([SD+V3((4.5,-7.4,-3)), SD+V3((-1,-11.5,-5)), pp[0]+V3((.4,-2.4,2)), pp[0]], .55, F_); flexible([SD+V3((5.5,-7.8,-6)), SD+V3((2.4,-11.5,-13)), pp[1]+V3((3.4,-2.2,2.6)), pp[1]], .5, 'laiton_mat')
    for q in (pp[0], pp[1]): collier(q, nA, .6)
with pris(coD):
    for o in (-2.9, 2.9): longeron(ED, WD, axD, 4.8, 3.3, .9, o, L_, 3)
    for o in (-1, 1): plaque('Levier_coude', [[(-2.4,1.5), (4.6,1.5), (7.6,3.2), (6.8,4.7), (5.2,4.7), (-1.,4.)], cercle(6.2, 3.6, .6)], .8, base3(ED+axD*o*1.7, fD, -fD.cross(nF)), 'acier', .1)
    AV = gaine(ED+fD*4.4, WD-fD*2.6, axD, [(0,6.6,6.1,6.6,0), (.28,7.3,6.8,7.4,0), (.7,5.8,5.6,5.9,0), (1,4.6,4.4,4.6,0)], 100, 60, 2.3); LA = (WD-ED).length-7.; sgn = 1 if V3(np.array(base3(ED, axD, fD))[:3,1]).dot(nF) > 0 else -1; h = mn(AV.z-.1, LA-.1-AV.z); fen = np.where(AV.y*sgn > 0, rect(AV.x, AV.z, 0, LA*.55, 2.3, LA*.27, .8), -9)
    AV.tole('Canon_avant_bras', mn(h, -fen, np.where(AV.y*sgn < 0, np.abs(AV.x)-2.2, 9)), L_, base=.1, **KD); AV.tole('Bague_canon', mn(AV.z-LA+2.2, LA-.0-AV.z), 'cuivre', base=.4, ep=.3, r=.16, riv=(.5, 1.6, .15)); AV.tole('Cadre_fenetre', mn(fen+.8, .1-fen), 'laiton_mat', base=.35, ep=.25, r=.15, riv=None)
    g0 = ED+fD*7.2                                                     # cinq moteurs de doigts et leurs tambours, vus par la fenêtre
    for k in range(5):
        c = g0+axD*(-2.8+1.4*k)+nF*(2.5 if k % 2 else 1.4); tour('Moteur_doigt', arrondir([(0,0), (.95,0), (.95,4.8), (.7,5), (.35,5), (.35,6.2)], .08), repere(c, fD), 'cuivre' if k % 2 else 'fonte', 12); tour('Tambour', [(.9,5.8), (.9,6), (.6,6.1), (.6,7.2), (.9,7.3), (.9,7.5), (0,7.5)], repere(c, fD), 'laiton', 12); barre('Cable_doigt', c+fD*7.2+nF*.6, WD+axD*(-1.8+.9*k)+nF*2.2, .07, 'acier_poli', n=5)
    tourillon(WD, axD, 3.5, 7.8, 'laiton_mat'); plaque_id(ED+fD*13+axD*-6.85-nF*.6, -axD, [('VII-0417-BD', .7)], 6.4, 1.3, haut=nF)
    flexible([ED-axD*5+fD*2-nF*3, ED-axD*7.6+fD*7-nF*4.8, WD-axD*4.6-fD*3-nF*2.4], .5, F_)

# ================= MAIN DROITE =================
hD = V3((.10,-.50,-.86)).normalized(); gD = (axD-hD*axD.dot(hD)).normalized(); pD = gD.cross(hD).normalized(); pD = pD if pD.x*0+pD.y > 0 else -pD    # h : doigts, g : axe de prise, p : côté paume
doigtsD = []
with pris(poD):
    B_ = lambda a, b, c: WD+gD*a+hD*b+pD*c; MB = lambda a, b, c: base3(B_(a, b, c), gD, pD)
    F = repere(WD+hD*3.2, hD); tour('Bague_poignet', arrondir([(0,-1.6), (3.1,-1.6), (3.1,-.6), (3.8,-.3), (3.8,.9), (3.2,1.2), (0,1.2)], .12), F, 'acier'); couronne_vis(F, 3.45, 8, .2, .85); yy = 1. if MB(0,0,0).to_3x3()@UY @ hD > 0 else -1.
    ct = [(-3.9,yy*4.2), (3.9,yy*4.2), (4.9,yy*6.8), (4.7,yy*12), (-4.7,yy*12), (-4.9,yy*6.8)]; ct = ct if yy > 0 else ct[::-1]
    plaque('Paume', [ct], .6, MB(0,0,1.45), 'laiton_mat', .12); plaque('Dos_main', [arrondir(ct, 1.1, 3, True)]+[rectangle(1.1, 4.4, .4, a, yy*8.4) for a in (-3,-1,1,3)], .55, MB(0,0,-1.75), L_, .12)
    for a in (-4.1, 4.1):
        for b in (5.4, 11): barre('Entretoise', B_(a, b, -1.6), B_(a, b, 1.5), .4, 'acier'); vis(B_(a, b, -2.), -pD, .24)
    for i in range(3): boite('Patin', (0,0,0), (8.2,1.5,.4), 'bronze', .12, MB(0, 6.4+i*2, 1.9))
    for k in range(4): barre('Tendon_dos', B_(-1.6+k*1.05, 1.4, -2.1), B_(-3.5+k*2.35, 11.6, -1.9), .11, 'acier_poli', n=5)
    for a in (-4.75, 4.75): boite('Flasque_jointures', (a, yy*11.7, -.1), (.55,2.4,3.5), 'laiton_mat', .12, MB(0,0,0))
    barre('Arbre_jointures', B_(-5.1, 12.4, -.2), B_(5.1, 12.4, -.2), .5, 'acier_poli')
    plaque_id(B_(0, 5.6, -2.05), -pD, [('0417', .8)], 3.2, 1.2, haut=-hD)
def doigt(nom, base, d, lg, plis, r, axe, parent, bout='bronze'):
    """doigt à câbles ; axe orienté pour qu'un angle positif referme vers la paume"""
    out = []; p = V3(base); par = parent
    for k, (l, c) in enumerate(zip(lg, plis)):
        d = (Matrix.Rotation(math.radians(c), 3, axe)@d).normalized(); q = p+d*l; pv = pivot(f'{nom}_{k+1}', p, par, axe)
        with pris(pv):
            tour('Jointure', arrondir([(0,-r*1.2), (r*.8,-r*1.2), (r*1.05,-r), (r*1.05,-r*.35), (r*.8,-r*.2), (r*.8,r*.2), (r*1.05,r*.35), (r*1.05,r), (r*.8,r*1.2), (0,r*1.2)], .05), repere(p, axe), 'laiton_mat', 14)
            for o in (-1, 1): vis(p+axe*o*r*1.18, axe*o, r*.27, tete='fendue', rondelle=False); plaque('Phalange', [capsule(l, r*.98, r*.84)[::1]], r*.36, base3(p+axe*o*r*.74, d, axe), L_ if k == 0 else 'laiton_mat' if k == 1 else 'acier', .04)
            boite('Dos_phalange', (l*.5,0,0), (l*.62, r*.5, r*1.2), 'acier', .08, base3(p-d.cross(axe)*(-r*.55 if nom != 'pouce' else -r*.55), d, axe)); barre('Tendon', p+d.cross(axe)*r*.8, q+d.cross(axe)*r*.7, .07, 'acier_poli', n=5)
            if k == len(lg)-1: tour('Pulpe', arrondir([(0,-r*.9), (r*.78,-r*.9), (r*.98,-r*.6), (r*.98,r*.6), (r*.78,r*.9), (0,r*.9)], .06), repere(q, axe), bout, 14)
        out.append(pv); p = q; par = pv
    return out
aF = gD if (gD.cross(hD)).dot(pD) > 0 else -gD                          # rotation + autour de aF : h vers la paume
for k, a in enumerate((-3.5, -1.15, 1.2, 3.55)): doigtsD.append(doigt(f'doigt{k+1}', B_(a, 12.6, -.2), (hD+gD*a*.012).normalized(), [4.7,3.5,2.7] if k in (1, 2) else [4.3,3.1,2.4], [16+3*k,24+3*k,18], .95, aF, poD))
tw = -1 if gD.x > 0 else 1                                              # pouce du côté du corps ? non : du côté avant, vers l'autre main
pth = (hD*.62+gD*.72*(-tw)*1.+pD*.38).normalized(); ath = pth.cross(-gD*(-tw)*.6+hD*.2+pD*.4).normalized(); pouce = doigt('pouce', B_(-tw*4.4, 6.6, .9), pth, [4.6,3.6], [8,18], 1.08, ath, poD)
PRD = B_(0, 14.6, 3.4)

# ================= BRAS GAUCHE : chaînes, 60 N·m à l'arbre =================
uG = (EG-SG).normalized(); fG = (WG-EG).normalized(); nG_ = axG.cross(fG).normalized(); nG_ = nG_ if nG_.z > 0 else -nG_; nB = axG.cross(uG).normalized(); nB = nB if nB.y < 0 else -nB; LB = (EG-SG).length; LC = (WG-EG).length
with pris(epG):
    for o in (-4.4, 4.4): longeron(SG+uG*5, EG, axG, 6.2, 5.6, 1.4, o, F_, 2)
    barre('Humerus_G', SG+uG*2, EG, 2.8, 'fonte'); tourillon(EG, axG, 5.9, 11.6, F_, n=8)
    for o in (-1.7, 1.7): ressort(SG+uG*8.6-nB*4.6+axG*o, EG-uG*7.8-nB*4.6+axG*o, 1.35, .3, 6, 'acier'); barre('Tirant_rappel', SG+uG*7-nB*4.6+axG*o, EG-uG*6.-nB*4.6+axG*o, .5, 'acier_poli', n=6)      # rappel du bras à chaînes, tendu à l'arrière
    for t in (8.4, (EG-SG).length-7.4): boite('Traverse_rappel', (0,0,0), (9.2,3.,1.6), 'fonte', .3, base3(SG+uG*t-nB*4.4, axG, uG))
    HV = gaine(SG+uG*8.5, EG-uG*4.6, UX, [(0,7.3,8.2,8.2,0), (.4,7.8,9,8.8,0), (1,6.6,7.4,7.2,0)], 100, 56, 3.); lv = LB-13.1
    HV.tole('Brassard_G', mn(HV.z-.2, lv-.2-HV.z, 17-np.abs(HV.s+5.5)), F_, base=.1, graine=31, **KG)
    for zz in (1.4, lv-1.4): HV.tole('Frette_G', mn(1.1-np.abs(HV.z-zz), 17.5-np.abs(HV.s+5.5)), 'fonte', base=.55, ep=.5, r=.2, riv=(1.1, 2.4, .3), bosse=.1, rmat='bronze' if zz < 5 else F_)
CG = SG+axG*10.2                                                         # roue de 48 dents, clavetée sur l'axe d'épaule, son cliquet et son pignon de 12
with pris(epG):
    barre('Axe_epaule_G', SG, SG+axG*12., 1.7, 'acier_poli'); r48 = 1.27/2/math.sin(math.pi/48); L48 = [((r48+rr)*math.cos(2*np.pi*(i+da)/48), (r48+rr)*math.sin(2*np.pi*(i+da)/48)) for i in range(48) for da, rr in ((-.5,-.32), (-.2,-.1), (-.12,.4), (.12,.4), (.2,-.1))]
    w = [[(8.2*math.cos(a), 8.2*math.sin(a)) for a in np.linspace(b+.09, b+1.047-.09, 6)]+[(3.1*math.cos(a), 3.1*math.sin(a)) for a in np.linspace(b+1.047-.24, b+.24, 3)] for b in np.arange(6)*math.pi/3]
    FG = repere(CG, axG, .3); plaque('Roue_48', [L48]+w, .8, FG, 'fonte', .08); tour('Moyeu_48', arrondir([(0,-1.4), (3.,-1.4), (3.,.9), (2.4,1.3), (1.9,1.4), (1.9,2.1), (0,2.2)], .2), FG, 'fonte'); couronne_vis(FG, 2.5, 6, .27, 1.); graisseur(CG+axG*2., axG, .55)
    plaque('Rochet', [[((5.2+rr)*math.cos(2*np.pi*(i+da)/24), (5.2+rr)*math.sin(2*np.pi*(i+da)/24)) for i in range(24) for da, rr in ((0,0), (.85,.55), (.95,0))], cercle(0, 0, 2.6)], .5, FG@Matrix.Translation((0,0,.6)), 'bronze', .05)
    _, r12 = pignon_chaine(SG+axG*8., axG, 14, 1.27, .6, 'fonte'); _, r36 = pignon_chaine(EG+axG*7.6, axG, 34, 1.27, .6, 'fonte')
    a_, b_ = SG+axG*8., EG+axG*7.6; ux = (b_-a_).normalized(); ny = axG.cross(ux); sn = (r36-r12)/(b_-a_).length; al = math.asin(sn)
    pts = [a_+ny*r12*math.cos(t)-ux*r12*math.sin(t) for t in np.linspace(al, math.pi-al, 5)]; pts = [a_+(ny*math.cos(t)-ux*math.sin(t))*r12 for t in np.linspace(0, math.pi, 6)]+[b_+(-ny*math.cos(t)+ux*math.sin(t))*r36 for t in np.linspace(-al, math.pi+al, 10)]; chaine(pts, mat='fonte')
with pris(clG):
    DP = V3((CG.x-.0,13.4,124.5)); DP = CG+axG*0+axG.cross(UY).cross(axG)*0+(V3((0,1,0))-axG*axG.y).normalized()*14.5+(V3((0,0,-1))+axG*axG.z).normalized()*11.; _, rp = pignon_chaine(DP, axG, 12, 1.27, .6, 'fonte')
    ux = (DP-CG).normalized(); ny = axG.cross(ux); al = math.asin((r48-rp)/(DP-CG).length); chaine([CG+(ny*math.cos(t)-ux*math.sin(t))*r48 for t in np.linspace(-al, math.pi+al, 12)]+[DP+(-ny*math.cos(t)+ux*math.sin(t))*rp for t in np.linspace(al, math.pi-al, 5)], mat='fonte')
    barre('Arbre_carre', DP+axG*1.4, DP-axG*21, 1.1, 'acier', n=4); plaque('Palier_arbre', [capsule(9, 2.4, 3.2), cercle(0, 0, 1.2)], 1.4, base3(DP-axG*3., V3((-.2,-.9,.55)), axG), 'fonte', .15); barre('Console_arbre', DP-axG*3.2+V3((-.4,-4,2)), V3((25,9,130)), 1.5, 'fonte')
    pc = CG+V3((0,-1.6,11.2)); plaque('Cliquet', [[(-4.6,-.7), (4.4,-.5), (4.9,-1.7), (3.6,-1.5), (-4.6,.8)]], .5, base3(CG+axG*.6+V3((0,-1.4,6.1)), V3((0,1,-.12)), axG), 'acier_poli', .06); barre('Axe_cliquet', CG+axG*1.2+V3((0,-5.4,6.4)), CG-axG*9+V3((0,-5.4,6.4)), .55, 'acier_poli')
with pris(coG):
    GA = gaine(EG+fG*2.6, WG-fG*.6, axG, [(0,6.6,6.4,6.6,0), (.2,8.2,7.9,8.2,0), (.42,8.5,8.2,8.5,0), (.8,6.9,6.8,6.9,0), (1,6.2,6.2,6.2,0)], 120, 74, 2.2); la = LC-3.2; sg = 1 if V3(np.array(base3(EG, axG, fG))[:3,1]).dot(nG_) > 0 else -1
    fe = np.where(GA.y*sg > 0, rect(GA.x, GA.z, .8, la*.70, 3., la*.17, .5), -9)
    for i, (a, b) in enumerate(((.1, la*.34), (la*.31, la*.56), (la*.53, la*.9))): GA.tole('Virole_bras', mn(GA.z-a, b-GA.z, -fe), F_, base=.12+.32*(i % 2), graine=40+i, **{**KG, 'bosse': .26})
    GA.tole('Nez_bras', mn(GA.z-la*.87, la-.1-GA.z), 'fonte', base=.5, ep=.6, r=.25, riv=(.9, 2.2, .3)); GA.tole('Cadre_vis', mn(fe+1., .15-fe), 'acier', base=.5, ep=.4, r=.2, riv=(.5, 2., .17), rmat='bronze')
    for o in (-1, 1): GA.tole('Bandage', mn(1.-np.abs(np.arctan2(GA.x, GA.y)*7.5-o*13), GA.z-2, la*.88-GA.z), 'tole_rouillee' if o > 0 else 'fonte', base=.62, ep=.4, r=.2, riv=(1., 2.6, .3), bosse=.05)
    for q_, r_ in ((EG+fG*3.6, 7.), (WG-fG*2.3, 6.45)): plaque('Cloison_bras', [cercle(0, 0, r_)], .7, base3(q_, axG, fG), 'fonte', .1)
    # poignet : vis sans fin et roue de bronze de 30 dents module 2 (AUT-BRAS-GAUCHE-07)
    c = EG+fG*(2.6+la*.72)+axG*.8; plaque('Roue_vis_30', meca._developpante(.2, 30, trou=.8), 2., repere(c+nG_*3.2, axG), 'bronze', .05); barre('Axe_roue_vis', c+nG_*3.2-axG*3.4, c+nG_*3.2+axG*3.4, .7, 'acier_poli'); v0 = c+nG_*7.2; hx = [v0+fG*(t*.1-2.6)+axG*(.85*math.cos(t))+nG_*(.85*math.sin(t)) for t in np.linspace(0, 52, 110)]; barre('Vis_sans_fin', v0-fG*3.6, v0+fG*3.6, .8, 'acier'); tuyau('Filet', hx, .17, 'acier_poli', lisse=False, n=4)
    for o in (-1, 1): boite('Palier_vis', (0,0,0), (6.2,1.1,3.), 'fonte', .2, base3(v0+fG*o*3.1-nG_*.3, axG, nG_)); boite('Flasque_vis', (0,0,0), (.7,7.6,7.4), 'fonte', .15, base3(c+nG_*3.+axG*o*2.95, axG, nG_))
    boite('Fond_vis', (0,0,0), (6.6,la*.36,.5), 'fonte', .1, base3(c-nG_*.4, axG, nG_)); plaque_id(EG+fG*(la*.46)+nG_*8.75, nG_, [('III-6158', 1.)], 6., 1.7, F_, haut=-fG); tourillon(WG, axG, 4.6, 9.6, F_, n=6)
    ressort(EG+fG*2-nG_*7.2-axG*2, WG-fG*7-nG_*7.4-axG*2, 1.25, .26, 10, 'acier'); barre('Guide_ressort_bras', EG+fG*1.4-nG_*7.2-axG*2, WG-fG*5-nG_*7.2-axG*2, .6, 'acier_poli')
# pince à trois mors, genouillère à coulisseau
hG = V3((-.02,-.46,-.89)).normalized(); gG = (axG-hG*axG.dot(hG)).normalized(); MP = base3(WG, gG, hG); morsG = []
with pris(poG):
    tour('Tete_pince', arrondir([(0,1.), (4.2,1.), (4.6,1.6), (4.6,2.6), (5.5,3.), (5.5,6.), (4.8,7), (3.,7.4), (0,7.4)], .25), MP, F_); couronne_vis(MP, 4.7, 8, .34, 6.8); tour('Bague_pince', [(5.5,3.7), (5.75,3.8), (5.75,5.2), (5.5,5.3)], MP, 'bronze')
    for k in range(3):
        a = k*2*np.pi/3+.52; e = MP.to_3x3()@V3((math.cos(a), math.sin(a), 0)); t = hG.cross(e)
        for o in (-1, 1): plaque('Chape_mors', [capsule(3.2, 1.5, 1.3)], .6, base3(WG+hG*6.4+e*4.4+t*o*1.35, hG*.75+e*.55, t), 'fonte', .08)
couG = pivot('coulisseau', WG+hG*7.4, poG, hG)
with pris(couG): barre('Coulisseau', WG+hG*5, WG+hG*10.6, 1.05, 'acier_poli'); tour('Tete_coulisseau', arrondir([(0,9.6), (1.7,9.6), (1.9,10), (1.9,11), (1.4,11.4), (0,11.4)], .1), MP, 'acier')
for k in range(3):
    a = k*2*np.pi/3+.52; e = MP.to_3x3()@V3((math.cos(a), math.sin(a), 0)); t = hG.cross(e); p0 = WG+hG*8.9+e*6.2; p1 = p0+hG*4.4+e*2.6; p2 = p1+hG*7.6-e*4.6; pv = pivot(f'mors_{k+1}', p0, poG, t); morsG.append(pv)
    with pris(pv):
        for o in (-1, 1): plaque('Mors', [capsule((p1-p0).length, 1.6, 1.5)], .7, base3(p0+t*o*.62, p1-p0, t), F_, .1); vis(p1+t*o*1., t*o, .36)
        tour('Axe_mors', arrondir([(0,-2.1), (.75,-2.1), (.9,-1.8), (.9,1.8), (.75,2.1), (0,2.1)], .06), repere(p0, t), 'acier_poli', 12); X = (p2-p1).normalized(); Y = t.cross(X); sy = 1 if Y.dot(e) > 0 else -1
        ct = [(-1.2,1.3), (2.,1.9), (5.2,1.5), (8.4,.1), (8.9,-1.1), (8.,-1.5), (5.,-.4), (2.,-.6), (-1.2,-1.3)]; ct = [(u_, v_*sy) for u_, v_ in ct]; plaque('Bec', [ct if sy < 0 else ct], 2.3, base3(p1, p2-p1, t), 'acier' if k == 1 else 'fonte', .22)
        for j in range(3): boite('Cran', (0,0,0), (.5,.5,2.1), 'acier', .1, base3(p1+X*(4.4+j*1.3)+Y*sy*(-.5,-.72,-1.15)[j], X, t))
    bielle(WG+hG*10.4+e*1.5, p0+(p1-p0)*.62-e*.4, t, .75, .7, .8, 'acier', pivots=(couG, pv))
PRG = WG+hG*16.8

# ================= JAMBES =================
def jambe(s, H, K, A, cu, ti, pi_):
    d = s < 0; m, m2 = (L_, 'laiton_mat') if d else (F_, 'fonte'); K1 = KD if d else KG; a = UX; tv = V3(K)-V3(H); LT = tv.length; tu = tv/LT; sv = V3(A)-V3(K); LS = sv.length; su = sv/LS; g = 1. if d else 1.16; o_ = UX*s
    with pris(cu):
        for o in (-4.1*g, 4.1*g): longeron(H, K, a, 6.2*g, 5.3*g, 1.2*g, o, m, 3).data.bevel_depth = 0
        tourillon(K, a, 5.6*g, 12.4*g, m2, n=10 if d else 8); barre('Femur', H, K, 2.2*g, 'acier' if d else 'fonte')
        C = gaine(H+tu*6.5, K-tu*4., UX, [(0,8.6*g,9.*g,8.4*g,0), (.3,8.8*g,9.4*g,8.8*g,.2), (.7,7.6*g,8.2*g,7.6*g,.1), (1,6.6*g,7.2*g,6.6*g,0)], 120, 64, 2.4 if d else 2.9); l = LT-10.5; h = mn(C.z-.2-mx(0, np.abs(C.s)-6)*(.12), l-.2-C.z); q = C.s*s     # q > 0 : vers l'extérieur
        if d:
            C.tole('Cuissot_D', mn(h, 13.8*g-np.abs(q-3.2)), L_, base=.1, **K1); C.tole('Cuissot_bas_D', mn(C.z-l+7, l+.4-C.z, 12.6-np.abs(q-3.2)), 'laiton_mat', base=.42, **K1); C.tole('Arriere_cuisse_D', mn(C.z-2.5, 14-C.z, 6.2-np.abs(np.abs(C.s)-24)), 'laiton_mat', base=.1, **K1)
            for zz in (4, 7.4, 10.8): C.tole('Fente_ouie', mn(rect(q, C.z, 11.4, zz+4, 3.6, .75, .6)), 'acier', base=.4, ep=.25, r=.14, riv=None)
        else:
            for i, (z0, z1) in enumerate(((.2, 11.5), (10.4, 20.4), (19.4, l))): C.tole('Cuissot_G', mn(C.z-z0, z1-C.z, 16.5-np.abs(q-3.8)), F_, base=.12+.34*(i % 2), graine=60+i, **{**K1, 'bosse': .24})
            C.tole('Bande_G', mn(1.3-np.abs(q-3.8), C.z-.5, l-.5-C.z), 'tole_rouillee', base=.75, ep=.4, r=.2, riv=(1.3, 2.4, .32), bosse=.05)
        for t in (.36, .74): n = (V3((s*.8,-.6,0))).normalized(); p, n = C.sur(H+tu*(LT*t), n); graisseur(p+n*.35, n, .42)
        if d:                                                          # genou : pignon de l'arbre de remontage, en prise avec la roue du tibia
            MK = base3(K+o_*7.3, UY, o_); m1, ph = engrener(MK, .2, 36, 14, math.pi/2 if (MK.to_3x3()@UY).z > 0 else -math.pi/2); pg = pivot('pignon_genou', m1.translation, cu, o_)
            with pris(pg): roue('Pignon_genou', .2, 14, 1.1, m1@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.35)
            barre('Arbre_remontage', m1.translation-o_*1.4, m1.translation+o_*1., .4, 'acier_poli'); boite('Boite_renvoi', m1.translation-o_*1.7+UZ*.5, (1.6,3.2,4.4), 'fonte', .25); barre('Arbre_cuisse', m1.translation-o_*1.6+UZ*2, H+tu*12+o_*8.7, .5, 'acier_poli')
        else:
            pa, pb = H+V3((o_.x*9.6,-1.,-12)), K+V3((o_.x*9.,-1.,7.5)); ressort(pa, pb, 1.9, .42, 9, 'acier'); barre('Guide_ressort', pa+UZ*1.4, pb-UZ*1.4, 1., 'acier_poli')
            for q_ in (pa, pb): boite('Butee_ressort', q_-o_*1.2, (6,4.6,1.4), 'fonte', .3)
    verin(H+V3((o_.x*1.2,10.4*g if d else 11.,3.2)), K+V3((0,8.*g,9.5)), 4.4 if d else 5., 1.9, .4, 'laiton_mat' if d else 'fonte', pivots=(rac, cu))
    with pris(rac): boite('Oreille_verin', H+V3((o_.x*1.2,8.6,4)), (3.4,5,4.6), 'fonte' if not d else 'acier', .4)
    with pris(ti):
        for o in (-3.6*g, 3.6*g): longeron(K, A, a, 5.4*g, 3.8*g, 1.1*g, o, m, 3).data.bevel_depth = 0
        if d: roue('Roue_genou', .2, 36, .9, MK, 'laiton', trou=.8, bras=5); barre('Axe_roue_genou', K+o_*5.6, K+o_*8.3, .8, 'acier_poli')
        else: tour('Capot_genou', arrondir([(5.4,-.8), (5.4,.5), (4.2,1.4), (2.2,1.8), (0,1.9)], .25), repere(K+o_*7.4, o_), 'fonte'); couronne_vis(repere(K+o_*7.4, o_), 4.4, 6, .36, 1.1); bielle(K+o_*8.8+V3((0,3.6,-1)), A+o_*6.6+V3((0,3.2,4)), a, 1.7, 1.5, 1.4, 'acier')
        gn = V3((0,-1,.12)).normalized(); GF = repere(K+gn*4.6*g, gn, 0); r = 5.6*g                  # genouillère
        tour('Genouillere', [(r*x_, z_*g) for x_, z_ in ((1.02,-1.2), (1.06,-.5), (1.,.4), (.86,1.5), (.62,2.5), (.32,3.1), (0,3.3))], GF@Matrix.Diagonal((1.,1.16,1.,1.)), m); tour('Jonc_genou', arrondir([(r*1.02,-1.4), (r*1.13,-1.1), (r*1.13,-.3), (r*1.02,.1)], .12), GF@Matrix.Diagonal((1.,1.16,1.,1.)), 'bronze' if d else 'fonte')
        for t in range(6): an = t*math.pi/3+.52; vis(GF@V3((r*.8*math.cos(an), r*.92*math.sin(an), 1.75*g)), gn+GF.to_3x3()@V3((math.cos(an), math.sin(an), 0))*.6, .3 if d else .4, tete='fendue' if d else 'carree')
        T_ = gaine(K+su*6.4, A-su*3.2, UX, [(0,6.4*g,6.6*g,6.8*g,0), (.25,7.3*g,7.2*g,8.2*g,0), (.6,6.3*g,6.6*g,6.6*g,0), (1,5.*g,5.6*g,5.2*g,0)], 120, 64, 2.3 if d else 2.8); l = LS-9.6; q = T_.s*s
        if d:
            T_.tole('Greve_D', mn(T_.z-.2, l-.2-T_.z, 11.8-np.abs(q-1.2)-T_.z*.06), L_, base=.1, **K1); T_.tole('Arete_greve', mn(1.05-np.abs(T_.s), T_.z-1, l-1-T_.z), 'laiton_mat', base=.4, ep=.5, r=.4, riv=None); T_.tole('Mollet_D', mn(T_.z-1.2, 16-T_.z, 7.8-np.abs(np.abs(T_.s)-20.5)), 'laiton_mat', base=.1, **K1); T_.tole('Jarretiere_D', mn(1.1-np.abs(T_.z-17.6), 21-np.abs(T_.s)), 'cuivre', base=.4, ep=.3, r=.16, riv=(1.1, 3., .22))
        else:
            for i, (z0, z1) in enumerate(((.2, 9.6), (8.6, 18.6), (17.6, l))): T_.tole('Greve_G', mn(T_.z-z0, z1-T_.z, 19.5-np.abs(q-1.)), F_, base=.12+.34*(i % 2), graine=70+i, **{**K1, 'bosse': .24})
            for o in (-6.4, 0, 6.4): T_.tole('Nervure_greve', mn(.8-np.abs(q-o), T_.z-1.2, l-1.6-T_.z), 'fonte', base=.7, ep=.75, r=.25, riv=(.8, 5.2, .3) if o == 0 else None, bosse=.05)
        p, n = T_.sur(K+su*(12 if d else 11)+V3((s*2.4,-40,0)), UY); plaque_id(p+n*(.4 if d else .62), n, [('VII-0417-JD', .62)] if d else [('III', 1.3)], 5.4 if d else 3.6, 1.2 if d else 1.8, m2)
        if d: flexible([K+V3((s*3.8,4.,2.4)), K+V3((s*5.4,10.4,-3)), K+V3((s*5,9.8,-14)), A+V3((s*3.8,3.,3))], .5, F_)
    verin(K+V3((0,6.6*g,-9)), A+V3((0,7.2*g,-1.2)), 3.8 if d else 4.6, 1.7, .4, 'acier' if d else 'fonte', prises=False, pivots=(ti, pi_))
    with pris(pi_):
        tourillon(A, a, 4.4*g, 11*g, m2, n=6); x0 = A.x; Y0 = A.y; hw, lav, lar = (5.7, 20, 8.4) if d else (7.1, 22, 9.6)
        sole = [(-hw*.80,-lav*.86), (-hw*.45,-lav), (hw*.45,-lav), (hw*.80,-lav*.86), (hw,-lav*.35), (hw*.86,lar*.7), (hw*.55,lar), (-hw*.55,lar), (-hw*.86,lar*.7), (-hw,-lav*.35)]; F = Matrix.Translation((x0, Y0, 0))
        plaque('Semelle', [sole], 1.6*g, F@Matrix.Translation((0,0,2.3)), m2, .3); plaque('Fer_sabot', [[(p_[0]*1.05, p_[1]*1.03) for p_ in sole], [(p_[0]*.7, p_[1]*.76) for p_ in sole]], .9, F@Matrix.Translation((0,0,1.25)), 'acier', .15)
        cr = [(-.62,-.72), (.62,-.72), (-.78,-.2), (.78,-.2), (-.6,.45), (.6,.45)]+([] if d else [(0,-.86), (0,.7)])
        for u_, v_ in cr: tour('Crampon', arrondir([(0,0), (.75,0), (1.15,1.1), (0,1.1)], .1), F@Matrix.Translation((u_*hw, v_*(lav if v_ < 0 else lar), 0)), 'acier', 6 if d else 4)
        S_ = gaine((x0, Y0+lar*.98, 2.6), (x0, Y0-lav*.97, 2.6), UX, [(0,hw*.52,5.2*g,.4,0), (.16,hw*.86,7.*g,.4,0), (.36,hw*.95,7.4*g,.4,0), (.55,hw*1.0,6.4*g,.4,0), (.8,hw*.94,4.8*g,.4,0), (.94,hw*.66,3.6*g,.4,0), (1,hw*.3,2.*g,.3,0)], 96, 60, 2.3 if d else 2.6); l = (lav+lar)*.97; hh = S_.y-.1
        S_.tole('Bout_ferre', mn(S_.z-l*.68, hh), m, base=.12, **K1); S_.tole('Talonniere', mn(l*.30-S_.z, hh, 5.6*g-S_.y+S_.z*.0), m, base=.12, **K1); S_.tole('Flanc_sabot', mn(S_.z-l*.27, l*.71-S_.z, hh, 3.3*g-S_.y), m2, base=.02, **K1); S_.tole('Jonc_bout', mn(S_.z-l*.665, l*.735-S_.z, hh), 'bronze' if d else 'fonte', base=.5, ep=.4, r=.2, riv=None if d else (.9, 2.2, .3))
        n_ = 4 if d else 0
        for k in range(n_): plaque('Lame_ressort', [[(-lav*.80,0), (-lav*.80,.55), (-lav*.4,2.4), (-2,6.4), (2.2,7.2), (2.2,6.4), (-1.6,5.6), (-lav*.4,1.7)]], 1.9, Matrix.Translation((x0-3.3+k*2.2, Y0, 3.4))@Matrix((UY, UZ, UX)).transposed().to_4x4(), 'acier_poli' if k % 2 else 'acier', .1)
        if d: boite('Bride_lames', (x0, Y0-lav*.42, 6.2), (10.4,2.2,.9), m2, .2, None); [vis((x0+k*4.2, Y0-lav*.42, 6.62), UZ, .4) for k in (-1, 1)]
        else:
            for k in (-1, 1): ressort((x0+k*3.4, Y0-7.8, 3), (x0+k*3.4, Y0-5.2, 11.4), 1.7, .4, 5, 'acier'); barre('Guide_cheville', (x0+k*3.4, Y0-8, 2.6), (x0+k*3.4, Y0-5, 12.4), .8, 'acier_poli')
            boite('Traverse_cheville', (x0, Y0-4.2, 12.6), (11,4.4,1.8), 'fonte', .3); boite('Cou_de_pied', (x0, Y0-13.2, 5.), (9.4,5.6,3.6), 'fonte', .6)
        for o in (-1, 1): plaque('Etrier_cheville', [[(-5.4,-9.6), (4.4,-9.6), (3.4*g,0), (2.4*g,2.6*g), (-2.4*g,2.6*g), (-3.4*g,0)]], 1.1*g, Matrix.Translation((A.x+o*4.6*g, A.y, A.z))@Matrix((UY, UZ, UX)).transposed().to_4x4(), m, .15)
    return pg if d else None
pgD = jambe(-1, HD, KD_, AD, cuD, tiD, piD); jambe(1, HG, KG_, AG, cuG, tiG, piG)

# ================= EQUIPEMENT DE CEINTURE =================
tassD, tassG = pivot('tassette_D', (-12.5,-13.5,97), rac), pivot('tassette_G', (13,-13.8,97), rac); tabl = pivot('tablier', (0,-14.6,97.4), rac)
for piv, s, m, k in ((tassD, -1, L_, KD), (tassG, 1, F_, KG)):
    with pris(piv):
        Q = gaine((s*13.2,.4,98), (s*13.6,.2,78), UX, [(0,10.4,14.6,12,0), (.5,11.2,15.2,12,0), (1,11.6,14.8,12,0)], 110, 50, 2.5); q = Q.s*s
        for i, (z0, z1, w) in enumerate(((.4,8.6,10.5), (7.4,14.4,9.4), (13.2,19.6,7.6))): Q.tole('Tassette', rect(q, Q.z, 6.4, (z0+z1)/2, w, (z1-z0)/2, 3.4), m if i != 1 or s > 0 else 'laiton_mat', base=.75-.3*i, graine=90+i, **k)
        for o in (0, 11): p, n = Q.sur((s*(13+o*.72), -60, 97.4), UY); barre('Patte_tassette', p-n*1.6, p+n*1.35, .55, 'acier'); vis(p+n*1.3, n, .4)
with pris(tabl):                                                        # tablier de mailles contre les escarbilles, lesté de plomb
    U = np.linspace(-1, 1, 15); W_ = np.linspace(0, 1, 12); VV = [(u*(5.6+1.1*w), -15.3-.7*math.cos(u*7.5)*w-1.2*(1-u*u)-.6*w, 97.6-25*w+.8*u*u*w) for u in U for w in W_]; FF = [(i*12+j, i*12+j+1, i*12+j+13, i*12+j+12) for i in range(14) for j in range(11)]
    maillage('Tablier', VV+[(a, b+.35, c) for a, b, c in VV], FF+[tuple(168+0*t+12*15-168+k if 0 else k+180 for k in f[::-1]) for f in FF], 'mailles', [(a*.01, c*.01) for a, b, c in VV]*2, lisse=80.)
    for i in range(6): u = -.86+i*.344; boite('Plomb', (u*6.7,-16.6-.7*math.cos(u*7.5)-1.2*(1-u*u)+.75,72.2+.6*u*u), (1.9,.9,2.4), 'fonte', .2)
    for a in (-3.6, 3.6): barre('Patte_tablier', (a,-12.2,97.7), (a,-15.8,97.7), .6, 'acier')
    boite('Barrette_tablier', (0,-16.,97.6), (12,1.4,1.6), 'laiton_mat', .25); [vis((a,-16.6,97.6), -UY, .3) for a in (-4.6, 0, 4.6)]
liv = pivot('livret', (19.6,-11.6,97.6), rac)
with pris(rac): tour('Anneau_livret', [(.7,-.2), (1.1,-.2), (1.1,.2), (.7,.2), (.7,-.2)], repere((19.6,-11.9,97.6), V3((.8,-.4,0))), 'acier', 12)
with pris(liv):                                                         # livret de dette : vingt feuilles de cuivre de 80 x 120, poinçonnées
    n = V3((.72,-.7,0)).normalized(); F = base3((20.8,-12.9,84.4), UZ.cross(n), n); chaine([(19.7,-12.1,97.2), (20.2,-12.6,94.6), (20.8,-12.9,91.4)], .8, .5, False)
    for i in range(7): plaque('Feuille', [rectangle(8, 12, .5)], .13, F@Matrix.Translation(((i*37 % 5-2)*.06, ((i*23) % 5-2)*.05-.2, -.85+i*.21))@Matrix.Rotation((i*53 % 7-3)*.008, 4, 'Z'), 'cuivre', .02)
    for zz, w in ((-1.15, 8.6), (.72, 8.6)): plaque('Couverture', [rectangle(w, 12.6, .6)], .22, F@Matrix.Translation((0,-.2,zz)), 'laiton_mat', .05)
    for yy in (-3.6, 0, 3.4): tour('Anneau_reliure', [(1.05,-.18), (1.35,-.18), (1.35,.18), (1.05,.18), (1.05,-.18)], F@Matrix.Translation((-4.2,yy,-.2))@Matrix.Rotation(math.pi/2, 4, 'X'), 'acier', 12)
    texte('LIVRET', F@Matrix.Translation((.3,3.6,.86)), 1.3); texte('0417', F@Matrix.Translation((.3,1.4,.86)), 1.7); texte('12 520 th', F@Matrix.Translation((.3,-1.6,.86)), 1.1, 'encre_rouge')
    for i in range(3): texte('| | | | | | | |', F@Matrix.Translation((.3,-3.2-i*1.,.86)), .7)
bur = pivot('burette', (-20.6,-9.8,97.6), rac)
with pris(bur):                                                         # burette de la relève et clé carrée de 9 mm (K-E14)
    c = V3((-21.8,-11.2,88.6)); tour('Burette', arrondir([(0,-4.6), (2.9,-4.6), (3.2,-4), (3.2,1.4), (2.6,3), (1.2,4.2), (.9,5), (0,5)], .3), Matrix.Translation(c), 'cuivre'); tuyau('Bec_burette', [c+V3((0,0,4.6)), c+V3((-.8,-.6,7)), c+V3((-3,-1.6,8.6)), c+V3((-4.6,-2.4,8.4))], .42, 'laiton', rayons=[1.3,1.,.7,.5]); tuyau('Anse_burette', [c+V3((1.6,1.,3.6)), c+V3((2.8,1.6,6.2)), c+V3((1.6,1.6,8.8)), c+V3((0,.4,5))], .24, 'laiton', n=6); tour('Cercle_burette', [(3.2,-.3), (3.4,-.2), (3.4,.2), (3.2,.3)], Matrix.Translation(c+UZ*-2.6), 'laiton')
with pris(rac):
    boite('Crochet_burette', (-20.4,-9.9,97.4), (2.6,3,2.4), 'laiton_mat', .3); cl = V3((-22.4,-2.2,95)); barre('Cle_remontage', cl, cl-UZ*8, .5, 'acier_poli', n=4); barre('Traverse_cle', cl+V3((0,-2.6,.3)), cl+V3((0,2.6,.3)), .42, 'acier_poli'); boite('Porte_cle', cl+V3((.8,0,-2)), (2.6,2.2,1.6), 'laiton_mat', .2)

# ================= COU =================
with pris(tr_): tour('Socle_cou', arrondir([(7.6,-1), (7.6,.6), (6.6,1.2), (0,1.2)], .2), Matrix.Translation((0,.6,149.2)), 'fonte')
with pris(cou):
    for k in range(4): tour('Bague_cou', arrondir([(0,-1.05), (5.2,-1.), (6.5,-.6), (6.5,.5), (5.2,1.), (0,1.05)], .2), repere((0,1.1-k*.75,150.6+k*1.8), V3((0,-.3,1))), 'fonte' if k % 2 else 'acier')
    for a, r, m, y1 in ((-142,.62,'cuivre',7.4), (-118,.42,F_,7.6), (-94,.5,L_,7.8), (-70,.36,'acier',7.6), (-46,.66,'bronze',7.2), (142,.6,'cuivre',7.4), (112,.46,F_,7.8), (84,.36,'acier',7.6), (56,.56,L_,7.4)):   # neuf conduites, voir tuyauterie-du-cou.md
        a = math.radians(a); d = V3((math.sin(a), -math.cos(a), 0)); p = [V3((0,.4,149.9))+d*8.2, V3((0,-.2,153))+d*(8.8+r), V3((0,-1.4,157.4))+d*(y1-.4)]; (flexible if m == F_ else conduite)(p, r, m)

# ================= TETE =================
def crane(u, v):
    a = 2*np.pi*u; t = np.pi*(v*.998+.001); zz = -np.cos(t); s = np.maximum(np.sin(t), 0)**.66; z = zz*13.1
    rx = ip(z, [-13,-9,-5,0,5,13], [6.4,8.6,9.8,10.1,10.3,10.2]); yf = ip(z, [-13,-6,-2,2.5,6,13], [10.6,11.2,11.4,11.5,11.8,10.2]); yb = ip(z, [-13,-6,0,6,13], [7.5,9.6,12,12.8,11.8]); c, s2 = np.cos(a), np.sin(a); Y = np.sign(s2)*np.abs(s2)**(2/2.5); av = s2 < 0
    P = np.stack([rx*s*np.sign(c)*np.abs(c)**(2/2.5), np.where(av, yf, yb)*s*Y, z], 1); x, y = P[:,0], P[:,1]; g = lambda cx, cz, r: np.exp(-((np.abs(x)-cx)**2+(z-cz)**2)/r**2)*(y < 0)
    P[:,1] += 1.7*g(4.9, 1.5, 3.3)-1.1*np.exp(-((z-5.2)/1.5)**2)*(y < 0)*np.exp(-(x/9.5)**4)-.7*g(5.6, -3.6, 2.6)-.8*np.exp(-(x/1.9)**2-((z+1)/4.5)**2)*(y < 0); P[:,0] *= 1+.05*(x > 0)
    return P+np.array(CT)
P, N, T = surface(crane, 470, 330, 2); x, y, z = (P-np.array(CT)).T; Cr = Coque(P, N, T, x, y, z, x); S = ip(z, [-14,-6,0,6,14], [-.3,-.3,.3,.3,.9])-x
OD, OG = (-4.75, 1.5), (4.95, 1.45); hub = np.where(x < -3, np.hypot(y-1.4, z-.9)-5.35, 9.); oeD = np.where(y < -3, np.hypot(x-OD[0], z-OD[1])-3.15, 9.); oeG = np.where(y < -3, np.hypot(x-OG[0], z-OG[1])-2.95, 9.); tym = np.where(x > 3, np.hypot(y-1.6, z+.2)-3.6, 9.); hd = lambda a, b: mn(z-a, b-z)
ft = lambda cx, cz, d=-1: Cr.sur((CT.x+cx, CT.y+60*d, CT.z+cz), UY*-d)
with pris(tete):
    k = dict(garde=(450, .21), ep=.2, r=.13, bosse=.045, riv=(.38, 1.45, .12)); kg = dict(garde=(450, .25), ep=.34, r=.25, bosse=.15, riv=(.5, 1.4, .22), rmat=F_); D, G = S+.4, .4-S
    Cr.tole('Joue_D', mn(D, hd(-6.2, 5.2), 2.-y, hub, oeD), L_, base=.08, graine=6, **k); Cr.tole('Front_D', mn(D, hd(4.5, 14), 1.6-y, hub), L_, base=.26, graine=3, **k); Cr.tole('Parietale_D', mn(D, hd(3.8, 14), y-1., hub), 'laiton_mat', base=.12, graine=4, **k); Cr.tole('Nuque_D', mn(D, hd(-9.5, 4.5), y-1.4, hub), L_, base=.3, graine=9, **k)
    for i, (a, b) in enumerate(((-9.5,-2.6), (-3.3,5.6), (4.9,9.9), (9.2,14))): Cr.tole('Coque_G', mn(G, hd(a, b), oeG, tym, np.where((y < -4) & (z < -6.2), -9, 9)), F_, base=.1+.26*(i % 2), graine=30+i, **kg)
    for q, m in ((S, L_), (-S, F_)): Cr.tole('Couture_tete', mn(q, .62-q, z+3.4), m, base=.4, ep=.8, r=.16, riv=None, bosse=.02, garde=(450, .14))
    for i, t in enumerate(np.radians(np.linspace(24, 196, 15))):          # boulons de la couture, du nez à la nuque ; trois neufs
        d = V3((0, -math.cos(t), math.sin(t))); h = Cr.sur(CT+V3((.3 if t < .7 else .5,0,1))+d*40, -d)
        if h[0]:
            zl = h[0].z-CT.z; h = (V3((float(ip(zl, [-14,-6,0,6,14], [-.3,-.3,.3,.3,.9])), h[0].y, h[0].z)), h[1])
            for s in (-1, 1): vis(h[0]+h[1]*.75+UX*s*.46, UX*s, .22, 'acier_poli' if i in (3, 4, 9) else 'acier' if s < 0 else F_)
    # visière contre le rayonnement : mince à droite, épaisse à gauche
    for x0, x1, a, b, m in ((-9.2, .15, 1.5, .34, 'laiton_mat'), (.45, 9.9, 2.1, .62, 'fonte')):
        q = [ft(xx, 5.) for xx in np.linspace(x0, x1, 12)]; V = []; 
        for (p, n), t in zip(q, np.linspace(-1, 1, 12)): n = V3((n.x, n.y, 0)).normalized(); w = a*(1-.35*t**4); u_ = UZ*(.55*(1-t*t)); V += [p-n*.4+UZ*(b*.5)+u_, p+n*w+UZ*(b*.3-1.05)+u_, p+n*w*.96-UZ*(b*.6+1.05)+u_, p-n*.4-UZ*(b*.7)+u_]
        maillage('Visiere', V, [f for i in range(11) for f in [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for j in range(4)]]+[(3,2,1,0), (44,45,46,47)], m, lisse=35.)
        for i in range(1, 11, 3): p, n = q[i]; vis(p+V3((n.x, n.y, 0)).normalized()*.35+UZ*(b*.4+.2), UZ+V3((n.x, n.y, 0))*.4, .2 if x0 < 0 else .28, tete='fendue' if x0 < 0 else 'carree')
    # nez-évent (AUT-TETE-GAUC-05) à cheval sur la couture, bouche tournée à gauche
    p, n = ft(.1, -1.2); E1 = tuyau('Nez_event', [p+V3((0,1,.9)), p+V3((0,-1.5,.7)), p+V3((.05,-3.1,-.3)), p+V3((.35,-3.5,-1.9)), p+V3((.75,-3.5,-3.1))], 1.28, 'fonte', rayons=[1.12,1.05,1.,.94,1.08], n=14); tour('Bride_nez', arrondir([(1.2,-.4), (2.05,-.4), (2.05,.35), (1.6,.55), (1.2,.55)], .08), repere(p+V3((0,-.15,.75)), -UY), 'bronze'); [vis(p+V3((s*1.68,-.6,.75)), -UY, .19) for s in (-1, 1)]; [vis(p+V3((0,-.6,.75+s*1.68)), -UY, .19) for s in (-1, 1)]
    e_ = V3((.4,0,-1.2)).normalized(); tour('Levre_nez', arrondir([(1.05,-.5), (1.62,-.4), (1.62,.2), (1.2,.3), (1.02,-.5)], .06), repere(p+V3((.75,-3.5,-3.1)), e_), 'bronze'); tour('Fond_nez', [(1.3,0), (0,0)], repere(p+V3((.74,-3.5,-3.05)), e_), 'trou', 12); NEZ = p+V3((.9,-3.6,-3.5))
    # brosse de ramonage : la moustache (AUT-TETE-GAUC-06)
    p, n = ft(.1, -5.6); mo = p+V3((0,-1.1,.2)); q = [mo+V3((u*5.6, abs(u)**1.6*2.6, -abs(u)**1.5*1.1)) for u in np.linspace(-1, 1, 11)]; balayage('Barrette_brosse', q, [(-.6,-.65), (.6,-.65), (.6,.55), (-.6,.55)], 'laiton_mat'); [vis(mo+V3((s*3., .75, -.25))+V3((s*.2,-.5,0)), V3((s*.3,-1,0)), .24, tete='fendue') for s in (-1, 1)]; barre('Patte_brosse', p+UY*.8, mo, .7, 'fonte')
    def poil(c0, c1, c2, r0, r1, r2, n, a0):
        VV = [c+V3((w*math.cos(a0+j*2*math.pi/n), w*math.sin(a0+j*2*math.pi/n), 0)) for c, w in ((c0, r0), (c1, r1), (c2, r2)) for j in range(n)]
        FF = [(k*n+j, k*n+n+j, k*n+n+(j+1) % n, k*n+(j+1) % n) for k in range(2) for j in range(n)]+[tuple(range(2*n, 3*n))]
        return VV, FF
    for mat, nb, rb, etal in (('fer_noir', 1, .46, 0.), ('fer_noir', 15, .19, .85), ('acier', 2, .12, 1.)):
        VV, FF = [], []
        for i in range(15):
            u = -1+i/7.; uu = abs(u); r_ = mo+V3((u*5.8, uu**1.6*2.6-.5, -uu**1.5*1.1-.4)); L = 2.9*(1+.8*uu**1.6)*(.82 if i == 7 else 1.); d = V3((u*.62, -.36*(1-uu*.5), -1)).normalized(); cb = V3((u*.55, .14, -.22))
            for k in range(nb):
                e = V3(rg.uniform(-.5, .5, 3))*etal; e.z *= .35; Lk = L*(rg.uniform(.92, 1.2) if nb > 1 else 1.)
                v, f = poil(r_+e*.5, r_+e+d*Lk*.55+cb*Lk*.18, r_+e*1.35+d*Lk+cb*Lk*.6, rb, rb*.88, rb*(.62 if nb == 1 else .45), 6 if nb == 1 else 3, rg.uniform(0, 2)); n0 = len(VV); VV += v; FF += [tuple(n0+q for q in g_) for g_ in f]
        maillage('Brosse', VV, FF, mat, lisse=35.)
    # caisse de voix et seize anches, la neuvième en fer
    boite('Caisse_voix', CT+V3((0,-3.6,-6.6)), (11.4,10.6,5.4), 'fonte', .8)
    for i in range(16): boite('Anche', CT+V3((-4.4+i*.587,-9.05,-7.6)), (.4,.34,2.9), F_ if i == 8 else 'laiton', .05)
    boite('Sommier_anches', CT+V3((0,-9.,-6.)), (10.2,.8,.8), 'bronze', .1); tour('Col_tete', arrondir([(0,-13.2), (6.4,-13), (7,-12.2), (7,-9.4), (6.2,-8.6), (0,-8.6)], .3), Matrix.Translation(CT+V3((0,2.6,0))), 'fonte')

# mâchoire : laiton à droite avec les volets de tirage, fer à gauche avec la grille de foyer
Ja = gaine(CT+V3((0,-1.4,-4.6)), CT+V3((0,-2.6,-13.6)), UX, [(0,9.3,10.,6,0), (.35,9.,10.3,6,.1), (.68,7.6,10.1,5,.2), (.9,5.6,8.8,4,.2), (1,3.6,7.,3,.2)], 250, 130, 2.5, 2); x, zz = Ja.x, Ja.z; av = Ja.y > 1
haut = zz-ip(np.abs(x), [0,5.2,7.4,9.6], [2.7,2.5,.5,.2]); f0 = mn(haut, 8.9-zz, Ja.y+3.6); S = -.2-x
fV = np.max([np.where(av, rect(x, zz, -4.1, 4.9+i*1.05, 2.5, .36, .3), -9) for i in range(3)], 0); fF = np.max([np.where(av, rect(Ja.s, zz, 3.3+i*1.45, 5.4-.12*i, .42, 1.75, .35), -9) for i in range(5)], 0)
with pris(mach):
    Ja.tole('Machoire_D', mn(S+.3, f0, -fV), L_, garde=(450, .21), base=.05, graine=12, ep=.24, r=.12, bosse=.04, riv=(.42, 1.3, .12)); Ja.tole('Machoire_G', mn(.3-S, f0, -fF), F_, garde=(450, .21), base=.12, graine=13, ep=.42, r=.16, bosse=.1, riv=(.55, 1.35, .22))
    Ja.tole('Couture_menton', mn(.62-np.abs(S), f0-.05), 'fonte', base=.35, ep=.6, r=.16, riv=None); pr = np.where(av, rect(Ja.s, zz, 6.2, 5.2, 4.1, 2.4, .5), -9); Ja.tole('Cadre_grille', mn(pr, .75-pr), 'fonte', base=.42, ep=.36, r=.15, riv=(.38, 1.9, .16), rmat='acier')
    for c, m, f, b in ((Ja, 'braise', mn(pr-.3), -1.1), (Ja, 'trou', np.where(av, rect(x, zz, -4.1, 5.9, 3., 1.9, .3), -9), -.75)): o = c.tole('Lueur_grille' if m == 'braise' else 'Fond_volets', f, m, base=b, ep=.05, r=.1, riv=None, bosse=0); o['intensite'] = .55
    for i in range(3):
        a_, b_ = [Ja.sur(CT+V3((xx,-40,-4.6-4.9-i*1.05+.1)), UY)[0] for xx in (-6.4, -1.9)]; F = base3((a_+b_)/2+UY*.12, b_-a_, V3((0,-.6,.8))); boite('Volet_tirage', (0,0,0), (4.7,.78,.12), 'bronze', .03, F)
    for s, m in ((-1, 'laiton_mat'), (1, 'fonte')): tour('Charniere_machoire', arrondir([(0,-1.6), (1.9,-1.6), (2.1,-1.3), (2.1,.2), (1.6,.6), (.8,.7), (0,.7)], .12), repere(CT+V3((s*9.4,2,-4.6)), UX*s), m); vis(CT+V3((s*10.1,2,-4.6)), UX*s, .42, tete='fendue' if s < 0 else 'carree'); plaque('Bras_machoire', [capsule(5.6, 1.7, 1.2)], .7, base3(CT+V3((s*9.3,2,-4.6)), V3((-s*.12,-.72,-.62)), UX*s), m, .12)
    p, n = Ja.sur(CT+V3((-.2,-40,-12.6)), UY); tour('Purge_menton', arrondir([(0,-.3), (.7,-.3), (.7,.5), (.4,.6), (.4,1.2), (0,1.2)], .06), repere(p, V3((0,-.6,-1))), 'cuivre', 10); MEN = p

# ---------- œil droit : longue-vue, diaphragme à neuf lames (K-C04)
with pris(tete):
    p, n = ft(*OD); aO = V3((-.10,-1,-.02)).normalized(); LO = repere(p-aO*1.4, aO); tour('Orbite_D', arrondir([(2.75,-.6), (3.35,-.6), (3.35,1.5), (3.85,1.7), (3.85,2.3), (3.45,2.5), (2.75,2.5), (2.75,.4)], .1), LO, 'fonte', 40); couronne_vis(LO, 3.6, 9, .15, 2.35, tete='fendue'); tour('Fond_orbite', [(3.42,-.45), (0,-.45)], LO, 'trou', 24)
oeil = pivot('oeil_D', LO@V3((0,0,2.4)), tete, aO)
with pris(oeil):
    cr = lambda a, k: np.where((k > 1) & (k < 6), .055*np.sign(np.sin(a*24)), 0.)
    tour('Tube_oeil', arrondir([(2.05,.5), (2.82,.5), (2.82,.8), (2.68,.9), (2.68,3.5), (2.45,3.7), (2.05,3.7), (2.05,.5)], .07), LO, 'laiton', 36); tour('Molette', [(2.4,3.4), (2.6,3.4), (2.86,3.5), (2.86,4.3), (2.6,4.4), (2.3,4.4)], LO, 'bronze', 96, cr); tour('Nez_oeil', arrondir([(2.1,4.3), (2.5,4.4), (2.5,5.2), (2.72,5.3), (2.72,5.95), (2.45,6.15), (2.15,6.), (2.05,5.2), (2.05,3.5)], .07), LO, 'laiton', 40)
    o = tour('Feu', [(2.2,3.05), (0,3.05)], LO, 'lampe', 24); o['intensite'] = .5; tuyau('Filament', [LO@V3((.62*math.cos(t)*(.5+.1*t), .62*math.sin(t)*(.5+.1*t), 3.02+.05*t)) for t in np.linspace(0, 6, 16)], .07, 'arc', n=4); tour('Verre_oeil', [(2.12*math.sin(t), 5.2+.55*math.cos(t)) for t in np.linspace(1.57, 0, 6)], LO, 'verre', 32); plaque('Bague_iris', [cercle(0,0,2.15,36), cercle(0,0,1.75,36)], .16, LO@Matrix.Translation((0,0,3.6)), 'acier', .03)
    lames = []
    for i in range(9):
        a = i*2*np.pi/9; pv = pivot(f'lame_iris_{i+1}', LO@V3((1.92*math.cos(a), 1.92*math.sin(a), 3.75+.018*i)), oeil, aO, LO.to_3x3()@V3((math.cos(a), math.sin(a), 0))); lames.append(pv)
        with pris(pv):
            pt = [(2.13*math.cos(a+t), 2.13*math.sin(a+t)) for t in np.linspace(-.12, 1.25, 7)]+[(.8*math.cos(a+1.75-t), .8*math.sin(a+1.75-t)) for t in np.linspace(0, 1.75, 7)]; maillage('Lame_iris', [(u, w, 3.70+.03*i+.16*(math.hypot(u, w)-.8)) for u, w in pt], [tuple(range(14))], ('laiton_mat', 'acier', 'bronze')[i % 3], lisse=10.).matrix_world = LO
# ---------- œil gauche : lentille simple, lueur rouge sombre, volet
with pris(tete):
    p, n = ft(*OG); aG = V3((.12,-1,-.03)).normalized(); LG = repere(p-aG*1.3, aG); tour('Orbite_G', arrondir([(2.3,-.6), (3.2,-.6), (3.2,1.7), (3.95,1.9), (3.95,2.8), (3.3,3.1), (2.5,3.), (2.3,2.2), (2.3,.3)], .13), LG, 'fonte', 36); couronne_vis(LG, 3.62, 4, .3, 2.75, a0=.785); tour('Fond_G', [(2.4,.3), (0,.3)], LG, 'trou', 20); o = tour('Braise_oeil', [(1.25*math.sin(t), .2+.85*math.cos(t)) for t in np.linspace(1.57, 0, 5)], LG, 'signal_rouge', 20); o['intensite'] = .35; barre('Barrette_selenium', LG@V3((-2.4,-.9,1.15)), LG@V3((2.4,-.9,1.15)), .16, 'cuivre', n=6); tour('Lentille_G', [(2.4*math.sin(t), 1.7+.75*math.cos(t)) for t in np.linspace(1.57, 0, 7)], LG, 'verre', 32)
    hv = LG@V3((0,0,2.95)); up = (UZ-aG*aG.z).normalized(); lt = aG.cross(up); 
    for o in (-1, 1): barre('Oreille_volet', hv+up*3.4+lt*o*2.3-aG*.6, hv+up*3.4+lt*o*3., .52, 'fonte')
with pris(tete): [barre('Guide_volet', hv+up*3.6+lt*o*2.75+aG*.12, hv-up*2.6+lt*o*2.75+aG*.12, .2, 'acier_poli', n=6) for o in (-1, 1)]
vol = pivot('volet_G', hv+up*3.4+aG*.25, tete, UX)
with pris(vol):
    F = base3(hv+aG*.3, lt, aG); ys = 1 if (F.to_3x3()@UY).dot(UZ) > 0 else -1; ct = [(3.45*math.cos(a), ys*3.45*math.sin(a)) for a in np.linspace(math.pi*.06, math.pi*.94, 16)]; ct = [(2.2,ys*3.6)]+[(3.4,ys*1.4)]+[(3.2,ys*.6), (0,ys*.2), (-3.2,ys*.6)]+[(-3.4,ys*1.4)]+[(-2.2,ys*3.6)]; ct = ct if ys < 0 else ct[::-1]; plaque('Volet_oeil', [arrondir(ct, .7, 3, True)], .4, F, F_, .08); barre('Axe_volet_G', hv+up*3.4+aG*.25-lt*2.7, hv+up*3.4+aG*.25+lt*2.7, .4, 'acier_poli'); barre('Bouton_volet', F@V3((0,ys*1.2,.1)), F@V3((0,ys*1.2,.75)), .32, 'laiton')

# ---------- hublot temporal : train réel de train-de-rouage.md, 0,2 tr/h au barillet, 600 tr/h à l'échappement
hc = Cr.sur(CT+V3((-60,1.4,.9)), UX)[0]; H = base3(hc+UX*.3, -UY, -UX)
with pris(tete):
    tour('Lunette', arrondir([(4.7,-2.6), (4.7,.75), (4.9,1.), (5.05,1.25), (5.5,1.4), (6.,1.3), (6.25,.95), (6.25,.1), (5.9,-.3), (5.9,-1.2)], .1), H, L_, 60); couronne_vis(H, 5.68, 8, .2, 1.3, tete='fendue'); tour('Platine', [(4.75,-1.75), (0,-1.75)], H, 'acier', 40); lampe(H@V3((0,3.4,.6)), 2.4, (1.,.66,.3), .4, parent=tete, groupe='signal'); tour('Rehaut', [(4.72,-2.4), (4.3,-2.36), (4.3,-2.5)], H, 'laiton', 40); tour('Verre_hublot', [(4.75,.7), (4.3,.86), (2.6,1.02), (0,1.08)], H, 'verre', 40)
    barre('Charniere_hublot', H@V3((-1.3,-6.2,.5)), H@V3((1.3,-6.2,.5)), .5, 'bronze'); boite('Loquet_hublot', H@V3((0,6.3,.6)), (1.2,1.4,1.1), 'acier', .15)
    HT = H@Matrix.Translation((0,0,.72))
    ax = [V3((-2.05,-1.5,0))]
    for d_, al in ((2.7,-4), (2.55,82), (1.44,165), (1.98,98)): al = math.radians(al); ax.append(ax[-1]+V3((d_*math.cos(al), d_*math.sin(al), 0)))
    Zr, Zp, mo_ = (96,90,80,120), (12,12,16,12), (.05,.05,.03,.03); w = .2/3600; ph = 0.; mt = ('laiton','laiton_mat','cuivre','laiton')
    for i in range(4):
        z0 = -2.15+.3*i; al = math.radians((-4,82,165,98)[i]); roue(f'Mobile_{i}_roue_{Zr[i]}', mo_[i], Zr[i], .1, HT@Matrix.Translation(ax[i]+UZ*z0)@Matrix.Rotation(ph, 4, 'Z'), mt[i], w, trou=.07, bras=5, k=2); _, p2 = engrener(HT, mo_[i], Zr[i], Zp[i], al, ph); w = -w*Zr[i]/Zp[i]; roue(f'Mobile_{i+1}_pignon_{Zp[i]}', mo_[i], Zp[i], .16, HT@Matrix.Translation(ax[i+1]+UZ*z0)@Matrix.Rotation(p2, 4, 'Z'), 'acier', w, trou=.05, k=2); ph = p2
    for q in ax: barre('Arbre_mobile', HT@(q-UZ*2.5), HT@(q-UZ*.5), .07, 'acier_poli', n=6); tour('Rubis', [(.2,-.72), (.2,-.62), (0,-.56)], HT@Matrix.Translation(q), 'encre_rouge', 8)
    ct = []; Re = .85
    for i in range(15):
        for da, r in ((-.5,.78), (-.1,.78), (.14,1.), (.22,1.), (.3,.78)): a = 2*np.pi*(i+da)/15; ct.append((Re*r*math.cos(a), Re*r*math.sin(a)))
    rotor(plaque('Roue_echappement', [ct, cercle(0,0,.45,12)], .07, HT@Matrix.Translation(ax[4]-UZ*.86), 'acier_poli', .01), 600/3600*(1 if w > 0 else -1)); boite('Bras_echappement', HT@(ax[4]-UZ*.86), (.1,1.,.1), 'acier', .02)
    bc = V3((-2.45,1.75,0)); BM = HT@Matrix.Translation(bc-UZ*.42); o = oscillant(plaque('Balancier_roue', [cercle(0,0,1.85,40), cercle(0,0,1.55,40)], .2, BM, 'laiton', .03), 2.3, 2.5)
    with pris(o):
        plaque('Bras_balancier', [rectangle(3.3,.2,.05)], .1, BM, 'laiton', .02)
        for i in range(8): a = i*math.pi/4+.39; q = BM.to_3x3()@V3((math.cos(a), math.sin(a), 0)); vis(BM@V3((1.8*math.cos(a), 1.8*math.sin(a), 0)), q, .12, 'cuivre', tete='fendue', rondelle=False)
    tuyau('Spiral', [BM@V3(((.09*t/1.57)*math.cos(t*1.57), (.09*t/1.57)*math.sin(t*1.57), .17)) for t in np.linspace(0, 16, 60)], .018, 'acier_poli', lisse=False, n=3); plaque('Coq', [capsule(3.1, .5, .36)], .14, base3(HT@(bc-UZ*.06), H.to_3x3()@V3((-.92,.4,0)), H.to_3x3()@UZ), 'laiton_mat', .03); vis(HT@(bc+UZ*.02), -UX, .15, 'encre_rouge', tete='fendue', rondelle=False); barre('Arbre_balancier', HT@(bc-UZ*2.5), HT@bc, .06, 'acier_poli', n=6); boite('Pied_coq', HT@(bc+V3((-2.3,1.,-1.2))), (1.2,.5,.5), 'laiton_mat', .05)
    # cor d'écoute enroulé derrière l'anneau (AUT-TETE-OREH-01)
    q = [H@V3((6.9*math.cos(a), 6.9*math.sin(a), -.1+.5*t)) for a, t in zip(np.radians(np.linspace(35, 262, 12)), np.linspace(0, 1, 12))]; q += [H@V3((1.2,-7.6,1.0)), H@V3((3.,-7.7,1.7))]; tuyau('Cor', q, 1., 'laiton', rayons=list(np.linspace(.48, .95, 12))+[1.1,1.3], n=12); dc = V3((-.42,-.88,-.1)).normalized(); tour('Pavillon_cor', arrondir([(1.2,-.8), (1.35,.3), (1.7,1.4), (2.5,2.3), (3.05,2.7), (3.1,2.95), (2.9,2.95), (2.2,2.2), (1.4,1.1), (1.1,0)], .06), repere(q[-1], dc), 'laiton', 28); tour('Fond_cor', [(1.3,.5), (0,.4)], repere(q[-1], dc), 'trou', 12)
    for a in (70, 150, 225): a = math.radians(a); vis(H@V3((7.9*math.cos(a), 7.9*math.sin(a), .1)), -UX, .22, tete='fendue'); collier(H@V3((6.9*math.cos(a), 6.9*math.sin(a), .1)), H.to_3x3()@V3((-math.sin(a), math.cos(a), 0)), .62, 'bronze')
    # tympan de fer de la moitié gauche, accordé à 251 Hz
    tc = Cr.sur(CT+V3((60,1.6,-.2)), -UX)[0]; TG = base3(tc-UX*.3, UY, UX); tour('Tympan', arrondir([(3.3,-1.), (4.3,-1.), (4.3,.6), (3.8,1.), (3.3,.9), (3.2,.3), (0,.1)], .12), TG, 'fonte', 36); couronne_vis(TG, 3.85, 6, .27, .85)
    for i in range(3): plaque('Barre_tympan', [rectangle(7.1-abs(i-1)*1.2, .5, .15)], .35, TG@Matrix.Translation((0,(i-1)*1.7,.65)), F_, .06)
    # couronne de cinq échappements (K-T03) : deux de laiton à droite, un au centre, deux de fer à chapeau à gauche
    tulipes = []
    for i, (a, b, h, r, m) in enumerate(((-4.6,-4.2,4.4,.78,L_), (-5.2,2.6,5.2,.86,'cuivre'), (-.1,6.4,5.4,.86,'laiton_mat'), (4.6,2.6,5.6,.82,'fonte'), (4.,-3.8,4.8,.76,'fonte'))):
        p, n = Cr.sur(CT+V3((a,b,60)), -UZ); n = (n*.6+UZ*.6).normalized(); F = repere(p, n); tour('Bride_echappement', arrondir([(r,-.4), (r*2.,-.4), (r*2.,.55), (r*1.4,.75), (r*1.4,1.2), (r,1.2)], .08), F, 'bronze' if i < 3 else 'fonte'); couronne_vis(F, r*1.66, 5, .16, .5)
        if i < 3: e = [p-n*.4, p+n*h*.35, p+n*h*.62+V3((0,.5,.35)), p+n*h*.72+V3((-.1 if i < 2 else 0,1.7,h*.32))]; d = (e[3]-e[2]).normalized(); tuyau('Tulipe', e, r, m, n=12); tour('Pavillon', arrondir([(r*.98,-.9), (r*1.2,-.8), (r*1.2,-.4), (r*1.02,-.2), (r*1.5,.7), (r*1.62,.85), (r*1.4,.86), (r*.86,-.1), (r*.8,-.9)], .05), repere(e[3], d), 'laiton', 18); tour('Fond_tulipe', [(r*.9,-.3), (0,-.3)], repere(e[3], d), 'trou', 10); tulipes.append((e[3]+d*.9, d))
        else: d = (n*.35+UZ).normalized(); e = p+d*h; barre('Tube_echappement', p-n*.4, e, r, m); [barre('Pied_chapeau', e+V3((math.cos(t)*r*.8, math.sin(t)*r*.8, -.3)), e+V3((math.cos(t)*r*.8, math.sin(t)*r*.8, .7)), .12, 'acier', n=5) for t in (0, 2.1, 4.2)]; tour('Chapeau', arrondir([(0,.55), (r*1.7,.45), (r*1.75,.7), (r*.9,1.25), (0,1.45)], .08), repere(e, d), F_); tour('Bague_tube', [(r,-1.1), (r*1.25,-1.), (r*1.25,-.5), (r,-.4)], repere(e, d), 'bronze'); tulipes.append((e+d*.5, d))
    # selle d'eau : tube de niveau, plaque frontale, matricule limé
    p, n = ft(-5.3, 8.4); F = base3(p+n*.45, UZ.cross(n), n); plaque('Plaque_frontale', [rectangle(7., 2.9, .35)], .22, F, 'peinture_noire', .05); plaque('Liseré', [rectangle(7.3, 3.2, .45), rectangle(6.5, 2.4, .25)], .34, F, 'laiton', .06); texte('0417', F@Matrix.Translation((0,.32,.11)), 1.75, 'laiton', .06); texte('PROPRIETE DE LA FONDERIE', F@Matrix.Translation((0,-.88,.11)), .4, 'laiton', .02); [rivets([F@V3((sx*3.2, sy*1.15, .2))], [n], .17, 'laiton') for sx in (-1, 1) for sy in (-1, 1)]
    a_, b_ = Cr.sur(CT+V3((-60,-5.4,8.6)), UX), Cr.sur(CT+V3((-60,-6.2,4.)), UX)
    p, n = ft(6.2, 8.); plaque('Trappe', [rectangle(4.6, 3.4, .4)], .3, base3(p+n*.5, UZ.cross(n), n), 'fonte', .08); F = base3(p+n*.5, UZ.cross(n), n); [vis(F@V3((sx*1.8, sy*1.2, .12)), n, .26) for sx in (-1, 1) for sy in (-1, 1)]; texte('III', F@Matrix.Translation((0,0,.16)), 1.4, 'encre')
# <<MOUVEMENT>>
# ================= ANCRES, LAMPES, VAPEUR =================
for i, (p, d) in enumerate(tulipes): vapeur(p+d*.6, d, .32 if i != 2 else .5, .05, .9, rythme=.31+.13*i, parent=tete)
vapeur(CF+UZ*184.6, (0,.08,1), 1., .1, 1.7, 'fumee', 1.1, tr_); vapeur(CU+UZ*173.6, (0,.05,1), .5, .06, 2.4, rythme=.14, parent=tr_); vapeur(CL+UZ*165., (0,.05,1), .16, .04, .6, rythme=.4, parent=tr_)
vapeur(NEZ, (.45,-.35,-1), .14, .025, .5, rythme=.45, parent=tete); vapeur(MEN-UZ*1.2, (0,0,-1), .1, .01, .1, 'goutte', .2, mach); vapeur(HG+V3((7,-3,-8)), (0,0,-1), .12, .012, .1, 'goutte', .15, cuG)
lampe(LO@V3((0,0,6.6)), 9., (1.,.60,.22), 2.8, d=aO+V3((0,0,-.1)), angle=70, parent=oeil, groupe='signal'); lampe(LG@V3((0,0,3.4)), 1.6, (1.,.10,.04), 1.2, d=aG, angle=90, parent=tete, groupe='signal'); p, n = Ja.sur(CT+V3((5.6,-40,-9.8)), UY); lampe(p+n*1.2, 2.2, (1.,.36,.10), 1.2, d=n, angle=120, parent=mach, groupe='forge')
ancre('regard', LO@V3((0,0,6.2)), aO, parent=tete, cote='droite'); ancre('regard', LG@V3((0,0,3.2)), aG, parent=tete, cote='gauche')
ancre('main', PRD, pD, haut=-hD, parent=poD, cote='droite'); ancre('main', PRG, -UY, haut=-hG, parent=poG, cote='gauche')
ancre('prise_vapeur', A-UZ*5.4, -UZ, parent=tr_); ancre('prise_courant', (bx,by+11.2,134.4), UY, parent=tr_); ancre('interaction', (21.8,-14.,84.4), (.72,-.7,0), parent=liv, action='lire_livret'); ancre('interaction', (0,-20,140), -UY, parent=tr_, action='parler'); ancre('interaction', GM@V3((0,0,3)), GM.to_3x3()@UZ, parent=tr_, action='lire_pression'); ancre('accroche', (4.6,-4.,184.5), UZ, parent=tete, usage='chapeau')

# ================= MOUVEMENT =================
# cinématique directe et inverse calculée ici, sans mise à jour de la scène : 97 pivots, neuf cycles
LOC = {}; MON = {}
def _repos(p):
    if p.name not in MON: LOC[p.name] = Matrix([list(r) for r in p['repos']]); MON[p.name] = _repos(p.parent)@LOC[p.name] if p.parent else LOC[p.name]
    return MON[p.name]
TOUS = [rac, lom, tr_, cou, tete, mach, clD, clG, epD, epG, coD, coG, poD, poG, cuD, cuG, tiD, tiG, piD, piG, pigE, pgD, vol, oeil, couG, liv, bur, tabl, tassD, tassG, *lames, *pouce, *morsG]+[q for d in doigtsD for q in d]
for q in TOUS: _repos(q)
rot = lambda d, a: Matrix.Rotation(math.radians(d), 4, V3(a)); tra = lambda v: Matrix.Translation(V3(v)); eul = lambda x=0, y=0, z=0: rot(z, UZ)@rot(y, UY)@rot(x, UX)
LJ = {s: ((K-H).length, (A_-K).length) for s, H, K, A_ in ((-1, HD, KD_, AD), (1, HG, KG_, AG))}
class Corps:
    """une pose complète ; les membres non réglés gardent leur repos"""
    def __init__(c):
        c.W = {}
        if MON.get('pret'): MON['pret'] = False; ranger()       # les cycles se jouent après la collecte des maillages : seuls les axes restent en scène, dix fois plus vite
    def monde(c, p):
        if p.name not in c.W: c.met(p, LOC[p.name])
        return c.W[p.name]
    def met(c, p, L): p.matrix_local = L; c.W[p.name] = c.monde(p.parent)@L if p.parent else L
    def tourne(c, p, x=0, y=0, z=0, d=(0,0,0)): c.met(p, tra(d)@LOC[p.name]@eul(x, y, z))
    def pose(c, p, W): c.met(p, c.monde(p.parent).inverted()@W)
    def pt(c, p, P): return c.monde(p)@MON[p.name].inverted()@V3(P)
    def jambe(c, s, dx=0, dy=0, dz=0, rx=0, rz=0):
        """pied placé dans le monde, rx > 0 : talon levé autour de l'avant du sabot, rx < 0 : pointe levée autour du talon"""
        H, K, A_, cu, ti, pi_ = (HD, KD_, AD, cuD, tiD, piD) if s < 0 else (HG, KG_, AG, cuG, tiG, piG); a = cheville(s, dx, dy, dz, rx); H1 = c.pt(rac, H); l1, l2 = LJ[s]; ch = (rot(rz, UZ)@UX.to_4d()).to_3d(); K1 = cinematique2(H1, a, l1, l2, rot(rz, UZ).to_3x3()@V3((0,-1,0)))
        c.pose(cu, base3(H1, K1-H1, ch)@base3(H, K-H, UX).inverted()@MON[cu.name]); c.pose(ti, base3(K1, a-K1, ch)@base3(K, A_-K, UX).inverted()@MON[ti.name]); c.pose(pi_, tra(a)@rot(rz, UZ)@rot(rx, UX)@tra(-A_)@MON[pi_.name])
        f = math.degrees((K1-H1).angle(a-K1)-(K-H).angle(A_-K)); av = math.degrees(math.atan2(-(K1-H1).y, -(K1-H1).z)-math.atan2(-(K-H).y, -(K-H).z))
        if s < 0: c.met(pgD, LOC[pgD.name]@Matrix.Rotation(math.radians(f*36/14), 4, 'Z'))
        return av
    def bras(c, s, x=0, y=0, z=0, pli=0, px=0, py=0, pz=0):
        ep, co, po, ax = (epD, coD, poD, axD) if s < 0 else (epG, coG, poG, axG); c.tourne(ep, x, y, z); c.met(co, LOC[co.name]@rot(-pli, ax)); c.tourne(po, px, py, pz)
        if s < 0: c.met(pigE, LOC[pigE.name]@Matrix.Rotation(math.radians(x*60/14), 4, 'Z'))
    def tient(c, s, G, u, bas=0.):
        """la main de côté s serre en G un manche de direction u. bas : coude plus ou moins écarté"""
        S0, E0, W0, ax, ep, co, po, h0, g0, por = (SD, ED, WD, axD, epD, coD, poD, hD, gD, 15.) if s < 0 else (SG, EG, WG, axG, epG, coG, poG, hG, gG, 16.4)
        G, u = V3(G), V3(u).normalized(); S1 = c.pt(ep.parent, S0); l1, l2 = (E0-S0).length, (W0-E0).length; v = (G-S1); h1 = (v-u*v.dot(u)).normalized(); h1 = (h1+V3((0,-.25,-.35))).normalized(); h1 = (h1-u*h1.dot(u)).normalized(); W1 = G-h1*por; d = W1-S1; L = min(d.length, (l1+l2)*.985); W1 = S1+d.normalized()*L; E1 = cinematique2(S1, W1, l1, l2, V3((s*(.55+bas),.55,-.75))); n = -nrm(S1, E1, W1); g1 = u if u.x > 0 else -u
        c.pose(ep, base3(S1, E1-S1, n)@base3(S0, E0-S0, ax).inverted()@MON[ep.name]); c.pose(co, base3(E1, W1-E1, n)@base3(E0, W0-E0, ax).inverted()@MON[co.name]); c.pose(po, base3(W1, g1, h1)@base3(W0, g0, h0).inverted()@MON[po.name])
        if s < 0: a = (c.monde(clD).to_3x3().inverted()@(E1-S1)); b = E0-S0; c.met(pigE, LOC[pigE.name]@Matrix.Rotation((math.atan2(a.y, -a.z)-math.atan2(b.y, -b.z))*60/14, 4, 'Z'))
    def enlace(c, s, W, pole, h, g):
        """poignet de côté s en W, coude vers pole, main tournée selon h, axe de prise g"""
        S0, E0, W0, ax, ep, co, po, h0, g0 = (SD, ED, WD, axD, epD, coD, poD, hD, gD) if s < 0 else (SG, EG, WG, axG, epG, coG, poG, hG, gG)
        S1 = c.pt(ep.parent, S0); l1, l2 = (E0-S0).length, (W0-E0).length; d = V3(W)-S1; W1 = S1+d.normalized()*min(d.length, (l1+l2)*.985); E1 = cinematique2(S1, W1, l1, l2, V3(pole)); n = -nrm(S1, E1, W1)
        c.pose(ep, base3(S1, E1-S1, n)@base3(S0, E0-S0, ax).inverted()@MON[ep.name]); c.pose(co, base3(E1, W1-E1, n)@base3(E0, W0-E0, ax).inverted()@MON[co.name]); c.pose(po, base3(W1, V3(g), V3(h))@base3(W0, g0, h0).inverted()@MON[po.name])
    def doigts(c, k, pouce_=None):
        for i, dg in enumerate(doigtsD):
            for q, a in zip(dg, (52,58,34)): c.met(q, LOC[q.name]@Matrix.Rotation(math.radians(a*(k[i] if isinstance(k, (tuple, list)) else k)), 4, 'Z'))
        for q, a in zip(pouce, (26,34)): c.met(q, LOC[q.name]@Matrix.Rotation(math.radians(a*(pouce_ if pouce_ is not None else k if not isinstance(k, (tuple, list)) else .4)), 4, 'Z'))
    def pince(c, k):
        """k : -1 serrée, 0 repos, 1 ouverte"""
        for q in morsG: c.met(q, LOC[q.name]@Matrix.Rotation(math.radians(12*k), 4, 'Z'))
        c.met(couG, tra((0,0,0))@LOC[couG.name]@tra((0,0,-.9*k)))
    def visage(c, iris=0., volet=0., longue=0., bouche=0.):
        """iris : -1 grand ouvert, 1 presque clos ; volet : 0 repos, 1 baissé, -1 levé ; longue : avance du tube en cm ; bouche en degrés"""
        for q in lames: c.met(q, LOC[q.name]@Matrix.Rotation(math.radians(SENS*(15*iris if iris > 0 else 26*iris)), 4, 'Z'))
        c.met(vol, tra((0,0,-2.5*volet if volet > 0 else -1.2*volet))@LOC[vol.name]); c.met(oeil, LOC[oeil.name]@tra((0,0,longue))); c.tourne(mach, bouche)
    def pend(c, avD=0, avG=0, x=0, y=0):
        """ce qui pend suit les cuisses et le ballant"""
        c.tourne(tassD, -max(0, avD-4)*.75+x*.3, y*.3); c.tourne(tassG, -max(0, avG-4)*.75+x*.3, y*.3); c.tourne(tabl, -max(0, max(avD, avG)-3)*.8+x*.7, y*.6); c.tourne(liv, min(0, x*.6)-1.5-max(0, avG-3)*.95, -1.5+min(0, y*1.2), z=x*.8); c.tourne(bur, x*1.3-max(0, avD-8)*.4, y*1.3)
def cheville(s, dx=0, dy=0, dz=0, rx=0):
    A_, lav, lar = (AD, 20, 8.4) if s < 0 else (AG, 22, 9.6); q = V3((A_.x, A_.y+(lar*.72 if rx < 0 else -lav*.62), 0)); return q+V3((dx, dy, dz))+rot(rx, UX).to_3x3()@(A_-q)
def assise(c0, bas, pieds):
    """hauteur de bassin la plus grande qui laisse les deux chevilles à portée"""
    c = Corps(); x, y, z, rx, ry, rz = bas; c.tourne(rac, rx, ry, rz, (x, y, 0)); m = 9.
    for s, pd in pieds:
        H1 = c.pt(rac, HD if s < 0 else HG); a = cheville(s, *pd[:4]); L = sum(LJ[s])*.994; h2 = (H1.x-a.x)**2+(H1.y-a.y)**2; m = min(m, a.z+math.sqrt(max(L*L-h2, 1))-H1.z)
    return min(z, m)
SENS = 1.                                                               # sens d'ouverture des lames : celui qui agrandit le trou quand iris < 0
_v = [V3((.8*math.cos(1.75-t), .8*math.sin(1.75-t), 0)) for t in np.linspace(0, 1.75, 7)]; _r = lambda a: min((V3((1.92,0,0))+Matrix.Rotation(math.radians(a), 3, 'Z')@(q-V3((1.92,0,0)))).length for q in _v); SENS = 1. if _r(-20) > _r(20) else -1.
def cle(t, K, per=True):
    """clés (instant, valeur ou n-uplet) : départ et arrivée amortis"""
    K = list(K); K = [(K[-1][0]-1, K[-1][1])]+K+[(K[0][0]+1, K[0][1])] if per else K
    for (a, u), (b, v) in zip(K, K[1:]):
        if a <= t <= b: q = lisse_((t-a)/max(b-a, 1e-9)); return tuple(m+(n-m)*q for m, n in zip(u, v)) if isinstance(u, tuple) else u+(v-u)*q
    return K[-1][1]
def cour(t, K):
    """courbe continue et bouclée par les clés : trajectoire d'un outil lourd"""
    n = len(K); T = [k[0] for k in K]; i = max([j for j in range(n) if T[j] <= t], default=n-1); a, b = T[i], T[(i+1) % n]+(1 if i == n-1 else 0); t = t+1 if t < a else t; u = (t-a)/(b-a); p0, p1, p2, p3 = [V3(K[(i+j) % n][1]) for j in (-1,0,1,2)]; ta = T[i-1]-(1 if i == 0 else 0); td = T[(i+2) % n]+(1 if i+2 >= n else 0); m1 = (p2-p0)*((b-a)/(b-ta)); m2 = (p3-p1)*((b-a)/(td-a)); return p1*(2*u**3-3*u**2+1)+m1*(u**3-2*u**2+u)+p2*(-2*u**3+3*u**2)+m2*(u**3-u**2)
bosse_ = lambda t, a, b: math.sin(math.pi*min(1, max(0, (t-a)/(b-a))))**2
coup = lambda t, a, k=9., f=3.: math.exp(-k*((t-a) % 1.))*math.sin(2*math.pi*f*((t-a) % 1.))              # choc amorti après l'instant a
tremble = lambda t, n, ph=0.: .6*onde(t, n, ph)+.4*onde(t, n+7, ph*2+.3)

def repos(t):
    c = Corps(); s = cle(t, ((0,-1.2), (.38,-1.6), (.52,2.4), (.86,2.), (.97,-1.2))); so = onde(t, 2); px, pz = s, -1.2-.12*abs(s); c.tourne(rac, 1.5, s*.35, s*.5, (px, 1.2, assise(c, (px, 1.2, pz, 1.5, s*.35, s*.5), ((-1, (0,0,0,0)), (1, (0,0,0,0)))))); c.tourne(lom, 1.2+.3*so, -s*.35); c.tourne(tr_, 2.2+.5*so, -s*.6, cle(t, ((0,2), (.3,-5), (.5,-5), (.62,4), (.9,2))))
    r = cle(t, ((0,0), (.12,-16), (.36,-16), (.44,6), (.52,20), (.74,22), (.84,0))); c.tourne(cou, 3-.4*so, 0, r*.35); c.tourne(tete, cle(t, ((0,3), (.14,-3), (.36,-2), (.5,9), (.74,10), (.86,3)))-.6*so, r*-.12, r*.65)
    c.tourne(clD, d=(0,0,.35*so)); c.tourne(clG, d=(0,0,-.5+.25*onde(t, 2, -.08))); c.bras(-1, -4+1.4*onde(t, 1, .1), 4.5, 0, 16+2*so, -4, 0, 4); c.doigts([.42+.1*onde(t, 3, .07*i)*bosse_(t, .4, .9) for i in range(4)], .35)
    c.bras(1, -7+.8*onde(t, 1, .3), -1.5, 0, 24+1.5*so); tp = 360*lisse_(min(1, max(0, (t-.5)/.3))); c.met(poG, LOC[poG.name]@rot(tp, hG)); c.pince(.25*onde(t, 1, .2))      # la pince fait un tour, il attend
    a = c.jambe(-1); b = c.jambe(1); cl = max(bosse_(t, .08, .13), bosse_(t, .455, .5), bosse_(t, .53, .57)); c.visage(.35*onde(t, 1, .15)-.5*bosse_(t, .1, .3), .85*cl, .55*bosse_(t, .52, .78), .8+.7*so); c.pend(a, b, .8*onde(t, 1, .2), 1.4*onde(t, 1, .05))

MAR = dict(V=102., D=dict(t0=0., app=.62, yf=-35., leve=8.5, c=-13., o=30., dx=0.), G=dict(t0=.55, app=.55, yf=-27., leve=4.6, c=-4., o=15., dx=6.2))
FAI = dict(V=54., D=dict(t0=0., app=.68, yf=-19., leve=4., c=-5., o=16., dx=0.), G=dict(t0=.55, app=.60, yf=-12., leve=.9, c=6., o=11., dx=5.))
def pas_(q, V, t):
    u = (t-q['t0']) % 1.
    if u < q['app']: v = u/q['app']; f = q['c']*(1-lisse01(0, .16, v)) if v < .3 else q['o']*lisse01(.66, 1., v)**1.4; return (0., q['yf']+V*u, 0., float(f))
    v = (u-q['app'])/(1-q['app']); e = lisse_(v)*.75+v*.25; return (q['dx']*math.sin(math.pi*v), q['yf']+V*q['app']*(1-e), q['leve']*math.sin(math.pi*v**.85), float(q['o']+(q['c']-q['o'])*lisse01(0, .72, v)))
def bassin_marche(M_, k, pen):
    """hauteurs de bassin sur le cycle : au plus haut permis par les deux jambes, puis lissées"""
    def bas(t): return (-2.6*k*math.cos(2*math.pi*(t-.28)), 0., -1. if k == 1 else -5.5+.8*math.cos(4*math.pi*(t-.3)), pen, 4*k*bosse_(t, .08, .56)-2.8*k*bosse_(t, .62, 1.), 6.5*k*math.cos(2*math.pi*t))
    N = 80; z = np.array([assise(None, bas(i/N), ((-1, pas_(M_['D'], M_['V'], i/N)), (1, pas_(M_['G'], M_['V'], i/N)))) for i in range(N)]); z = np.min([np.roll(z, j) for j in range(-5, 6)], 0); z = np.mean([np.roll(z, j) for j in range(-5, 6)], 0); return lambda t: (lambda b: (*b[:2], float(np.interp((t % 1)*N, np.arange(N+1), np.r_[z, z[0]])), *b[3:]))(bas(t))
BM, BF = bassin_marche(MAR, 1., 4.), bassin_marche(FAI, .8, 7.)
def marche(t, M_=MAR, B_=BM, k=1.):
    c = Corps(); x, y, z, rx, ry, rz = B_(t); C1 = math.cos(2*math.pi*t); ch = coup(t, 0.)*.8+coup(t, .55)*1.7*k; c.tourne(rac, rx, ry, rz, (x, y, z)); c.tourne(lom, 2+ch*.3, -ry*.4, -rz*.5); c.tourne(tr_, (3 if k == 1 else 11)+ch*.6, -ry*.75-(0 if k == 1 else 5), -rz*1.25)
    c.tourne(cou, (1 if k == 1 else 9)-ch*.5, 0, rz*.3); c.tourne(tete, (4 if k == 1 else 14)-ch*.8+1.2*math.cos(4*math.pi*(t-.1)), -ry*.1+(0 if k == 1 else 5), rz*.5); c.tourne(clD, d=(0,0,-.3*ch)); c.tourne(clG, d=(0,0,-.6-.5*ch))
    c.bras(-1, 21*k*math.cos(2*math.pi*(t-.03))-3, 3, 0, 20-12*k*math.cos(2*math.pi*(t-.10)), -4, 0, 4); c.doigts(.5, .4); c.bras(1, -9*k*math.cos(2*math.pi*(t-.09))-5, -2, 0, 26-5*k*math.cos(2*math.pi*(t-.16))); c.pince(-.2)
    a = c.jambe(-1, *pas_(M_['D'], M_['V'], t)); b = c.jambe(1, *pas_(M_['G'], M_['V'], t), rz=4*bosse_(t, .05, .55)); c.visage(.2 if k == 1 else .75, .75*bosse_(t, .56, .62) if k == 1 else .8+.2*onde(t), 0, 1.+max(0, ch)*1.2 if k == 1 else 5+2*onde(t)); c.pend(a, b, 5*k*onde(t, 1, .1)+ch*2, 3*k*onde(t, 1, .3))

# pelletage (travail) : charger à gauche, pivoter, verser au gueulard, revenir. Repère du torse tourné : R la main droite (poignée),
# u l'axe du manche vers le fer ; la main gauche est ECART plus loin, le fer à 105 cm de la droite. Le gueulard est à 135 cm devant.
ECART = 42.7
PEL_R = ((0,(-17,-17,95)), (.14,(-18,-4,91)), (.27,(-16,-13,79)), (.36,(-17,-18,73)), (.44,(-17,-11,73)), (.55,(-19,-8,93)), (.64,(-21,-2,103)), (.73,(-4,-25,111)), (.80,(-3,-25,125)), (.90,(-14,-18,106)))
PEL_U = ((0,(.18,-.93,-.32)), (.14,(.28,-.80,-.52)), (.27,(.25,-.74,-.62)), (.36,(.25,-.85,-.46)), (.44,(.24,-.95,-.18)), (.55,(.20,-.97,-.10)), (.64,(.14,-.99,.02)), (.73,(.04,-1.,.05)), (.80,(.02,-.95,-.28)), (.90,(.20,-.92,-.32)))
def travail(t):
    c = Corps()
    tw = cle(t, ((0,8), (.14,40), (.27,52), (.36,54), (.44,50), (.55,26), (.64,-6), (.73,-6), (.80,-6), (.90,-2)))        # pivot du buste et du bassin
    f = cle(t, ((0,8), (.14,22), (.27,40), (.36,43), (.44,34), (.55,15), (.64,4), (.73,24), (.80,26), (.90,12)))          # le dos se plie
    bz = cle(t, ((0,-4), (.14,-9), (.27,-17), (.36,-19), (.44,-16), (.55,-7), (.64,-9), (.73,-11), (.80,-10), (.90,-5)))    # les genoux
    bx = cle(t, ((0,0), (.14,6), (.27,10), (.36,11), (.44,9), (.55,3), (.64,-5), (.73,-2), (.90,0)))                        # poids d'une jambe à l'autre
    by = cle(t, ((0,0), (.27,-2), (.36,-4), (.55,1), (.64,6), (.73,-10), (.80,-10), (.90,-3)))                              # recul d'élan puis fente
    b_ = (bx, by, bz, f*.25, bx*.25, tw*.4); ps = ((-1, (-5,9,0,0)), (1, (9,-13,0,0,26)))
    c.tourne(rac, f*.25, bx*.25, tw*.4, (bx, by, assise(c, b_, ps))); c.tourne(lom, f*.3, 0, tw*.22); c.tourne(tr_, f*.45, -bx*.2, tw*.38)
    c.tourne(clD, d=(0,-1.6*bosse_(t, .64, .86),1.2*bosse_(t, .42, .66))); c.tourne(clG, d=(0,-1.2*bosse_(t, .2, .42),-.8+1.6*bosse_(t, .4, .66)))
    Q = rot(tw, UZ); R, u = Q@cour(t, PEL_R), (Q@cour(t, PEL_U)).normalized(); c.tient(-1, R, u); c.tient(1, R+u*ECART, u, .1); c.doigts(1.02, 1.); c.pince(-.95)
    c.tourne(cou, -f*.3, 0, tw*.1); c.tourne(tete, -f*.3+cle(t, ((0,8), (.27,16), (.44,18), (.64,3), (.73,6), (.85,10))), 0, cle(t, ((0,0), (.14,10), (.44,8), (.60,-4), (.90,0))))
    a = c.jambe(-1, -5, 9, rx=16*bosse_(t, .16, .52), rz=cle(t, ((0,6), (.3,20), (.6,0), (.85,0)))); b = c.jambe(1, 9, -13, rz=26)
    fe = bosse_(t, .72, .90); c.visage(.9*fe+.15, .95*fe, 0, .3+2.2*bosse_(t, .34, .5)+1.5*bosse_(t, .70, .8)); c.pend(a, b, 4*onde(t, 1, .1)+tw*.06, 3*onde(t, 1, .4))

# se pencher et abriter : il se tasse, pivote l'épaule gauche derrière la petite (à sa gauche, +x) et passe le bras de fer dans son dos
def abri(c, k, a, so=0., tr=0.):
    """k : le corps descend (0 à 1) ; a : le bras gauche contourne (0 à 1) ; so : souffle ; tr : frisson"""
    b_ = (5*k, 4*k, -2-27*k, 7*k, 3*k, 14*k); ps = ((-1, (-3,-17*k,0,0)), (1, (-1,9*k,0,0,14*k)))
    c.tourne(rac, 7*k, 3*k, 14*k, (b_[0], b_[1], assise(c, b_, ps))); c.tourne(lom, 6*k+.4*so, 2*k, 11*k); c.tourne(tr_, 2+10*k+so+tr, 3*k, 17*k)
    c.tourne(clD, d=(0,0,.3*so)); c.tourne(clG, d=(0,1.5*a,-.5+1.5*a+.2*so))
    c.tourne(cou, 7*k, 0, 8*k); c.tourne(tete, 3+14*k+.5*so, 9*k, 24*k)
    q = lisse_(min(1, a*1.6)); G = V3((-30,-24,62)); c.tient(-1, c.pt(poD, PRD).lerp(G, q), (c.pt(poD, PRD+gD)-c.pt(poD, PRD)).lerp(V3((1,0,.2)), q), .1); c.doigts(.45+.2*q, .45)
    W = (WG*(1-a)**2+V3((68,32,112))*2*a*(1-a)+V3((68,13,70))*a*a)+V3((0, -.6*so, .5*so)); c.enlace(1, W, (EG-(SG+WG)/2).normalized().lerp(V3((.35,1,.15)), q), hG.lerp(V3((-.45,-.9,-.12)), q), gG); c.pince(.9*bosse_(a, .05, .75)+.25*a)
    j = c.jambe(-1, -3, -17*k); l = c.jambe(1, -1, 9*k, rx=14*k); c.visage(.55*k, .35*k, 0, .6*k); c.pend(j, l, 1.2*so, 1.*so)
def abriter(t): abri(Corps(), lisse_(min(1, t/.82)), lisse_(min(1, max(0, (t-.06)/.9))))
def abrite(t): abri(Corps(), 1., 1., onde(t)*bosse_(t, 0., 1.)+.5*onde(t, 2), .5*tremble(t, 31)*bosse_(t, .2, .5))

# la burette de la relève : la main droite la décroche de la ceinture et la porte à la bouche ; il n'y en a qu'une
def boire(t):
    c = Corps(); p = lisse_(min(1, t/.3)); m = lisse_(min(1, max(0, (t-.34)/.5))); v = lisse_(min(1, max(0, (t-.8)/.2))); c.tourne(rac, 1.5, 0, 0, (-1, 1, assise(c, (-1, 1, -1.4, 1.5, 0, 0), ((-1, (0,0,0,0)), (1, (0,0,0,0)))))); c.tourne(lom, 1-v); c.tourne(tr_, 2+3*p*(1-m)-2*v, 0, -4*p*(1-m))
    c.tourne(cou, 2-5*m-3*v); c.tourne(tete, 3+9*p*(1-m)-6*m-7*v, 0, -12*p*(1-m))
    bec, anse = V3((-26.4,-13.6,97.)), V3((-19.8,-9.8,95.)); R = rot(-30*v, (-.1,1,0))@rot(-153*m, UZ)
    but = bec.lerp(c.pt(tete, CT+V3((-1.5,-12.5,-8.))), m)+V3((-16,-9,0))*math.sin(math.pi*m); W = tra(but)@R@tra(-bec)
    G = W@anse; h = V3((.35,-.2,-.9)).lerp(V3((.95,-.2,.2)), m).normalized(); S1 = c.pt(clD, SD); G0 = c.pt(poD, PRD); G = G0.lerp(G, p); h = hD.lerp(h, p).normalized()
    c.enlace(-1, G-h*15., (ED-(SD+WD)/2).normalized().lerp(V3((-1,.35,-.45)), p), h, gD.lerp(R@UZ, p)); c.doigts(.3+.6*p, .4+.5*p)
    c.bras(1, -7, -1.5, 0, 24); a = c.jambe(-1); b = c.jambe(1); c.visage(.2+.5*v, .8*v, 0, 1+9*lisse_(min(1, max(0, (t-.6)/.3)))); c.pend(a, b)
    if t > .3: c.pose(bur, W@MON[bur.name])                               # après pend, qui la fait pendre à la ceinture

SYL = ((.02,14), (.055,3), (.09,20), (.14,5), (.17,17), (.215,2), (.25,2), (.40,2), (.43,22), (.475,6), (.51,15), (.55,3), (.585,19), (.63,8), (.66,24), (.72,2), (.98,2))
def parle(t):
    c = Corps(); so = onde(t, 2); px = cle(t, ((0,-1), (.4,-1.8), (.6,1.2), (.9,-1))); m = cle(t, SYL); c.tourne(rac, 1.5, 0, px*.6, (px, 1, assise(c, (px, 1, -1.4, 1.5, 0, px*.6), ((-1, (0,0,0,0)), (1, (0,0,0,0)))))); c.tourne(lom, 1+.4*so); c.tourne(tr_, cle(t, ((0,2), (.12,5), (.28,2), (.44,6), (.66,7), (.8,2)))+.5*so, 0, cle(t, ((0,-3), (.44,6), (.66,8), (.85,-3))))
    c.tourne(cou, 2+m*.06, 0, 0); c.tourne(tete, cle(t, ((0,2), (.09,6), (.17,1), (.28,-2), (.44,7), (.52,3), (.66,8), (.78,0)))-m*.12, cle(t, ((0,0), (.25,-6), (.42,-6), (.5,3), (.7,3), (.9,0))), cle(t, ((0,-4), (.2,8), (.45,-10), (.7,-8), (.9,-4)))); g = cle(t, ((0,0), (.10,1), (.68,1), (.84,0)))
    c.tourne(clD, d=(0,0,1.*g)); bt = 7*(bosse_(t, .08, .16)+bosse_(t, .15, .24)+bosse_(t, .42, .50)+bosse_(t, .57, .66)); c.bras(-1, -4-38*g+bt*.5, 4+6*g, -12*g, 16+62*g-bt, -4-14*g, 0, 4+40*g); dg = cle(t, ((0,0), (.10,1), (.40,1), (.43,2), (.68,2), (.8,0))); c.doigts([.4+.5*g-(.9 if dg > .6 else .9*dg/.6)*(i == 0)*g-.9*(max(0, min(1, dg-1)))*(i == 1) if g > 0 else .4 for i in range(4)], .35+.5*g)      # il compte : une pelletée, deux
    c.bras(1, -8+.8*onde(t, 1, .3), -2, 0, 26+so); c.pince(.3*onde(t, 2)); a = c.jambe(-1); b = c.jambe(1); c.visage(.3*onde(t, 2, .2)-.5*bosse_(t, .4, .5), .9*max(bosse_(t, .27, .31), bosse_(t, .73, .78)), .5*bosse_(t, .42, .7), m); c.pend(a, b, .7*onde(t), 1.*onde(t, 1, .2))

def recharge(t):
    c = Corps(); br = cle(t, ((0,0), (.05,0), (.075,1), (.10,.35), (.13,.6), (.9,1), (.97,0))); p_ = cle(t, ((0,0), (.10,.05), (.80,1), (.84,1), (.95,0))); vi = .35*tremble(t, 40)*p_; so = bosse_(t, .82, .92); rc = coup(t, .06, 14, 5)*3
    y = 3.5+rc; z = -2.2-1.2*(1-p_); c.tourne(rac, -1.5+vi*.3, 0, 0, (0, y, assise(c, (0, y, z, -1.5, 0, 0), ((-1, (-1,-4,0,0)), (1, (1.5,-2,0,0)))))); c.tourne(lom, -1+rc*.3); c.tourne(tr_, 5-7*p_+rc*.7+vi, 0, .6*onde(t)); c.tourne(cou, 9-8*p_-rc*.6); c.tourne(tete, 15-15*p_-rc-4*so, 1.5*onde(t, 1, .2), 5*onde(t, 1, .4)*(1-so))
    c.tourne(clD, d=(0,0,-.8+1.6*p_+.4*vi)); c.tourne(clG, d=(0,0,-1.2+1.3*p_)); c.bras(-1, 3-rc*1.5, 4+3*p_, 0, 12+6*p_, -3); c.doigts(.3+.45*p_+.1*onde(t, 5)*p_, .3); c.bras(1, -2-rc, -2-2*p_, 0, 20+5*p_); c.pince(-.3+.7*p_); a = c.jambe(-1, -1, -4, rz=-3); b = c.jambe(1, 1.5, -2, rz=5)
    c.visage(.95-1.1*p_-.4*so, .95-.95*p_+.6*bosse_(t, .055, .1), 0, 7-6*p_+9*so); c.pend(a, b, rc*2+vi, vi*2)

def peur(t):
    c = Corps(); n = tremble(t, 19); e = cle(t, ((0,0), (.05,1), (.34,.9), (.48,.72), (.56,1.05), (.88,.95), (.97,.0))); tr2 = n*.55*e; b_ = (-3*e, 9*e, -1.4-7*e, 7*e, 0, -24*e); ps = ((-1, (-4*e,14*e,0,0)), (1, (2*e,-9*e,0,0))); c.tourne(rac, 7*e, 0, -24*e, (b_[0], b_[1], assise(c, b_, ps))); c.tourne(lom, 4*e+tr2*.3, 0, -8*e); c.tourne(tr_, 8*e+tr2, 3*e, -14*e); c.tourne(cou, 5*e+tr2*.4, 0, 14*e); c.tourne(tete, 7*e+tr2+cle(t, ((0,0), (.36,0), (.44,-9), (.54,-8), (.58,3), (.9,2))), -6*e, 26*e)     # il offre son flanc de fer et regarde par-dessus
    c.tourne(clG, d=(0,-1*e,2.5*e)); c.tourne(clD, d=(0,0,1.8*e)); c.bras(1, -8-74*e+tr2*1.6, 0, -12*e, 24+62*e+tr2*2, 0, 0, 0); c.pince(e*.9); c.bras(-1, -4+10*e, 4, 0, 16+58*e+tr2*2, -10*e); c.doigts(.4+.55*e, .4+.5*e); a = c.jambe(-1, -4*e, 14*e, rz=-14*e); b = c.jambe(1, 2*e, -9*e, rz=-6*e); c.visage(-1.*e, cle(t, ((0,0), (.03,1), (.36,1), (.42,.25), (.53,.2), (.555,1), (.86,1), (.97,0))), 1.1*e*bosse_(t, .1, .9), .5+1.2*abs(n)*e); c.pend(a, b, tr2*3, tr2*3)

def froid(t):
    c = Corps(); so = onde(t); n = tremble(t, 34)*(.35+.65*bosse_(t, .15, .55)); b_ = (-1.+.5*onde(t, 1, .2), 5, -9.5+.4*so, 5, 0, 0); ps = ((-1, (3.5,3,0,0)), (1, (-3,-2,0,0))); c.tourne(rac, 5+n*.2, 0, n*.3, (b_[0], b_[1], assise(c, b_, ps))); c.tourne(lom, 9+.4*so); c.tourne(tr_, 17+.8*so+n*.5, -2); c.tourne(cou, 11+.4*so); c.tourne(tete, 17+n*.9-6*bosse_(t, .62, .8), 6-n*.5, 4-14*bosse_(t, .62, .8)); c.tourne(clD, d=(1.,-1.5,2.6+.2*n)); c.tourne(clG, d=(-1.,-1.5,1.9+.15*n))
    fr = 3*onde(t, 9)*bosse_(t, .15, .55); c.bras(-1, -30+fr*.6, -2, 15, 66+fr+n, -8, 0, 22); c.doigts(.85+.05*n, .8); c.bras(1, -19-n*.5, 3, -22, 64-fr*.7+n, 0, 0, 0); c.pince(-.8+.1*n); a = c.jambe(-1, 3.5, 3, rz=8); b = c.jambe(1, -3, -2, rz=-5); c.visage(.75+.15*so, .8-.5*bosse_(t, .62, .8), -.0, .6+abs(n)*2.4); c.pend(a, b, n*1.2, n)

def salue(t):
    """came « saluer » de la série III, usée à plat : le bras de fer monte trop tôt, hésite, tient"""
    c = Corps(); e = cle(t, ((0,0), (.16,.62), (.22,.55), (.34,1.), (.38,.97), (.62,1.), (.84,.0))); c.tourne(rac, 1.5, 0, 0, (-1.2*e, 1, assise(c, (-1.2*e, 1, -1.3, 1.5, 0, 0), ((-1, (0,0,0,0)), (1, (0,0,0,0)))))); c.tourne(lom, 1-1.5*e); c.tourne(tr_, 2-3*e, -2*e, 5*e); c.tourne(cou, 2-2*e); c.tourne(tete, 3+5*bosse_(t, .36, .6), -4*e, 14*e*(1-bosse_(t, .4, .9)*.5)); c.tourne(clG, d=(0,0,3.*e)); c.bras(1, -7-58*e, -30*e, 22*e, 24+90*e, 0, 0, 0); c.pince(.8*e); c.bras(-1, -4, 2, 0, 16, -4); c.doigts(.45, .4); a = c.jambe(-1); b = c.jambe(1); c.visage(-.6*bosse_(t, .2, .7), -.9*e, .6*bosse_(t, .25, .6), 1); c.pend(a, b, 1.2*onde(t), onde(t, 1, .2))

cycle('repos', 6., repos); cycle('marche', 40/24, marche, avance=1.02); cycle('travail', 3.25, travail); cycle('parle', 5., parle); cycle('recharge', 6., recharge); cycle('peur', 3.5, peur); cycle('froid', 5., froid); cycle('boite', 2.5, lambda t: marche(t, FAI, BF, .55), avance=.54); cycle('salue', 4., salue)
cycle('abriter', 2.8, abriter, boucle=False); cycle('abrite', 5., abrite); cycle('boire', 2.2, boire, boucle=False)
# <<FIN>>
sortir()
for o in list(bpy.context.scene.collection.objects):                      # allègement général : engrenages sans biseau, gros tours simplifiés
    b = o.name.split('.')[0]
    if o.type == 'CURVE' and (b.startswith(('Mobile_', 'Boite_crabots', 'Roue_', 'Pignon', 'Couronne_epaule', 'Rochet'))): o.data.extrude += o.data.bevel_depth; o.data.bevel_depth = 0.
    elif o.type == 'MESH' and not o.modifiers and len(o.data.polygons) > 130 and b not in ('Rivets', 'Tablier', 'Brosse', 'Flexible', 'Tube_oeil', 'Nez_oeil', 'Molette', 'Texte', 'Ressort', 'Filet', 'Rouleaux', 'Boitier', 'Embase_mano', 'Lunette', 'Pavillon_cor', 'Couronne', 'Collerette', 'Pavillon'):
        w = o.modifiers.new('Soude', 'WELD'); w.merge_threshold = .0005; alleger(o, .3 if b in ('Moyeu', 'Vertebre', 'Bague_cou', 'Chaine') else .44 if len(o.data.polygons) > 300 else .54)
for o in bpy.context.scene.collection.objects:                             # suie près des cheminées, des sabots et des mains ; huile aux articulations (R-V03)
    if o.type not in ('MESH', 'CURVE'): continue
    b = o.name.split('.')[0]; q = o.matrix_world@(sum((V3(k) for k in o.bound_box), V3((0,0,0)))/8); haut = math.exp(-((q.x+22)**2+(q.y-14)**2)/260)*(q.z > 120); o['suie'] = float(min(.85, .26+.4*lisse01(62, 4, q.z)+.42*haut+(.25 if abs(q.x) > 34 and q.z < 92 else 0)+(.12 if q.x > 0 else 0)))
    if b in ('Moyeu', 'Axe', 'Tige', 'Chape', 'Presse_etoupe', 'Bielle', 'Tete_bielle', 'Chaine', 'Rouleaux', 'Pignon_chaine', 'Roue_genou', 'Pignon_genou', 'Couronne_epaule', 'Jointure', 'Longeron') or 'Boite_crabots' in b: o['huile'] = .55
MON['pret'] = True; exporter(dict(titre='Anselme 0417', resume='Chauffeur endetté de la façade II-3, deux moitiés de deux moules', fiche='docs/societe/personnages/anselme-0417.md'), taille=(0,0,184), heros=True, ao_dist=17, tolerer=('Texte', 'Graduation'))   # gravures et émail peint
