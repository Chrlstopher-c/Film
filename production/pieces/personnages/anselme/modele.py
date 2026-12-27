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
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); rondelle = rondelle and r > .28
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
        d = dict(rmat=F_ if mat in (F_, 'fonte') else 'bronze'); d.update(k); a, b = d.pop('garde', (230, .1)); o = tole(nom, c.P, c.N, c.T, f, mat, **d); return alleger(o, min(1, a/len(o.data.polygons)+b)) if o else None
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
    k = dict(KD, riv=(.55, 2.2, .16)); Th.tole('Flanc_D', mn(D, hd(113, 133.6), -nD, trD), L_, base=.1, graine=5, **k); Th.tole('Plastron_D', mn(D, hd(132.6, 149.6), trD, 8.5-y), L_, base=.36, graine=2, **k); Th.tole('Omoplate_D', mn(D, hd(132.6, 149.4), trD, y-7.7), 'laiton_mat', base=.2, graine=8, **k)
    for i, (a, b) in enumerate(((113,119), (118,131.4), (130.4,139.6), (138.8,149.6))): Th.tole('Virole_G', mn(G, hd(a, b), -nG, trG), F_, base=.12+.28*(i % 2), graine=20+i, **{**KG, 'riv': (.75, 1.9, .3), 'bosse': .24})
    for s, q, m in ((1, S, L_), (-1, -S, F_)): Th.tole('Couture', mn(q, 1.35-q, hd(113.2, 149.4)), m, base=.55, ep=1.25, r=.25, riv=None, bosse=.03)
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
    tour('Colletin', arrondir([(8.2,-1.6), (12.6,-1.8), (13.1,-1.), (12.6,0), (10.9,1.2), (10.5,3.4), (9.9,3.7), (9.3,3.2), (9.1,.2), (8.2,-.4)], .2), Matrix.Translation((0,-.5,149.6))@Matrix.Diagonal((1.,.9,1.,1.)), 'bronze'); tour('Fond_col', [(9.6,0), (0,.6)], Matrix.Translation((0,-.5,149.8)), 'fonte', 24)
    # manomètre K-C07, prise de pression et collier de vanne
    p, n = Th.face(-13.6, 140.2); GM = repere(p+n*.3, n+V3((0,-.35,.12))); cadran(GM, 4.5, 20, 16, 12.5, animer=(.03, 2.3)); tour('Embase_mano', arrondir([(5.7,-1.), (5.7,.4), (5.1,.6), (4.6,.6)], .1), GM, 'acier'); couronne_vis(GM, 5.35, 8, .2, .45, tete='fendue'); q = GM@V3((0,0,1.))
    colv = [V3((9.6*math.sin(a)*1.12, -.5-9.6*math.cos(a), 151.2-1.6*math.cos(a))) for a in np.radians((150,110,70,35,5,-22))]; conduite(colv+[V3((-6.4,-14.2,146.6)), V3((-9.2,-19.3,143.8)), q+V3((3.9,-.4,1.6))], .5, 'cuivre')
    vv = V3((-1.2,-10.9,149.7)); robinet(vv, V3((1,.16,-.05)), V3((-.12,-1,-.22)), .62, 'laiton'); p, n = Th.face(-6.2, 135.2); cadran(repere(p+n*.3, n), 1.5, 6, 5, 3.6, 12); tuyau('Capillaire', [p+n*.6+UZ*1.4, p+n*1.1+UZ*5, V3((-5.2,-14.4,145.4))], .14, 'cuivre')
    # plaques, doublante de l'an 86, matricule limé
    for xx, zz, li, w, h, m in ((-13.4, 115.4, [('PROPRIETE DE LA FONDERIE', .62)], 11.6, 1.5, 'laiton_mat'), (15.5, 143.2, [('SERIE III', 1.), ('AN 52', .8)], 8, 3., 'fonte'), (8.2, 147.3, [('III-6158', .7)], 4.6, 1.2, F_)): p, n = Th.face(xx, zz); plaque_id(p+n*.62, n, li, w, h, m)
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
    for a in np.radians((20,110,200,290)): plaque('Bras_flasque', [capsule(8.6, .75, .6)], .45, base3(SD-UX*7.3, V3((0,math.cos(a),math.sin(a))), -UX), 'laiton_mat', .08)
