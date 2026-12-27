"""Wagonnet de cendre basculant sur voie de 60, chargé, avec son tronçon de rail. 200 x 120 x 130 cm.
Le long côté est la face (-Y) ; le basculement se fait vers -Y ; la manivelle est au bout -X.
Énergie : les bras du cendrier (manivelle) ; le convoi tire par les crochets.
Transformation : pignon de 12 sur roue de 30 (module 8 mm) calée sur le tourillon, cliquet qui retient la charge.
Mouvement : la benne bascule à 50 degrés ; roulement sur rails. Chaleur perdue : la cendre éteinte fume encore,
la tôle est recuite. Entretien : boîtes d'essieu à couvercle et graisseurs, tôle rapportée, cheville enchaînée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('wagonnet', 'objet')
rg = np.random.default_rng(417)

# ---------------------------------------------------------------- petites formes économes
def pave(nom, c, d, mat, Mx=None):
    c, h = np.array(c, float), np.array(d, float)/2
    V = [tuple(c+h*(x, y, z)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    F = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    if nom in ('Traverse', 'Aile', 'Rabat', 'Crapaud', 'Semelle', 'Aile_long'): del F[4]      # dessous jamais vu
    o = maillage(nom, V, F, mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
def net(o):
    if o.type == 'CURVE': o.data.extrude += o.data.bevel_depth; o.data.bevel_depth = 0
    return o
def tole_(*a): return net(plaque(*a))
def bande(nom, a, b, l, e, mat, n):
    """fer plat appliqué : ni dos ni bouts, ils ne se voient jamais"""
    a, b, n = V3(a), V3(b), V3(n).normalized(); w = n.cross(b-a).normalized()*l/2; h = n*e/2
    V = [tuple(q) for q in (a-w-h, b-w-h, b-w+h, a-w+h, a+w-h, b+w-h, b+w+h, a+w+h)]
    maillage(nom, V, [[3, 2, 6, 7], [0, 1, 2, 3], [7, 6, 5, 4]], mat, lisse=30.)
def fondre(o, decal):
    """gravure, coulure ou lumière : elle fait corps avec la pièce qui la porte"""
    import bmesh
    bpy.context.view_layer.update(); mats = list(o.data.materials); bm = bmesh.new(); bm.from_mesh(o.data)
    me = decal.data.copy(); me.transform(o.matrix_world.inverted()@decal.matrix_world); m = decal.data.materials[0]
    if m not in mats: mats.append(m); o.data.materials.append(m)
    for f in me.polygons: f.material_index = mats.index(m)
    bm.from_mesh(me); bpy.data.meshes.remove(me); bpy.data.objects.remove(decal); bm.to_mesh(o.data); bm.free()
def pastille(P, n, mat):
    """face à plat, tournée vers n"""
    F = list(range(len(P)))
    if (V3(P[1])-V3(P[0])).cross(V3(P[2])-V3(P[0])).dot(V3(n)) < 0: F = F[::-1]
    return maillage('Decal', [tuple(p) for p in P], [F], mat, lisse=20.)
def plat(nom, a, b, l, e, mat, n=UX):
    """fer plat de a à b : largeur l, épaisseur e selon n"""
    a, b = V3(a), V3(b); d = b-a
    return pave(nom, (0, 0, 0), (d.length, l, e), mat, base3((a+b)/2, d, V3(n)))
def rond(nom, a, b, r, mat, n=6):
    a, b = V3(a), V3(b); L = (b-a).length
    return tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, n)
def clou(p, n, r=.8, mat='fer_noir'):
    F = repere(p, n)
    maillage('Rivet', [tuple(F@V3(v)) for v in ((r, 0, -.15), (0, r, -.15), (-r, 0, -.15), (0, -r, -.15), (0, 0, r*.75))],
             [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat, lisse=75.)
def boulon(p, n, r=.9, mat='acier'):
    if r < 1.0: return clou(p, n, r*1.35, mat)
    F = repere(p, n, (p[0]*.7+p[2]*1.3) % 1.5); c = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    maillage('Boulon', [tuple(F@V3((x*q, y*q, h))) for q, h in ((r, -.2), (r*.82, r*.85)) for x, y in c],
             [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4, 5, 6, 7)], mat, lisse=30.)
def gras(p, n, r=.7):
    tour('Graisseur', [(r*1.2, -.3), (r, r*1.6), (0, r*2.4)], repere(p, n), 'laiton', 5)

G = {'0': '10 30 41 45 36 16 05 01 10', '1': '14 26 20', '3': '05 16 36 45 44 33 42 41 30 10 01|13 33', '4': '30 36 02 42', '7': '06 46 10',
     'A': '00 04 26 44 40|02 42', 'B': '00 06 36 45 44 33 42 41 30 00|03 33', 'C': '45 36 16 05 01 10 30 41', 'E': '40 00 06 46|03 33', 'G': '45 36 16 05 01 10 30 41 43 23',
     'I': '20 26', 'K': '00 06|46 02 40', 'L': '06 00 40', 'M': '00 06 23 46 40', 'N': '00 06 40 46', 'P': '00 06 36 45 44 33 03', 'R': '00 06 36 45 44 33 03|23 40',
     'S': '45 36 16 05 04 13 33 42 41 30 10 01', 'T': '06 46|26 20', 'Z': '06 46 00 40', ' ': ''}
def grave(txt, Mx, h, mat='encre'):
    k = h/6.; e = h*.08; x = -(len(txt)*5.6-1.6)*k/2; V = []; F = []
    for c in txt:
        for trait in G.get(c, '').split('|'):
            P = [V3((x+int(q[0])*k, int(q[1])*k-h/2, 0)) for q in trait.split()]
            for a, b in zip(P, P[1:]):
                d = (b-a).normalized(); o = V3((-d.y, d.x, 0))*e; d = d*e*.6; i = len(V)
                V += [tuple(Mx@v) for v in (a-d-o, b+d-o, b+d+o, a-d+o)]; F.append([i, i+1, i+2, i+3])
        x += 5.6*k
    return maillage('Gravure', V, F, mat)
def ressort_(x, y, z0, z1, r=2.3):
    tuyau('Ressort', [V3((x+r*math.cos(t), y+r*math.sin(t), z0+(z1-z0)*t/(4*math.pi))) for t in np.linspace(0, 4*math.pi, 9)], .65, 'acier', lisse=False, n=3, bouts=False)

# ================================================================ la voie de 60
ZT = 3.0                      # dessus des traverses
RAIL = [(-3.2, 0), (3.2, 0), (3.2, 1.0), (.8, 1.7), (.8, 5.2), (2.2, 5.9), (2.2, 8.0), (-2.2, 8.0), (-2.2, 5.9), (-.8, 5.2), (-.8, 1.7), (-3.2, 1.0)]
YR = 32.3
for s in (-1, 1):
    balayage('Rail', [V3((-100, s*YR, ZT-.15)), V3((100, s*YR, ZT-.15))], RAIL, 'tole_rouillee')
    pave('Table_polie', (0, s*YR, ZT+7.86), (200, 2.6, .16), 'acier_poli')
for i, x in enumerate((-80, -27, 27, 80)):
    # traverse de tôle emboutie, bouts rabattus
    pave('Traverse', (x, 0, ZT-.5), (13, 100, 1.0), 'fer_noir')
    for t in (-1, 1):
        pave('Aile', (x+t*6, 0, 1.3), (1.2, 100, 2.6), 'fer_noir')
        pave('Rabat', (x, t*49.6, 1.3), (13, 1.2, 2.6), 'fer_noir')
    for s in (-1, 1):
        for t in (-1, 1):
            y = s*YR+t*4.3
            if i == 2 and s == -1 and t == -1: rond('Trou_crapaud', (x, y, ZT-.2), (x, y, ZT+.12), .9, 'trou'); continue
            pave('Crapaud', (x, y-t*.5, ZT+1.0), (4.0, 3.2, 1.4), 'fonte'); boulon((x, y+t*.3, ZT+1.6), UZ, .95, 'acier' if (i+s+t) % 3 else 'laiton_mat')
for s in (-1, 1):             # éclisse du joint
    for t in (-1, 1):
        pave('Eclisse', (-55, s*YR+t*1.25, ZT+3.45), (22, .9, 3.0), 'fonte')
        for dx in (-7, -2.5, 2.5, 7):
            if t == s: boulon((-55+dx, s*YR+t*1.75, ZT+3.45), (0, t, 0), .8)
    pave('Joint', (-55, s*YR, ZT+7.9), (.7, 4.5, .2), 'trou')

# ================================================================ roues et essieux
ZE = ZT+8.0+17.0              # axe des essieux
XW = 46.0
for i, x in enumerate((-XW, XW)):
    rond('Essieu', (x, -44, ZE), (x, 44, ZE), 2.6, 'acier', 8)
    for s in (-1, 1):
        F = repere((x, s*32.6, ZE), (0, s, 0))
        tour('Roue', [(13.2, -3.0), (19.7, -3.3), (17.2, -2.2), (16.9, 3.0), (13.2, 2.4)], F, 'fonte', 11)
        tour('Portee', [(17.0, 2.6), (17.28, -2.0)], F, 'acier', 11)
        toile = tour('Toile', [(0, -.9), (13.6, -.9), (13.6, .6), (0, .9)], F, 'tole_rouillee', 12)
        for q in np.arange(4)*1.5708+i*.4+s:      # lumières de la toile
            P = [(8.8*math.cos(q)+2.7*math.cos(t), 8.8*math.sin(q)+2.7*math.sin(t)) for t in np.arange(5)*1.2566+q]
            P = [F@V3((x, y, .9-.3*math.hypot(x, y)/13.6)) for x, y in P]
            fondre(toile, pastille([v+V3((0, s*.08, 0)) for v in P], (0, s, 0), 'trou'))
        tour('Moyeu', [(5.6, -1.5), (4.6, 3.6), (0, 3.6)], F, 'fonte', 6)

# ================================================================ châssis
YF, Z0, Z1 = 41.0, 36.0, 46.0
for s in (-1, 1):
    pave('Longeron', (0, s*(YF+1.2), (Z0+Z1)/2), (150, 1.6, Z1-Z0), 'fer_noir')
    for z in (Z0+.7, Z1-.7): pave('Aile_long', (0, s*(YF-.9), z), (150, 3.0, 1.4), 'fer_noir')
    for x in (-66, 66):
        if abs(abs(x)-XW) > 10: clou((x, s*(YF+2.0), Z1-2), (0, s, 0), .9, 'bronze' if rg.random() < .12 else 'fer_noir')
    for i, x in enumerate((-XW, XW)):       # boîtes d'essieu extérieures
        y = s*43.6
        for dx in (-7.2, 7.2):
            pave('Glissiere', (x+dx, y, ZE+3), (2.2, 3.0, 17), 'fer_noir'); clou((x+dx, s*45.0, ZE+9), (0, s, 0), 1.2)
        pave('Boite', (x, s*44.4, ZE), (12.2, 5.6, 11), 'fonte')
        pave('Couvercle', (x, s*47.5, ZE-.6), (9.4, 1.0, 8.4), 'tole' if (i == 1 and s < 0) else 'fonte')
        bande('Charniere', (x-4.4, s*48.2, ZE+4.0), (x+4.4, s*48.2, ZE+4.0), 1.4, 1.2, 'acier', (0, s, 0))
        if s < 0:
            for dx in (-3.2, 3.2): boulon((x+dx, s*48.0, ZE-3.0), (0, s, 0), .75)
        gras((x+2.4, s*44.6, ZE+5.4), UZ, .8)
        ressort_(x, s*44.0, ZE+5.4, Z0+.4)
        pave('Coiffe', (x, s*43.4, Z0+.3), (7, 5, 1.0), 'fer_noir')
for x in (-75.8, 75.8):
    e = 1 if x > 0 else -1
    pave('Traverse_bout', (x, 0, 41), (3.6, 86, 11), 'fer_noir')
    for y in (-36, 36): boulon((x+e*1.8, y, 43.5), (e, 0, 0), 1.2); clou((x+e*1.8, y, 38), (e, 0, 0), 1.5)
    for y in (-27, 27):     # tampons
        F = repere((x+e*1.6, y, 41), (e, 0, 0))
        tour('Tampon', [(3.6, 0), (2.8, 9), (6.4, 9.6), (6.4, 11.4), (0, 12.6)], F, 'fonte', 5)
    # crochet et maille d'attelage
    tole_('Crochet', [[(0, -2.4), (12, -2.4), (15.5, 0), (15.5, 4.2), (13, 5.4), (12.2, 2.4), (10.4, 1.6), (0, 2.4)]], 2.2, base3((x+e*1.4, 0, 41), (e, 0, 0), (0, -e, 0)), 'acier')
for x in (-22, 22): pave('Entretoise', (x, 0, 37.2), (6, 84, 2.6), 'fer_noir')
# maille pendante au bout -X
for k in range(3):
    c = V3((-88.6, 0, 38.0-k*5.6)); side = UY if k % 2 else UX
    tuyau('Maille', [c+side*(2.2*math.sin(a))+UZ*(3.8*math.cos(a)) for a in np.linspace(0, 2*math.pi, 5)], .8, 'acier' if k < 2 else 'acier_poli', lisse=False, n=4, bouts=False)

# ================================================================ chevalets
PZ = 82.0                                   # axe de bascule
XC = 66.0
m, ZR, ZP = .8, 30, 12
a_e = m*(ZR+ZP)/2
ang = math.radians(-42)
PY, PZp = -a_e*math.cos(ang), PZ+a_e*math.sin(ang)     # arbre du pignon
for e in (-1, 1):
    Mc = base3((e*XC, 0, 0), -UY, (-1, 0, 0))            # local : X = -Y monde, Y = haut
    cont = [(-34, Z1-.5), (34, Z1-.5), (8, PZ+7), (-8, PZ+7)]
    if e < 0: cont = [(-34, Z1-.5), (34, Z1-.5), (23, PZp-2), (17, PZp+7), (8, PZ+7), (-8, PZ+7)]
    tole_('Chevalet', [cont, [(-24, Z1+4), (-3.5, Z1+4), (-3.5, PZ-17)], [(3.5, Z1+4), (24, Z1+4), (3.5, PZ-17)]], 2.6, Mc, 'fer_noir')
    for y in (-30, 30): clou((e*(XC+1.3), y, Z1+1.6), (e, 0, 0), 1.4, 'acier')
    pave('Semelle', (e*XC, 0, Z1+.4), (8, 80, 1.6), 'fer_noir')
    tour('Palier', [(7.0, -3.4), (7.0, 3.4), (5.2, 4.0), (0, 4.0)], repere((e*XC, 0, PZ), (e, 0, 0)), 'bronze', 8)
    for y in (-5.0, 5.0): boulon((e*(XC+3.9), y, PZ+3.2), (e, 0, 0), .8)
    gras((e*XC, 0, PZ+6.6), UZ, .85)

# ================================================================ benne (pivot de bascule)
benne = pivot('bascule', (0, 0, PZ), None, None)
XB = 59.0
S = [(-55.5, 112), (-42, 91), (-30, 72.5), (-22, 62), (-13, 56), (0, 54), (13, 56), (22, 62), (30, 72.5), (42, 91), (55.5, 112)]
def interieur(P, ep=1.3):
    out = []
    for i, (y, z) in enumerate(P):
        a, b = V3((P[max(i-1, 0)][0], P[max(i-1, 0)][1], 0)), V3((P[min(i+1, len(P)-1)][0], P[min(i+1, len(P)-1)][1], 0))
        d = (b-a).normalized(); out.append((y-d.y*ep, z+d.x*ep))
    return out
def bosse(x, y, z):
    """coups reçus : la goulotte sur le flanc avant, la pelle qui décolle la cendre"""
    d = 0.
    for cx, cy, cz, r, p in ((14, -38, 85, 15, 3.4), (-34, -48, 101, 10, 2.0), (30, 40, 88, 14, 2.6)):
        t = 1-((x-cx)**2+(y-cy)**2+(z-cz)**2)/r**2
        if t > 0: d += p*t*t
    return d
with pris(benne):
    xs = [-XB, -43, -34, -24, -8, 6, 14, 22, 30, 40, XB]
    I = interieur(S); n, k = len(S), len(xs)
    def coque(nom, P, mat, inverse):
        V = []
        for x in xs:
            for (y, z) in P:
                d = bosse(x, y, z); V.append((x, y*(1-d/max(abs(y), 20)) if abs(y) > 5 else y, z+d*.35))
        F = [[j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i] for j in range(k-1) for i in range(n-1)]
        if inverse: F = [f[::-1] for f in F]
        return maillage(nom, V, F, mat, lisse=40.)
    def coque_i(P):          # seul le haut de la paroi intérieure dépasse de la cendre
        for part in (P[:2], P[-2:]):
            V = [(x, y, z) for x in (-XB, XB) for y, z in part]
            maillage('Benne_int', V, [[0, 2, 3, 1]], 'fer_noir', lisse=40.)
    benne_o = coque('Benne', S, 'tole_rouillee', False); coque_i(I)
    for e in (-1, 1):       # fonds, cerclés d'un fer plat
        tole_('Fond', [[(-y, z) for y, z in S]], 1.5, base3((e*XB, 0, 0), -UY, (-1, 0, 0)), 'tole_rouillee')
        for p, q in zip(S, S[1:]):
            bande('Cornière', (e*(XB+1.0), p[0], p[1]), (e*(XB+1.0), q[0], q[1]), 3.2, 1.4, 'fer_noir', (e, 0, 0))
        # raidisseur et portée du tourillon
        pave('Raidisseur', (e*(XB+1.0), 0, 82), (1.6, 66, 6), 'fer_noir')
        tour('Flasque', [(10.5, 0), (10, 1.8), (5.5, 2.4), (0, 2.4)], repere((e*XB, 0, PZ), (e, 0, 0)), 'fonte', 8)
        for i in range(3): a = math.radians(90+120*i); boulon((e*(XB+2.3), 7.8*math.cos(a), PZ+7.8*math.sin(a)), (e, 0, 0), 1.0)
    for y in (-56.2, 56.2):  # ourlet de rive
        rond('Ourlet', (-XB-1.6, y, 112), (XB+1.6, y, 112), 2.0, 'fer_noir', 6)
    for e in (-1, 1): rond('Ourlet_bout', (e*(XB+.6), -56, 112), (e*(XB+.6), 56, 112), 1.8, 'fer_noir', 4)
    # cercles de renfort sur les flancs
    for x in (-24, 40):
        for half in (S[:6], S[5:]):
            for p, q in zip(half, half[1:]):
                s = -1 if p[0]+q[0] < 0 else 1
                d = V3((0, q[0]-p[0], q[1]-p[1])).normalized(); nn = V3((0, d.z, -d.y))
                a = V3((x, p[0], p[1]))+nn*.55; b = V3((x, q[0], q[1]))+nn*.55
                a, b = a-nn*.3, b-nn*.3; bande('Cercle', a, b, 5.0, 1.1, 'fer_noir', nn)
                if s < 0 and abs(p[1]-q[1]) > 12: clou((a+b)/2+nn*.5, nn, .95, 'fer_noir')

    # ---- repère posé sur le flanc avant : u le long de X, v vers le haut de la tôle
    T = V3((0, -33.5, 51)).normalized(); N = V3((0, -T.z, T.y)).normalized()
    if N.y > 0: N = -N
    def flanc(x, z, h=.0):
        # sur la maille réelle de la tôle : la bosse s'interpole entre ses sommets
        j = max(0, min(len(xs)-2, int(np.searchsorted(xs, x))-1)); tx = (x-xs[j])/(xs[j+1]-xs[j])
        i = 0
        while i < 4 and z < S[i+1][1]: i += 1
        (y0, z0), (y1, z1) = S[i+1], S[i]; tz = (z-z0)/(z1-z0)
        def pt(xx, yy, zz):
            d = bosse(xx, yy, zz); return V3((xx, yy*(1-d/max(abs(yy), 20)), zz+d*.35))
        a = pt(xs[j], y0, z0).lerp(pt(xs[j+1], y0, z0), tx); b = pt(xs[j], y1, z1).lerp(pt(xs[j+1], y1, z1), tx)
        return a.lerp(b, tz)+N*h
    def Mf(x, z, h=.0): return base3(flanc(x, z, h), UX, N)
    # tôle rapportée, plus neuve, boulonnée de travers sur la déchirure
    cp = flanc(-41, 82, .3)
    M = base3(cp, V3((1, 0, 0))+T*.09, N)
    pave('Rapiece', (0, 0, 0), (25, 19, .9), 'tole', M)
    for u in (-10.5, -3.5, 3.5, 10.5):
        for v in (-7.6, 7.6): boulon(M@V3((u, v, .45)), N, .95, 'laiton_mat' if (u, v) == (3.5, -7.6) else 'acier')
    for u in (-10.5, 10.5): boulon(M@V3((u, 0, .45)), N, .95)
    # plaque de matricule et de tare, rivée
    Mp_ = base3(flanc(-2, 96, .15), UX, N)
    pq = pave('Plaque', (0, 0, 0), (33, 15, .6), 'laiton_mat', Mp_)
    for txt, v, h in (('BENNE 0417', 3.0, 4.2), ('TARE 310 KG', -3.6, 3.0)): fondre(pq, grave(txt, Mp_@Matrix.Translation((0, v, .34)), h))
    for u in (-14.8, 14.8):
        for v in (-5.8, 5.8): clou(Mp_@V3((u, v, .35)), N, .85, 'acier')
    # les courses comptées à la pointe par le cendrier : quatre traits, un barré
    for g in range(4):
        x0 = 17+g*7.4
        for i in range(4 if g < 3 else 2):
            a = flanc(x0+i*1.25, 92+rg.uniform(-.5, .5), .05); b = flanc(x0+i*1.25+.3, 96.5+rg.uniform(-.5, .5), .05)
            w = V3((.32, 0, 0)); fondre(benne_o, pastille([p+N*.15 for p in (a-w, a+w, b+w, b-w)], N, 'acier_poli'))
        if g < 3:
            a, b, w = flanc(x0-.9, 92.8), flanc(x0+4.7, 95.8), V3((0, 0, .38)); fondre(benne_o, pastille([p+N*.25 for p in (a-w, b-w, b+w, a+w)], N, 'acier_poli'))
    # coulures de cendre sous la rive, là où l'on déverse
    for x, l, w in ((-52, 17, 3.6), (-13, 11, 2.6), (8, 25, 4.8), (33, 14, 3.0), (51, 22, 3.4)):
        P = [flanc(x-w*.75, 109.8), flanc(x+w*.8, 109.8), flanc(x+w*.22, 106.5), flanc(x+w*.16, 110-l*.7), flanc(x-w*.02, 110-l), flanc(x-w*.2, 110-l*.55), flanc(x-w*.28, 105)]
        fondre(benne_o, pastille([p+N*.12 for p in P], N, 'pierre'))
    # oreille de verrou au bout +X
    pave('Oreille', (XB+2.6, -30, 92), (5.0, 3.0, 6), 'acier')

    # ---- la charge : cendre en tas et mâchefer vitrifié
    charge = pivot('charge', (0, 0, 108), benne, None)
    with pris(charge):
        NU, NV = 12, 10
        V = []
        for i in range(NU):
            u = -1+2*i/(NU-1); x = u*(XB-1.4)
            for j in range(NV):
                v = -1+2*j/(NV-1); y = v*53.3
                h = max(0, 1-abs(v)**1.7)*(1-abs(u)**4)
                z = 108+h*(19.5+3.2*math.sin(x*.09+1.1)-3.5*u) + (fbm(np.array([[x*.07, y*.07, .3]]), 3, 4)[0])*11.0*min(1, h*2.5)
                if abs(v) > .99: z = 109
                V.append((x+rg.uniform(-1.4, 1.4)*(0 < i < NU-1), y+rg.uniform(-1.4, 1.4)*(0 < j < NV-1), z+rg.uniform(-.9, .9)*(0 < j < NV-1)))
        Fc = [[i*NV+j, (i+1)*NV+j, (i+1)*NV+j+1, i*NV+j+1] for i in range(NU-1) for j in range(NV-1)]
        A_ = np.array(V); sombre = [float(fbm(A_[f].mean(0, keepdims=True)*.055, 3, 11)[0]) for f in Fc]
        seuil = np.quantile(sombre, .72)
        for nom, mat, choix in (('Cendre', 'cendre', [f for f, v in zip(Fc, sombre) if v <= seuil]), ('Croute', 'pierre', [f for f, v in zip(Fc, sombre) if v > seuil])):
            u_ = sorted({v for f in choix for v in f}); mp = {v: k for k, v in enumerate(u_)}
            maillage(nom, [V[v] for v in u_], [[mp[v] for v in f] for f in choix], mat, lisse=24.)
        Vc = np.array(V).reshape(NU, NV, 3)
        phi = (1+5**.5)/2
        ico = np.array([(-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0), (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi), (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1)])/1.9
        icoF = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
        for c in range(4):
            i = int(rg.integers(1, NU-1)); j = int(rg.integers(2, NV-2)); r = (7.5, 5.0, 4.2, 5.6)[c]
            P = ico*r*rg.uniform(.6, 1.3, (12, 1))*np.array((1.2, 1, .75))+Vc[i, j]+(rg.uniform(-3, 3), rg.uniform(-3, 3), r*.12)
            P[:, 2] = np.minimum(P[:, 2], 131)
            maillage('Machefer', P, icoF, ('pierre', 'refractaire', 'cendre', 'charbon')[c], lisse=20.)
        octa = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)
        octaF = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
        for c in range(14):                       # grains de mâchefer
            i = int(rg.integers(1, NU-2)); j = int(rg.integers(1, NV-2)); tu, tv = rg.random(2)
            q = (Vc[i, j]*(1-tu)+Vc[i+1, j]*tu)*(1-tv)+(Vc[i, j+1]*(1-tu)+Vc[i+1, j+1]*tu)*tv
            maillage('Grain', octa*rg.uniform(1.5, 3.2)*rg.uniform(.6, 1.3, (6, 1))+q+(0, 0, .5), octaF, ('pierre', 'refractaire', 'cendre', 'pierre', 'charbon')[c % 5], lisse=10.)
        # un boulon et un bout de barreau de grille, partis avec la cendre
        a = V3(Vc[5, 3]); rond('Barreau', a+V3((-7, -1, 3.0)), a+V3((Vc[7, 3][0]-a.x, Vc[7, 3][1]-a.y, Vc[7, 3][2]-a.z)), 1.4, 'tole_rouillee', 4)

    # ---- tourillons
    for e in (-1, 1): rond('Tourillon', (e*(XB+1), 0, PZ), (e*(73.6 if e < 0 else 70.6), 0, PZ), 3.4, 'acier_poli', 6)

    # ---- roue de 36 calée sur le tourillon -X
    Mr = base3((-72.0, 0, PZ), -UY, (-1, 0, 0))
    net(roue('Roue_bascule_30', m, ZR, 2.4, Mr, 'laiton', trou=3.4, bras=3, moyeu=5.6, k=2))
    tour('Moyeu_roue', [(5.0, -1.4), (5.0, 1.3), (0, 1.5)], Mr, 'fonte', 8)
    pave('Clavette', (-73.9, 0, PZ+3.4), (1.6, 1.6, 2.2), 'acier')
    vapeur((10, -8, 130), genre='vapeur', debit=.18, taille=.18, vitesse=.35)
    vapeur((-28, 10, 126), genre='chaleur', debit=.3, taille=.3, vitesse=.3)

# ================================================================ pignon, cliquet, manivelle
Mr = base3((-72.0, 0, PZ), -UY, (-1, 0, 0))
Mp, ph = engrener(Mr, m, ZR, ZP, ang)
pig = pivot('pignon', (-72.0, PY, PZp), None, None)
with pris(pig):
    net(roue('Pignon_12', m, ZP, 3.0, Mp@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.8, k=2))
    rond('Arbre_pignon', (-62, PY, PZp), (-81.4, PY, PZp), 1.9, 'acier_poli', 8)
    rk = []
    for i in range(10):
        a = 2*math.pi*i/10; rk += [(6.4*math.cos(a), 6.4*math.sin(a)), (4.4*math.cos(a+.08), 4.4*math.sin(a+.08))]
    tole_('Rochet', [rk], 1.4, base3((-75.4, PY, PZp), -UY, (-1, 0, 0)), 'acier')
    d = V3((0, -.45, .89)).normalized(); P0 = V3((-79.2, PY, PZp)); P1 = P0+d*15
    plat('Manivelle', P0-d*2.5, P1+d*2, 4.6, 2.0, 'acier', UX)
    boulon(P0+V3((-1.2, 0, 0)), (-1, 0, 0), 2.0, 'acier')
    rond('Axe_poignee', P1+V3((0, 0, 0)), P1+V3((-13, 0, 0)), .9, 'acier', 6)
    tour('Poignee', [(0, 0), (1.4, 0), (2.3, 1.2), (1.6, 6), (2.3, 10.6), (1.4, 11.6), (0, 11.6)], repere(P1+V3((-1.0, 0, 0)), (-1, 0, 0)), 'acier_poli', 8)
    ancre('poignee', P1+V3((-7, 0, 0)), (-1, 0, 0), parent=pig, cote='droite')
tour('Palier_pignon', [(4.2, -2), (4.2, 2.6), (2.8, 3.2), (0, 3.2)], repere((-66.6, PY, PZp), (-1, 0, 0)), 'bronze', 10)
gras((-67.5, PY, PZp+3.9), UZ, .7)
# cliquet : sur un axe porté par une oreille du chevalet
Ca = V3((-75.4, PY-9.5, PZp+5.5))
rond('Axe_cliquet', (-65.5, Ca.y, Ca.z), (-77, Ca.y, Ca.z), 1.1, 'acier', 6)
plat('Oreille_cliquet', (-66.0, PY-3, PZp+2), (-66.0, Ca.y, Ca.z), 4.0, 2.2, 'fer_noir', UX)
cli = pivot('cliquet', tuple(Ca), None, None)
with pris(cli):
    q = V3((-75.4, PY-2.6, PZp+5.4))
    plat('Cliquet', Ca+V3((0, -1.4, .2)), q, 2.4, 1.2, 'acier', UX); plat('Bec', q, q+V3((0, 1.0, -1.9)), 1.6, 1.2, 'acier', UX)
    plat('Queue_cliquet', Ca, Ca+V3((0, -5.5, 3.2)), 1.8, 1.0, 'acier', UX)
    boulon(Ca+V3((-1.4, 0, 0)), (-1, 0, 0), .9, 'laiton')

# ================================================================ verrou du bout +X, cheville enchaînée
Va = V3((68.4, -30, 74))
rond('Axe_verrou', (66, Va.y, Va.z), (70.4, Va.y, Va.z), 1.2, 'acier', 6)
pave('Potence_verrou', (66.4, -25.5, 72), (2.6, 12, 6), 'fer_noir')
ver = pivot('verrou', tuple(Va), None, None)
with pris(ver):
    plat('Verrou', Va+V3((0, 0, -3)), Va+V3((0, 0, 22)), 3.6, 1.8, 'acier', UX)
    plat('Crochet_verrou', (68.4, -30, 96.4), (61.5, -30, 96.4), 2.4, 1.8, 'acier', UY)
    rond('Bouton', (68.4, -30, 93), (75, -30, 93), 1.5, 'laiton_mat', 6)
    boulon((69.4, -30, 74), (1, 0, 0), 1.3, 'laiton')
ancre('poignee', (75, -30, 93), (1, 0, 0), parent=ver, cote='droite')
with pris(ver):
    ch = [V3((73.2, -30, 93-k*4.6)) for k in range(7)]
    for i, (p, q) in enumerate(zip(ch, ch[1:])):
        side = UX if i % 2 else UY
        tuyau('Chainon', [(p+q)/2+UZ*(3.0*math.cos(a))+side*(1.1*math.sin(a)) for a in np.linspace(0, 2*math.pi, 5)], .45, 'acier', lisse=False, n=3, bouts=False)
    tuyau('Anneau_tirage', [ch[-1]+V3((0, 3.2*math.sin(a), -2.8+3.2*math.cos(a))) for a in np.linspace(0, 2*math.pi, 7)], .7, 'acier_poli', lisse=False, n=3, bouts=False)

# ================================================================ frein à levier (côté +Y)
rond('Axe_frein', (12, 40, 40), (12, 50, 40), 1.5, 'acier', 6)
plat('Levier', (12, 48.5, 36), (-14, 49.5, 68), 3.6, 1.6, 'fer_noir', UY)
rond('Main_frein', (-12.8, 49.5, 66.5), (-18.6, 49.7, 73.6), 2.1, 'acier_poli', 8)
plat('Tringle', (12, 46.6, 36.5), (27, 35, 30), 2.0, 1.4, 'acier', UY)
pave('Sabot', (27.2, 32.8, 29), (4.6, 5.2, 13), 'fonte', Matrix.Translation((27.2, 32.8, 29))@Matrix.Rotation(.18, 4, 'Y')@Matrix.Translation((-27.2, -32.8, -29)))
plat('Suspente', (27, 33, 33), (25, 40.5, 42), 2.4, 1.2, 'fer_noir', UX)
pts = [(12+25*math.cos(a), 46.6, 40+25*math.sin(a)) for a in np.linspace(math.radians(108), math.radians(146), 6)]
for p, q in zip(pts, pts[1:]): plat('Secteur', p, q, 2.0, 1.0, 'acier', UY)
for p in pts[::2]: clou((p[0], 47.0, p[2]+.8), UZ, .9, 'acier')
plat('Pied_secteur', pts[0], (6, 44, 45), 2.4, 1.0, 'fer_noir', UY); plat('Pied_secteur', pts[-1], (-9, 43, 45), 2.4, 1.0, 'fer_noir', UY)
ancre('poignee', (-16, 50, 70), (0, 1, 0), cote='droite')

# ================================================================ ce qui tombe
def tas(cx, cy, rx, ry, h, z0, graine):
    r = np.random.default_rng(graine); n = 11
    V = [(cx+rx*math.cos(a)*r.uniform(.7, 1.2), cy+ry*math.sin(a)*r.uniform(.7, 1.2), z0-.1) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    V += [(cx+rx*.5*math.cos(a)*r.uniform(.7, 1.2), cy+ry*.5*math.sin(a)*r.uniform(.7, 1.2), z0+h*.65*r.uniform(.6, 1.2)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    V.append((cx, cy, z0+h))
    F = [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]+[[n+i, n+(i+1) % n, 2*n] for i in range(n)]
    maillage('Cendre_tombee', V, F, 'cendre', lisse=45.)
tas(10, -49, 24, 9, 5.5, 0, 3); tas(-60, -20, 9, 14, 2.4, ZT, 5); tas(66, -2, 16, 36, 4.2, 0, 8)
for x, y, z, r in ((-4, -52, 1.6, 2.6), (-80, -44, ZT+.3, 2.0)):
    maillage('Eclat', ico*r*rg.uniform(.6, 1.3, (12, 1))*np.array((1.2, 1, .7))+(x, y, z), icoF, 'refractaire', lisse=20.)

# ---------------- collisions et jeu
collision(boite_col((0, 0, 92), (124, 104, 76)), seul=True)
collision(boite_col((0, 0, 24), (180, 96, 44)), seul=True)
ancre('interaction', (-92, PY, PZp), (-1, 0, 0), action='basculer')

def pose(t):
    v = float(np.interp(t, [0, .10, .42, .50, .58, .66, .92, 1.0], [0, 0, 1.04, .98, 1.0, 1.0, 0, 0]))
    a = 48*v
    tourner(benne, x=a); tourner(pig, x=-a*ZR/ZP)
    tourner(ver, x=-32*float(np.interp(t, [0, .08, .9, .98, 1], [0, 1, 1, 0, 0])))
    placer(charge, dy=-11*max(0, v-.35)/.65, dz=1.5*v)
    tourner(cli, x=-13*abs(math.sin(a*ZR/ZP*math.pi/36))*(1 if t < .9 else 0))
cycle('travail', 6.0, pose)
cycle('repos', 4.0, lambda t: tourner(cli, x=-.6*max(0, math.sin(2*math.pi*t))))

exporter(dict(titre='Wagonnet de cendre', resume='Benne basculante sur voie de 60, pignon et roue dentée à manivelle, chargée de cendre encore chaude.', fiche='docs/energie/charbon-eau-cendres/evacuation-des-cendres.md'), taille=(200, 120, 130))