with pris(clG): tour('Rotule_G', arrondir([(0,-8.4), (7.6,-8.4), (8.,-7.6), (8.,-3), (9,-2.4), (9,2.4), (8.2,3.2), (0,3.4)], .3), repere(SG, UX), 'fonte')
kG = dict(KG, riv=(.8, 2., .33), bosse=.34, ep=.6)
EGp = spalliere(None, SG, 1, [(-6,11.2), (-2.5,12.9), (1.5,13.6), (5,13.3), (8.2,12.2)], [(clG, 'Spalliere_G1', .3, 7.6, 17.5, 18.5, F_, dict(kG, base=.8)), (epG, 'Spalliere_G2', 6.2, 13.9, 16, 17.5, F_, dict(kG, base=.1, graine=11))])
with pris(clG):          # deux nervures de portage : les sangles de l'an 60 ont creusé entre elles
    for zz in (2.2, 5.2): EGp.tole('Nervure', mn(.75-np.abs(EGp.z-zz), 15-np.abs(EGp.s)), 'tole_rouillee' if zz > 4 else F_, base=1.2, ep=.7, r=.2, riv=None, bosse=.1)

# ================= BRAS DROIT : huile, 80 bar =================
uD = (ED-SD).normalized(); fD = (WD-ED).normalized(); U0 = SD+uD*1.; nA = axD.cross(uD).normalized(); nA = nA if nA.y < 0 else -nA; nF = axD.cross(fD).normalized(); nF = nF if nF.z > 0 else -nF
with pris(epD):
    for o in (-3.9, 3.9): longeron(SD+uD*5, ED, axD, 5.2, 4.5, 1., o, L_, 3)
    barre('Humerus', SD+uD*2, ED, 2.1, 'acier'); tourillon(SD+uD*6.5, axD, 4.7, 9.4, 'laiton_mat'); tourillon(ED, axD, 4.9, 10.6, 'laiton_mat', n=10)
    HU = gaine(SD+uD*8.5, ED-uD*3.6, UX, [(0,6.4,6.6,6.8,0), (.35,6.9,7.2,7.3,0), (.75,6.2,6.6,6.4,0), (1,5.5,5.9,5.6,0)], 96, 56, 2.35); h = mn(HU.z-.2, (ED-uD*3.6-SD-uD*8.5).length-.2-HU.z)
    HU.tole('Brassard_ext', mn(h, 11.5-np.abs(HU.s+12.5)), L_, base=.1, **KD); barre('Entretoise_brassard', SD+uD*17., SD+uD*17.+(V3((-31.3,5.1,121.7))-SD-uD*17.)*1.12, .9, 'acier'); HU.tole('Brassard_dos', mn(mn(HU.z-3, 13.5-HU.z), 5.4-np.abs(HU.s-15.5)), 'laiton_mat', base=.1, **KD)
att = ED+fD*6.2+nF*3.6; pp = verin(SD+uD*7.5+nA*6.6, att, 4.2, 1.8, .42, 'acier', pivots=(epD, coD)); pq = verin(SD+uD*8-nA*6.2, ED+fD*1.2-nF*5.2, 3., 1.3, .3, 'laiton_mat', pivots=(epD, coD))
with pris(epD):
    flexible([SD+V3((4.5,-7.4,-3)), SD+V3((-1,-11.5,-5)), pp[0]+V3((.4,-2.4,2)), pp[0]], .55, F_); flexible([SD+V3((5.5,-7.8,-6)), SD+V3((2.4,-11.5,-13)), pp[1]+V3((3.4,-2.2,2.6)), pp[1]], .5, 'laiton_mat')
    for q in (pp[0], pp[1]): collier(q, nA, .6)
with pris(coD):
    for o in (-2.9, 2.9): longeron(ED, WD, axD, 4.8, 3.3, .9, o, L_, 3)
    for o in (-1, 1): plaque('Levier_coude', [[(-2.4,1.5), (4.6,1.5), (7.6,3.2), (6.8,4.7), (5.2,4.7), (-1.,4.)], cercle(6.2, 3.6, .6)], .8, base3(ED+axD*o*1.7, fD, -fD.cross(nF)), 'acier', .1)
    AV = gaine(ED+fD*4.4, WD-fD*2.6, axD, [(0,5.6,5.2,5.6,0), (.28,6.3,5.9,6.4,0), (.7,5.1,4.9,5.2,0), (1,4.4,4.2,4.4,0)], 100, 60, 2.3); LA = (WD-ED).length-7.; sgn = 1 if V3(np.array(base3(ED, axD, fD))[:3,1]).dot(nF) > 0 else -1; h = mn(AV.z-.1, LA-.1-AV.z); fen = np.where(AV.y*sgn > 0, rect(AV.x, AV.z, 0, LA*.55, 2.3, LA*.27, .8), -9)
    AV.tole('Canon_avant_bras', mn(h, -fen, np.where(AV.y*sgn < 0, np.abs(AV.x)-2.2, 9)), L_, base=.1, **KD); AV.tole('Bague_canon', mn(AV.z-LA+2.2, LA-.0-AV.z), 'cuivre', base=.4, ep=.3, r=.16, riv=(.5, 1.6, .15)); AV.tole('Cadre_fenetre', mn(fen+.8, .1-fen), 'laiton_mat', base=.35, ep=.25, r=.15, riv=None)
    g0 = ED+fD*7.2                                                     # cinq moteurs de doigts et leurs tambours, vus par la fenêtre
    for k in range(5):
        c = g0+axD*(-2.8+1.4*k)+nF*(2.5 if k % 2 else 1.4); tour('Moteur_doigt', arrondir([(0,0), (.95,0), (.95,4.8), (.7,5), (.35,5), (.35,6.2)], .08), repere(c, fD), 'cuivre' if k % 2 else 'fonte', 12); tour('Tambour', [(.9,5.8), (.9,6), (.6,6.1), (.6,7.2), (.9,7.3), (.9,7.5), (0,7.5)], repere(c, fD), 'laiton', 12); barre('Cable_doigt', c+fD*7.2+nF*.6, WD+axD*(-1.8+.9*k)+nF*2.2, .07, 'acier_poli', n=5)
    tourillon(WD, axD, 3.5, 7.8, 'laiton_mat'); plaque_id(ED+fD*13+axD*-5.9-nF*.6, -axD, [('VII-0417-BD', .7)], 6.4, 1.3, haut=nF)
    flexible([ED-axD*5+fD*2-nF*3, ED-axD*6.4+fD*7-nF*4.2, WD-axD*4.6-fD*3-nF*2.4], .5, F_)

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
    HV = gaine(SG+uG*8.5, EG-uG*4.6, UX, [(0,7.3,8.2,8.2,0), (.4,7.8,9,8.8,0), (1,6.6,7.4,7.2,0)], 100, 56, 3.); lv = LB-13.1
    HV.tole('Brassard_G', mn(HV.z-.2, lv-.2-HV.z, 17-np.abs(HV.s+5.5)), F_, base=.1, graine=31, **KG)
    for zz in (1.4, lv-1.4): HV.tole('Frette_G', mn(1.1-np.abs(HV.z-zz), 17.5-np.abs(HV.s+5.5)), 'fonte', base=.55, ep=.5, r=.2, riv=(1.1, 2.4, .3), bosse=.1, rmat='bronze' if zz < 5 else F_)
CG = SG+axG*10.2                                                         # roue de 48 dents, clavetée sur l'axe d'épaule, son cliquet et son pignon de 12
with pris(epG):
    barre('Axe_epaule_G', SG, SG+axG*12., 1.7, 'acier_poli'); r48 = 1.27/2/math.sin(math.pi/48); L48 = [((r48+rr)*math.cos(2*np.pi*(i+da)/48), (r48+rr)*math.sin(2*np.pi*(i+da)/48)) for i in range(48) for da, rr in ((-.5,-.32), (-.2,-.1), (-.12,.4), (.12,.4), (.2,-.1))]
    w = [[(8.2*math.cos(a), 8.2*math.sin(a)) for a in np.linspace(b+.09, b+1.047-.09, 6)]+[(3.1*math.cos(a), 3.1*math.sin(a)) for a in np.linspace(b+1.047-.24, b+.24, 3)] for b in np.arange(6)*math.pi/3]
    FG = repere(CG, axG, .3); plaque('Roue_48', [L48]+w, .8, FG, 'acier', .08); tour('Moyeu_48', arrondir([(0,-1.4), (3.,-1.4), (3.,.9), (2.4,1.3), (1.9,1.4), (1.9,2.1), (0,2.2)], .2), FG, 'fonte'); couronne_vis(FG, 2.5, 6, .27, 1.); graisseur(CG+axG*2., axG, .55)
    plaque('Rochet', [[((5.2+rr)*math.cos(2*np.pi*(i+da)/24), (5.2+rr)*math.sin(2*np.pi*(i+da)/24)) for i in range(24) for da, rr in ((0,0), (.85,.55), (.95,0))], cercle(0, 0, 2.6)], .5, FG@Matrix.Translation((0,0,.6)), 'bronze', .05)
    _, r12 = pignon_chaine(SG+axG*8., axG, 14, 1.27, .6); _, r36 = pignon_chaine(EG+axG*7.6, axG, 34, 1.27, .6)
    a_, b_ = SG+axG*8., EG+axG*7.6; ux = (b_-a_).normalized(); ny = axG.cross(ux); sn = (r36-r12)/(b_-a_).length; al = math.asin(sn)
    pts = [a_+ny*r12*math.cos(t)-ux*r12*math.sin(t) for t in np.linspace(al, math.pi-al, 5)]; pts = [a_+(ny*math.cos(t)-ux*math.sin(t))*r12 for t in np.linspace(0, math.pi, 6)]+[b_+(-ny*math.cos(t)+ux*math.sin(t))*r36 for t in np.linspace(-al, math.pi+al, 10)]; chaine(pts)
with pris(clG):
    DP = V3((CG.x-.0,13.4,124.5)); DP = CG+axG*0+axG.cross(UY).cross(axG)*0+(V3((0,1,0))-axG*axG.y).normalized()*14.5+(V3((0,0,-1))+axG*axG.z).normalized()*11.; _, rp = pignon_chaine(DP, axG, 12, 1.27, .6)
    ux = (DP-CG).normalized(); ny = axG.cross(ux); al = math.asin((r48-rp)/(DP-CG).length); chaine([CG+(ny*math.cos(t)-ux*math.sin(t))*r48 for t in np.linspace(-al, math.pi+al, 12)]+[DP+(-ny*math.cos(t)+ux*math.sin(t))*rp for t in np.linspace(al, math.pi-al, 5)])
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
        for i, (z0, z1, w) in enumerate(((.4,8.6,10.5), (7.4,14.4,9.4), (13.2,19.6,7.6))): Q.tole('Tassette', mn(Q.z-z0, z1-Q.z, w-np.abs(q-6.4)), m if i != 1 or s > 0 else 'laiton_mat', base=.75-.3*i, graine=90+i, **k)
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
    k = dict(garde=(450, .21), ep=.2, r=.13, bosse=.045, riv=(.38, 1.45, .12)); kg = dict(garde=(450, .21), ep=.34, r=.16, bosse=.15, riv=(.5, 1.4, .22), rmat=F_); D, G = S+.4, .4-S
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
    p, n = ft(.1, -5.6); mo = p+V3((0,-1.1,.2)); q = [mo+V3((u*5.6, abs(u)**1.6*2.6, -abs(u)**1.5*1.1)) for u in np.linspace(-1, 1, 11)]; balayage('Barrette_brosse', q, [(-.55,-.5), (.55,-.5), (.55,.45), (-.55,.45)], 'fonte'); [vis(mo+V3((s*3., .75, -.25))+V3((s*.2,-.5,0)), V3((s*.3,-1,0)), .24, tete='fendue') for s in (-1, 1)]; barre('Patte_brosse', p+UY*.8, mo, .7, 'fonte')
    def brins(nb, mat, r, l0, l1, g, prof):
        VV, FF = [], []; tt = (0., .55, 1.)
        for i in range(nb):
            u = g.uniform(-1, 1); u = u if abs(u) > .1 or g.random() < .6 else u*3; b = mo+V3((u*5.7, abs(u)**1.6*2.6+g.uniform(-.5, prof), -abs(u)**1.5*1.1-.35)); L = g.uniform(l0, l1)*(1+.75*abs(u)**1.4)*(.8 if abs(u) < .16 else 1); d = V3((u*.62+g.normal(0,.05), -.34*(1-abs(u)*.5)+g.normal(0,.07), -1)).normalized(); cb = V3((u*.55, .12, -.25))+V3(g.normal(0, .07, 3)); a0 = g.uniform(0, 2); n0 = len(VV)
            for t in tt:
                c = b+d*L*t+cb*L*t*t*.6; w = r*(1-.75*t*t)
                VV += [c+V3((w*math.cos(a0+j*2.094), w*math.sin(a0+j*2.094), 0)) for j in range(3)]
            FF += [(n0+k*3+j, n0+k*3+3+j, n0+k*3+3+(j+1) % 3, n0+k*3+(j+1) % 3) for k in range(2) for j in range(3)]
        maillage('Brosse', VV, FF, mat, lisse=80.)
    brins(330, 'tole', .115, 2.4, 3.3, rg, .7); brins(170, F_, .11, 2.5, 3.5, rg, .9); brins(110, 'acier', .085, 2.2, 3.2, rg, -.1)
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
    o = tour('Feu', [(2.2,3.05), (0,3.05)], LO, 'lampe', 24); o['intensite'] = .8; tuyau('Filament', [LO@V3((.62*math.cos(t)*(.5+.1*t), .62*math.sin(t)*(.5+.1*t), 3.02+.05*t)) for t in np.linspace(0, 6, 16)], .07, 'arc', n=4); tour('Verre_oeil', [(2.12*math.sin(t), 5.2+.55*math.cos(t)) for t in np.linspace(1.57, 0, 6)], LO, 'verre_ambre', 32); plaque('Bague_iris', [cercle(0,0,2.15,36), cercle(0,0,1.75,36)], .16, LO@Matrix.Translation((0,0,3.6)), 'acier', .03)
    lames = []
    for i in range(9):
        a = i*2*np.pi/9; pv = pivot(f'lame_iris_{i+1}', LO@V3((1.92*math.cos(a), 1.92*math.sin(a), 3.75+.018*i)), oeil, aO, LO.to_3x3()@V3((math.cos(a), math.sin(a), 0))); lames.append(pv)
        with pris(pv):
            pt = [(2.13*math.cos(a+t), 2.13*math.sin(a+t)) for t in np.linspace(-.12, 1.25, 7)]+[(.8*math.cos(a+1.75-t), .8*math.sin(a+1.75-t)) for t in np.linspace(0, 1.75, 7)]; maillage('Lame_iris', [(u, w, 3.75+.018*i+.10*(math.hypot(u, w)-.8)) for u, w in pt], [tuple(range(14))], 'acier_poli' if i % 3 else 'acier', lisse=10.).matrix_world = LO
# ---------- œil gauche : lentille simple, lueur rouge sombre, volet
with pris(tete):
    p, n = ft(*OG); aG = V3((.12,-1,-.03)).normalized(); LG = repere(p-aG*1.3, aG); tour('Orbite_G', arrondir([(2.3,-.6), (3.2,-.6), (3.2,1.7), (3.95,1.9), (3.95,2.8), (3.3,3.1), (2.5,3.), (2.3,2.2), (2.3,.3)], .13), LG, 'fonte', 36); couronne_vis(LG, 3.62, 4, .3, 2.75, a0=.785); tour('Fond_G', [(2.4,.3), (0,.3)], LG, 'trou', 20); o = tour('Braise_oeil', [(1.25*math.sin(t), .2+.85*math.cos(t)) for t in np.linspace(1.57, 0, 5)], LG, 'signal_rouge', 20); o['intensite'] = .35; barre('Barrette_selenium', LG@V3((-2.4,-.9,1.15)), LG@V3((2.4,-.9,1.15)), .16, 'cuivre', n=6); tour('Lentille_G', [(2.4*math.sin(t), 1.7+.75*math.cos(t)) for t in np.linspace(1.57, 0, 7)], LG, 'verre', 32)
    hv = LG@V3((0,0,2.95)); up = (UZ-aG*aG.z).normalized(); lt = aG.cross(up); 
    for o in (-1, 1): barre('Oreille_volet', hv+up*3.4+lt*o*2.3-aG*.6, hv+up*3.4+lt*o*3., .52, 'fonte')
vol = pivot('volet_G', hv+up*3.4+aG*.25, tete, UX)
with pris(vol):
    F = base3(hv+aG*.3, lt, aG); ys = 1 if (F.to_3x3()@UY).dot(UZ) > 0 else -1; ct = [(3.45*math.cos(a), ys*3.45*math.sin(a)) for a in np.linspace(math.pi*.06, math.pi*.94, 16)]; ct = [(2.2,ys*3.6)]+[(3.4,ys*1.4)]+[(3.2,ys*.6), (0,ys*.2), (-3.2,ys*.6)]+[(-3.4,ys*1.4)]+[(-2.2,ys*3.6)]; ct = ct if ys < 0 else ct[::-1]; plaque('Volet_oeil', [arrondir(ct, .7, 3, True)], .4, F, F_, .08); barre('Axe_volet_G', hv+up*3.4+aG*.25-lt*2.7, hv+up*3.4+aG*.25+lt*2.7, .4, 'acier_poli'); barre('Bouton_volet', F@V3((0,ys*1.2,.1)), F@V3((0,ys*1.2,.75)), .32, 'laiton')

# ---------- hublot temporal : train réel de train-de-rouage.md, 0,2 tr/h au barillet, 600 tr/h à l'échappement
hc = Cr.sur(CT+V3((-60,1.4,.9)), UX)[0]; H = base3(hc+UX*.3, -UY, -UX)
with pris(tete):
    tour('Lunette', arrondir([(4.7,-2.6), (4.7,.75), (4.9,1.), (5.05,1.25), (5.5,1.4), (6.,1.3), (6.25,.95), (6.25,.1), (5.9,-.3), (5.9,-1.2)], .1), H, L_, 60); couronne_vis(H, 5.68, 8, .2, 1.3, tete='fendue'); tour('Platine', [(4.75,-2.5), (0,-2.5)], H, 'bronze', 40); tour('Rehaut', [(4.72,-2.4), (4.3,-2.36), (4.3,-2.5)], H, 'laiton', 40); tour('Verre_hublot', [(4.75,.7), (4.3,.86), (2.6,1.02), (0,1.08)], H, 'verre', 40)
    barre('Charniere_hublot', H@V3((-1.3,-6.2,.5)), H@V3((1.3,-6.2,.5)), .5, 'bronze'); boite('Loquet_hublot', H@V3((0,6.3,.6)), (1.2,1.4,1.1), 'acier', .15)
    ax = [V3((-2.05,-1.5,0))]
    for d_, al in ((2.7,-4), (2.55,82), (1.44,165), (1.98,98)): al = math.radians(al); ax.append(ax[-1]+V3((d_*math.cos(al), d_*math.sin(al), 0)))
    Zr, Zp, mo_ = (96,90,80,120), (12,12,16,12), (.05,.05,.03,.03); w = .2/3600; ph = 0.; mt = ('bronze','laiton','cuivre','laiton')
    for i in range(4):
        z0 = -2.15+.3*i; al = math.radians((-4,82,165,98)[i]); roue(f'Mobile_{i}_roue_{Zr[i]}', mo_[i], Zr[i], .1, H@Matrix.Translation(ax[i]+UZ*z0)@Matrix.Rotation(ph, 4, 'Z'), mt[i], w, trou=.07, bras=5, k=2); _, p2 = engrener(H, mo_[i], Zr[i], Zp[i], al, ph); w = -w*Zr[i]/Zp[i]; roue(f'Mobile_{i+1}_pignon_{Zp[i]}', mo_[i], Zp[i], .16, H@Matrix.Translation(ax[i+1]+UZ*z0)@Matrix.Rotation(p2, 4, 'Z'), 'acier', w, trou=.05, k=2); ph = p2
    for q in ax: barre('Arbre_mobile', H@(q-UZ*2.5), H@(q-UZ*.5), .07, 'acier_poli', n=6); tour('Rubis', [(.2,-.72), (.2,-.62), (0,-.56)], H@Matrix.Translation(q), 'encre_rouge', 8)
    ct = []; Re = .85
    for i in range(15):
        for da, r in ((-.5,.78), (-.1,.78), (.14,1.), (.22,1.), (.3,.78)): a = 2*np.pi*(i+da)/15; ct.append((Re*r*math.cos(a), Re*r*math.sin(a)))
    rotor(plaque('Roue_echappement', [ct, cercle(0,0,.45,12)], .07, H@Matrix.Translation(ax[4]-UZ*.86), 'acier_poli', .01), 600/3600*(1 if w > 0 else -1)); boite('Bras_echappement', H@(ax[4]-UZ*.86), (.1,1.,.1), 'acier', .02)
    bc = V3((-2.45,1.75,0)); BM = H@Matrix.Translation(bc-UZ*.42); o = oscillant(plaque('Balancier_roue', [cercle(0,0,1.85,40), cercle(0,0,1.55,40)], .2, BM, 'laiton', .03), 2.3, 2.5)
    with pris(o):
        plaque('Bras_balancier', [rectangle(3.3,.2,.05)], .1, BM, 'laiton', .02)
        for i in range(8): a = i*math.pi/4+.39; q = BM.to_3x3()@V3((math.cos(a), math.sin(a), 0)); vis(BM@V3((1.8*math.cos(a), 1.8*math.sin(a), 0)), q, .12, 'cuivre', tete='fendue', rondelle=False)
    tuyau('Spiral', [BM@V3(((.09*t/1.57)*math.cos(t*1.57), (.09*t/1.57)*math.sin(t*1.57), .17)) for t in np.linspace(0, 16, 60)], .018, 'acier_poli', lisse=False, n=3); plaque('Coq', [capsule(3.1, .5, .36)], .14, base3(H@(bc-UZ*.06), H.to_3x3()@V3((-.92,.4,0)), H.to_3x3()@UZ), 'laiton_mat', .03); vis(H@(bc+UZ*.02), -UX, .15, 'encre_rouge', tete='fendue', rondelle=False); barre('Arbre_balancier', H@(bc-UZ*2.5), H@bc, .06, 'acier_poli', n=6); boite('Pied_coq', H@(bc+V3((-2.3,1.,-1.2))), (1.2,.5,.5), 'laiton_mat', .05)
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
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mouvement.py')).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mouvement.py')) else None
sortir()
for o in list(bpy.context.scene.collection.objects):                      # allègement général : engrenages sans biseau, gros tours simplifiés
    b = o.name.split('.')[0]
    if o.type == 'CURVE' and (b.startswith(('Mobile_', 'Boite_crabots', 'Roue_', 'Pignon', 'Couronne_epaule', 'Rochet'))): o.data.extrude += o.data.bevel_depth; o.data.bevel_depth = 0.
    elif o.type == 'MESH' and not o.modifiers and len(o.data.polygons) > 130 and b not in ('Rivets', 'Tablier', 'Brosse', 'Flexible', 'Tube_oeil', 'Nez_oeil', 'Molette', 'Texte', 'Ressort', 'Filet', 'Rouleaux', 'Cadran', 'Lunette', 'Pavillon_cor'):
        w = o.modifiers.new('Soude', 'WELD'); w.merge_threshold = .0005; alleger(o, .4 if b in ('Moyeu', 'Vertebre', 'Bague_cou') else .5 if len(o.data.polygons) > 300 else .6)
exporter(dict(titre='Anselme 0417', resume='Chauffeur endetté de la façade II-3, deux moitiés de deux moules', fiche='docs/societe/personnages/anselme-0417.md'), taille=(0,0,184), heros=True, tolerer=('Texte', 'Graduation'))   # gravures et émail peint
